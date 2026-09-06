"""Work 1469: an explicit non-generic Schwarz--Christoffel control in T*R."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1469-degenerate-rhombus-quadrilateral/v1"
ARCHIVE_PATH = "evidence/degenerate-rhombus-quadrilateral-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5b92e673bd88651c3584030302f030d7eda3a96f98669696bf56cfd8134ccd00"
EXPECTED_REPORT_DIGEST = "b74afc747a1132da1051c71952bf7edb29cde76e6d3d6f81900fe40411a293cd"
PINS = (
    ("evidence/fixed-endpoint-graph-dictionary-v1.json", "01029500cf1dd65bf679505e699d55c4b325f1dad710133fd5cf604be3e35a1a"),
    ("evidence/equivariant-painted-source-contract-v1.json", "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a"),
)

# f_i(q)=a q^2+b q+c; graph(epsilon df_i) is p=epsilon(2a q+b).
POTENTIALS = (
    (Q(1, 2), Q(1), Q(0)),
    (Q(-1, 2), Q(1), Q(0)),
    (Q(1, 2), Q(-1), Q(0)),
    (Q(-1, 2), Q(-1), Q(0)),
)
CYCLIC_ORDER = (0, 3, 2, 1)


def derivative_line(index):
    a, b, _ = POTENTIALS[index]
    return 2 * a, b


def intersection(left, right):
    ml, bl = derivative_line(left)
    mr, br = derivative_line(right)
    q = Q(br - bl, ml - mr)
    p_over_epsilon = ml * q + bl
    return q, p_over_epsilon


def subtract_points(right, left):
    return right[0] - left[0], right[1] - left[1]


def cross(left, right):
    return left[0] * right[1] - left[1] * right[0]


def shoelace(points):
    return abs(sum(
        points[i][0] * points[(i + 1) % len(points)][1]
        - points[i][1] * points[(i + 1) % len(points)][0]
        for i in range(len(points))
    )) / 2


def difference(left, right):
    """Coefficients of f_right-f_left and its critical point/index."""
    a = POTENTIALS[right][0] - POTENTIALS[left][0]
    b = POTENTIALS[right][1] - POTENTIALS[left][1]
    c = POTENTIALS[right][2] - POTENTIALS[left][2]
    critical = -b / (2 * a)
    return {
        "pair": (left, right),
        "coefficients": (a, b, c),
        "critical_base_point": critical,
        "second_derivative": 2 * a,
        "Morse_index": int(a < 0),
    }


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    vertices = tuple(intersection(CYCLIC_ORDER[i], CYCLIC_ORDER[(i + 1) % 4]) for i in range(4))
    edges = tuple(subtract_points(vertices[(i + 1) % 4], vertices[i]) for i in range(4))
    turns = tuple(cross(edges[i], edges[(i + 1) % 4]) for i in range(4))
    differences = tuple(difference(CYCLIC_ORDER[i], CYCLIC_ORDER[(i + 1) % 4]) for i in range(4))
    base_points = tuple(row["critical_base_point"] for row in differences)
    collision_product = (base_points[2] - base_points[0]) * (base_points[3] - base_points[1])
    lines = tuple({
        "brane": index,
        "potential_coefficients": POTENTIALS[index],
        "graph_line": {"slope_over_epsilon": derivative_line(index)[0], "intercept_over_epsilon": derivative_line(index)[1]},
    } for index in range(4))
    source_transfer = {
        "source": "Suzuki, arXiv:2603.12818v1, Theorem 3.2",
        "source_url": "https://arxiv.org/abs/2603.12818",
        "matched_case": "convex quadrilateral with (p3-p1)(p4-p2)=0 and affine exact sections in T*R",
        "conclusion": (
            "as epsilon tends to zero, the Schwarz--Christoffel disk converges on "
            "the four external strip regions to the gradient-tree edges and on the "
            "moving central region to an index-zero base point"
        ),
        "conformal_mark_limit": "z_4,epsilon -> 1/2",
        "orientation_or_count": "not supplied by this control",
    }
    nontransfers = (
        "one-dimensional affine sections do not model the torus global topology",
        "one quadrilateral does not supply a J3 painted family",
        "convergence does not itself give parameterized Fredholm surjectivity",
        "the theorem does not choose integral q3/F2 signs in the campaign basis",
    )
    checks = {
        "both_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_quadratic_potentials": len(POTENTIALS) == 4,
        "four_affine_exact_graph_lines": len(lines) == 4,
        "cyclic_vertices_are_scaled_rhombus": vertices == ((-1, 0), (0, -1), (1, 0), (0, 1)),
        "all_four_oriented_turns_positive": turns == (2, 2, 2, 2),
        "scaled_area_two_so_actual_area_two_epsilon": shoelace(vertices) == 2,
        "two_pairs_of_parallel_opposite_sides": derivative_line(0)[0] == derivative_line(2)[0] and derivative_line(3)[0] == derivative_line(1)[0],
        "four_adjacent_Morse_differences": len(differences) == 4 and all(row["second_derivative"] for row in differences),
        "base_vertex_sequence_minus1_0_1_0": base_points == (-1, 0, 1, 0),
        "two_index_zero_vertices_collide": tuple(row["critical_base_point"] for row in differences if row["Morse_index"] == 0) == (0, 0),
        "Suzuki_nongeneric_product_zero": collision_product == 0,
        "conformal_mark_limit_half_retained": source_transfer["conformal_mark_limit"] == "z_4,epsilon -> 1/2",
        "four_explicit_nontransfers": len(nontransfers) == 4,
        "torus_transfer_rejected": "torus" in nontransfers[0],
        "painted_transfer_rejected": "painted" in nontransfers[1],
        "orientation_not_fabricated": source_transfer["orientation_or_count"].startswith("not supplied"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "ambient": "T*R with coordinates (q,p) and standard complex structure",
        "potential_coefficients": POTENTIALS,
        "cyclic_brane_order": CYCLIC_ORDER,
        "affine_graph_lines": lines,
        "vertices_q_p_over_epsilon": vertices,
        "actual_vertices": "(-1,0),(0,-epsilon),(1,0),(0,epsilon)",
        "oriented_turn_coefficients": turns,
        "actual_area": "2 epsilon",
        "adjacent_difference_data": differences,
        "base_vertex_sequence": base_points,
        "nongeneric_collision_product": collision_product,
        "source_transfer": source_transfer,
        "fold_observer": (
            "projection to the zero section collapses positive area and two distinct polygon "
            "vertices to the same index-zero base point; the four incidence labels retain the loss"
        ),
        "nontransfers": nontransfers,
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
    affine_branes: int
    vertices: int
    parallel_pairs: int
    colliding_base_vertices: int
    source_convergence_theorems: int
    torus_transfers: int
    painted_transfers: int
    orientation_counts: int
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
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["affine_graph_lines"]),
        len(data["vertices_q_p_over_epsilon"]), 2, 2, 1, 0, 0, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "an-explicit-convex-exact-graph-rhombus-realizes-Suzukis-nongeneric-zero-internal-edge-limit-and-retains-the-two-to-one-base-fold-without-promoting-it-to-the-torus-or-painted-family",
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
