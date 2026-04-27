# Error Handling and Retry

## Purpose
Define how agentic loops respond to errors so that one failed tool call doesn't
destroy a multi-step investigation, and so failures are observable.

## Error Classes

| Class | Examples | Default Strategy |
|-------|---------|------------------|
| transient | Network timeout, 502/503, rate limit | Retry with exponential backoff (3 attempts: 1s, 4s, 16s) |
| auth | 401, 403, expired token | Halt iteration, emit handoff_to_human, do NOT retry |
| not_found | 404, missing index, missing field | Continue with degraded info, note in state, emit warning trace |
| malformed | JSON parse error, schema mismatch | Retry once with normalization, then degrade |
| budget_exhausted | Iteration cap, time cap, token cap | Halt loop with termination_reason set |
| logic | Agent produced invalid state, contract violation | Halt loop, emit error, emit handoff_to_human |
| tool_unavailable | MCP server down, library missing | Try fallback tool if declared, else halt |

## Retry Contract
Every tool definition (`tools/*.md`) SHOULD declare its retry behavior:

  ## Retry Behavior
  - retryable_status_codes: [502, 503, 504]
  - max_retries: 3
  - backoff_seconds: [1, 4, 16]
  - non_retryable: [401, 403]

If the tool file doesn't specify, the runtime applies the defaults above.

## Trace Events for Errors
Errors emit a trace event with:
  step_kind: "act"
  error: { type, message, stack_summary, retryable: bool, attempt: int }
  decision: "continue" | "halt"

Repeated transient errors on the same tool within one run should trigger an
automatic degradation: drop that tool from the available set for the remainder
of the run and note in state.

## Idempotency Guidance
Most SOC operations (queries, lookups, score computations) are read-only and
safely retryable. WRITE operations require care:

| Operation | Idempotency | Notes |
|-----------|-------------|-------|
| SPL searches | Idempotent | Safe to retry |
| Risk score reads | Idempotent | Safe to retry |
| Risk score WRITES | NOT idempotent | Must use deduplication keys (run_id + entity + iteration) |
| Jira ticket create | NOT idempotent | Must check by run_id label before creating |
| Jira ticket update | Idempotent if PUT (full state) | PATCH operations are not |
| Slack messages | NOT idempotent | Must check by thread_ts/run_id idempotency token |

Tools that perform non-idempotent writes MUST accept an idempotency_key
parameter and the runtime MUST pass run_id + iteration as the key.

## Circuit Breakers
A run hits a circuit breaker (auto-halt) when:
- 3+ consecutive errors of any class within one run
- Same error on same tool 2+ times in succession
- Budget exhausted on any axis
- Termination condition fires

Circuit-broken runs emit a final trace with `decision: "halt"` and
`termination_reason: "circuit_breaker"`.
