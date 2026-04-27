# Loop Pattern: Notable Triage

## Purpose
Loop for triaging a Splunk ES notable, extracting entities, scoring risk via
the custom RBA engine, and deciding disposition.
Used by the notable_triage agent.

## State Schema
state_schemas/notable_state.md

## Loop Lifecycle

```
START (with notable_id)
  │
  ├─→ FETCH   (pull notable from index=notable)
  │     │
  │     ▼
  ├─→ EXTRACT (entity_extraction skill applied)
  │     │
  │     ▼
  ├─→ SCORE   (rba_engine on each entity)
  │     │
  │     ▼
  ├─→ ENRICH  (per-entity context via data_router → sourcetype subagents)
  │     │
  │     ▼
  ├─→ DECIDE  (close | monitor | escalate | rba_alert)
  │     │
  │     ▼
  └── (one or more enrichment iterations, then exit)

EXIT cases:
  - any entity crossed RBA threshold → emit rba_alert
  - aggregate confidence ≥ 0.80 + critical asset → escalate (spawns investigation)
  - low confidence + no critical asset + no threshold crossed → close
  - budget exhausted → halt with current findings
```

## Per-Iteration Steps
Iteration 0 is special: FETCH + EXTRACT + initial SCORE.
Subsequent iterations focus on ENRICH + re-DECIDE as more evidence accumulates.

## Default Bounded Execution
- max_iterations: 4 (notables triage faster than free investigations)
- max_wall_time_seconds: 300 (5 minutes)
- max_tool_calls: 15
- max_subagent_invocations: 10

## Determinism Contract
- DETERMINISTIC: notable fetch, entity extraction (regex-based), risk score
  computation, threshold checks
- LLM-JUDGED: enrichment relevance, disposition decision when ambiguous

## Trace Events Emitted
- run_start, fetch, extract, score, enrich (per iteration), decide, run_end
- state snapshots after score and after each enrich

## Human-in-the-Loop Checkpoints
- About to emit a new RBA alert (last-mile sanity check optional, configurable)
- Notable involves VIP or executive asset
- Notable would auto-close but rule has historically high TP rate
