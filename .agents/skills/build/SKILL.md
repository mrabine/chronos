---
name: build
description: Build a chronos image with bitbake for a given machine. Use to compile a change or fix build errors.
---

# Build

Dev loop vs closing: see `AGENTS.md` "Definition of done". Dev loop: `daytona` only. Closing: `daytona` and `tank`.

## Pre-flight

```bash
git submodule sync --recursive && git submodule update --init --recursive && git submodule status   # no leading '-' or '+'
source ./meta-chronos-distro/chronos-init-build-env
```

After a branch switch, a submodule that no longer exists on this branch leaves its directory behind, untracked (e.g. `poky/` from scarthgap): check `git -C <dir> status --porcelain` is empty, ask, then remove it. `.vscode/` (gitignored, generated once) can still point at it: remove `.vscode/` and source the build env again.

`build/conf/bblayers.conf` and `build/conf/local.conf` are gitignored: after a branch switch they can be stale from the other branch (e.g. `BBLAYERS` still pointing at a submodule that no longer exists on this branch, or `EXTRA_IMAGE_FEATURES` with the removed `debug-tweaks`). Symptom: the core layer is reported as an old series while the submodules are on HEAD's. Check both against `meta-chronos-distro/conf/templates/default/*.sample` and fix them before building.

On `Layer ... is not compatible with the core layer` / `bb.parse has no attribute ...`: mixed release series — align `openembedded-core/`, `meta-yocto/`, `bitbake/` and the submodules on HEAD's series (`git -C <dir> checkout <series>`), then `rm -rf build/tmp build/cache` (keep `build/downloads` and `build/sstate-cache`).

On `Fetcher failure: ... sstate:... .siginfo`: the sstate cache is inconsistent — `rm -rf build/sstate-cache` and rebuild (regenerable cache).

## Build

```bash
MACHINE=daytona bitbake chronos-image          # tank for ARM64
bitbake <recipe>                               # one recipe
bitbake -c <task> <recipe>                     # one task (listtasks to discover)
```

Artifacts: `build/tmp/deploy/images/<machine>/`.

## Report

Machines built. Report **every** WARNING and ERROR from the log, each classified:

- **ignore** — benign and justified; never silently drop one. Example: performance/filesystem warnings when building under WSL (e.g. slow I/O, `rename` across mounts); they don't affect the image.
- **fix** — build failure or environment blocker; give the first error in full plus the log path.
- **not verified** — missing host dependency: see the README, ask before installing.

Full log on failure: `build/tmp/log/...` / the console log you tee'd.
