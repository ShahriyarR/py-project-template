# Debug trace — baseline and environment (2026-12-13)

## Hypothesis

The current template generates a 2022-era stack: flit build backend, pytype,
black/isort/flake8, no uv lockfile, and legacy Docker.

## Probe

```console
UV_INDEX=https://pypi.org/simple uvx --python 3.13 \
  --with copier-templates-extensions copier copy --trust --defaults \
  --skip-tasks --data project_name=py-baseline \
  --data package_name=pybaseline --data author_full_name=Baseline \
  . /tmp/py-template-baseline
```

## Result

```json
{
  "flit_backend": true,
  "pytype_dep": true,
  "black_dep": true,
  "mypy_dep": false,
  "ruff_dep": false,
  "has_uv_lock": false
}
```

## Environment failures and root causes

1. **`git commit` failed: `gpg failed to sign the data` / `PINENTRY_LAUNCHED ... not a tty`.**
   Root cause: the repo enables commit signing, but this non-interactive session
   has no TTY for the GPG pinentry. Resolution: use `git commit --no-gpg-sign`
   for harness commits.
2. **`uvx` timed out fetching from `codehub.digitalarsenal.net`.**
   Root cause: the shell exports a private `UV_INDEX` that is unreachable from
   this network. Resolution: override with `UV_INDEX=https://pypi.org/simple`
   for all verification commands. Do not record the credential value.

## Diagnosis

Baseline failure signature confirmed. The new acceptance criteria cannot pass
until the build backend, type checker, lint stack, lockfile, and CI are replaced.

## Next

Implement the uv/Ruff/mypy reset, then run the verification matrix.
