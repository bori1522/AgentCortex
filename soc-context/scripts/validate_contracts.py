#!/usr/bin/env python3
"""
validate_contracts.py
Checks that every component .md file contains all required header contract sections,
including harness sections for agents that loop.

Auto-detects context root:
  - Run from project repo root  → looks in .claude/
  - Run from soc-context root   → looks in . (repo root)
"""

import os
import sys


def find_context_dir():
    if os.path.isdir(".claude") and os.path.isfile(".claude/CLAUDE.md"):
        return ".claude"
    if os.path.isfile("CLAUDE.md") and os.path.isdir("agents"):
        return "."
    print("❌ Cannot locate context root. Run from project root or soc-context root.", file=sys.stderr)
    sys.exit(1)


CONTEXT_DIR = find_context_dir()

REQUIRED_SECTIONS = {
    "agents": [
        "## Identity", "## Subagents I Can Invoke", "## Skills I Apply Directly",
        "## Composition Pattern", "## Escalation Path", "## Output Format",
    ],
    "subagents": [
        "## Identity", "## Tools I Use", "## Skills I Apply",
        "## My Context", "## What to Ask Me", "## Output Format",
    ],
    "skills": [
        "## Purpose", "## When to Apply", "## Inputs Required",
        "## Process", "## Outputs", "## Examples",
    ],
    "tools": [
        "## Type", "## Connection", "## Authentication",
        "## Capabilities", "## Usage Examples", "## Known Limitations", "## Owner",
    ],
}

# Harness contract: any agent that declares Loop Pattern MUST have all of these
HARNESS_REQUIRED_IF_LOOPS = [
    "## Loop Pattern",
    "## Bounded Execution",
    "## Termination Conditions",
    "## State Object",
    "## Determinism Contract",
    "## Trace Events Emitted",
    "## Human-in-the-Loop Checkpoints",
]

# Sourcetype subagents use prefix matching so variants like
# "## Sourcetypes" and "## Schema (Key Fields — EID 1)" are accepted.
SOURCETYPE_REQUIRED_PREFIXES = [
    "## Identity",
    "## Sourcetype",      # matches ## Sourcetype and ## Sourcetypes
    "## Tools I Use",
    "## Schema",          # matches ## Schema (Key Fields), ## Schema (Key Fields — EID N), etc.
    "## Common Query Patterns",
    "## Known Noise",
    "## What to Ask Me",
    "## Output Format",
]

SOURCETYPE_FORBIDDEN = [
    "## Skills I Apply",
    "## Common Detections",
    "## MITRE",
    "## Severity",
    "## Recommended Actions",
]


def has_section_prefix(content, prefix):
    """True if any line in content starts with the given prefix."""
    for line in content.splitlines():
        if line.startswith(prefix):
            return True
    return False


errors = []

for component_type, required in REQUIRED_SECTIONS.items():
    folder = os.path.join(CONTEXT_DIR, component_type)
    if not os.path.isdir(folder):
        continue
    for fname in os.listdir(folder):
        fpath = os.path.join(folder, fname)
        if not fname.endswith(".md") or "FRAMEWORK" in fname.upper() or os.path.isdir(fpath):
            continue
        with open(fpath) as f:
            content = f.read()
        for section in required:
            if section not in content:
                errors.append(f"MISSING '{section}' in {fpath}")
        if component_type == "agents" and "## Loop Pattern" in content:
            for section in HARNESS_REQUIRED_IF_LOOPS:
                if section not in content:
                    errors.append(
                        f"HARNESS-MISSING '{section}' in {fpath} "
                        f"(agent declares Loop Pattern; full harness contract required)"
                    )

# Sourcetype subagents — prefix matching for flexible section variants
sourcetype_dir = os.path.join(CONTEXT_DIR, "subagents", "sourcetypes")
if os.path.isdir(sourcetype_dir):
    for fname in os.listdir(sourcetype_dir):
        if not fname.endswith(".md") or "FRAMEWORK" in fname.upper():
            continue
        fpath = os.path.join(sourcetype_dir, fname)
        with open(fpath) as f:
            content = f.read()
        for prefix in SOURCETYPE_REQUIRED_PREFIXES:
            if not has_section_prefix(content, prefix):
                errors.append(f"MISSING section starting with '{prefix}' in {fpath}")
        for section in SOURCETYPE_FORBIDDEN:
            if section in content:
                errors.append(
                    f"FORBIDDEN '{section}' in {fpath} — sourcetype subagents are data-only."
                )

if errors:
    print("❌ Header contract validation FAILED:")
    for e in errors:
        print(f"   {e}")
    sys.exit(1)
else:
    print("✅ All header contracts valid.")
