# Extending the KB

Start with a [prompt](../prompts/README.md). When a workflow recurs, keep the procedure in
one runbook and point any agent-specific skill at it. Register the preferred tool and fallback
in the project's [workflow map](../templates/system-landscape.md#workflow-routing).

For each extension, record the trigger, exclusions, input, authoritative sources, allowed reads,
write gates, output, owner and a failure case. Keep credentials in the host's secret store.
Review install scripts and requested permissions before enabling an external package.

For example, a release-check skill could accept a revision and target, read build evidence via
the team's configured connector, and report the matching deployed revision or an evidence gap.
Try a known match, a mismatch, and an unavailable connector. Confirm that none triggers a deploy.
Use the same checks for a replacement tool. For delegation, define one writer and verify the
returned evidence using the [collaboration guide](../knowledge/agent-collaboration.md).
