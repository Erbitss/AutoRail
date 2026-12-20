# AutoRail

AutoRail (also referred to as Order Rail) is an early-stage software project for automating business procurement and order workflows. It aims to help small and medium-sized businesses replace fragmented email, spreadsheet, and manual ordering processes with one consistent workflow.

## What this repository contains

A small, runnable Python prototype that models purchase requests, supplier quotes, deterministic quote comparison, approval, and order creation. It is an initial implementation, not a production service; it uses synthetic examples and does not send orders or connect to live suppliers.

## Quick start

Requires Python 3.10+ and no third-party packages.

```bash
python autorail.py
python -m unittest -v
```

All example prices are expressed as integer minor currency units, and lead times are in days.

## Proposed development roadmap

- Persistent order records, organizations, user accounts and role-based approvals.
- Supplier catalog imports and integrations with authorized ordering channels.
- Structured quote extraction and validation, with explicit human review for uncertain fields.
- Idempotent ordering, audit logs, notifications and monitoring.
- Pilot evaluation with businesses in Czechia, followed by wider European expansion if validated.

See [Architecture](ARCHITECTURE.md) for the intended system design. Public adoption, revenue, or customer numbers have not been established in this repository.
