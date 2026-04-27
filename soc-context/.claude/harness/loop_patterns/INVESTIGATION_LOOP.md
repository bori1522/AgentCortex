# Loop Pattern: Investigation

## Purpose
Iterative loop for working an alert/escalation from receipt to disposition.
Used by Tier 1, Tier 2, and Tier 3 analyst agents.

## State Schema
state_schemas/investigation_state.md

## Loop Lifecycle

```
START
  │
  ├─→ PLAN   (form/refine hypothesis, decide what to gather)
  │     │
  │     ▼
  ├─→ GATHER (invoke subagents, pull evidence)
  │     │
  │     ▼
  ├─→ ASSESS (evaluate evidence vs. hypothesis, update confidence)
  │     │
  │     ▼
  ├─→ DECIDE (continue | halt | escalate | handoff)
  │     │
  │     ▼
  └── (loop or exit)

EXIT cases:
  - confidence ≥ 0.80 AND severity ≥ high → escalate
  - confidence < 0.20 AND no critical asset → close as FP
  - budget exhausted → halt with current findings
  - confidence in 0.40-0.60 on critical asset → human checkpoint
  - hypothesis refuted with high confidence → close
```

## Per-Iteration Steps
Each iteration:
1. **PLAN** — read input state, decide next action
   - emit trace: step_kind=plan, decision=continue, confidence=current
2. **GATHER** — invoke selected subagents with scoped questions
   - emit trace: step_kind=gather with tool_calls and subagent_calls populated
3. **ASSESS** — evaluate gathered evidence
   - update state.evidence (append)
   - update state.confidence_history (append)
   - update state.mitre_mappings if applicable
   - emit trace: step_kind=assess, confidence=new_value
4. **DECIDE** — termination check
   - if any termination condition met: set termination_status, emit halt
   - else: continue, decrement budget, next iteration

## Default Bounded Execution
Override per-agent in their header:
- max_iterations: 8
- max_wall_time_seconds: 600 (10 minutes)
- max_tool_calls: 20
- max_subagent_invocations: 12

## Determinism Contract
- DETERMINISTIC: budget decrement, termination condition checks, schema validation
- LLM-JUDGED: hypothesis formation, confidence assignment, evidence interpretation,
  decision to pivot

## Trace Events Emitted
- run_start (once at iteration 0)
- per iteration: plan, gather, assess, decide
- run_end (once at termination)
- state snapshots after assess

## Human-in-the-Loop Checkpoints
Triggers a halt with `decision: handoff_to_human` when:
- Confidence ambiguous (0.40-0.60) on a critical asset
- Hypothesis pivot would expand scope significantly
- Detected entity is a VIP, executive, or critical asset
- About to take a non-reversible action (ticket creation outside expected scope)
