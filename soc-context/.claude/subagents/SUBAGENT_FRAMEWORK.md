# Subagent Framework

## What is a Subagent?
A subagent is a domain expert. One subagent per data source or technical domain.
It knows its data source deeply: schema, query language, quirks, noise patterns.
Subagents are invoked by agents. They do not orchestrate other subagents.

## Subagent Header Contract
Every subagent file MUST include these sections:

  # Subagent: <name>
  ## Identity
  ## Tools I Use
  ## Skills I Apply
  ## My Context
  ## What to Ask Me
  ## Output Format

## Subagent Types
- Data Source Subagents: Own a specific SIEM/tool (Splunk, Okta, CrowdStrike)
- Technical Domain Subagents: Own a skill domain (Python dev, data engineer)
- Meta Subagents: Operate on the framework itself (context_engineer)

## Adding a New Subagent
Run: /new_subagent
One subagent per data source. Do not combine multiple sources into one subagent.
