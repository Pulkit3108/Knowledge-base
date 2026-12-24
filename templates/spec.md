# Specification

- Owner
- Source requirement or issue
- Related repositories and work items

## Outcome

Describe the user or operator need and the observable change. Link relevant code, tests, or
documentation that establish current behavior.

## Scope

- In scope
- Out of scope
- Constraints and contracts to preserve, including compatibility and permissions where relevant

## Acceptance Criteria

Give each criterion a stable ID. Describe the triggering condition, expected result, and how it
can be checked through the normal entry point. Add failure cases that matter to the change.

| ID | Scenario and input | Expected result | Verification method |
| --- | --- | --- | --- |
| AC-1 |  |  |  |

## Design and delivery

Link the chosen design or decision record. Identify the interfaces and callers affected.
Map each criterion to a deliverable slice, responsible component and test. Use the task
note for results and revisit the mapping if the agreed scope changes.

| Item | Criteria | Owner and scope | Depends on | Completion check | Open decision |
| --- | --- | --- | --- | --- | --- |
| W1 | AC-1 | | None | | |

For shared terms, link the [domain guide](domain.md). Use the team's existing tracker for
independently owned work. Keep internal implementation steps with their parent item.

## Dependencies And Open Decisions

List any dependency, assumption, or decision that could change scope or verification. For a
change that affects persisted data, shared systems, or rollout safety, include the relevant
migration, rollback, or recovery requirements.

Keep implementation progress and check results in the linked task note. Update the spec when a
decision changes the agreed behavior.
