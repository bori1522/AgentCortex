# Environment Configuration

## Active Environment
Controlled by env var: $ENV_TARGET
Values: prod | staging | dev

## Splunk
| Environment | URL | Index Prefix |
|-------------|-----|--------------|
| prod | splunk-prod.internal:8089 | (none) |
| staging | splunk-staging.internal:8089 | staging_ |
| dev | localhost:8089 | dev_ |

Primary indexes: endpoint, network, auth, cloud, dns, proxy

## Okta
| Environment | Tenant |
|-------------|--------|
| prod | company.okta.com |
| staging | company-staging.okta.com |
| dev | company-dev.okta.com |

## Known Noise Sources (exclude from detections unless specifically hunting)
- Backup server IPs: [fill in] — high scheduled task volume, normal
- Vulnerability scanner: [fill in] — high network scan volume, expected
- Service accounts with high auth volume: [fill in]

## Asset Criticality Register
See: [link to CMDB or asset register]
Criticality tiers: critical | high | medium | low

## Network Segments
- [fill in production segment]
- [fill in dev/staging segment]
- [fill in DMZ]

## AWS Accounts
| Account Name | Account ID | Purpose |
|-------------|------------|---------|
| prod-main | [fill in] | Production workloads |
| prod-security | [fill in] | Security tooling |
| dev | [fill in] | Development |

## Credential References
All credentials referenced as environment variables.
Never store actual values in this repo.
See secrets management: [link to vault/secrets store]
