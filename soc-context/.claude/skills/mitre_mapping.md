# Skill: MITRE ATT&CK Mapping

## Purpose
Map observed attacker behaviors to MITRE ATT&CK tactics, techniques, and sub-techniques.
Provides structured attribution for reporting, detection gap analysis, and response prioritization.

## When to Apply
- During or after any investigation with confirmed or suspected malicious activity
- When writing detection rules (map what you're detecting)
- When producing incident reports
- When analyzing threat intel

## Inputs Required
- Observed behaviors, events, or artifacts from investigation
- Context about the attack stage (initial access, execution, persistence, etc.)

## Process
1. Identify the behavior: what did the attacker DO?
2. Map to Tactic first (the "why"): TA0001-TA0043
3. Map to Technique (the "how"): T####
4. Identify sub-technique if applicable: T####.###
5. Note confidence: confirmed (direct evidence) vs. inferred (behavioral pattern)
6. Check for multiple techniques (most attacks use several)

## Key Tactic Reference
- TA0001 Initial Access | TA0002 Execution | TA0003 Persistence
- TA0004 Privilege Escalation | TA0005 Defense Evasion | TA0006 Credential Access
- TA0007 Discovery | TA0008 Lateral Movement | TA0009 Collection
- TA0010 Exfiltration | TA0011 Command and Control | TA0040 Impact

## Outputs
Structured mapping: Tactic > Technique > Sub-technique > Confidence > Evidence

## Examples
Behavior: PowerShell execution with encoded command from Word macro
Mapping:
  - TA0002 Execution > T1059.001 PowerShell > confirmed (process telemetry)
  - TA0001 Initial Access > T1566.001 Spearphishing Attachment > inferred (Word as parent)
