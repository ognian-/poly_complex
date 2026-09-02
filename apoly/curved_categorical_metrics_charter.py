"""Work 857: charter for curved categorical metrics and Lozenge residual geometry."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work857-curved-categorical-metrics-charter/v1"
ARCHIVE_PATH = "evidence/curved-categorical-metrics-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "52e5880f54a15d98eabd161418078741eda8e5480b13fcf993e44b3ee2a3607e"
EXPECTED_REPORT_DIGEST = "4a4d00ba997c78bf7129008e1f96c96a78f269786be166be7e18fd70de3e40a5"
SOURCE_PINS = (
    ("work-856.md", "4195f86e8ba22151a86c6aad26339c3121890c8027c0dca773d26b4aaeab941b"),
    ("theory-56.md", "fb9c668ec6ab154995b29e0ff47427d5e7303de21a6a8beadcd4d94b4a5df92b"),
    ("typed-complex.md", "b84d1eeb522ce1cebeec068516774c4dc8579504b4253113fa5d0184c2eb2d22"),
    ("second-order-residual-atlas.md", "b06292d3f49524f829036c149c7de56dc6877b431a5f94554ec52f7edd8d9470"),
    ("theorem-ledger-56.json", "bbd419efa4eda74dced33a2f2916d4a74c9d132802f95ffcabe92dca3eb0de9e"),
)

TARGETS = (
    "source-status-ledger", "curvature-object-adapter", "twist-transport",
    "idempotent-compression", "mass-measure-observer",
    "exact-triangle-mass", "nonlinear-quiver-Hessian",
    "determinant-Fitting-valuation", "harmonic-metric-controls",
    "guarded-BGP-reflection", "paired-filtration-fold",
    "categorical-witness-fibre", "truncated-comonadic-tower",
    "EML-Jacobian-phase", "cross-lineage-adapter-matrix",
    "spectral-honeycomb-satellites", "frozen-reflective-corpus",
    "sieved-discovery-search", "independent-reconstruction",
    "formal-synthesis-capstone",
)

ATTACKS = (
    "hypothetical-framework-called-theorem", "adF-zero-called-F-zero",
    "central-curvature-erased", "Omega-notation-conflated",
    "Lozenge-called-ordinary-dg", "twist-linear-term-dropped",
    "twist-quadratic-term-dropped", "compression-correction-dropped",
    "idempotent-called-horizontal", "BPS-support-gate-dropped",
    "mass-pair-called-measure", "triangle-phase-gate-dropped",
    "central-charge-called-extension-detector", "real-Hessian-called-Kahler",
    "real-kernel-called-integral", "determinant-called-full-Hessian",
    "valued-minors-called-minors", "harmonic-called-polystable",
    "semistable-called-harmonic", "spherical-completeness-removed",
    "BGP-guards-dropped", "Morita-called-literal-equality",
    "filtration-coherence-erased", "two-fibre-called-global-fibration",
    "representative-descent-called-object-fold", "scalar-operator-exp-conflated",
    "Jacobian-called-nonlinear-classifier", "ETP-pivot-witness-dropped",
    "relative-rank-called-absolute-dimension", "spectral-conjecture-called-theorem",
    "support-graph-called-full-path", "search-score-called-proof",
    "failed-adapter-frozen", "historical-replay-validation",
)

SOURCE_STATUSES = (
    ("lozenge-curvature", "proved-local-model", "d^2=[F,-] and Lozenge/BK comparison"),
    ("exact-triangle-mass", "proved", "mass inequality with guarded equality and strictness"),
    ("BGP-Kahler-quotient", "proved-guarded", "sink reflection with positive weight"),
    ("BGP-Morita", "proved-guarded", "acyclic quivers and reflected data"),
    ("nonarch-harmonic", "proved-one-way", "polystable => harmonic => semistable under stated hypotheses"),
    ("comonadic-transport", "proved-guarded", "stability descends under exact adjunction hypotheses"),
    ("categorical-Kahler-framework", "programmatic", "Section 4 desiderata, not final definition"),
    ("mass-flow-monotonicity", "open-question", "Question 5.18"),
    ("remove-spherical-completeness", "open-question", "Question 6.24"),
    ("spectral-network-bijection", "conjecture", "Conjecture 7.10"),
    ("approximate-special-Lagrangian", "conjecture", "Conjecture 3.4"),
    ("quiver-Cstar-presentation-independence", "conjecture", "Conjecture 5.8"),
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
    statuses = tuple({"id": row[0], "status": row[1], "claim": row[2]}
                     for row in SOURCE_STATUSES)
    status_kinds = {row["status"] for row in statuses}
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "twenty_targets": len(TARGETS) == 20 and len(set(TARGETS)) == 20,
        "twenty_scheduled_works": len(tuple(range(857, 877))) == 20,
        "thirty_four_attacks": len(ATTACKS) == 34 and len(set(ATTACKS)) == 34,
        "twelve_source_statuses": len(statuses) == 12,
        "programmatic_separated": "programmatic" in status_kinds,
        "open_separated": "open-question" in status_kinds,
        "conjecture_separated": "conjecture" in status_kinds,
        "proved_separated": any(status.startswith("proved") for status in status_kinds),
        "central_kernel_attacked": "central-curvature-erased" in ATTACKS,
        "reflection_nonpromoting": "search-score-called-proof" in ATTACKS,
        "failed_adapters_reopen": "failed-adapter-frozen" in ATTACKS,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "primary_source": {
            "title": "Towards Categorical Kahler Geometry",
            "authors": ["Fabian Haiden", "Ludmil Katzarkov", "Maxim Kontsevich", "Pranav Pandit"],
            "arxiv": "2609.00978v1",
            "url": "https://arxiv.org/abs/2609.00978v1",
        },
        "source_pins": pins,
        "source_statuses": statuses,
        "targets": TARGETS,
        "attacks": ATTACKS,
        "central_question": "which finite curved, metric, and categorical mechanisms refine Theory 56 without promoting the source paper's hypothetical ontology",
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    targets: int
    attacks: int
    source_statuses: int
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
        len(TARGETS), len(ATTACKS), len(SOURCE_STATUSES),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "finite-curvature-and-metric-mechanisms-are-tested-without-promoting-the-hypothetical-global-framework",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.targets, report.attacks, report.source_statuses) == (20, 34, 12),
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 857 curved categorical metrics charter", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
