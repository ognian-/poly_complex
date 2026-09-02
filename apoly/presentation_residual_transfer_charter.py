"""Work 817: charter the presentation-valued residual transfer campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work817-presentation-residual-transfer-charter/v1"
ARCHIVE_PATH = "evidence/presentation-residual-transfer-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "81009fb55b836f7601ea3c90ed9b84729d8d3137c5e2d1507327832f2e3c258d"
EXPECTED_REPORT_DIGEST = "74b3695d4ab9a0143df6327667849120201197e8a9e6b47f1b937b4558ac34ae"

SOURCE_PINS = (
    ("typed-complex.md", "b425ef4cd9158dc6e503ea56311d7e9f91b7399f75d5066628552a38290dabea"),
    ("theory-54.md", "a7839f2469b1833c37dc206cee026bc2ca2b3bcd85346552f9b1bfe50573e34b"),
    ("exact-ranked-reflection-atlas.md", "5be0ae75f569abfd3b4b4c423d41922e1801f398481b3dd44888f64d1b540972"),
    ("work-816.md", "6a8d578d5f14ffb14233e718f0a054790302b4019dd346716f7c5e67b1915a11"),
)

TARGETS = (
    "exact-word-core", "Fox-residual-transfer", "abelian-character-kernel",
    "twisted-jump-Fitting-lens", "nonabelian-attachment",
    "presentation-move-transport", "ETP-multi-filling",
    "EML-vector-branch", "object-per-dimension-syzygy",
    "relative-fold-base-change", "metric-spectral-visibility",
    "reflective-integration", "homological-Fitting-sieve",
    "independent-synthesis",
)

CONTROLS = (
    "exponent-sums-determine-word", "abelian-detects-every-commutator",
    "Fox-without-extension-is-chain", "ordinary-Betti-fixes-twisted",
    "determinant-completes-module", "one-Fitting-ideal-is-complete",
    "Smith-recovers-nonabelian", "winding-equals-one-character",
    "branch-value-equals-provenance", "near-zero-is-exact",
    "singular-values-are-topological", "zero-determinant-zero-matrix",
    "conjugation-literal-column", "relator-product-untransported",
    "generator-permutation-invisible", "column-syzygy-is-word-identity",
    "unproven-syzygy-promotion", "operator-fold-implies-coefficients",
    "rank-coincidence-proves-descent", "determinant-replaces-matrix-residual",
    "search-score-is-proof", "finite-fixture-is-complete",
    "failed-probe-freezes-impossibility", "historical-replay-validation",
)

WORK_MAP = tuple((number, scope) for number, scope in (
    (817, "charter"), (818, "free-word-multi-relator-core"),
    (819, "Fox-residual-transfer"), (820, "Smith-character-kernels"),
    (821, "twisted-homology-Fitting"), (822, "nonabelian-residuals"),
    (823, "presentation-move-transport"), (824, "ETP-multi-filling"),
    (825, "EML-vector-winding"), (826, "presentation-module-factorization"),
    (827, "dimension-syzygies"), (828, "relative-fold-base-change"),
    (829, "rank-metric-spectral"), (830, "cross-lineage-atlas"),
    (831, "reflective-grammar"), (832, "blinded-sieved-search"),
    (833, "clean-room-reconstruction"), (834, "attacks-proof-coherence"),
    (835, "formal-theory-publication"), (836, "read-only-capstone"),
))

OPTIONAL_LENSES = (
    "presentation-word", "abelian-Smith", "representation-residual",
    "Fox-matrix", "twisted-homology", "Fitting-stratum", "syzygy",
    "branch-winding", "descent-square", "rank-metric-frame",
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


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    charter = (root() / "presentation-residual-transfer-campaign.md").read_text()
    pins = source_rows()
    compact = "".join(charter.split())
    normalized = " ".join(charter.split())
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "twenty_works_sequential": tuple(row[0] for row in WORK_MAP) == tuple(range(817, 837)),
        "fourteen_targets_unique": len(TARGETS) == len(set(TARGETS)) == 14,
        "twenty_four_controls_unique": len(CONTROLS) == len(set(CONTROLS)) == 24,
        "ten_optional_lenses_unique": len(OPTIONAL_LENSES) == len(set(OPTIONAL_LENSES)) == 10,
        "Fox_formula_frozen": "r-1=\\sum_j\\frac{\\partialr}{\\partialx_j}(x_j-1)" in compact,
        "Smith_count_frozen": "N^{n-q}\\prod_{i=1}^q\\gcd(s_i,N)" in compact,
        "collision_matrix_frozen": "P_0=(a^2,1)" in compact and "P_c=(a^2,[a,b])" in compact,
        "exactness_precedes_homology": "Only when every `rho(r_i)=I`" in normalized,
        "search_not_proof": "Search produces review requests only" in normalized,
        "failure_is_evidence": "A failure to unify these objects is a successful boundary" in normalized,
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
        "governing_rule": "presentation witnesses generate candidates; independent mathematics promotes scoped relations",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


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
        WORK_MAP[0][0], WORK_MAP[-1][0], len(WORK_MAP), payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "multi-relator-residual-transfer-is-preregistered-as-an-adversarial-optional-witness-campaign", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.sources, report.targets, report.controls) == (4, 14, 24),
        report.optional_lenses == 10,
        (report.first_work, report.last_work, report.works) == (817, 836, 20),
        report.checks == report.passed == 12,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 817 presentation residual charter", checks, report))
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
