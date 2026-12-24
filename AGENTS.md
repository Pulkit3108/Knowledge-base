# Agent Instructions

Knowledge Base is a portable Markdown scaffold for preserving project context and
running source-backed engineering workflows.

- Start at [the index](index.md) and load only relevant guidance. For non-trivial work, follow
  [Quick Start](quick-start.md) and keep one current task note per workstream. Use
  [spec-driven development](quick-start.md#3-use-spec-driven-development) for changes that
  affect behavior.
- When maintaining the public starter, keep live workstream notes in the maintainer's private
  workspace. Adopters use their own KB for task state.
- Establish the repository, revision, environment, and authorization before acting. Verify
  consequential claims against current primary sources and label assumptions and evidence gaps.
- Edit only within the authorized scope and preserve unrelated work. Require explicit current
  authorization for each commit, push, and external write. Before any destructive, irreversible,
  production, or security-sensitive action, verify the exact target and recovery path. Follow
  the [operational access model](knowledge/operational-access-and-environments.md) for details.
- Protect secrets and sensitive evidence. Keep machine-specific state out of Git and follow the
  [knowledge lifecycle](knowledge/knowledge-lifecycle.md) for durable guidance and artifacts.
- Follow the consuming repository's conventions and the
  [engineering principles](knowledge/engineering-principles.md). Run
  `./scripts/validate-kb.sh` after KB structure or workflow changes, inspect the final diff, and
  record what was verified and what remains open.
- Keep this file canonical within the KB. For an agent that needs another entry point, follow
  the [bootstrap runbook](runbooks/bootstrap-knowledge-base.md#2-keep-one-canonical-instruction-file)
  to add a minimal compatibility pointer.
