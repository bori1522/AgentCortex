# SOC Intelligence Platform — Project Context

This repo is a SOC project built on the soc-context library.
The shared agent/subagent/tool/skill definitions live in `.claude/` (git submodule).
Project-specific extensions live in `.claude-local/`.

## Shared context (read these for full specs)

**Agents** — `.claude/agents/`
- `tier1_analyst.md` — first responder, alert triage, escalation to Tier 2
- `tier2_analyst.md` — senior analyst, threat validation, hunt initiation
- `tier3_analyst.md` — threat expert, confirmed incidents, response coordination
- `soc_director.md` — strategic oversight, regulatory, executive briefings
- `data_router.md` — routes questions to the right sourcetype specialist
- `notable_triage.md` — Splunk ES notable event triage + RBA analysis

**Subagents** — `.claude/subagents/`
- `splunk_analyst.md`, `okta_analyst.md`, `crowdstrike_analyst.md`, `cloud_trail_analyst.md`
- `rba_engine.md`, `python_developer.md`, `data_engineer.md`, `context_engineer.md`
- Sourcetype specialists: `.claude/subagents/sourcetypes/` (zeek_conn, zeek_http, zeek_ssl, zeek_dns, windows_security, sysmon_*)

**Tools** — `.claude/tools/`
- `splunk_mcp.md`, `okta_api.md`, `jira_api.md`, `virustotal.md`, `internal_siem_query.md`

**Skills** — `.claude/skills/`
- `triage.md`, `ioc_extraction.md`, `threat_hunting.md`, `mitre_mapping.md`
- `entity_extraction.md`, `risk_scoring.md`, `data_pipeline_build.md`, `code_review.md`

**Harness rules** — `.claude/harness/`
- All agent loops are bounded: max_iterations, max_wall_time_seconds, max_tool_calls
- Confidence scale 0.0–1.0 defined in `CONFIDENCE_RUBRIC.md`
- Every iteration emits a trace event (see `OBSERVABILITY.md`)

## Project-specific context

- Project scope and stakeholders: `.claude-local/context/project.md`
- Environment overrides (endpoints, indexes): `.claude-local/context/environment.md`

## Rules

- Never hardcode credentials — use environment variables
- No agent behavior lives outside this repo
- To add a project-specific agent/subagent/skill/tool: add it to `.claude-local/`
- To promote it to the shared library: open an MR on the soc-context repo
