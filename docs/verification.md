# Verification — DuckRabbit

Run these checks from a clean checkout:

```bash
python -m pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | `python -m pytest -q` |
| Manuscript sources | files listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Documentation | `docs/` pages and local links resolve |
| Versioning | version `2026.12.30` is consistent across metadata files |
| Generated outputs | CI regenerates publication outputs and hydrates the manuscript, then `git diff --exit-code`/`git status --porcelain` must stay clean for deterministic `output/data`, `output/manuscript` and `docs/manuscript`; font/platform-scoped PNGs, registry and reports are not asserted cross-environment |

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Record exact command output when changing
results, figures, or manuscript claims.
