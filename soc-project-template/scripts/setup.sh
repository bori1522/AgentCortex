#!/usr/bin/env bash
# setup.sh — one-command validation after cloning your soc-context fork.
# Run from your fork's root directory.

set -euo pipefail

echo "→ Checking Python 3..."
python3 --version || { echo "❌ Python 3 required. Install it and retry."; exit 1; }

echo "→ Running context validation..."
python3 scripts/validate_contracts.py
python3 scripts/validate_refs.py

echo ""
echo "✅ Setup complete."
echo "Context version: $(git describe --tags 2>/dev/null || git rev-parse --short HEAD)"
echo ""
echo "Next steps:"
echo "  1. Fill in .claude/context/environment.md  (Splunk URL, index names, tool endpoints)"
echo "  2. Fill in .claude/context/project.md       (scope, stakeholders, current engagement)"
echo "  3. Run: python3 scripts/survey.py --url https://<splunk>:8089 --token <token>"
echo "     This generates splunk-infra-seed.md — the data-source menu for all analysts"
echo "  4. Open this directory in Claude Code: claude ."
