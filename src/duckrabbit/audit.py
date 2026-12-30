"""Independent verifier for the package, evidence graph, and publication boundary."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
import hashlib
import sys
from pathlib import Path
from typing import TypeVar

from .canonical import canonical_digest
from .errors import DuckRabbitError
from .evidence import load_evidence_matrix
from .formalism import validate_formalism_registry
from .generators import default_parameters, default_registry
from .metrics import measure_artifact
from .publication import validate_figure_registry
from .cover import validate_cover_manifest
from .metadata import validate_project_metadata
from .publication import (
    publication_caption_specs, validate_publication_tables,
    validate_publication_visual_qa, validate_publication_report, validate_publication_derivation,
)
from .publication_specs import PUBLICATION_FIGURE_LABELS
from .schema import parameter_schema
from .taxonomy import ImplementationStatus, validate_taxonomy_catalog
from .version import __version__


@dataclass(frozen=True)
class AuditIssue:
    """One verifier finding with a stable machine-readable surface."""

    code: str
    severity: str
    surface: str
    message: str

    def __post_init__(self) -> None:
        if not self.code or self.severity not in {"error", "warning"} or not self.surface or not self.message:
            raise ValueError("audit issue requires code, severity, surface, and message")

    def to_dict(self) -> dict[str, str]:
        return {"code": self.code, "severity": self.severity, "surface": self.surface, "message": self.message}


@dataclass(frozen=True)
class AuditReport:
    """Immutable result of an end-to-end DuckRabbit consistency audit."""

    schema_version: str
    status: str
    checks: tuple[str, ...]
    issues: tuple[AuditIssue, ...]
    generated_artifacts: int

    source_binding: tuple[tuple[str, str], ...] = ()
    def __post_init__(self) -> None:
        if self.schema_version != "duckrabbit/audit/v1" or self.status not in {"passed", "failed"}:
            raise ValueError("unsupported audit report contract")
        if type(self.generated_artifacts) is not int or self.generated_artifacts < 0:
            raise ValueError("generated_artifacts must be a non-negative integer")

    @property
    def errors(self) -> tuple[AuditIssue, ...]:
        return tuple(issue for issue in self.issues if issue.severity == "error")

    def to_dict(self) -> dict[str, object]:
        return {
            "schema_version": self.schema_version,
            "status": self.status,
            "checks": list(self.checks),
            "issue_count": len(self.issues),
            "error_count": len(self.errors),
            "warning_count": len(self.issues) - len(self.errors),
            "generated_artifacts": self.generated_artifacts,
            "issues": [issue.to_dict() for issue in self.issues],
            "source_binding": dict(self.source_binding),
        }


_T = TypeVar("_T")


def _check(issues: list[AuditIssue], checks: list[str], name: str, action: Callable[[], _T]) -> _T | None:
    checks.append(name)
    try:
        return action()
    except (DuckRabbitError, OSError, KeyError, TypeError, ValueError, RuntimeError) as exc:
        issues.append(AuditIssue(f"{name}.failed", "error", name, str(exc)))
        return None


def run_audit(*, project_root: Path | None = None, output_root: Path | None = None, release: bool = False) -> AuditReport:
    """Run deterministic package, evidence, generator, and output checks.

    Development audits keep the historical warning for absent publication
    outputs.  ``release=True`` promotes that warning, metadata drift, and
    incomplete publication bundles to hard failures.
    """
    root = Path(project_root) if project_root is not None else Path(__file__).resolve().parents[2]
    output = Path(output_root) if output_root is not None else root / "output"
    issues: list[AuditIssue] = []
    checks: list[str] = []
    executing_root = Path(__file__).resolve().parents[2]
    if root.resolve() != executing_root.resolve():
        issue = AuditIssue("executing_source.mismatch", "error", "source",
                           "execution audits must run from the selected checkout's own package; use metadata/evidence validators for file-only copies")
        return AuditReport("duckrabbit/audit/v1", "failed", ("executing_source",), (issue,), 0)
    source_hash = hashlib.sha256()
    for source in sorted((executing_root / "src" / "duckrabbit").rglob("*.py")):
        source_hash.update(source.relative_to(executing_root).as_posix().encode() + b"\0")
        source_hash.update(hashlib.sha256(source.read_bytes()).digest())
    binding = (("package_version", __version__), ("python", sys.version.split()[0]),
               ("source_sha256", source_hash.hexdigest()))
    checks.append("executing_source")
    _check(issues, checks, "taxonomy", validate_taxonomy_catalog)
    metadata = _check(issues, checks, "metadata", lambda: validate_project_metadata(root))
    if metadata is not None and metadata.status == "failed":
        for error in metadata.errors:
            issues.append(AuditIssue("metadata.inconsistent", "error", "metadata", error))
    manuscript_dir = root / "docs" / "manuscript"
    if not manuscript_dir.is_dir():
        manuscript_dir = root / "manuscript"
    evidence = _check(issues, checks, "evidence", lambda: load_evidence_matrix(
        root / "data" / "evidence_matrix.json",
        bibliography_path=manuscript_dir / "references.bib",
        manuscript_dir=manuscript_dir,
    ))
    if evidence is not None:
        sources, records = evidence
        if len(sources) < len(records):
            issues.append(AuditIssue("evidence.coverage", "error", "evidence", "evidence source count is unexpectedly below record count"))
    _check(issues, checks, "formalism", lambda: validate_formalism_registry(project_root=root))
    generated = 0
    def generators_check() -> None:
        nonlocal generated
        implemented = {entry.illusion_id for entry in validate_taxonomy_catalog() if entry.implementation_status is ImplementationStatus.IMPLEMENTED}
        registered = {spec.illusion_id for spec in default_registry.list()}
        if registered != implemented:
            raise ValueError(f"registry/catalog mismatch: registered={sorted(registered)}, implemented={sorted(implemented)}")
        for spec in default_registry.list():
            parameters = default_parameters(spec.illusion_id)
            parameter_schema(parameters)
            artifact = default_registry.generate(spec.illusion_id, parameters, seed=0)
            digest = canonical_digest(artifact)
            # canonical_digest is content-addressed sha256; the audit asserts
            # digest well-formedness (shape + lowercase hex) rather than
            # re-hashing the same serialization against itself.
            if len(digest) != 64 or any(character not in "0123456789abcdef" for character in digest):
                raise ValueError(f"canonical digest failed for {spec.illusion_id}")
            measure_artifact(artifact)
            generated += 1
    _check(issues, checks, "generators", generators_check)
    registry_path = output / "figures" / "figure_registry.json"
    if registry_path.is_file():
        _check(issues, checks, "figure_registry", lambda: validate_figure_registry(registry_path, output_dir=output, project_root=root))
        if not release:
            from .publication_panels import _render_host, validate_readable_figure_panels

            panels = _check(
                issues, checks, "readable_figure_panels",
                lambda: validate_readable_figure_panels(output),
            )
            if panels is not None:
                drift = [
                    key for key, value in _render_host().items()
                    if panels["render_environment"][key] != value
                ]
                if drift:
                    issues.append(AuditIssue(
                        "readable_figure_panels.host_drift", "warning", "readable_figure_panels",
                        "Exact panel replay passed with different host fields: " + ", ".join(drift),
                    ))
    else:
        checks.append("figure_registry")
        severity = "error" if release else "warning"
        issues.append(AuditIssue("figure_registry.not_generated", severity, "publication", f"figure registry not present at {registry_path}; run publish before release"))
    cover_manifest = output / "reports" / "cover_visualization.json"
    if cover_manifest.is_file():
        _check(issues, checks, "cover", lambda: validate_cover_manifest(cover_manifest, output_dir=output))
    else:
        checks.append("cover")
        if release:
            issues.append(AuditIssue("cover.not_generated", "error", "publication", f"cover manifest not present at {cover_manifest}"))
    if release:
        def publication_bundle_check() -> None:
            labels = tuple(spec.label for spec in publication_caption_specs())
            if labels != PUBLICATION_FIGURE_LABELS:
                raise ValueError("publication caption roster disagrees with declared figure labels")
            validate_publication_tables(output)
        _check(issues, checks, "publication_bundle", publication_bundle_check)
        _check(issues, checks, "visual_qa", lambda: validate_publication_visual_qa(output))
        _check(issues, checks, "publication_report", lambda: validate_publication_report(output))
        from .manuscript_variables import validate_manuscript_delivery

        _check(issues, checks, "publication_derivation", lambda: validate_publication_derivation(output))
        _check(issues, checks, "manuscript_delivery", lambda: validate_manuscript_delivery(root, output))
    status = "failed" if any(issue.severity == "error" for issue in issues) else "passed"
    return AuditReport("duckrabbit/audit/v1", status, tuple(checks), tuple(issues), generated, binding)


__all__ = ["AuditIssue", "AuditReport", "run_audit"]
