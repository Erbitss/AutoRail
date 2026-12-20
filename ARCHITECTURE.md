# AutoRail architecture

## Prototype

Purchase request → collect supplier quotes → filter for budget and delivery → rank eligible quotes by price, lead time and supplier name → explicit approval → create local order record.

The current implementation is intentionally local and deterministic. It handles neither actual payments nor vendor submissions.

## Proposed production modules

| Module | Responsibility |
| --- | --- |
| Web application | Request creation, order status and approval inbox |
| Procurement API | Validation, state transitions and organization-level access |
| Supplier adapters | Authorized supplier catalogs, quote requests and order acknowledgments |
| Document processing | Extract structured fields, flag uncertainty, allow human verification |
| Database and audit | Persistent requests, approvals, order history and traceable events |
| Background workers | Reliable retries, notifications, reconciliation and monitoring |

## Reliability requirements

- Require authenticated, authorized approval before supplier orders.
- Validate quantity, currency, total price and delivery constraints.
- Make order submission idempotent and do not retry an uncertain payment blindly.
- Isolate organizations and store credentials outside source control.
- Preserve auditable records and support cancellation and manual intervention.
- Test integrations with sandbox suppliers and synthetic data before live pilots.

## Next milestone

Build an authenticated small-business pilot with a persistent database and simulated supplier integrations, then evaluate time-to-order, approval accuracy and failure recovery before enabling live orders.
