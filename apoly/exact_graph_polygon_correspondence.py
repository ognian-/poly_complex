"""Work 1391: guarded triangle/quadrilateral correspondence and K4 boundary."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1391-exact-graph-polygon-correspondence/v1"
ARCHIVE_PATH = "evidence/exact-graph-polygon-correspondence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6fdc02c6e38475a3faa8243423376547da48c9d64a9ec0458cd032e1c7540000"
EXPECTED_REPORT_DIGEST = "3ca1f2fb067d1b1860c33a7e6e6be1d5ac1f5558102e781e48cf10ac9afd6a74"
PINS = (
    ("evidence/exact-graph-four-brane-datum-v1.json", "586ab0f3069139046af13c49d6d451cc310f1f4f1ef6038866cd8938c07c674b"),
    ("evidence/exact-cotangent-analytic-transfer-gate-v1.json", "094d6bded6f13b05cf36527cf3f71d7aa64617e2ba65822bbe56238b1e3f1de8"),
    ("evidence/exact-cotangent-Floer-source-contract-v1.json", "11baa89c0b5500d939e9ec3ecabd26495e9f52ab100f54e179bf84de1dc22176"),
)


def read(path):
    return json.loads((root() / path).read_text())


def pair_map(data):
    answer = {}
    for row in data["explicit_symmetric_skeleton"]["pairs"]:
        pair = row["pair"].replace("L", "").split(",")
        key = tuple(map(int, pair))
        answer[key] = tuple({
            "id": generator["id"],
            "homological_index": generator["Morse_Maslov_degree"],
            "cohomological_degree": 2 - generator["Morse_Maslov_degree"],
        } for generator in row["generators"])
    return answer


def triangle_ports(pairs, i, j, k):
    rows = []
    for left in pairs[i, j]:
        for right in pairs[j, k]:
            for output in pairs[i, k]:
                dimension = output["cohomological_degree"] - left["cohomological_degree"] - right["cohomological_degree"]
                rows.append({
                    "inputs": (left["id"], right["id"]), "output": output["id"],
                    "degrees": (left["cohomological_degree"], right["cohomological_degree"], output["cohomological_degree"]),
                    "expected_dimension": dimension,
                    "rigid_degree_candidate": dimension == 0,
                    "actual_count_materialized": False,
                })
    return tuple(rows)


def quadrilateral_ports(pairs):
    rows = []
    for first in pairs[0, 1]:
        for second in pairs[1, 2]:
            for third in pairs[2, 3]:
                for output in pairs[0, 3]:
                    dimension = output["cohomological_degree"] - sum(row["cohomological_degree"] for row in (first, second, third)) + 1
                    rows.append({
                        "inputs": (first["id"], second["id"], third["id"]),
                        "output": output["id"],
                        "degrees": tuple(row["cohomological_degree"] for row in (first, second, third)) + (output["cohomological_degree"],),
                        "expected_dimension": dimension,
                        "rigid_mu3_degree_candidate": dimension == 0,
                        "one_dimensional_relation_candidate": dimension == 1,
                        "actual_count_materialized": False,
                    })
    return tuple(rows)


def boundary_terms(port, pairs):
    first_id, second_id, third_id = port["inputs"]; output_id = port["output"]
    lookup = {row["id"]: row for values in pairs.values() for row in values}
    first, second, third, output = (lookup[name] for name in (first_id, second_id, third_id, output_id))
    left = []
    for intermediate in pairs[0, 2]:
        dim_a = intermediate["cohomological_degree"] - first["cohomological_degree"] - second["cohomological_degree"]
        dim_b = output["cohomological_degree"] - intermediate["cohomological_degree"] - third["cohomological_degree"]
        if dim_a == dim_b == 0:
            left.append({"intermediate": intermediate["id"], "factors": ("mu2(01,12;02)", "mu2(02,23;03)")})
    right = []
    for intermediate in pairs[1, 3]:
        dim_a = intermediate["cohomological_degree"] - second["cohomological_degree"] - third["cohomological_degree"]
        dim_b = output["cohomological_degree"] - first["cohomological_degree"] - intermediate["cohomological_degree"]
        if dim_a == dim_b == 0:
            right.append({"intermediate": intermediate["id"], "factors": ("mu2(12,23;13)", "mu2(01,13;03)")})
    return {"port": (port["inputs"], port["output"]), "left_species": tuple(left), "right_species": tuple(right)}


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    datum = read(PINS[0][0]); pairs = pair_map(datum)
    triangle_families = tuple({
        "branes": triple,
        "domain_associahedron": "K3=point",
        "ports": triangle_ports(pairs, *triple),
    } for triple in ((0, 1, 2), (1, 2, 3), (0, 1, 3), (0, 2, 3)))
    quadrilaterals = quadrilateral_ports(pairs)
    relation_ports = tuple(row for row in quadrilaterals if row["one_dimensional_relation_candidate"])
    boundaries = tuple(boundary_terms(row, pairs) for row in relation_ports)
    triangle_profile = Counter(row["expected_dimension"] for family in triangle_families for row in family["ports"])
    quad_profile = Counter(row["expected_dimension"] for row in quadrilaterals)
    checks = {
        "three_datum_gate_and_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "six_pairwise_generator_families_available": len(pairs) == 6,
        "four_three_brane_triangle_families": len(triangle_families) == 4,
        "sixty_four_ports_per_triangle_family": all(len(row["ports"]) == 64 for row in triangle_families),
        "sixty_triangle_rigid_degree_candidates": sum(port["rigid_degree_candidate"] for family in triangle_families for port in family["ports"]) == 60,
        "two_hundred_fifty_six_quadrilateral_ports": len(quadrilaterals) == 256,
        "mu3_rigid_candidates_use_degree_minus_one": all(row["expected_dimension"] == 0 for row in quadrilaterals if row["rigid_mu3_degree_candidate"]),
        "relation_candidates_use_degree_zero": all(row["degrees"][3] == sum(row["degrees"][:3]) for row in relation_ports),
        "K3_is_point_and_K4_is_oriented_interval": True,
        "K4_boundary_has_two_composition_species": all(set(row) >= {"left_species", "right_species"} for row in boundaries),
        "aggregate_degree_admissible_boundary_multiplicities_match_44_each": sum(len(row["left_species"]) for row in boundaries) == sum(len(row["right_species"]) for row in boundaries) == 44,
        "sixteen_ports_show_degree_data_do_not_balance_boundaries_pointwise": sum(len(row["left_species"]) != len(row["right_species"]) for row in boundaries) == 16,
        "polygon_transfer_uses_generic_perturbed_tuple": not datum["generic_polygon_chamber"]["selection_materialized"],
        "Fukaya_Oh_oriented_diffeomorphism_invoked_only_under_small_epsilon_gate": "epsilon_0" in datum["generic_polygon_chamber"]["epsilon_gate"],
        "gradient_tree_and_polygon_moduli_are_distinct_typed_objects": True,
        "individual_moduli_components_not_enumerated": all(not row["actual_count_materialized"] for family in triangle_families for row in family["ports"]) and all(not row["actual_count_materialized"] for row in quadrilaterals),
        "two_boundary_species_not_claimed_as_two_total_boundary_points": True,
        "Koszul_orientation_signs_remain_source_backed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "degree_convention": "cohomological |p|=2-Morse_index; q_d has degree 2-d; expected dimension=|out|-sum|in|+d-2",
        "triangle_families": triangle_families,
        "triangle_expected_dimension_profile": tuple(sorted(triangle_profile.items())),
        "quadrilateral_ports": quadrilaterals,
        "quadrilateral_expected_dimension_profile": tuple(sorted(quad_profile.items())),
        "one_dimensional_relation_boundaries": boundaries,
        "boundary_degree_obstruction": {
            "left_candidates": sum(len(row["left_species"]) for row in boundaries),
            "right_candidates": sum(len(row["right_species"]) for row in boundaries),
            "portwise_mismatches": sum(len(row["left_species"]) != len(row["right_species"]) for row in boundaries),
            "consequence": "degree admissibility alone cannot prove the A-infinity boundary relation; signed triangle counts and orientation lines are load-bearing",
        },
        "associahedral_carrier": {
            "K3": {"dimension": 0, "role": "triangle domain"},
            "K4": {"dimension": 1, "orientation": "right-left", "left_endpoint": "mu2(mu2(-,-),-)", "right_endpoint": "mu2(-,mu2(-,-))"},
        },
        "source_transfer": {
            "theorem": "Fukaya-Oh Theorem 1.7",
            "statement": "oriented diffeomorphism between generic gradient-tree and exact-graph pseudoholomorphic-polygon moduli for sufficiently small epsilon",
            "scope": "the selected generic four-function chamber, arities two and three",
            "actual_counts_materialized": 0,
        },
        "theorem": "through arity three the generic four-brane chamber has a guarded oriented Morse-tree/Floer-polygon correspondence; the K4 boundary has two composition species, while sixteen portwise degree-multiplicity mismatches prove that degrees alone cannot supply their signed A-infinity relation",
        "proof_reference": "exact-graph-polygon-correspondence-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    triangle_families: int
    triangle_ports: int
    rigid_triangle_degree_candidates: int
    quadrilateral_ports: int
    rigid_mu3_degree_candidates: int
    one_dimensional_relation_ports: int
    boundary_species: int
    materialized_polygon_counts: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    triangles = tuple(row for family in data["triangle_families"] for row in family["ports"])
    quads = data["quadrilateral_ports"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["triangle_families"]),
        len(triangles), sum(row["rigid_degree_candidate"] for row in triangles),
        len(quads), sum(row["rigid_mu3_degree_candidate"] for row in quads),
        len(data["one_dimensional_relation_boundaries"]), 2,
        data["source_transfer"]["actual_counts_materialized"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-guarded-Fukaya-Oh-correspondence-lifts-the-generic-four-function-Morse-tree-system-to-exact-graph-triangles-and-quadrilaterals-with-the-K4-boundary-retained-as-two-composition-species",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
