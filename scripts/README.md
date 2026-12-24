# Maintenance commands

Run from the KB root with Bash and Python 3.9 or newer. The Python checks use the standard
library. The Markdown workflow can be used independently of these commands.

| Command | Effect |
| --- | --- |
| `./scripts/new-task.sh short-task-name` | Creates one note in an adopted workspace. Rejects a matching active or paused slug across dates. |
| `./scripts/validate-kb.sh` | Checks core files, nested guide metadata, inline local links, task state and handoff, output placement, and shell syntax. |
| `./scripts/check-freshness.sh --max-age-days 30` | Checks calendar age recursively in knowledge and runbooks. Defaults to 90 days. Folder README indexes are exempt. |
| `python3 scripts/kb.py retention --max-age-days 60` | Reports old archives and folders needing ownership review. Always a dry run. |
| `./scripts/audit-kb.sh` | Combines validation, freshness and retention. Invalid structure or overdue reviews return a failing exit status. |
| `python3 -B scripts/test_kb.py` | Runs isolated regression cases with synthetic files in temporary storage. |

Set independent thresholds with `KB_REVIEW_DAYS=60 KB_ARCHIVE_DAYS=30 ./scripts/audit-kb.sh`.
Both default to 90 days. Review dates record actual verification. Follow the
[freshness runbook](../runbooks/knowledge-freshness-review.md) for flagged sources.

## Coverage and limits

Use relative inline Markdown links and simple heading anchors for checked navigation.
External URLs, reference-style links, raw HTML and full Markdown rendering need separate review.
Use project or issue URLs for sources outside the KB. Point durable guidance at stable sources.
Archive checks use the last updated date. Retention scans maintained Markdown and Markdown reports
for task filenames and KB-relative folder paths. Check other consumers, including HTML reports,
before removing anything. See [artifact ownership](../artifacts/README.md#ownership-and-retention).

A GitHub Actions workflow runs structural checks and regression cases on pushes and pull requests.
Review-age failures are advisory there. Other CI systems can run the same commands.

## Agent evaluations

Use [the evaluation cases](../evaluations/README.md) with independent observations.
`python3 scripts/compare-evals.py local/baseline.json local/candidate.json` scores a matched pair
without invoking a model or contacting a service. Native instruction loading needs no adapter.
The validator checks optional adapters for a route to `AGENTS.md` and checks its index pointer.
