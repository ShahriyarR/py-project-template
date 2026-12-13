# Private index failure trace (2026-12-13)

## Symptom

```console
uvx copier copy --trust https://github.com/ShahriyarR/py-project-template.git py-fizz-buzz
```

failed while resolving Copier with repeated requests to
`https://codehub.digitalarsenal.net/`.

## Root cause

The shell exports `UV_INDEX` pointing at a private registry. `uvx` honors
`UV_INDEX` when creating Copier's ephemeral environment, and the Copier tasks
(`uv lock`, `uv sync`) inherit it. The registry is unreachable from the current
network.

The token embedded in `UV_INDEX` was never printed or written to the repository.

## Repair

- Root `README.md`: documented `UV_INDEX=https://pypi.org/simple` and
  `env -u UV_INDEX` overrides.
- `root/README.md.jinja`: documented the override for generated projects.
- Root `Makefile`: added `TEMPLATE_UV_INDEX ?= https://pypi.org/simple` and passes
  it explicitly to `uvx`, `uv sync`, `uv run`, and `uv build` in `generate` and
  `test-template`, so local template checks are independent of the shell index.

## Verification

`make test-template` was run with the private `UV_INDEX` still exported by the
shell. Copier generation, `uv sync`, Ruff, mypy, pytest+coverage, bandit,
pip-audit, and `uv build` all passed against PyPI.
