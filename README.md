# Knowledge Base

A portable knowledge base for spec-driven, AI-assisted engineering. Give people and agents the
project context, intended behavior, and checks they need to deliver a change and pick up the work
in a later session.

It keeps project knowledge, active-task context, repeatable procedures,
evidence, and machine-local state in clearly separated places. Reusable
workflows cover development, review, delivery, and operations, with source
verification, validation scripts, and human approval gates.

Project context and workflows are stored as ordinary Markdown,
so any repository-aware coding agent can use them through `AGENTS.md` or a
verified compatibility configuration.

## How it works

```mermaid
flowchart LR
    Request --> Router["Index and project map"]
    Router --> Spec["Spec or issue"]
    Spec --> Slice["Implement one slice"]
    Slice --> Check["Verify criteria"]
    Check -->|Gap| Slice
    Check -->|Verified| Handoff["Handoff or close"]
    Handoff -->|Reusable finding| Knowledge["Knowledge and runbooks"]
    Knowledge --> Router
    Slice --> Note["Task state and evidence"]
    Note --> Handoff
```

Try the [library catalogue walkthrough](examples/README.md) or use the
[onboarding prompt](prompts/README.md#onboard) with your own repository.

Use the [agent evaluation kit](evaluations/README.md) to check whether a change helps an
agent plan, resume and review work. The kit includes three fictional cases and a comparator
for independently scored trials.

## What This Solves

Long-running agent work often loses context, repeats investigations, mixes temporary evidence with
trusted guidance, and accumulates conflicting instructions. This repository provides a consistent
way to:

- give every agent the same starting rules;
- preserve the current state of non-trivial work in one task note;
- promote stable findings into durable project knowledge;
- turn repeated workflows into validated runbooks or scripts;
- choose deliberately between agent instructions, skills, tools, MCP integrations, and delegated agents;
- resolve repositories, services, environments, APIs, databases, observability, and runtime targets;
- deliver through branches, pull requests, builds, deployments, and post-deployment verification;
- connect issue tracking and documentation using team-selected tools;
- detect knowledge that needs review before stale guidance is reused;
- keep raw evidence and machine-local state away from canonical guidance;
- record confidence, sources, and staleness conditions instead of presenting guesses as facts.

## Structure

```text
.
├── AGENTS.md                    # Canonical instructions for every agent
├── index.md                     # Fast router
├── quick-start.md               # Canonical workflow
├── bootstrap/                   # Optional setup manifests
├── evaluations/                 # Agent trials and scoring guidance
├── examples/                    # Fictional adoption walkthrough
├── intake/                      # Deferred sources and questions
├── prompts/                     # Reusable instructions by task
├── skills/                      # Extension and integration guidance
├── knowledge/                   # Durable project and domain knowledge
├── tasks/                       # Active, paused, and recently closed task context
├── runbooks/                    # Repeatable procedures
├── artifacts/                   # Evidence and reference material
├── local/                       # Ignored machine-local state
├── scripts/                     # Repeated maintenance helpers
└── templates/                   # Standard document shapes
```

## Start In Five Minutes

1. Use the scaffold in one repository or as a shared KB for several repositories. Keep each
   product repository's build, test, and delivery rules with its source.
2. Fill in [Project Overview](knowledge/project-overview.md) and use the
   [system landscape](templates/system-landscape.md) to map one real workflow to the sources and
   tools your team already uses. Local Git and Markdown are enough to start.
3. Follow the [bootstrap runbook](runbooks/bootstrap-knowledge-base.md) to connect the agent entry
   point, verify one read-only route, and test whether the task can resume from its note.
4. Run `./scripts/audit-kb.sh` from the KB root with Bash and Python 3.9+.
   See [maintenance commands](scripts/README.md) for individual checks and review intervals.

Agents start at [AGENTS.md](AGENTS.md) and use [the index](index.md) to find the relevant workflow.

## Recommended Workflow

For changes that affect behavior, agree on a short specification before implementation.
[Quick Start](quick-start.md#3-use-spec-driven-development) connects the spec to a task note,
an implementation slice, and verification against each acceptance criterion. Use the
[specification template](templates/spec.md) when the project has no suitable format.

## Operating Model

- [Operational access and environment model](knowledge/operational-access-and-environments.md)
  defines read-only capabilities, write gates, and the context needed for repositories, CI/CD,
  APIs, databases, observability, Kubernetes, and external knowledge.
- [End-to-end agent workflow](runbooks/end-to-end-agent-workflow.md) covers intake, investigation,
  implementation, branches, commit and push approval, PR creation and review, builds, deployments,
  runtime verification, and handoff.
- [Knowledge-base bootstrap](runbooks/bootstrap-knowledge-base.md) explains adoption, optional
  agent compatibility, permissions, system mapping, skills, and MCP integration requests.
- [System landscape template](templates/system-landscape.md) provides the portable structure a
  consuming project fills with its verified repositories, environments, services, and access routes.

## Core Model

| Content | Location | Lifetime |
| --- | --- | --- |
| Agreed behavior, constraints, and acceptance criteria | Owning project's spec or issue | Maintained with the feature |
| Progress, verification results, blockers, next action | `tasks/` | Temporary |
| Stable project or domain understanding | `knowledge/` | Durable |
| Repeatable operational steps | `runbooks/` | Durable |
| Raw logs, exports, screenshots, and captured evidence | `artifacts/` | Evidence-dependent |
| Caches, personal paths, runtime output | `local/` | Machine-local, ignored |
| Repeated repository maintenance | `scripts/` | Durable |

Optional workstation and tracker examples are listed in the [runbook inventory](runbooks/README.md).
Keep only the integrations your team uses. See [extension guidance](skills/README.md).

## Design Principles

- One canonical source for each rule or fact.
- Small routers instead of giant documents loaded every time.
- Evidence before conclusions; current source before cached notes.
- One task note per workstream, kept current rather than used as a transcript.
- Scripts only after a workflow repeats or needs deterministic validation.
- `AGENTS.md` remains the only canonical instruction file; compatibility adapters are optional,
  generated, and minimal.
- Commit and push only when the human explicitly authorizes those Git actions.

## Scope

Knowledge Base provides project context and reusable engineering workflows. Each
consuming project defines its own technical requirements, tools, integrations,
and approval boundaries. Adapt the project overview, runbooks, and validation
rules to the repository and organization using it.

## License

Released under the [MIT License](LICENSE), so individuals and teams can reuse and adapt the
framework for their own projects.

Contributions are welcome when they preserve the framework's portability and safety boundaries.
See [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes.
