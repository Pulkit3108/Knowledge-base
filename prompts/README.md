# Reusable prompts

Replace bracketed text with your target. Follow the workspace's access and publication rules.
Choose the prompt for the current step. Keep evidence in the owning task.

## Onboard

> Inspect [repository] read-only. Find its instructions, entry points, test commands, owners,
> trusted sources and available tools. Cite the files you used. Draft a project overview, a
> route from one common question to a safe read, and the smallest missing decisions. Flag any
> conflict with the existing KB. Verify the route before recommending it.

## Research

> Answer [question] from [primary sources]. Report observations, inferences, conflicts, and
> what could make the answer stale. Suggest a durable destination or a deferred intake entry.

## Design interview

> Read [request], the current behavior and relevant decisions. List what the sources settle.
> Ask one decision-changing question at a time, starting with the highest-impact unknown.
> Give a concrete example, your recommended choice and the trade-off. Explore failure cases,
> compatibility, ownership and exclusions where relevant. Stop once the outcome and checks
> are clear. Summarize agreed terms, decisions, remaining assumptions and acceptance examples.

## Implement

> Follow [spec] for [criterion IDs]. Trace the affected callers and contracts. Plan one
> observable slice. Follow the [test-first workflow](../runbooks/end-to-end-agent-workflow.md#test-first-implementation)
> where applicable. Report the diff, observed results and remaining criteria.

## Debug

> Reproduce [symptom] with the smallest safe input. Compare a passing case. Name competing
> explanations, run the check that distinguishes them and repeat the reproduction after any
> authorized fix. Explain remaining uncertainty.

## Test

> Map [criteria] to existing checks. Identify uncovered boundaries and failure paths. Run the
> smallest permitted checks and report the revision, input, expected result and actual result.
> Identify any dependency simulated by a test double.

## Review

> Compare [revision] with [base]. Trace changed behavior through callers. Assess each spec
> criterion and the applicable engineering standards in two independent passes. Report
> a verdict and evidence gaps for each pass. For each defect give the trigger,
> consequence, source location and a check that would catch it. Identify pre-existing issues.

## Maintain

> Run the read-only KB audit. Recheck flagged guidance against its owners. Report broken
> routes, stale claims, unowned evidence and proposed repairs. Preserve shared files and
> leave deletion and publication for separate authorization.
