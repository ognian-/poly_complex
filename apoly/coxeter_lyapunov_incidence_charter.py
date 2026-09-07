"""Work 1645: seal the Coxeter--Lyapunov incidence campaign charter."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1645-coxeter-lyapunov-incidence-charter/v1"
ARCHIVE_PATH = "evidence/coxeter-lyapunov-incidence-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d6a4a31021cc83c0ed886776bef0a1e0909a683200e718ee87d74a17a72773cf"
EXPECTED_REPORT_DIGEST = "f5ad927604c6bd6b1f6dc5060fed64e208830859a46775bc9928be4212bbd98b"
PINS = (
    ("theory-87.md", "d53ba9892b12a5aed459e7ccc09605aed22528751e7d4227d3e1aea16b45b051"),
    ("evidence/stratified-extension-geometry-capstone-v1.json", "3b1f7cf37a84b852d33801b9452ef161f9df432b12db1381c7098554bbd2ca6b"),
    ("stratified-extension-geometry-capstone.md", "9f77be300ec78f891eab9859025b3b3e6d3a3b22ecd08806651a8c096307eca8"),
    ("work-1644.md", "79320cbd5072bb6ae6f53095136a7f2e105b6301adc4fecb3e15a8b1c4aa0679"),
)
GATES = (
    ("charter-contract-freeze", 1645, 1647),
    ("universal-A3-deformation", 1648, 1653),
    ("crossratio-Coxeter-coherence", 1654, 1660),
    ("coupled-flow-incidence", 1661, 1668),
    ("observer-and-lineage-integration", 1669, 1673),
    ("reflection-and-promotion", 1674, 1676),
    ("independent-reconstruction", 1677, 1677),
    ("publication", 1678, 1678),
)
LABORATORIES = (
    "A3-arrow-plane-quotient-stack",
    "A3-hereditary-tangent-Ext-complex",
    "composite-path-jet-and-Rees-Newton-fan",
    "crossratio-S4-to-S3-action",
    "A3-root-Weyl-and-braid-history",
    "coupled-A3-source-mass-flow",
    "directed-path-cycle-incidence",
    "branching-star-hostile",
)
FORBIDDEN = (
    "support-strata=>product-stack",
    "equal-rank=>canonical-matrix",
    "composite-path=>first-order-at-origin",
    "Rees-face=>analytic-rate",
    "six-crossratio-values=>faithful-S4",
    "root-action=>derived-equivalence",
    "Coxeter-matrices=>natural-coherence",
    "Coxeter-square-killed=>history-killed",
    "coordinate-growth=>mass-growth",
    "numerical-decay=>global-convergence",
    "A3-proof=>branching-quiver-proof",
    "incidence-cycle-kernel=>algebraic-zero",
    "graph-metric=>canonical-source-metric",
    "moment-spectrum=>arrow-phases",
    "EML-macro=>Ext-Rees-Coxeter-evaluation",
    "incidence-fold=>lossless-without-H1",
    "bounded-sector=>ambient-Question-5.18",
    "search-or-reconstruction=>proof",
)


def payload() -> dict:
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "coxeter-lyapunov-incidence-campaign.md").read_text()
    checks = {
        "four_predecessor_pins_exact": all(row["exact"] for row in pins),
        "thirty_four_works": sum(end - start + 1 for _, start, end in GATES) == 34,
        "eight_contiguous_gates": len(GATES) == 8 and all(GATES[i][2] + 1 == GATES[i + 1][1] for i in range(7)),
        "eight_laboratories": len(LABORATORIES) == 8,
        "eighteen_forbidden_promotions": len(FORBIDDEN) == 18,
        "A3_mandatory": r"The \(A_3\) chain" in text and "is mandatory" in text,
        "generalization_earned": "only when the\nproof itself factors" in text,
        "search_zero_authority": "zero theorem\nauthority" in text,
        "alternatives_retained": "Alternative routes are kept" in text,
        "no_historical_replay": "No historical Work is replayed" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "works": tuple(range(1645, 1679)),
        "gates": GATES,
        "laboratories": LABORATORIES,
        "forbidden_promotions": FORBIDDEN,
        "governing_question": "whether rank-two deformation, crossratio symmetry, coupled Lyapunov geometry, and incidence fold share one guarded A3 carrier",
        "search_authority": "visibility and ranking only",
        "proof_authority": "named native proof or explicit scoped obstruction",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    works: int; gates: int; laboratories: int; forbidden_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["works"]),
        len(data["gates"]), len(data["laboratories"]),
        len(data["forbidden_promotions"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "thirty-four-work-A3-campaign-bounded-around-Coxeter-lift-coupled-mass-and-incidence-fold", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
