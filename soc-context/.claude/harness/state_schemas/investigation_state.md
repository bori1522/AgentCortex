# State Schema: Investigation State

## Purpose
The state object passed between iterations of an investigation loop.
Used by tier1_analyst, tier2_analyst, tier3_analyst.

## Schema

```yaml
investigation_state:
  run_id: string (uuid)
  iteration: int
  trigger:
    kind: enum [alert | notable | escalation | manual]
    source_id: string         # alert_id, notable_id, etc.
    received_at: ISO8601 timestamp

  hypothesis:
    statement: string         # current working hypothesis
    history: list[string]     # prior hypotheses if pivoted

  entities:                   # list of typed entities (per entity_extraction skill)
    - type: string
      value: string
      source_field: string
      confidence: float
      is_internal: bool
      enrichment: object      # accumulated enrichment per entity

  evidence:                   # accumulated findings across iterations
    - iteration: int
      source: string          # which subagent produced this
      kind: enum [supports_hypothesis | refutes_hypothesis | neutral]
      summary: string
      raw_query_id: string?   # link to the SPL job if applicable

  mitre_mappings:             # accumulated technique mappings
    - tactic: string          # e.g., TA0008
      technique: string       # e.g., T1021.002
      confidence: float
      evidence_refs: list[int] # indices into evidence array

  confidence_history:         # confidence at each iteration
    - iteration: int
      value: float
      reasoning: string

  budget:
    iterations_remaining: int
    wall_time_remaining_s: int
    tool_calls_remaining: int
    llm_tokens_remaining: int

  termination_status:
    halted: bool
    reason: string?           # one of TERMINATION_REASONS below
    final_decision: enum?     # close_fp | escalate | resolved | handoff

  human_checkpoints:          # any human input received this run
    - iteration: int
      prompt: string
      response: string
      from_user: string
```

## Termination Reasons (canonical strings)
- `confidence_high_severity_high` — auto-escalate threshold met
- `confidence_low_no_critical_asset` — auto-close threshold met
- `iteration_cap_reached`
- `wall_time_exceeded`
- `tool_call_cap_reached`
- `token_budget_exceeded`
- `circuit_breaker_errors`
- `human_decision`
- `hypothesis_resolved`
- `hypothesis_refuted`

## Update Rules
- entities: append-only within a run; enrichment field can be updated
- evidence: append-only
- mitre_mappings: append-only
- confidence_history: append-only
- hypothesis: replace + push old to history
- budget: decremented at each iteration end

## Validation
The runtime SHOULD validate state against this schema at iteration boundaries.
Validation failures emit a `logic` error and halt the loop.
