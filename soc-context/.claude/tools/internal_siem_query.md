# Tool: Internal SIEM Query Interface

## Type
python_library

## Connection
Import: from soc_platform.siem import query
Requires: SOC platform Python lib installed in environment

## Authentication
Service account credentials via: $SOC_SIEM_CLIENT_ID, $SOC_SIEM_CLIENT_SECRET

## Capabilities
- Abstraction layer over Splunk for common SOC query patterns
- Pre-built query templates for common detection patterns
- Automatic time range normalization
- Result caching for repeated queries within a session
- Multi-index fan-out queries

## Usage Examples
"Use internal_siem_query to run the lateral_movement_template for host X"
"Use internal_siem_query to fan out this search across all indexes"

## Known Limitations
- Only covers pre-built query templates — use splunk_mcp for ad-hoc SPL
- Cache TTL: 5 minutes
- Not available outside the SOC platform runtime environment

## Owner
SOC Engineering team
