# Roadmap

Project: `py-project-template` — a Copier template that generates Python projects.

Harness state machine: `Proposed -> Active -> Testing -> Repair* -> Verified -> Archived`.
A feature is `Stale` when a dependency's Write Set invalidates its Read Set.

## Features

| Feature | State | Plan |
| --- | --- | --- |
| modernize-toolchain | Verified | [features/modernize-toolchain/PLAN.md](features/modernize-toolchain/PLAN.md) |

## Convergence rules

- `Active -> Testing` requires the implementation commit.
- `Testing -> Verified` requires `full_suite_passed` in
  `.agent/logs/latest_session.json`.
- `Testing -> Repair` requires a failing deterministic sensor (ruff, mypy,
  pytest, bandit, pip-audit, or Copier generation).
- `Repair -> Testing` requires a successful PVDR cycle.

## Deferred / proposed

- Add a generated-project smoke test matrix that also builds the wheel and
  installs it in a fresh environment.
- Add `zizmor` for GitHub Actions workflow hardening once the CI workflows
  stabilize.
