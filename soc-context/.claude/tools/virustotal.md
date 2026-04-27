# Tool: VirusTotal API

## Type
rest_api

## Connection
Base URL: https://www.virustotal.com/api/v3

## Authentication
API Key. Reference env var: $VT_API_KEY

## Capabilities
- File hash reputation lookup (MD5, SHA1, SHA256)
- IP address reputation and passive DNS
- Domain reputation and WHOIS
- URL scan and reputation
- Related indicators (files seen communicating with an IP, etc.)

## Usage Examples
"Use virustotal to check reputation of hash abc123..."
"Use virustotal to get passive DNS for domain evil.example.com"
"Use virustotal to look up this IP and return detection ratio"

## Known Limitations
- Public API: 4 lookups/min, 500/day
- Enterprise API required for bulk lookups and premium data
- Results lag 5-15 min for new submissions

## Owner
Threat Intelligence team
