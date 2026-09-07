"""Work 1729: charter the controlled-decomposition/rule-geometry campaign."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1729-controlled-decomposition-campaign-charter/v1"
ARCHIVE_PATH = "evidence/controlled-decomposition-campaign-charter-v1.json"

PINS = (
    ("theory-89.md", "47221723fe38c60d09ca01529a4eb022dd6cee83d2d0e3daeff2baaf958b7930"),
    ("global-relation-complex-roadmap.md", "74a4c725f14ddb1d3f5db7c793bd702bcee2ecab4dcd9786af4941489d8420d3"),
    ("evidence/reflected-matrix-tropical-promoted-grammar-v1.json", "754c783525e138afd57f18c15813193eca4156ee5bb0fbd3c3169e5de4d864cf"),
    ("work-1728.md", "aed82925b22a05680c52283da51d4bb59b77e8428679887610d0f42c88c5145a"),
)

GATES = (
    ("source-accurate-decomposition-interface", 1729, 1736),
    ("constructive-and-hostile-shrinking", 1737, 1744),
    ("higher-rank-response-frontier", 1745, 1758),
    ("reflective-rule-complex", 1759, 1769),
    ("blinded-feedback-and-publication", 1770, 1774),
)

LABORATORIES = (
    "tame-cellular-positive", "countable-null-inverse-limit",
    "dogbone-Whitehead-hostile", "direct-versus-stabilized",
    "shrinking-without-lengthening", "A3-dimension-1-2-1",
    "noncommuting-matrix-flow", "eigenvalue-collision-residue",
    "HN-building-apartment", "generated-meta-rule-search",
)

FORBIDDEN = (
    "small-fibre=>shrinkable", "contractible=>cellular",
    "cell-like=>shrinkable", "cell-like-approximation-dimension-free",
    "stable=>direct-shrinkability", "homology-zero=>near-homeomorphism",
    "nonexpanding=>no-lengthening", "scalar=>higher-rank-Lyapunov",
    "tropical-support=>residue-projector", "HN-polygon=>building-point",
    "fingerprint-match=>rule", "short-proof=>sound-rule",
    "filler=>erase-history", "egraph-merge=>missing-guards",
    "search-score=>promotion",
)


def payload():
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "controlled-decomposition-reflective-rule-campaign.md").read_text()
    checks = {
        "four_predecessor_pins_exact": all(row["exact"] for row in pins),
        "forty_six_consecutive_works": sum(b-a+1 for _, a, b in GATES) == 46,
        "five_contiguous_gates": len(GATES) == 5 and all(GATES[i][2]+1 == GATES[i+1][1] for i in range(4)),
        "ten_laboratories": len(LABORATORIES) == 10,
        "fifteen_forbidden_promotions": len(FORBIDDEN) == 15,
        "sharp_obstruction_closes_target": "precise obstruction closes a target" in text,
        "classical_and_finite_authority_separated": "never silently upgraded" in text,
        "search_has_zero_authority": "zero theorem authority" in text,
        "all_paths_retained": "retains\nall proof paths" in text,
        "historical_replays_zero": "Historical Works are not replayed" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "works": tuple(range(1729, 1775)), "gates": GATES,
        "laboratories": LABORATORIES, "forbidden_promotions": FORBIDDEN,
        "governing_question": "controlled shrinkability and reflective rule geometry on the higher-rank idempotent-Rees response fibration",
        "success_alternatives": ("guarded-theorem", "sharp-typed-obstruction"),
        "search_authority": "candidate-visibility-only",
        "proof_authority": "native-proof-or-independent-reconstruction",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    works: int; gates: int; laboratories: int; forbidden: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["works"]),
        len(data["gates"]), len(data["laboratories"]), len(data["forbidden_promotions"]),
        data["check_count"]+1, data["passed"]+int(committed), data["failures"]+int(not committed),
        0, "forty-six-work-controlled-decomposition-response-rule-geometry-campaign-chartered", ""))


def main(argv=None):
    parser=argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args=parser.parse_args(argv)
    if args.write: (root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(); print(report)
    if report.failures: raise SystemExit(1)


if __name__ == "__main__": main()
