# Harness proposals

## 2026-12-13 — Template smoke-test matrix

- **Target component:** `.github/workflows/template-ci.yml` and
  `.agent/tools/verify_template.py`.
- **Failure mode:** The template repo has no CI, so a Jinja condition or a
  missing generated file can ship unnoticed.
- **Proposed change:** Generate a project for the default answers and for
  `pre_commit_hooks=false` / `docker_integration=false`, then run `uv sync`,
  Ruff, mypy, pytest, and `uv build` in each.
- **Predicted improvement:** Catches template regressions before merge.
- **Invariants to preserve:** Generated projects must not require network access
  beyond package installation; CI must not publish anything.
- **Falsification test:** Break an `_exclude` condition deliberately; the matrix
  must fail.
- **Rollback plan:** Remove the workflow/job if it becomes flaky for reasons
  unrelated to the template.
