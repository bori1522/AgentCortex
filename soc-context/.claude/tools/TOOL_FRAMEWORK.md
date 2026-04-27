# Tool Framework

## What is a Tool?
A tool is a concrete interface to an external system.
MCP servers, REST APIs, CLI wrappers, Python libraries — all tools.
Tools are used by subagents. Agents do not call tools directly.

## Tool Header Contract
Every tool file MUST include these sections:

  # Tool: <name>
  ## Type
  ## Connection
  ## Authentication
  ## Capabilities
  ## Usage Examples
  ## Known Limitations
  ## Owner

## Tool Governance
- Secrets NEVER go in tool files. Use env var references: $SPLUNK_TOKEN
- Tool files describe the interface, not the implementation
- If a tool changes its API, update the tool file and open a PR

## Adding a New Tool
Run: /new_tool
