# Artifacts

This folder stores evidence and references, not canonical guidance.

Examples include sanitized logs, API samples, reports, exported configuration, diagrams, and source
snapshots needed by a task.

## Rules

- Record provenance, capture time, scope, and known limitations near each retained artifact.
- Prefer links to live authoritative sources when a snapshot adds no lasting value.
- Never store credentials, tokens, private keys, unrestricted sensitive data, or proprietary
  material that cannot be shared.
- Keep generated or bulky evidence under ignored `generated/` or `logs/` folders unless there is a
  deliberate reason to version it.
- Link artifacts from their owning task note or durable document.
- Reverify freshness before using an artifact to make a current claim.

## Ownership and retention

Use `local/diagnostics/<slug>/` and `local/fixtures/<slug>/` for temporary captures and inputs.
Use `artifacts/reports/<slug>/` and `artifacts/evidence/<slug>/` for deliberately retained,
sanitized reports and supporting material. Create folders only when needed. Record each owned
folder as a KB-relative path in the owning note, with its retention reason and review trigger.
For example, a note can list `artifacts/evidence/search-check/` until a release is verified.

Run the [retention report](../scripts/README.md) before cleanup. Check references, ownership,
retention obligations and shared consumers manually. Keep shared fixtures and reusable source
material outside disposable folders. Remove only reviewed, authorized paths.
