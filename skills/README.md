# Extending the KB

Start with a [prompt](../prompts/README.md). When a workflow recurs, keep the procedure in
one runbook and point any agent-specific skill at it. Register the preferred tool and fallback
in the project's [workflow map](../templates/system-landscape.md#workflow-routing).

Use the [skill contract](../templates/skill.md) to record the trigger, exclusions, input, authoritative sources, allowed reads,
write gates, output, owner and a failure case. Keep credentials in the host's secret store.
Review install scripts and requested permissions before enabling an external package.

For example, a release-check skill could accept a revision and target, read build evidence via
the team's configured connector, and report the matching deployed revision or an evidence gap.
Try a known match, a mismatch, and an unavailable connector. Confirm that none triggers a deploy.
Use the same checks for a replacement tool. For delegation, define one writer and verify the
returned evidence using the [collaboration guide](../knowledge/agent-collaboration.md).

## Optional enforcement

Keep judgment calls in the review guide. Put deterministic checks in a script that a developer
can rerun. Where the host supports hooks, point a pre-submit hook at the same command used by
CI. For example, run `./scripts/validate-kb.sh` from the KB root and propagate its exit status.
Test both a valid change and a broken link in isolated fixtures. Provide a timeout and a clear
error if the checker is missing. Document who can change the hook and how to disable it.

Use host permissions to restrict file, network and tool access. For a read-only review, allow
reads in the chosen project and deny publication and deployment. Verify the policy with a
disposable target and inspect the resulting state. A prompt or a local hook alone cannot
enforce access. Keep policy installation and permission changes under the workspace owner's
control. Recheck after upgrading the host.
