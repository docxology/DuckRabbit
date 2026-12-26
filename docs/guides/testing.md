# Testing

Tests live under `tests/` and run with:

```bash
python -m pytest -q
```

CI in `.github/workflows/` invokes the test suite, regenerates publication
outputs, hydrates the manuscript, and fails if the deterministic `output/data`
or `output/manuscript` subset (or `docs/manuscript`) differs from the committed
tree. Figure rasters, the registry and reports are font/platform-scoped and are
not asserted cross-environment. Keep tests deterministic, offline, and based on
real files or crafted temporary fixtures.
