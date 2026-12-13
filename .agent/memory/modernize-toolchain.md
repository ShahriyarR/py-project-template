# Long-term memory: modernize-toolchain

- Build backend: `uv_build>=0.13.15,<0.14`; static `version` in `pyproject.toml`
  (uv_build rejects `dynamic = ["version"]`).
- Distribution name: `project_name`; import package: `package_name`; override
  `[tool.uv.build-backend] module-name` when they differ.
- `__version__` comes from `importlib.metadata.version(project_name)`.
- Python baseline: 3.13+; CI matrix 3.13/3.14/3.15.
- Lint/format: Ruff only. `C901` is enabled to keep complexity checking.
- Types: mypy strict; tests get a `disallow_untyped_decorators` override.
- Dev dependencies: PEP 735 `dependency-groups`; `dev` includes
  `lint`, `test`, `typecheck`, `security`.
- Copier conditional files: `_exclude` with Jinja blocks; template files that
  contain Jinja syntax must end in `.jinja`.
- GitHub Actions expressions inside a `.jinja` workflow need
  `{% raw %}${{ ... }}{% endraw %}`.
- Docker: multi-stage uv build, `python:3.13-slim-trixie` runtime, global
  `ARG PYTHON_VERSION`.
- Verification: `.agent/tools/verify_template.py` covers both option matrices.
