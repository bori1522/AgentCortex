# Command: /new_skill

When this command is invoked, do the following:

1. Ask: "What reasoning pattern does this skill encode?"
2. Ask: "What are the conditions that trigger this skill?"
3. Ask: "What inputs does it require?"
4. Ask: "Describe the step-by-step process"
5. Ask: "What does this skill produce as output?"
6. Validate: is this skill generalizable (not tied to one data source)?
   If tied to one source, redirect: "This sounds like subagent context. Add it to the relevant subagent file instead."
7. Generate the skill file using the SKILL_FRAMEWORK.md header contract
8. Write to: skills/<name_snake_case>.md
9. Output the git commands to branch and commit:
   git checkout -b feat/skill/<name>
   git add skills/<name_snake_case>.md
   git commit -m "feat(skill): add <name>"
