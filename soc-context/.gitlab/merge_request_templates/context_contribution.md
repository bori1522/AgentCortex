## What this adds
<!-- 1-2 sentences: what problem does this solve or capability does it add? -->

## Component type
- [ ] Agent
- [ ] Subagent
- [ ] Skill
- [ ] Tool
- [ ] Context update (team roster, environment, playbook)
- [ ] Framework update (header contracts, commands)

## Composition (agents and subagents only)
**Subagents used:**
- subagents/...

**Skills used:**
- skills/...

**Tools used:**
- tools/...

## Validation
- [ ] Ran `./scripts/validate_context.sh` locally — passes
- [ ] Header contract complete (all required sections present)
- [ ] No hardcoded credentials — env var references only
- [ ] All referenced components exist in the repo
- [ ] New env var names documented in the tool/subagent file

## Testing
<!-- How did you validate this works? Include example invocation and sample output. -->

## Upgrade notes
<!-- Does this change affect existing agents/subagents? Note breaking changes. -->
