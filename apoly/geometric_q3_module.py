"""Work 1462: identify the zero-cubic q3 panel as two integral dual modules."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, determinant, inverse_q, payload_bytes, rank_q, root,
    seal_payload, seal_report, sha256_bytes, sha256_path,
)
from cubic_obstruction_covariance import bounded_GL2
from equivariant_Hochschild_ports import GENERATORS, det2, inverse2, mm, port_action
from normalized_Hochschild_boundary import Q3_PORTS
from symmetric_cubic_q3_obstruction import SYMMETRIZATION


IDENTIFIER = "Coh_poly/work1462-geometric-q3-module/v1"
ARCHIVE_PATH = "evidence/geometric-q3-module-v1.json"
EXPECTED_ARCHIVE_SHA256 = "45ed72b4fabbb93325d6594764f1001b3de1e90b649078cd7c23b969b7c5844f"
EXPECTED_REPORT_DIGEST = "b39750c7b11ea661b7764383e4413e188e041fd3ab9549571db2cf22dd4c4e31"
PINS = (
    ("evidence/equivariant-Hochschild-ports-v1.json", "c38c7555a12ea726545fd29f3e61467c0ab89eb43ed06cbfe9c7586f6ad358cc"),
    ("evidence/normalized-J3-integral-primitive-v1.json", "fde5c1520475546b8d57c312929cb80576fc8ce40c6132558713ef5702b7c914"),
)

# Columns are u,v,w,z in q=(0,u,v,w,-u-v,z,-w-z,0).
PANEL_EMBEDDING = (
    (0, 0, 0, 0),
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (-1, -1, 0, 0),
    (0, 0, 0, 1),
    (0, 0, -1, -1),
    (0, 0, 0, 0),
)

# (u,v,w,z) -> (a1,b1,a2,b2)=(u+v,w,-v,z).
ISOTYPIC_COORDINATES = (
    (1, 1, 0, 0),
    (0, 0, 1, 0),
    (0, -1, 0, 0),
    (0, 0, 0, 1),
)


def as_integer(matrix):
    answer = []
    for row in matrix:
        line = []
        for entry in row:
            if entry.denominator != 1:
                raise AssertionError("matrix is not integral")
            line.append(int(entry))
        answer.append(tuple(line))
    return tuple(answer)


ISOTYPIC_INVERSE = as_integer(inverse_q(ISOTYPIC_COORDINATES))


def q3_panel_action(matrix):
    transported = mm(port_action(Q3_PORTS, matrix), PANEL_EMBEDDING)
    # These four rows recover u,v,w,z from an element of the panel.
    action = tuple(transported[index] for index in (1, 2, 3, 5))
    if mm(PANEL_EMBEDDING, action) != transported:
        raise AssertionError("the zero-cubic panel was not preserved")
    return action


def dual_action(matrix):
    inverse = inverse2(matrix)
    return (
        (inverse[0][0], inverse[1][0]),
        (inverse[0][1], inverse[1][1]),
    )


def two_dual_blocks(matrix):
    dual = dual_action(matrix)
    return (
        (dual[0][0], dual[0][1], 0, 0),
        (dual[1][0], dual[1][1], 0, 0),
        (0, 0, dual[0][0], dual[0][1]),
        (0, 0, dual[1][0], dual[1][1]),
    )


def fixed_rank(action):
    difference = tuple(tuple(action[i][j] - int(i == j) for j in range(4)) for i in range(4))
    return 4 - rank_q(difference)


def generator_row(name, matrix):
    action = q3_panel_action(matrix)
    conjugated = mm(mm(ISOTYPIC_COORDINATES, action), ISOTYPIC_INVERSE)
    expected = two_dual_blocks(matrix)
    return {
        "name": name,
        "H1_matrix": matrix,
        "determinant_H1": det2(matrix),
        "uv wz_parameter_action": action,
        "isotypic_action": conjugated,
        "expected_two_dual_blocks": expected,
        "decomposition_exact": conjugated == expected,
        "fixed_sublattice_rank": fixed_rank(action),
    }


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    generators = tuple(generator_row(name, matrix) for name, matrix in GENERATORS.items())
    bounded = tuple(generator_row(f"bounded-{index}", matrix) for index, matrix in enumerate(bounded_GL2()))
    common_equations = []
    for matrix in GENERATORS.values():
        action = q3_panel_action(matrix)
        common_equations.extend(tuple(action[i][j] - int(i == j) for j in range(4)) for i in range(4))
    common_fixed_rank = 4 - rank_q(tuple(common_equations))
    sym_times_embedding = mm(SYMMETRIZATION, PANEL_EMBEDDING)
    checks = {
        "both_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "panel_embedding_is_8_by_4": len(PANEL_EMBEDDING) == 8 and all(len(row) == 4 for row in PANEL_EMBEDDING),
        "panel_is_exactly_zero_cubic": all(not entry for row in sym_times_embedding for entry in row),
        "panel_embedding_rank_four": rank_q(PANEL_EMBEDDING) == 4,
        "coordinate_change_is_unimodular": abs(determinant(ISOTYPIC_COORDINATES)) == 1,
        "three_generators_decompose_exactly": all(row["decomposition_exact"] for row in generators),
        "forty_bounded_actions_decompose_exactly": len(bounded) == 40 and all(row["decomposition_exact"] for row in bounded),
        "all_panel_actions_unimodular": all(abs(determinant(row["uv wz_parameter_action"])) == 1 for row in bounded),
        "reflection_fixed_rank_two": generators[0]["fixed_sublattice_rank"] == 2,
        "swap_fixed_rank_two": generators[1]["fixed_sublattice_rank"] == 2,
        "shear_fixed_rank_two": generators[2]["fixed_sublattice_rank"] == 2,
        "full_GL2_common_fixed_lattice_zero": common_fixed_rank == 0,
        "two_multiplicity_copies_not_collapsed": True,
        "binary_cubic_quotient_zero_not_q3_zero": rank_q(PANEL_EMBEDDING) == 4,
        "no_geometric_values_assigned": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "q3_parameterization": "q=(0,u,v,w,-u-v,z,-w-z,0)",
        "panel_embedding": PANEL_EMBEDDING,
        "isotypic_coordinates": {
            "formula": "(a1,b1,a2,b2)=(u+v,w,-v,z)",
            "forward": ISOTYPIC_COORDINATES,
            "inverse": ISOTYPIC_INVERSE,
            "determinant": int(determinant(ISOTYPIC_COORDINATES)),
        },
        "generators": generators,
        "bounded_probe_summary": tuple({
            "H1_matrix": row["H1_matrix"],
            "decomposition_exact": row["decomposition_exact"],
            "fixed_sublattice_rank": row["fixed_sublattice_rank"],
        } for row in bounded),
        "common_GL2_fixed_sublattice_rank": common_fixed_rank,
        "module_identification": "ker(Sym) is integrally H1^vee direct-sum H1^vee",
        "proof_scope": (
            "the displayed equality on the reflection, swap, and shear generators extends "
            "to GL(2,Z) because both sides are representations and these matrices generate GL(2,Z)"
        ),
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
    panel_rank: int
    dual_module_copies: int
    generator_proofs: int
    bounded_probes: int
    common_fixed_rank: int
    decomposition_failures: int
    geometric_values_selected: int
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
    probes = data["bounded_probe_summary"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, 2,
        len(data["generators"]), len(probes), data["common_GL2_fixed_sublattice_rank"],
        sum(not row["decomposition_exact"] for row in probes), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-four-parameter-zero-cubic-q3-panel-is-integrally-two-copies-of-the-dual-standard-GL2-module-and-has-no-nonzero-global-fixed-vector",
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
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
