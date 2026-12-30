"""Stable variables used by the DuckRabbit manuscript and reports."""

from __future__ import annotations

from decimal import Decimal
import json
import re
from pathlib import Path
from collections.abc import Mapping

from .version import __version__
from .evidence import load_evidence_matrix
from .generators import default_parameters, default_registry
from .io import atomic_write_text
from .metrics import SPECTRAL_WEIGHT_FLOOR, measure_artifact
from .observer_analysis import default_study_design
from .publication import publication_table_payloads
from .publication import publication_caption_specs
from .publication_specs import caption_variable_name
from .taxonomy import ImplementationStatus, taxonomy_entries



def _audit_record_blocks(headers: list[str], body: str) -> str:
    """Give each table field full width without changing its display text."""
    records = []
    # The publication table writer flattens newlines and literal cell pipes.
    for row in body.splitlines():
        cells = row.removeprefix("| ").removesuffix(" |").split(" | ")
        fields = zip(headers, cells, strict=True)
        records.append("\n\n".join(f"**{header}.** {cell}" for header, cell in fields))
    return "\n\n".join(records)


def _reader_parameters(question: str, pin: Path | None) -> dict[str, object]:
    """Separate design choices, implementation details and dates from observed results."""
    levels = set()
    for estimand in default_study_design().estimands:
        level = re.fullmatch(r"(\d+(?:\.\d+)?)% confidence interval", estimand.uncertainty)
        if not level or not 0 < float(level[1]) < 100:
            raise ValueError(f"unsupported planned interval for {estimand.name}")
        levels.add(float(level[1]))
    if len(levels) != 1:
        raise ValueError("the observer design needs one common planned interval")
    dates = re.findall(r"\b(\d{4}) question\b", question)
    if len(dates) != 1:
        raise ValueError("expected one original question year in molyneux2020problem")
    exponent = Decimal(str(SPECTRAL_WEIGHT_FLOOR)).adjusted()
    if SPECTRAL_WEIGHT_FLOOR != 10.0 ** exponent:
        raise ValueError("the spectral equation requires a power-of-ten denominator floor")
    values: dict[str, object] = {
        "PLANNED_OBSERVER_CONFIDENCE_PERCENT": levels.pop(),
        "SPECTRAL_CENTROID_DENOMINATOR_FLOOR": SPECTRAL_WEIGHT_FLOOR,
        "SPECTRAL_CENTROID_FLOOR_EXPONENT": exponent,
        "MOLYNEUX_ORIGINAL_QUESTION_YEAR": int(dates[0]),
    }
    if pin is not None:
        # Store the literal as well. A version like 3.10 loses a digit as a number.
        selected = pin.read_text(encoding="utf-8").strip()
        if not re.fullmatch(r"\d+\.\d+", selected):
            raise ValueError("expected major.minor in .python-version")
        values["PROFILING_PYTHON_VERSION"] = selected
        values["PROFILING_PYTHON_NUMERIC_TOKEN"] = float(selected)
    return values


def generate_variables(*, project_root: Path | None = None) -> dict[str, object]:
    """Build manuscript values from the live registry, not prose constants."""
    entries = taxonomy_entries()
    implemented = [spec.illusion_id for spec in default_registry.list()]
    modality_labels = sorted({modality.value.replace("_", "-") for entry in entries for modality in entry.modalities})
    sources, evidence = load_evidence_matrix()
    default_metrics = measure_artifact(default_registry.generate("visual.duck_rabbit", default_parameters("visual.duck_rabbit")))
    unique_values = default_metrics.record("unique_values").value
    mean_luminance = default_metrics.record("mean_luminance").value
    if not isinstance(unique_values, int) or not isinstance(mean_luminance, float):
        raise TypeError("default metric values do not satisfy the manuscript variable contract")
    status_counts = default_registry.status_counts()
    table_payloads = publication_table_payloads()
    variables: dict[str, object] = {
        "PACKAGE_VERSION": __version__,
        "CATALOG_ENTRIES": len(entries),
        "IMPLEMENTED_GENERATORS": len(implemented),
        "IMPLEMENTED_IDS": ", ".join(implemented),
        "MODALITIES": ", ".join(modality_labels),
        "STATUS_LABELS": "implemented, planned, input_required",
        "IMPLEMENTED_COUNT": status_counts[ImplementationStatus.IMPLEMENTED],
        "PLANNED_COUNT": status_counts[ImplementationStatus.PLANNED],
        "INPUT_REQUIRED_COUNT": status_counts[ImplementationStatus.INPUT_REQUIRED],
        "EVIDENCE_RECORDS": len(evidence),
        "SCHOLARLY_SOURCES": len(sources),
        "CLAIM_LEVELS": "canonical_stimulus, physical_metric, encoded_media, source_supported, observer_hypothesis, synthetic_model_output, validated_observer_effect, publication_illustration",
        "DEFAULT_IMAGE_UNIQUE_LEVELS": unique_values,
        "DEFAULT_IMAGE_MEAN_LUMINANCE": f"{mean_luminance:.4f}",
        "PUBLICATION_FIGURES": len(publication_caption_specs()),
        "PUBLICATION_TABLES": len(table_payloads),
        "SCHOLARSHIP_AUDIT_COVERAGE": f"{len(evidence)}/{len(entries)} catalog entries",
        "OBSERVER_DATA_STATUS": "No participant data are bundled; synthetic model output is explicitly nonhuman.",
        "SYNTHETIC_PSYCHOPHYSICS_STATUS": "hand-specified deterministic feature observer; no training data; human_data=false",
        "SYNTHETIC_MODEL_ID": "duckrabbit.synthetic.feature_observer",
        "CATALOG_TABLE_ROWS": table_payloads["catalog_table"]["body"],
        "PARAMETER_TABLE_ROWS": table_payloads["parameter_domains_table"]["body"],
        "ENCODING_TABLE_ROWS": table_payloads["encoding_profiles_table"]["body"],
        "METRIC_TABLE_ROWS": table_payloads["metrics_table"]["body"],
        "OBSERVER_TABLE_ROWS": table_payloads["observer_estimands_table"]["body"],
        "VERIFICATION_TABLE_ROWS": table_payloads["verification_failure_modes_table"]["body"],
        "CAPTION_AUDIT_TABLE_ROWS": table_payloads["caption_audit_table"]["body"],
        "EVIDENCE_AUDIT_TABLE_ROWS": table_payloads["evidence_source_audit_table"]["body"],
        "FORMALISM_TABLE_ROWS": table_payloads["formalism_traceability_table"]["body"],
        "CLAIM_LEDGER_TABLE_ROWS": table_payloads["claim_ledger_table"]["body"],
    }
    # An installed wheel has no checkout pin. Native production and audit
    # supply the selected checkout and require a valid pin there.
    if project_root is None and Path(__file__).resolve().parent.parent.name == "src":
        project_root = Path(__file__).resolve().parents[2]
    pin = project_root / ".python-version" if project_root is not None else None
    variables.update(_reader_parameters(sources["molyneux2020problem"].supports, pin))
    for stem, prefix in (
        ("caption_audit_table", "CAPTION_AUDIT"),
        ("evidence_source_audit_table", "EVIDENCE_AUDIT"),
        ("formalism_traceability_table", "FORMALISM"),
        ("claim_ledger_table", "CLAIM_LEDGER"),
    ):
        table = table_payloads[stem]
        variables[f"{prefix}_RECORD_COUNT"] = len(table["records"])
        blocks = _audit_record_blocks(table["headers"], table["body"])
        if stem == "caption_audit_table":
            # Give this long evidence identifier the renderer's inline-code wrapping.
            blocks = blocks.replace(
                r", formalism:eq:temporal\_spectral\_metrics",
                ", `formalism:eq:temporal_spectral_metrics`",
            )
        variables[f"{prefix}_RECORD_BLOCKS"] = blocks
    for spec in publication_caption_specs():
        variables[caption_variable_name(spec.stem, "caption")] = spec.rendered_caption
        variables[caption_variable_name(spec.stem, "alt")] = spec.alt_text
    return variables


def save_variables(variables: Mapping[str, object], path: Path) -> Path:
    """Write a stable JSON variable mapping."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return atomic_write_text(path, json.dumps(variables, indent=2, sort_keys=True) + "\n")


def hydrate_manuscript_files(variables: Mapping[str, object], project_root: Path, *, output_dir: Path | None = None) -> Path:
    """Hydrate manuscript files when the sibling template extras are absent."""
    expected = _hydrated_manuscript(variables, project_root)
    output_dir = Path(output_dir) if output_dir is not None else project_root / "output" / "manuscript"
    output_dir.mkdir(parents=True, exist_ok=True)
    excluded = {"AGENTS.md", "MANUSCRIPT_STATUS.md", "README.md", "SYNTAX.md"}
    for stale in output_dir.glob("*.md"):
        if stale.name not in excluded:
            stale.unlink()
    for stale in output_dir.glob("*.bib"):
        stale.unlink()
    for name, content in expected.items():
        atomic_write_text(output_dir / name, content)
    return output_dir


def _hydrated_manuscript(variables: Mapping[str, object], project_root: Path) -> dict[str, str]:
    source_dir = project_root / "docs" / "manuscript"
    if not source_dir.is_dir():
        source_dir = project_root / "manuscript"
    if not source_dir.is_dir():
        raise ValueError("manuscript source directory is missing")
    excluded = {"AGENTS.md", "MANUSCRIPT_STATUS.md", "README.md", "SYNTAX.md"}
    token_pattern = re.compile(r"\{\{([A-Z][A-Z0-9_]*)\}\}")
    replacements = {key: str(value) for key, value in variables.items()}
    result = {}
    for source in sorted(source_dir.iterdir()):
        if source.name in excluded or source.suffix not in {".md", ".bib"} and source.name != "config.yaml":
            continue
        text = source.read_text(encoding="utf-8")
        hydrated = token_pattern.sub(lambda match: replacements.get(match.group(1), match.group(0)), text)
        unresolved = token_pattern.findall(hydrated)
        if unresolved:
            raise ValueError(f"unresolved manuscript variables in {source.name}: {sorted(set(unresolved))}")
        result[source.name] = hydrated
    if not result:
        raise ValueError("manuscript source is empty")
    return result


def validate_manuscript_delivery(project_root: Path, output_root: Path) -> None:
    """Compare delivered Markdown and auxiliaries with current source/variables."""
    variables = generate_variables(project_root=project_root)
    try:
        saved = json.loads((output_root / "data" / "manuscript_variables.json").read_text())
        agrees = json.dumps(saved, sort_keys=True, allow_nan=False) == json.dumps(variables, sort_keys=True, allow_nan=False)
    except RecursionError as exc:
        raise ValueError("delivered manuscript variables exceed supported JSON nesting") from exc
    if not agrees:
        raise ValueError("delivered manuscript variables disagree with current source")
    expected = _hydrated_manuscript(variables, project_root)
    manuscript = output_root / "manuscript"
    excluded = {"AGENTS.md", "MANUSCRIPT_STATUS.md", "README.md", "SYNTAX.md"}
    delivered = {path.name for path in manuscript.iterdir()
                 if path.name not in excluded and (path.suffix in {".md", ".bib"} or path.name == "config.yaml")}
    if delivered != set(expected):
        raise ValueError("delivered manuscript file set disagrees with current source")
    for name, content in expected.items():
        if (manuscript / name).read_text(encoding="utf-8") != content:
            raise ValueError(f"delivered manuscript is stale or altered: {name}")
