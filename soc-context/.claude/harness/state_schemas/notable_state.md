# State Schema: Notable Triage State

## Purpose
The state object for a notable triage loop. Used by notable_triage agent.

## Schema

```yaml
notable_state:
  run_id: string (uuid)
  iteration: int

  notable:
    notable_id: string
    rule_name: string
    urgency: enum [info | low | medium | high | critical]
    received_at: ISO8601

  entities:                       # extracted from notable
    - type: string
      value: string
      pre_run_risk_score: float?  # score BEFORE this notable's contribution
      post_run_risk_score: float? # score AFTER (computed by rba_engine)
      tier: enum [low | medium | high | critical]?
      threshold_crossed: bool?

  enrichment:                     # cross-source context per entity
    - entity_value: string
      source_subagent: string     # which sourcetype subagent enriched
      iteration: int
      summary: string

  rba_actions:
    - entity_value: string
      action: enum [score_updated | new_alert_emitted | no_action]
      new_score: float?
      alert_jira_key: string?

  triage_decision:
    disposition: enum [close | monitor | escalate | rba_alert_emitted]?
    rationale: string?
    confidence: float?

  budget:
    iterations_remaining: int
    wall_time_remaining_s: int
```

## Termination Reasons
- `triage_disposition_set`
- `rba_alert_emitted`
- `escalated_to_investigation` (spawns investigation_state with parent_run_id)
- `iteration_cap_reached`
- `wall_time_exceeded`
