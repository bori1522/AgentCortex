# Changelog

All notable changes to the SOC context library are documented here.
Format: `## [vX.Y] - YYYY-MM-DD`

## [v1.0] - TBD
### Added
- Initial agent hierarchy: Tier 1, Tier 2, Tier 3, SOC Director
- Core subagents: Splunk, Okta, CrowdStrike, CloudTrail, Python Developer, Data Engineer, Context Engineer
- Core skills: Triage, IOC Extraction, Threat Hunting, MITRE Mapping, Data Pipeline Build, Code Review
- Core tools: Splunk MCP, Okta API, Jira API, VirusTotal, Internal SIEM Query
- Framework contracts: AGENT_FRAMEWORK, SUBAGENT_FRAMEWORK, SKILL_FRAMEWORK, TOOL_FRAMEWORK
- Slash commands: /contribute, /new_agent, /new_subagent, /new_skill, /new_tool
- CI pipeline: header contract validation, broken reference check
