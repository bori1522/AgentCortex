# State Schema: Hunt State

## Purpose
The state object passed between iterations of a threat hunt loop.
Used by any agent driving a hypothesis-based hunt.

## Schema

```yaml
hunt_state:
  run_id: string (uuid)
  iteration: int

  hypothesis:
    statement: string             # the falsifiable hypothesis being tested
    falsification_criteria: string # what evidence WOULD refute this?
    spawn_source: enum [scheduled | threat_intel | post_incident | manual]

  scope:
    time_range: { earliest, latest }
    asset_scope: list[string]     # CIDRs, host patterns, segments
    sourcetypes: list[string]

  queries_run:                    # log of SPL queries executed
    - iteration: int
      sourcetype: string
      query: string
      result_count: int
      result_summary: string

  findings:
    - iteration: int
      kind: enum [supports | refutes | inconclusive]
      summary: string
      affected_entities: list[entity]
      pivot_suggestion: string?

  pivots:                         # if hypothesis evolved
    - from_iteration: int
      reason: string
      new_hypothesis: string

  budget:
    iterations_remaining: int
    wall_time_remaining_s: int
    queries_remaining: int

  termination_status:
    halted: bool
    reason: string?
    outcome: enum?                # confirmed | refuted | inconclusive | escalated_to_investigation
```

## Termination Reasons
- `hypothesis_confirmed` — sufficient supports findings + no refuting evidence
- `hypothesis_refuted` — falsification criteria met
- `hypothesis_inconclusive` — budget exhausted, neither confirmed nor refuted
- `pivot_to_investigation` — found something requiring incident response (spawn investigation_state)
- `iteration_cap_reached`
- `query_cap_reached`
