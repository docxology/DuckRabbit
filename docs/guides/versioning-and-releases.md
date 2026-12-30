# Versioning and releases

DuckRabbit uses `YYYY.MM.DD` for development builds and optional `.N` for
another revision on the same date. Cite a development build by version
and Git commit. Mark its changelog heading `(planned)` and leave the
software release date and DOI unset until publication.

Keep `pyproject.toml`, the editable package in `uv.lock`, `__version__`,
`CITATION.cff`, both CodeMeta version fields, `.zenodo.json` and
[the manuscript](../manuscript/config.yaml) aligned. Regenerate the
[publication bundle](../publication.md) from source and compare its
deterministic files before following the [release checklist](../public-release-checklist.md).

The [0.5.0 archive](https://doi.org/10.5281/zenodo.21419694) has its own
version DOI. The [concept DOI](https://doi.org/10.5281/zenodo.21419693)
identifies the series. Preserve historical QA records and published tags.
The [0.6.0 notes](../releases/v0.6.0.md) describe an earlier unreleased candidate.
