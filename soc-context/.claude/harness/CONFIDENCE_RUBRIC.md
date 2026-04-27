# Confidence Rubric

## Purpose
A shared scale all agents use to express confidence. Without this, "high
confidence" means different things in different files. With it, traces are
comparable and thresholds are meaningful.

## The Scale (0.0 to 1.0)

| Range | Label | Definition |
|-------|-------|-----------|
| 0.95 – 1.00 | Confirmed | Direct evidence; multiple independent sources agree; no plausible alternative explanation |
| 0.80 – 0.94 | High | Strong evidence; one source confirms + corroboration from another; small alternative space |
| 0.60 – 0.79 | Moderate | Reasonable evidence; one strong indicator OR multiple weak ones; alternatives exist but less likely |
| 0.40 – 0.59 | Low | Suggestive but unconfirmed; circumstantial; alternatives equally plausible |
| 0.20 – 0.39 | Speculative | Hypothesis-driven; matches a pattern but no evidence yet |
| 0.00 – 0.19 | Unknown | Insufficient information to assess |

## How to Apply It
Every loop iteration emits a `confidence` field in its trace event. The agent
should also include the rationale in the iteration's reasoning notes.

## Threshold Conventions
Default thresholds used in agent files (override in agent header if needed):

- **Auto-close threshold**: confidence < 0.20 AND no critical asset involved
- **Auto-escalate threshold**: confidence ≥ 0.80 AND high+ severity
- **Continue-investigating range**: 0.20 ≤ confidence < 0.80
- **Human handoff threshold**: confidence ambiguous (0.40-0.60) on a critical asset

## Calibration Audits
Periodically (recommended monthly), the SOC Director runs a calibration audit:
sample N closed runs, compare predicted confidence vs. ground-truth outcome.
If the agent's confidence calibration is off, it indicates either:
- The rubric needs adjustment (update this file)
- The agent's reasoning needs improvement (update its file)
- The available data sources are insufficient (extend tools/subagents)

## Forbidden
Agents must NOT:
- Use confidence as a way to express enthusiasm ("I'm really sure!" → 0.99 is wrong)
- Round to 1.0 ever — even confirmed events have epistemic uncertainty
- Use 0.5 as a default — that's a real "no idea between two equal options"
