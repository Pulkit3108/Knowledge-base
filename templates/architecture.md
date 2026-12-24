# Architecture and code navigation

When adopting this map, include the [durable note metadata](durable-note.md#metadata) and
link it from the project overview. Use stable symbols or paths that a reader can verify.

## Find the code

| User action or question | Repository and entry point | Owning module or symbol | Focused check |
| --- | --- | --- | --- |
| | | | |

## Dependencies

| Caller | Dependency and owner | Contract or data exchanged | Failure behavior | Source |
| --- | --- | --- | --- | --- |
| | | | | |

## Request or event flow

Trace one example from input through validation, state changes and downstream calls to the
visible result. Show an alternate failure path. Include retry, timeout, authorization and
idempotency boundaries where relevant. Link tests and distinguish runtime observations from
source-level expectations.

## Decisions

Link [decision records](decision.md) for trade-offs that affect more than one change.
