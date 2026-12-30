# Manuscript status — DuckRabbit

Status date: 2026-12-30. **Current authoring source: 2026.12.30 unreleased candidate
(DOI forthcoming).**

This file separates the current source contract from historical editions and
dated receipts. It states source/render custody only; it is not peer review,
observer evidence, accessibility certification, or a new release.

## Current 2026.12.30 source contract

- **Identity:** version `2026.12.30` is **unreleased** with empty DOI fields and
  `doi_status: forthcoming`. The immutable published archive is v0.5.0
  (concept DOI `10.5281/zenodo.21419693`, version DOI
  `10.5281/zenodo.21419694`); 2026.12.30 does not revise it.
- **Canonical source:** `docs/manuscript/` — 11 numbered section modules plus
  `config.yaml`, `preamble.md`, `references.bib`, `SYNTAX.md`, `web.css`, and
  `legal_claim_ledger.yaml`; see the [source map](README.md). Hydrated delivery
  is generated into `output/manuscript/`; `docs/manuscript/` remains authored
  source, not rendered output.
- **Source contract:** **16 scientific figures**, **10 generated tables**, and
  **47 bibliography records** in `docs/manuscript/references.bib`. The
  **36 evidence-source records** in `docs/manuscript/07_publication_audit.md`
  are a narrower set than the 47-entry bibliography. Live catalog: 17
  implemented generators, 18 catalog entries (McGurk remains
  `input_required`). Adding the registered `fig:graphical_abstract` (stem
  `graphical_abstract`) brought the scientific roster from 15 to 16 without
  adding a generator, catalog family, evidence source or participant dataset.
- **Evidence boundary:** physical metrics and serialized synthetic model output
  (`human_data=false`) are not empirical observer results; no participant data
  or fitted human response model is bundled. Live scholarship identities remain
  unresolved release blockers (see [scholarship](../scholarship.md) and the
  [retained candidate audit](../audit-2026-11-08.md)).
- **Hydrated current source:** the tracked root `output/data/` and
  `output/manuscript/` are the current source-owned delivery (16 figures / 10
  tables, `output/data/manuscript_variables.json`, hydrated Markdown and
  bibliography). Regenerate and hydrate from current `docs/manuscript/` rather
  than hand-editing those files.
- **Font/platform scope:** `output/figures/figure_registry.json` and
  `output/reports/readable_figure_panels.json` bind the raster render
  environment (`Arial.ttf` on macOS in the committed root output; CI runners
  resolve DejaVu Sans). Re-rendered PNGs and their digests are comparable only
  within the same platform/font; canonical data and hydrated Markdown are the
  deterministic cross-environment contract. See [visualization](../visualization.md)
  and [publication](../publication.md).
- **Native PDF/HTML/slides:** typesetting is a separate optional renderer stage.
  Hydration and `audit --release` do not typeset or certify pages; there is no
  portable package command that certifies all three formats. Actual native
  rendering needs its own source-bound receipts and visual inspection. Tracked
  renderer outputs under `output/pdf/`, `output/web/`, `output/slides/` and
  `output/logs/` belong to their recorded inputs, not to a fresh current-source
  render.

## Current versus historical editions and receipts

| Scope | Where | Status |
|---|---|---|
| Current 2026.12.30 source and hydrated delivery | `docs/manuscript/`, root `output/data/`, root `output/manuscript/` | Current source-owned text/figure inputs; unreleased, DOI forthcoming. |
| Published v0.5.0 paper/software archive | `v0.5.0` tag, [release records](../releases/README.md) | Published and immutable; concept/version DOIs above; not revised by 2026.12.30 source. |
| 2026-11-08 retained candidate snapshot | [`output/review-2026-11-08/`](../../output/review-2026-11-08/README.md) | **Historical** frozen 15-scientific-figure / 10-table baseline with its own receipts; not current 16-figure source proof. |
| 2026-11-08 archived source status | [archive status](../archive/manuscript-status-2026-11-08.md) | **Historical** authored-source observation bound to that date; current status is this file. |
| Dated audits/reviews | [2026-11-08 audit](../audit-2026-11-08.md), [2026-10-19 rendering](../rendering-2026-10-19.md), [2026-10-18 verification](../verification-2026-10-18.md), [2026-10-19 closeout](../closeout-2026-10-19.md), [2026-10-17 review](../review-2026-10-17.md), [performance review](../performance-review-2026-10-17.md) | **Historical** read-only receipts for their bound inputs; see [docs index](../README.md) and [archive index](../archive/README.md). |
| Current visual-review staging destination | `output/visual-review-2026-11-08/` (generate locally) | Designated local integration-review path for a 16-figure bundle; its own receipts determine scope; never overwrite dated history. |

## Verify the current source contract

Run from the repository root with the locked development environment and a
new, wholly owned repository-local destination (never overwrite a dated
snapshot or hand-edit generated files):

```bash
uv sync --locked --extra dev
OUT=output/local-manuscript-status-check
uv run python -m duckrabbit publish --output-dir "$OUT"
uv run python scripts/generate_manuscript_variables.py --output-dir "$OUT"
uv run python scripts/validate_scholarship.py
uv run python -m duckrabbit audit --output-root "$OUT" --release
```

This verifies the current source-owned figures/tables/manuscript hydration and
offline release contract; it does not perform native PDF/HTML/slides rendering,
live scholarship resolution, visual acceptance, or DOI minting.
