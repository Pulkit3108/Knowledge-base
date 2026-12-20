# System Landscape

## Metadata

- Last Reviewed: YYYY-MM-DD
- Sources: authoritative repositories, configuration, platform inventories, and official system
  documentation
- Confidence: high | medium | low
- Review When: repository ownership, environment topology, access route, deployment mapping, or
  integration changes

## Purpose And Scope

- Project or system:
- Supported workflows:
- Out of scope:
- Canonical owner:

## Repository And Component Map

| Repository or component | Purpose | Owner | Default or release branch | Dependencies | Authoritative source |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Environment Map

| Logical environment | Purpose | Account, region, or boundary | Release or branch mapping | Restrictions | Owner |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

Do not store credentials, private keys, secret identifiers, or unapproved private endpoints here.

## Compute And Runtime

| Environment | Cluster, host, or platform | Namespace or scope | Workloads | Access route | Runtime evidence |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Build And Deployment

| Repository or service | Build pipeline | Artifact | Deployment pipeline | Approval gate | Rollback or recovery |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## APIs

| Service | Contract or discovery source | Environment mapping | Authentication owner | Read operations | Write gate |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Databases And Data Stores

| Store | Environment | Connection alias or discovery source | Schema or scope | Owner | Read limits | Write gate |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |

## Observability

| Service or environment | Logs | Metrics and dashboards | Alarms | Tracing or APM | Correlation keys | Retention |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |

## External Context

| System | Purpose | Canonical scope | Read route | Write gate | Owner |
| --- | --- | --- | --- | --- | --- |
| Issue tracker |  |  |  |  |  |
| Documentation |  |  |  |  |  |
| Chat or messaging |  |  |  |  |  |

## Workflow Routing

Fill in the workflows your team actually uses. Link detailed instructions from the route. Mark
unknown or unavailable capabilities explicitly.

| Need | Canonical source and target scope | Preferred tool or procedure | Safe read check | Write approval | Failure behavior |
| --- | --- | --- | --- | --- | --- |
| _Example: Inspect a setting_ | _Product checkout and its configuration_ | _Local Git and file inspection_ | _Check branch, revision, and setting value_ | _Follow project policy before changing the setting or publishing_ | _Report an unresolved checkout or source_ |
|  |  |  |  |  |  |

Record the authentication owner and where approved access is configured for routes that need it.
Keep credentials in the team's approved store.

## Permission Exceptions

- Repository-specific branch, commit, push, and PR policy:
- Environment-specific restrictions:
- Production or regulated-data restrictions:
- Diagnostic capture restrictions:
- Destructive-action and recovery requirements:

## Unknowns And Conflicts

- Record unresolved mappings, contradictory sources, and the owner who can resolve them.

## Validation Path

- Explain how repository, environment, deployment, data, and observability mappings can be checked.
- Record the last successful read-only path for each critical integration without storing secrets.

## References

- Add exact source paths, official URLs, inventory identifiers, or owner-maintained records.
