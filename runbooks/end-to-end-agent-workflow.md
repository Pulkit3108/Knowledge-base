# Runbook: End-To-End Agent Workflow

## Metadata

- Last Reviewed: 2026-12-12
- Sources: `../quick-start.md`, `../knowledge/operational-access-and-environments.md`,
  repository-owned delivery conventions, [design interviews](https://www.aihero.dev/skills-grill-with-docs),
  [prototyping](https://www.aihero.dev/skills-prototype), [tracer bullets](https://www.aihero.dev/tracer-bullets),
  [splitting work into tickets](https://www.aihero.dev/skills-to-tickets),
  [test-first implementation](https://www.aihero.dev/skills-implement),
  [two-pass review](https://www.aihero.dev/skills-code-review),
  [verification loops](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills),
  [project instructions and planning](https://claude.com/resources/articles/using-claude-md-files),
  and [long-running agent handoffs](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- Confidence: high
- Review When: permission policy, branch or PR convention, CI/CD workflow, environment mapping, or
  external integration changes

## When To Use This

Use this workflow for non-trivial investigation, implementation, review, delivery, or operational
verification that can span source control, external context, CI/CD, deployed environments,
databases, observability, or Kubernetes.

## Do Not Use This When

- A narrower project runbook owns the workflow.
- The user requested only an explanation or one bounded read.
- The exact repository, target environment, authenticated identity, or permission boundary cannot
  be established.
- Required access is unavailable and the user has not approved a different route.

## Prerequisites

- Required access: read access to relevant source and evidence; write access only for authorized
  actions.
- Required tools: current local source where available, plus configured integrations for required
  external systems.
- Required inputs: verifiable outcome, scope, acceptance evidence, target system or repository, and
  known constraints.
- Required authorization: explicit current approval for every commit and push and for each material
  external write not already requested as the exact action.

## Spec-Driven Development

Use the following sequence for behavior changes. Apply the procedure below for operational or
delivery steps in scope. For a small fix with a clear contract, record the failing example,
expected result, and check in the task note.

1. **Explore.** Read the affected entry point, callers, current tests, and relevant knowledge routes.
   Compare the requested outcome with current behavior. Keep read-only investigation focused on
   facts that can change the spec or implementation.
2. **Specify.** State the outcome, scope, constraints, and observable acceptance criteria with
   stable IDs. Include relevant failure and compatibility cases. Keep the agreed contract in the
   owning project's spec or issue and link it from the task note. If a change spans repositories,
   use one canonical contract and link each component's owner and work item.
3. **Plan.** [Split larger specs into work items](#work-items). Map each criterion to the smallest check that can prove it through the normal entry
   point. Record the affected components, first deliverable slice, and checks in the task note.
   Resolve any open question that changes the contract, safety, or evidence before implementing
   the affected slice.
4. **Implement and verify.** Use [test-first implementation](#test-first-implementation) for
   testable behavior. Record the criterion ID, input,
   observed output, and evidence. Track failures and cases that still need verification.
5. **Review and hand off.** Compare the final diff and checks with the agreed criteria. If the
   implementation exposes a conflict, document the difference and align with the owner on
   any change to the contract. Leave the task note with the spec link, verification results,
   and the next action.

For example, a task creation command needs to reject invalid names. A criterion can state that
running `./scripts/new-task.sh Bad-Name` returns exit status `2` and creates no task note.
Record the result of both assertions. This check covers invalid input. Successful task creation
is a separate criterion when that behavior is in scope.

### Work items

Keep a small fix in one item. Split larger specs into independently verifiable outcomes.
Each item should name its criterion IDs, owner, prerequisites, permitted scope, observable
result and check. Include decisions that still need a human. Link dependencies by ID and
check that the first item can start without waiting on a later one. Keep a draft local until
the team authorizes tracker writes. See the [spec template](../templates/spec.md).

### Test-first implementation

1. **Red.** Pick one criterion and write or select a focused test through a stable interface.
   Observe the expected failure. Resolve unrelated setup errors first. If it already passes,
   check that the assertion would catch a regression before changing behavior.
2. **Green.** Make the smallest change that satisfies that example and rerun the same test.
3. **Refactor.** Simplify within scope while keeping the test green. Check affected callers
   and failure paths before taking the next slice.

For exploratory prototypes or changes without an executable test surface, record a reproducible
before-and-after observation and the remaining uncertainty. Use [agent trials](../evaluations/README.md)
when assessing changes to agent guidance.

## Procedure

### 1. Establish The Work Contract

Define the outcome, in-scope and out-of-scope areas, success evidence, risks, and permission gates.
Create or resume exactly one active task note. Record repository, branch, worktree ownership, target
system, and the next action. When requirements are unclear, check existing code and domain
documentation before starting a [design interview](../prompts/README.md#design-interview).
Record shared meanings in the [domain guide](../templates/domain.md). Capture the
agreed terms and acceptance examples in the task or specification. Update the owning glossary or
decision record when an agreed term or durable decision is useful beyond this task.
When a design question needs an experiment, name the question and what observation would settle
it. Use an isolated prototype with approved fixtures and plan its cleanup before running it.
Record the decision and evidence in the task note. A simulated result supports the design
decision within the experiment's scope.

### 2. Resolve The System And Environment

Use the system landscape to map the request to the correct repositories, services, dependencies,
environment, account or region, cluster, namespace, API, database, pipeline, and observability
sources. State assumptions and stop when strong signals conflict. Never use a KB branch as evidence
of an application's deployed revision.

### 3. Gather Current Evidence

Read the smallest authoritative set needed:

1. current code, configuration, tests, and repository conventions;
2. issue, design, documentation, or chat context when relevant;
3. PR, build, deployment, and artifact metadata;
4. safe API and database reads;
5. logs, metrics, alarms, traces, Kubernetes state, and existing diagnostics.

Separate confirmed facts, evidence-backed inferences, assumptions, and unknowns. Record large raw
outputs as redacted artifacts only when they are necessary.

### 4. Select Capabilities

Use the [system landscape's workflow routes](../templates/system-landscape.md#workflow-routing) to
choose the tool for each need. Verify the available operation, target, and identity. Record any
missing capability or failed access check with its effect on validation. If a needed
capability is missing, follow the capability-gap process in
`../knowledge/agent-collaboration.md`; do not invent commands or silently switch integrations.

### 5. Prepare The Change

Inspect repository state, remote, default and destination branches, ownership, and unrelated work.
Use the consuming repository's branch convention. When local branch creation is permitted, start
from the verified intended base. Make the smallest complete implementation and keep code,
configuration, tests, and documentation aligned.

For a multi-layer feature, start with one small end-to-end slice that crosses the least certain
boundary through the usual entry point. Record the input, expected observable result, and authorized
check before implementation. Verify that slice before expanding to other cases. When a slice
has separate acceptance criteria or an independent owner, track it in the team's work system
and link it from the task note. For a defect, reproduce the observed failure where practical
and use the same check after the fix.

Do not commit or push without explicit current approval.

### 6. Validate Locally

Run focused checks first and broader checks in proportion to risk. For each material behavior,
record the check, input, expected and observed results, and the revision or environment when
relevant. Use that evidence to decide whether the work is ready. Keep unverified behavior explicit.
Inspect the complete diff for unrelated changes, secrets, generated output, and unsupported claims.

### 7. Publish Git Changes

At the approval gate, show the exact repository, branch, staged scope, validation, and intended
commit. After approval:

1. verify the remote destination has not unexpectedly advanced;
2. stage only owned files and inspect the staged diff;
3. commit with the repository's required format;
4. push the exact branch; and
5. verify local and remote heads match.

Treat commit and push as separate authorized actions when project policy requires it.

### 8. Create Or Update The Pull Request

Use the repository template and conventions. Without a stronger format, include:

- outcome and motivation;
- scoped changes;
- acceptance criteria verified, supporting evidence, and checks still pending;
- compatibility, security, data, and operational risks;
- deployment, rollback, or recovery notes;
- linked issue, design, evidence, and dependencies.

PR creation is an external write. Create it only when explicitly requested, then read it back and
verify repository, source, destination, title, body, head revision, checks, and URL.

### 9. Review The Pull Request

For review, inspect the exact PR head and merge-base diff. Trace affected callers, contracts,
authorization, persistence, concurrency, failure handling, tests, deployment effects, and downstream
consumers as relevant. Review the same revision in two passes. Start each from its own inputs
before reading the other verdict. A single reviewer can run both passes.

| Pass | Inputs | Report |
| --- | --- | --- |
| Spec | Agreed criteria, examples, diff and observable results | Covered, contradicted or unverified for each ID, with evidence |
| Standards | Repository guidance, diff, affected callers and tests | Violated rules, concrete impact, source locations and missing checks |

Report both verdicts even when only one has findings. State which checks remain blocked.
Keep CI, approval and deployment status separate.

Preparing findings is read-only. Publishing comments, a review, approval, requested changes, merge,
close, or retarget is an external write and requires approval for that action.

### 10. Observe Build And Deployment

Read build and deployment status, stage results, tests, artifacts, approvals, and logs. Trigger,
retry, cancel, promote, deploy, or roll back only with explicit approval. Verify the exact revision
and target environment rather than assuming a successful build is deployed.

### 11. Verify Runtime Behavior

Use safe reads from APIs, databases, logs, metrics, alarms, traces, Kubernetes, and existing
diagnostic captures. Correlate environment, time, version, request or trace identifier, pod or
instance, and deployment. Passing tests or a healthy dashboard alone does not prove end-to-end
behavior.

Any repair, API mutation, database write, workload change, profiler attachment, diagnostic capture,
or external update requires its own approval and readback.

### 12. Close Or Hand Off

Reconcile the final outcome, validation, unresolved risk, and exact next action in the task note.
If a recurring failure or difficult handoff exposed a gap, identify the smallest change that
would have caught it and verify it against the original case. Fix the route for a discovery gap,
the owning runbook for a judgment call, or an existing validator for a repeatable check. Promote
only stable, source-backed knowledge. Archive or pause the task note according to
[Quick Start](../quick-start.md#7-close-or-pause-the-task).

## Stop Conditions

- Stop when identity, repository, base, environment, target, authorization, or expected state is
  unclear.
- Stop when current authoritative sources conflict and the conflict changes the safe action.
- Stop before a mutation when only read permission exists.
- Stop when a required integration fails; diagnose the configured route and ask before switching.
- Stop when validation cannot establish the requested outcome and report the evidence gap.

## Validation

- Confirm the requested outcome against its observable success criteria.
- Verify remote Git and PR state after publication.
- Verify exact build, deployment, and runtime revision when delivery is in scope.
- Read back every authorized external write when the system supports it.
- Confirm the task note and durable documentation reflect the final state without copying secrets
  or raw transient output.

## Recovery Or Rollback

Use the consuming project's repository, deployment, database, and runtime recovery procedures.
Never improvise destructive rollback. Preserve audit history, record the exact failed action, and
obtain approval before a compensating write unless an existing approved incident procedure grants a
narrower authority.

## References

- `../knowledge/operational-access-and-environments.md`
- `../knowledge/agent-collaboration.md`
- `../templates/task.md`
- `../templates/system-landscape.md`
- [Optional integration examples](README.md#inventory)
