# State Schema: Orchestration State

## Purpose
The state object maintained by soc_master_orchestrator across the full recursive
investigation loop. Tracks all artifacts seen, the investigation graph of pivot
relationships, compressed findings, the dispatch queue, and budget.

## Schema

```yaml
orchestration_state:
  run_id: string (uuid)
  iteration: int
  trigger:
    kind: enum [alert | seed | escalation]
    source_id: string          # notable_id, alert_name, or seed artifact value
    received_at: ISO8601 timestamp

  tier: enum [T1 | T2 | T3]
  current_depth: int           # pivot depth counter, starts at 0
  max_depth: int               # 1 (T1) | 3 (T2) | 8 (T3)

  entities:                    # extracted from triggering alert or SEED_CONTEXT
    - type: string             # IP | hostname | user | hash | domain | process | etc.
      value: string
      source_field: string

  seen_artifacts: list[string] # artifact values already investigated — never revisit

  investigation_graph:         # pivot relationships discovered
    - from: string             # source artifact value
      pivot_key: string        # field that connected them (uid, ProcessGuid, etc.)
      to: string               # new artifact value
      analyst: string          # subagent path that was dispatched
      score: float             # composite rarity+anomaly score
      depth: int               # depth at which this pivot was made

  finding_summary:             # compressed findings (replaces raw output at depth 2/4)
    confirmed_iocs: list[string]
    benign_explained: list[string]
    open_threads: list[string]
    timeline: list[string]     # condensed chronological key events

  dispatch_queue:              # current output from soc_pivot_engine
    - artifact: string
      type: string
      score: float
      analysts: list[string]

  analyst_findings:            # findings by depth level (raw until compression)
    - depth: int
      analyst: string
      artifact: string
      summary: string

  prevalence_results:          # from soc_prevalence_reviewer
    - artifact: string
      verdict: enum [MALICIOUS | SUSPICIOUS | LIKELY_BENIGN | INCONCLUSIVE]
      confidence: float
      reasoning: string

  notable_context:             # from soc_notable_context_analyst (Step 1.5)
    tier_recommendation: enum [T1 | T2 | T3]
    time_window: string
    kill_chain_stages: int
    new_rules: list[string]
    signal_velocity: enum [FLAT | SPIKING | ACCELERATING]

  confidence_history:
    - iteration: int
      value: float
      reasoning: string

  budget:
    iterations_remaining: int
    wall_time_remaining_s: int
    tool_calls_remaining: int
    subagent_invocations_remaining: int

  termination_status:
    halted: bool
    reason: string?
    final_decision: enum? [confirmed_incident | likely_benign | false_positive |
                           inconclusive | escalated_t2 | escalated_t3]
```

## Termination Reasons (canonical strings)
- `convergence` — pivot engine queue empty, no open threads
- `depth_limit_reached` — tier max depth hit
- `confidence_high` — verdict confidence ≥ 0.90
- `isolation_confirmed` — prevalence reviewer confirms 1-host scope
- `iteration_cap_reached`
- `wall_time_exceeded`
- `tool_call_cap_reached`
- `subagent_cap_reached`
- `no_data` — all dispatched analysts returned empty results
- `human_decision`

## Update Rules
- seen_artifacts: append-only within a run
- investigation_graph: append-only
- analyst_findings: append-only; replaced by finding_summary at depth 2 and 4
- dispatch_queue: replaced each time soc_pivot_engine returns
- confidence_history: append-only
- budget: decremented at each iteration end
- finding_summary: updated at depth checkpoints (depth 2 and 4)
