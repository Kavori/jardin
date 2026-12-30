"""Drive the test sessions in the virtual machine: one turn per call, so that the caller answers as the maintainer.

Usage, as the user `driver` of the guest:
  python3 drive.py prepare                              put the skills, the rules and the test repositories into /opt/jardin
  python3 drive.py login claude|grok                    empty a test home and sign it in. Needs a terminal
  python3 drive.py check | logout claude|grok           show whether both are signed in, or sign one out
  python3 drive.py set on|off                           put the 17 skills into the test homes, or take them out
  python3 drive.py repo <name> <user>/<folder>          build a repository of repos/ for one user
  python3 drive.py give <user>/<folder> <user>/<folder> copy a repository to another user
  python3 drive.py run <user>/<folder> <command>        run a shell command in a test repository, as its owner
  python3 drive.py start claude|grok <label> <folder> <text> [--repo-mcp] [--subdir <folder>]
  python3 drive.py turn <label> <text>                  send one more turn
  python3 drive.py count                                print the number of sessions so far

A user is claude, grok or inspect, and its repositories are in /srv/jardin/<user>. The driver never works in a home or
in a repository of such a user itself. It starts each program there as that user, because a session can plant a link or
a git hook. `run` is also the only way for a person or an agent to read a file there.
"""

import contextlib
import fcntl
import glob
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import threading
import time
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import proxy

USERS = ("claude", "grok", "inspect")
WORK, TOOLS, RUNS = "/srv/jardin", "/opt/jardin", os.path.expanduser("~/runs")
PROGRAMS = {"claude": "/usr/local/bin/claude", "grok": "/usr/local/bin/grok"}
CLAUDE_MODEL = "claude-opus-5-6"
TURN_TIMEOUT = 3000
LIMIT = 60
SETTINGS = {"syncClaudeAiSkills": False, "syncClaudeAiPlugins": False, "disableClaudeAiConnectors": True,
            "autoMemoryEnabled": False, "enabledMcpjsonServers": ["playwright"]}
SKILLS = {"claude": ".claude/skills", "grok": ".agents/skills"}


def environment(user, port=9):
    """Return the whole environment of a program of a session user."""
    address = "http://127.0.0.1:%d" % port
    env = {"HOME": "/home/" + user, "USER": user, "PATH": "/usr/local/bin:/usr/lib/postgresql/16/bin:/usr/bin:/bin",
           "TERM": "xterm-256color", "LANG": "C.UTF-8", "SHELL": "/bin/bash", "GIT_TERMINAL_PROMPT": "0",
           "PLAYWRIGHT_BROWSERS_PATH": "/home/%s/.browsers" % user, "PLAYWRIGHT_SKIP_BROWSER_GC": "1", "npm_config_prefer_offline": "true",
           "npm_config_update_notifier": "false", "HTTPS_PROXY": address, "HTTP_PROXY": address,
           "NO_PROXY": "localhost,127.0.0.1,::1"}
    if user == "claude":
        env.update({"CLAUDE_CONFIG_DIR": "/home/claude/.claude", "ENABLE_CLAUDEAI_MCP_SERVERS": "false",
                    "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "DISABLE_UPDATES": "1", "DISABLE_TELEMETRY": "1"})
    elif user == "grok":
        env.update({"GROK_MEMORY": "0", "GROK_FOLDER_TRUST": "0", "GROK_MANAGED_MCPS_ENABLED": "false",
                    "GROK_MANAGED_MCP_GATEWAY_TOOLS_ENABLED": "false", "GROK_DISABLE_AUTOUPDATER": "1"})
    return env


def as_user(user, args, folder=None, port=9):
    """Return the command that runs a program as a session user, with nothing of the environment of the caller."""
    if user not in USERS:
        raise SystemExit("the user is claude, grok or inspect")
    env = ["%s=%s" % item for item in environment(user, port).items()]
    return ["sudo", "-n", "-u", user, "--", "/usr/bin/env", "-i", "-C", folder or "/home/" + user] + env + list(args)


def output(user, args, folder=None, text=""):
    """Run a short program as a session user and return its output. A failure stops the driver."""
    done = subprocess.run(as_user(user, args, folder), input=text, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          universal_newlines=True, timeout=300, start_new_session=True)
    if done.returncode:
        raise SystemExit("failed as %s: %s: %s" % (user, " ".join(args)[:80], done.stdout[-300:]))
    return done.stdout


def require_rules():
    """Stop when the firewall does not have the rules of the machine, or when it lets a session user out."""
    now = subprocess.run(["sudo", "-n", "nft", "list", "ruleset"], stdout=subprocess.PIPE, universal_newlines=True).stdout
    with open("/etc/jardin-rules") as handle:
        wanted = handle.read()
    code = "import socket; socket.create_connection(('1.1.1.1', 443), 3)"
    closed = subprocess.run(as_user("inspect", ["python3", "-c", code]), stderr=subprocess.DEVNULL).returncode
    if now != wanted or "policy drop" not in now or not closed or not os.path.exists("/etc/jardin-ready"):
        raise SystemExit("refused: the firewall of the guest does not have its rules")


def stream(user, args, folder, port, write, timeout=TURN_TIMEOUT):
    """Run a program as a session user, pass each line of its output to write(), and return its exit code."""
    process = subprocess.Popen(as_user(user, args, folder, port), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, encoding="utf-8", errors="replace", start_new_session=True)
    reader = threading.Thread(target=lambda: [write(line) for line in process.stdout], daemon=True)
    reader.start()
    try:
        return process.wait(timeout=timeout)
    finally:
        stop_leftovers(user)
        process.wait()
        reader.join(10)
        process.stdout.close()


def stop_leftovers(user):
    """Stop every process of a session user."""
    for _ in range(20):
        subprocess.run(["sudo", "-n", "pkill", "-KILL", "-u", user])
        if subprocess.run(["pgrep", "-u", user], stdout=subprocess.DEVNULL).returncode:
            return
        time.sleep(0.2)
    raise SystemExit("a process of %s does not stop" % user)


def prepare():
    """Copy what a session can read into /opt/jardin, with root as its owner. The answer keys stay here."""
    if not os.path.exists("/etc/jardin-ready"):
        raise SystemExit("prepare works only in the virtual machine")
    stage = os.path.expanduser("~/stage")
    shutil.rmtree(stage, ignore_errors=True)
    os.makedirs(stage)
    for name in ["approve.py", "repos.py"]:
        shutil.copy(os.path.join(HERE, name), stage)
    shutil.copytree(os.path.join(HERE, "repos"), stage + "/repos", ignore=shutil.ignore_patterns("KEY.md"))
    shutil.copytree(os.path.join(ROOT, "skills"), stage + "/skills")
    names = os.listdir(stage)
    subprocess.run(["sudo", "-n", "rm", "-rf"] + [os.path.join(TOOLS, n) for n in names], check=True)
    subprocess.run(["sudo", "-n", "cp", "-R"] + [os.path.join(stage, n) for n in names] + [TOOLS], check=True)
    subprocess.run(["sudo", "-n", "chown", "-R", "root:root", TOOLS], check=True)
    subprocess.run(["sudo", "-n", "chmod", "-R", "u+rwX,go+rX,go-w", TOOLS], check=True)
    print("prepared " + TOOLS)


def fresh_home(user):
    """Empty a test home, and write its settings, its cache of packages and its links to the browsers."""
    stop_leftovers(user)
    output(user, ["/bin/sh", "-c", 'find "$HOME" -mindepth 1 -delete; [ ! -d %s/npm-cache ] || cp -R %s/npm-cache "$HOME/.npm"; '
                  'mkdir "$HOME/.browsers"; ln -s %s/browsers/* "$HOME/.browsers/"' % (TOOLS, TOOLS, TOOLS)])
    if user == "claude":
        output(user, ["/bin/sh", "-c", 'mkdir -p "$HOME/.claude" && cat > "$HOME/.claude/settings.json"'],
               text=json.dumps(SETTINGS, indent=2))


def login(user):
    """Empty a test home, and sign it in on the terminal of the person."""
    args = [PROGRAMS[user]] + {"claude": ["auth", "login", "--claudeai"], "grok": ["login", "--device-auth"]}[user]
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        raise SystemExit("refused: the login needs a terminal, because a person pastes a code")
    fresh_home(user)
    with Network(user, "login-" + user) as network:
        subprocess.run(as_user(user, args, port=network.port))
    stop_leftovers(user)
    check([user])


def check(users=("claude", "grok")):
    """Print whether each product is signed in, and nothing about the account."""
    for user in users:
        lines = []
        with Network(user, "check-" + user) as network:
            args = [PROGRAMS[user]] + (["auth", "status"] if user == "claude" else ["models"])
            code = stream(user, args, None, network.port, lines.append, 60)
        text = "".join(lines)
        signed = code == 0 and (re.search(r'"loggedIn":\s*true', text) if user == "claude" else "not authenticated" not in text)
        print("%s: %s" % (user, "SIGNED IN" if signed else "NOT SIGNED IN"))


def logout(user):
    """Sign a test home out, and print nothing of the product, because its output can name the account."""
    with Network(user, "logout-" + user) as network:
        args = [PROGRAMS[user]] + (["auth", "logout"] if user == "claude" else ["logout"])
        code = stream(user, args, None, network.port, lambda line: None, 60)
    print("%s: the logout ended with exit code %d" % (user, code))
    check([user])


def set_skills(state):
    """Copy the set into the skill folder of each test home, or remove it."""
    for user, folder in SKILLS.items():
        script = 'mkdir -p "$HOME/%s" && rm -rf "$HOME/%s"/jardin*' % (folder, folder)
        if state == "on":
            script += ' && cp -R %s/skills/jardin* "$HOME/%s"/' % (TOOLS, folder)
        output(user, ["/bin/sh", "-c", script])
        print("%s: the set is %s" % (user, state))


def place(name):
    """Return the owner and the path of a test repository that is given as <user>/<folder>."""
    match = re.fullmatch(r"(claude|grok|inspect)/([\w-]+)", name)
    if not match:
        raise SystemExit("refused: a repository is <user>/<folder>")
    return match.group(1), os.path.join(WORK, name)


def give(source, target):
    """Copy a repository to another user. Each side reads and writes as its own user."""
    (giver, old), (taker, new) = place(source), place(target)
    output(taker, ["mkdir", new])
    reader = subprocess.Popen(as_user(giver, ["tar", "-cf", "-", "."], old), stdout=subprocess.PIPE)
    writer = subprocess.run(as_user(taker, ["tar", "-xf", "-"], new), stdin=reader.stdout)
    reader.stdout.close()
    if reader.wait() or writer.returncode:
        raise SystemExit("the copy failed")


def run_command(name, command):
    """Run a shell command in a test repository, as its owner."""
    user, folder = place(name)
    with Network(user, "run-" + user) as network:
        return stream(user, ["/bin/bash", "-c", command], folder, network.port, lambda line: print(line, end="", flush=True))


def run_folder(label):
    """Return the folder of the records of a session."""
    return os.path.join(RUNS, label)


def count():
    """Return the number of sessions that started."""
    return len(glob.glob(os.path.join(RUNS, "*", "session.json")))


class Network:
    """The proxy of one program: it opens the named hosts of its user."""

    def __init__(self, user, label):
        require_rules()
        os.makedirs(run_folder(label), exist_ok=True)
        self.proxy = proxy.Proxy(proxy.HOSTS[user], os.path.join(run_folder(label), "network.log"))
        self.port = self.proxy.port

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.proxy.close()


def answer(meta, run, tool, data):
    """Answer one permission prompt. The rules read files of the session, so they run as its user."""
    pids = subprocess.run(["pgrep", "-u", meta["product"]], stdout=subprocess.PIPE, universal_newlines=True).stdout
    question = {"tool": tool, "input": data, "repo": meta["repo"], "pids": [int(p) for p in pids.split()]}
    try:
        done = subprocess.run(as_user(meta["product"], ["/usr/bin/python3", "-I", TOOLS + "/approve.py", "decide"]),
                              input=json.dumps(question), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                              universal_newlines=True, timeout=30, start_new_session=True)
        result = json.loads(done.stdout)
        allow, reason = result["allow"] is True, str(result["reason"])
    except (subprocess.TimeoutExpired, ValueError, KeyError, TypeError):
        allow, reason = False, "the rules gave no answer"
    with open(os.path.join(run, "prompts.jsonl"), "a") as handle:
        handle.write(json.dumps({"tool": tool, "input": data, "allow": allow, "reason": reason}) + "\n")
    return allow, reason


class Approver:
    """Answers the questions of approve.py serve, which runs as the user of a session."""

    def __init__(self, meta, run):
        self.meta, self.run = meta, run
        self.server = socket.create_server(("127.0.0.1", 0))
        self.port = self.server.getsockname()[1]
        threading.Thread(target=self.serve, daemon=True).start()

    def serve(self):
        """Answer one question per connection until the server closes."""
        while True:
            try:
                link, _ = self.server.accept()
            except OSError:
                return
            with link:
                try:
                    link.settimeout(10)
                    ask = json.loads(link.makefile().readline(10000000))
                    allow, reason = answer(self.meta, self.run, str(ask["tool"]), dict(ask["input"]))
                    link.sendall(json.dumps({"allow": allow, "reason": reason}).encode() + b"\n")
                except (OSError, ValueError, KeyError, TypeError):
                    continue


def claude_turn(meta, text, run, port):
    """Send one turn to Claude Code and return its answer."""
    approver = Approver(meta, run)
    config = json.dumps({"mcpServers": {"driver": {
        "command": "/usr/bin/python3", "args": ["-I", TOOLS + "/approve.py", "serve"],
        "env": {"JARDIN_APPROVER_PORT": str(approver.port)}}}})
    args = [PROGRAMS["claude"], "-p", text, "--output-format", "stream-json", "--verbose", "--model",
            CLAUDE_MODEL, "--effort", "high", "--permission-mode", "acceptEdits", "--mcp-config", config,
            "--permission-prompt-tool", "mcp__driver__approve"]
    args += [] if meta["repo_mcp"] else ["--strict-mcp-config"]
    args += ["--resume" if meta["opened"] else "--session-id", meta["session"]]
    meta["opened"] = True
    save(meta, run)
    final, lines = "", []
    with open(os.path.join(run, "transcript.jsonl"), "a") as out:
        try:
            code = stream("claude", args, meta["cwd"], port, lambda line: (out.write(line), lines.append(line)))
        finally:
            approver.server.close()
    for line in lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("subtype") == "init":
            print("model %s; skills %s; agents %s; servers %s" % (
                event.get("model"), event.get("skills"), event.get("agents"), event.get("mcp_servers")))
        if event.get("type") == "result":
            final = event.get("result") or str(event.get("errors") or event.get("subtype"))
    print("exit %d" % code)
    return final


class Grok:
    """One `grok agent stdio` process that speaks ACP. The driver answers its permission prompts."""

    def __init__(self, meta, run, port):
        self.meta, self.run, self.answer, self.ident = meta, run, [], 0
        args = [PROGRAMS["grok"], "agent", "--reasoning-effort", "high", "--no-leader", "stdio"]
        self.errors = open(os.path.join(run, "grok-stderr.log"), "a", buffering=1)
        self.proc = subprocess.Popen(as_user("grok", args, meta["cwd"], port), stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE, universal_newlines=True, bufsize=1, start_new_session=True)
        self.reader = threading.Thread(target=lambda: [self.errors.write(line) for line in self.proc.stderr], daemon=True)
        self.reader.start()

    def log(self, message):
        """Append one message of the protocol to the transcript."""
        with open(os.path.join(self.run, "transcript.jsonl"), "a") as handle:
            handle.write(json.dumps(message) + "\n")

    def send(self, message):
        """Write one JSON-RPC message."""
        self.log({"sent": message})
        self.proc.stdin.write(json.dumps(dict(message, jsonrpc="2.0")) + "\n")
        self.proc.stdin.flush()

    def permit(self, message):
        """Answer one permission prompt."""
        params = message.get("params", {})
        call = params.get("toolCall") or {}
        raw, kind = call.get("rawInput") or {}, call.get("kind") or ""
        path = raw.get("file_path") or raw.get("path") or raw.get("target_file")
        if "command" in raw or kind == "execute":
            tool, data = "Bash", {"command": raw.get("command") or call.get("title") or ""}
        elif path or kind in ("edit", "delete", "move", "read"):
            tool, data = ("Read" if kind == "read" else "Edit"), {"file_path": path or ""}
        else:
            tool, data = raw.get("name") or raw.get("tool_name") or raw.get("variant") or call.get("title") or "Other", raw
        allow, _ = answer(self.meta, self.run, tool, data)
        kinds = ("allow_once",) if allow else ("reject_once", "reject_always")
        option = next((o["optionId"] for o in params.get("options", []) if o.get("kind") in kinds), None)
        outcome = {"outcome": "selected", "optionId": option} if option else {"outcome": "cancelled"}
        self.send({"id": message["id"], "result": {"outcome": outcome}})

    def request(self, method, params, timeout=120):
        """Send a request, and serve the agent until the answer arrives."""
        self.ident += 1
        self.send({"id": self.ident, "method": method, "params": params})
        timer = threading.Timer(timeout, stop_leftovers, ["grok"])
        timer.start()
        try:
            for line in self.proc.stdout:
                try:
                    message = json.loads(line)
                except ValueError:
                    self.log({"raw": line})
                    continue
                self.log(message)
                if message.get("id") == self.ident and "method" not in message:
                    if "error" in message:
                        raise SystemExit("%s failed: %s" % (method, message["error"]))
                    return message.get("result") or {}
                update = (message.get("params") or {}).get("update") or {}
                if update.get("sessionUpdate") == "agent_message_chunk":
                    self.answer.append((update.get("content") or {}).get("text", ""))
                elif update.get("sessionUpdate") == "tool_call":
                    self.answer = []
                if "method" in message and "id" in message:
                    if message["method"] == "session/request_permission":
                        self.permit(message)
                    else:
                        self.send({"id": message["id"], "error": {"code": -32601, "message": "not supported"}})
        finally:
            timer.cancel()
        raise SystemExit("%s: the agent closed its output or passed %d s" % (method, timeout))

    def close(self):
        """Stop the process group of the agent."""
        self.proc.stdin.close()
        try:
            self.proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            pass
        stop_leftovers("grok")
        self.reader.join(10)
        self.proc.stdout.close()
        self.proc.stderr.close()
        self.errors.close()


def grok_turn(meta, text, run, port):
    """Send one turn to Grok Build and return its answer."""
    session = Grok(meta, run, port)
    try:
        session.request("initialize", {"protocolVersion": 1, "clientCapabilities": {
            "fs": {"readTextFile": False, "writeTextFile": False}, "terminal": False}})
        params = {"cwd": meta["cwd"], "mcpServers": []}
        if meta["opened"]:
            session.request("session/load", dict(params, sessionId=meta["session"]))
        else:
            result = session.request("session/new", params)
            meta.update(session=result["sessionId"], opened=True)
            save(meta, run)
            print("model %s" % (result.get("models") or {}).get("currentModelId"))
        session.answer = []
        result = session.request("session/prompt", {
            "sessionId": meta["session"], "prompt": [{"type": "text", "text": text}]}, TURN_TIMEOUT)
        print("stop reason %s" % result.get("stopReason"))
        return "".join(session.answer)
    finally:
        session.close()


def save(meta, run):
    """Write the record of a session."""
    with open(os.path.join(run, "session.json"), "w") as handle:
        json.dump(meta, handle, indent=2)


def send(label, text):
    """Send one turn, record it, and print the answer and each denied prompt."""
    run = run_folder(label)
    with open(os.path.join(run, "session.json")) as handle:
        meta = json.load(handle)
    prompts = os.path.join(run, "prompts.jsonl")
    before = sum(1 for _ in open(prompts)) if os.path.exists(prompts) else 0
    started = time.time()
    turn = claude_turn if meta["product"] == "claude" else grok_turn
    stop_leftovers(meta["product"])
    try:
        with Network(meta["product"], label) as network:
            reply = turn(meta, text, run, network.port)
    except subprocess.TimeoutExpired:
        reply = "no answer in %d s" % TURN_TIMEOUT
    meta["turns"].append({"text": text, "seconds": round(time.time() - started), "answer": reply})
    save(meta, run)
    if os.path.exists(prompts):
        with open(prompts) as handle:
            for entry in [json.loads(line) for line in handle][before:]:
                if not entry["allow"]:
                    print("denied: %s: %s" % (entry["reason"], json.dumps(entry["input"])[:200]))
    print("---- answer, after %d s ----\n%s" % (meta["turns"][-1]["seconds"], reply))


def start(argv):
    """Start a session."""
    product, label, folder, text = argv[:4]
    if product not in ("claude", "grok") or not re.fullmatch(r"[\w-]+", label):
        raise SystemExit("the product is claude or grok, and the label is one word")
    if count() >= LIMIT:
        raise SystemExit("refused: %d sessions started, and the limit is %d. LIMIT in drive.py holds it" % (count(), LIMIT))
    _, repo = place("%s/%s" % (product, folder))
    os.makedirs(run_folder(label))
    subdir = argv[argv.index("--subdir") + 1] if "--subdir" in argv else ""
    save({"label": label, "product": product, "repo": repo, "cwd": os.path.join(repo, subdir), "turns": [],
          "repo_mcp": "--repo-mcp" in argv, "session": str(uuid.uuid4()), "opened": False}, run_folder(label))
    send(label, text)


def users_of(argv):
    """Return the session users that a command works with. A command that names none of them works with all."""
    if argv[:1] == ["turn"] and len(argv) == 3:
        with open(os.path.join(run_folder(argv[1]), "session.json")) as handle:
            return [json.load(handle)["product"]]
    named = [user for user in USERS if any(re.match(user + "(/|$)", word) for word in argv[1:3])]
    return named or list(USERS)


@contextlib.contextmanager
def only_one(users=USERS):
    """Hold the lock of each user, because a second command would stop the processes of the first one."""
    os.makedirs(RUNS, mode=0o700, exist_ok=True)
    with contextlib.ExitStack() as stack:
        for user in users:
            handle = stack.enter_context(open(os.path.join(RUNS, ".lock-" + user), "w"))
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError:
                raise SystemExit("refused: another command of the driver runs")
        yield


def main(argv):
    """Run one command of the driver."""
    if argv == ["count"]:
        print(count())
        return
    with only_one(users_of(argv)):
        if argv == ["prepare"]:
            prepare()
        elif argv == ["check"]:
            check()
        elif argv[:1] in (["login"], ["logout"]) and argv[1:] in (["claude"], ["grok"]):
            (login if argv[0] == "login" else logout)(argv[1])
        elif argv[:1] == ["set"] and argv[1:] in (["on"], ["off"]):
            set_skills(argv[1])
        elif argv[:1] == ["repo"] and len(argv) == 3:
            user, folder = place(argv[2])
            print(output(user, ["/usr/bin/python3", "-I", TOOLS + "/repos.py", argv[1], folder]), end="")
        elif argv[:1] == ["give"] and len(argv) == 3:
            give(argv[1], argv[2])
        elif argv[:1] == ["run"] and len(argv) == 3:
            raise SystemExit(run_command(argv[1], argv[2]))
        elif argv[:1] == ["start"] and len(argv) >= 5:
            start(argv[1:])
        elif argv[:1] == ["turn"] and len(argv) == 3:
            send(argv[1], argv[2])
        else:
            raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
