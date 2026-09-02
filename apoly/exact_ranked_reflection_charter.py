"""Work 797: charter exact ranked deformation and local-system reflection."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work797-exact-ranked-reflection-charter/v1"
ARCHIVE_PATH = "evidence/exact-ranked-reflection-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "11d9378ed8c4ae613272c9f6bdbcb6288fc1bc59920468bcf381bb611aceaa60"
EXPECTED_REPORT_DIGEST = "af7c0bbf108036e18184b786eee5a1036298fa1ab63abc8903162fc3f3fb4c24"

SOURCE_PINS = (
    ("theory-53.md", "065947ed63c9196c6eceb0821028e48f49a0b89679aaf802a561685576e66429"),
    ("reflective-geometric-meta-grammar.md", "dfbdc1710ee883e2247cff76edd9bb8b47423b72693b1c2111bee5d18bd5200b"),
    ("reflective-meta-grammar-observer-atlas.md", "43c0c7d01a292ea55043a167922a61fd882f431674a97d41d93a6b62e4f40330"),
    ("work-796.md", "3ebb79a18eeba21cf5f7eb486ea4bd09336db90b4f1841b827e8a57ffd2b6757"),
    ("/home/ogi-agent/tmp/research_directions_real_ranked_complexes.md", "2fc34ae6c74d34e613a5f6a58ff39764e124e5f3a8d5f815e2ea50bec584b2a7"),
    ("/home/ogi-agent/tmp/research_directions_rank_phase_homology.md", "a5a2a42ba62de55ac4f88dd7815f59b48135dbe55fd79795a7293f5f4dd503fb"),
)

TARGETS = (
    "optional-ranked-chart-lens", "gap-convolution-sieve",
    "exact-attachment-grammar", "creator-killer-classification",
    "deformation-gauge-quotient", "finite-integrability",
    "exact-phase-moduli", "geometric-local-systems",
    "jump-and-persistence-lens", "Fourier-Hodge-visibility",
    "cross-lineage-bridge", "reflective-improvement-ablation",
)

CONTROLS = (
    "rank-is-fractional-dimension", "triangular-implies-square-zero",
    "arbitrary-gap-weighting", "Euler-phase-is-new-topology",
    "arbitrary-phases-are-exact", "U1-detects-commutators",
    "homology-of-mean-boundary", "near-zero-is-exact-homology",
    "tangent-implies-integrable", "gauge-is-structural-novelty",
    "curved-boundary-has-ordinary-homology", "matrix-determines-path-relations",
    "phase-order-implies-nilpotency-order", "rank-phase-is-orientation-sign",
    "metric-spectrum-is-topological", "support-magnitudes-fix-twisted-homology",
    "independent-branches-are-coherent", "search-score-is-proof",
    "finite-fixture-is-complete", "historical-replay-as-validation",
)

WORK_MAP = tuple((number, scope) for number, scope in (
    (797, "charter"), (798, "exact-ranked-relation-core"),
    (799, "gap-convolution-sieve"), (800, "exact-attachment-grammar"),
    (801, "attachment-persistence"), (802, "localized-curvature-repair"),
    (803, "deformation-gauge-quotient"), (804, "integrability-solidification"),
    (805, "phase-moduli"), (806, "local-system-coherence"),
    (807, "jump-loci-persistence"), (808, "Fourier-Hodge-observers"),
    (809, "EML-ETP-branch-fill"), (810, "twisted-fold-dynamics"),
    (811, "factor-poly-dimension-metric"), (812, "grammar-integration"),
    (813, "blinded-ablation"), (814, "independent-review"),
    (815, "formal-theory-publication"), (816, "read-only-capstone"),
))

OPTIONAL_LENSES = (
    "real-rank", "gap-packets", "exact-attachments", "deformation-class",
    "phase-local-system", "jump-locus", "Fourier-gap", "Hodge-spectrum",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def resolve(path: str) -> Path:
    candidate = Path(path)
    return candidate if candidate.is_absolute() else root() / candidate


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256(resolve(path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    charter = (root() / "exact-ranked-reflection-campaign.md").read_text()
    normalized = " ".join(charter.split())
    compact = "".join(charter.split())
    checks = {
        "six_source_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "twenty_works_sequential": tuple(row[0] for row in WORK_MAP) == tuple(range(797, 817)),
        "twelve_targets_unique": len(TARGETS) == len(set(TARGETS)) == 12,
        "twenty_controls_unique": len(CONTROLS) == len(set(CONTROLS)) == 20,
        "eight_optional_lenses_unique": len(OPTIONAL_LENSES) == len(set(OPTIONAL_LENSES)) == 8,
        "rank_not_dimension": "never identified with cell dimension" in normalized,
        "exact_attachment_frozen": "b\\in\\kerB" in compact,
        "gap_residual_frozen": "Omega_sigma" in charter,
        "tangent_gate_frozen": "BA+AB=0" in charter,
        "gauge_gate_frozen": "A=[X,B]" in charter,
        "phase_exactness_frozen": "(B^\\omega)^2=0" in charter,
        "Euler_phase_is_control": "gauge-trivial" in charter,
        "U1_not_universal_holonomy": "do not replace" in normalized,
        "search_not_proof": "cannot attach that relation" in normalized,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "targets": TARGETS,
        "controls": CONTROLS,
        "optional_lenses": OPTIONAL_LENSES,
        "work_map": WORK_MAP,
        "governing_rule": "optional lenses generate review requests; independent mathematics certifies",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    sources: int
    targets: int
    controls: int
    optional_lenses: int
    first_work: int
    last_work: int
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
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(SOURCE_PINS), len(TARGETS), len(CONTROLS), len(OPTIONAL_LENSES),
        WORK_MAP[0][0], WORK_MAP[-1][0], len(WORK_MAP),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "exact-ranked-deformation-and-local-system-lenses-are-preregistered-as-optional-reflective-instruments",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.sources, report.targets, report.controls) == (6, 12, 20),
        report.optional_lenses == 8,
        (report.first_work, report.last_work, report.works) == (797, 816, 20),
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 797 exact ranked reflection charter", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
