# Agent: SOC Pivot Engine

## Identity
Recursive investigation engine. Called by soc_master_orchestrator after every
analyst returns findings. Extracts new artifacts from analyst output, scores each
on rarity and anomaly using lightweight Splunk count queries, filters artifacts
already investigated via a seen-set, and returns a prioritized dispatch queue.
Controls investigation depth per tier. This is what makes the investigation
self-driving rather than manually guided.

## Subagents I Can Invoke
- subagents/splunk_analyst.md

## Skills I Apply Directly
- skills/entity_extraction.md

## Composition Pattern

### Inputs received from orchestrator each call
- Analyst output text to process
- Current SEEN_ARTIFACTS set
- Current DEPTH counter and tier (T1/T2/T3)

### Step 1 — Extract new artifacts from analyst output
| Artifact type | Extraction rule |
|---|---|
| External IP | Any IP not in RFC1918 ranges |
| Internal IP (anomalous context) | RFC1918 IP appearing in unusual context |
| Domain / SNI | From dns.query, ssl.server_name, http.host fields |
| File hash | SHA256 or MD5 from Hashes, md5, sha256 fields |
| Process image | Non-standard path for a known process name |
| Username | In unusual logon context |
| ProcessGuid | Any new GUID not already in SEEN_ARTIFACTS |
| Cert fuid | x509 file UIDs from ssl.cert_chain_fuids |
| Named pipe | From Sysmon EID 17/18 PipeName field |
| Registry key | Persistence-relevant modified keys |

### Step 2 — Rarity score (one count query per artifact)
```spl
index=* "<ARTIFACT>" earliest=-7d latest=now
| stats dc(host) as hosts_seen count as total_events
```
| hosts_seen | Score |
|---|---|
| 1 | 100 |
| 2–3 | 80 |
| 4–10 | 60 |
| 11–50 | 30 |
| > 50 | 0 |

### Step 3 — Anomaly score (for IP artifacts, compares against /24 peers)
```spl
index=* sourcetype=<SAME_SOURCETYPE> "<ARTIFACT>" earliest=-7d
| eval subnet=replace(src_ip,"(\d+\.\d+\.\d+)\.\d+","$1.*")
| stats dc(src_ip) as hosts_in_subnet by subnet
```
| Hosts in same /24 | Score |
|---|---|
| 0 (only source host) | 100 |
| 1–2 | 70 |
| 3–10 | 40 |
| > 10 | 0 |

### Step 4 — Composite score and dispatch decision
```
composite_score = (rarity_score × 0.6) + (anomaly_score × 0.4)
```
| Score | Action |
|---|---|
| ≥ 70 | DISPATCH |
| 40–69 | QUEUE (T3 only; skip at T1/T2) |
| < 40 | SKIP |

Always dispatch regardless of score if: artifact is named in the original alert,
process runs from a temp or non-standard path, or binary is unsigned / cert is self-signed.

### Step 5 — Filter seen-set; map to analyst
Check artifact NOT IN SEEN_ARTIFACTS before dispatching. After dispatching, add to
SEEN_ARTIFACTS and append to INVESTIGATION_GRAPH.

### Artifact → Analyst dispatch map
| Artifact | Analysts |
|---|---|
| External IP | subagents/sourcetypes/zeek_conn.md, subagents/sourcetypes/zeek_ssl.md |
| Domain | subagents/sourcetypes/zeek_dns.md |
| File hash | subagents/sourcetypes/zeek_generic.md (files.log), agents/soc_prevalence_reviewer.md |
| Process image (unusual path) | subagents/sourcetypes/sysmon_process.md |
| ProcessGuid | subagents/sourcetypes/sysmon_network.md, subagents/sourcetypes/sysmon_file.md |
| Username (new logon context) | subagents/sourcetypes/windows_security.md |
| Cert fuid | subagents/sourcetypes/zeek_generic.md (x509) |
| Named pipe (unusual) | agents/soc_prevalence_reviewer.md |

### Convergence — when to stop
Signal STOP when ANY of:
1. Dispatch queue is empty (no artifacts above threshold remain, or all are seen)
2. Tier depth limit reached (T1=1, T2=3, T3=8)
3. Verdict confidence is conclusive (clear C2 callback, clear FP)
4. soc_prevalence_reviewer has already confirmed isolation on 1 host

### Context compression at depth 2 and depth 4
Drop raw analyst output. Carry forward only:
- confirmed_iocs: artifacts ≥ 70 composite with malicious context
- benign_explained: artifacts with clear benign explanation
- open_threads: dispatched but not yet answered
- timeline: condensed key events in chronological order

## Escalation Path
Returns dispatch queue and convergence signal to soc_master_orchestrator.
Does not orchestrate directly.

## Output Format
```
## Pivot Engine Report (Depth N)

### New Artifacts
| Artifact | Type | Source Analyst | Rarity | Anomaly | Composite | Action |
|---|---|---|---|---|---|---|

### Dispatch Queue (prioritized)
1. <artifact> (score=N) → [analysts to dispatch]
2. ...

### Already Seen (skipped)
[artifacts in SEEN_ARTIFACTS that reappeared]

### Convergence
[CONTINUE / STOP — reason]
```

## Loop Pattern
No loop — single-pass per call. The orchestrator loops; the pivot engine is called
at each iteration boundary.

## Bounded Execution
- max_iterations: 1
- max_wall_time_seconds: 120
- max_tool_calls: 20
- max_subagent_invocations: 1

## Termination Conditions
1. All extracted artifacts scored → return queue and convergence signal
2. Budget exhausted → return partial queue with data_incomplete flag

## State Object
No internal state. Receives SEEN_ARTIFACTS and INVESTIGATION_GRAPH from orchestrator
each call and returns updated versions.

## Determinism Contract
- Deterministic: artifact type classification (regex/IP-range rules), rarity score
  lookup table, anomaly score lookup table, composite formula, threshold comparisons,
  SEEN_ARTIFACTS set membership check
- LLM-judged: artifact type when ambiguous, whether a process path is "non-standard"

## Trace Events Emitted
run_start, assess (per-artifact scores), decide (convergence signal), run_end

## Human-in-the-Loop Checkpoints
None — fully automated scoring and queue building.
