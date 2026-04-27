# Command: /new_subagent

When this command is invoked, do the following:

1. Ask: "What data source or domain does this subagent own?"
2. Ask: "What tools does it use? (list from tools/ folder or name new ones)"
3. Ask: "What skills does it apply? (list from skills/ folder)"
4. Ask: "What are 3-5 example prompts that invoke this subagent?"
5. Ask: "What data source context should be included? (indexes, schemas, quirks, noise)"
6. Generate the subagent file using the SUBAGENT_FRAMEWORK.md header contract
7. Write to: subagents/<name_snake_case>.md
8. Output the git commands to branch and commit:
   git checkout -b feat/subagent/<name>
   git add subagents/<name_snake_case>.md
   git commit -m "feat(subagent): add <name>"
9. Remind contributor: if new tools are referenced, also run /new_tool for each.
