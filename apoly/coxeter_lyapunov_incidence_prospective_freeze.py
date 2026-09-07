"""Work 1647: freeze A3/Coxeter/flow targets before native outcomes."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1647-coxeter-lyapunov-incidence-prospective-freeze/v1"
ARCHIVE_PATH = "evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"
EXPECTED_REPORT_DIGEST = "4b287157cb314dd8139985430d215ae51453b4ab91cb315aa54ad6b1ac7f7c1e"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-charter-v1.json", "d6a4a31021cc83c0ed886776bef0a1e0909a683200e718ee87d74a17a72773cf"),
    ("evidence/coxeter-lyapunov-incidence-source-model-contract-v1.json", "e3ea9a9fe1d1f55c59e221cc63c35076c318c4a32f290ad7a38988ef47c8235f"),
    ("work-1646.md", "b8e60ac17607eaa94c659769183c0a1390fb61e2aa5b3ac71f24637775cfd718"),
    ("evidence/stratified-extension-promoted-grammar-v1.json", "d2dbd3782a3fe726bb47b27f23db66d07b571efe9023dc7228ef11dab787f18d"),
    ("evidence/stratified-extension-promoted-atlas-v1.json", "060b3ca5e538c65a6349562a3204a4df1c9bfbc3ac0c4f432dc8195f982e1785"),
)
TARGETS = (
    "D1-A3-arrow-plane-orbits", "D2-A3-stack-stabilizers",
    "D3-A3-tangent-End-Ext-ranks", "D4-character-split-KS-torsor",
    "D5-composite-path-response-order", "D6-two-edge-Rees-Newton-fan",
    "D7-A3-deformation-verdict", "C1-crossratio-effective-action",
    "C2-Klein-four-kernel", "C3-faithful-A3-root-lift",
    "C4-Coxeter-higher-cells", "C5-boundary-pairing-Weyl-cover",
    "C6-braid-history-residual", "C7-root-heart-derived-boundary",
    "C8-Coxeter-comparison-verdict", "F1-coupled-mass-dissipation",
    "F2-sign-wall-strictness", "F3-global-A3-convergence",
    "F4-coupled-sharp-asymptotics", "F5-directed-path-generalization",
    "F6-cycle-H1-stationary-cone", "F7-path-cycle-component-theorem",
    "F8-branching-star-hostile", "F9-source-flow-verdict",
    "X1-A3-graph-metric-moment", "X2-incidence-fold-homology",
    "X3-six-lineage-adapters", "X4-dependent-Coxeter-Lyapunov-packet",
    "X5-lineage-source-consequences", "X6-reflection-promotion",
)
HOSTILES = (
    "A3-origin", "A3-a-axis", "A3-b-axis", "A3-open-stratum",
    "unequal-normal-characters", "same-linear-different-mixed-jet",
    "nine-Rees-sign-regions", "composite-visible-only-on-double-wall",
    "crossratio-V4-kernel", "odd-label-permutation", "Klein-four-label-permutation",
    "Coxeter-braid-word", "Coxeter-square-word", "signed-negative-root",
    "beta1-growth-region", "beta2-growth-region", "both-sign-walls",
    "large-metric-ratio", "small-metric-ratio", "cycle-circulation",
    "path-endpoint", "branching-fork", "scalar-moment-blindness",
    "fixed-norm-changing-phase", "identity-metric-residual", "rank-mismatched-T1",
)
QUERIES = (
    "A3-normal-Ext-Rees-composite", "crossratio-Weyl-lift",
    "Coxeter-braid-history", "coupled-mass-sign-walls",
    "path-cycle-incidence-H1", "branching-star-boundary",
    "graph-moment-lineage-adapters", "common-packet-source-map",
)
OPERATIONS = (
    "relative-fold", "residual-transfer", "quotient-stack-tangent",
    "response-jet", "Rees-associated-graded", "Newton-face",
    "factorization-graph", "Coxeter-reflection", "braid-word-lift",
    "Cech-overlap", "incidence-boundary", "homology-kernel",
    "Lyapunov-comparison", "Kahler-graph-pullback", "guarded-macro",
)


def payload() -> dict:
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "coxeter-lyapunov-incidence-prospective-freeze.md").read_text()
    normalized = " ".join(text.split())
    codes = tuple(target.split("-")[0] for target in TARGETS)
    checks = {
        "five_pins_exact": all(row["exact"] for row in pins),
        "thirty_native_targets": len(TARGETS) == 30,
        "twenty_six_hostile_controls": len(HOSTILES) == 26,
        "eight_frozen_queries": len(QUERIES) == 8,
        "fifteen_allowed_operations": len(OPERATIONS) == 15,
        "target_table_complete": sum(any(line.startswith(f"| {code} |") for code in codes) for line in text.splitlines()) == 30,
        "sharp_obstruction_closes_target": "sharp obstruction" in normalized,
        "search_zero_authority": "Search has zero theorem authority" in text,
        "targets_immutable": "no\ntarget may be edited" in text,
        "alternatives_retained": "all alternative proof and\nobstruction paths remain" in text,
        "historical_replays_zero": "No historical Work is replayed" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "targets": TARGETS,
        "hostile_controls": HOSTILES,
        "queries": QUERIES,
        "allowed_search_operations": OPERATIONS,
        "grammar_size_at_freeze": 523,
        "atlas_at_freeze": {"nodes": 495, "edges": 1023, "higher_cells": 278, "residuals": 229},
        "authority": "search ranks and retains; only named proof or scoped obstruction promotes",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    targets: int; hostiles: int; queries: int; operations: int
    grammar_size: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["targets"]),
        len(data["hostile_controls"]), len(data["queries"]),
        len(data["allowed_search_operations"]), data["grammar_size_at_freeze"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "thirty-targets-and-twenty-six-hostiles-frozen-before-A3-Coxeter-flow-results", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
