---
name: create-pr
description: Branch, commit, push and open a PR with the chronos conventions. Use when asked to commit, push or open a PR.
---

# Branch, commit, push

**Ask the user before each of: creating the branch (propose the name), committing (show files and message), pushing (branch and remote), opening the PR (title and base).** One approval covers one action. Never merge, force-push or push to `main`.

1. **Inspect**: `git status`, `git diff`, current branch. Stage nothing unrelated, nothing under `build/` or submodule directories (`bitbake/`, `openembedded-core/`, `meta-yocto/`, `meta-openembedded/`, `meta-clang/`, `meta-dpdk/`).
2. **Validate**: the dev loop of `AGENTS.md` "Definition of done" passed; the closing checks run only when the user says the change is ready to merge. Say what was not verified when asking.
3. **Branch**: on `main`, `git switch -c <prefix><kebab-name>`. Stay on a suitable branch; never commit on `main`.
   - `feature/`: additions (recipe, layer, config, tool).
   - `bugfix/`: real bug, root cause fixed, regression test added.
   - `hotfix/`: small quick fix, minimal diff.

   Ask once if bugfix vs hotfix is unclear.
4. **Commit**: explicit paths (no `git add -A`). Message: one capitalized imperative line, about 50 chars, no period, no body, no PR number, no trailer: `Fix kernel config for daytona`, or `Add PREEMPT-RT tuning recipe` for a new feature. A new PR starts with one commit; follow-up commits on an open PR use the same format (PRs are squash-merged, the PR title becomes the commit on `main`).
5. **Push**: `git push -u origin <branch>`. Never rewrite pushed history; report a rejected push.
6. **PR**: title = commit line, no body. Ask first; with `gh`: `gh pr create --base main --title "<Title>" --body ""`. Otherwise give `https://github.com/mrabine/chronos/compare/main...<branch>?expand=1`.
7. **Report** branch, commit, machines built/tested and the link; do not claim CI is green.
