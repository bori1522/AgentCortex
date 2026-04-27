#!/usr/bin/env python3
"""
validate_refs.py
Checks composition references in agent/subagent files resolve to actual files.
Skips FRAMEWORK files (which contain template placeholders like <n>.md).

Auto-detects context root:
  - Run from project repo root  → looks in .claude/
  - Run from soc-context root   → looks in . (repo root)
"""

import os
import re
import sys

REF_PATTERN = re.compile(r"- (agents|subagents|skills|tools)/(\S+\.md)")
PLACEHOLDER_PATTERN = re.compile(r"<[^>]+>")

# Only scan these subdirectories for .md files (avoids walking scripts/, README, etc.)
CONTENT_DIRS = ["agents", "subagents", "skills", "tools", "harness", "context", "commands"]


def find_context_dir():
    if os.path.isdir(".claude") and os.path.isfile(".claude/CLAUDE.md"):
        return ".claude"
    if os.path.isfile("CLAUDE.md") and os.path.isdir("agents"):
        return "."
    print("❌ Cannot locate context root. Run from project root or soc-context root.", file=sys.stderr)
    sys.exit(1)


CONTEXT_DIR = find_context_dir()

errors = []

for content_dir in CONTENT_DIRS:
    scan_root = os.path.join(CONTEXT_DIR, content_dir)
    if not os.path.isdir(scan_root):
        continue
    for root, dirs, files in os.walk(scan_root):
        for fname in files:
            if not fname.endswith(".md"):
                continue
            if "FRAMEWORK" in fname.upper():
                continue
            fpath = os.path.join(root, fname)
            with open(fpath) as f:
                for lineno, line in enumerate(f, 1):
                    for match in REF_PATTERN.finditer(line):
                        ref_str = match.group(0).lstrip("- ")
                        if PLACEHOLDER_PATTERN.search(ref_str):
                            continue
                        ref_path = os.path.join(CONTEXT_DIR, ref_str)
                        if not os.path.isfile(ref_path):
                            # Also check sourcetypes subdir for bare subagent refs
                            if "subagents/" in ref_str and "sourcetypes/" not in ref_str:
                                alt = os.path.join(
                                    CONTEXT_DIR, "subagents", "sourcetypes",
                                    os.path.basename(ref_str)
                                )
                                if os.path.isfile(alt):
                                    continue
                            errors.append(f"{fpath}:{lineno} → broken ref: {ref_str}")

if errors:
    print("❌ Broken composition references:")
    for e in errors:
        print(f"   {e}")
    sys.exit(1)
else:
    print("✅ All composition references valid.")
