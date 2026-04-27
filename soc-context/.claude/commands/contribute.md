# Command: /contribute

Universal contribution entry point. Routes to the correct /new_* command.

When this command is invoked, do the following:

1. Ask: "What type of component are you contributing?"
   Options: agent | subagent | skill | tool | context-update

2. Route based on answer:
   - agent → follow /new_agent flow
   - subagent → follow /new_subagent flow
   - skill → follow /new_skill flow
   - tool → follow /new_tool flow
   - context-update → ask what file needs updating, make the edit, commit

3. After generating the file and git commands, produce a PR description:

   PR Title: <type>(<component-type>): <short description>
   
   ## What this adds
   <1-2 sentence description>
   
   ## Component type
   [ ] Agent  [ ] Subagent  [ ] Skill  [ ] Tool  [ ] Context update
   
   ## Composition (if agent or subagent)
   Subagents used: <list>
   Skills used: <list>
   Tools used: <list>
   
   ## Testing
   Describe how you validated this works (example invocation, sample output)
   
   ## Checklist
   - [ ] Header contract complete (all required sections present)
   - [ ] No hardcoded credentials
   - [ ] Referenced components exist in the repo
   - [ ] Env vars documented (not values, just names)
