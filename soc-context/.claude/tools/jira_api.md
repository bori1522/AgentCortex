# Tool: Jira API

## Type
rest_api

## Connection
Base URL: $JIRA_BASE_URL
Project key for SOC tickets: $JIRA_SOC_PROJECT

## Authentication
API Token. Reference env vars: $JIRA_USER, $JIRA_API_TOKEN

## Capabilities
- Create incident tickets
- Update ticket status and add comments
- Search tickets by JQL
- Link related tickets
- Attach evidence files

## Usage Examples
"Use jira_api to create a High severity ticket for this incident with the triage summary"
"Use jira_api to update ticket SOC-1234 status to In Progress"

## Known Limitations
- File attachment size limit: 10MB
- JQL query complexity limit applies for large searches

## Owner
SOC Operations team
