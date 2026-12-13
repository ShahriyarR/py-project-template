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
- **Identity rewrite approval:** 2026-12-13, explicit user request to make the
  repository user `Shahriyar Rzayev <rzayev.sehriyar@gmail.com>` and remove the
  `Shako Rzayev <shahriyar.rzayev@nordsec.com>` author. Author/committer
  metadata was rewritten with `git filter-repo`; `main` was force-pushed.
  Backup bundle: `/tmp/py-project-template-pre-identity-rewrite.bundle`.
- **Not approved:** publishing packages or deploying.
