# Tool: Splunk MCP Server

## Type
mcp_server

## Connection
MCP Server URL: (set via $SPLUNK_MCP_URL)
Protocol: SSE or stdio depending on deployment

## Authentication
Token-based. Reference env var: $SPLUNK_TOKEN
Never hardcode tokens in this file or any other context file.

## Capabilities
- Run SPL searches against any accessible index
- Retrieve search job results
- List indexes and sourcetypes
- Get field extractions for a sourcetype
- Retrieve saved search definitions

## Usage Examples
Subagent invocation pattern:
  "Use splunk_mcp to run: index=endpoint earliest=-24h | stats count by host, user"
  "Use splunk_mcp to list all sourcetypes in index=network"

## Known Limitations
- Search timeout: 300s interactive, 3600s scheduled
- Max results returned per job: 10,000 (use pagination for larger sets)
- Real-time searches not supported via MCP
- Lookup table writes require elevated token

## Owner
Platform Engineering team
