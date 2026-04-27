# Command: /new_sourcetype_subagent

Specialized version of /new_subagent for per-sourcetype experts that follow
the SOURCETYPE_FRAMEWORK header contract.

Important: sourcetype subagents are DATA EXPERTS, not detection authors. They
answer questions about their data. They do NOT define detections, score severity,
or recommend response actions. Detection logic belongs in skills.

When this command is invoked, do the following:

1. Ask: "What is the exact Splunk sourcetype string?" (e.g., zeek:http, pan:traffic, WinEventLog:Security)
2. Ask: "List 5-10 key fields in this sourcetype's schema"
3. Ask: "What are 3-5 common query patterns? (filtering, grouping, aggregating — pure data operations)"
4. Ask: "What known noise should be filtered? (high-volume hosts, scheduled jobs, etc.)"
5. Ask: "What are 3-5 example questions an analyst would route to this subagent?
       (questions about THE DATA, not 'is this malicious')"
6. Generate the file using the SOURCETYPE_FRAMEWORK header contract
   (Identity, Sourcetype, Tools I Use, Schema, Common Query Patterns, Known Noise,
    What to Ask Me, Output Format — NO Skills, NO Detections)
7. Slugify the sourcetype name: replace `:` and special chars with `_`
8. Write to: subagents/sourcetypes/<slug>.md
9. Output the git commands:
    git checkout -b feat/sourcetype/<slug>
    git add subagents/sourcetypes/<slug>.md
    git commit -m "feat(sourcetype): add <sourcetype>"
10. Remind: also update agents/data_router.md to include the new subagent in
    its "Subagents I Can Invoke" list and add a routing rule to "Routing Rules".

## If the analyst includes detection logic in their answers
Redirect them: "That sounds like detection logic. Sourcetype subagents only know
their data. Add the detection pattern as a skill (run /new_skill) so it can be
applied to data returned by this subagent or any other relevant subagent."

## Alternative: Auto-Discovery
For batch creation, run scripts/discover_sourcetypes.py against the connected
Splunk instance. It generates stubs for the top-N sourcetypes by volume.
Stubs require analyst review and refinement before merge.
