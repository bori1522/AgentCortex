#!/usr/bin/env bash
# sync_upstream.sh — pull latest context, scripts, and CI from soc-context upstream.
# Run from your fork's root directory.
#
# Usage:
#   ./scripts/sync_upstream.sh           # merge latest upstream/main
#   ./scripts/sync_upstream.sh context-v1.2  # merge a specific release tag

set -euo pipefail

TARGET="${1:-}"

echo "→ Fetching from upstream..."
git fetch upstream

if [ -n "$TARGET" ]; then
  echo "→ Merging tag $TARGET..."
  git merge "$TARGET" --no-edit
else
  echo "→ Merging upstream/main..."
  git merge upstream/main --no-edit
fi

echo "→ Running validation after sync..."
python3 scripts/validate_contracts.py
python3 scripts/validate_refs.py

echo ""
echo "✅ Synced."
echo "If you had conflicts in .claude/context/ files, your project-specific"
echo "content was preserved — resolve any conflicts and commit."
