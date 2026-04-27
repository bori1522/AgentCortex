#!/usr/bin/env python3
"""
credential_scan.py
Scans all .md files for patterns that look like real credentials.
Blocks on: tokens, passwords, private keys, hardcoded secrets.
Allows: env var references like $SPLUNK_TOKEN
"""

import os
import re
import sys

CONTEXT_DIR = ".claude"

# Patterns that indicate a real credential (not a reference)
CREDENTIAL_PATTERNS = [
    (re.compile(r'(?i)(password|passwd|pwd)\s*[:=]\s*["\']?\S{6,}'), "password assignment"),
    (re.compile(r'(?i)(api[_-]?key|apikey|token)\s*[:=]\s*["\']?[A-Za-z0-9+/]{20,}'), "hardcoded API key/token"),
    (re.compile(r'-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----'), "private key"),
    (re.compile(r'(?i)secret\s*[:=]\s*["\']?\S{8,}'), "hardcoded secret"),
    (re.compile(r'[A-Za-z0-9+/]{40,}={0,2}(?<!\$[A-Z_])'), "long base64 string (possible token)"),
]

# Patterns to ignore (safe references)
ALLOWLIST = [
    re.compile(r'\$[A-Z_][A-Z0-9_]+'),  # env var reference
    re.compile(r'<[^>]+>'),              # placeholder like <your-token>
    re.compile(r'\[fill in\]'),
]

errors = []

for root, dirs, files in os.walk(CONTEXT_DIR):
    for fname in files:
        if not fname.endswith(".md"):
            continue
        fpath = os.path.join(root, fname)
        with open(fpath) as f:
            for lineno, line in enumerate(f, 1):
                # Skip lines that are obviously env var references or placeholders
                if any(p.search(line) for p in ALLOWLIST):
                    continue
                for pattern, label in CREDENTIAL_PATTERNS:
                    if pattern.search(line):
                        errors.append(f"{fpath}:{lineno} → possible {label}")
                        break

if errors:
    print("❌ Potential credentials detected:")
    for e in errors:
        print(f"   {e}")
    print("\nUse env var references ($VAR_NAME) instead of hardcoded values.")
    sys.exit(1)
else:
    print("✅ No credentials detected.")
