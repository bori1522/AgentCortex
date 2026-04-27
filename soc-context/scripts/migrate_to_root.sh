#!/usr/bin/env bash
# migrate_to_root.sh
#
# Restructures soc-context so context files live at repo root instead of .claude/.
# This fixes the submodule nesting bug: when this repo is mounted as a git submodule
# at .claude/ in a project, Claude Code can find CLAUDE.md at .claude/CLAUDE.md
# instead of the broken .claude/.claude/CLAUDE.md path.
#
# Run from soc-context repo root on a clean working tree.
# Pre-requisite: git submodule (this IS the submodule source repo, run standalone).

set -euo pipefail

if [ ! -d ".claude" ]; then
  echo "❌ .claude/ not found. Run from soc-context repo root."
  exit 1
fi

if [ -n "$(git status --porcelain)" ]; then
  echo "❌ Working tree is not clean. Commit or stash changes first."
  exit 1
fi

echo "→ Promoting .claude/* to repo root..."

# Move content directories
for dir in agents subagents skills tools harness context commands; do
  if [ -d ".claude/$dir" ]; then
    git mv ".claude/$dir" "$dir"
    echo "  .claude/$dir → $dir/"
  fi
done

# Move top-level markdown files (CLAUDE.md etc.)
for f in .claude/*.md; do
  [ -f "$f" ] || continue
  base=$(basename "$f")
  if [ -f "$base" ]; then
    echo "  ⚠️  $base already exists at root — skipping (delete manually if stale)"
  else
    git mv "$f" "$base"
    echo "  $f → $base"
  fi
done

# Remove the now-empty .claude/ directory
if [ -d ".claude" ] && [ -z "$(ls -A .claude)" ]; then
  rmdir .claude
  git add -A
fi

git commit -m "refactor: promote .claude/* to repo root for correct submodule mounting

Fixes the .claude/.claude/ nesting bug. Context files now live at repo root.
When this repo is mounted as a git submodule at .claude/ in any project repo,
Claude Code reads .claude/CLAUDE.md correctly without nested paths.

Validation scripts now auto-detect whether they are running from the soc-context
root (CONTEXT_DIR=.) or from a project root (CONTEXT_DIR=.claude)."

echo ""
echo "✅ Migration complete."
echo "   Content is now at: agents/ subagents/ skills/ tools/ harness/ context/ commands/"
echo ""
echo "Next steps:"
echo "  1. python scripts/validate_contracts.py"
echo "  2. python scripts/validate_refs.py"
echo "  3. git push origin develop && open MR"
