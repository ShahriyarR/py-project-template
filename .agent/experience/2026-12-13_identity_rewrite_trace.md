# Identity rewrite trace (2026-12-13)

## Request

The repository user must be `Shahriyar Rzayev <rzayev.sehriyar@gmail.com>`.
Remove the `Shako Rzayev <shahriyar.rzayev@nordsec.com>` author from history.

## Preconditions

- Working tree clean.
- Backup bundle created:
  `/tmp/py-project-template-pre-identity-rewrite.bundle` (`git bundle create ... --all`).
- Local git config set:
  - `user.name = Shahriyar Rzayev`
  - `user.email = rzayev.sehriyar@gmail.com`

## Action

`git filter-repo` with a temporary mailmap outside the repository:

```text
Shahriyar Rzayev <rzayev.sehriyar@gmail.com> Shako Rzayev <shahriyar.rzayev@nordsec.com>
Shahriyar Rzayev <rzayev.sehriyar@gmail.com> Shahriyar Rzayev <shahriyar.rzayev@nordsec.com>
```

`git filter-repo` removes `origin`; it was re-added as
`git@github.com:ShahriyarR/py-project-template.git`.

## Verification

- `git shortlog -sne --all` shows `Shahriyar Rzayev <rzayev.sehriyar@gmail.com>`
  (22 commits) plus the unrelated contributors (Bakhtiyar, David).
- `git log --all` contains no `Shako` or `shahriyar.rzayev@nordsec.com`.
- A tree diff against a clone of the backup bundle is identical except for the
  untracked, empty `.agent/memory/dead_ends/` directory.
- `git status` is clean.

## Next

Force-push `main` and verify the remote history. The backup bundle remains at
`/tmp/py-project-template-pre-identity-rewrite.bundle` for rollback.
