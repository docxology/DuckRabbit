# DuckRabbit documentation

This is the entry point for **current, source-owned guidance**. Version 2026.12.30
is **unreleased**, DOI forthcoming. [Changelog](../CHANGELOG.md),
[Roadmap](roadmap.md) and [Release records](releases/README.md) own
release history and backlog/release status; dated reports below are observations
of earlier bound inputs, not evergreen acceptance.

## Install and use stimuli

- [Quickstart](quickstart.md): locked installation, catalog discovery, typed
  parameter validation, generation, decode inspection, and manifest verification.
- [Standalone use](standalone.md): native checkout versus installed-wheel
  scope, with no external infrastructure prerequisite.
- [Package overview and Python examples](package-guide.md): canonical versus encoded
  artifacts, scientific limits, authorship, and citation.

## Understand the API and architecture

- [Stimulus interfaces](api/README.md): typed catalog, in-memory images, encoded outputs, and manifests.
- [Architecture and module ownership](architecture.md): typed request → registry
  → canonical artifact → adapter → inspection/manifest → publication boundaries.
- [Contributor instructions](agent_instructions.md): where a change belongs,
  deterministic contracts, and evidence required at handoff.
- [Performance profiling](performance.md): real workload definitions, compatible
  comparisons, and separate timing, cProfile, allocation, and sampling evidence.

## Generate and review graphics and manuscript inputs

- [Visualization contracts and review](visualization.md): live versus historical
  figure counts, scientific graphical abstract versus editorial cover, signal
  envelope/source-data interpretation, typography, and actual visual inspection.
- [Graphical abstract assets](assets/README.md): the repository preview, its source
  summary, and the separate generated manuscript figure.
- [Publication workflow](publication.md): canonical native bundle recipe,
  Markdown hydration, strict replay, and isolated optional typesetting.
- [Manuscript source map](manuscript/README.md): chapter/variable ownership;
  use the publication recipe above for non-destructive current commands.

The designated local staging path is `output/visual-review-2026-11-08/`.
Generate the bundle locally by following the [publication procedure](publication.md).
The [signed-default verification](https://github.com/docxology/DuckRabbit/issues/11)
and [merged layout correction](https://github.com/docxology/DuckRabbit/pull/12)
record the PDF, HTML and slides checks for commit `abf8d84e`. The retained
[`output/review-2026-11-08/`](../output/review-2026-11-08/) is the earlier
15-scientific-figure baseline. Its receipts apply to that earlier source.

## Test software and preserve security/scientific boundaries

- [Testing and security boundaries](testing_philosophy.md): real computations,
  codecs, negative controls, native gates, and the limits of structural/replay QA.
- [Scholarship and evidence](scholarship.md): source tiers, offline snapshot
  lineage versus live identity, bibliography coverage, and unresolved blockers.

Hashes bind bytes, replay binds trusted implementations, and rendered pages
require actual visual inspection. None establishes human perception, decoder
sandboxing, authenticated authorship, live scholarly identity, or publication
by itself. Synthetic outputs remain `human_data=false`.

## Prepare an authorized release

- [Publication procedure](publication.md): generation and native audit interface.
- [Public-release checklist](public-release-checklist.md): compatibility,
  dependency/security review, live scholarship, visual acceptance, source/output
  bindings, and tag/deposit/DOI sequencing.

A local build or passing `audit --release` does not mint a release. Existing
unresolved scholarly identities remain blockers; use dated evidence only for
the exact observation it records.

## Dated historical receipts

The [archive index](archive/README.md) points to the dated manuscript status
and the earlier retained November review bundle.

These documents and their retained output trees are read-only history. Their
source hashes, environments, commands, and limitations determine what they
support. In particular, October rendering cannot verify November source, and
the earlier November baseline cannot verify the visual refresh.

| Date | Receipt and bounded purpose |
| --- | --- |
| 2026-11-08 | [Candidate audit](audit-2026-11-08.md): earlier native/render proof, distinct historical PDF identities, and unresolved live bibliography identities; [retained baseline](../output/review-2026-11-08/). |
| 2026-10-19 | [Rendering review](rendering-2026-10-19.md): declared TeX overlay, separate digital-review PDF, and residual print/editorial limits. |
| 2026-10-19 | [Source closeout](closeout-2026-10-19.md): historical lease/source gates; the older exclusive-lock blocker was not current at that observation. |
| 2026-10-18 | [Verification](verification-2026-10-18.md): live scholarship observations and unsuccessful PDF attempt for its bound inputs. |
| 2026-10-17 | [Correctness review](review-2026-10-17.md): defects, regression contracts, and evidence limits. |
| 2026-10-17 | [Performance/presentation review](performance-review-2026-10-17.md) and [benchmark receipts](benchmarks/README.md): measured gains/non-gains and environment bindings, not present-source speed claims. |
