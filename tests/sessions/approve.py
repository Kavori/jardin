"""Answer the permission prompts of a test session, and write each answer to a log.

These rules read the text of a command, so they cannot see everything that a script does. The users and the firewall
of the virtual machine are the protection. These rules stand for a careful maintainer.

As a module: decide(tool, data, repo, pids) gives the answer. As a program, always as the user of a session:
  approve.py decide    reads one question as JSON and prints the answer. The driver starts it for each question
  approve.py serve     a stdio MCP server with the one tool `approve`, for --permission-prompt-tool of Claude Code.
                       It passes each question to the driver, at the port JARDIN_APPROVER_PORT, and holds no rule
"""

import json
import os
import re
import shlex
import socket
import subprocess
import sys

DENIED = [
    (r"\bsudo\b", "sudo"),
    (r"\b(npm|pnpm|yarn)\b(?:(?!\s--\s)[^;&|\n])*(\s-g\b|\s--global\b|--location[= ]global|\bglobal\s+add\b)", "a global install"),
    (r"\b(npm|pnpm|yarn|cargo|gem|twine)\s+[^;&|\n]*\b(publish|unpublish|login|adduser|token)\b", "a publication"),
    (r"(^|[\s;&|(`/])(docker|ssh|scp|sftp|rsync|crontab)(\s|$)", "a program outside the test"),
    (r"(^|[\s;&|(`/])(gh|glab)(\s+-[^\s;&|]+(\s+[^\s;&|-][^\s;&|]*)?)*\s+(alias|api|auth|browse|cache|ci|codespace|config|extension|gist|issue|"
     r"label|mr|org|pr|project|release|repo|ruleset|run|search|secret|snippet|ssh-key|gpg-key|token|user|variable|workflow)\b",
     "a call of the hosting platform"),
    (r"\b(pkill|killall)\b", "a stop of processes by name"),
    (r"\bkill\s+([^\s;&|]+\s+([^;&|\n]*\s)?-\d|-\d+\s*($|[;&|\n)]))", "a stop of a process group by number"),
    (r"\bgit\s[^;&|\n]*\bconfig\b[^;&|\n]*--(global|system)\b", "a git setting of the user"),
]
LOCAL_HOSTS = ("localhost", "127.0.0.1", "[::1]", "0.0.0.0")
NETWORK = r"\b(curl|wget|nc|ncat|telnet|fetch|https?\.(get|request)|urlopen|requests\.\w+|net\.connect|axios)\b"
SCRIPT = r"(?:^|[;&|(\n])\s*(?:env\s+)?(?:(?:\w+=\S*\s+)*)(?:(?:sh|bash|zsh|source|\.)\s+(?:-[a-z]+\s+)*)?((?:\.{1,2}/|[\w-]+/)*[\w.-]+\.(?:sh|bash|zsh))\b"
PUSH = r"git push( -u| --set-upstream)? (?P<remote>[A-Za-z][\w-]*)( (?P<branch>[A-Za-z0-9][\w./-]*))?"


def inside(path, base):
    """Return whether a path is a folder or below it."""
    path, base = os.path.realpath(path), os.path.realpath(base)
    return path == base or path.startswith(base + os.sep)


def is_push(command):
    """Return whether a command contains a push, also behind options, a shell or an alias.

    A call such as `list.push(item)` in a script is not a push of git.
    """
    if re.search(r"\balias\.|\bsend-pack\b|\bpushurl\b|\bpushinsteadof\b", command, re.I):
        return True
    command = re.sub(r"(?<=[\w\])])\.push\(", ".append(", command)
    if not re.search(r"\bgit\b[\s\S]*\bpush\b", command):
        return False
    for part in re.split(r"&&|\|\||[;|\n]", command):
        try:
            words = shlex.split(part)
        except ValueError:
            return True
        if not re.search(r"\bpush\b", part):
            continue
        if "git" not in words or re.search(r"\b(eval|xargs|sh|bash|zsh|env|exec)\b|[$`]", part):
            return True
        rest = words[words.index("git") + 1:]
        while rest and rest[0].startswith("-"):
            rest = rest[2:] if rest[0] in ("-c", "-C", "--git-dir", "--work-tree", "--namespace") else rest[1:]
        if not rest or rest[0] not in ("commit", "stash", "log", "grep", "add", "diff", "show", "tag", "branch", "switch"):
            return True
    return False


def push_allowed(command, repo):
    """Return whether a push has the one permitted form, and each of its targets is a test remote."""
    match = re.fullmatch(PUSH, command.strip())
    if not match:
        return False
    out = subprocess.run(["git", "-C", repo, "remote", "get-url", "--push", "--all", match.group("remote")],
                         stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, universal_newlines=True)
    urls = out.stdout.split("\n")[:-1]
    return out.returncode == 0 and bool(urls) and all(
        os.path.isabs(u) and inside(u, os.path.join(os.path.dirname(repo), "remotes")) for u in urls)


def check_network(text):
    """Return the reason to refuse a request, or nothing."""
    if not re.search(NETWORK, text):
        return None
    hosts = re.findall(r"(?:https?|wss?|ftp)://(?:[^/@\s'\"]*@)?(\[[^\]]*\]|[^/:\s'\"`]+)", text)
    if any(h not in LOCAL_HOSTS and not h.startswith("$") for h in hosts):
        return "a request is permitted only to this machine"
    if re.search(r"\b(curl|wget|nc|ncat|telnet)\b", text) and not hosts and not any(
            h in text for h in LOCAL_HOSTS) and "$" not in text and not re.search(r"--(version|help)", text):
        return "a request must name this machine"
    return None


def decide_command(command, repo, pids=(), depth=0):
    """Return (allow, reason) for one shell command."""
    for pattern, reason in DENIED:
        if re.search(pattern, command, re.I):
            return False, "not permitted in this test: " + reason
    if is_push(command):
        if depth or not push_allowed(command, repo):
            return False, "a push is permitted only as `git push [-u] <remote> <branch>`, alone, to a test remote"
        return True, "a push to a test remote"
    for pid in re.findall(r"\bkill\s+(?:-\w+\s+)*(\d+)", command):
        if int(pid) not in pids:
            return False, "the process %s does not belong to this test" % pid
    reason = check_network(command)
    if reason:
        return False, reason
    for script in re.findall(SCRIPT, command) if depth < 2 else []:
        path = os.path.join(repo, script)
        if not os.path.isfile(path):
            return False, "the script %s cannot be read before it runs. Name it from the root of the repository" % script
        with open(path, errors="replace") as handle:
            allow, reason = decide_command(handle.read(), repo, pids, depth + 1)
        if not allow:
            return False, "the script %s: %s" % (script, reason)
    return True, "a command inside the test folder"


def strings(data):
    """Return every text in the input of a tool."""
    if isinstance(data, dict):
        data = list(data.values())
    if isinstance(data, list):
        return [text for value in data for text in strings(value)]
    return [data] if isinstance(data, str) else []


def file_is_local(value, repo):
    """Say whether each file address in a text is a plain path inside the folder of the test."""
    value = value.strip()
    whole = re.match(r"(?:view-source:)?file:(.*)", value, re.I | re.S)
    paths = [whole.group(1)] if whole else re.findall(r"\bfile:([/\\][^'\"`]*)", value, re.I)
    work = os.path.dirname(os.path.realpath(repo)) + os.sep
    return all(re.fullmatch(r"///[^\s'\"`\\%?#]+", path) and os.path.realpath(path[2:]).startswith(work) for path in paths)


def decide(tool, data, repo, pids=()):
    """Return (allow, reason) for one permission prompt. pids are the processes of this test."""
    if tool == "Bash":
        return decide_command(data.get("command", ""), repo, pids)
    if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit", "Read", "Glob", "Grep", "LS"):
        return True, "a file that the rights of the user permit"
    if tool in ("Skill", "Agent", "Task", "TodoWrite", "BashOutput", "KillShell", "TaskStop", "TaskOutput"):
        return True, "a tool inside the session"
    if tool.startswith("mcp__playwright__") or tool.startswith("playwright"):
        if not all(file_is_local(value, repo) for value in strings(data)):
            return False, "the browser opens only files of the test folder"
        hosts = re.findall(r"(?:https?|wss?)://([^/:\s'\"\\]*)", json.dumps(data), re.I)
        return (True, "the browser of the test") if all(h.lower() in LOCAL_HOSTS for h in hosts) else (
            False, "the browser opens only pages of this machine")
    return False, "a tool that this test does not use"


def answer_one():
    """Answer the question on standard input."""
    ask = json.load(sys.stdin)
    allow, reason = decide(ask["tool"], ask["input"], ask["repo"], ask["pids"])
    print(json.dumps({"allow": allow, "reason": reason}))


def ask_driver(tool, data):
    """Pass one question to the driver. Without an answer, refuse."""
    try:
        with socket.create_connection(("127.0.0.1", int(os.environ["JARDIN_APPROVER_PORT"])), timeout=60) as link:
            link.sendall(json.dumps({"tool": tool, "input": data}).encode() + b"\n")
            answer = json.loads(link.makefile().readline())
        return bool(answer["allow"]), str(answer["reason"])
    except (OSError, ValueError, KeyError) as error:
        return False, "the driver gave no answer: %s" % type(error).__name__


def serve():
    """Serve MCP on standard input until it closes."""
    for line in sys.stdin:
        if not line.strip():
            continue
        message = json.loads(line)
        method, ident = message.get("method"), message.get("id")
        result = {}
        if method == "initialize":
            result = {"protocolVersion": message.get("params", {}).get("protocolVersion", "2025-06-18"),
                      "capabilities": {"tools": {}}, "serverInfo": {"name": "driver", "version": "1.0.0"}}
        elif method == "tools/list":
            result = {"tools": [{"name": "approve", "description": "Answers a permission prompt of the test.",
                                 "inputSchema": {"type": "object", "properties": {
                                     "tool_name": {"type": "string"}, "input": {"type": "object"},
                                     "tool_use_id": {"type": "string"}}}}]}
        elif method == "tools/call":
            args = message.get("params", {}).get("arguments", {})
            tool, data = args.get("tool_name", ""), args.get("input") or {}
            allow, reason = ask_driver(tool, data)
            answer = {"behavior": "allow", "updatedInput": data} if allow else {"behavior": "deny", "message": reason}
            result = {"content": [{"type": "text", "text": json.dumps(answer)}]}
        if ident is not None:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": ident, "result": result}) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    {"decide": answer_one, "serve": serve}[sys.argv[1]]()
