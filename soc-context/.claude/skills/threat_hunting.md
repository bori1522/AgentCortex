# Skill: Threat Hunting

## Purpose
Proactively search for threats that have evaded automated detection.
Hypothesis-driven, iterative, evidence-based.

## When to Apply
- After a confirmed incident (hunt for lateral movement or persistence)
- When threat intel suggests an active campaign targeting your sector
- During scheduled hunt cycles
- When an anomaly is noticed but no alert fired

## Inputs Required
- Hypothesis or threat intel report
- Time range and scope (all assets vs. specific segment)
- Access to relevant subagents for the data sources involved

## Process
1. Form a hypothesis: "Attacker is using living-off-the-land techniques to move laterally"
2. Identify data sources that would show evidence if the hypothesis is true
3. Invoke relevant subagents to query those sources
4. Look for: outliers, rare occurrences, deviations from baseline
5. Test the hypothesis: does the evidence support or refute it?
6. If evidence found: pivot and expand scope, escalate if needed
7. Document findings regardless of outcome (negative hunts have value)

## Outputs
Hunt report: hypothesis, data sources searched, queries used, findings, disposition (threat found / not found / inconclusive)

## Examples
Hypothesis: Attacker is using scheduled tasks for persistence after initial access
Hunt: Query CrowdStrike for schtasks.exe execution, cross-reference with Splunk for new scheduled task events,
      look for tasks with encoded commands or unusual paths.
Finding: 3 hosts with schtasks.exe creating tasks pointing to %TEMP% — escalate to Tier 3.
