"""Work 1646: freeze source interfaces and exact A3 model conventions."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1646-coxeter-lyapunov-source-model-contract/v1"
ARCHIVE_PATH = "evidence/coxeter-lyapunov-incidence-source-model-contract-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e3ea9a9fe1d1f55c59e221cc63c35076c318c4a32f290ad7a38988ef47c8235f"
EXPECTED_REPORT_DIGEST = "a275f2eac42573396742f195398dc863af493ebc78da4ee9a24619ba620c978a"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-charter-v1.json", "d6a4a31021cc83c0ed886776bef0a1e0909a683200e718ee87d74a17a72773cf"),
    ("work-1645.md", "7c5a6f125d41a38acae10fa6ff3cef009240fb3a48c5589a7493532743149612"),
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("theory-87.md", "d53ba9892b12a5aed459e7ccc09605aed22528751e7d4227d3e1aea16b45b051"),
)
MODELS = (
    "A3-arrow-plane-stack",
    "A3-hereditary-deformation-complex",
    "composite-path-graph",
    "two-edge-Rees-Newton-fan",
    "crossratio-label-action",
    "A3-root-Weyl-shadow",
    "A3-coupled-source-flow",
    "directed-path-cycle-incidence",
    "branching-star-hostile",
)


def payload() -> dict:
    source = json.loads((root() / PINS[2][0]).read_text())
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "coxeter-lyapunov-incidence-source-model-contract.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "five_source_interfaces_inherited": len(source["normalized_statements"]) == 5,
        "twenty_nine_obligations_inherited": source["obligation_count"] == 29,
        "nine_native_models": len(MODELS) == 9,
        "A3_orientation_fixed": all(token in text for token in ("Q=(1\\longrightarrow2\\longrightarrow3)", "M_{a,b}", "g_2ag_1^{-1}", "g_3bg_2^{-1}")),
        "tangent_degrees_fixed": r"degrees \((-1,0)\)" in text,
        "incidence_matrix_fixed": "r=B\\beta" in text and "(-\\beta_1,\\beta_1-\\beta_2,\\beta_2)^T" in text,
        "upper_half_plane_guard": "y>0" in text,
        "path_cycle_scope_fixed": "directed paths and cycles" in text,
        "branching_hostile_fixed": "branching\nstar is a hostile" in text,
        "root_lattice_fixed": "\\Lambda_{A_3}" in text,
        "derived_coherence_not_assumed": "not declared to be coherent derived reflection functors" in text,
        "source_claims_open_at_entry": source["status"] == "all-five-source-interfaces-open-globally-at-campaign-entry",
        "no_historical_replay": "No historical Work is replayed" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": source["source"],
        "source_interfaces": source["normalized_statements"],
        "source_obligation_count": source["obligation_count"],
        "pins": pins,
        "models": MODELS,
        "A3_convention": {"quiver": "1->2->3", "family": "M_(a,b)", "gauge": "(a,b)->(g2*a/g1,g3*b/g2)", "composite": "c=b*a"},
        "tangent_complex": {"degrees": (-1, 0), "map": "(xi1,xi2,xi3)->(a(xi2-xi1),b(xi3-xi2))"},
        "incidence": {"B": ((-1, 0), (1, -1), (0, 1)), "curvature": "r=B*beta", "flow": "log(beta)'=B^T*arg(z+r)", "mass": "sum_v |z+r_v|"},
        "root_convention": {"lattice": "A3=sum-zero Z4", "simple_roots": ("e1-e2", "e2-e3", "e3-e4"), "categorical_status": "not-assumed"},
        "authority": "source-v1 plus named proof; exact checks and reflection are witnesses",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    source_interfaces: int; obligations: int; models: int; fixed_conventions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["source_interfaces"]),
        data["source_obligation_count"], len(data["models"]), 6,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "five-source-interfaces-and-nine-A3-Coxeter-flow-models-frozen-with-incidence-root-and-derived-boundaries-explicit", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
