---
name: test
description: Run chronos image tests (testimage) in QEMU. Use to validate a change or reproduce a failure.
---

# Test

Build first with skill `build`. Dev loop vs closing: see `AGENTS.md` "Definition of done".

```bash
source ./meta-chronos-distro/chronos-init-build-env
MACHINE=daytona bitbake chronos-image -c testimage
```

Add test suites in `build/conf/local.conf` (`:append` keeps the template's `unit_test`):

```bash
TEST_SUITES:append = " ping ssh parselogs"
```

Results: `build/tmp/log/oeqa/testresults.json`; detailed logs in `build/tmp/log/oeqa/`.

Run QEMU interactively to debug:

```bash
MACHINE=daytona runqemu chronos-image nographic
# Exit QEMU: Ctrl+A then X
```

Add custom runtime tests in `meta-chronos/lib/oeqa/runtime/cases/<name>.py`.

## Report

Machines tested, pass/fail counts per suite. Report **every** WARNING and ERROR, each classified:

- **ignore** — environmental noise (e.g. `runqemu during is_alive() test`, `tput: No value for $TERM`): does not affect results.
- **fix** — real failure or environment blocker: e.g. `TUN control device /dev/net/tun is not writable` → `sudo chmod 666 /dev/net/tun`; a failed test suite → report the case and log path.
- **skip** — test skipped (missing feature/privilege); a skip is not a pass.

Results: `build/tmp/log/oeqa/testresults.json`; logs in `build/tmp/log/oeqa/`. Never claim success you did not observe.
