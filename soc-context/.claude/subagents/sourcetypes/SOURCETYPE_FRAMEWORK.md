# Sourcetype Subagent Framework

## What is a Sourcetype Subagent?
A specialized data-source expert focused on ONE Splunk sourcetype (or a tightly
related family). Where `splunk_analyst.md` knows SPL broadly, a sourcetype subagent
knows the schema, fields, query patterns, and noise specific to that single
sourcetype. This is the "divide and conquer" layer.

**Sourcetype subagents answer questions about their data. They do NOT define
detections, score severity, or recommend response actions.** Detection logic
lives in skills (reusable reasoning patterns). Severity scoring lives in
`skills/triage.md`. This separation keeps sourcetype experts focused on what
they're best at: knowing their data deeply.

Examples:
- zeek_conn — TCP/UDP/ICMP connection records
- zeek_http — HTTP transactions
- zeek_ssl — SSL/TLS handshakes and certificates
- zeek_dns — DNS queries and responses
- pan_traffic — Palo Alto firewall traffic logs
- windows_security — Windows Security event logs (EventCode-aware)

## Header Contract
Every sourcetype subagent file MUST include these sections:

  # Sourcetype Subagent: <n>
  ## Identity
  ## Sourcetype
  ## Tools I Use
  ## Schema (Key Fields)
  ## Common Query Patterns
  ## Known Noise
  ## What to Ask Me
  ## Output Format

Notes:
- No "Skills I Apply" section — sourcetype subagents do not apply skills.
  Skills are applied by the agent that invoked the subagent (data_router,
  tier1_analyst, etc.) AFTER receiving the data.
- No "Common Detections" section — detections are not the job of a data expert.

## Composition Rules
- A sourcetype subagent ONLY queries data within its sourcetype
- It returns DATA — query results, schema info, field values, counts
- It does NOT score severity, attribute MITRE techniques, or recommend actions
- It is invoked BY data source subagents OR by the data_router agent
- Multiple sourcetype subagents can be invoked in parallel for cross-source queries

## Auto-Generation
The script `scripts/discover_sourcetypes.py` surveys the connected Splunk instance,
extracts top sourcetypes by volume, samples their schemas, and generates stub
subagent files in this folder. Stubs require analyst review before merging.

## Adding a New Sourcetype Subagent
Run: /new_sourcetype_subagent in Claude Code
OR run the discovery script and refine the generated stub.
