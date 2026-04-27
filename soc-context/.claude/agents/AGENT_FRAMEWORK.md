# Agent Framework

## What is an Agent?
An agent is a role-based orchestrator. It has a defined identity, a mission,
and composes subagents + skills to accomplish that mission.
Agents do NOT hardcode logic. They declare composition.

Agents that perform iterative work (investigation, hunting, triage) MUST
also follow the Harness Framework — see harness/HARNESS_FRAMEWORK.md.

## Agent Header Contract
Every agent file MUST include these sections:

  # Agent: <n>
  ## Identity
  ## Subagents I Can Invoke
  ## Skills I Apply Directly
  ## Composition Pattern
  ## Escalation Path
  ## Output Format

## Harness Contract (if agent loops)
If the agent performs iterative work (most do), it MUST also include:

  ## Loop Pattern
  ## Bounded Execution
  ## Termination Conditions
  ## State Object
  ## Determinism Contract
  ## Trace Events Emitted
  ## Human-in-the-Loop Checkpoints

These are validated by scripts/validate_contracts.py.
The presence of "## Loop Pattern" triggers the full harness check.
See harness/HARNESS_FRAMEWORK.md for the full specification.

## Composition Rules
1. Agents pick subagents based on the data source involved
2. Agents apply skills to synthesize across subagent outputs
3. Agents never bypass the subagent layer for data-source-specific work
4. Agents escalate upward when confidence threshold is below escalation criteria
5. Agents respect bounded execution caps — never run unbounded
6. Agents emit trace events at every iteration boundary

## Adding a New Agent
Run: /new_agent in Claude Code
Or copy a template and open a PR to the develop branch.
