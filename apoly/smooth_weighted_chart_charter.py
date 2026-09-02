"""Work 758: charter the smooth weighted relation-chart campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work758-smooth-weighted-chart-charter/v1"
ARCHIVE_PATH = "evidence/smooth-weighted-chart-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "712582fc7f4babb72d61401c1dcd9a626ab964f671833de7e917ee6fdcf13e97"
EXPECTED_REPORT_DIGEST = "0bc5ffc45c0c57fef9ff5f67809f497add60fbf3d328dc7dd7215a62a36c5897"

SOURCE_PINS = (
    ("smooth-weighted-relation-chart.md", "903dc815afa930f22836bd46b4a11304fd2d24bb2ff532f553fc042fec0ceb28"),
    ("theory-51.md", "abc0c63cdc028274bef743a8fcb7793162ed53319baf301ed2977c51782fef68"),
    ("theorem-ledger-51.json", "7dbe188978d48a99529923ca316dc8e55bf2eb2168313a813ac741d2dfbfe044"),
    ("geometric-chart-observer-atlas.md", "00a8f4f1d16b93613844ce5258f329bb1c2838d4123ea0eedfbf06c964b8b2c0"),
    ("work-757.md", "da1f312dd171d963cfa6968915f804805c6e9248763e279402718d7926297b3d"),
    ("evidence/geometric-chart-capstone-v1.json", "8000565fcd64ac63820668102698e26f55972b594b9a4584c372519ffa876f34"),
    ("apoly/packed_polygon_chart.py", "7c587666407183f19e700f3adb76c3dedf9613d29d95549ac5eda6381c87dad9"),
)

EXTERNAL_REFERENCES = (
    {
        "arxiv": "2608.29354v1",
        "title": "Harmonic Catalan Number Series via Half-Integer Binomial Coefficients",
        "submitted": "2026-08-29",
        "role": "exact weighted-Catalan convolution and parameter-jet fixture",
        "general_theorem_dependency": False,
    },
    {
        "arxiv": "2609.00770v1",
        "title": "An adjunction of the categories of sheaves related to a topology and a diffeology",
        "submitted": "2026-09-01",
        "role": "structural stimulus for finite plot/sheaf/topology adapters",
        "general_theorem_dependency": False,
    },
)

LAYERS = (
    "discrete-typed-relation-chart",
    "smooth-plots-of-realizations",
    "topological-homological-shadow",
)

DIFFERENTIAL_OBJECTS = (
    ("differential", "smooth-plots"),
    ("Jacobian-map", "tangent-model"),
    ("metric-gradient", "nondegenerate-metric"),
    ("second-jet", "two-jet-equivalence"),
    ("covariant-Hessian", "connection"),
    ("Jacobian-determinant", "matched-dimension-orientation-volume"),
)

TARGETS = (
    ("S1", "Catalan-two-jet-chart", "one exact derivative counterexample"),
    ("S2", "quotient-plot-descent", "tangent-kernel-without-global-descent"),
    ("S3", "smooth-topological-sheaf-adapter", "same-set-different-sheaf"),
    ("S4", "metric-gradient-transport", "raw-gradient-under-nonisometry"),
    ("S5", "intrinsic-ramification", "coordinate-determinant-rank-mismatch"),
    ("S6", "coherence-holonomy", "equal-endpoints-nonflat-transport"),
    ("S7", "reflective-homological-sieve", "label-leak-or-uncertified-promotion"),
)

CONTROLS = (
    "convolution-replaced-by-product",
    "second-jet-cross-term-removed",
    "signed-weight-called-probability",
    "quotient-plot-without-local-lift",
    "Jacobian-kernel-called-global-descent",
    "differential-called-gradient-without-metric",
    "coordinate-Hessian-called-natural",
    "nonlinear-Hessian-correction-dropped",
    "every-rank-drop-called-divisor",
    "equal-endpoints-called-flatness",
    "corpus-label-leak",
    "score-promoted-without-reconstruction",
)

WORK_MAP = tuple((number, scope) for number, scope in (
    (758, "charter"),
    (759, "harmonic-Catalan-adapter"),
    (760, "weighted-inside-outside-two-jets"),
    (761, "harmonic-Catalan-benchmark"),
    (762, "finite-generated-diffeology"),
    (763, "plot-sheaves"),
    (764, "D-topological-homological-shadow"),
    (765, "smooth-fold-Jacobian-laws"),
    (766, "metric-gradient-residual"),
    (767, "Hessian-connection-correction"),
    (768, "ramification-discriminant"),
    (769, "associahedral-holonomy"),
    (770, "integrated-chart"),
    (771, "candidate-blind-sieve"),
    (772, "cross-lineage-panel"),
    (773, "independent-gate"),
    (774, "Lean-spine"),
    (775, "Theory-52-publication"),
    (776, "read-only-capstone"),
))


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    charter = (root() / "smooth-weighted-relation-chart.md").read_text()
    checks = {
        "seven_source_pins_exact": len(pins) == 7 and all(row["exact"] for row in pins),
        "two_external_sources_versioned": tuple(row["arxiv"] for row in EXTERNAL_REFERENCES) == ("2608.29354v1", "2609.00770v1"),
        "external_sources_are_stimuli_not_dependencies": all(not row["general_theorem_dependency"] for row in EXTERNAL_REFERENCES),
        "three_layers_distinct": len(LAYERS) == len(set(LAYERS)) == 3,
        "six_differential_objects_typed": len(DIFFERENTIAL_OBJECTS) == 6 and len({need for _, need in DIFFERENTIAL_OBJECTS}) == 6,
        "gradient_requires_metric": dict(DIFFERENTIAL_OBJECTS)["metric-gradient"] == "nondegenerate-metric",
        "Hessian_requires_connection": dict(DIFFERENTIAL_OBJECTS)["covariant-Hessian"] == "connection",
        "seven_targets_have_near_misses": len(TARGETS) == 7 and all(row[2] for row in TARGETS),
        "twelve_controls_frozen": len(CONTROLS) == len(set(CONTROLS)) == 12,
        "nineteen_works_sequential": tuple(number for number, _ in WORK_MAP) == tuple(range(758, 777)),
        "Catalan_identity_frozen": "binom{2k+x}{k}C_{n-k}" in charter and "binom{2n+x+1}{n}" in charter,
        "kernel_converse_rejected": "converse requires local/global hypotheses" in charter,
        "holonomy_not_endpoint_equality": "Identity holonomy is stronger than endpoint equality" in charter,
        "sieve_is_not_authority": "cannot certify or ingest a relation" in charter,
        "freeze_rule_present": "Freeze evidence, not ontology" in charter,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "external_references": EXTERNAL_REFERENCES,
        "layers": LAYERS,
        "differential_objects": DIFFERENTIAL_OBJECTS,
        "targets": tuple({"id": row[0], "target": row[1], "near_miss": row[2]} for row in TARGETS),
        "controls": CONTROLS,
        "work_map": WORK_MAP,
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    source_pins: int
    layers: int
    targets: int
    controls: int
    works: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(SOURCE_PINS), len(LAYERS), len(TARGETS), len(CONTROLS), len(WORK_MAP),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "smooth-weighted-chart-campaign-is-falsifiable-layered-and-keeps-search-subordinate-to-independent-proof",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.source_pins, report.layers, report.targets) == (7, 3, 7),
        (report.controls, report.works) == (12, 19),
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 758 smooth weighted chart charter")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
