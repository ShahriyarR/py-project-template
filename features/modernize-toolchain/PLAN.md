# Feature: modernize-toolchain

**State:** Active
**Owner:** Harnessed Agent
**Created:** 2026-12-13
**Approved scope:** Full uv reset (approach A) with Python 3.13+ baseline.
Approval recorded in `.agent/memory/approvals/2026-12-13-modernization.md`.

## Intent

Make the Copier template generate projects that use current, maintained tooling:
`uv` for environments/dependencies/builds, Ruff for lint/format, strict mypy for
types, pre-commit, GitHub Actions, and a maintained multi-stage Docker image.

## Approaches considered

1. **Full uv reset (chosen)** — `uv_build`, `uv.lock`, PEP 735 groups, Ruff,
   strict mypy, pre-commit, CI, multi-stage uv Docker. Removes flit, black,
   isort, autoflake, flake8, pytype, pylint, virtualenv.
2. **uv + Hatchling** — same, but `hatch-vcs` for git-tag versions. Rejected:
   extra backend plugin and tag dependency for a general skeleton.
3. **Minimal touch** — uv alongside flit, mypy instead of pytype. Rejected: does
   not remove the old stack or add CI.

## Transaction contract

### Read Set

- `copier.yml`, `tasks.yml`, `virtualenv.yml`, `pre_commit_hooks.yml`,
  `docker_integration.yml`
- `extensions/context.py`
- `root/**` (all generated-project files)
- `README.md`, `.gitignore`, `.github/**`, `LICENSE`
- External APIs/versions verified on 2026-12-13:
  - uv / uv_build 0.13.15
  - Copier 9.19.1
  - copier-template-extensions 0.3.4
  - Ruff 0.17.7
  - mypy 2.4.1
  - pytest 9.2.0, pytest-cov 7.1.0, pytest-xdist 3.9.0
  - pre-commit 4.7.0
  - bandit 1.9.4, pip-audit 2.10.1
  - Python 3.15.3 (latest stable); baseline 3.13
  - actions/checkout v7, astral-sh/setup-uv v10

### Write Set

- Template metadata: `copier.yml`; delete `tasks.yml`, `virtualenv.yml`,
  `pre_commit_hooks.yml`, `docker_integration.yml`, `extensions/context.py`.
- Generated project: `root/pyproject.toml.jinja`,
  `root/.pre-commit-config.yaml.jinja`, `root/Makefile.jinja`,
  `root/README.md.jinja`, `root/ci/Dockerfile.jinja`, `root/.gitignore`,
  `root/.python-version.jinja`, `root/.dockerignore`,
  `root/.github/workflows/ci.yml.jinja`,
  `root/src/{{ package_name }}/**`, `root/tests/**`.
- Delete `root/.pylintrc.jinja`, `root/pytype.cfg.jinja`,
  `root/tests/__init__.py`.
- Repository docs/automation: `README.md`, `Makefile`,
  `.github/workflows/template-ci.yml`.
- Harness: `PLAN.md`, `features/**`, `.agent/**`.

### Assumptions

- The user approved approach A and a 3.13+ baseline.
- `uv` is available on the machine running Copier tasks.
- Generated projects are application/library skeletons that may be published,
  but release automation is out of scope.

### Conflict policy

- First-writer-wins inside this feature. No concurrent agent owns these files.
- If a generated-project check fails, pause the Write Set and enter PVDR.

### Rollback strategy

- Checkpoint commit: the commit that adds this plan (before source changes).
- `git reset --hard <checkpoint>` restores the template.
- Partial rollback: `git checkout -- <path>` for individual files.
- After rollback, log the failure signature and action to `.agent/experience/`.

### Risk

`risky_operation: false` — no secrets, no production deployment, no shared
history rewrite. Dependency/tooling changes are user-approved.

## PVDR steps

### P — Plan

- [x] Pull latest changes and confirm a clean worktree.
- [x] Probe the repository and record the current state.
- [x] Query `.agent/tools/` for reusable skills (none existed).
- [x] Verify dependency versions and Copier/uv APIs.
- [x] Write and commit this plan before source changes.

### V — Verify baseline

- [ ] Confirm the generated project currently fails the new acceptance checks
      (documents the starting point).

### D — Diagnose

- [ ] Record the baseline failure signature in `.agent/experience/`.

### R — Repair / implement

- [ ] Rewrite `copier.yml` and remove include helper files.
- [ ] Replace `pyproject.toml.jinja` with uv/ruff/mypy/pytest/bandit config.
- [ ] Replace `Makefile.jinja` with thin uv targets.
- [ ] Replace `.pre-commit-config.yaml.jinja`.
- [ ] Add `.python-version.jinja`, `.dockerignore`,
      `.github/workflows/ci.yml.jinja`.
- [ ] Rewrite `ci/Dockerfile.jinja` as a multi-stage uv build.
- [ ] Update package skeleton (`__init__`, `main`, settings, `py.typed`) and
      tests.
- [ ] Delete `pytype.cfg.jinja`, `.pylintrc.jinja`, `tests/__init__.py`.
- [ ] Clean `root/.gitignore`.
- [ ] Rewrite root and generated READMEs.
- [ ] Add root `Makefile` and `.github/workflows/template-ci.yml`.

### V — Verify implementation

- [ ] Generate a project with defaults.
- [ ] Generate a project with `pre_commit_hooks=false` and
      `docker_integration=false`.
- [ ] `uv sync --locked --all-groups` succeeds.
- [ ] `uv run ruff check .` passes.
- [ ] `uv run ruff format --check .` passes.
- [ ] `uv run mypy` passes.
- [ ] `uv run pytest --cov` passes with at least one test.
- [ ] `uv run bandit -r src` passes.
- [ ] `uv run pip-audit` passes or findings are documented.
- [ ] `uv build` succeeds; wheel install exposes the console script and
      `__version__`.
- [ ] Conditional files are present/absent as configured.
- [ ] YAML files parse.
- [ ] Template repository CI workflow is valid YAML.

## Validation criteria

- Deterministic sensors: Copier exit code, uv sync, Ruff, mypy, pytest,
  bandit, pip-audit, uv build, YAML parser.
- No source change is considered complete until all applicable sensors pass.
- `full_suite_passed` is set only after the complete matrix above passes.

## Retry limit

PVDR retries up to 3 times per failure. After that, escalate to the user with the
failure signature and the dead-end record.
