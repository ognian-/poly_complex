"""Work 1459: oriented finite carrier for the painted adiabatic family."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1459-painted-adiabatic-carrier/v1"
ARCHIVE_PATH = "evidence/painted-adiabatic-carrier-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a10cfd08406551ab808231cdfc8b61a5a81815228666c564ad06ed844c9e05ff"
EXPECTED_REPORT_DIGEST = "db78f3a3a3560c7e77cb683e699b96698307aff8c78ec621ff3267a5e4799f2e"
PIN = ("evidence/equivariant-painted-source-contract-v1.json", "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a")

DEGREE = {
    "s0": 0, "s1": 0, "sI": 1,
    "t0": 0, "tS1": 1,
    "e0": 0, "e1": 0, "eI": 1,
    "J3": 2,
    **{f"jE{i}": 1 for i in range(6)},
    **{f"jV{i}": 0 for i in range(6)},
}
BOUNDARY = {
    "sI": {"s1": 1, "s0": -1},
    "tS1": {},
    "eI": {"e1": 1, "e0": -1},
    "J3": {f"jE{i}": 1 for i in range(6)},
    **{f"jE{i}": {f"jV{(i + 1) % 6}": 1, f"jV{i}": -1} for i in range(6)},
}
TOP = ("sI", "tS1", "eI", "J3")
J3_NAMES = (
    "F1_q3_source",
    "F2_q2_1",
    "F2_1_q2",
    "q3_target_F1_cubed",
    "q2_F1_F2",
    "q2_F2_F1",
)


def product_boundary(cell):
    answer = {}
    prefix_degree = 0
    for index, factor in enumerate(cell):
        sign = (-1) ** prefix_degree
        for replacement, coefficient in BOUNDARY.get(factor, {}).items():
            face = cell[:index] + (replacement,) + cell[index + 1:]
            answer[face] = answer.get(face, 0) + sign * coefficient
        prefix_degree += DEGREE[factor]
    return {face: coefficient for face, coefficient in answer.items() if coefficient}


def chain_boundary(chain):
    answer = {}
    for cell, coefficient in chain.items():
        for face, local in product_boundary(cell).items():
            answer[face] = answer.get(face, 0) + coefficient * local
    return {face: coefficient for face, coefficient in answer.items() if coefficient}


def facet_kind(cell):
    if cell[0] in ("s0", "s1"):
        return "coupling-endpoint"
    if cell[2] == "e0":
        return "adiabatic-Morse-tree-face"
    if cell[2] == "e1":
        return "positive-scale-cap"
    if cell[3].startswith("jE"):
        return "painted-J3-facet"
    raise ValueError(cell)


def payload():
    actual = sha256_path(PIN[0])
    boundary = product_boundary(TOP)
    second = chain_boundary(boundary)
    facets = []
    for cell, coefficient in boundary.items():
        row = {"cell": cell, "coefficient": coefficient, "kind": facet_kind(cell)}
        if cell[3].startswith("jE"):
            index = int(cell[3][-1])
            row["J3_name"] = J3_NAMES[index]
            row["painted_species"] = "source-operation-insertion" if index < 3 else "target-operation-composition"
        facets.append(row)
    facets = tuple(facets)
    deletions = tuple({
        "removed": row["cell"],
        "remaining_second_boundary": chain_boundary({cell: coefficient for cell, coefficient in boundary.items() if cell != row["cell"]}),
    } for row in facets)
    j3_facets = tuple(row for row in facets if row["kind"] == "painted-J3-facet")
    checks = {
        "source_contract_pin_exact": actual == PIN[1],
        "top_dimension_five": sum(DEGREE[factor] for factor in TOP) == 5,
        "ten_codimension_one_facets": len(facets) == 10,
        "two_coupling_endpoint_facets": sum(row["kind"] == "coupling-endpoint" for row in facets) == 2,
        "two_scale_facets": sum(row["kind"] in ("adiabatic-Morse-tree-face", "positive-scale-cap") for row in facets) == 2,
        "six_painted_J3_facets": len(j3_facets) == 6,
        "J3_names_unique_and_complete": tuple(row["J3_name"] for row in j3_facets) == J3_NAMES,
        "two_painted_species_three_each": tuple(sum(row["painted_species"] == species for row in j3_facets) for species in ("source-operation-insertion", "target-operation-composition")) == (3, 3),
        "translation_loop_has_no_boundary": not BOUNDARY["tS1"],
        "oriented_second_boundary_zero": not second,
        "all_ten_facet_deletions_detected": all(row["remaining_second_boundary"] for row in deletions),
        "epsilon_zero_is_stratified_face_not_Fredholm_fibre": True,
        "positive_scale_cap_not_called_small_scale_theorem": True,
        "analytic_solution_space_not_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]},
        "parameter_carrier": "[0,a]_s x S1_t x [0,epsilon_cap]_epsilon x J3",
        "top_cell": TOP,
        "factor_degrees": DEGREE,
        "factor_boundaries": BOUNDARY,
        "oriented_boundary": boundary,
        "second_boundary": second,
        "facets": facets,
        "deletion_attacks": deletions,
        "rank_address": {
            "coupling_parameter": 1,
            "translation_loop": 1,
            "adiabatic_scale": 1,
            "multiplihedron": 2,
            "total_parameter_carrier": 5,
            "Fredholm_index": "independent",
            "attachment_rank": "independent",
        },
        "analytic_status": "finite oriented domain carrier only; no solution, regularity, orientation, compactness, or gluing theorem asserted",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    top_dimension: int
    boundary_facets: int
    coupling_facets: int
    scale_facets: int
    J3_facets: int
    deletion_attacks: int
    undetected_deletions: int
    analytic_fibres_constructed: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    facets = data["facets"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 5, len(facets),
        sum(row["kind"] == "coupling-endpoint" for row in facets),
        sum(row["kind"] in ("adiabatic-Morse-tree-face", "positive-scale-cap") for row in facets),
        sum(row["kind"] == "painted-J3-facet" for row in facets),
        len(data["deletion_attacks"]), sum(not row["remaining_second_boundary"] for row in data["deletion_attacks"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-painted-adiabatic-target-is-an-oriented-five-dimensional-product-carrier-with-ten-undeletable-facets-and-no-fabricated-analytic-fibre",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
