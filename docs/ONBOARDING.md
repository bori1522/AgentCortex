# New Team Member Onboarding

## Step 1: Get access
Request access to the GitLab group: `gitlab.internal/soc/`
Role needed: Developer on `soc-context` (to open MRs from your fork).

## Step 2: Fork and clone

```bash
# Fork in GitLab UI: soc/soc-context → Fork → your namespace

git clone git@gitlab.internal:<your-namespace>/soc-context.git
cd soc-context
git remote add upstream git@gitlab.internal:soc/soc-context.git
```

This single repo is your workspace. It contains:
- `.claude/` — the full context library (agents, subagents, skills, tools, harness)
- `scripts/` — validation and environment discovery tools
- `.gitlab-ci.yml` — CI that validates every change you make

## Step 3: Validate and configure

```bash
python3 scripts/validate_contracts.py
python3 scripts/validate_refs.py
```

Fill in your project context:
- `.claude/context/environment.md` — Splunk URL, index names, tool endpoints
- `.claude/context/project.md` — current engagement scope and stakeholders

Generate the data-source menu for your Splunk environment:
```bash
python3 scripts/survey.py --url https://<splunk>:8089 --token <token>
```
This writes `splunk-infra-seed.md` — a map of which indexes and sourcetypes exist
in your environment. All analysts read this file to know where to query.

## Step 4: Open in Claude Code

```bash
claude .
```
Claude Code reads `.claude/CLAUDE.md` automatically. The full agent system is ready.

## Step 5: Make your first contribution

Read `.claude/CONTRIBUTING.md`. In Claude Code run `/contribute` and follow the prompts.

Good first contributions:
- **Analyst** → a new skill file (`skills/`)
- **Platform engineer** → a new tool definition (`tools/`)
- **Data engineer** → a new sourcetype subagent (`subagents/sourcetypes/`)

## Step 6: Contribute back and stay in sync

When something you built in your fork is useful to the whole team:
1. Push a branch to your fork
2. Open MR from your fork → `soc-context` develop
3. CI runs automatically

When the team releases new context:
```bash
./scripts/sync_upstream.sh          # or: sync_upstream.sh context-v1.2
```

## Key files to read (in order)
1. `.claude/CLAUDE.md`
2. `.claude/agents/AGENT_FRAMEWORK.md`
3. `.claude/subagents/SUBAGENT_FRAMEWORK.md`
4. `.claude/skills/SKILL_FRAMEWORK.md`
5. `.claude/tools/TOOL_FRAMEWORK.md`
6. `.claude/CONTRIBUTING.md`
