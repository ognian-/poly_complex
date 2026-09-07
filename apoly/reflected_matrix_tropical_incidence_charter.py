"""Work 1679: seal the reflected matrix--tropical campaign charter."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1679-reflected-matrix-tropical-incidence-charter/v1"
ARCHIVE_PATH = "evidence/reflected-matrix-tropical-incidence-charter-v1.json"
PINS = (
    ("theory-88.md", "b4dc782bc5c73d504495b648977ba8ac1cbbc9e8c303e0e5aec0dace094bd4ed"),
    ("evidence/coxeter-lyapunov-incidence-capstone-v1.json", "2784133dead6d5fed33819c2d86f97eab41c063268ad7cc40e4087b71a8530de"),
    ("coxeter-lyapunov-incidence-capstone.md", "78afc3cd940162b10578c69b92cb9e8d8db9ed7ef9e8c5190d8feac8596e3210"),
    ("work-1678.md", "37f1a35db74024bb9f67ef01c957018fbcc0ecec2168bbf4b108c2e599e7e293"),
)
GATES = (
    ("charter-contract-freeze-trust", 1679, 1682),
    ("four-orientation-matrix-atlas", 1683, 1689),
    ("BGP-root-derived-reflection", 1690, 1697),
    ("source-and-matrix-Lyapunov", 1698, 1706),
    ("valued-tropical-foundation", 1707, 1715),
    ("matrix-tropical-intersection", 1716, 1720),
    ("lineage-adapters", 1721, 1723),
    ("reflection-and-grammar", 1724, 1725),
    ("atlas-and-reconstruction", 1726, 1727),
    ("publication", 1728, 1728),
)
LABORATORIES = (
    "four-oriented-A3-quivers", "source-versus-flattened-curvature",
    "BGP-kernel-cokernel-and-dimension-vector", "spectral-projector-phase",
    "source-mass-and-metric-flow", "involutive-fork-coordinate-ring",
    "valued-initial-ideal-and-Groebner-Rees-fan",
    "tropical-characteristic-polynomial-and-Bergman-control",
    "chain-product-versus-fork-interference",
    "residual-complete-matrix-tropical-fold",
)
FORBIDDEN = (
    "flattening-preserves-source-curvature", "diagonal-shadow=>matrix",
    "spectrum=>eigenline-or-phase", "matrix-experiment=>source-monotonicity",
    "form-covariance=>conjugate-flow", "four-orientations=>one-BGP-chart",
    "endpoint-reflection=>same-dimension-vector", "root-equality=>natural-transformation",
    "Coxeter-relation=>history-erasure", "quotient-invariance=>flow-covariance",
    "Newton-support=>tropical-variety", "principal-initial=>ideal-Groebner-fan",
    "support=>valued-coefficient", "tropical-spectrum=>phase-eigenvector",
    "weight-tie=>no-cancellation", "balanced=>intended-tropicalization",
    "Bergman=>Kahler-derived-moduli", "same-bidegree=>same-operation",
    "residual-free-fold=>lossless", "EML=>involution-Ext-BGP",
    "ETP=>analytic-functional-calculus", "response-order=>homological-degree",
    "bounded-A3=>ambient-conjecture", "search-CAS-reconstruction=>proof",
)


def payload() -> dict:
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "reflected-matrix-tropical-incidence-campaign.md").read_text()
    checks = {
        "four_predecessor_pins_exact": all(row["exact"] for row in pins),
        "fifty_works": sum(b-a+1 for _, a, b in GATES) == 50,
        "ten_contiguous_gates": len(GATES) == 10 and all(GATES[i][2]+1 == GATES[i+1][1] for i in range(9)),
        "ten_laboratories": len(LABORATORIES) == 10,
        "twenty_four_forbidden_promotions": len(FORBIDDEN) == 24,
        "four_orientations_mandatory": "all four orientations" in text,
        "source_flattening_separated": "kept as different observers" in text,
        "sharp_obstruction_is_success": "equally successful outcome" in text,
        "search_zero_authority": "zero theorem authority" in text,
        "no_historical_replay": "Historical Works are not\nreplayed" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "works": tuple(range(1679, 1729)), "gates": GATES,
        "laboratories": LABORATORIES, "forbidden_promotions": FORBIDDEN,
        "governing_question": "whether source incidence, flattened matrix curvature, BGP reflection, and valued tropical degeneration form a guarded four-orientation A3 atlas",
        "success_alternatives": ("guarded-reflection-covariant-matrix-tropical-theorem", "sharp-obstruction-packet"),
        "search_authority": "visibility-ranking-retention-only",
        "proof_authority": "named-native-proof-or-explicit-scoped-obstruction",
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
        0, "fifty-work-four-orientation-matrix-tropical-campaign-frozen", ""))


def main(argv=None):
    parser=argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args=parser.parse_args(argv)
    if args.write: (root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(); print(report)
    if report.failures: raise SystemExit(1)


if __name__ == "__main__": main()
