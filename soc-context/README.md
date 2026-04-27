# soc-context

**The shared SOC context library.** This repo is the single source of truth for all
agent, subagent, skill, and tool definitions used across every SOC project.

Projects consume this repo as a **Git submodule** at `.claude/` — meaning project repos
never duplicate context. They reference a pinned version and optionally extend it locally.

## Repo Layout
```
.claude/                  # Context library (loaded by Claude Code)
  CLAUDE.md               # Root context — entry point
  agents/                 # Role-based orchestrators
  subagents/              # Domain experts (one per data source)
  skills/                 # Reusable reasoning patterns
  tools/                  # External system interfaces
  context/                # Team roster, environment, playbooks
  commands/               # Slash commands (/contribute, /new_*)
scripts/
  validate_context.sh     # Validates header contracts and broken refs
  sync_submodule.sh       # Helper to update submodule in project repos
.gitlab/
  merge_request_templates/
  issue_templates/
```

## Branching Strategy
```
main          protected — production context, requires 1 approval + CI pass
develop       integration branch — all PRs target here first
feat/*        new components
fix/*         corrections to existing components
refactor/*    restructuring without behavior change
release/vX.Y  release candidates, tagged before merging to main
```

Branch naming: `<type>/<component-type>/<short-name>`
- `feat/subagent/azure-sentinel`
- `feat/skill/ransomware-triage`
- `fix/tool/splunk-mcp-timeout`

## Versioning
Releases are tagged: `context-v1.0`, `context-v1.1`, etc.
Projects pin to a tag. Upgrading is a deliberate `git submodule update` action.

## Contributing
See `CONTRIBUTING.md`. Run `/contribute` in Claude Code for guided scaffolding.
All contributions: open branch → PR to `develop` → review → merge → periodic release to `main`.

## The One Rule
If it's not in this repo, it doesn't exist as shared context.
