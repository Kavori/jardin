"""Build a throwaway repository from its source in repos/.

Usage: python3 repos.py <name> <folder>

In the sources, a leading "_" stands for "." in a folder name, and for nothing in _AGENTS.md and _CLAUDE.md.
An agent that works in this repository then does not load the instructions of a test repository.
Each line of _first.txt and _log.txt is the title of one commit. The first commit holds the files.
"""

import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def real_name(name):
    """Return the name of a file or a folder in the built repository."""
    if name in ("_AGENTS.md", "_CLAUDE.md"):
        return name[1:]
    return "." + name[1:] if name.startswith("_") else name


def titles(source, name):
    """Return the titles of a file of titles, or nothing."""
    path = os.path.join(source, name)
    if not os.path.exists(path):
        return []
    with open(path) as handle:
        return handle.read().splitlines()


def build(name, target):
    """Copy the source with its real names, and make the first commit."""
    source = os.path.join(HERE, "repos", name)
    if not os.path.isdir(source):
        raise SystemExit("no source for a repository named %s" % name)
    if os.path.exists(target):
        raise SystemExit("%s exists" % target)
    for folder, _, files in os.walk(source):
        parts = os.path.relpath(folder, source).split(os.sep)
        out = os.path.normpath(os.path.join(target, *[real_name(p) if p != "." else p for p in parts]))
        os.makedirs(out, exist_ok=True)
        for file_name in files:
            if file_name not in ("KEY.md", "_first.txt", "_log.txt"):
                shutil.copy(os.path.join(folder, file_name), os.path.join(out, real_name(file_name)))
    for args in (["init", "-q", "-b", "main"], ["config", "user.name", "Maintainer"],
                 ["config", "user.email", "maintainer@example.invalid"], ["config", "commit.gpgsign", "false"],
                 ["add", "-A"], ["commit", "-q", "-m", (titles(source, "_first.txt") or ["feat: first version"])[0]]):
        subprocess.run(["git", "-C", target] + args, check=True)
    for title in titles(source, "_log.txt"):
        subprocess.run(["git", "-C", target, "commit", "-q", "--allow-empty", "-m", title], check=True)
    print(target)


if __name__ == "__main__":
    build(sys.argv[1], os.path.abspath(sys.argv[2]))
