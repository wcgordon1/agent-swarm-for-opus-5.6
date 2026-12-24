#!/bin/sh
# init.sh [project folder]: adds the swarm's documents and turn.sh. Never overwrites a file.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd)
project=${1:-.}
cd "$project"
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || { echo "Not a git repository: $(pwd). Run git init first." >&2; exit 1; }
if [ "$(git rev-parse --show-toplevel)" != "$(pwd -P)" ]; then
  echo "$(pwd -P) is inside another git repository, $(git rev-parse --show-toplevel). Name that folder, or run git init here first." >&2
  exit 1
fi
add() {
  if [ -e "$2" ]; then echo "kept   $2"; return; fi
  mkdir -p "$(dirname "$2")"
  cp "$1" "$2"
  echo "added  $2"
}
for f in AGENTS.md docs/PLAN.md docs/CONTRACTS.md docs/BAR.md docs/TEAM.md docs/STATUS.md; do
  add "$here/assets/project/$f" "$f"
done
add "$here/scripts/turn.sh" scripts/turn.sh
chmod +x scripts/turn.sh
mkdir -p docs/research
if [ ! -e CLAUDE.md ]; then echo '@AGENTS.md' > CLAUDE.md; echo "added  CLAUDE.md"
elif ! grep -q 'AGENTS.md' CLAUDE.md; then echo "check  CLAUDE.md does not point to AGENTS.md"; fi
if ! git check-ignore -q .claude/worktrees/x; then
  if [ -s .gitignore ] && [ -n "$(tail -c 1 .gitignore)" ]; then echo >> .gitignore; fi
  echo '.claude/worktrees/' >> .gitignore
  echo "added  .claude/worktrees/ to .gitignore"
fi
[ -e .worktreeinclude ] || echo "note   Builders need an ignored file such as .env.local? List it in .worktreeinclude. Never list production secrets."
