#!/usr/bin/env bash
# sync_submodule.sh
# Run from a project repo root to update the soc-context submodule
# to the latest pinned tag or a specified version.
#
# Usage:
#   ./scripts/sync_submodule.sh              # pulls latest on tracked branch
#   ./scripts/sync_submodule.sh context-v1.2 # pins to specific tag

set -euo pipefail

TARGET_REF="${1:-}"
SUBMODULE_PATH=".claude"

echo "→ Updating soc-context submodule at $SUBMODULE_PATH"

git submodule update --init --recursive "$SUBMODULE_PATH"

if [ -n "$TARGET_REF" ]; then
  echo "→ Pinning to $TARGET_REF"
  cd "$SUBMODULE_PATH"
  git fetch --tags origin
  git checkout "$TARGET_REF"
  cd ..
  git add "$SUBMODULE_PATH"
  git commit -m "chore(context): pin soc-context to $TARGET_REF"
  echo "✅ Pinned and committed. Push to apply."
else
  echo "→ Pulling latest on tracked branch"
  git submodule update --remote "$SUBMODULE_PATH"
  git add "$SUBMODULE_PATH"
  git commit -m "chore(context): update soc-context submodule"
  echo "✅ Updated and committed. Push to apply."
fi
