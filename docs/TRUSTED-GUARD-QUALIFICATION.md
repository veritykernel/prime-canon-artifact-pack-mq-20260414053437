# Protected-base guard qualification

The source repair in PR #2 reached protected `main` through the merge queue at
`9d128bfeefe6fff68bc4e4346fe6027a8b2ea3fa`. Its tree
`90bfc62ba9e341b7fbfb8de95ea87908c04ad553` matches the independently
approved source head `ac98567c11b1993e32708117aa8bafd5d8a661a7`.

The source PR's first merge-group run could not execute the newly introduced
`publish-guard-trusted` script from its older base. That check was not then
required; the existing required `publish-guard-check` succeeded and the queue
merged the PR. This documentation-only successor exercises the trusted guard
with the installed protected base. Require its exact-head hosted success before
adding `publish-guard-trusted` to the active strict app-bound ruleset.

The updated rule must preserve the merge queue and require `validate`,
`publish-guard-check`, and `publish-guard-trusted` from GitHub Actions, plus a
last-push human review and code-owner review, with no bypass actors. Check the
merge-group run and protected default after merging this canary.

This source and branch-protection qualification does not issue signer approval,
promote canon, publish to the operator stage, run the external proof fixture,
rescan Daybreak, or change finding status.
