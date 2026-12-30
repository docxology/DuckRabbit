# Regeneration, Provenance Retention, and Versioned Software Identity {#sec:reproducibility}

## Reconstruct canonical stimuli before comparing delivery files

The reproducibility contract is:

1. construct the same frozen parameter dataclass;
2. use the same generator ID and the same deterministic seed;
3. compare the canonical artifact digest;
4. record the parameter schema, typed parameters, taxonomy, evidence boundary,
   canonical byte serialization, objective metrics, and encoding request;
5. if a file is written, inspect the decoded media and compare dimensions,
   channels, rates, frame counts, durations, timing offsets, and encoded hash;
6. retain the v2 manifest and source-data sidecars with the generated figure or
   table.

The current generators are analytic in their typed
parameters: the request seed *s* is recorded in manifests and study plans and
excluded from the canonical digest, but it does not yet alter artifact bytes;
seed-driven stimulus randomization awaits a stochastic generator.

The contract is deliberately stronger than “the file can be downloaded.”
Research-software guidance treats versioned code, executable procedures,
dependencies, and retained inputs as part of the reproducible object
[@sandve2013simple; @wilson2014bestpractices]. FAIR guidance further asks that
digital research objects be findable, accessible, interoperable, and reusable,
while noting that software has lifecycle and maintenance constraints that are
not identical to those of static data [@wilkinson2016fair;
@lamprecht2020fairsoftware]. DuckRabbit operationalizes those principles with
typed metadata, deterministic hashes, source-data sidecars, explicit licenses,
and release gates rather than by implying that a generated media file is a
complete scientific replication.

The package reports implemented, planned, input_required as its catalog status vocabulary and
currently covers audio-visual, auditory, visual. The evidence layer contains 18
entry records backed by 36 source records, covering
18/18 catalog entries. The publication
workflow produces 16 figures and 10
tables from the live registry.

## Current source and historical archives have distinct identities

The public software record is
[the DuckRabbit public GitHub repository](https://github.com/docxology/DuckRabbit),
with Daniel Ari Friedman of the Active Inference Institute as author. The
historical v0.5.0 archive uses concept DOI
[10.5281/zenodo.21419693](https://doi.org/10.5281/zenodo.21419693) and version DOI
[10.5281/zenodo.21419694](https://doi.org/10.5281/zenodo.21419694).
For the unreleased software, cite the version in the manuscript configuration
and its exact source commit. The DOI status remains `forthcoming`.

The canonical buffer is the primary identity of a stimulus. Encoded files are
delivery artifacts with format-specific tolerances. The observer protocol is a
separate evidence layer: a manifest documents stimulus and delivered-file facts,
not calibrated device presentation or what an observer experienced.

## Retain the complete synthetic model specification with its outputs

Synthetic psychophysics is a third, deliberately bounded object: the model is
a hand-specified deterministic feature observer; no training data; human_data=false, registered as `duckrabbit.synthetic.feature_observer`.
The model version, feature schema, weights, temperature, seed, calibration
statement, canonical reference/comparison digests, and `human_data=false` flag
are retained in `output/data/synthetic_psychophysics.json`. Re-running this
diagnostic checks deterministic model orchestration and stimulus-feature
sensitivity; it does not estimate a human observer or replace empirical
psychophysics.

## Relational verification rejects internally inconsistent media summaries

The v2 verifier is a relational check rather than a field-presence check. It
rejects summaries whose dimensions, dtype, byte count, rates, duration, signal
range, frame deltas, or signed audiovisual offset disagree. Public manifest and
inspection mappings are recursively frozen after validation, and rational frame
rates are reduced before entering the clock contract. The read-only capability
probe records whether Pillow, NumPy, ffmpeg, or ffprobe are available in the
current environment; unavailable delivery paths remain explicit rather than
being silently downgraded.

## Regeneration commands do not certify typeset page layout

The minimal regeneration commands are:

```bash
uv run pytest -q --cov=src/duckrabbit --cov-fail-under=90
uv run python scripts/generate_publication_outputs.py
uv run python scripts/generate_manuscript_variables.py
```

## Performance receipts bind timings to fixed workloads and environments

The package also provides `scripts/profile_workloads.py` for fixed real
catalog, hashing, metric, observer, media, publication, and audit workloads.
Source hashes, runtime-input hashes, environment details, and deterministic
result signatures accompany the samples. Warm-up and repeated ordinary timing
calls are separate from cProfile and allocation-tracing calls. A comparison is
invalid when its environment, scenario, or result differs; profiling timings
are not estimates of perceptual latency or participant performance.

Python 3.15 supports the profiling workflow, while the portable package retains
its declared Python compatibility range. Optional native sampling remains
subject to host process-inspection permissions; an unavailable sampler is
reported as unavailable, not inferred to have succeeded. The dated engineering
review and raw timing receipts live in `docs/performance-review-2026-10-17.md`
and `docs/benchmarks/`, outside the scientific evidence matrix.

## Data availability excludes participant records; software citation is versioned

No participant records, fitted observer coefficients, or human psychophysics
are bundled. The synthetic diagnostic is explicitly model output with
`human_data=false` and `training_data=none`. Reuse should cite Daniel Ari
Friedman and the release metadata in `CITATION.cff`, together with the
source-specific scholarship in `references.bib`. Software-citation principles
recommend citing the software object itself, with enough version and identity
information to distinguish one release from another [@smith2016software].
The current DOI fields are empty with `doi_status: forthcoming`. Historical
identifiers above remain unchanged and do not silently identify the new version.
