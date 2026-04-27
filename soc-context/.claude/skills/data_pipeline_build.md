# Skill: Data Pipeline Build

## Purpose
Design and implement data pipelines for SOC data ingestion, normalization, and enrichment.
Produces documented, deployable pipeline code.

## When to Apply
- Adding a new data source to the SOC platform
- Normalizing a non-standard log format
- Building enrichment workflows
- Automating repetitive data transformation tasks

## Inputs Required
- Source system description (what it produces, format, volume, delivery method)
- Target system (Splunk index, S3, database)
- Schema requirements (OCSF preferred, custom if justified)
- Deployment target (Windmill, n8n, standalone)

## Process
1. Document the source: format, fields, volume, delivery method (push/pull)
2. Design normalization: map source fields to target schema
3. Identify enrichment opportunities: asset lookup, threat intel, geo-IP
4. Design error handling: what happens when source is unavailable or malformed?
5. Implement: write pipeline code for target platform
6. Document: update the relevant tool file and create/update subagent context

## Outputs
Pipeline code + schema mapping document + deployment instructions

## Examples
New source: Palo Alto firewall syslog
Output: Windmill flow that receives syslog, parses with regex, maps to OCSF network_activity schema,
enriches with internal asset DB, forwards to Splunk HEC index=network.
