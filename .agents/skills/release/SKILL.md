---
name: release
description: Tag and publish a chronos release. Use when the user asks for a release.
---

# Release

1. **Validate**: the closing checks of `AGENTS.md` "Definition of done" passed on `main` (or the merge commit). CI (`.github/workflows/`) is green on this commit: ask the user, or check with `gh run list --commit $(git rev-parse HEAD)` if available. If a check fails, stop and say why.
2. **Tag**: lightweight tag on `HEAD` (= `origin/main`), like existing ones: `git tag v<version>` (semantic versioning, e.g. `v1.2.0`). Ask the user for the version if unclear.
3. **Push**: `git push origin v<version>`. Ask before pushing.
4. **Report** the tag, commit and the GitHub actions URL; do not claim the release is published until the user confirms the workflow passed.
