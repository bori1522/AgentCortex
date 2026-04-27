# SOC Context Engineering System

This is the soc-context library — the shared source of truth for all SOC
agent behavior. Every agent, subagent, skill, tool, and harness spec is
defined here as a Markdown file.

## What lives here

| Directory | Contents |
|-----------|----------|
| `.claude/agents/` | Agent definitions (Tier 1/2/3, data_router, notable_triage, soc_director) |
| `.claude/subagents/` | Data source experts (Splunk, Okta, CrowdStrike, CloudTrail, RBA engine) |
| `.claude/subagents/sourcetypes/` | Sourcetype specialists (Zeek, Sysmon, Windows Security) |
| `.claude/skills/` | Reusable analytical skills (triage, IOC extraction, threat hunting, MITRE mapping) |
| `.claude/tools/` | Tool connection specs (Splunk MCP, Okta API, Jira, VirusTotal) |
| `.claude/harness/` | Loop execution rules — bounds, confidence rubric, observability, error handling |
| `.claude/context/` | Team roster and environment config |
| `.claude/commands/` | Slash commands for adding new components |
| `scripts/` | Validation scripts (contracts, refs, credentials) |

## Architecture

The system uses a layered routing model with bounded execution:
1. **Tier 1/2/3 agents** receive alerts and run bounded investigation loops
2. **data_router** fans out to sourcetype specialists in parallel
3. **Sourcetype subagents** (zeek_conn, windows_security, etc.) are data specialists
4. **Data source subagents** (splunk_analyst, okta_analyst, etc.) handle broad queries
5. **notable_triage** + **rba_engine** handle ES notables and custom RBA
6. **harness/** governs how agents loop: bounded, traced, determinism-declared

## Rules

- If it's not in this repo, it doesn't exist
- Every loop is bounded (max_iterations, max_wall_time_seconds, max_tool_calls)
- Every iteration emits a trace event to Splunk
- No hardcoded credentials — always reference env vars

## Contributing

See `CONTRIBUTING.md`. Run `scripts/validate_contracts.py` before opening an MR.
To add a component, use the slash commands defined in `.claude/commands/`.
