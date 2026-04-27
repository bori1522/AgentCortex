# SOC Context Engineering System
# Root Context File

## Purpose
This is the master context file for the SOC intelligence platform.
All agents, subagents, skills, tools, and harness specifications are defined
in this repository. If it's not in this repo, it doesn't exist.

## Architecture: Divide and Conquer + Bounded Loops
The system uses a layered routing model with a harness for iterative work:
1. **Tier 1/2/3 agents** receive alerts and run bounded investigation loops
2. **data_router** agent fans out to sourcetype experts in parallel
3. **Sourcetype subagents** (zeek_conn, etc.) are deep data specialists
4. **Data source subagents** (splunk_analyst, etc.) handle broad queries
5. **notable_triage** + **rba_engine** handle ES notables and custom RBA
6. **harness/** governs HOW agents loop: bounded execution, state schemas,
   structured tracing to Splunk, confidence rubric, error handling

## How to Load This Context
Claude Code reads this file first. It then loads referenced framework files.
All composition is declared explicitly — no implicit behavior.

## Framework Files (load in order)
1. agents/AGENT_FRAMEWORK.md
2. subagents/SUBAGENT_FRAMEWORK.md
3. subagents/sourcetypes/SOURCETYPE_FRAMEWORK.md
4. skills/SKILL_FRAMEWORK.md
5. tools/TOOL_FRAMEWORK.md
6. harness/HARNESS_FRAMEWORK.md
7. harness/OBSERVABILITY.md
8. harness/CONFIDENCE_RUBRIC.md
9. harness/ERROR_HANDLING.md

## Active Agents
- agents/tier1_analyst.md
- agents/tier2_analyst.md
- agents/tier3_analyst.md
- agents/soc_director.md
- agents/data_router.md
- agents/notable_triage.md

## Active Subagents (Data Sources)
- subagents/splunk_analyst.md
- subagents/okta_analyst.md
- subagents/crowdstrike_analyst.md
- subagents/cloud_trail_analyst.md
- subagents/python_developer.md
- subagents/data_engineer.md
- subagents/context_engineer.md
- subagents/rba_engine.md

## Active Subagents (Sourcetype Specialists)
- subagents/sourcetypes/zeek_conn.md
- subagents/sourcetypes/zeek_http.md
- subagents/sourcetypes/zeek_ssl.md
- subagents/sourcetypes/zeek_dns.md
- subagents/sourcetypes/windows_security.md

## Active Skills
- skills/triage.md
- skills/ioc_extraction.md
- skills/threat_hunting.md
- skills/mitre_mapping.md
- skills/data_pipeline_build.md
- skills/code_review.md
- skills/entity_extraction.md
- skills/risk_scoring.md

## Active Tools
- tools/splunk_mcp.md
- tools/okta_api.md
- tools/jira_api.md
- tools/virustotal.md
- tools/internal_siem_query.md

## Harness Specifications
- harness/HARNESS_FRAMEWORK.md         ← the harness contract
- harness/OBSERVABILITY.md             ← Splunk trace events spec
- harness/CONFIDENCE_RUBRIC.md         ← shared confidence scale
- harness/ERROR_HANDLING.md            ← retry, idempotency, circuit breakers
- harness/loop_patterns/INVESTIGATION_LOOP.md
- harness/loop_patterns/HUNT_LOOP.md
- harness/loop_patterns/NOTABLE_TRIAGE_LOOP.md
- harness/state_schemas/investigation_state.md
- harness/state_schemas/hunt_state.md
- harness/state_schemas/notable_state.md

## Team Context
- context/team_roster.md
- context/environment.md

## Slash Commands
- commands/contribute.md
- commands/new_agent.md
- commands/new_subagent.md
- commands/new_sourcetype_subagent.md
- commands/new_skill.md
- commands/new_tool.md

## Discovery Tooling
- scripts/discover_sourcetypes.py

## The One Rule
If it's not in this repo, it doesn't exist.
No agent behavior lives in prompt boxes, notebook cells, or Slack messages.

## The Second Rule (harness)
Every loop is bounded. Every iteration emits a trace event. Every state change
is recorded. No agent runs unbounded; no decision is opaque.
