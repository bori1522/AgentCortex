# Skill Framework

## What is a Skill?
A skill is a reusable reasoning pattern. It is NOT tied to a specific data source.
Skills are portable — any agent or subagent can apply them.
A skill describes HOW to think about a problem, not WHERE to find the data.

## Skill Header Contract
Every skill file MUST include these sections:

  # Skill: <name>
  ## Purpose
  ## When to Apply
  ## Inputs Required
  ## Process
  ## Outputs
  ## Examples

## Skill Categories
- Detection Skills: Pattern recognition, anomaly identification
- Analysis Skills: Correlation, attribution, risk scoring
- Engineering Skills: Pipeline building, code review, schema design
- Communication Skills: Report writing, briefing, escalation formatting

## Adding a New Skill
Run: /new_skill
Skills must be generalizable. If it only works for one data source, it belongs
in that subagent's context section, not as a standalone skill.
