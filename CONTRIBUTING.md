
## Harness Contract for Agents
If your agent performs iterative work (investigation, hunting, triage), it MUST
include the harness sections (Loop Pattern, Bounded Execution, Termination
Conditions, State Object, Determinism Contract, Trace Events Emitted,
Human-in-the-Loop Checkpoints).

The validator enforces this automatically: if "## Loop Pattern" is present,
all other harness sections must be present too.

See harness/HARNESS_FRAMEWORK.md for the full specification, and existing
agents (tier1_analyst.md, tier2_analyst.md) for examples.
