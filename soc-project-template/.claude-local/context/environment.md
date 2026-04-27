# Project Environment Overrides

## Purpose
This file overrides or supplements the shared environment context
from `.claude/context/environment.md` for this specific project.

## Active Environment
ENV_TARGET: [prod | staging | dev]

## Splunk Overrides
# If this project uses a different Splunk instance or index set:
# Primary instance: [override URL or leave blank to use shared default]
# Project-specific indexes: [list any additional indexes]
# Project-specific saved searches: [list]

## Project-Specific Noise Sources
# Sources that generate expected noise in the context of this project:
# [fill in]

## Project-Specific Asset Scope
# Key assets in scope for this project:
# [fill in from CMDB]

## Credentials
# All credentials referenced as env vars.
# Project-specific vars (in addition to shared vars in .claude/context/environment.md):
# $PROJECT_SPECIFIC_TOKEN — [description of what this accesses]

## Notes
[Any other environment context specific to this project]
