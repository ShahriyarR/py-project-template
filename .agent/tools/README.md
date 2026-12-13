# Reusable tools

## `verify_template.py`

Generates a project from this Copier template and runs the full verification
suite: `uv sync --locked`, Ruff lint/format, strict mypy, pytest+coverage,
bandit, pip-audit, `uv build`, wheel install, and console-script/version smoke
tests.

```console
UV_INDEX=https://pypi.org/simple \
  python3 .agent/tools/verify_template.py \
  --dest /tmp/py-template-verify \
  --project-name py-verify \
  --package-name py_verify \
  --pre-commit true \
  --docker true
```

Use `--pre-commit false --docker false` to exercise the conditional-file path.
Set `UV_INDEX` when the shell points at a private registry.
