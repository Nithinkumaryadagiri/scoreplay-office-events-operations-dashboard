# Office and Events Operations Dashboard

Synthetic-data learning project built to prepare for the ScorePlay People Ops internship. Not production or employer work. All data in the demo is invented and the code uses only the Python standard library.

## Problem
Running a Paris hub means visitors, rooms, equipment and events all compete for attention. This dashboard turns bookings, equipment checks and event RSVPs into capacity, clash and follow up signals.

## Approach
- Models the operational records as typed dataclasses and validates every record before scoring, so bad inputs fail loudly instead of silently distorting a dashboard.
- Computes transparent metrics with explicit formulas that a People team can audit, challenge and adjust without a black box.
- Routes sensitive or ambiguous cases to a human instead of automating them, and ranks the remaining work by measurable impact.
- Prints a small synthetic demo so the logic can be run, tested and explained end to end in minutes.

## Architecture
```mermaid
flowchart LR
 A[Synthetic records] --> B[Validation]
 B[Validation] --> C[Scoring and metrics]
 C[Scoring and metrics] --> D[Human review routing]
 D[Human review routing] --> E[Ranked actions]
```

## Run
`python3 main.py` prints the demo result. `python3 -m pytest -q` or `make test` runs the three tests.

## Metrics and monitoring
Volume, time saved, risk and routing counts, completion and overdue rates, funnel conversion and clash counts depending on the module. In production: weekly drift checks, owner level follow up, audit logs and alerts when overdue or sensitive items age.

## Limitations
Rules and weights are transparent starting points, not learned models, and no real employee data is used. Real deployment would need privacy review, access control, HRIS integration, logging and human approval before any decision relied on the output.
