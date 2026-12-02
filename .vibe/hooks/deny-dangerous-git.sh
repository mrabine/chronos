#!/bin/sh
# pre_tool hook: deny dangerous git commands. Reads the hook payload JSON on stdin.
# POSIX only (no jq): if the command cannot be extracted, fail closed (deny).
payload=$(cat)
cmd=$(printf '%s' "$payload" | sed -n 's/.*"tool_input"[^}]*"command"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')

deny() { printf '{"decision":"deny","reason":"%s"}\n' "$1"; exit 0; }

[ -n "$cmd" ] || deny "could not parse tool_input.command; denied by project hook"

# Tokenize on whitespace (handles multiple spaces/tabs); scan for token pairs.
has_git_push=0; has_git_merge=0; has_gh_pr_merge=0; force=0; to_main=0
prev1=""; prev2=""
for tok in $cmd; do
  [ "$prev1" = "git" ] && [ "$tok" = "push" ] && has_git_push=1
  [ "$prev1" = "git" ] && [ "$tok" = "merge" ] && has_git_merge=1
  [ "$prev2" = "gh" ] && [ "$prev1" = "pr" ] && [ "$tok" = "merge" ] && has_gh_pr_merge=1
  case "$tok" in
    -f|--force|--force-with-lease|+*) force=1 ;;
    main|*:main|HEAD:main|refs/heads/main) to_main=1 ;;
  esac
  prev2="$prev1"; prev1="$tok"
done

[ "$has_git_push" = 1 ] && [ "$force" = 1 ] && deny "force-push is forbidden (AGENTS.md: never force-push)"
[ "$has_git_push" = 1 ] && [ "$to_main" = 1 ] && deny "push to main is forbidden (AGENTS.md: never push to main)"
[ "$has_git_merge" = 1 ] && deny "git merge is forbidden (AGENTS.md: never merge)"
[ "$has_gh_pr_merge" = 1 ] && deny "gh pr merge is forbidden (AGENTS.md: never merge)"
exit 0
