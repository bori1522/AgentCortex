# soc-project-template

**Reference layout for SOC analyst workspaces.**

Analysts work from a **fork of `soc-context`**, not a separate project repo.
Forking gives you the full context library, the validation scripts, and the CI
pipeline in one repo — and you can sync all of it from upstream when anything changes.

This template shows which project-specific files to create in your fork after it
is set up.

---

## How to Set Up Your Workspace

### 1. Fork soc-context in GitLab
GitLab UI → `soc/soc-context` → Fork → choose your namespace.

### 2. Clone your fork
```bash
git clone git@gitlab.internal:<your-namespace>/soc-context.git
cd soc-context
git remote add upstream git@gitlab.internal:soc/soc-context.git
```

### 3. Validate the context loads cleanly
```bash
python3 scripts/validate_contracts.py
python3 scripts/validate_refs.py
```

### 4. Open in Claude Code
```bash
claude .
```
Claude Code reads `.claude/CLAUDE.md` automatically. You're ready.

### 5. Add your project-specific context
Copy the template files from this repo into your fork and fill them in:

```bash
# From soc-project-template
cp .claude/context/environment.md  <your-fork>/.claude/context/environment.md
cp .claude/context/project.md      <your-fork>/.claude/context/project.md
```

Edit both files for your environment and current project scope.

---

## Keeping Your Fork Up to Date

When the shared library releases new agents, skills, or tools:

```bash
git fetch upstream
git merge upstream/main
# Resolve any conflicts in .claude/context/ (your project files)
python3 scripts/validate_contracts.py
```

---

## Contributing Back to soc-context

When something you build in your fork is useful to all analysts:

1. Push a branch to your fork
2. Open an MR from your fork branch → `soc-context` develop
3. CI validates the component automatically
4. After merge and release, sync your fork: `git fetch upstream && git merge upstream/main`

---

## Fork Layout

```
your-fork/
├── .claude/                    ← full shared context library (from upstream)
│   ├── CLAUDE.md               ← master context file — edit only via MR to upstream
│   ├── agents/                 ← shared agents — contribute changes back via MR
│   ├── subagents/
│   ├── skills/
│   ├── tools/
│   ├── harness/
│   ├── commands/
│   └── context/
│       ├── team_roster.md      ← from upstream — keep in sync
│       ├── environment.md      ← YOUR environment config (endpoints, index names)
│       └── project.md          ← YOUR current project scope (fill in per engagement)
├── scripts/                    ← validation tools — synced from upstream
│   ├── validate_contracts.py
│   ├── validate_refs.py
│   ├── discover_sourcetypes.py
│   └── survey.py
└── .gitlab-ci.yml              ← CI pipeline — synced from upstream
```

### Rule: what stays in your fork vs. what goes upstream

| Content | Where it lives |
|---|---|
| Project scope, stakeholders | `.claude/context/project.md` — stays in fork |
| Environment endpoints, index names | `.claude/context/environment.md` — stays in fork |
| New agent / skill / tool useful to everyone | Open MR to upstream |
| Experiment or work-in-progress component | Feature branch in fork, MR when ready |
| Shared agent you've improved | Open MR to upstream |
