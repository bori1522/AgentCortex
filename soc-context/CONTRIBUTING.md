# Contributing to soc-context

## Who Contributes What
| Role | Component | Branch prefix |
|------|-----------|---------------|
| Senior Cyber Analyst | agents/, skills/ | feat/agent/, feat/skill/ |
| Data Scientist | subagents/, skills/ | feat/subagent/, feat/skill/ |
| Platform Engineer | tools/, commands/ | feat/tool/ |
| Data Engineer | subagents/, tools/ | feat/subagent/, feat/tool/ |
| Software Engineer | tools/, subagents/ | feat/tool/, feat/subagent/ |

## Step-by-Step

### 1. Start from develop
```bash
git checkout develop
git pull origin develop
git checkout -b feat/<component-type>/<short-name>
```

### 2. Scaffold with Claude Code
Open Claude Code in the repo root and run:
```
/contribute
```
Follow the prompts. The command generates the file, validates composition,
and produces a commit + PR description.

### 3. Validate locally
```bash
./scripts/validate_context.sh
```
This checks: header contracts complete, no broken composition references,
no hardcoded credentials.

### 4. Commit and push
```bash
git add .claude/<component-type>/<filename>.md
git commit -m "feat(<component-type>): add <short description>"
git push origin feat/<component-type>/<short-name>
```

### 5. Open MR in GitLab
- Target branch: `develop`
- Use the MR template: `.gitlab/merge_request_templates/context_contribution.md`
- Assign reviewer: team lead or Context Owner

## PR Title Format
```
feat(subagent): add azure-sentinel analyst
fix(tool): correct splunk-mcp auth header
refactor(skill): clarify triage severity thresholds
```

## Header Contract Requirements
Every file must include all sections defined in its framework file.
Missing sections = MR blocked.

Framework files:
- `.claude/agents/AGENT_FRAMEWORK.md`
- `.claude/subagents/SUBAGENT_FRAMEWORK.md`
- `.claude/skills/SKILL_FRAMEWORK.md`
- `.claude/tools/TOOL_FRAMEWORK.md`

## Security Rules
- No credentials, tokens, passwords, or secrets in any file
- Reference env vars by name only: `$SPLUNK_TOKEN` not the value
- Violations block merge and trigger a security review

## Release Cycle
Merges to `develop` accumulate until the Context Owner cuts a release:
1. `develop` → MR → `main` (squash + release notes)
2. Tag: `git tag context-vX.Y && git push origin context-vX.Y`
3. Projects update their submodule pin at their own pace
