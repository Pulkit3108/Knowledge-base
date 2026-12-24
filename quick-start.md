# Quick Start

This is the canonical workflow for maintaining and using this knowledge base.

## 1. Establish Project Context

Complete `knowledge/project-overview.md` with the repository purpose, architecture, important
commands, ownership boundaries, external systems, and known risks. Link authoritative sources
instead of copying large documents.

Create a project-specific system landscape from `templates/system-landscape.md` so an agent can
resolve repositories, services, environments, pipelines, APIs, databases, observability, runtime
targets, owners, and available capabilities. Use
`knowledge/operational-access-and-environments.md` as the default permission model and document
stricter project exceptions.

For a first adoption, use the [onboarding prompt](prompts/README.md#onboard) and
[worked example](examples/README.md). Link the project's own [architecture map](templates/architecture.md)
from its overview. Put deferred sources in [intake](intake/README.md).

## 2. Start Non-Trivial Work

Look for the same workstream in active and paused notes before creating one. In an adopted KB,
start a new workstream with

```bash
./scripts/new-task.sh short-task-name
```

Use one note per workstream. Update the existing note when a task continues across sessions or
agents. Do not create parallel notes merely because the chat or agent changed.

Keep these fields current:

- objective and scope;
- latest confirmed state;
- current conclusion;
- decisions and reasons;
- blockers and open questions;
- exact next action;
- validation performed;
- repository, branch, and working-tree state when relevant.

A task note is a compact continuation record, not a chronological transcript.

## 3. Use Spec-Driven Development

For work that changes behavior, start with the intended outcome and observable acceptance
criteria. Use the owning project's existing spec or issue if it already captures the contract.
For a small, understood fix, the task note can capture the expected behavior and check. For new
features, cross-component changes, or unclear requirements, use the
[specification template](templates/spec.md) if the team has no format.

Follow the [spec-driven delivery workflow](runbooks/end-to-end-agent-workflow.md#spec-driven-development)
to explore current behavior, settle design questions, plan an end-to-end slice, implement it,
and compare the result to the spec. Keep the spec or issue link, current slice, and test results
in the task note. Read-only investigation follows the evidence order below.

### Evidence Order

Use this evidence order:

1. current source code, configuration, and tests;
2. official or primary external sources;
3. current live-system evidence when authorized and necessary;
4. maintained durable knowledge;
5. raw artifacts and older task notes;
6. explicitly labeled assumptions.

Keep raw evidence under `artifacts/`. Put reusable conclusions under `knowledge/`. Put repeatable
steps under `runbooks/`.

The [delivery runbook](runbooks/end-to-end-agent-workflow.md) also covers pull requests, releases,
runtime verification, and when authorization is required.

## 4. Validate Proportionally

Choose checks based on the change and risk. Examples include:

- formatting or link checks for documentation;
- focused tests for behavior changes;
- syntax or static analysis for scripts and configuration;
- source-to-output comparison for generated artifacts;
- readback after an authorized external write.

Run `./scripts/validate-kb.sh` whenever files, routing, templates, task lifecycle, or repository
instructions change.

Use the [read-only audit](scripts/README.md) for a combined structure, age and retention review.
Before saving output, follow [artifact ownership](artifacts/README.md#ownership-and-retention).

## 5. Promote Reusable Knowledge

Promote a conclusion only when it is stable, useful beyond the task, and supported by a source.

- update an existing note before adding a new one;
- include sources, confidence, and a clear staleness condition;
- keep volatile identifiers and dated investigation detail in the task note or artifact;
- convert a workflow into a runbook after it repeats or is important enough to standardize;
- convert manual maintenance into a script only when deterministic automation adds value.

Use the promotion ladder in `knowledge/knowledge-lifecycle.md` to decide whether repeated work
belongs in durable knowledge, a runbook, a script, a reusable skill, or an MCP integration. The
same observation should have one canonical home; other documents should link to it.

## 6. Review Freshness

Treat `Review When` as the primary trigger. Recheck guidance when its source, dependency,
environment, owner, or contract changes even if the review date is recent.

Use a periodic age check as a backstop:

```bash
./scripts/check-freshness.sh
./scripts/check-freshness.sh --max-age-days 30
```

Follow `runbooks/knowledge-freshness-review.md` before changing review dates. A review date records
completed verification; it must not be advanced merely to make the check pass.

## Resume In A Fresh Session

Point the session to the existing task note. Use its handoff to verify the checkout, branch,
revision, and working-tree ownership against current Git state before continuing. Recover the last
verified result, unresolved blocker if any, next action, and what would prove it succeeded.

For a new workstream, begin with the request and the owning source. For either entry point:

1. Confirm the effective instructions, target, revision, available tools and permission boundary.
2. Read the relevant spec and recent changes. Pick the first unfinished criterion whose
   dependencies are satisfied. Check whether earlier evidence still applies to this revision.
3. Run the smallest permitted baseline check through the normal entry point. Record any existing
   failure or missing prerequisite before editing. Pause dependent changes if the result conflicts
   with the contract. Reuse the same check at handoff and identify the next outstanding criterion.

## 7. Close Or Pause The Task

Before starting a temporary service, session, or other resource, record its exact identifier,
prior state, and how to stop it in the task note. At closeout or pause, stop task-owned temporary
resources that are no longer needed through their owning tool and verify the resulting state.
Preserve shared resources and restore temporary changes to pre-existing state. Record any resource
left running, why it is needed, and how to stop it.

For a paused task:

1. set its state to `on-hold` and fill the handoff’s `resume condition` field;
2. record the blocker and exact resume condition;
3. move it from `tasks/active/` to `tasks/on-hold/`.

To resume, check the condition, move the same note back to `tasks/active/`, set its state
to `open`, and update the date and next action.

For a completed task:

1. reconcile the conclusion and verification;
2. promote durable knowledge and procedures;
3. set its state to `closed` and record the closure date in `last updated`;
4. move it to `tasks/archive/`;
5. apply the team's retention policy to the note and its task-owned artifacts. Before retiring
   evidence, check whether active work or maintained reports still rely on it. Link durable
   guidance to the owning source or retained evidence.

## Document Metadata

Maintained knowledge and runbooks should include:

- `Last Reviewed`: when the guidance was last checked;
- `Sources`: authoritative inputs or code paths;
- `Confidence`: high, medium, or low;
- `Review When`: the condition that makes the note potentially stale.

References should identify the authority precisely enough to recheck the claim. Prefer a
repository-relative source path plus a stable symbol or heading, an official external URL with the
date checked, or environment and capture time for live evidence. Do not cite a task note as the
sole authority for durable knowledge.

Task notes and raw artifacts do not use this metadata contract because their lifecycle and
provenance are recorded differently.

## Git And External Writes

Editing permission is not publishing permission. Require explicit user authorization before
committing, pushing, creating or merging pull requests, deploying, changing tickets or documents,
or mutating external systems. Verify the exact target and read back the result when practical.

Relevant read-only inspection may include source and PRs, build and deployment status and logs,
safe APIs, bounded database queries, logs, metrics, alarms, traces, Kubernetes resources, and
authorized external context. Classify the actual operation rather than relying only on an HTTP
method, SQL keyword, or tool name. Follow `knowledge/operational-access-and-environments.md`.
