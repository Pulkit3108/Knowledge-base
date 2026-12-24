# Templates

Reusable document shapes live here.

| Template | Use |
| --- | --- |
| [`spec.md`](spec.md) | Intended behavior, scope, constraints, and acceptance criteria. |
| [Domain guide](domain.md) | Glossary, bounded contexts and translations. |
| [Skill contract](skill.md) | Activation, inputs, permissions, failure handling and evaluation. |
| [Architecture map](architecture.md) | Code navigation, dependencies and request flow. |
| [Decision record](decision.md) | Options, trade-offs, consequences and review triggers. |
| `task.md` | Current task state, verification results, and continuation handoff. |
| `durable-note.md` | Source-backed project or domain knowledge. |
| `runbook.md` | Repeatable procedure with boundaries and validation. |
| `system-landscape.md` | Repositories, services, environments, delivery, data, observability, and capability map. |

Templates define structure only. Keep each live specification with its owning project. Use
`tasks/` for task state, `knowledge/` for durable context, and `runbooks/` for repeatable procedures.
