# Harness Framework

## Purpose
Agentic investigation and hunt work is fundamentally a LOOP, not a linear pipeline.
An agent forms a hypothesis, gathers evidence, evaluates, then either refines
the hypothesis, pivots, escalates, or concludes. The harness framework brings
software-engineering discipline to those loops:

- **Bounded execution** — every loop has hard caps (max iterations, max wall time)
- **Termination conditions** — every loop declares when to stop
- **State objects** — explicit, schema-validated state passed between iterations
- **Structured tracing** — every step emits a trace event to Splunk
- **Determinism contracts** — what's LLM-judged vs. deterministic is declared
- **Confidence calibration** — shared rubric across all agents
- **Human-in-the-loop checkpoints** — explicit handoff points

## The Three Loop Patterns
SOC work breaks down into three core agentic loops:

1. **Investigation Loop** — alert → gather → assess → decide → close|escalate|continue
2. **Hunt Loop** — hypothesis → query → evaluate → refine|conclude
3. **Notable Triage Loop** — notable → extract entities → score → decide

Each pattern has a state schema and trace event types. See:
- loop_patterns/INVESTIGATION_LOOP.md
- loop_patterns/HUNT_LOOP.md
- loop_patterns/NOTABLE_TRIAGE_LOOP.md

State schemas:
- state_schemas/investigation_state.md
- state_schemas/hunt_state.md
- state_schemas/notable_state.md

## Loop Header Contract (for any agent that loops)
Any agent that performs iterative work MUST add these sections to its file:

  ## Loop Pattern
  <Which loop_patterns/*.md this agent follows>

  ## Bounded Execution
  - max_iterations: <integer>
  - max_wall_time_seconds: <integer>
  - max_tool_calls: <integer>
  - max_subagent_invocations: <integer>

  ## Termination Conditions
  <Numbered list. Loop ENDS when ANY of these is true.>

  ## State Object
  <Reference to state_schemas/<n>.md>

  ## Determinism Contract
  - Deterministic: <list of decisions made by code/rules, not LLM>
  - LLM-judged: <list of decisions where LLM judgment is acceptable>

  ## Trace Events Emitted
  <List of trace event types this agent produces. See OBSERVABILITY.md>

  ## Human-in-the-Loop Checkpoints
  <When does this agent halt and ask for human input/approval>

## The Loop Lifecycle
Every loop iteration produces a trace event with this structure:
```
{
  "run_id": "uuid",          # unique per investigation/hunt
  "iteration": int,          # 0-indexed
  "agent": "agents/...",
  "step_kind": "plan|gather|assess|decide|act|halt",
  "input_state_hash": "sha256",
  "output_state_hash": "sha256",
  "tool_calls": [...],
  "subagent_calls": [...],
  "confidence": 0.0-1.0,
  "decision": "continue|halt|escalate|handoff",
  "elapsed_ms": int,
  "budget_remaining": {...}
}
```
See OBSERVABILITY.md for the full trace event schema and Splunk index conventions.

## Why This Matters
Without a harness:
- Loops run unbounded → cost explosions, dead-end rabbit holes
- No state object → context degrades, agents lose track of what they've tried
- No traces → can't debug or improve
- No termination contracts → agents never know when to stop
- No determinism contract → analysts can't trust outputs

With this harness, every investigation produces a reproducible artifact: a run_id
that can be replayed, audited, and used to improve detections, prompts, and the
context library itself.
