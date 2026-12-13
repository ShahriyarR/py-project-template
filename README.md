# Python Project Template

A [Copier](https://copier.readthedocs.io/) template for new Python projects. It
generates a `src/`-layout package with modern tooling:

- [uv](https://docs.astral.sh/uv/) for Python versions, virtual environments,
  dependencies, lockfiles, and builds (`uv_build`).
- [Ruff](https://docs.astral.sh/ruff/) for linting and formatting.
- [mypy](https://mypy.readthedocs.io/) in strict mode for static typing.
- [pytest](https://docs.pytest.org/) with coverage and xdist.
- [pre-commit](https://pre-commit.com/) hooks.
- [bandit](https://bandit.readthedocs.io/) and
  [pip-audit](https://pypi.org/project/pip-audit/) for security checks.
- GitHub Actions CI and a multi-stage uv Docker image.

Generated projects target **Python 3.13+**, with CI covering 3.13, 3.14, and
3.15.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/) `>= 0.13`
- Python 3.13+ (or let `uv` install it)
- Optional: GNU Make, Docker

`uv` can install Copier on demand, so a separate Copier install is not required.

### Private package indexes

`uvx` installs Copier into an ephemeral environment and honors `UV_INDEX`. If
your shell exports a private index that is unreachable, point this invocation at
PyPI:

```console
UV_INDEX=https://pypi.org/simple uvx copier copy --trust https://github.com/ShahriyarR/py-project-template.git py-remove-me
```

To ignore the variable entirely:

```console
env -u UV_INDEX uvx copier copy --trust https://github.com/ShahriyarR/py-project-template.git py-remove-me
```

The template tasks (`uv lock` and `uv sync`) inherit the same override.

## Create a project

From the parent directory of the project you want to create:

```console
uvx copier copy --trust https://github.com/ShahriyarR/py-project-template.git py-remove-me
```

Or from a local clone:

```console
uvx copier copy --trust /path/to/py-project-template py-remove-me
```

Answer the prompts:

```console
Project name (PyPI-style, lowercase with hyphens): py-remove-me
Python package name (the import name): py_remove_me
Author's full name: Ada Lovelace
Author's email: ada@example.com
Project description: An awesome project
Project version: 0.1.0
Enable pre-commit hooks?: Y/n
Enable Docker?: Y/n
```

Copier writes the project, runs `uv lock`, creates `.venv`, and installs
pre-commit hooks (when enabled).

## Work in the generated project

```console
cd py-remove-me
uv run pytest
uv run py-remove-me
```

Common commands:

| Command | Purpose |
| --- | --- |
| `uv sync --all-groups` | Create/update `.venv` from `uv.lock` |
| `uv add <package>` | Add a runtime dependency |
| `uv add --dev <package>` | Add a development dependency |
| `uv lock --upgrade` | Upgrade locked versions |
| `uv run ruff check --fix .` | Lint and auto-fix |
| `uv run ruff format .` | Format |
| `uv run mypy` | Type-check |
| `uv run pytest --cov` | Test with coverage |
| `uv run bandit -r src` | Security scan |
| `uv run pip-audit` | Audit dependencies |
| `uv build` | Build wheel and sdist |

The generated `Makefile` provides the same commands as `make sync`, `make lint`,
`make type-check`, `make test`, `make test-cov`, `make security`, `make build`,
and `make run`.

## Generated layout

```text
py-remove-me/
├── .github/workflows/ci.yml
├── .pre-commit-config.yaml
├── .python-version
├── Makefile
├── pyproject.toml
├── uv.lock
├── ci/Dockerfile
├── src/py_remove_me/
│   ├── configurator/settings/base.py
│   ├── domain/
│   ├── entrypoints/
│   ├── service/
│   ├── utils/
│   ├── __init__.py
│   └── py.typed
└── tests/
    └── test_main.py
```

## Test the template itself

```console
make test-template
```

This generates a project in `/tmp`, installs it with `uv`, and runs Ruff, mypy,
pytest, and `uv build`. The GitHub workflow also exercises the
`pre_commit_hooks=false` / `docker_integration=false` combination and builds the
Docker image.

## License

MIT. See [LICENSE](LICENSE).
