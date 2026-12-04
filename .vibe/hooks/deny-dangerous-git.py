#!/usr/bin/env python3
"""pre_tool hook: deny force-push, push to main, git merge and gh pr merge.

Reads the hook payload on stdin; prints a deny decision on stdout.
"""

import json
import shlex
import subprocess
import sys

OPERATORS = {";", "&&", "||", "|", "&", "(", ")"}


def deny(reason):
    print(json.dumps({"decision": "deny", "reason": f"{reason}; denied by project hook (AGENTS.md)"}))
    sys.exit(0)


def tokens(line):
    try:
        lex = shlex.shlex(line, posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        return list(lex)
    except ValueError:
        return line.split()


def check_git(args):
    while args and args[0].startswith("-"):
        if args.pop(0) in ("-C", "-c") and args:
            args.pop(0)
    if not args:
        return
    sub, rest = args[0], args[1:]
    if sub == "merge":
        deny("git merge is forbidden")
    if sub != "push":
        return
    opts = [a for a in rest if a.startswith("-")]
    refs = [a for a in rest if not a.startswith("-")]
    if any(o.startswith("--force") or (not o.startswith("--") and "f" in o) for o in opts):
        deny("force-push is forbidden")
    if any(r.startswith("+") for r in refs):
        deny("force-push is forbidden")
    if any(r == "main" or r.endswith(":main") or r.endswith("refs/heads/main") for r in refs):
        deny("push to main is forbidden")
    if len(refs) < 2 or any(r in ("HEAD", "@") for r in refs[1:]):
        branch = subprocess.run(["git", "branch", "--show-current"], capture_output=True, text=True).stdout.strip()
        if branch == "main":
            deny("push from main is forbidden")


def check(seg):
    while seg and "=" in seg[0] and not seg[0].startswith("-"):
        seg = seg[1:]
    for tok in seg:
        if any(c.isspace() for c in tok):
            check_command(tok)
    if seg and seg[0] == "git":
        check_git(seg[1:])
    elif seg[:3] == ["gh", "pr", "merge"]:
        deny("gh pr merge is forbidden")


def check_command(command):
    for line in command.splitlines():
        seg = []
        for tok in tokens(line) + [";"]:
            if tok in OPERATORS:
                check(seg)
                seg = []
            else:
                seg.append(tok)


try:
    check_command(json.load(sys.stdin)["tool_input"]["command"])
except (ValueError, KeyError, TypeError):
    deny("could not parse tool_input.command")
