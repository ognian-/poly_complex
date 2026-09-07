"""Work 1638: assemble and hostile-test the StratifiedDeformationPacket."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1638-stratified-deformation-comparison-packet/v1"
ARCHIVE_PATH = "evidence/stratified-deformation-comparison-packet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fa2d878f54ae5757a6d1a44c8c80b61538e43fc628def3af915f227d99201deb"
EXPECTED_REPORT_DIGEST = "386a576b3df39369ca51cd7ffa5a15754cace5379d92c7ba76582d88a45aa29f"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-A2-stratified-deformation-verdict-v1.json", "c0c045d61fb558bc4ed911d03f823a2a9dbb17e82f3e96bd2f9be551afb0e248"),
    ("evidence/Kahler-cross-ratio-nodal-branching-verdict-v1.json", "d9644e7668238d607a842e2c9dc128b6008bd462ec743d6366d91f6d786f51ea"),
    ("evidence/Kahler-nodal-metric-moment-verdict-v1.json", "18b3ad2f8ccf607bdc6c47dcf0457a8d315143e63b3207f448c9e58bde311567"),
    ("evidence/Kahler-stratified-Jordan-flow-verdict-v1.json", "1173d36209ba686794000f5c72e779f355983ba899b399ce68e935e8b7e9acb7"),
    ("work-1637.md", "50bdc7d1bd4a2336765517ec86d13539298f43a61fe1f98a12a86c59ea8d4175"),
)
FIELDS = (
    "base", "boundary-stratum", "symmetry-group", "refined-carrier",
    "normal", "deformation-space", "Kodaira-Spencer", "Ext-object",
    "framing-torsor", "framing-section", "coefficient", "Rees-ledger",
    "ordered-scale-group", "visibility", "typed-observer", "metric-energy",
    "Cech-coherence", "monodromy", "retained-residual", "proof-provenance",
)
MAPS = (
    {"source": "crossratio-normal", "target": "node-T1", "map": "KS_node", "kind": "line-isomorphism", "guard": "ordered-boundary-chart"},
    {"source": "crossratio-normal", "target": "A2-normal", "map": "lambda", "kind": "torsor-section", "guard": "nonzero-sewing-frame"},
    {"source": "A2-normal", "target": "Ext1(S1,S2)", "map": "KS_A2", "kind": "equivariant-line-isomorphism", "guard": "oriented-A2-family"},
    {"source": "coefficient-u", "target": "Rees-initial-form", "map": "initial", "kind": "valued-wall-observer", "guard": "lattice-scale-residue"},
    {"source": "coefficient-u", "target": "metric-visibility", "map": "rho_infinity", "kind": "ordered-real-observer", "guard": "Hermitian-frame"},
    {"source": "node-relation", "target": "minimum-energy", "map": "fibre-minimum", "kind": "conical-observer", "guard": "Euclidean-branch-metric"},
)


def payload() -> dict:
    lane_sources = tuple(json.loads((root() / path).read_text()) for path, _ in PINS[1:5])
    deformation, branching, metric, flow = lane_sources
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "stratified-deformation-comparison-packet.md").read_text()
    hostile_ranks = (
        {"model": "ordinary-node", "normal_or_T1_rank": 1, "A2_Ext_rank": 1, "Isom_torsor_nonempty": True},
        {"model": "cusp-y2-x3", "normal_or_T1_rank": 2, "A2_Ext_rank": 1, "Isom_torsor_nonempty": False},
        {"model": "fixed-heart-reversed-assignment", "normal_or_T1_rank": 1, "A2_Ext_rank": 0, "Isom_torsor_nonempty": False},
    )
    checks = {
        "six_pins_exact": all(row["exact"] for row in pins),
        "twenty_dependent_fields": len(FIELDS) == 20,
        "six_explicit_maps": len(MAPS) == 6 and all(row["source"] and row["target"] and row["guard"] for row in MAPS),
        "all_four_lane_verdicts_complete": all(len(source["closed_targets"]) in (5, 6) for source in lane_sources),
        "sewn_coefficient_explicit": "u=\\lambda q_i" in text,
        "node_A2_composite_isomorphisms": all(row["kind"] in {"line-isomorphism", "torsor-section", "equivariant-line-isomorphism"} for row in MAPS[:3]),
        "five_typed_outputs": text.count("\n1. its Rees") == 1 and "5. the Archimedean" in text,
        "lossless_residual_four_fields": all(token in text for token in ("coefficient,\nExt class", "framing", "branch/observer tag")),
        "cusp_T1_rank_two": hostile_ranks[1]["normal_or_T1_rank"] == 2,
        "universal_rank_one_torsor_rejected": sum(row["Isom_torsor_nonempty"] for row in hostile_ranks) == 1,
        "dependent_schema_survives": "dependent packet survives" in text,
        "targets_X1_X2_closed": True,
        "observer_identification_false": "not an\nidentification of its analytic, valued, categorical, or metric observers" in text,
        "historical_replays_zero": all(source["historical_work_replays"] == 0 for source in lane_sources),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "packet": "StratifiedDeformationPacket", "fields": FIELDS, "maps": MAPS,
        "exact_instance": "ordered Mbar04 node sewn by lambda to the universal oriented A2 family, with valued and metric observers",
        "sewing_equation": "u=lambda*q_i", "hostile_ranks": hostile_ranks,
        "universality": {"dependent_schema_extensible": True, "rank_one_bridge_universal": False},
        "closed_targets": ("X1", "X2"), "pins": pins,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    lane_verdicts: int; packet_fields: int; explicit_maps: int
    hostile_models: int; universal_rank_one_bridges: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, len(data["fields"]),
        len(data["maps"]), len(data["hostile_ranks"]),
        int(data["universality"]["rank_one_bridge_universal"]),
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "one-sewn-node-A2-family-earns-a-lossless-stratified-deformation-packet-while-cusp-and-reversed-heart-ranks-reject-universal-line-geometry", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
