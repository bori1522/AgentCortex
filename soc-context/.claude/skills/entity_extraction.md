# Skill: Entity Extraction

## Purpose
Extract typed entities from a notable event, alert, or raw log record so they
can be enriched, scored, and used as pivot points across data sources.

## When to Apply
- During notable triage (extract entities from the notable payload)
- During RBA score updates (entities are the unit of risk)
- During cross-source pivoting (entities link Zeek → Windows → cloud)
- During threat hunting when starting from a single artifact

## Inputs Required
- A notable event, alert, or log record (raw or normalized)
- Optionally: schema hints if the input format is custom

## Process
1. Identify the canonical entity types relevant to SOC operations:
   - host (hostname, ComputerName, dest, src_host, dvc_host)
   - user (User, Account_Name, src_user, dest_user, email)
   - src_ip, dst_ip (id.orig_h, id.resp_h, src, dest, ip)
   - domain (query, host header, sni, server_name)
   - process_hash (MD5/SHA1/SHA256 in process or file telemetry)
   - process_name (ProcessName, image, executable)
   - email_address (sender, recipient, From, To)
2. Scan the input for fields matching each entity type
3. Normalize each entity:
   - hosts: lowercase, strip domain if internal
   - users: lowercase, strip domain prefix
   - IPs: validate, mark internal/external
   - domains: lowercase, strip trailing dot
   - hashes: uppercase, validate length
4. Deduplicate
5. Tag each entity with: type, value, source_field, confidence

## Outputs
Structured entity list:
  - type: [host | user | src_ip | dst_ip | domain | process_hash | process_name | email_address]
  - value: <normalized string>
  - source_field: <which input field it came from>
  - confidence: high (direct match) | medium (inferred) | low (regex match in free text)
  - is_internal: bool (for IPs and hosts)

## Examples
Input: notable event with fields:
  src=10.1.2.3, dest=8.8.8.8, user=DOMAIN\\jdoe, dest_host=external.example.com
Output:
  - type: src_ip, value: 10.1.2.3, source_field: src, confidence: high, is_internal: true
  - type: dst_ip, value: 8.8.8.8, source_field: dest, confidence: high, is_internal: false
  - type: user, value: jdoe, source_field: user, confidence: high
  - type: host, value: external.example.com, source_field: dest_host, confidence: high, is_internal: false
