#!/usr/bin/env python3
"""Tests for deny-dangerous-git.py: python3 .vibe/hooks/test-deny-dangerous-git.py"""

import json
import pathlib
import subprocess
import sys
import tempfile

HOOK = pathlib.Path(__file__).with_name("deny-dangerous-git.py")

DENY = [
    "git push -f",
    "git push --force-with-lease origin wrynose",
    "git push -uf origin wrynose",
    "git push origin +wrynose",
    "git -C . push -f",
    "git push origin wrynose:main",
    "git push origin main",
    "git push origin HEAD:refs/heads/main",
    "git merge origin/main",
    "gh pr merge 5",
    "bash -c 'git push -f'",
    "git status && git push --force",
    "FOO=1 git push -f",
]
ALLOW = [
    "git push origin wrynose",
    "git push -u origin feature/x",
    "git commit -q -m 'Deny force-push, push to main and merge' && git push origin wrynose",
    "git merge-base HEAD origin/main",
    "git log --merges",
    "rm -f foo && git push origin wrynose",
]

CURRENT = [
    "git push",
    "git push origin",
    "git push origin HEAD",
    "git push -u origin HEAD",
    "git push origin @",
]


def denied(payload, cwd=None):
    r = subprocess.run([sys.executable, HOOK], input=payload, capture_output=True, text=True, cwd=cwd)
    return json.loads(r.stdout or "{}").get("decision") == "deny"


def command(cmd):
    return json.dumps({"tool_input": {"command": cmd}})


failures = [c for c in DENY if not denied(command(c))] + [c for c in ALLOW if denied(command(c))]
with tempfile.TemporaryDirectory() as repo:
    subprocess.run(["git", "init", "-q", "-b", "main", repo], check=True)
    failures += [f"{c} (on main)" for c in CURRENT if not denied(command(c), repo)]
    subprocess.run(["git", "-C", repo, "symbolic-ref", "HEAD", "refs/heads/feature"], check=True)
    failures += [f"{c} (on feature)" for c in CURRENT if denied(command(c), repo)]
if not denied("not json"):
    failures.append("unparsable payload")
for f in failures:
    print("FAIL", f)
print("failures:", len(failures))
sys.exit(1 if failures else 0)
