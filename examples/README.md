# Worked example: a library catalogue

This fictional example shows how to adopt the starter with local files and Git. All names,
paths and results below are illustrative. Replace them with verified project details.

## Set up the route

A librarian wants to find books regardless of title capitalization. The team records the
catalogue's owner, repository and test command in its project overview. Its workflow map reads:

| Need | Source | Tool | Safe check | Write gate | Failure |
| --- | --- | --- | --- | --- | --- |
| Understand title matching | Catalogue repository, search module | Git and editor | Inspect the search function and tests at the selected revision | Local implementation scope only | Report missing checkout or ambiguous revision |

A solo developer can keep this map alongside the code. A team can add review ownership and
its issue tracker. With separate web and API repositories, keep one contract in the API project,
link both consumers and record their checks independently. Keep personal checkout paths local.

## Specify and plan

The [spec](../templates/spec.md) requires case-insensitive matching for English titles.
Preserve the original spelling in results. Ranking and fuzzy matching are outside scope.

| ID | Input against a catalogue containing only Dune | Expected result | Check |
| --- | --- | --- | --- |
| AC-1 | Search for DUNE | One result titled Dune | Search through the public API |
| AC-2 | Search for Moon | Empty list | Repeat the API check with the second query |

Trace the search route to the matching function and backing index. Record the decision to
normalize only comparison values so display titles retain their spelling. Deliver AC-1 through
the normal entry point, then check AC-2 and existing exact matches.

## Work item and review

For this small change one item covers both AC-1 and AC-2. The search owner needs a local
catalogue containing only Dune. First observe the failing uppercase search, then adjust
comparison and rerun both checks. The item is ready when the results match both criteria
and a read leaves stored titles intact.

A change returning `dune` instead of `Dune` fails AC-1 even if the match count is correct.
A reviewer checking the read-only rule separately should inspect whether the stored title
changed. Lowercase output alone cannot establish a storage mutation.

## Verify and resume

An example handoff might read “AC-1 passed against the local API with a fixture. AC-2 still
needs the empty-result check. Resume at the linked revision and confirm the catalogue contains
only Dune before rerunning both queries.” A passing fixture check establishes local behavior.
Production verification would require separate evidence.

Once both outcomes are verified, update the search guide with the matching rule and its test.
Keep run output with its owner and close the task under the project's retention policy.
