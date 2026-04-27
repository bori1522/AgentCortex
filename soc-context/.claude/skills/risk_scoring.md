# Skill: Risk Scoring

## Purpose
Compute a risk score for an entity based on its observed event history,
applying time decay and source-weighted contributions. Used to drive
risk-based alerting independent of Splunk's RBA framework.

## When to Apply
- When the rba_engine subagent is invoked
- When triaging a notable, to compute the entity's score AFTER this notable contributes
- When generating periodic top-risk-entities reports
- When deciding whether a hunt should expand to other entities sharing risk profile

## Inputs Required
- An entity (type + value, from entity_extraction)
- The lookback window (default 14 days)
- Access to risk-contributing events (notable index, detection summary index,
  or `risk_event` index — see rba_engine context)
- Optional: a new event to incorporate before scoring

## Process
1. Query all risk-contributing events for the entity within the lookback window
2. For each event:
   a. Get its base risk_score (from rule definition or notable urgency)
   b. Compute age in days from event _time
   c. Apply decay: weighted_score = base_score × (0.95 ^ age_days)
3. Sum weighted_scores across all events
4. Compare against thresholds:
   - <25: low
   - 25-99: medium
   - 100-249: high (alert eligible)
   - 250+: critical
5. Identify top contributing events (by weighted_score)
6. Optionally: project future score trajectory

## Outputs
Entity risk record:
  - entity_type, entity_value
  - current_score (decimal)
  - tier: low | medium | high | critical
  - threshold_crossed: bool (if score crosses tier boundary in this update)
  - top_contributors: list of {event_id, base_score, age_days, weighted_score, rule_name}
  - last_event_time
  - lookback_days

## Examples
Entity: user=jdoe
Events in window:
  - day 0: ES notable urgency=high (base=50) → weighted 50.0
  - day 3: anomalous logon detection (base=30) → weighted 30 × 0.95^3 = 25.7
  - day 10: IOC match medium confidence (base=15) → weighted 15 × 0.95^10 = 8.98

Output:
  - current_score: 84.7
  - tier: medium
  - threshold_crossed: no
  - Top contributor: ES notable on day 0 (50.0)
  - Recommendation: monitor; one more high-severity event will push to HIGH tier
