# Observability — Trace Events to Splunk

## Where Traces Live
All loop traces stream to Splunk as JSON events.

| Index | Sourcetype | Purpose |
|-------|-----------|---------|
| agentic_traces | agent:trace | Per-iteration trace events |
| agentic_runs | agent:run | Run start/end summary records |
| agentic_state | agent:state | State object snapshots (hashed for dedup) |

Retention: 90 days hot, 1 year cold (configurable in environment.md).

## Required Fields on Every Trace Event
Every event written to `agentic_traces` MUST include these fields:

| Field | Type | Description |
|-------|------|-------------|
| run_id | string (uuid) | Unique per investigation/hunt run |
| parent_run_id | string \| null | If this run was spawned by another (e.g., notable triage spawned by tier1) |
| iteration | int | 0-indexed iteration within this run |
| agent | string | Path to agent file, e.g., agents/tier2_analyst.md |
| context_version | string | Git tag of the context repo, e.g., context-v1.2 |
| step_kind | enum | plan \| gather \| assess \| decide \| act \| halt |
| input_state_hash | sha256 | Hash of the state object at iteration start |
| output_state_hash | sha256 | Hash of the state object at iteration end |
| tool_calls | array | List of tools invoked this iteration with elapsed_ms each |
| subagent_calls | array | List of subagents invoked this iteration |
| confidence | float (0.0-1.0) | Confidence in the current finding/hypothesis |
| decision | enum | continue \| halt \| escalate \| handoff_to_human |
| termination_reason | string \| null | If halt: which termination condition fired |
| elapsed_ms | int | Wall time of this iteration |
| budget_remaining | object | { iterations, wall_time_s, tool_calls, llm_tokens } |
| error | object \| null | { type, message, stack_summary } if iteration errored |

## Run Summary Record
At loop start AND loop end, write a record to `agentic_runs`:

| Field | Type | Description |
|-------|------|-------------|
| run_id | uuid | |
| event | enum | run_start \| run_end |
| agent | string | Top-level agent for this run |
| trigger | object | What started this run (alert_id, notable_id, hunt_hypothesis, manual) |
| context_version | string | Git tag |
| iterations_used | int | Final iteration count (run_end only) |
| total_elapsed_ms | int | (run_end only) |
| total_tool_calls | int | (run_end only) |
| total_llm_tokens | int | (run_end only) |
| final_decision | enum | (run_end only) |
| final_confidence | float | (run_end only) |
| outcome_summary | string | One-line summary, machine-readable tag (run_end only) |

## State Snapshots
When state changes meaningfully (typically at decision points), write to `agentic_state`:

| Field | Type | Description |
|-------|------|-------------|
| run_id | uuid | |
| iteration | int | |
| state_hash | sha256 | |
| state_object | json | The full state object at this point |
| schema | string | Which state schema this conforms to (e.g., investigation_state) |

State snapshots enable replay and post-mortem analysis. They MUST be sanitized
of any secret-bearing fields before write.

## Querying Traces
Common SPL patterns:

  index=agentic_traces run_id=<uuid>
    | sort iteration
    | table iteration, agent, step_kind, decision, confidence

  index=agentic_runs event=run_end final_decision=escalate
    | stats avg(iterations_used), avg(total_elapsed_ms) by agent

  index=agentic_traces termination_reason=*
    | stats count by termination_reason, agent

## Why This Lives in Splunk
The data is already there. Analysts already know SPL. The same pivots that work
for investigating an attack work for investigating a misbehaving agent. No new
tooling required.
