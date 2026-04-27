# Command: /new_agent

When this command is invoked, do the following:

1. Ask: "What is the name and role of this agent?"
2. Ask: "Which subagents can this agent invoke? (list names or say 'all')"
3. Ask: "Which skills does this agent apply directly?"
4. Ask: "What does this agent produce as output?"
5. Generate the agent file using the AGENT_FRAMEWORK.md header contract
6. Write to: agents/<name_snake_case>.md
7. Output the git commands to branch and commit:
   git checkout -b feat/agent/<name>
   git add agents/<name_snake_case>.md
   git commit -m "feat(agent): add <name>"
8. Generate PR description:
   Title: feat(agent): add <name>
   Body: What this agent does, which subagents it uses, which skills it applies.
