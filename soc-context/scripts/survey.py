#!/usr/bin/env python3
"""
survey.py — Splunk infrastructure survey tool.

Queries a Splunk instance for all active indexes and sourcetypes, maps them to
the SOC analyst framework, identifies coverage gaps, and writes
splunk-infra-seed.md — the unified data-source menu every analyst reads to know
which index and sourcetype to use for their queries.

Usage:
    python3 scripts/survey.py --url https://splunk:8089 --token <token>
    python3 scripts/survey.py --url https://splunk:8089 --token <token> --out .claude/splunk-infra-seed.md
    python3 scripts/survey.py --url https://splunk:8089 --token <token> --no-verify

Environment variables (alternative to flags):
    SPLUNK_URL    Splunk base URL
    SPLUNK_TOKEN  Bearer token

Output is written to splunk-infra-seed.md at the repo root by default.
This file is gitignored — regenerate it whenever the environment changes.
"""

import argparse
import json
import os
import re
import sys
import urllib.request
import urllib.parse
import urllib.error
import ssl
from datetime import datetime, timezone


# ---------------------------------------------------------------------------
# Analyst coverage map
# key   = regex matched against sourcetype (case-insensitive)
# value = analyst name
# ---------------------------------------------------------------------------
ANALYST_MAP = [
    (r"(zeek|bro|corelight)[_:]conn",           "zeek_conn"),
    (r"(zeek|bro|corelight)[_:]http",           "zeek_http"),
    (r"(zeek|bro|corelight)[_:]ssl",            "zeek_ssl"),
    (r"(zeek|bro|corelight)[_:]dns",            "zeek_dns"),
    (r"(zeek|bro|corelight)[_:]smtp",           "zeek_smtp"),
    (r"(zeek|bro|corelight)[_:](files|ssh|smb|ftp|rdp|x509|notice|weird|dce_rpc|"
     r"tunnel|pe|radius|sip|irc|modbus|dnp3|rfb|mqtt|ntp|quic|kerberos|ntlm|ldap|"
     r"ocsp|software|intel|signatures|capture_loss|packet_filter|reporter|stats|"
     r"loaded_scripts|known)",                  "zeek_generic"),
    (r"(xmlwineventlog|wineventlog).*sysmon",   "sysmon_*"),
    (r"^sysmon$",                               "sysmon_*"),
    (r"(xmlwineventlog|wineventlog)[_:]?security$", "windows_security"),
    (r"(xmlwineventlog|wineventlog)[_:]?(system|application|powershell|"
     r"taskscheduler|bits|wmi|applocker|defender)",  "windows_security"),
    (r"pan[_:](traffic|threat|url|hipmatch|globalprotect|system)", "firewall_analyst"),
    (r"cisco[_:](asa|ftd|ios|meraki)",          "firewall_analyst"),
    (r"(checkpoint|cp_log|cp[_:]fw)",           "firewall_analyst"),
    (r"fortinet|fgt[_:](traffic|utm|event)",    "firewall_analyst"),
    (r"(bluecoat|proxysg|proxy[_:]sg)",         "firewall_analyst"),
    (r"(zscaler|zscalernss)",                   "firewall_analyst"),
    (r"(netflow|ipfix|jflow|sflow|cflow)",      "firewall_analyst"),
    (r"^stash$",                                "soc_master_orchestrator"),
    (r"notable",                                "soc_master_orchestrator"),
]

SKIP_INDEXES = {
    "_internal", "_audit", "_introspection", "_telemetry",
    "_thefishbucket", "history", "splunklogger", "defaultdb",
    "_metrics", "_metrics_rollup",
}


def build_ssl_ctx(verify: bool) -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    if not verify:
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
    return ctx


def splunk_search(base_url: str, token: str, spl: str, ssl_ctx: ssl.SSLContext) -> list[dict]:
    url = f"{base_url.rstrip('/')}/services/search/jobs/export"
    params = urllib.parse.urlencode({
        "search": f"search {spl}",
        "output_mode": "json",
        "count": 0,
    }).encode()
    req = urllib.request.Request(url, data=params, method="POST")
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    results = []
    try:
        with urllib.request.urlopen(req, context=ssl_ctx, timeout=120) as resp:
            for raw_line in resp:
                line = raw_line.decode("utf-8").strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if obj.get("result"):
                    results.append(obj["result"])
    except urllib.error.HTTPError as e:
        print(f"  HTTP {e.code} — {e.reason}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"  Connection error: {e.reason}", file=sys.stderr)
        sys.exit(1)
    return results


def match_analyst(sourcetype: str) -> str | None:
    for pattern, analyst in ANALYST_MAP:
        if re.search(pattern, sourcetype, re.IGNORECASE):
            return analyst
    return None


def suggest_analyst(sourcetype: str) -> str:
    st = sourcetype.lower()
    if any(x in st for x in ["aws", "cloudtrail", "guardduty", "s3", "vpc"]):
        return "→ suggest: cloud_aws_analyst"
    if any(x in st for x in ["azure", "o365", "office365", "aad", "entra"]):
        return "→ suggest: cloud_azure_analyst"
    if any(x in st for x in ["gcp", "gcloud", "google_cloud"]):
        return "→ suggest: cloud_gcp_analyst"
    if any(x in st for x in ["linux", "syslog", "auditd", "auth", "secure"]):
        return "→ suggest: linux_endpoint_analyst"
    if any(x in st for x in ["edr", "crowdstrike", "falcon", "carbon_black", "sentinelone"]):
        return "→ suggest: edr_analyst"
    if any(x in st for x in ["email", "exchange", "proofpoint", "mimecast"]):
        return "→ suggest: email_gateway_analyst"
    if any(x in st for x in ["iis", "apache", "nginx", "httpd"]):
        return "→ suggest: web_server_analyst"
    if any(x in st for x in ["vpn", "radius", "tacacs", "openvpn"]):
        return "→ suggest: vpn_analyst"
    if any(x in st for x in ["db", "oracle", "mssql", "mysql", "postgres"]):
        return "→ suggest: database_analyst"
    return "→ suggest: review manually"


def fmt_count(n: str) -> str:
    try:
        return f"{int(n):,}"
    except (ValueError, TypeError):
        return str(n)


def fmt_time(epoch: str) -> str:
    try:
        return datetime.fromtimestamp(float(epoch), tz=timezone.utc).strftime("%Y-%m-%d")
    except (ValueError, TypeError):
        return "unknown"


def main():
    parser = argparse.ArgumentParser(description="Survey Splunk and generate splunk-infra-seed.md")
    parser.add_argument("--url",       default=os.environ.get("SPLUNK_URL"),   help="Splunk base URL")
    parser.add_argument("--token",     default=os.environ.get("SPLUNK_TOKEN"), help="Splunk bearer token")
    parser.add_argument("--out",       default=None,                           help="Output path (default: splunk-infra-seed.md at repo root)")
    parser.add_argument("--no-verify", action="store_true",                    help="Disable SSL verification")
    parser.add_argument("--window",    default="-7d",                          help="Lookback window (default: -7d)")
    args = parser.parse_args()

    if not args.url or not args.token:
        parser.error("--url and --token are required (or set SPLUNK_URL / SPLUNK_TOKEN)")

    # Default output next to CLAUDE.md so all agents can reference it
    out_path = args.out or os.path.join(os.path.dirname(__file__), "..", ".claude", "splunk-infra-seed.md")
    out_path = os.path.abspath(out_path)

    ssl_ctx = build_ssl_ctx(not args.no_verify)
    print(f"[survey] Connecting to {args.url}  window={args.window}")

    # Query 1: sourcetype + index inventory
    print("[survey] Fetching sourcetype/index inventory...")
    rows = splunk_search(args.url, args.token, (
        f"| tstats count min(_time) as first_seen max(_time) as last_seen "
        f"WHERE index=* earliest={args.window} "
        f"groupby index sourcetype | sort -count"
    ), ssl_ctx)

    if not rows:
        print("[survey] tstats empty, trying metadata fallback...")
        rows = splunk_search(args.url, args.token, (
            "| metadata type=sourcetypes index=* "
            "| eval first_seen=strftime(firstTime,'%Y-%m-%d'), last_seen=strftime(lastTime,'%Y-%m-%d') "
            "| table index sourcetype totalCount firstTime lastTime"
        ), ssl_ctx)

    # Query 2: notable index
    print("[survey] Checking notable index...")
    notable_rows = splunk_search(args.url, args.token, (
        f"| tstats count WHERE index=notable earliest={args.window} groupby index sourcetype | sort -count"
    ), ssl_ctx)

    # Build inventory
    inventory: dict[str, dict[str, dict]] = {}
    for row in rows:
        idx = row.get("index", "unknown")
        st  = row.get("sourcetype", "unknown")
        if idx in SKIP_INDEXES:
            continue
        inventory.setdefault(idx, {})[st] = {
            "count":      row.get("count", "?"),
            "first_seen": fmt_time(row.get("first_seen", "")),
            "last_seen":  fmt_time(row.get("last_seen",  "")),
        }
    for row in notable_rows:
        idx = row.get("index", "notable")
        st  = row.get("sourcetype", "stash")
        inventory.setdefault(idx, {})[st] = {
            "count": row.get("count", "?"), "first_seen": "—", "last_seen": "—",
        }

    # Classify coverage
    covered:   dict[str, list[tuple]] = {}
    uncovered: list[tuple] = []
    for idx, sourcetypes in inventory.items():
        for st, meta in sourcetypes.items():
            analyst = match_analyst(st)
            if analyst:
                covered.setdefault(analyst, []).append((idx, st, meta))
            else:
                uncovered.append((idx, st, meta))

    # Generate markdown
    now_str = datetime.now(tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# splunk-infra-seed.md",
        "",
        f"> Generated by `scripts/survey.py` on {now_str}",
        f"> Splunk: `{args.url}` | Window: `{args.window}`",
        "",
        "This file is the **data-source menu** for all SOC agents. Every analyst reads",
        "this file to know which `index` and `sourcetype` to use for their queries.",
        "Regenerate with `python3 scripts/survey.py` whenever the environment changes.",
        "This file is gitignored — do not commit it.",
        "",
        "---", "",
        "## Coverage Summary", "",
        "| Metric | Count |", "|---|---|",
        f"| Indexes with data | {len(inventory)} |",
        f"| Unique sourcetypes | {sum(len(v) for v in inventory.values())} |",
        f"| Sourcetypes with analyst coverage | {sum(len(v) for v in covered.values())} |",
        f"| Sourcetypes without analyst coverage | {len(uncovered)} |",
        "", "---", "",
        "## Analyst Data-Source Map", "",
        "Use `index IN (...)` and `sourcetype IN (...)` exactly as listed.", "",
    ]

    analyst_order = [
        "soc_master_orchestrator",
        "zeek_conn", "zeek_http", "zeek_ssl", "zeek_dns", "zeek_smtp", "zeek_generic",
        "sysmon_*", "windows_security", "firewall_analyst",
    ]
    extra = sorted(set(covered.keys()) - set(analyst_order))
    for analyst in analyst_order + extra:
        entries = covered.get(analyst)
        if not entries:
            continue
        lines += [f"### `{analyst}`", "",
                  "| Index | Sourcetype | Events (window) | First Seen | Last Seen |",
                  "|---|---|---|---|---|"]
        for idx, st, meta in sorted(entries, key=lambda x: (x[0], x[1])):
            lines.append(f"| `{idx}` | `{st}` | {fmt_count(meta['count'])} | {meta['first_seen']} | {meta['last_seen']} |")
        indexes     = sorted({e[0] for e in entries})
        sourcetypes = sorted({e[1] for e in entries})
        lines += ["", "**SPL prefix:**", "```spl",
                  f"index IN ({', '.join(f'\"{ i}\"' for i in indexes)})",
                  f"sourcetype IN ({', '.join(f'\"{s}\"' for s in sourcetypes)})",
                  "```", ""]

    lines += ["---", "", "## Uncovered Sourcetypes", "",
              "These sourcetypes have data but no analyst. Suggestions are heuristic.", "",
              "| Index | Sourcetype | Events | Last Seen | Suggestion |", "|---|---|---|---|---|"]
    for idx, st, meta in sorted(uncovered, key=lambda x: (x[0], x[1])):
        lines.append(f"| `{idx}` | `{st}` | {fmt_count(meta['count'])} | {meta['last_seen']} | {suggest_analyst(st)} |")

    lines += ["", "---", "", "## Full Index Inventory", "",
              "| Index | Sourcetype Count | Total Events (window) |", "|---|---|---|"]
    for idx in sorted(inventory.keys()):
        sts   = inventory[idx]
        total = sum(int(m["count"]) for m in sts.values() if str(m["count"]).isdigit())
        lines.append(f"| `{idx}` | {len(sts)} | {total:,} |")

    suggestions: dict[str, list[str]] = {}
    for _, st, _ in uncovered:
        s = suggest_analyst(st)
        if "suggest:" in s:
            label = s.split("suggest:")[1].strip()
            suggestions.setdefault(label, []).append(st)
    if suggestions:
        lines += ["", "---", "", "## Suggested New Analysts", "",
                  "| Suggested Analyst | Sourcetypes That Would Use It |", "|---|---|"]
        for label, sts in sorted(suggestions.items()):
            lines.append(f"| `{label}` | {', '.join(f'`{s}`' for s in sorted(sts))} |")

    content = "\n".join(lines) + "\n"
    with open(out_path, "w") as f:
        f.write(content)

    print(f"[survey] Indexes:    {len(inventory)}")
    print(f"[survey] Covered:    {sum(len(v) for v in covered.values())} sourcetypes")
    print(f"[survey] Uncovered:  {len(uncovered)} sourcetypes")
    print(f"[survey] Written to: {out_path}")


if __name__ == "__main__":
    main()
