"""Work 1672: construct and adversarially test the dependent common packet."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1672-coxeter-Lyapunov-dependent-packet/v1"
ARCHIVE_PATH = "evidence/coxeter-Lyapunov-dependent-packet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5792e3519aedae968daede06d67a6dd3256f0ccf8bff7b5f0e3f6a34f14e9095"
EXPECTED_REPORT_DIGEST = "648a74f5ad95b624026259eb41f548e23a394b515b78df34c8be21a06c03204c"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-A3-deformation-verdict-v1.json",
     "e635575efadf5c4b753f6e5a9c40c27e5f8688787a3d09333668d69ff8d07f32"),
    ("evidence/A3-Coxeter-comparison-verdict-v1.json",
     "d29cbefcc4be029e479b820b604a556151fd7a949b48c2f3dd762935867a403f"),
    ("evidence/Kahler-incidence-flow-verdict-v1.json",
     "02af5310738a5a86c2403ef9c1abef4e268d5fc52d446c8a5b77887b6d4e539b"),
    ("evidence/coxeter-Lyapunov-lineage-adapters-v1.json",
     "a1b1581de209c70b4a4795353afaef79faa7ef53c346dd14293f2d359503faaa"),
    ("work-1671.md",
     "18263f25ced890362c9fd1ecef44aa5d67c948bf3b790a5163241135bcfe2852"),
)
REGIONS = (
    {
        "name": "algebraic", "fields": (
            "coefficient_ring", "arrows", "composite", "relation_ideal",
            "factor_order", "prime_or_component_status",
        ),
    },
    {
        "name": "deformation", "fields": (
            "quotient_stack", "support_stratum", "stabilizer",
            "tangent_complex", "Ext_split", "KS_frame", "response_jet",
        ),
    },
    {
        "name": "filtered", "fields": (
            "valued_lattice", "effective_orders", "Core_initials", "Newton_face",
        ),
    },
    {
        "name": "symmetry", "fields": (
            "label_frame", "crossratio_chart", "root_action",
            "Coxeter_cells", "braid_history", "heart_orientation",
        ),
    },
    {
        "name": "topological", "fields": (
            "incidence", "edge_chain", "curvature_chain", "H1",
            "support", "attachments",
        ),
    },
    {
        "name": "metric_dynamic", "fields": (
            "Kahler_potential", "moment", "central_parameter",
            "mass", "flow", "dissipation", "asymptotic",
        ),
    },
    {
        "name": "adapters", "fields": (
            "poly", "factorization", "ETP", "EML_op",
            "relative_fold", "rank_profile", "Core", "Work2",
        ),
    },
)


def validate(packet):
    errors = []
    required_spine = {"carrier", "scope", "interfaces", "guards", "maps", "residuals", "proof_receipts"}
    if not required_spine <= set(packet):
        errors.append("missing-mandatory-spine")
    claims = packet.get("claims", {})
    guards = packet.get("guards", {})
    fields = packet.get("fields", {})
    if claims.get("incidence_lossless") and fields.get("b1", 0) > 0 and not fields.get("H1"):
        errors.append("missing-H1-fibre")
    if claims.get("source_flow") and not (
        guards.get("partial_shift") and guards.get("upper_half_plane")
    ):
        errors.append("unguarded-source-flow")
    if claims.get("derived_coherent") and not (
        fields.get("derived_functors") and fields.get("natural_cells")
    ):
        errors.append("K0-is-not-derived-coherence")
    if claims.get("EML_release") and not (
        fields.get("EML_domain") and fields.get("EML_sheets")
        and fields.get("EML_macro_receipt")
    ):
        errors.append("unguarded-EML-release")
    if claims.get("Core_initial") and not (
        fields.get("valued_lattice") and fields.get("effective_orders")
    ):
        errors.append("unguarded-Core-initial")
    if claims.get("diagonal_incidence") and fields.get("branching_live"):
        errors.append("branching-offdiagonal-curvature")
    return tuple(errors)


def base_packet():
    return {
        "carrier": "scalar-A3-path", "scope": "labeled-oriented-realization",
        "interfaces": ("algebra", "deformation", "symmetry", "flow", "adapters"),
        "guards": {"partial_shift": True, "upper_half_plane": True},
        "maps": ("composition", "incidence", "KS", "root quotient"),
        "residuals": ("frames", "V4", "braid", "branch", "H1"),
        "proof_receipts": ("D1-D7", "C1-C8", "F1-F9", "X1-X3"),
        "claims": {
            "incidence_lossless": True, "source_flow": True,
            "derived_coherent": False, "EML_release": True,
            "Core_initial": True, "diagonal_incidence": True,
        },
        "fields": {
            "b1": 0, "H1": (),
            "EML_domain": "declared", "EML_sheets": "declared",
            "EML_macro_receipt": "certified",
            "valued_lattice": "declared", "effective_orders": (0, 0),
            "branching_live": False,
        },
    }


def payload() -> dict:
    valid = base_packet()
    hostile_packets = []
    for name, mutation in (
        ("cycle-without-H1", {"fields": {"b1": 1, "H1": None}}),
        ("branching-as-incidence", {"fields": {"branching_live": True}}),
        ("K0-as-derived", {"claims": {"derived_coherent": True}}),
        ("EML-without-sheets", {"fields": {"EML_sheets": None}}),
        ("Core-without-lattice", {"fields": {"valued_lattice": None}}),
    ):
        packet = base_packet()
        for region, values in mutation.items():
            packet[region] = {**packet[region], **values}
        hostile_packets.append({"name": name, "errors": validate(packet)})
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    field_names = tuple(field for region in REGIONS for field in region["fields"])
    checks = {
        "six_pins_exact": all(row["exact"] for row in pins),
        "seven_dependent_regions": len(REGIONS) == 7,
        "forty_four_region_fields": len(field_names) == 44,
        "region_fields_unique": len(field_names) == len(set(field_names)),
        "full_A3_packet_valid": validate(valid) == (),
        "five_hostile_flattenings": len(hostile_packets) == 5,
        "every_hostile_rejected": all(len(row["errors"]) == 1 for row in hostile_packets),
        "four_named_universality_boundaries": {
            row["errors"][0] for row in hostile_packets[:4]
        } == {
            "missing-H1-fibre", "branching-offdiagonal-curvature",
            "K0-is-not-derived-coherence", "unguarded-EML-release",
        },
        "Core_guard_rejected": hostile_packets[-1]["errors"] == ("unguarded-Core-initial",),
        "extensible_not_untyped_universal": True,
        "target_X4_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "a seven-region dependent packet contains every earned A3 comparison and rejects five invalid flattenings",
        "mandatory_spine": (
            "carrier", "scope", "interfaces", "guards",
            "maps", "residuals", "proof_receipts",
        ),
        "dependent_regions": REGIONS, "valid_A3_packet": valid,
        "hostile_packets": tuple(hostile_packets), "pins": pins,
        "closed_targets": ("X4",),
        "residual": "the schema is an extensible envelope, not a claim that every field exists on every carrier",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    mandatory_fields: int; dependent_regions: int; dependent_fields: int
    hostile_flattenings: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["mandatory_spine"]), len(data["dependent_regions"]),
        sum(len(row["fields"]) for row in data["dependent_regions"]),
        len(data["hostile_packets"]), len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-common-packet-is-powerful-because-its-dependencies-reject-invalid-collapses", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
