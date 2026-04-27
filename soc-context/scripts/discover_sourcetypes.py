#!/usr/bin/env python3
"""
discover_sourcetypes.py

Surveys a connected Splunk instance to identify high-volume sourcetypes,
samples their schemas, and generates stub sourcetype subagent files in
.claude/subagents/sourcetypes/.

Stubs require analyst review and refinement before being merged.

Usage:
  export SPLUNK_HOST=splunk-prod.internal
  export SPLUNK_PORT=8089
  export SPLUNK_TOKEN=<your-token>
  python scripts/discover_sourcetypes.py [--top N] [--days D] [--dry-run]

Requires: splunk-sdk (pip install splunk-sdk)
"""

import argparse
import os
import re
import sys
from pathlib import Path

OUTPUT_DIR = Path(".claude/subagents/sourcetypes")
TEMPLATE = """# Sourcetype Subagent: {display_name}

## Identity
[AUTO-GENERATED STUB — REVIEW AND REFINE BEFORE MERGE]
Expert in `{sourcetype}` events. Answers questions about this data — does not
score severity, attribute techniques, or recommend action.

## Sourcetype
{sourcetype}

## Tools I Use
- tools/splunk_mcp.md

## Schema (Key Fields)
{fields_section}

## Common Query Patterns
[FILL IN: typical query patterns analysts run against this sourcetype — filtering,
grouping, aggregating. Pure data operations. NOT detection logic.]
- Example: `sourcetype={sourcetype} | stats count by host`

## Known Noise
[FILL IN: known noise sources, expected high-volume hosts/users, scheduled jobs]

## What to Ask Me
[FILL IN: 5 example prompts an analyst would route to this subagent — questions
about THE DATA, not "is this malicious"]
- Example: "Show all {sourcetype} events from host X in the last hour"

## Output Format
SPL query + tabular results highlighting key fields. Note time range and result count.

---
## Discovery Metadata (DO NOT EDIT BY HAND)
- Discovered: {discovered_date}
- Daily volume sample: {daily_volume:,} events/day (estimated)
- Top hosts: {top_hosts}
- Field count sampled: {field_count}
"""


def slugify(sourcetype):
    """zeek:conn -> zeek_conn, WinEventLog:Security -> wineventlog_security"""
    return re.sub(r'[^a-z0-9]+', '_', sourcetype.lower()).strip('_')


def display_name(sourcetype):
    parts = sourcetype.replace(':', ' ').replace('_', ' ').split()
    return ' '.join(p.capitalize() for p in parts)


def format_fields(fields):
    if not fields:
        return "[FILL IN: schema fields]"
    return '\n'.join(f"- `{f}`" for f in fields[:20])


def discover_with_splunk_sdk(host, port, token, days, top_n):
    """
    Real implementation using splunk-sdk. Returns list of dicts:
      [{sourcetype, daily_volume, top_hosts, fields}, ...]
    """
    try:
        import splunklib.client as client
        import splunklib.results as results
    except ImportError:
        print("splunk-sdk not installed. Run: pip install splunk-sdk", file=sys.stderr)
        sys.exit(1)

    service = client.connect(host=host, port=port, token=token)

    # 1) Top sourcetypes by volume
    top_query = f'search index=* earliest=-{days}d@d latest=now | stats count, dc(host) as hosts by sourcetype | sort - count | head {top_n}'
    job = service.jobs.create(top_query, exec_mode='blocking')
    top_sourcetypes = []
    for row in results.JSONResultsReader(job.results(output_mode='json')):
        if isinstance(row, dict):
            top_sourcetypes.append({
                'sourcetype': row['sourcetype'],
                'daily_volume': int(row['count']) // days,
                'host_count': int(row['hosts']),
            })
    job.cancel()

    # 2) Per-sourcetype: sample fields + top hosts
    enriched = []
    for st in top_sourcetypes:
        # Sample fields
        field_query = f'search index=* sourcetype="{st["sourcetype"]}" earliest=-1d@d | head 100 | fieldsummary | sort - count | fields field'
        job = service.jobs.create(field_query, exec_mode='blocking')
        fields = []
        for row in results.JSONResultsReader(job.results(output_mode='json')):
            if isinstance(row, dict) and 'field' in row:
                if not row['field'].startswith('_') and row['field'] not in ('host', 'source', 'sourcetype', 'index', 'splunk_server'):
                    fields.append(row['field'])
        job.cancel()

        # Top hosts
        host_query = f'search index=* sourcetype="{st["sourcetype"]}" earliest=-1d@d | top limit=5 host'
        job = service.jobs.create(host_query, exec_mode='blocking')
        top_hosts = []
        for row in results.JSONResultsReader(job.results(output_mode='json')):
            if isinstance(row, dict) and 'host' in row:
                top_hosts.append(row['host'])
        job.cancel()

        enriched.append({
            'sourcetype': st['sourcetype'],
            'daily_volume': st['daily_volume'],
            'top_hosts': top_hosts,
            'fields': fields,
        })

    return enriched


def discover_dry_run():
    """Dry-run mode: returns hardcoded examples for testing the script logic."""
    return [
        {'sourcetype': 'zeek:conn', 'daily_volume': 50000000, 'top_hosts': ['zeek-sensor-01', 'zeek-sensor-02'], 'fields': ['ts', 'uid', 'id.orig_h', 'id.resp_h', 'proto', 'service', 'duration', 'orig_bytes', 'resp_bytes', 'conn_state']},
        {'sourcetype': 'pan:traffic', 'daily_volume': 30000000, 'top_hosts': ['pan-fw-01'], 'fields': ['src', 'dst', 'app', 'action', 'rule', 'bytes_sent', 'bytes_received']},
        {'sourcetype': 'cisco:asa', 'daily_volume': 10000000, 'top_hosts': ['asa-edge-01'], 'fields': ['src_ip', 'dst_ip', 'action', 'message_id']},
    ]


def write_stub(record, output_dir):
    from datetime import datetime
    slug = slugify(record['sourcetype'])
    fpath = output_dir / f"{slug}.md"

    if fpath.exists():
        print(f"⏭  Skipping {fpath} (already exists)")
        return False

    content = TEMPLATE.format(
        sourcetype=record['sourcetype'],
        display_name=display_name(record['sourcetype']),
        fields_section=format_fields(record['fields']),
        discovered_date=datetime.utcnow().strftime('%Y-%m-%d'),
        daily_volume=record['daily_volume'],
        top_hosts=', '.join(record['top_hosts']) if record['top_hosts'] else 'unknown',
        field_count=len(record['fields']),
    )

    with open(fpath, 'w') as f:
        f.write(content)
    print(f"✅ Generated {fpath}")
    return True


def main():
    parser = argparse.ArgumentParser(description="Survey Splunk for sourcetypes and generate subagent stubs")
    parser.add_argument('--top', type=int, default=20, help='Top N sourcetypes by volume')
    parser.add_argument('--days', type=int, default=7, help='Lookback window in days')
    parser.add_argument('--dry-run', action='store_true', help='Use sample data (no Splunk required)')
    parser.add_argument('--output', type=str, default=str(OUTPUT_DIR), help='Output directory for stubs')
    args = parser.parse_args()

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    if args.dry_run:
        print("→ Dry-run mode (no Splunk connection)")
        records = discover_dry_run()
    else:
        host = os.getenv('SPLUNK_HOST')
        port = int(os.getenv('SPLUNK_PORT', 8089))
        token = os.getenv('SPLUNK_TOKEN')
        if not (host and token):
            print("❌ Set SPLUNK_HOST and SPLUNK_TOKEN env vars, or use --dry-run", file=sys.stderr)
            sys.exit(1)
        print(f"→ Surveying Splunk at {host}:{port}, top {args.top} sourcetypes over {args.days}d")
        records = discover_with_splunk_sdk(host, port, token, args.days, args.top)

    print(f"\n→ Generating stubs in {output_dir}/")
    created = 0
    for rec in records:
        if write_stub(rec, output_dir):
            created += 1

    print(f"\n✅ Done. Created {created} new stub(s).")
    print(f"\nNext steps:")
    print(f"  1. Review each generated stub")
    print(f"  2. Fill in [FILL IN] sections with domain knowledge")
    print(f"  3. Validate: python .claude/scripts/validate_contracts.py")
    print(f"  4. Commit on a feat/sourcetype-batch branch and open MR")


if __name__ == '__main__':
    main()
