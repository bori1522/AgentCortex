# Skill: Code Review

## Purpose
Review code contributions for correctness, security, maintainability, and adherence to SOC platform standards.

## When to Apply
- Before merging any Python code to the main branch
- When reviewing a new tool integration
- When a subagent produces code as output
- During PR review for non-Markdown contributions

## Inputs Required
- Code to review (Python, YAML, SPL, or other)
- Context: what is this code supposed to do?
- Target platform: where will this run?

## Process
1. Correctness: does it do what it claims? are edge cases handled?
2. Security: hardcoded secrets? injection vulnerabilities? excessive permissions?
3. SOC standards: type hints? docstrings? error handling? logging?
4. Performance: will this scale to production data volumes?
5. Maintainability: would another team member understand this in 6 months?
6. Dependencies: are new dependencies justified and approved?

## Red Flags (block PR)
- Hardcoded credentials or tokens
- No error handling on external API calls
- SQL/SPL injection via unsanitized input
- Missing type hints on public functions
- No logging on failure paths

## Outputs
Review summary: approved / approved with comments / changes requested
List of findings with severity (blocker / suggestion) and recommended fix.

## Examples
Input: Python script that calls an external API to enrich an alert
- Has hardcoded API token in source → BLOCKER, request env var refactor
- Calls API in a loop without rate-limit handling → SUGGESTION, recommend backoff
- No type hints on public functions → BLOCKER per SOC standards
- All other criteria pass

Output:
  Status: changes requested
  Findings:
    [BLOCKER] Hardcoded API token at line 12 — replace with os.getenv('API_TOKEN')
    [BLOCKER] Missing type hints on enrich_alert() — add per SOC code style
    [SUGGESTION] Consider exponential backoff on 429 responses around line 45
