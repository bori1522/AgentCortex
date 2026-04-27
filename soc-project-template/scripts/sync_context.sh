#!/usr/bin/env bash
# sync_context.sh — update the soc-context submodule to a new version
# Usage:
#   ./scripts/sync_context.sh              # update to latest on tracked branch
#   ./scripts/sync_context.sh context-v1.2 # pin to a specific release tag

set -euo pipefail

TARGET_REF="${1:-}"
SUBMODULE_PATH=".claude"

echo "→ Fetching latest soc-context..."
git submodule update --init --recursive "$SUBMODULE_PATH"

if [ -n "$TARGET_REF" ]; then
  echo "→ Pinning to $TARGET_REF"
  cd "$SUBMODULE_PATH"
  git fetch --tags origin
  git checkout "$TARGET_REF"
  cd ..
  git add "$SUBMODULE_PATH"
  git commit -m "chore(context): pin soc-context to $TARGET_REF"
  echo "✅ Pinned. Run 'git push' to apply."
else
  echo "→ Updating to latest on tracked branch"
  git submodule update --remote "$SUBMODULE_PATH"
  git add "$SUBMODULE_PATH"
  git commit -m "chore(context): update soc-context submodule"
  echo "✅ Updated. Run 'git push' to apply."
fi
