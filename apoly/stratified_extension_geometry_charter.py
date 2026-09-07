"""Work 1613: seal the stratified-extension-geometry campaign charter."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1613-stratified-extension-geometry-charter/v1"
ARCHIVE_PATH = "evidence/stratified-extension-geometry-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1ae75413b99fffe03ad4c4f9d4b58cf845d340860dc3153fa21f40c388835493"
EXPECTED_REPORT_DIGEST = "b32ce168f83ec752358c84b4b8b25930321fbb304e714f7945d0238af9587b60"
PINS = (
    ("theory-86.md", "dbaa70ca5940eabd7b4e9a50ae42c0bd7a38e818bec9d0ef8aab096b1d8edd55"),
    ("evidence/transverse-extension-capstone-v1.json", "bfc5a3e516786ea9e28044d967b61ef5298489f5ea8104a6a638bdf472c9dea8"),
    ("global-relation-complex-roadmap.md", "2a2088bd09a43504c470051baeebb3764df6f2029e76d22d470984317037e079"),
    ("work-1612.md", "18937ab25bf8f09bb49935d6bbf7c4a28fe2bcc1d1b22ee3359bfa268c6ca760"),
)
GATES = (
    ("charter-and-contracts", 1613, 1615),
    ("universal-A2-deformation", 1616, 1620),
    ("cross-ratio-and-node", 1621, 1626),
    ("metric-and-moment", 1627, 1632),
    ("global-tractable-flow", 1633, 1637),
    ("packet-and-lineages", 1638, 1639),
    ("reflection-and-promotion", 1640, 1642),
    ("reconstruction-and-publication", 1643, 1644),
)
LABORATORIES = (
    "A2-arrow-quotient-stack", "dual-number-tangent-complex",
    "Rees-valuation-Core-wall", "ordered-four-line-cross-ratio",
    "nodal-smoothing-xy=q", "metric-and-moment-observers",
    "Jordan-and-product-flow",
)
FORBIDDEN = (
    "equal-dimension=>canonical-identification", "chosen-coordinate=>intrinsic",
    "first-order=>all-finite-deformations", "initial-form=analytic-derivative",
    "one-scale-visibility=>scale-independence", "local-node=global-surgery",
    "coefficient-narrowness=>uncoefficiented-C3.4",
    "ordered-chart=>permutation-descent", "mutation=abelian-equality",
    "relation-penalty=canonical-metric", "chosen-matrix-lift=intrinsic-modulus",
    "metric-decay=>algebraic-splitting", "product-blocks=>coupled-flow",
    "bounded-model=>ambient-conjecture", "search-or-reconstruction=proof",
)


def payload() -> dict:
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "stratified-extension-geometry-campaign.md").read_text()
    checks = {
        "four_predecessor_pins_exact": all(row["exact"] for row in pins),
        "thirty_two_works": sum(end - start + 1 for _, start, end in GATES) == 32,
        "eight_contiguous_gates": len(GATES) == 8 and all(
            GATES[i][2] + 1 == GATES[i + 1][1] for i in range(7)),
        "seven_exact_laboratories": len(LABORATORIES) == 7,
        "fifteen_forbidden_promotions": len(FORBIDDEN) == 15,
        "common_bridge_is_earned": "A bridge is earned only" in text,
        "universal_bridge_not_assumed": "target to test, not an assumption" in text,
        "search_has_zero_authority": "zero theorem authority" in text,
        "alternatives_retained": "Alternative paths are never deleted" in text,
        "no_historical_replay": "No historical Work is replayed" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "works": tuple(range(1613, 1645)), "gates": GATES,
        "laboratories": LABORATORIES, "forbidden_promotions": FORBIDDEN,
        "governing_question": "whether one realization-specific stratified geometry connects normal, Ext, valued, and metric responses",
        "provisional_common_object": "StratifiedDeformationPacket",
        "search_authority": "visibility and ranking only",
        "proof_authority": "named native proof or explicit scoped obstruction",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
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
        0, "thirty-two-work-campaign-bounded-around-a-provisional-realization-specific-stratified-deformation-bridge", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
