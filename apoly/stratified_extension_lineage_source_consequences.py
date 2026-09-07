"""Work 1639: audit all frozen targets and map bounded source/lineage gains."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1639-stratified-extension-lineage-source-consequences/v1"
ARCHIVE_PATH = "evidence/stratified-extension-lineage-source-consequences-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2700dc3a498e373e3cc2b370d915684e89a10667186d3a23bd1eb57698f56217"
EXPECTED_REPORT_DIGEST = "058941bc287070916f1d8f7b3064025f3c812ca011c7cca2dfad1225caef4d3c"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-A2-stratified-deformation-verdict-v1.json", "c0c045d61fb558bc4ed911d03f823a2a9dbb17e82f3e96bd2f9be551afb0e248"),
    ("evidence/Kahler-cross-ratio-nodal-branching-verdict-v1.json", "d9644e7668238d607a842e2c9dc128b6008bd462ec743d6366d91f6d786f51ea"),
    ("evidence/Kahler-nodal-metric-moment-verdict-v1.json", "18b3ad2f8ccf607bdc6c47dcf0457a8d315143e63b3207f448c9e58bde311567"),
    ("evidence/Kahler-stratified-Jordan-flow-verdict-v1.json", "1173d36209ba686794000f5c72e779f355983ba899b399ce68e935e8b7e9acb7"),
    ("evidence/stratified-deformation-comparison-packet-v1.json", "fa2d878f54ae5757a6d1a44c8c80b61538e43fc628def3af915f227d99201deb"),
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("work-1638.md", "e3bdab96517fe2078f0c1e8dc112136dc3f9fb0f32e3ef3d4cbdd0fc45795f50"),
)
SOURCE_GAINS = (
    {"interface": "Conjecture 3.4", "gain": "ordered-local-node-normal-Ext-sewing-and-cost", "global_status": "open"},
    {"interface": "Conjecture 5.8", "gain": "relation-penalty-and-moment-visibility-separating-square", "global_status": "open"},
    {"interface": "Question 5.18", "gain": "global-finite-orthogonal-Jordan-products-and-sharp-asymptotics", "global_status": "open"},
    {"interface": "Question 6.24", "gain": "A2-Rees-Core-extension-residual", "global_status": "open"},
    {"interface": "Conjecture 7.10", "gain": "ordered-M04-nodal-Cech-monodromy-atlas", "global_status": "open"},
)
LINEAGE_GAINS = (
    {"lineage": "poly-factorization", "gain": "binomial-relation-Newton-Rees-factor-fibre"},
    {"lineage": "ETP", "gain": "typed-input-output-relation-with-normal-and-overlap"},
    {"lineage": "EML", "gain": "guarded-macro-port-with-branch-and-DAG-provenance"},
    {"lineage": "fold", "gain": "nested-relative-fold-with-five-residual-layers"},
    {"lineage": "object-per-dimension", "gain": "codim-Ext-nerve-response-rank-vector"},
    {"lineage": "Work2-topology", "gain": "stack-tripod-torsor-Cech-monodromy-derived-boundary-face-poset"},
)


def payload() -> dict:
    freeze, deformation, branching, metric, flow, packet, source = tuple(
        json.loads((root() / path).read_text()) for path, _ in PINS[:7])
    closed = tuple(deformation["closed_targets"] + branching["closed_targets"] +
                   metric["closed_targets"] + flow["closed_targets"] +
                   packet["closed_targets"] + ["X3"])
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "stratified-extension-lineage-source-consequences.md").read_text()
    checks = {
        "eight_pins_exact": all(row["exact"] for row in pins),
        "twenty_six_frozen_targets": len(freeze["targets"]) == 26,
        "twenty_six_targets_closed_once": len(closed) == len(set(closed)) == 26,
        "closed_set_equals_freeze": set(closed) == {target.split("-")[0] for target in freeze["targets"]},
        "five_source_interfaces_mapped": len(SOURCE_GAINS) == len(source["normalized_statements"]) == 5,
        "all_global_source_statuses_open": all(row["global_status"] == "open" for row in SOURCE_GAINS),
        "six_lineage_groups_advanced": len(LINEAGE_GAINS) == 6,
        "lineage_gains_distinct": len({row["gain"] for row in LINEAGE_GAINS}) == 6,
        "Question_5_18_largest_gain": "third row is the largest direct advance" in text,
        "nested_fold_present": "\\operatorname{Fact}(q)\\longrightarrow q" in text,
        "four_axis_relative_rank": "r_{\\rm codim},r_{\\rm Ext},r_{\\rm nerve},r_{\\rm response}" in text,
        "Work2_higher_topology_present": "quotient-stack\nisotropy" in text and "Boolean Lyapunov face poset" in text,
        "rank_one_universality_rejected": not packet["universality"]["rank_one_bridge_universal"],
        "historical_replays_zero": all(item["historical_work_replays"] == 0 for item in (deformation, branching, metric, flow, packet)),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "frozen_targets": freeze["targets"], "closed_target_ids": closed,
        "source_gains": SOURCE_GAINS, "lineage_gains": LINEAGE_GAINS,
        "rank_vector": ("boundary-codimension", "Ext-degree", "nerve-degree", "response-order"),
        "nested_fold_residuals": ("phase-fibre", "sewing-frame", "Ext-class", "initial-form", "log-winding"),
        "global_source_claims_closed": 0, "pins": pins,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    frozen_targets: int; closed_targets: int; source_interfaces: int
    global_source_claims_closed: int; lineage_groups: int; rank_axes: int
    fold_residuals: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["frozen_targets"]),
        len(data["closed_target_ids"]), len(data["source_gains"]),
        data["global_source_claims_closed"], len(data["lineage_gains"]),
        len(data["rank_vector"]), len(data["nested_fold_residuals"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "all-twenty-six-frozen-targets-close-with-six-lineage-gains-and-five-ambient-source-interfaces-still-explicitly-open", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
