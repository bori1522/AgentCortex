# SOC GitLab Group Structure

## Group Layout
```
gitlab.internal/soc/
├── soc-context                     ← upstream shared library (THE source of truth)
│   ├── .claude/                    ← full context library
│   │   ├── CLAUDE.md               ← Claude Code entry point
│   │   ├── agents/
│   │   ├── subagents/
│   │   ├── skills/
│   │   ├── tools/
│   │   ├── harness/
│   │   ├── commands/
│   │   └── context/
│   │       ├── team_roster.md      ← maintained upstream
│   │       ├── environment.md      ← template only; each fork fills in their own
│   │       └── project.md          ← template only; each fork fills in their own
│   ├── scripts/                    ← validation + discovery tools
│   └── .gitlab-ci.yml              ← CI validates every MR
│
└── <analyst-ns>/soc-context        ← per-analyst or per-team fork
    ├── .claude/                    ← inherited + project-specific context
    │   └── context/
    │       ├── environment.md      ← fork's Splunk URL, index names, endpoints
    │       └── project.md          ← current engagement scope and stakeholders
    └── scripts/                    ← same tools, synced from upstream
```

Claude Code opens the fork root and reads `.claude/CLAUDE.md` automatically.
No submodules. No separate project repos.

## Repo Roles

### soc-context (upstream)
- Owned by: SOC Director (Context Owner)
- Protected branches: `main` (1 approval + CI), `develop` (CI)
- Release cadence: periodic, tagged `context-vX.Y`
- Who contributes: all analysts, via MR from their fork to `develop`

### Analyst / team forks
- One fork per analyst workstation or per SOC sub-team
- Project-specific files live in `.claude/context/` within the fork
- All shared content is inherited from upstream and kept in sync via `sync_upstream.sh`
- CI pipeline runs on the fork too (catches broken contributions before MR)

## Fork Workflow

### First-time setup (new analyst)
```bash
# Fork in GitLab UI: soc/soc-context → Fork → your namespace
git clone git@gitlab.internal:<your-ns>/soc-context.git
cd soc-context
git remote add upstream git@gitlab.internal:soc/soc-context.git
./scripts/setup.sh
# Fill in .claude/context/environment.md and .claude/context/project.md
python3 scripts/survey.py --url https://<splunk>:8089 --token <token>
claude .
```

### Syncing to a new upstream release
```bash
./scripts/sync_upstream.sh context-v1.2
git push origin main
```

### Contributing a new component
```bash
git checkout -b feat/agent/new-hunt-agent
# create .claude/agents/new_hunt_agent.md
python3 scripts/validate_contracts.py
python3 scripts/validate_refs.py
git push origin feat/agent/new-hunt-agent
# Open MR from fork → soc-context develop
```

## Branch Protection Settings (GitLab)

### soc-context: main
- Allowed to merge: Maintainers (Context Owner)
- Allowed to push: No one (MR only)
- Require MR approval: 1
- Require CI to pass: yes
- No force push

### soc-context: develop
- Allowed to merge: Developers + Maintainers
- Allowed to push: No one (MR only)
- Require CI to pass: yes

### Analyst forks: main
- Analyst manages their own fork's protection
- Recommended minimum: require CI to pass before merging to main
