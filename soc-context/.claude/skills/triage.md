# Skill: Triage

## Purpose
Rapidly assess an alert or event to determine severity, urgency, and disposition.
Produces a consistent severity score and recommended action.

## When to Apply
- On any incoming alert before investigation begins
- When an escalation arrives from a lower tier
- When prioritizing a queue of unworked alerts

## Inputs Required
- Alert or event data (raw or normalized)
- Asset context (is the affected host/user high-value?)
- Historical context (has this fired before? was it FP?)

## Process
1. Identify the event type and data source
2. Check asset criticality (critical / high / medium / low)
3. Check historical disposition for this alert rule (FP rate)
4. Assess indicator novelty (new IP? new user? new process?)
5. Score severity: Critical / High / Medium / Low / Informational
6. Assign disposition: Close (FP) / Monitor / Escalate / Respond

## Severity Scoring Criteria
- Critical: confirmed malicious + critical asset OR active exfiltration/ransomware
- High: strong indicators + high-value asset OR confirmed malicious on standard asset
- Medium: moderate indicators, context needed, or known-noisy rule
- Low: weak indicators, likely FP, no critical assets involved
- Informational: telemetry with no threat signal, useful for hunting context only

## Outputs
Severity score, disposition, and 1-2 sentence rationale.

## Examples
Input: Failed MFA x3 for service account on weekend from foreign IP
Output: High — anomalous auth pattern for service account + off-hours + foreign IP. Escalate to Tier 2.

Input: Scheduled task creation on backup server at 2am
Output: Low — known noise source (backup server). Close as expected behavior.
