# Tool: Okta API

## Type
rest_api

## Connection
Base URL: https://<tenant>.okta.com/api/v1
Set tenant via: $OKTA_TENANT

## Authentication
API Token (SSWS). Reference env var: $OKTA_API_TOKEN
Scopes needed: okta.logs.read, okta.users.read, okta.groups.read

## Capabilities
- GET /logs — system log events with filter support
- GET /users/{userId} — user profile and status
- GET /users/{userId}/factors — enrolled MFA factors
- GET /groups — group membership
- GET /policies — sign-on and password policies

## Usage Examples
"Use okta_api to get system log events for user X@company.com in the last 48 hours"
"Use okta_api to check MFA factor enrollment for this user"

## Known Limitations
- Rate limit: 600 requests/min for /logs endpoint
- Log retention: 90 days in Okta (use Splunk for longer history)
- Pagination required for large result sets (nextLink header)

## Owner
Platform Engineering team
