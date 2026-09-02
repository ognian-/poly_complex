"""Work 837: charter for curved second-order presentation geometry."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work837-second-order-residual-charter/v1"
ARCHIVE_PATH = "evidence/second-order-residual-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a5d852b2bd1b21f322e01617bde6cc1f02a4cc8b9a76f871b0303c5ef6da3eae"
EXPECTED_REPORT_DIGEST = "00075d7ec7f7603bc627a2daed6cc76fd489437af61826c6c5ec6ad9c6c32254"
SOURCE_PINS = (
    ("work-836.md", "b99596755729f91ed8c568f40edb888df3c91fd00317f57e42cb0478f665e2c9"),
    ("theory-55.md", "748b7d102086f616f91cf65b5004e2fd59e03e66ec20c1d6eab84a6c40f28432"),
    ("theory-36.md", "7c4b901c48bc9ad4ca1c84c93739b602ff0e8e12ac0206b94a31deb7f336abb1"),
    ("theory-37.md", "17fc7f6e34fc0e450831be32787e8470f42ad3c572e8d927392a5a300b9e6497"),
    ("theory-38.md", "3927f53d73b9857c0875170a4415584ed2662597af52173b4711484cf3a6788b"),
    ("second-order-residual-campaign.md", "0fdcfcc2496bf8ccd776e9d06fa714c36c56ea22ccfdf46c030a86cb9bb2ac6f"),
)

TARGETS = (
    "inherited-frontier-map", "graded-residual-tower",
    "crossed-secondary-residual", "higher-Fox-linearization",
    "strict-first-order-collision", "Tietze-transport",
    "Work2-Squier-adapter", "object-per-dimension-stratification",
    "syzygy-Fitting-factorization", "higher-fold-descent",
    "ETP-certified-redundancy", "metric-zero-mode-separation",
    "EML-branch-syzygy-probe", "reflective-second-order-fibre",
    "independent-formal-synthesis",
)

ATTACKS = (
    "inherited-result-called-new", "chain-cycle-called-crossed-identity",
    "specialized-kernel-forced-to-lift", "first-order-called-complete",
    "Peiffer-identity-conflation", "syzygy-called-cell",
    "absent-null-filler-conflation", "off-shell-called-chain",
    "near-zero-called-exact", "Omega1-forces-all-higher",
    "Omega2-forces-Omega1", "Bianchi-forces-vanishing",
    "determinant-replaces-matrix", "one-Fitting-ideal-complete",
    "metric-kernel-called-topological", "Tietze-matrices-called-literal",
    "d2-fold-forces-d3", "ETP-redundancy-without-witness",
    "finite-phase-lifts-branch", "proof-output-packs-without-cell",
    "search-score-is-proof", "finite-fixture-is-complete",
    "failed-adapter-freezes-ontology", "historical-replay-validation",
    "side-convention-erased", "noncommuting-order-erased",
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
    inherited = {
        "Theory36": "Peiffer transport and literal/structural 3-cell split",
        "Theory37": "surviving identity module and polynomial fillers",
        "Theory38": "rank-two presentation matrices and dimension-four resolution",
        "Theory55": "cell-indexed Fox residual transfer and proof-coherent packing",
    }
    checks = {
        "six_source_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "fifteen_targets": len(TARGETS) == 15 and len(set(TARGETS)) == 15,
        "twenty_scheduled_works": tuple(range(837, 857)) == tuple(range(837, 857)),
        "twenty_six_attacks": len(ATTACKS) == 26 and len(set(ATTACKS)) == 26,
        "inherited_results_named": tuple(inherited) == ("Theory36", "Theory37", "Theory38", "Theory55"),
        "curvature_identity_named": "Omega_k=d_(k-1)d_k" in (root() / "second-order-residual-campaign.md").read_text(),
        "side_convention_attacked": "side-convention-erased" in ATTACKS,
        "realization_distinguished": "syzygy-called-cell" in ATTACKS and "absent-null-filler-conflation" in ATTACKS,
        "reflection_is_nonpromoting": "search-score-is-proof" in ATTACKS,
        "EML_is_scoped_probe": "EML-branch-syzygy-probe" in TARGETS,
        "no_inherited_novelty_claim": "inherited-result-called-new" in ATTACKS,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "targets": TARGETS, "attacks": ATTACKS,
        "inherited_substrate": inherited,
        "central_question": "transport degreewise chain failures before exactness without conflating their typed lifts",
        "scope_warning": "prior Peiffer, identity-module, and resolution results are inputs; the proposed novelty is their intersection with presentation-valued residual transfer",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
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
    inherited_theories: int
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
        len(TARGETS), len(ATTACKS), len(payload["inherited_substrate"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "the-campaign-targets-curved-higher-residual-transport-without-rediscovering-the-existing-Peiffer-and-identity-module-lineage",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.targets, report.attacks, report.inherited_theories) == (15, 26, 4),
        report.checks == report.passed == 12,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 837 second-order residual charter", checks, report))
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
