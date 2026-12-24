# Knowledge Base Index

Use this file to find the shortest reliable path for the current task.

## Start Here

- Operating rules: `AGENTS.md`
- Workflow and lifecycle: `quick-start.md`
- Project and domain knowledge: `knowledge/README.md`
- Current or paused work: `tasks/README.md`
- Repeatable procedures: `runbooks/README.md`
- Raw evidence and references: `artifacts/README.md`
- Machine-local state: `local/README.md`
- Optional setup manifests live under `bootstrap/` when included.
- Repository helpers: `scripts/README.md`
- Reusable document shapes: `templates/README.md`

## Fast Routing

- [Start or resume a session](quick-start.md#resume-in-a-fresh-session) and verify the baseline.
- [Interview a decision owner](prompts/README.md#design-interview) and [map domain terms](templates/domain.md).
- [Compare agent outcomes](evaluations/README.md) or [configure enforcement](skills/README.md#optional-enforcement).

- [Onboard a repository](prompts/README.md#onboard) or [follow a worked example](examples/README.md).
- [Map code and dependencies](templates/architecture.md) or [record a decision](templates/decision.md).
- [Defer a source](intake/README.md), [choose a prompt](prompts/README.md), or [adapt a skill](skills/README.md).
- [Audit health and review retention](scripts/README.md).

- [Specify, implement, or verify a behavior change](runbooks/end-to-end-agent-workflow.md#spec-driven-development).
  Start from the project's existing spec or the [reusable template](templates/spec.md).

- Need to understand the project? Start with `knowledge/project-overview.md`.
- Need to choose between an agent, skill, tool, or MCP integration? Read
  `knowledge/agent-collaboration.md`.
- Need permission boundaries, environment resolution, or access to Git, CI/CD, APIs, databases,
  observability, or Kubernetes? Read `knowledge/operational-access-and-environments.md`.
- Need to capture, promote, review, or retire knowledge? Read `knowledge/knowledge-lifecycle.md`.
- Need current task state? Find the single relevant note under `tasks/active/` or `tasks/on-hold/`.
- Need steps for a repeated operation? Check `runbooks/`.
- For optional tracker and workstation examples, see the [runbook inventory](runbooks/README.md).
- Need a complete investigation, implementation, PR, build, deployment, and runtime-verification
  flow? Follow `runbooks/end-to-end-agent-workflow.md`.
- [Adopt the KB or connect a shared KB to product repositories](runbooks/bootstrap-knowledge-base.md).
- [Map a workflow to the tools and sources your team uses](templates/system-landscape.md#workflow-routing).
- [Verify the first read-only workflow and try a fresh handoff](runbooks/bootstrap-knowledge-base.md#7-exercise-the-lifecycle).
- Need to review maintained knowledge for staleness? Follow
  `runbooks/knowledge-freshness-review.md` and run `./scripts/check-freshness.sh`.
- Need logs, exports, or captured evidence? Check `artifacts/` and verify freshness.
- Need credentials, caches, or machine-specific configuration? Follow `local/README.md`; never
  commit the underlying values.
- Need to map repositories, environments, pipelines, APIs, databases, observability, and runtime
  targets? Start from `templates/system-landscape.md`.
- Need to start a task? Run `./scripts/new-task.sh <short-name>`.
- Need to check the KB structure? Run `./scripts/validate-kb.sh`.

## Routing Rule

Do not read every folder automatically. Start with the smallest relevant source and expand only when
the task requires more evidence.
