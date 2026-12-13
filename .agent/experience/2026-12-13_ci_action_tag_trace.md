# CI action tag failure trace (2026-12-13)

## Symptom

GitHub Actions failed with:

```text
Error: Unable to resolve action `astral-sh/setup-uv@v10`, unable to find version `v10`
```

## Probe

```console
git ls-remote --tags https://github.com/astral-sh/setup-uv.git
```

The repository publishes version tags such as `v10.4.2`, but no floating `v10`
tag. The latest release at the time was `v10.4.2`.

## Diagnosis

`v10` is not a valid ref for `astral-sh/setup-uv`; only exact versions are
published. The generated project workflow and the template repository workflow
both used the invalid ref.

## Repair

Pinned both workflows to `astral-sh/setup-uv@v10.4.2`:

- `.github/workflows/template-ci.yml`
- `root/.github/workflows/ci.yml.jinja` (quality, test, pre-commit jobs)

`actions/checkout@v7` exists and was left unchanged.

## Verification

- Generated a project with Copier and confirmed the rendered workflow uses
  `astral-sh/setup-uv@v10.4.2`.
- Parsed both workflow files with PyYAML successfully.
- Confirmed `v10.4.2` exists on the upstream repository.
