# Approval: full modernization (approach A)

- **Date:** 2026-12-13
- **Scope:** Modernize `py-project-template` end-to-end using approach A:
  uv/uv_build, Ruff, strict mypy, pre-commit, GitHub Actions, multi-stage uv
  Docker, Python 3.13+ baseline. Remove flit, black, isort, autoflake, flake8,
  pytype, pylint, and virtualenv from the generated workflow.
- **Permission tier:** Full-Access for dependency and tooling changes, limited to
  this repository and temporary generated projects.
- **Durability:** Persistent for the `modernize-toolchain` feature.
- **Push approval:** 2026-12-13, explicit user request ("push"). Pushed `main`
  to `origin` (`ShahriyarR/py-project-template`) via SSH.
- **Not approved:** publishing packages, deploying, rewriting shared git
  history.
