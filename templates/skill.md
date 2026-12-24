# Skill name

Keep this portable contract with the owning workflow. Add the selected host's required
metadata only when packaging it for that host.

## Selection

- Outcome, owner and review trigger
- Requests that should activate the skill
- Similar requests to route elsewhere

## Inputs and access

- Required inputs and authoritative sources
- Allowed operations, target restrictions and approval gates
- Missing capability or ambiguous target that stops execution

## Procedure

1. Resolve the target and verify prerequisites with a safe read.
2. Link to the canonical runbook and state any selection rules.
3. Verify the resulting state and stop on conflicting evidence.

## Output and evaluation

- Expected fields, evidence, limitations and recovery instructions
- Successful example, negative trigger and unavailable-tool case
- Observable assertions and forbidden side effects for each [trial](../evaluations/README.md)
