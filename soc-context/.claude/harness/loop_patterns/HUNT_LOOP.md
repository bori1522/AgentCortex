# Loop Pattern: Hunt

## Purpose
Iterative hypothesis-driven hunt loop.
Used by any agent driving a structured threat hunt.

## State Schema
state_schemas/hunt_state.md

## Loop Lifecycle

```
START (with hypothesis + falsification criteria)
  │
  ├─→ SCOPE   (define time range, asset scope, sourcetypes)
  │     │
  │     ▼
  ├─→ QUERY   (run SPL via sourcetype subagents)
  │     │
  │     ▼
  ├─→ EVALUATE (does evidence support, refute, or neither?)
  │     │
  │     ▼
  ├─→ DECIDE  (continue | refine | pivot | conclude | escalate)
  │     │
  │     ▼
  └── (loop or exit)

EXIT cases:
  - hypothesis confirmed (sufficient supports + no refuting evidence) → conclude
  - falsification criteria met → conclude (refuted)
  - found incident → escalate (spawns investigation_state)
  - budget exhausted → conclude (inconclusive)
```

## Per-Iteration Steps
1. **SCOPE** — review and refine scope if pivoting
2. **QUERY** — invoke sourcetype subagents (in parallel where possible)
3. **EVALUATE** — append findings, update support/refute counters
4. **DECIDE** — check termination, possibly pivot hypothesis

## Default Bounded Execution
- max_iterations: 6
- max_wall_time_seconds: 1800 (30 minutes — hunts are slower)
- max_queries: 30

## Determinism Contract
- DETERMINISTIC: query execution, falsification criteria check, budget tracking
- LLM-JUDGED: hypothesis refinement, pivot decisions, evidence interpretation

## Trace Events Emitted
- run_start, per-iteration scope/query/evaluate/decide, run_end
- state snapshots after evaluate

## Human-in-the-Loop Checkpoints
- Hypothesis pivot (significant scope change requires confirmation)
- Hunt produces an actionable finding (escalation point)
