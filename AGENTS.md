# AGENTS.md

**chronos**: Yocto-based Linux distribution with a PREEMPT_RT real-time kernel (mainline since 6.18) for real-time applications. Layers: `meta-chronos`, `meta-chronos-bsp`, `meta-chronos-distro`; machines `daytona` (x86_64) and `tank` (ARM64).

## Build and test

Initialize the build environment first (each new terminal):

```bash
source ./meta-chronos-distro/chronos-init-build-env
```

Build an image:

```bash
MACHINE=daytona bitbake chronos-image
```

Run image tests in QEMU:

```bash
MACHINE=daytona bitbake chronos-image -c testimage
```

Build artifacts land in `build/tmp/deploy/images/<machine>/`. Test results in `build/tmp/log/oeqa/`.

## Agent files

Skills in `.agents/skills/<name>/SKILL.md`: build, test, create-pr, release; `<scratchpad>` in them is a temporary directory outside the repository.

Changes to `AGENTS.md` and `.agents/` keep them tool-agnostic and short; `.vibe/` is Vibe only (hooks.toml/agents TOML), `.claude/` and `CLAUDE.md` Claude Code only.

## Definition of done

- **Dev loop**: source the build env, `MACHINE=daytona bitbake chronos-image`, run the relevant test only, once the batch is reviewed (not after each edit). No `tank` builds, no `testimage` on every change. Renames: diff only. Design still moving: code and recipes only.
- **Closing** (once, when the user says ready to merge), `daytona` and `tank`: scope limited to the request; tests added; `chronos-image` builds clean; `testimage` passes; `README.md` updated if affected, else say none needed.

Report machines built, test results and README status; never call a partial pass done. A missing tool: ask before installing (`sudo` if justified), else give the command with the `! ` prefix, and report the item **not verified**.

## Working agreements

- English for code, comments, commits, PRs, docs and branches.
- Brief answers. Change only what was requested; extras as separate proposals.
- If instructions are unclear or ambiguous, ask for clarification instead of guessing; never infer intent on something that changes the result.
- Show one diff at a time; edit only after an explicit yes covering that diff ("ok" after an either/or question is not a choice). Reading, building, measuring and scratchpad work need no approval.
- Yocto conventions: recipes in `meta-chronos*/recipes-*/`, classes in `meta-chronos*/classes/`, conf in `meta-chronos*/conf/`. Follow the neighbouring recipe's style (SRC_URI, do_install, FILES, PACKAGES).
- Prefer existing classes (`image`, `kernel`, `features`) over custom shell; keep recipes minimal and declarative.
- Ask before any state-changing git command (except `<scratchpad>` worktrees) and each PR (skill `create-pr`); read-only ones are fine. Never force-push, push to `main` or merge.
- Never edit `build/` or submodule directories (`bitbake/`, `openembedded-core/`, `meta-yocto/`, `meta-openembedded/`, `meta-clang/`, `meta-dpdk/`) directly.
