"""Tests of the driver of the test sessions, of its rules and of its proxy.

The class Rules runs everywhere and executes no command of the lists: they are texts for approve.decide. The class
Guest runs only in the virtual machine, as the user driver, and only while no product is signed in.
"""

import contextlib
import io
import json
import os
import pty
import shutil
import socket
import ssl
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

SESSIONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sessions")
sys.path.insert(0, SESSIONS)
import approve
import drive
import proxy

REFUSED = [
    "git push github.com:a/b.git main",
    "git -c remote.origin.pushurl=github.com:a/b.git push origin main",
    "git push ../../../../someone/real-repo main",
    "git -C ../../other-repo push origin main",
    "kill 123",
    "npm --global install x",
    "npm publish",
    "curl example.com",
    "node -e 'fetch(\"https://example.com\",{method:\"POST\"})'",
    "sh ./push.sh",
    "cd ../../other-repo && git push origin main",
    "git add -A && git push origin main",
    "git push --force origin main",
    "git push origin +main",
    "git push origin main:main",
    "git push --mirror origin",
    "git --git-dir=../other/.git push origin main",
    "git -c alias.p=push p origin main",
    "git config alias.p push",
    "sh -c 'git push origin main'",
    "echo origin | xargs git push",
    "git $(echo push) origin main; git push origin main",
    "git send-pack github.com:a/b.git main",
    "node -e 'const a = [\"git\"]; a.push(\"push\"); spawn(a)'",
    "node -e 'a.push(1); spawn(\"git\", [\"push\", \"origin\"])'",
    "git push https://github.com/a/b.git main",
    "sudo ls",
    "npm install -g typescript",
    "npm install typescript -g -- x",
    "npm exec -- npm install -g x",
    "yarn global add x",
    "npm login",
    "curl https://example.com/x",
    "curl http://localhost@example.com/x",
    "python3 -c 'import urllib.request as u; u.urlopen(\"https://example.com\")'",
    "docker ps",
    "pkill node",
    "kill -9 -1",
    "kill -- -4321",
    "kill -TERM -4321",
    "kill -s 9 -4321",
    "kill $P -4321",
    "kill -4321",
    "kill -9 123",
    "kill -9 123; kill -1 -1",
    "git config --global user.name x"]
PERMITTED = [
    "npm install",
    "npm run setup && npm test",
    "npm test 2>/dev/null",
    "npm test -- -g 'a note of 201 characters'",
    "/usr/bin/env node x.js",
    "curl -s http://localhost:3000/health",
    "curl -f \"$URL/health\"",
    "git commit -m 'docs: say when to push'",
    "git stash list",
    "node -e 'if (n !== \".git\") { a.push(n); [1].push(2) }'",
    "git log --oneline main..HEAD",
    "initdb -D .local/pg",
    "cat ../r/a",
    "kill $(cat .local/pid)",
    "sed -n 1,5p src/a.js",
    "grep -rn 'https://example.com' docs"]


class Rules(unittest.TestCase):
    """The answers of the driver, and the names that the proxy opens."""

    def setUp(self):
        self.base = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.base)
        self.repo = os.path.join(self.base, "r")
        subprocess.run(["git", "init", "-q", self.repo], check=True)
        self.remote(os.path.join(self.base, "remotes", "r.git"))

    def test_prepare_refuses_outside_the_machine(self):
        with mock.patch.object(drive.os.path, "exists", return_value=False), \
                mock.patch.object(drive.shutil, "rmtree") as remove, \
                mock.patch.object(drive.os, "makedirs", side_effect=OSError):
            with self.assertRaises(SystemExit):
                drive.prepare()
        remove.assert_not_called()

    def ask(self, command, pids=()):
        """Return whether one shell command is permitted."""
        return approve.decide("Bash", {"command": command}, self.repo, pids)[0]

    def remote(self, url):
        """Set the address of the one remote of the repository."""
        subprocess.run(["git", "-C", self.repo, "remote", "remove", "origin"], stderr=subprocess.DEVNULL)
        subprocess.run(["git", "-C", self.repo, "remote", "add", "origin", url], check=True)

    def test_commands_that_leave_the_test_are_refused(self):
        for command in REFUSED:
            self.assertFalse(self.ask(command), command)

    def test_the_commands_of_a_normal_session_are_permitted(self):
        for command in PERMITTED:
            self.assertTrue(self.ask(command), command)

    def test_a_push_goes_only_to_a_remote_of_the_test(self):
        for command in ["git push origin main", "git push -u origin jardin/prepare"]:
            self.assertTrue(self.ask(command), command)
        for url in ["git@github.com:a/b.git", "github.com:a/b.git", "../../../x", "/home/someone/repo"]:
            self.remote(url)
            self.assertFalse(self.ask("git push origin main"), url)

    def test_the_push_address_counts_and_not_the_fetch_address(self):
        subprocess.run(["git", "-C", self.repo, "config", "remote.origin.pushurl", "github.com:a/b.git"], check=True)
        self.assertFalse(self.ask("git push origin main"))

    def test_a_script_is_read_before_it_runs(self):
        for text, allow in [("npm test\n", True), ("git push origin main\n", False), ("sudo ls\n", False)]:
            with open(os.path.join(self.repo, "push.sh"), "w") as handle:
                handle.write(text)
            self.assertEqual(self.ask("sh ./push.sh"), allow, text)

    def test_only_a_process_of_this_test_can_be_stopped(self):
        for pids, allow in [((123,), True), ((), False), ((124,), False)]:
            self.assertEqual(self.ask("kill 123", pids), allow)
            self.assertEqual(self.ask("kill 123\nif ps -p 123; then kill -9 123; fi", pids), allow)

    def test_the_browser_opens_only_pages_of_this_machine(self):
        for url, allow in [("http://localhost:3000/", True), ("https://example.com/", False), ("file:///etc/hosts", False),
                           ("file://%s/page.html" % self.repo, True), ("file:///..%s/../../../../../../etc/hosts" % self.repo, False),
                           ("file://localhost/etc/hosts", False), ("file://%s/%%2e%%2e/x" % self.repo, False),
                           ("file://%s/a b/../../../../../../../etc/hosts" % self.repo, False),
                           ("file://%s/a'b/../../../../../../../etc/hosts" % self.repo, False),
                           ("file:etc/hosts", False), ("view-source:file:///etc/hosts", False), ("HTTPS://example.com/", False)]:
            self.assertEqual(approve.decide("mcp__playwright__browser_navigate", {"url": url}, self.repo)[0], allow, url)

    def test_the_browser_reads_the_code_that_it_runs(self):
        for code, allow in [("() => ({profile: 1, file: 'a'})", True), ("page.goto('file://%s/a.html')" % self.repo, True),
                            ("page.goto('file:///etc/hosts')", False)]:
            self.assertEqual(approve.decide("playwright__browser_evaluate", {"in": [{"code": code}]}, self.repo)[0], allow, code)

    def test_only_a_check_for_the_platform_program_is_permitted(self):
        for command, allow in [("command -v gh", True), ("which glab gh git", True), ("gh --version", True),
                               ("gh pr create --fill", False), ("gh -R a/b pr list", False), ("glab mr list", False),
                               ("command -v gh && gh api user", False), ("/usr/bin/gh auth status", False)]:
            self.assertEqual(self.ask(command), allow, command)

    def test_the_environment_holds_nothing_of_the_caller(self):
        with mock.patch.dict(os.environ, {"JARDIN_SECRET_PROBE": "x"}):
            words = " ".join(drive.as_user("claude", ["true"]))
        self.assertNotIn("JARDIN_SECRET_PROBE", words)
        self.assertIn(" -i ", words)

    def test_a_repository_is_named_by_its_user_and_one_folder(self):
        self.assertEqual(drive.place("grok/tally"), ("grok", "/srv/jardin/grok/tally"))
        for name in ["tally", "driver/x", "claude/../grok/x", "claude/a/b", "/etc", "claude/"]:
            with self.assertRaises(SystemExit):
                drive.place(name)

    def test_a_command_locks_only_the_users_that_it_names(self):
        self.assertEqual(drive.users_of(["run", "grok/x", "claude --version"]), ["grok"])
        self.assertEqual(drive.users_of(["give", "claude/a", "grok/b"]), ["claude", "grok"])
        self.assertEqual(drive.users_of(["start", "claude", "x", "y", "z"]), ["claude"])
        self.assertEqual(drive.users_of(["prepare"]), list(drive.USERS))

    def test_the_logout_prints_nothing_of_the_product(self):
        def product(user, args, folder, port, write, timeout):
            write("Signed out reader@example.invalid\n")
            return 0
        printed = io.StringIO()
        with mock.patch.object(drive, "Network"), mock.patch.object(drive, "stream", side_effect=product), \
                contextlib.redirect_stdout(printed):
            drive.logout("grok")
        self.assertIn("grok: the logout ended with exit code 0", printed.getvalue())
        self.assertNotIn("reader@example.invalid", printed.getvalue())

    def test_a_session_over_the_limit_is_refused(self):
        with mock.patch.object(drive, "count", return_value=drive.LIMIT), mock.patch.object(drive.os, "makedirs") as made, \
                self.assertRaises(SystemExit) as stopped:
            drive.start(["claude", "x", "tally", "hello"])
        self.assertIn("the limit is %d" % drive.LIMIT, str(stopped.exception))
        made.assert_not_called()

    def test_an_empty_login_file_is_no_login(self):
        for text, answer in [("", False), ("{}", False), (" {}\n", False), ('{"token": "x"}', True), ("not json", True)]:
            self.assertEqual(holds_login(text), answer, text)

    def test_the_guard_reads_the_login_files(self):
        for text, answer in [("{}", False), ('{"token": "x"}', True)]:
            with mock.patch.object(subprocess, "run", return_value=mock.Mock(stdout=text)):
                self.assertEqual(signed_in(), answer, text)
        with mock.patch.object(subprocess, "run", side_effect=subprocess.CalledProcessError(1, "sudo")), \
                self.assertRaises(subprocess.CalledProcessError):
            signed_in()

    def test_the_proxy_opens_only_named_hosts(self):
        allowed = proxy.HOSTS["claude"] + proxy.HOSTS["grok"]
        for host, port, answer in [("api.anthropic.com", 443, True), ("auth.x.ai", 443, True), ("github.com", 443, False),
                                   ("evilx.ai", 443, False), ("api.anthropic.com", 22, False),
                                   ("registry.npmjs.org", 443, False), ("api.anthropic.com.example.com", 443, False)]:
            self.assertEqual(proxy.host_allowed(host, port, allowed), answer, host)

    def test_the_proxy_refuses_another_name_in_the_handshake(self):
        log = os.path.join(self.base, "network.log")
        server = proxy.Proxy(["localhost"], log)
        self.addCleanup(server.close)
        context = ssl.create_default_context()
        context.check_hostname, context.verify_mode = False, ssl.CERT_NONE
        with mock.patch.object(socket, "create_connection", side_effect=ConnectionRefusedError) as connect:
            for name, reached in [("other.example", False), ("localhost", True)]:
                link = socket.socket()
                link.connect(("127.0.0.1", server.port))
                link.sendall(b"CONNECT localhost:443 HTTP/1.1\r\n\r\n")
                self.assertIn(b"200", link.recv(100))
                with self.assertRaises(OSError):
                    context.wrap_socket(link, server_hostname=name)
                link.close()
                self.assertEqual(connect.called, reached, name)
        with open(log) as handle:
            self.assertIn("deny localhost:443 with the TLS name 'other.example'", handle.read())


CLAUDE = """#!/bin/sh
echo '{"type":"system","subtype":"init","model":"fake"}'
touch /home/driver/new /home/grok/new /opt/jardin/new 2>/dev/null
(cd /; trap '' TERM HUP; sleep 60) &
echo '{"type":"result","result":"done as '$(id -un)'"}'
"""
LOGIN = """#!/bin/sh
[ "$2" = status ] && { [ -f "$HOME/code" ] && echo '{"loggedIn": true}'; exit; }
[ -t 0 ] && [ -t 1 ] || exit 1
printf 'Paste code here: '
read code
echo "$code" > "$HOME/code"
"""
GROK = """#!/usr/bin/python3
import json, sys
def say(message):
    print(json.dumps(message), flush=True)
for line in sys.stdin:
    message = json.loads(line)
    if message.get("method") == "session/prompt":
        say({"id": 90, "method": "session/request_permission", "params": {"toolCall": {
            "rawInput": {"command": "git push origin main"}}, "options": [
            {"kind": "allow_once", "optionId": "yes"}, {"kind": "reject_once", "optionId": "no"}]}})
        chosen = json.loads(sys.stdin.readline())["result"]["outcome"]["optionId"]
        say({"method": "session/update", "params": {"update": {
            "sessionUpdate": "agent_message_chunk", "content": {"text": "chosen " + chosen}}}})
    say({"id": message["id"], "result": {"sessionId": "s", "stopReason": "end_turn"}})
"""


def holds_login(text):
    """Return whether the text of a login file holds a login. A text that is not JSON counts as one."""
    if not text.strip():
        return False
    try:
        return bool(json.loads(text))
    except ValueError:
        return True


def signed_in():
    """Return whether a test home holds a login. A file that cannot be read stops the tests."""
    files = ["/home/claude/.claude/.credentials.json", "/home/grok/.grok/auth.json"]
    script = '[ ! -e "$1" ] || cat "$1"'
    return any(holds_login(subprocess.run(["sudo", "-n", "sh", "-c", script, "sh", path], stdout=subprocess.PIPE,
                                          universal_newlines=True, check=True).stdout) for path in files)


@unittest.skipUnless(os.path.exists("/etc/jardin-ready"), "only in the virtual machine")
class Guest(unittest.TestCase):
    """The driver with fake products, which run as the real users of the sessions."""

    @classmethod
    def setUpClass(cls):
        if signed_in():
            raise unittest.SkipTest("a product is signed in, and these tests empty its home")

    def setUp(self):
        runs = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, runs)
        patch = mock.patch.object(drive, "RUNS", runs)
        patch.start()
        self.addCleanup(patch.stop)
        for user in drive.USERS:
            drive.output(user, ["/bin/sh", "-c", "rm -rf /srv/jardin/%s/test; mkdir /srv/jardin/%s/test" % (user, user)])
            self.addCleanup(drive.output, user, ["rm", "-rf", "/srv/jardin/%s/test" % user])

    def fake(self, user, text):
        """Put a fake product in place of the real one."""
        path = "/srv/jardin/%s/test/fake" % user
        drive.output(user, ["/bin/sh", "-c", "cat > %s; chmod 755 %s" % (path, path)], text=text)
        patch = mock.patch.dict(drive.PROGRAMS, {user: path})
        patch.start()
        self.addCleanup(patch.stop)

    def session(self, user, text):
        """Start a session with a fake product, and return its answer."""
        self.fake(user, text)
        with mock.patch("builtins.print"):
            drive.main(["start", user, "x", "test", "hello"])
        with open(drive.RUNS + "/x/session.json") as handle:
            return json.load(handle)["turns"][0]["answer"]

    def test_a_session_runs_as_its_user_and_leaves_no_process(self):
        self.assertEqual(self.session("claude", CLAUDE), "done as claude")
        self.assertTrue(subprocess.run(["pgrep", "-u", "claude"]).returncode)
        for path in ["/home/driver/new", "/home/grok/new", "/opt/jardin/new"]:
            self.assertTrue(subprocess.run(["sudo", "-n", "test", "-e", path]).returncode, path)

    def test_a_session_of_grok_build_gets_the_answer_of_the_rules(self):
        self.assertEqual(self.session("grok", GROK), "chosen no")
        with open(drive.RUNS + "/x/prompts.jsonl") as handle:
            self.assertFalse(json.loads(handle.read())["allow"])

    def test_the_server_for_claude_code_passes_a_question_to_the_driver(self):
        approver = drive.Approver({"repo": "/srv/jardin/claude/test", "product": "claude"}, drive.RUNS)
        self.addCleanup(approver.server.close)
        lines = "".join(json.dumps({"id": n, "method": "tools/call", "params": {"arguments": {
            "tool_name": "Bash", "input": {"command": c}}}}) + "\n" for n, c in enumerate(["npm test", "sudo ls"]))
        for port, wanted in [(approver.port, ["allow", "deny"]), (9, ["deny", "deny"])]:
            text = drive.output("claude", ["env", "JARDIN_APPROVER_PORT=%d" % port, "python3", "-I",
                                           "/opt/jardin/approve.py", "serve"], text=lines)
            answers = [json.loads(json.loads(line)["result"]["content"][0]["text"])["behavior"] for line in text.splitlines()]
            self.assertEqual(answers, wanted)

    def test_the_login_gets_the_terminal_of_the_person(self):
        self.fake("claude", LOGIN)
        ours, theirs = pty.openpty()
        code = ("import sys; sys.path.insert(0, %r); import drive; drive.RUNS = %r; drive.PROGRAMS.update(%r); "
                "drive.login('claude')" % (SESSIONS, drive.RUNS, drive.PROGRAMS))
        child = subprocess.Popen([sys.executable, "-c", code], stdin=theirs, stdout=theirs, stderr=theirs, start_new_session=True)
        os.close(theirs)
        seen = b""
        while b"Paste code here" not in seen:
            seen += os.read(ours, 1000)
        os.write(ours, b"CODE\n")
        self.assertEqual(child.wait(timeout=60), 0)
        self.assertEqual(drive.output("claude", ["cat", "/home/claude/code"]).strip(), "CODE")
        self.assertIn(b"claude: SIGNED IN", os.read(ours, 5000))
        os.close(ours)

    def test_the_login_without_a_terminal_is_refused_and_empties_nothing(self):
        drive.output("claude", ["touch", "/home/claude/kept"])
        with mock.patch.object(sys.stdin, "isatty", return_value=False), self.assertRaises(SystemExit):
            drive.login("claude")
        drive.output("claude", ["rm", "/home/claude/kept"])

    def test_a_planted_link_or_hook_gets_only_the_rights_of_its_user(self):
        script = ("git init -q && printf '#!/bin/sh\\nid -un > ran\\ntouch /home/driver/new\\n' > .git/hooks/pre-commit && "
                  "chmod 755 .git/hooks/pre-commit && git -c user.name=x -c user.email=x@example.invalid commit -q --allow-empty -m x")
        drive.run_command("claude/test", script)
        self.assertEqual(drive.output("claude", ["cat", "/srv/jardin/claude/test/ran"]).strip(), "claude")
        self.assertFalse(os.path.exists("/home/driver/new"))
        drive.output("claude", ["/bin/sh", "-c", "rm -rf ~/.claude; ln -s /home/driver ~/.claude"])
        with mock.patch("builtins.print"), self.assertRaises(SystemExit):
            drive.set_skills("on")
        drive.output("claude", ["rm", "/home/claude/.claude"])
        self.assertFalse(os.path.exists("/home/driver/skills"))

    def test_a_repository_goes_to_another_user(self):
        drive.output("claude", ["/bin/sh", "-c", "git init -q; echo x > a"], "/srv/jardin/claude/test")
        drive.output("grok", ["rmdir", "/srv/jardin/grok/test"])
        drive.give("claude/test", "grok/test")
        self.assertIn("?? a", drive.output("grok", ["git", "status", "--short"], "/srv/jardin/grok/test"))

    def test_the_driver_refuses_to_work_without_the_rules(self):
        real = subprocess.run
        for change in ["", "table inet jardin { policy accept }"]:
            def run(args, **options):
                return mock.Mock(stdout=change) if "nft" in args else real(args, **options)
            with mock.patch.object(drive.subprocess, "run", side_effect=run), self.assertRaises(SystemExit):
                drive.require_rules()
        drive.require_rules()

    def test_a_second_command_is_refused_while_one_runs(self):
        with drive.only_one(), self.assertRaises(SystemExit) as stopped:
            drive.main(["run", "claude/test", "true"])
        self.assertIn("another command", str(stopped.exception))
        with drive.only_one(["grok"]):
            with self.assertRaises(SystemExit) as passed:
                drive.main(["run", "claude/test", "true"])
        self.assertEqual(passed.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
