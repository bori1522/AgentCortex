# Skill: IOC Extraction

## Purpose
Extract indicators of compromise (IOCs) from raw event data, alerts, or investigation findings.
Produces a structured IOC list for enrichment, blocking, and sharing.

## When to Apply
- After triage identifies a non-FP alert
- When processing threat intelligence reports
- During active incident investigation

## Inputs Required
- Raw event data, alert text, or analyst notes
- Context about what type of incident is suspected

## Process
1. Scan for network indicators: IPs, domains, URLs, port/protocol combos
2. Scan for host indicators: file hashes (MD5/SHA256), file names, registry keys, process names
3. Scan for identity indicators: usernames, email addresses, account IDs
4. Scan for behavioral indicators: command-line patterns, parent-child process chains
5. Tag each IOC with: type, value, confidence (high/medium/low), context
6. Deduplicate and normalize (lowercase domains, uppercase hashes)

## Outputs
Structured IOC list:
  - type: [ip | domain | url | hash | filename | username | cmdline]
  - value: <the indicator>
  - confidence: [high | medium | low]
  - context: <where this was observed>

## Examples
Input: Alert shows powershell.exe spawning from winword.exe, downloading from 192.168.99.1:4444
Output:
  - type: ip, value: 192.168.99.1, confidence: high, context: C2 callback from macro execution
  - type: cmdline, value: powershell.exe -enc <base64>, confidence: high, context: encoded PS from Word
  - type: process, value: winword.exe > powershell.exe, confidence: high, context: suspicious parent-child
