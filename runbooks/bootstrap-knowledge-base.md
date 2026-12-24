# Runbook: Bootstrap A Project Knowledge Base

## Metadata

- Last Reviewed: 2026-12-12
- Sources: [AI Hero on AGENTS.md](https://www.aihero.dev/a-complete-guide-to-agents-md),
  [the Home Repo pattern](https://www.aihero.dev/the-home-repo-pattern),
  [repository-specific skill setup](https://www.aihero.dev/skills-setup-matt-pocock-skills), and
  the linked KB templates and scripts
- Confidence: high
- Review When: repository structure, validation, supported instruction files, or official agent
  configuration behavior changes

## When To Use This

Use this runbook to adopt the portable KB in a new repository, service, platform, or organization.
The result should preserve the common lifecycle while replacing starter placeholders with
source-backed project context and policies.

## Do Not Use This When

- The target repository already has a maintained KB with a different canonical structure.
- The organization prohibits repository-local agent instructions.
- The required project, security, or access owners have not approved storing the proposed context.

## Prerequisites

- Required access: read access to the target source, official documentation, and system owners.
- Required tools: Git and a Markdown editor, plus Bash and Python 3.9+ for the maintenance checks.
- Required inputs: project scope, repositories, services, environments, delivery path, owners,
  permission policy, and validation commands.
- Required authorization: approval before modifying a target repository and separate approval for
  commit, push, or any external configuration write.

## Procedure

### 1. Choose The Placement

For one project, keep the KB in that repository or in a clearly owned folder. Document whether a
nested KB is tracked by the parent or is a separate checkout. For several projects, use a shared KB
for team standards, cross-repository navigation, and shared workflows. Keep each product's
instructions, domain decisions, and validation commands with its owning source. Link to the owner
from the KB index or system landscape.

In each adopting workspace, make the KB discoverable from the entry point the team actually uses.
A product repository can link to the KB's index from its existing instructions. A shared KB can
link to each participating repository's canonical remote and entry point. Keep workstation-specific
checkout locations in ignored local state and preserve existing instructions.

Use the access and visibility controls appropriate to the content. Keep machine-local state,
credentials, large runtime captures, and private artifacts outside tracked files.

### 2. Keep One Canonical Instruction File

Keep the KB's `AGENTS.md` short. Include the entry point, rules that apply to every task, and
links to instructions that apply only to certain work. Put routing in `index.md`, workflow in
`quick-start.md`, durable context in `knowledge/`, and procedures in `runbooks/`. Follow the
owning product repository's instructions when working in its checkout.

Before adding a compatibility adapter, check the selected tool's current official documentation:

- [OpenAI Codex and AGENTS.md](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)
- [Anthropic Claude Code memory and project instructions](https://code.claude.com/docs/en/memory)
- [Google Gemini CLI context files](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/gemini-md.md)
- [GitHub Copilot CLI custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)

These are compatibility examples, not required dependencies or a complete list of usable agents.
Apply the same verification process to any other agent, IDE, automation runner, or integration.

Verify the instructions loaded by the installed agent in a fresh session started from the
intended workspace. Prefer native loading or the agent's documented configuration.

If a specific product or version still requires a vendor file:

1. verify its exact filename, location, hierarchy, and import behavior;
2. create only the one adapter required by that consuming project;
3. import or point to `AGENTS.md`, which routes to `index.md`;
4. do not repeat permission, coding, or workflow rules;
5. record the tool and version that requires it plus a removal condition; and
6. validate through the tool's context or memory inspection command.

For a host that supports imports, a root adapter can contain just `@AGENTS.md`. Check
the installed version and any parent or local instructions that affect native loading.
Use the host's instruction viewer to confirm the canonical file loaded, then ask for the
route to a known project rule. Static validation checks the pointer only.

Example fallback content:

```markdown
# Repository Instructions

Read and follow `AGENTS.md` as the canonical instruction source. Use `index.md` to load only the
task-relevant project context. Do not duplicate or override those rules here.
```

For Gemini CLI, prefer project configuration when supported:

```json
{
  "context": {
    "fileName": ["AGENTS.md"]
  }
}
```

Review generated configuration before committing it. Keep personal configuration and credentials
outside the repository.

### 3. Establish Project And System Context

Replace starter content in `knowledge/project-overview.md`. Copy
[`templates/system-landscape.md`](../templates/system-landscape.md) to a durable note in
`knowledge/` and link it from `index.md`. Start with the repositories and sources one workflow
needs. Expand as verified use cases require more context.

You can start an agent-assisted setup with this prompt:

> Read the existing repository instructions and inspect the available project sources. Draft the
> project overview and one workflow route using tools already configured for this workspace.
> Identify the canonical source, a harmless read check, and any action that needs approval.
> Mark unknowns explicitly and leave missing routes as unavailable.

Link to authoritative sources. Keep secrets, private addresses, short-lived identifiers, and local
paths in approved secret stores, external systems, or ignored local state.

### 4. Customize Permissions

Start from `knowledge/operational-access-and-environments.md`. Apply organization and
repository-specific constraints for branches, commits, pushes, PRs, APIs, databases, production,
Kubernetes, diagnostics, messaging, and destructive actions. Stricter applicable policy wins.

### 5. Record Delivery Conventions

Document branch naming, base selection, commit and PR format, review threshold, required checks,
build pipeline, deployment mapping, approval gates, rollback, and runtime verification. Add a
project-specific runbook only when the generic end-to-end workflow is insufficient.

### 6. Configure Capabilities

Use [Workflow Routing](../templates/system-landscape.md#workflow-routing) to bind each recurring
need to the team's source of truth, preferred tool, target scope, safe read check, write gate, and
failure behavior. A local Markdown backlog, command-line tool, built-in connector, or MCP server
can each serve the relevant workflow. Where multiple tools can do the same job, record one
preferred route and any approved fallback. Record how the user authenticates without storing
credentials.

If a team installs external skills, inspect the selected version's setup requirements. Map its
tracker, vocabulary, and documentation pointers to existing owners. Review generated instructions
and identify actions that can write to shared systems before first use. The KB works with local
files and Git without installing a skill pack.

When a recurring workflow lacks a capability, follow the
[capability-gap guidance](../knowledge/agent-collaboration.md#resolve-capability-gaps-deliberately).

### 7. Exercise The Lifecycle

Pick one real read-only task and create a note with `./scripts/new-task.sh <short-name>`. Start
from the normal agent entry point, follow the index to the workflow route, and run the documented
read check. Record the target, source, evidence, and approval boundary in the note. In a fresh
session, use the note to recover the result and next action without relying on the original chat.
Then close or archive it using [Quick Start](../quick-start.md#7-close-or-pause-the-task).

For a local-only project, try identifying the branch and revision that owns an application setting.
Follow the repository pointer, inspect `git status --short --branch` and `git rev-parse HEAD` in
that checkout, and read the authoritative configuration. The expected result is a setting value
with its source path and revision. If a remote is absent or the target is unclear, record the
limit in the task note.

### 8. Validate

Run:

```bash
./scripts/validate-kb.sh
./scripts/check-freshness.sh
git diff --check
```

Inspect the complete diff. Confirm the KB has one canonical instruction source, no secrets, no
machine-local values, no copied organization-specific examples, and no unverified operational
claims.

## Stop Conditions

- Stop when the target repository or ownership model is unclear.
- Stop when proposed context includes credentials, sensitive evidence, or prohibited internal data.
- Stop before committing an adapter whose loading behavior has not been verified for the selected
  tool and version.
- Stop before any external configuration or repository publication without authorization.

## Validation

- `./scripts/validate-kb.sh` passes.
- The selected agent demonstrably loads `AGENTS.md` directly or through the verified adapter.
- The index routes to project context, system landscape, permissions, and the delivery workflow.
- A fresh agent can resolve one sample task, environment, evidence path, and permission gate.

## Recovery Or Rollback

Remove an unnecessary compatibility adapter and restore direct `AGENTS.md` loading. Revert
project-specific context to the last verified source-backed version rather than retaining a
plausible but unverified mapping. Git publication or history recovery follows the target
repository's normal process and requires authorization.

## References

- `../knowledge/operational-access-and-environments.md`
- `../knowledge/agent-collaboration.md`
- `end-to-end-agent-workflow.md`
- `../templates/system-landscape.md`
