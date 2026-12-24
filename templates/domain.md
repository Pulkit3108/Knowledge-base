# Domain language and boundaries

Use [durable metadata](durable-note.md#metadata) in an adopted guide. Start with a single
glossary. Split by business context when meanings, responsibilities or rules differ.

## Glossary

| Context | Term | Meaning and example | Rule or counterexample | Owner and source |
| --- | --- | --- | --- | --- |
| | | | | |

## Bounded contexts

| Context | Decisions and data it owns | Inputs and outputs | Neighbor and translation | Contract check |
| --- | --- | --- | --- | --- |
| | | | | |

For example, in a catalogue a title describes a work. In lending, a copy identifies one
borrowable item. Searching by title can find several copies. A loan needs one copy identifier.
Check that the translation preserves identity when titles collide. Link a decision record for
a boundary that affects multiple teams.
