"""Contracts for fallback manuscript hydration when template extras are absent."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urlsplit

import pytest

from duckrabbit.manuscript_variables import generate_variables, hydrate_manuscript_files, save_variables


ROOT = Path(__file__).resolve().parents[1]


def test_hydrate_manuscript_files_substitutes_copies_and_cleans(tmp_path: Path):
    source_dir = tmp_path / "docs" / "manuscript"
    source_dir.mkdir(parents=True)
    (source_dir / "chapter.md").write_text("Version {{PACKAGE_VERSION}}.\n", encoding="utf-8")
    (source_dir / "AGENTS.md").write_text("agent guidance stays out of output\n", encoding="utf-8")
    (source_dir / "config.yaml").write_text("cover_height_fraction: 0.58\n", encoding="utf-8")
    (source_dir / "references.bib").write_text("@misc{key2020, title = {A}}\n", encoding="utf-8")
    output_dir = tmp_path / "output" / "manuscript"
    output_dir.mkdir(parents=True)
    (output_dir / "stale.md").write_text("stale\n", encoding="utf-8")
    (output_dir / "stale.bib").write_text("stale\n", encoding="utf-8")
    (output_dir / "README.md").write_text("retained output guide\n", encoding="utf-8")
    (output_dir / "AGENTS.md").write_text("retained output instructions\n", encoding="utf-8")

    result = hydrate_manuscript_files({"PACKAGE_VERSION": "candidate"}, tmp_path)

    assert result == output_dir
    assert (output_dir / "chapter.md").read_text(encoding="utf-8") == "Version candidate.\n"
    assert (output_dir / "AGENTS.md").read_text(encoding="utf-8") == "retained output instructions\n"
    assert (output_dir / "README.md").read_text(encoding="utf-8") == "retained output guide\n"
    assert (output_dir / "config.yaml").read_text(encoding="utf-8") == "cover_height_fraction: 0.58\n"
    assert (output_dir / "references.bib").is_file()
    assert not (output_dir / "stale.md").exists()
    assert not (output_dir / "stale.bib").exists()


def test_retained_preamble_matches_authored_preamble():
    # This preamble has no variables. Inspect the tracked copy directly, before
    # any test that hydrates a separate bundle can conceal a stale link.
    source = ROOT / "docs" / "manuscript" / "preamble.md"
    retained = ROOT / "output" / "manuscript" / "preamble.md"
    assert retained.read_bytes() == source.read_bytes()


def test_publication_guide_link_survives_hydration_to_a_nested_bundle(tmp_path: Path):
    source = ROOT / "docs" / "manuscript" / "preamble.md"
    delivery = hydrate_manuscript_files(
        generate_variables(), ROOT, output_dir=tmp_path / "output" / "review" / "manuscript"
    )
    guide = (ROOT / "docs" / "publication.md").read_text(encoding="utf-8")
    headings = {heading.lower().replace(" ", "-") for heading in re.findall(r"^## (.+)$", guide, re.M)}
    for preamble in (source, delivery / source.name):
        link = re.search(r"\[publication guide\]\(([^)]+)\)", preamble.read_text(encoding="utf-8"))
        assert link is not None
        target = urlsplit(link[1])
        assert (target.scheme, target.netloc) == ("https", "github.com")
        assert target.path == "/docxology/DuckRabbit/blob/main/docs/publication.md"
        assert target.fragment == "render-with-the-pinned-template"
        assert target.fragment in headings


def test_hydrate_manuscript_files_falls_back_to_legacy_manuscript_dir(tmp_path: Path):
    legacy = tmp_path / "manuscript"
    legacy.mkdir()
    (legacy / "only.md").write_text("count {{CATALOG_ENTRIES}}\n", encoding="utf-8")

    result = hydrate_manuscript_files({"CATALOG_ENTRIES": 7}, tmp_path)

    assert (result / "only.md").read_text(encoding="utf-8") == "count 7\n"


def test_save_variables_writes_sorted_json_with_trailing_newline(tmp_path: Path):
    variables = generate_variables()
    path = save_variables(variables, tmp_path / "nested" / "manuscript_variables.json")
    payload = json.loads(path.read_text(encoding="utf-8"))
    assert payload == variables
    text = path.read_text(encoding="utf-8")
    assert text.endswith("}\n")
    serialized_keys = [line.strip().removesuffix('": {').lstrip('"') for line in text.splitlines() if line.strip().startswith('"')]
    assert serialized_keys == sorted(serialized_keys)


def test_every_manuscript_template_token_is_a_generated_variable():
    variables = generate_variables()
    token_pattern = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")
    # The hydrator excludes these documentation files; SYNTAX.md documents
    # the token syntax itself, so its literal {{TOKEN}} is not a real use.
    excluded = {"AGENTS.md", "README.md", "SYNTAX.md"}
    used = {
        match
        for manuscript_file in (ROOT / "docs" / "manuscript").glob("*.md")
        if manuscript_file.name not in excluded
        for match in token_pattern.findall(manuscript_file.read_text(encoding="utf-8"))
    }
    missing = used - set(variables)
    assert not missing, f"manuscript tokens without a generated variable: {sorted(missing)}"


def test_unresolved_delivery_token_fails_before_overwriting_existing_manuscript(tmp_path: Path):
    source = tmp_path / "docs" / "manuscript"
    source.mkdir(parents=True)
    (source / "chapter.md").write_text("Count {{UNKNOWN_TOKEN}}\n")
    destination = tmp_path / "output" / "manuscript"
    destination.mkdir(parents=True)
    (destination / "chapter.md").write_text("preserved previous output\n")
    with pytest.raises(ValueError, match="unresolved manuscript"):
        hydrate_manuscript_files({}, tmp_path)
    assert (destination / "chapter.md").read_text() == "preserved previous output\n"


def test_manuscript_parameter_sources():
    from duckrabbit.metrics import SPECTRAL_WEIGHT_FLOOR

    values = generate_variables(project_root=ROOT)
    plan = json.loads((ROOT / "data/observer_analysis_plan.json").read_text(encoding="utf-8"))
    assert plan["observer_data_status"] == "none_bundled"
    percent = values["PLANNED_OBSERVER_CONFIDENCE_PERCENT"]
    assert {row["uncertainty"] for row in plan["estimands"]} == {f"{percent:g}% confidence interval"}
    sources = json.loads((ROOT / "data/evidence_matrix.json").read_text(encoding="utf-8"))["sources"]
    record, = [row for row in sources if row["key"] == "molyneux2020problem"]
    year = values["MOLYNEUX_ORIGINAL_QUESTION_YEAR"]
    assert f"{year} question" in record["supports"] and year != record["year"]
    assert values["SPECTRAL_CENTROID_DENOMINATOR_FLOOR"] == SPECTRAL_WEIGHT_FLOOR
    assert 10.0 ** values["SPECTRAL_CENTROID_FLOOR_EXPONENT"] == SPECTRAL_WEIGHT_FLOOR
    pin = (ROOT / ".python-version").read_text(encoding="utf-8").strip()
    assert values["PROFILING_PYTHON_VERSION"] == pin
    assert values["PROFILING_PYTHON_NUMERIC_TOKEN"] == float(pin)


def test_project_version_pin_preserves_trailing_zero_and_rejects_bad_format(tmp_path: Path):
    pin = tmp_path / ".python-version"
    pin.write_text("3.10\n", encoding="utf-8")
    assert generate_variables(project_root=tmp_path)["PROFILING_PYTHON_VERSION"] == "3.10"
    pin.write_text("python3\n", encoding="utf-8")
    with pytest.raises(ValueError, match="major.minor"):
        generate_variables(project_root=tmp_path)


def test_manuscript_rejects_an_ambiguous_historical_date():
    from duckrabbit.manuscript_variables import _reader_parameters

    with pytest.raises(ValueError, match="original question year"):
        _reader_parameters("Two dates, 1688 question and 1690 question", None)


@pytest.mark.parametrize("field", [
    "PLANNED_OBSERVER_CONFIDENCE_PERCENT", "SPECTRAL_CENTROID_FLOOR_EXPONENT",
    "MOLYNEUX_ORIGINAL_QUESTION_YEAR", "PROFILING_PYTHON_NUMERIC_TOKEN",
])
def test_manuscript_delivery_rejects_altered_parameters(tmp_path: Path, field: str):
    from duckrabbit.manuscript_variables import validate_manuscript_delivery

    values = generate_variables(project_root=ROOT)
    path = tmp_path / "data/manuscript_variables.json"
    save_variables(values, path)
    hydrate_manuscript_files(values, ROOT, output_dir=tmp_path / "manuscript")
    validate_manuscript_delivery(ROOT, tmp_path)
    save_variables({**values, field: values[field] + 1}, path)
    with pytest.raises(ValueError, match="variables disagree"):
        validate_manuscript_delivery(ROOT, tmp_path)
