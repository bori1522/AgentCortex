# Command: /new_tool

When this command is invoked, do the following:

1. Ask: "What is the tool name and type? (mcp_server | rest_api | cli | python_library)"
2. Ask: "What is the connection endpoint or import path?"
3. Ask: "What authentication method does it use? (reference env var names, never actual values)"
4. Ask: "What can this tool do? List 3-5 capabilities."
5. Ask: "Who owns/maintains this tool?"
6. Generate the tool file using the TOOL_FRAMEWORK.md header contract
7. Write to: tools/<name_snake_case>.md
8. Output the git commands to branch and commit:
   git checkout -b feat/tool/<name>
   git add tools/<name_snake_case>.md
   git commit -m "feat(tool): add <name>"
9. Remind: add the required env vars to your secrets management system.
   Document var names in the tool file — never actual values.
