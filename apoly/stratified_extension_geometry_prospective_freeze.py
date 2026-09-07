"""Work 1615: freeze targets, hostile controls, and search queries."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1615-stratified-extension-geometry-prospective-freeze/v1"
ARCHIVE_PATH = "evidence/stratified-extension-geometry-prospective-freeze-v1.json"
EXPECTED_ARCHIVE_SHA256 = "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"
EXPECTED_REPORT_DIGEST = "57dbc04bc120613c9e45ab3620f8c635edf03520df7cddab25c4f767b59086ff"
PINS = (
    ("evidence/stratified-extension-geometry-charter-v1.json", "1ae75413b99fffe03ad4c4f9d4b58cf845d340860dc3153fa21f40c388835493"),
    ("evidence/stratified-extension-geometry-source-model-contract-v1.json", "3c06a794288032b3090d7eb3dd6e91820b0e5253de7d0ef71421713d36460b18"),
    ("work-1614.md", "d8d9ae8e0443341e420d69ec00cb507d4b5d89350cf1cc7cb344ddea51142083"),
    ("evidence/transverse-extension-promoted-grammar-v1.json", "53d82a8544d0ae62f6a001e1edeac73d889cb17312ad7126bc1cfbe28ff081fa"),
    ("evidence/transverse-extension-promoted-atlas-v1.json", "ba2296510ed02bfacca032ecdaa6afa85fb5fd3813796333fd6fccfe9cda1eea"),
)
TARGETS = (
    "D1-orbit-stabilizer-strata", "D2-tangent-complex-cohomology",
    "D3-Kodaira-Spencer-Ext-framing", "D4-Rees-valuation-ledger",
    "D5-intrinsic-versus-framed-verdict", "B1-Mbar04-tropical-charts",
    "B2-node-normal-rescaling", "B3-normal-Ext-torsor",
    "B4-six-transform-orientation-test", "B5-mutation-adapter-or-obstruction",
    "B6-overlap-monodromy-coherence", "M1-minimum-nodal-energy",
    "M2-relation-penalty-Kahler-graph", "M3-scalar-moment-test",
    "M4-framed-noncommutative-lift", "M5-five-lineage-ports",
    "M6-canonical-metric-boundary", "F1-global-Jordan-convergence",
    "F2-sharp-Jordan-asymptotic", "F3-product-Lyapunov-strata",
    "F4-metric-Core-adapter", "F5-fixed-algebraic-residual",
    "F6-coupled-flow-boundary", "X1-common-stratified-packet",
    "X2-universality-test", "X3-five-source-consequences",
)
HOSTILES = (
    "A2-split-stratum", "A2-nonsplit-stratum", "dual-number-gauge-direction",
    "same-first-jet-different-second-order", "valued-strict-hidden",
    "valued-wall-visible", "valued-below-wall-invalid", "crossratio-0-1-infinity",
    "odd-permutation", "reversed-A2-orientation", "independent-node-rescaling",
    "node-loop", "scalar-moment-blindness", "two-lifts-one-scalar",
    "zero-smoothing", "nonzero-smoothing", "coupled-nonnormal-outside-product",
    "fixed-extension-under-metric-decay",
)
QUERIES = (
    "A2-deformation-normal-Ext-Rees", "cross-ratio-node-framing-torsor",
    "permutation-mutation-monodromy", "nodal-metric-moment-residual",
    "Jordan-product-Lyapunov-Core", "stratified-deformation-common-packet",
    "source-interface-consequence-map",
)
OPERATIONS = (
    "relative-fold", "residual-transfer", "Rees-associated-graded",
    "response-jet", "quotient-stack-tangent", "rank-skipping-incidence",
    "mutation-derived-transport", "Cech-overlap", "monodromy",
    "guarded-factorization", "relation-penalty-graph", "Lyapunov-comparison",
)


def payload() -> dict:
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "stratified-extension-geometry-prospective-freeze.md").read_text()
    codes = tuple(target.split("-")[0] for target in TARGETS)
    checks = {
        "five_pins_exact": all(row["exact"] for row in pins),
        "twenty_six_native_targets": len(TARGETS) == 26,
        "eighteen_hostile_controls": len(HOSTILES) == 18,
        "seven_frozen_queries": len(QUERIES) == 7,
        "twelve_allowed_operations": len(OPERATIONS) == 12,
        "target_table_complete": sum(any(line.startswith(f"| {code} |") for code in codes) for line in text.splitlines()) == 26,
        "sharp_obstruction_closes_target": "sharp obstruction" in text,
        "search_zero_authority": "zero theorem\nauthority" in text,
        "targets_immutable": "no target may be edited" in text,
        "alternatives_retained": "all\nalternative proof and obstruction paths remain" in text,
        "historical_replays_zero": "No historical Work is replayed" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "targets": TARGETS, "hostile_controls": HOSTILES,
        "queries": QUERIES, "allowed_search_operations": OPERATIONS,
        "grammar_size_at_freeze": 488,
        "atlas_at_freeze": {"nodes": 459, "edges": 965, "higher_cells": 254, "residuals": 209},
        "authority": "search ranks and retains; only named proof or scoped obstruction promotes",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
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
        "twenty-six-targets-and-eighteen-hostiles-frozen-before-stratified-extension-results", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
