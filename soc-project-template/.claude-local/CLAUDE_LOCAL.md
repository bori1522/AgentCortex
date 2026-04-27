# CLAUDE_LOCAL — Project Extension Layer

## How This Works
Claude Code loads context in this order:
1. `.claude/CLAUDE.md` — shared soc-context library (submodule)
2. `.claude-local/CLAUDE_LOCAL.md` — this file, project-specific extensions

Anything in `.claude-local/` EXTENDS or OVERRIDES the shared library.
The shared library is never modified directly in a project repo.

## Extension Rules
- To ADD a new agent/subagent/skill/tool only needed for this project: add it here
- To OVERRIDE a shared component (e.g., different Splunk endpoint): add the override file here
- To ADD project-specific context (stakeholders, env, scope): add to context/

## Active Project Extensions

### Project-Specific Agents
(none yet — add as needed)

### Project-Specific Subagents
(none yet — add as needed)

### Project-Specific Skills
(none yet — add as needed)

### Project-Specific Tools
(none yet — add as needed)

### Project Context
- context/project.md         ← fill in: project identity and scope
- context/environment.md     ← fill in: endpoint overrides for this project

## Promoting to soc-context
When a local component proves generally useful:
1. Copy to your soc-context clone
2. Open an MR on soc-context develop branch
3. After merge and release, delete the local version
4. Update the submodule pin to the new tag
