# Figure Lineage, Equation Traceability, and Scholarship Audit Boundaries {#sec:publication_audit}

The publication layer is generated from the same typed package state as the
stimuli. It contains 16 scientific figures, 10
machine-readable tables, and a separately provenance-recorded editorial cover.
The cover is an illustration of the project's subject and methods aesthetic; it
is not a stimulus, a participant result, or evidence of a perceptual effect.

Dense catalog, auditory, scholarship and formalism overviews also have
source-derived readable detail variants. Their dedicated panel report retains
record identities and exact source/raster provenance; these presentation views
do not add generators, scientific figures, datasets or observer findings.
Declared renderer adapters supply readable detail contexts without changing the
canonical figure labels or source data. Native replay and actual delivery-scale
inspection remain separate acceptance obligations.

## Claim levels separate buffers, measurements, delivery, and observer hypotheses

![Canonical stimulus branches to physical metric and encoded media; a separate observer-hypothesis box lies beyond a boundary that no inference arrow crosses.](../../output/figures/claim_boundary.png){#fig:claim_boundary}

What this figure shows: Canonical stimulus branches to physical metric and encoded media; a separate observer-hypothesis box lies beyond a boundary that no inference arrow crosses. The diagram branches from canonical stimulus identity to physical measurements and encoded-media inspection, while isolating the future observer hypothesis behind an explicit evidence boundary. No arrow connects those engineering branches to an observer result. Source data output/data/claim_boundary.json records stage definitions, the two canonical dependencies, and the absence of observer data; delivery is not a higher level of perceptual evidence than a canonical measurement. Controls: claim levels in the taxonomy and manifest; seed not applicable to the explanatory diagram. Objective facts: no unit-bearing objective quantity is applicable; dependencies and evidence boundaries are preserved in source data. Claim level: source_supported. Source data: output/data/claim_boundary.json (SHA-256 digest recorded in the figure registry). Evidence lineage: formalism:eq:observer_estimand, formalism:eq:canonical_digest. Limitations: The diagram documents a claim contract and does not replace a preregistered observer study or empirical data. Boundary: A deterministic artifact can support a future hypothesis but cannot supply the observer data required to test it.

The claim boundary in [@fig:claim_boundary] is a typed epistemic interface. A
canonical digest identifies a deterministic buffer; objective metrics identify
properties of that buffer; encoded-media verification identifies facts of the
delivered file. A future observer hypothesis is a different object with its
own protocol, estimand, and planned uncertainty procedure.

## Source roles and versioned metadata preserve scholarly lineage

![Rows map catalog entries to source-role counts, supported claims, first limitations and printed implementation status; full lineage and engineering bases remain in source data.](../../output/figures/scholarship_map.png){#fig:scholarship_map}

What this figure shows: Rows map catalog entries to source-role counts, supported claims, first limitations and printed implementation status; full lineage and engineering bases remain in source data. The map shows each catalog entry's primary, review and theory source-role counts, exact supported claim, first recorded limitation, and implementation status. Source data output/data/scholarship_map.json retain complete source identifiers, engineering bases and all limitations from the checked-in evidence matrix. Counts are not evidence-strength scores, and a source record does not certify pixel- or task-identical replication. Controls: checked-in evidence matrix; source roles and entry statuses; audit date recorded in data/evidence_matrix.json. Objective facts: one evidence row per catalog entry (18 entries); source-tier counts, exact claim text, engineering basis, limitations, and gap status. Claim level: source_supported. Source data: output/data/scholarship_map.json (SHA-256 digest recorded in the figure registry). Evidence lineage: gregory1997visual, brugger1999duckrabbit, yildiz2022ponzo, hirst2020sound, bruns2019ventriloquist. Limitations: The offline snapshot validates citation and lineage structure; live resolver status is a separate audit, and classifications can remain contested. Boundary: Scholarship coverage bounds the package’s evidence record and does not establish an observer-level effect.

The source map [@fig:scholarship_map] and the evidence audit
[@tbl:evidence_audit] distinguish six roles. The figure counts citations for
primary demonstrations, reviews or syntheses, and theoretical accounts. Its
source data also record DuckRabbit's engineering basis, evidence limitations,
and planned or input-required implementation gaps. The audit table combines
these last three fields in a lineage row for each catalog entry and records
the missing contract where specified. Brugger's
duck/rabbit study documents variation across figure variants and observers;
this supports a careful ambiguity-family record, not a universal bistability
claim [@brugger1999duckrabbit]. Yildiz et al. review competing explanations of
Ponzo-like illusions, so the catalog retains both a geometric construction and
an unresolved theoretical boundary [@yildiz2022ponzo]. Repp's tritone analysis
likewise motivates listener- and context-sensitive limitations
[@repp1997tritone].

The audit also treats software and its metadata as part of the scholarly
record. FAIR guidance emphasizes machine-actionable provenance and reuse, and
software-citation principles emphasize crediting an identifiable version rather
than citing an undifferentiated project name [@wilkinson2016fair;
@smith2016software]. Accordingly, the package includes `CITATION.cff`,
CodeMeta, Zenodo metadata, versioned manifests, source-data sidecars, and
resolver-linked bibliography entries. These improve discoverability and
attribution; they do not increase the evidential level of any perceptual claim.

The public software identity is explicit: DuckRabbit source is available
at the [DuckRabbit public GitHub repository](https://github.com/docxology/DuckRabbit)
under the authorship of Daniel Ari Friedman, Active Inference Institute. The
current development source is unreleased and has no assigned DOI.
The version DOI identifies the published v0.5.0 archive. Source and manuscript corrections
require a new versioned deposit. Native PDF/HTML/slides rendering and page-level
validation are separate gates, not implied by a passing package audit.

## Equations link to implementations; metric plots retain objective units

![Rows connect equation labels to their mathematical definition, implementation paths, tests, figure labels, and claim levels.](../../output/figures/formalism_traceability.png){#fig:formalism_traceability}

What this figure shows: Rows connect equation labels to their mathematical definition, implementation paths, tests, figure labels, and claim levels. The traceability registry connects the nine numbered equations to symbols, implementation modules, tests, and registered figures. Source data output/data/formalism_traceability.json is the machine-readable crosswalk used by the manuscript; it demonstrates contract coverage and test linkage without converting formal notation into empirical evidence. Controls: formalism registry version; seed not applicable to the traceability diagram. Objective facts: nine equation records with implementation, test, figure, and claim-level fields; no unit-bearing measurement is plotted. Claim level: physical_metric. Source data: output/data/formalism_traceability.json (SHA-256 digest recorded in the figure registry). Evidence lineage: formalism:eq:canonical_digest, formalism:eq:clock_definition, formalism:eq:objective_statistics. Limitations: Traceability records documentation and verification scope; it does not establish the truth of an observer-level theory. Boundary: A linked equation and test can show an implemented contract, not a validated perceptual law.

The formalism registry [@fig:formalism_traceability] links equations
[@eq:typed_request; @eq:canonical_generation; @eq:canonical_digest; @eq:encoding_verification; @eq:clock_definition; @eq:objective_statistics; @eq:temporal_spectral_metrics; @eq:observer_estimand; @eq:synthetic_observer]
to implementation modules, tests, and figures. The contract is intentionally
auditable: equation labels point to code-owned records, while empirical claims
remain outside the generator's authority.

![Four artifact cards list image, audio, video, and audiovisual metrics with units, computation provenance, and claim level.](../../output/figures/metrics_dashboard.png){#fig:metrics_dashboard}

What this figure shows: Four artifact cards list image, audio, video, and audiovisual metrics with units, computation provenance, and claim level. The dashboard presents representative measurements from image, audio, video, and audiovisual canonical artifacts. Source data output/data/metrics_dashboard.json retains metric name, value, unit, computation version, tolerance, claim level, and canonical digest; image values are an uncalibrated grayscale/weighted-RGB proxy with explicit transfer/window definitions and definition hashes, amplitude is normalized, spectra are in hertz, frame differences are normalized pixel differences, and synchronization is in milliseconds. Controls: default canonical artifacts; metric computation version and tolerance recorded in the source-data sidecar; seed s=0. Objective facts: finite objective values with units: normalized luminance/amplitude, Hz, normalized pixel difference, ms, counts, and durations. Claim level: physical_metric. Source data: output/data/metrics_dashboard.json (SHA-256 digest recorded in the figure registry). Evidence lineage: formalism:eq:objective_statistics, formalism:eq:temporal_spectral_metrics. Limitations: Metrics are media properties and do not encode pitch, size, motion, localization, binding, or other observer interpretations. Boundary: Metric reproducibility is a package property; interpretation as perception requires a separate observer design and data.

The metrics dashboard [@fig:metrics_dashboard] reports units, computation
version, and canonical digests. Luminance statistics are normalized raster
properties; RMS and peak are normalized-amplitude properties; spectral values
are in Hz; frame deltas are normalized pixel differences; and synchronization
offsets are in milliseconds. None is a psychophysical score.

![Horizontal interval markers show typed domains for dimensions, luminance, levels, frequency, sampling, frame rate, synchronization, and spatial discrepancy.](../../output/figures/parameter_domains.png){#fig:parameter_domains}

What this figure shows: Horizontal interval markers show typed domains for dimensions, luminance, levels, frequency, sampling, frame rate, synchronization, and spatial discrepancy. The domain map shows the validated ranges for dimensions, luminance, grayscale and quantization levels, frequency, sampling rate, frame rate, synchronization offset, and spatial discrepancy. Source data output/data/parameter_domains.json records the type name, unit, interval, and engineering role; intervals prevent malformed media and are not proposed as sensitivity thresholds. Controls: parameter schema version and validated scalar domains; seed not applicable to the domain diagram. Objective facts: dimensionless, pixel, level, Hz, samples/s, frames/s, ms, and normalized spatial units as listed per parameter. Claim level: canonical_stimulus. Source data: output/data/parameter_domains.json (SHA-256 digest recorded in the figure registry). Evidence lineage: formalism:eq:typed_request. Limitations: The intervals are software validation bounds and do not encode safe listening levels, display limits, or psychophysical thresholds. Boundary: A valid parameter is a reproducible construction request, not evidence that the requested value is perceptually effective.

The domain map [@fig:parameter_domains] is a validation visualization. Bounds
are chosen to prevent malformed media and unsafe encodings, not to predict a
viewer, listener, or participant's sensitivity.

## Trial records and synthetic diagnostics stop short of observer evidence

![A flow diagram connects trial identity, randomization, stimulus manifest, response, aggregate estimand, and analysis-model templates, with a synthetic-only boundary.](../../output/figures/observer_protocol.png){#fig:observer_protocol}

What this figure shows: A flow diagram connects trial identity, randomization, stimulus manifest, response, aggregate estimand, and analysis-model templates, with a synthetic-only boundary. The data-free protocol template moves from pseudonymous trial identity and deterministic randomization to a stimulus manifest and encoded-file hash, typed response or missingness, and a preregistered estimand. Source data output/data/observer_protocol.json records the study design, randomization seed, model templates, and synthetic-only status; no participant record is included. Controls: study design and deterministic randomization seed recorded in the sidecar; synthetic response generation is separate from human data. Objective facts: trial counts, condition structure, estimand templates, response schemas, and model families; participant outcomes are not applicable. Claim level: observer_hypothesis. Source data: output/data/observer_protocol.json (SHA-256 digest recorded in the figure registry). Evidence lineage: observer:preregistered_estimands. Limitations: The scaffold specifies future data collection and analysis but supplies no participant responses, fitted coefficients, power claim, or validated observer effect. Boundary: The protocol requires ethical review, task and calibration specifications, and preregistration before human use, not evidence that the proposed effect exists.

The observer-design diagram [@fig:observer_protocol] starts with a pseudonymous
trial identity and deterministic randomization, binds the stimulus manifest and
encoded hash, and records a typed response or missingness state. Its estimand
must be specified by a future protocol, not inferred from the diagram. The companion diagnostic
[@fig:synthetic_psychophysics] is a deterministic, hand-specified feature
observer with `training_data=none` and `human_data=false`; it is not a
pretrained vision model, psychometric function, or participant result. Human
psychophysics remains a future evidence layer requiring calibrated playback,
consent, preregistration, and observed responses.

## Generated tables expose captions, evidence, formalism, and claim lineage

| Audit details | Records |
|---|---:|
| Caption and accessibility records | 16 |

: Code-owned caption, source-data, and accessibility audit. {#tbl:caption_audit}

**Figure / claim level.** fig:architecture; canonical\_stimulus

**Source and evidence.** output/data/architecture.json; formalism:eq:typed\_request, formalism:eq:canonical\_generation, formalism:eq:encoding\_verification

**Controls and objective facts.** Controls: typed request q=(i,θ,s,e) with seed s=0; default generator and delivery-independent canonicalization Objective: no unit-bearing objective quantity is applicable to this architecture diagram; stage identities and provenance fields are recorded in the sidecar

**Limitations, boundary, and accessibility.** Limitations: The schematic abstracts implementation boundaries and does not represent an observer study or a causal theory of perception. Boundary: The pipeline verifies reproducible media facts, not what a person experiences. Accessibility: Stage names, mathematical symbols, and arrow direction are printed directly; color is redundant.

**Figure / claim level.** fig:catalog\_matrix; source\_supported

**Source and evidence.** output/data/catalog\_matrix.json; gregory1997visual, hirst2020sound, bruns2019ventriloquist

**Controls and objective facts.** Controls: live taxonomy registry; evidence matrix snapshot; seed not applicable to the catalog diagram Objective: 18 catalog rows; categorical facets and statuses; no observer-level quantity is applicable

**Limitations, boundary, and accessibility.** Limitations: Taxonomy facets are engineering classifications and remain provisional where the literature supports competing accounts. Boundary: Catalog coverage is bounded to this registered package and does not enumerate all known illusions. Accessibility: Every status and facet is written as text; color only reinforces the printed status.

**Figure / claim level.** fig:visual\_panel; canonical\_stimulus

**Source and evidence.** output/data/visual\_panel.json; gregory1997visual, brugger1999duckrabbit, howe2005muller, morgan1999poggendorff, fisher1967ponzo, yildiz2022ponzo, kanizsa1976contours, mruczek2015ebbinghaus, earle1995zollner, wertheimer1912motion, sekuler1996wertheimer

**Controls and objective facts.** Controls: one default typed parameter object per implemented visual entry; seed s=0; dimensions, luminance bounds, grayscale, and quantization controls remain in each generator schema; temporal entries display their first frame but retain sequence metrics Objective: per tile: mean and standard deviation of the declared uncalibrated channel-value proxy, unique raster levels, and canonical SHA-256 digest; temporal entries additionally retain frame count, frame rate, and frame deltas; definitions and units are in the source data JSON

**Limitations, boundary, and accessibility.** Limitations: The gallery is complete for implemented visual entries in this package, not a complete survey of visual illusions; literature families, historical displays, and DuckRabbit rasters are not pixel-identical by default. Viewing scale, display calibration, viewing distance, and observer conditions can change the relevance of a construction; the gallery does not measure an observer's perceptual report. Boundary: The figure establishes coverage of the package's implemented visual constructions and their deterministic raster facts. It does not establish that any viewer will perceive the named signature, nor that the set is exhaustive of the visual-illusion literature. Accessibility: Each tile is labeled by stable illusion ID and accompanied by printed luminance, level-count, and digest fields; color only reinforces grouping and is not required to identify a stimulus.

**Figure / claim level.** fig:visual\_sweep; physical\_metric

**Source and evidence.** output/data/visual\_sweep.json; brugger1999duckrabbit, gregory1997visual

**Controls and objective facts.** Controls: duck\_weight ∈ {0,.25,.5,.75,1}; grayscale=quantization ∈ {2,4,8,16,32}; seed s=0 Objective: 25 canonical rasters; unique levels, normalized mean luminance, and effective dynamic range per cell

**Limitations, boundary, and accessibility.** Limitations: The grid is a sensitivity of the construction parameters, not a psychophysical sensitivity curve or a validated observer effect. Boundary: The chosen grid is an engineering sampling of the parameter domain and does not imply an optimal or perceptually uniform spacing. Accessibility: Row and column labels state the parameter values; numerical metrics and units are available in the sidecar.

**Figure / claim level.** fig:temporal\_sequence; physical\_metric

**Source and evidence.** output/data/temporal\_sequence.json; wertheimer1912motion, sekuler1996wertheimer

**Controls and objective facts.** Controls: visual.apparent\_motion default typed parameters; frame rate and frame count from the canonical sequence; seed s=0 Objective: timestamps in seconds, frame rate in frames/s, frame count, rational frame rate in frames/s, and adjacent-frame normalized pixel difference

**Limitations, boundary, and accessibility.** Limitations: Frame succession and deltas are canonical construction properties, not decoded timing measurements; playback timing, display persistence, and motion reports require a controlled observer task. Boundary: The figure documents temporal structure rather than the presence, direction, or strength of perceived motion. Accessibility: Zero-based frame index, seconds, frames per second, and normalized-difference axes are explicit without color.

**Figure / claim level.** fig:audio\_signals; physical\_metric

**Source and evidence.** output/data/audio\_signals.json; shepard1984scale, zatorre2005missing, deutsch1986tritone, repp1997tritone, deutsch1974octave, warren1970continuity, riecke2011continuity

**Controls and objective facts.** Controls: default typed audio parameters and sample rates at seed 0; disjoint all-sample per-channel extrema bins; one-sided FFT display with 48 frequency-labelled peak-magnitude bands Objective: RMS and peak in normalized amplitude; centroid and bandwidth in Hz; crest as a ratio; sample rate in samples/s; exact bin sample boundaries and canonical SHA-256 digest

**Limitations, boundary, and accessibility.** Limitations: Extrema aggregation preserves amplitude bounds, not within-bin sample order or event time. Playback level, transducer response, dichotic separation, masker design, and listener judgments remain external. Boundary: The figure compares generated signal properties and literature-linked families; it does not establish pitch, continuity, or stream organization for a listener. Accessibility: Channel indices, extrema convention, spectral normalization, amplitude and frequency units are explicit; complete per-channel extrema arrays are retained in source data, not the original sample-by-sample signals.

**Figure / claim level.** fig:audiovisual\_timeline; physical\_metric

**Source and evidence.** output/data/audiovisual\_timeline.json; shams2000sifi, hirst2020sound, vroomen2004temporal, hartcherobrien2011temporal

**Controls and objective facts.** Controls: audiovisual.sound\_induced\_flash default shared timeline; declared sync offset ΔAV and spatial offset; seed s=0 Objective: video frame-hold grayscale/weighted-RGB proxy and mean-channel absolute audio amplitude on shared time in seconds; ΔAV in ms; spatial discrepancy in normalized units; frame and sample clocks in the sidecar

**Limitations, boundary, and accessibility.** Limitations: Display refresh, audio hardware, event latency, and observer temporal binding are not measured by this figure. Boundary: A shared-clock construction is not evidence that observers bind the events at the declared or any other perceptual time. Accessibility: The two channels, time axis, signed offset convention, and normalized spatial discrepancy are labeled in text.

**Figure / claim level.** fig:encoding\_verification; encoded\_media

**Source and evidence.** output/data/encoding\_verification.json; engineering:typed\_media\_adapters

**Controls and objective facts.** Controls: declared typed adapter contracts; no encoding or capability probe executed for this diagram Objective: categorical adapter and verification scope; no unit-bearing measurement is plotted; NPZ retains exact canonical arrays while other formats require decoded/tolerance-aware checks

**Limitations, boundary, and accessibility.** Limitations: Actual backend availability, codec versions, metadata, and lossy tolerances require a separate delivery run; playback software can expose additional behavior. Boundary: An adapter contract or successful encode/decode does not validate an observer effect or establish cross-device perceptual equivalence. Accessibility: Format, backend, delivery fact and verification columns are textual and remain usable without color.

**Figure / claim level.** fig:synthetic\_psychophysics; synthetic\_model\_output

**Source and evidence.** output/data/synthetic\_psychophysics.json; observer:preregistered\_estimands

**Controls and objective facts.** Controls: duck\_weight comparison against fixed reference; serialized feature weights and temperature; seed s=0 Objective: model probability, null baseline, ablations, temperature sensitivity and exact-self control; full feature values, specifications and canonical stimulus digests; human\_data=false; training\_data=none

**Limitations, boundary, and accessibility.** Limitations: The model is hand-specified, has no training data, has not been calibrated against observers, and does not estimate a human threshold or effect size. Its probabilities and the finite configuration range are model outputs, not participant responses, confidence intervals, or a psychometric function. Boundary: This diagnostic tests deterministic orchestration and metamorphic input-output behavior only; empirical psychophysics remains future work. Accessibility: Model scale, reference line, model identity, and `human\_data=false` are printed; color is not needed to interpret the curve.

**Figure / claim level.** fig:claim\_boundary; source\_supported

**Source and evidence.** output/data/claim\_boundary.json; formalism:eq:observer\_estimand, formalism:eq:canonical\_digest

**Controls and objective facts.** Controls: claim levels in the taxonomy and manifest; seed not applicable to the explanatory diagram Objective: no unit-bearing objective quantity is applicable; dependencies and evidence boundaries are preserved in source data

**Limitations, boundary, and accessibility.** Limitations: The diagram documents a claim contract and does not replace a preregistered observer study or empirical data. Boundary: A deterministic artifact can support a future hypothesis but cannot supply the observer data required to test it. Accessibility: Each branch is named and described in text; the isolated observer boundary is stated without relying on color.

**Figure / claim level.** fig:scholarship\_map; source\_supported

**Source and evidence.** output/data/scholarship\_map.json; gregory1997visual, brugger1999duckrabbit, yildiz2022ponzo, hirst2020sound, bruns2019ventriloquist

**Controls and objective facts.** Controls: checked-in evidence matrix; source roles and entry statuses; audit date recorded in data/evidence\_matrix.json Objective: one evidence row per catalog entry (18 entries); source-tier counts, exact claim text, engineering basis, limitations, and gap status

**Limitations, boundary, and accessibility.** Limitations: The offline snapshot validates citation and lineage structure; live resolver status is a separate audit, and classifications can remain contested. Boundary: Scholarship coverage bounds the package’s evidence record and does not establish an observer-level effect. Accessibility: Source roles, claims, limitations, and statuses are printed or available in source data; no category is encoded by color alone.

**Figure / claim level.** fig:formalism\_traceability; physical\_metric

**Source and evidence.** output/data/formalism\_traceability.json; formalism:eq:canonical\_digest, formalism:eq:clock\_definition, formalism:eq:objective\_statistics

**Controls and objective facts.** Controls: formalism registry version; seed not applicable to the traceability diagram Objective: nine equation records with implementation, test, figure, and claim-level fields; no unit-bearing measurement is plotted

**Limitations, boundary, and accessibility.** Limitations: Traceability records documentation and verification scope; it does not establish the truth of an observer-level theory. Boundary: A linked equation and test can show an implemented contract, not a validated perceptual law. Accessibility: Equation labels, code paths, tests, and figure labels are written as text.

**Figure / claim level.** fig:metrics\_dashboard; physical\_metric

**Source and evidence.** output/data/metrics\_dashboard.json; formalism:eq:objective\_statistics, `formalism:eq:temporal_spectral_metrics`

**Controls and objective facts.** Controls: default canonical artifacts; metric computation version and tolerance recorded in the source-data sidecar; seed s=0 Objective: finite objective values with units: normalized luminance/amplitude, Hz, normalized pixel difference, ms, counts, and durations

**Limitations, boundary, and accessibility.** Limitations: Metrics are media properties and do not encode pitch, size, motion, localization, binding, or other observer interpretations. Boundary: Metric reproducibility is a package property; interpretation as perception requires a separate observer design and data. Accessibility: Every numerical value is paired with a printed unit or an explicit dimensionless definition.

**Figure / claim level.** fig:parameter\_domains; canonical\_stimulus

**Source and evidence.** output/data/parameter\_domains.json; formalism:eq:typed\_request

**Controls and objective facts.** Controls: parameter schema version and validated scalar domains; seed not applicable to the domain diagram Objective: dimensionless, pixel, level, Hz, samples/s, frames/s, ms, and normalized spatial units as listed per parameter

**Limitations, boundary, and accessibility.** Limitations: The intervals are software validation bounds and do not encode safe listening levels, display limits, or psychophysical thresholds. Boundary: A valid parameter is a reproducible construction request, not evidence that the requested value is perceptually effective. Accessibility: Type names, endpoints, units, and roles are printed; interval color is redundant.

**Figure / claim level.** fig:observer\_protocol; observer\_hypothesis

**Source and evidence.** output/data/observer\_protocol.json; observer:preregistered\_estimands

**Controls and objective facts.** Controls: study design and deterministic randomization seed recorded in the sidecar; synthetic response generation is separate from human data Objective: trial counts, condition structure, estimand templates, response schemas, and model families; participant outcomes are not applicable

**Limitations, boundary, and accessibility.** Limitations: The scaffold specifies future data collection and analysis but supplies no participant responses, fitted coefficients, power claim, or validated observer effect. Boundary: The protocol requires ethical review, task and calibration specifications, and preregistration before human use, not evidence that the proposed effect exists. Accessibility: Every protocol step and the no-participant-data boundary is stated in text; arrows and labels remain legible without color.

**Figure / claim level.** fig:graphical\_abstract; canonical\_stimulus

**Source and evidence.** output/data/graphical\_abstract.json; formalism:eq:typed\_request, formalism:eq:canonical\_generation, formalism:eq:canonical\_digest, engineering:typed\_media\_adapters, brugger1999duckrabbit, zatorre2005missing, wertheimer1912motion, shams2000sifi

**Controls and objective facts.** Controls: four live default typed requests at seed 0; no substituted or decorative signals Objective: normalized pixel/amplitude values, sample rate in samples/s, frame rate in frames/s, timestamps in seconds, audiovisual offsets in ms and normalized spatial units; complete canonical SHA-256 digests in source data

**Limitations, boundary, and accessibility.** Limitations: Raster thumbnails quantize normalized pixels to uint8; extrema bins preserve amplitude bounds but not within-bin event time. Canonical digests identify complete original artifacts. No delivery encode is executed for this diagram, and no observer responses or perceptual validation are included. Boundary: Synthetic stimulus construction and deterministic verification contracts do not establish an observer-level effect. Accessibility: Panel letters, generator IDs, time units, and epistemic boundaries are explicit; full plotted arrays and digests are in the source-data sidecar.

| Audit details | Records |
|---|---:|
| Evidence and citation records | 54 |

: Source-tiered evidence, DOI/URL verification, exact supported claims, engineering departures, limitations, and explicit planned/input-required gaps. {#tbl:evidence_audit}

**Key.** gregory1997visual

**Record and citations.** review; gregory1997visual

**DOI and URL.** DOI: 10.1016/S1364-6613(97)01060-7; URL: <https://pubmed.ncbi.nlm.nih.gov/21223901/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** A non-exhaustive classification of visual illusion families.

**Key.** hirst2020sound

**Record and citations.** review; hirst2020sound

**DOI and URL.** DOI: 10.1016/j.neubiorev.2020.09.006; URL: <https://www.sciencedirect.com/science/article/pii/S0149763420305637>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** A review of sound-induced flash paradigms and multisensory temporal inference.

**Key.** howe2005muller

**Record and citations.** theory; howe2005muller

**DOI and URL.** DOI: 10.1073/pnas.0409314102; URL: <https://doi.org/10.1073/pnas.0409314102>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** A statistical image-source account of Müller-Lyer geometry.

**Key.** morgan1999poggendorff

**Record and citations.** theory; morgan1999poggendorff

**DOI and URL.** DOI: 10.1016/S0042-6989(98)00243-0; URL: <https://doi.org/10.1016/S0042-6989(98)00243-0>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** A mechanistic account of Poggendorff orientation estimation.

**Key.** fisher1967ponzo

**Record and citations.** primary; fisher1967ponzo

**DOI and URL.** DOI: 10.1038/215553a0; URL: <https://www.nature.com/articles/215553a0>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** A primary investigation of identical targets embedded in an angular context.

**Key.** kanizsa1976contours

**Record and citations.** primary; kanizsa1976contours

**DOI and URL.** DOI: 10.1038/scientificamerican0476-48; URL: <https://pubmed.ncbi.nlm.nih.gov/1257734/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Canonical illusory-contour inducer arrangements.

**Key.** mruczek2015ebbinghaus

**Record and citations.** primary; mruczek2015ebbinghaus

**DOI and URL.** DOI: 10.3389/fnhum.2015.00077; URL: <https://pmc.ncbi.nlm.nih.gov/articles/PMC4332331/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Context-dependent size judgments in Ebbinghaus-family stimuli.

**Key.** wertheimer1912motion

**Record and citations.** primary; wertheimer1912motion

**DOI and URL.** DOI: not\_recorded; URL: <https://bibbase.org/network/publication/wertheimer-experimentellestudienberdassehenvonbewegung-1912>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Foundational apparent-motion experiments using successive spatial events.

**Key.** sekuler1996wertheimer

**Record and citations.** review; sekuler1996wertheimer

**DOI and URL.** DOI: 10.1068/p251243; URL: <https://journals.sagepub.com/doi/10.1068/p251243>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** A review connecting Wertheimer's successive-event findings to later apparent-motion research and clarifying their historical scope.

**Key.** shepard1984scale

**Record and citations.** primary; shepard1984scale

**DOI and URL.** DOI: 10.1126/science.226.4680.1333; URL: <https://doi.org/10.1126/science.226.4680.1333>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Auditory scale and pitch-class organization in Shepard-like tones.

**Key.** zatorre2005missing

**Record and citations.** review; zatorre2005missing

**DOI and URL.** DOI: 10.1038/4361093a; URL: <https://doi.org/10.1038/4361093a>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The missing-fundamental problem as a pitch-inference phenomenon.

**Key.** deutsch1986tritone

**Record and citations.** primary; deutsch1986tritone

**DOI and URL.** DOI: 10.2307/40285337; URL: <https://online.ucpress.edu/mp/article-abstract/3/3/275/62718/A-Musical-Paradox>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The tritone paradox and dependence on pitch-class context and listener.

**Key.** deutsch1974octave

**Record and citations.** primary; deutsch1974octave

**DOI and URL.** DOI: 10.1121/1.1919587; URL: <https://doi.org/10.1121/1.1919587>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Dichotic alternating high/low tone construction underlying the octave illusion.

**Key.** shams2000sifi

**Record and citations.** primary; shams2000sifi

**DOI and URL.** DOI: 10.1038/35048669; URL: <https://doi.org/10.1038/35048669>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The one-flash/two-beep sound-induced flash contrast.

**Key.** bruns2019ventriloquist

**Record and citations.** review; bruns2019ventriloquist

**DOI and URL.** DOI: 10.3389/fnint.2019.00051; URL: <https://pmc.ncbi.nlm.nih.gov/articles/PMC6751356/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Spatial audiovisual capture and multisensory integration constraints.

**Key.** vroomen2004temporal

**Record and citations.** primary; vroomen2004temporal

**DOI and URL.** DOI: 10.1037/0096-1523.30.3.513; URL: <https://pubmed.ncbi.nlm.nih.gov/15161383/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Sound timing can alter the apparent temporal structure of a visual event.

**Key.** mcgurk1976speech

**Record and citations.** primary; mcgurk1976speech

**DOI and URL.** DOI: 10.1038/264746a0; URL: <https://doi.org/10.1038/264746a0>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Speech-dependent audiovisual categorical integration, requiring validated fixtures.

**Key.** warren1970continuity

**Record and citations.** primary; warren1970continuity

**DOI and URL.** DOI: 10.1126/science.167.3917.392; URL: <https://doi.org/10.1126/science.167.3917.392>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Auditory continuity/restoration as a future calibrated masker family.

**Key.** brugger1999duckrabbit

**Record and citations.** primary; brugger1999duckrabbit

**DOI and URL.** DOI: 10.2466/pms.1999.89.3.973; URL: <https://pubmed.ncbi.nlm.nih.gov/10665033/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Variation in duck/rabbit ambiguity across figure variants and observers.

**Key.** yildiz2022ponzo

**Record and citations.** review; yildiz2022ponzo

**DOI and URL.** DOI: 10.3758/s13423-021-02007-7; URL: <https://pubmed.ncbi.nlm.nih.gov/34613601/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Competing depth-based and non-depth-based explanations of Ponzo-like illusions.

**Key.** repp1997tritone

**Record and citations.** primary; repp1997tritone

**DOI and URL.** DOI: 10.1068/p260645; URL: <https://pubmed.ncbi.nlm.nih.gov/9488887/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Listener- and context-dependent effects of spectral envelope and pitch-class structure in tritone judgments.

**Key.** hartcherobrien2011temporal

**Record and citations.** primary; hartcherobrien2011temporal

**DOI and URL.** DOI: 10.1037/a0024234; URL: <https://pubmed.ncbi.nlm.nih.gov/21728465/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Audiovisual timing can shift temporal judgments in a purely temporal context without spatial grounding.

**Key.** earle1995zollner

**Record and citations.** primary; earle1995zollner

**DOI and URL.** DOI: 10.1068/p241397; URL: <https://journals.sagepub.com/doi/10.1068/p241397>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Crossing oblique and long-line geometry used to measure orientation interactions in the Zöllner family.

**Key.** zoellner1860pseudoscopy

**Record and citations.** primary; zoellner1860pseudoscopy

**DOI and URL.** DOI: 10.1002/andp.18601860712; URL: <https://onlinelibrary.wiley.com/doi/10.1002/andp.18601860712>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The nineteenth-century primary description of the crossing-line orientation family later known as the Zöllner illusion.

**Key.** riecke2011continuity

**Record and citations.** primary; riecke2011continuity

**DOI and URL.** DOI: 10.1016/j.heares.2011.01.013; URL: <https://doi.org/10.1016/j.heares.2011.01.013>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Interrupted sounds with masking context and the separation of sensory and decisional contributions.

**Key.** wagemans2012gestalt

**Record and citations.** review; wagemans2012gestalt

**DOI and URL.** DOI: 10.1037/a0029333; URL: <https://pubmed.ncbi.nlm.nih.gov/22845751/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Contemporary perceptual-grouping, contour-completion, and figure-ground accounts relevant to Kanizsa-type constructions.

**Key.** weintraub1979ebbinghaus

**Record and citations.** primary; weintraub1979ebbinghaus

**DOI and URL.** DOI: 10.1037/0096-1523.5.2.353; URL: <https://pubmed.ncbi.nlm.nih.gov/528945/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** A classic contextual-size experiment varying surround geometry and comparison conditions in Ebbinghaus-family displays.

**Key.** noppeney2018causal

**Record and citations.** review; noppeney2018causal

**DOI and URL.** DOI: 10.1111/nyas.13615; URL: <https://doi.org/10.1111/nyas.13615>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Causal-inference and temporal-prediction accounts of audiovisual integration and segregation.

**Key.** alhazen1989optics

**Record and citations.** primary; alhazen1989optics

**DOI and URL.** DOI: not\_recorded; URL: <https://www.cca.qc.ca/en/search/details/library/publication/21530166>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The English translation and commentary preserves Ibn al-Haytham's eleventh-century Arabic optics as a historical source on direct vision and geometrical image formation.

**Key.** mozi2023canons

**Record and citations.** review; mozi2023canons

**DOI and URL.** DOI: 10.1007/978-3-031-08797-4\_3; URL: <https://link.springer.com/chapter/10.1007/978-3-031-08797-4_3>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** A modern translation and commentary documents Mohist Canon sections on knowledge, optics, and mechanics, providing a Chinese Warring States-period context for early technical reasoning about vision.

**Key.** ptolemy1996optics

**Record and citations.** primary; ptolemy1996optics

**DOI and URL.** DOI: not\_recorded; URL: <https://sites.dlib.nyu.edu/viewer/books/isaw_aphs000027>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The scholarly translation makes Ptolemy's second-century Optics available as an early work on visual perception and mathematical visual theory.

**Key.** berkeley1709vision

**Record and citations.** primary; berkeley1709vision

**DOI and URL.** DOI: not\_recorded; URL: <https://www.maths.tcd.ie/~dwilkins/Berkeley/Vision/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Berkeley's 1709 essay treats visual distance and space as mediated by learned associations rather than as a simple direct readout of visual geometry.

**Key.** kircher1646light

**Record and citations.** primary; kircher1646light

**DOI and URL.** DOI: not\_recorded; URL: <https://collections.st-andrews.ac.uk/item/ars-magna-lucis-et-umbrae/606862>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The digitized record anchors Kircher's 1646 Ars magna lucis et umbrae as an early-modern work on light, shadow, and optical display.

**Key.** molyneux2020problem

**Record and citations.** review; molyneux2020problem

**DOI and URL.** DOI: not\_recorded; URL: <https://plato.stanford.edu/archives/fall2020/entries/molyneux-problem/>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The historical account documents Molyneux's 1688 question separating tactile learning from visual recognition and its long cross-sensory afterlife.

**Key.** cheselden1728sight

**Record and citations.** primary; cheselden1728sight

**DOI and URL.** DOI: not\_recorded; URL: <https://archive.org/details/jstor-103697>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The digitized Philosophical Transactions record preserves Cheselden's 1728 case report as a historical observation relevant to visual access and the separation of observer evidence from stimulus description.

**Key.** dai2015chinesescience

**Record and citations.** review; dai2015chinesescience

**DOI and URL.** DOI: 10.1007/978-3-662-44257-9\_5; URL: <https://link.springer.com/chapter/10.1007/978-3-662-44257-9_5>

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** A history of Chinese science and technology surveys ancient Chinese physics and records optical phenomena as part of a non-European history of visual science.

**Key.** entry:visual.duck\_rabbit

**Record and citations.** engineering+limitation+gap; brugger1999duckrabbit, gregory1997visual

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The entry instantiates a controllable ambiguous-figure stimulus family. Engineering basis: Parameterized ambiguous silhouette; not a pixel-identical reproduction of a historical plate. Limitation: The generator verifies geometry and luminance, not bistable reports. Missing contract: none

**Key.** entry:visual.simultaneous\_contrast

**Record and citations.** engineering+limitation+gap; gregory1997visual

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The physical center patches are matched while surround luminance differs. Engineering basis: Equal central patches on unequal luminance surrounds. Limitation: Display calibration and observer adaptation are not modeled. Missing contract: none

**Key.** entry:visual.apparent\_motion

**Record and citations.** engineering+limitation+gap; wertheimer1912motion, sekuler1996wertheimer

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The sequence contains controlled successive spatial events. Engineering basis: Alternating rectangular masks at a fixed rational frame rate. Limitation: The artifact establishes temporal succession, not perceived motion. Missing contract: none

**Key.** entry:audio.shepard\_tone

**Record and citations.** engineering+limitation+gap; shepard1984scale

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The audio contains octave-related partials with controlled sweep parameters. Engineering basis: Additive octave-spaced partials with a deterministic envelope. Limitation: Playback transducers and listener pitch judgments are external. Missing contract: none

**Key.** entry:audio.missing\_fundamental

**Record and citations.** engineering+limitation+gap; zatorre2005missing

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The nominal fundamental component is absent from the canonical spectrum. Engineering basis: Harmonic components are synthesized while the nominal fundamental is omitted. Limitation: Pitch completion is an observer-level inference. Missing contract: none

**Key.** entry:audiovisual.sound\_induced\_flash

**Record and citations.** engineering+limitation+gap; shams2000sifi, hirst2020sound

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The declared beep/flash event counts and offsets are physically encoded. Engineering basis: One flash paired with one or two timed beeps on a shared clock. Limitation: The stimulus does not establish a reported flash count. Missing contract: none

**Key.** entry:audiovisual.ventriloquist

**Record and citations.** engineering+limitation+gap; bruns2019ventriloquist, noppeney2018causal

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The audio and visual channels carry a declared spatial discrepancy. Engineering basis: Stereo panning and visual displacement encode a spatial discrepancy. Limitation: Perceived localization depends on room, headphones, display, and observer. Missing contract: none

**Key.** entry:visual.muller\_lyer

**Record and citations.** engineering+limitation+gap; gregory1997visual, howe2005muller

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The two bar lengths are equal in the canonical raster while wing geometry varies. Engineering basis: Equal bars with controlled arrow-wing geometry. Limitation: The chosen normalized geometry is one engineering variant. Missing contract: none

**Key.** entry:visual.poggendorff

**Record and citations.** engineering+limitation+gap; gregory1997visual, morgan1999poggendorff

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The occluder and diagonal continuation are generated from explicit geometry. Engineering basis: A diagonal continuation is separated by a rectangular occluder. Limitation: Alignment judgments and orientation filters are not measured. Missing contract: none

**Key.** entry:visual.ponzo

**Record and citations.** engineering+limitation+gap; fisher1967ponzo, yildiz2022ponzo

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Target bars are physically equal and rails converge toward a vanishing region. Engineering basis: Equal target bars are placed inside converging rails. Limitation: Perspective interpretation is observer- and display-dependent. Missing contract: none

**Key.** entry:visual.kanizsa\_triangle

**Record and citations.** engineering+limitation+gap; kanizsa1976contours, wagemans2012gestalt

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The image contains incomplete inducers with no explicitly drawn triangle edge. Engineering basis: Three incomplete circular inducers are rasterized around a triangular gap. Limitation: Illusory contour completion is not directly measured. Missing contract: none

**Key.** entry:visual.ebbinghaus

**Record and citations.** engineering+limitation+gap; mruczek2015ebbinghaus, weintraub1979ebbinghaus

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Central target geometry is held equal while contextual circle geometry differs. Engineering basis: Equal central targets are surrounded by different context-circle sizes. Limitation: Perceived size depends on viewing scale and context. Missing contract: none

**Key.** entry:visual.zollner

**Record and citations.** engineering+limitation+gap; zoellner1860pseudoscopy, earle1995zollner, gregory1997visual

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The entry instantiates a controlled crossing-line orientation stimulus family. Engineering basis: Vertical long lines crossed by short oblique inducers with explicit normalized spacing and angle. Limitation: The raster verifies line geometry, not orientation judgments or a pixel-identical historical reproduction. Missing contract: none

**Key.** entry:audio.tritone\_paradox

**Record and citations.** engineering+limitation+gap; deutsch1986tritone, repp1997tritone

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The canonical pair has an explicit half-octave frequency relation. Engineering basis: Two octave-complex tones are separated by a half-octave interval. Limitation: Ascending/descending reports vary across listeners and contexts. Missing contract: none

**Key.** entry:audio.octave\_illusion

**Record and citations.** engineering+limitation+gap; deutsch1974octave

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The two channels receive alternating octave-related tones. Engineering basis: Alternating high and low tones are assigned to opposite stereo channels. Limitation: The auditory percept depends on dichotic presentation and listener. Missing contract: none

**Key.** entry:audio.auditory\_continuity

**Record and citations.** engineering+limitation+gap; warren1970continuity, riecke2011continuity

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The canonical audio contains a reproducible interruption interval and masker family. Engineering basis: An interrupted sinusoidal carrier is replaced during a declared gap by a deterministic tone or white-noise masker with typed amplitude. Limitation: The generator reports the physical interruption and masker, not a listener's continuity judgment or sensory-versus-decisional effect. Missing contract: none

**Key.** entry:audiovisual.temporal\_ventriloquism

**Record and citations.** engineering+limitation+gap; vroomen2004temporal, hartcherobrien2011temporal, hirst2020sound, noppeney2018causal

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** Audio and video event timing and declared offset are deterministic and inspectable. Engineering basis: A visual flash and audio click share a clock with explicit offset. Limitation: The generated single-event pair is a simplified engineering stimulus. Missing contract: none

**Key.** entry:audiovisual.mcgurk

**Record and citations.** engineering+limitation+gap; mcgurk1976speech

**DOI and URL.** DOI: not\_applicable; URL: data/evidence\_matrix.json

**Verification.** snapshot\_validated; offline\_snapshot

**Supported claim / engineering / limitation.** The catalog identifies a speech-dependent audiovisual family without claiming implementation. Engineering basis: Requires validated speech audio/video fixtures and licensing records. Limitation: No fixture, consent record, or perceptual validation contract is bundled. Missing contract: A licensed or consented checksummed speech audio/video fixture, synchronization contract, and preregistered perceptual validation protocol are required.

| Audit details | Records |
|---|---:|
| Formalism traceability records | 9 |

: Formal equation-to-code traceability. {#tbl:formalism}

**Label.** eq:typed\_request

**Definition and symbols.** q = (i, θ, s, e) Symbols: i, θ, s, e

**Implementation and tests.** Code: registry.py, schema.py; Tests: test\_generators.py

**Figures and claim level.** Figures: fig:architecture, fig:formalism\_traceability; Level: canonical\_stimulus

**Label.** eq:canonical\_generation

**Definition and symbols.** A = Gᵢ(θ; s) Symbols: A, Gᵢ, θ, s

**Implementation and tests.** Code: registry.py, generators.py; Tests: test\_generators.py, test\_v03\_contracts.py

**Figures and claim level.** Figures: fig:architecture, fig:visual\_panel; Level: canonical\_stimulus

**Label.** eq:canonical\_digest

**Definition and symbols.** c(A) = Serialize_LE,float32(A, shape, clock, units); h_c(A) = H(c(A)) Symbols: c(A), h_c, H

**Implementation and tests.** Code: canonical.py, manifest.py; Tests: test\_v03\_contracts.py

**Figures and claim level.** Figures: fig:architecture, fig:encoding\_verification; Level: physical\_metric

**Label.** eq:encoding\_verification

**Definition and symbols.** F = Eₑ(A), I = D(F), V(F, M) in {verified, failed, unverified} Symbols: F, Eₑ, D, I, V, M

**Implementation and tests.** Code: render.py, inspection.py, manifest.py; Tests: test\_media\_and\_render.py, test\_v03\_contracts.py, test\_final\_integrity.py

**Figures and claim level.** Figures: fig:encoding\_verification; Level: encoded\_media

**Label.** eq:clock\_definition

**Definition and symbols.** N = round(f_s T), t_k = k/f_r, Δ_AV = t_audio − t_video Symbols: N, f_s, T, t_k, f_r, Δ_AV

**Implementation and tests.** Code: parameters.py, artifacts.py; Tests: test\_parameters.py, test\_media\_and\_render.py

**Figures and claim level.** Figures: fig:temporal\_sequence, fig:audiovisual\_timeline; Level: physical\_metric

**Label.** eq:objective\_statistics

**Definition and symbols.** μ_Y, σ_Y, RMS_X = M(A; units, tolerance, version) Symbols: μ_Y, σ_Y, RMS_X, M

**Implementation and tests.** Code: metrics.py, publication.py; Tests: test\_v04\_scholarly.py

**Figures and claim level.** Figures: fig:metrics\_dashboard, fig:audio\_signals; Level: physical\_metric

**Label.** eq:temporal\_spectral\_metrics

**Definition and symbols.** D_k = mean  given Y_(k+1) − Y_k given ; centroid(X) = Σ fM_X(f)/max(ΣM_X(f), 1e-12); M_X = channel-mean  given rFFT(X) given  Symbols: D_k, M_X, f

**Implementation and tests.** Code: metrics.py, artifacts.py; Tests: test\_v04\_scholarly.py

**Figures and claim level.** Figures: fig:temporal\_sequence, fig:metrics\_dashboard; Level: physical\_metric

**Label.** eq:observer\_estimand

**Definition and symbols.** ψ = E[Y conditional on condition and protocol] Symbols: ψ, Y, condition, protocol

**Implementation and tests.** Code: observer\_analysis.py, observer.py; Tests: test\_v04\_scholarly.py

**Figures and claim level.** Figures: fig:synthetic\_psychophysics, fig:observer\_protocol; Level: observer\_hypothesis

**Label.** eq:synthetic\_observer

**Definition and symbols.** p_M(c given A_r,A_c) = σ(clip((w·φ(A_c) − w·φ(A_r))/τ, −60, 60)) Symbols: p_M, c, A_r, A_c, w, φ, τ, clip

**Implementation and tests.** Code: synthetic\_psychophysics.py, metrics.py; Tests: test\_synthetic\_psychophysics.py

**Figures and claim level.** Figures: fig:synthetic\_psychophysics; Level: synthetic\_model\_output

| Audit details | Records |
|---|---:|
| Claim lineage records | 25 |

: Claim ledger separating code-derived facts, scholarship, engineering departures, limitations, scope, and observer hypotheses. {#tbl:claim_ledger}

**Claim ID.** catalog:count

**Claim and level.** The catalog contains 18 entries. Level: canonical_stimulus

**Basis.** derived_from_code

**Lineage and limitation.** Lineage: taxonomy\_entries() Limitation: Catalog membership is not a completeness claim about all known illusions. Manuscript: `docs/manuscript/09_appendix_catalog.md`

**Claim ID.** evidence:source\_count

**Claim and level.** The checked-in evidence matrix contains 36 source records. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: data/evidence\_matrix.json::sources Limitation: The offline snapshot does not imply that every URL is currently reachable or that a source supports more than its exact record. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** scope:no\_participant\_data

**Claim and level.** No participant data are bundled with the package. Level: observer_hypothesis

**Basis.** derived_from_code

**Lineage and limitation.** Lineage: experiments/observer\_protocol.md; output/data/synthetic\_psychophysics.json Limitation: Future observer studies require preregistration, consent, calibrated presentation, and separate data governance. Manuscript: `docs/manuscript/07_publication_audit.md`

**Claim ID.** synthetic:diagnostic\_boundary

**Claim and level.** The synthetic observer is a deterministic model-output diagnostic, not human psychophysics. Level: synthetic_model_output

**Basis.** synthetic_model_output

**Lineage and limitation.** Lineage: src/duckrabbit/synthetic\_psychophysics.py; output/data/synthetic\_psychophysics.json Limitation: The hand-specified model has no training data and has not been calibrated against observers. Manuscript: `docs/manuscript/02_methodology.md`

**Claim ID.** cover:editorial\_boundary

**Claim and level.** The cover is a publication illustration, not an experimental stimulus or observer result. Level: publication_illustration

**Basis.** publication_illustration

**Lineage and limitation.** Lineage: output/reports/cover\_visualization.json Limitation: The editorial asset is not part of the deterministic scientific stimulus registry. Manuscript: `docs/manuscript/07_publication_audit.md`

**Claim ID.** evidence:visual.duck\_rabbit

**Claim and level.** The entry instantiates a controllable ambiguous-figure stimulus family. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=brugger1999duckrabbit; gregory1997visual; data/evidence\_matrix.json; engineering=Parameterized ambiguous silhouette; not a pixel-identical reproduction of a historical plate.; limitation=The generator verifies geometry and luminance, not bistable reports.; missing\_contract=none Limitation: The generator verifies geometry and luminance, not bistable reports. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:visual.simultaneous\_contrast

**Claim and level.** The physical center patches are matched while surround luminance differs. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=gregory1997visual; data/evidence\_matrix.json; engineering=Equal central patches on unequal luminance surrounds.; limitation=Display calibration and observer adaptation are not modeled.; missing\_contract=none Limitation: Display calibration and observer adaptation are not modeled. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:visual.apparent\_motion

**Claim and level.** The sequence contains controlled successive spatial events. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=wertheimer1912motion; sekuler1996wertheimer; data/evidence\_matrix.json; engineering=Alternating rectangular masks at a fixed rational frame rate.; limitation=The artifact establishes temporal succession, not perceived motion.; missing\_contract=none Limitation: The artifact establishes temporal succession, not perceived motion. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:audio.shepard\_tone

**Claim and level.** The audio contains octave-related partials with controlled sweep parameters. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=shepard1984scale; data/evidence\_matrix.json; engineering=Additive octave-spaced partials with a deterministic envelope.; limitation=Playback transducers and listener pitch judgments are external.; missing\_contract=none Limitation: Playback transducers and listener pitch judgments are external. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:audio.missing\_fundamental

**Claim and level.** The nominal fundamental component is absent from the canonical spectrum. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=zatorre2005missing; data/evidence\_matrix.json; engineering=Harmonic components are synthesized while the nominal fundamental is omitted.; limitation=Pitch completion is an observer-level inference.; missing\_contract=none Limitation: Pitch completion is an observer-level inference. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:audiovisual.sound\_induced\_flash

**Claim and level.** The declared beep/flash event counts and offsets are physically encoded. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=shams2000sifi; hirst2020sound; data/evidence\_matrix.json; engineering=One flash paired with one or two timed beeps on a shared clock.; limitation=The stimulus does not establish a reported flash count.; missing\_contract=none Limitation: The stimulus does not establish a reported flash count. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:audiovisual.ventriloquist

**Claim and level.** The audio and visual channels carry a declared spatial discrepancy. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=bruns2019ventriloquist; noppeney2018causal; data/evidence\_matrix.json; engineering=Stereo panning and visual displacement encode a spatial discrepancy.; limitation=Perceived localization depends on room, headphones, display, and observer.; missing\_contract=none Limitation: Perceived localization depends on room, headphones, display, and observer. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:visual.muller\_lyer

**Claim and level.** The two bar lengths are equal in the canonical raster while wing geometry varies. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=gregory1997visual; howe2005muller; data/evidence\_matrix.json; engineering=Equal bars with controlled arrow-wing geometry.; limitation=The chosen normalized geometry is one engineering variant.; missing\_contract=none Limitation: The chosen normalized geometry is one engineering variant. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:visual.poggendorff

**Claim and level.** The occluder and diagonal continuation are generated from explicit geometry. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=gregory1997visual; morgan1999poggendorff; data/evidence\_matrix.json; engineering=A diagonal continuation is separated by a rectangular occluder.; limitation=Alignment judgments and orientation filters are not measured.; missing\_contract=none Limitation: Alignment judgments and orientation filters are not measured. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:visual.ponzo

**Claim and level.** Target bars are physically equal and rails converge toward a vanishing region. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=fisher1967ponzo; yildiz2022ponzo; data/evidence\_matrix.json; engineering=Equal target bars are placed inside converging rails.; limitation=Perspective interpretation is observer- and display-dependent.; missing\_contract=none Limitation: Perspective interpretation is observer- and display-dependent. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:visual.kanizsa\_triangle

**Claim and level.** The image contains incomplete inducers with no explicitly drawn triangle edge. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=kanizsa1976contours; wagemans2012gestalt; data/evidence\_matrix.json; engineering=Three incomplete circular inducers are rasterized around a triangular gap.; limitation=Illusory contour completion is not directly measured.; missing\_contract=none Limitation: Illusory contour completion is not directly measured. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:visual.ebbinghaus

**Claim and level.** Central target geometry is held equal while contextual circle geometry differs. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=mruczek2015ebbinghaus; weintraub1979ebbinghaus; data/evidence\_matrix.json; engineering=Equal central targets are surrounded by different context-circle sizes.; limitation=Perceived size depends on viewing scale and context.; missing\_contract=none Limitation: Perceived size depends on viewing scale and context. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:visual.zollner

**Claim and level.** The entry instantiates a controlled crossing-line orientation stimulus family. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=zoellner1860pseudoscopy; earle1995zollner; gregory1997visual; data/evidence\_matrix.json; engineering=Vertical long lines crossed by short oblique inducers with explicit normalized spacing and angle.; limitation=The raster verifies line geometry, not orientation judgments or a pixel-identical historical reproduction.; missing\_contract=none Limitation: The raster verifies line geometry, not orientation judgments or a pixel-identical historical reproduction. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:audio.tritone\_paradox

**Claim and level.** The canonical pair has an explicit half-octave frequency relation. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=deutsch1986tritone; repp1997tritone; data/evidence\_matrix.json; engineering=Two octave-complex tones are separated by a half-octave interval.; limitation=Ascending/descending reports vary across listeners and contexts.; missing\_contract=none Limitation: Ascending/descending reports vary across listeners and contexts. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:audio.octave\_illusion

**Claim and level.** The two channels receive alternating octave-related tones. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=deutsch1974octave; data/evidence\_matrix.json; engineering=Alternating high and low tones are assigned to opposite stereo channels.; limitation=The auditory percept depends on dichotic presentation and listener.; missing\_contract=none Limitation: The auditory percept depends on dichotic presentation and listener. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:audio.auditory\_continuity

**Claim and level.** The canonical audio contains a reproducible interruption interval and masker family. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=warren1970continuity; riecke2011continuity; data/evidence\_matrix.json; engineering=An interrupted sinusoidal carrier is replaced during a declared gap by a deterministic tone or white-noise masker with typed amplitude.; limitation=The generator reports the physical interruption and masker, not a listener's continuity judgment or sensory-versus-decisional effect.; missing\_contract=none Limitation: The generator reports the physical interruption and masker, not a listener's continuity judgment or sensory-versus-decisional effect. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:audiovisual.temporal\_ventriloquism

**Claim and level.** Audio and video event timing and declared offset are deterministic and inspectable. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=vroomen2004temporal; hartcherobrien2011temporal; hirst2020sound; noppeney2018causal; data/evidence\_matrix.json; engineering=A visual flash and audio click share a clock with explicit offset.; limitation=The generated single-event pair is a simplified engineering stimulus.; missing\_contract=none Limitation: The generated single-event pair is a simplified engineering stimulus. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** evidence:audiovisual.mcgurk

**Claim and level.** The catalog identifies a speech-dependent audiovisual family without claiming implementation. Level: source_supported

**Basis.** checked_in_scholarship

**Lineage and limitation.** Lineage: sources=mcgurk1976speech; data/evidence\_matrix.json; engineering=Requires validated speech audio/video fixtures and licensing records.; limitation=No fixture, consent record, or perceptual validation contract is bundled.; missing\_contract=A licensed or consented checksummed speech audio/video fixture, synchronization contract, and preregistered perceptual validation protocol are required. Limitation: No fixture, consent record, or perceptual validation contract is bundled. Manuscript: `docs/manuscript/06_scope_and_related_work.md`

**Claim ID.** publication:figure\_count

**Claim and level.** The publication atlas contains 16 registered scientific figures. Level: physical_metric

**Basis.** derived_from_code

**Lineage and limitation.** Lineage: publication\_caption\_specs() Limitation: The count is a package-state fact, not evidence of empirical validity. Manuscript: `docs/manuscript/07_publication_audit.md`

**Claim ID.** publication:table\_count

**Claim and level.** The publication appendix contains the generated table set defined by the publication table payload registry. Level: physical_metric

**Basis.** derived_from_code

**Lineage and limitation.** Lineage: publication\_table\_payloads() Limitation: Generated tables summarize package state and do not replace source or observer evidence. Manuscript: `docs/manuscript/07_publication_audit.md`

The source-tiered evidence table [@tbl:evidence_audit], caption audit
[@tbl:caption_audit], formalism registry [@tbl:formalism], and claim ledger
[@tbl:claim_ledger] are generated sidecars. They provide a publication appendix
without duplicating mutable counts or silently converting literature statements
into package results. Each index table is followed by its complete audit records.

Strict auditing compares scientific panels and data with fresh derivations from the trusted
current code. Renderer, font and dependency identities bound exact raster replay;
tables and hydrated prose are separately compared with their current definitions.
This detects coordinated data/hash substitutions but does not authenticate authorship
or establish empirical scientific validity. Human page inspection remains separate.

The cover validator checks its real source asset, dimensions, PNG/WebP/thumbnail
roles and transforms. Its historical prompt/model/candidate history is reported
and unverified rather than inferred from the pixels. Arbitrary supplied images
receive no such history. Neither scientific nor editorial output supplies an
observer result or replaces display calibration or behavioral data.

Formalism checks resolve contained package/test paths, manuscript labels and
figure links; file existence is traceability, not proof of mathematical equivalence.
The checked-in evidence matrix contains 36 source records.
A separate network audit reports resolver reachability and DOI metadata outcomes
for that registry. Bibliographic identity, full-text support, and observer
validity remain distinct evidence obligations.
