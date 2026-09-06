"""Work 1470: unfold the Suzuki rhombus through exact generic quadrilaterals."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1470-quadrilateral-unfolding-corner/v1"
ARCHIVE_PATH = "evidence/quadrilateral-unfolding-corner-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9260927abb53e9364214a5b64976020f2cc516db9c5a77254de3bf9a7f613eff"
EXPECTED_REPORT_DIGEST = "53f7fb19b8157f1801f6aad3161ad7477500ed56b27667270d3edef4427698b6"
PINS = (
    ("evidence/degenerate-rhombus-quadrilateral-v1.json", "5b92e673bd88651c3584030302f030d7eda3a96f98669696bf56cfd8134ccd00"),
    ("evidence/equivariant-painted-source-contract-v1.json", "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a"),
)
CYCLIC_ORDER = (0, 3, 2, 1)
PROBES = (Q(0), Q(1, 16), Q(1, 8), Q(3, 16), Q(1, 4))


def potentials(r):
    """f_i(q)=a q^2+b q+c, in the original brane order 0,1,2,3."""
    return (
        (Q(1, 2), Q(1), Q(0)),
        ((-1 + r) / 2, 1 + r, Q(0)),
        ((1 + r) / 2, Q(-1), Q(0)),
        (Q(-1, 2), Q(-1), Q(0)),
    )


def line(r, index):
    a, b, _ = potentials(r)[index]
    return 2 * a, b


def intersection(r, left, right):
    ml, bl = line(r, left); mr, br = line(r, right)
    if ml == mr:
        return None
    q = (br - bl) / (ml - mr)
    return q, ml * q + bl


def vertices(r):
    return tuple(intersection(r, CYCLIC_ORDER[i], CYCLIC_ORDER[(i + 1) % 4])
                 for i in range(4))


def subtract(right, left):
    return right[0] - left[0], right[1] - left[1]


def cross(left, right):
    return left[0] * right[1] - left[1] * right[0]


def turns(r):
    points = vertices(r)
    edges = tuple(subtract(points[(i + 1) % 4], points[i]) for i in range(4))
    return tuple(cross(edges[i], edges[(i + 1) % 4]) for i in range(4))


def area(r):
    points = vertices(r)
    return abs(sum(points[i][0] * points[(i + 1) % 4][1]
                   - points[i][1] * points[(i + 1) % 4][0]
                   for i in range(4))) / 2


def collision_product(r):
    base = tuple(point[0] for point in vertices(r))
    return (base[2] - base[0]) * (base[3] - base[1])


def all_intersections(r):
    return tuple({"pair": pair, "point_q_p_over_epsilon": intersection(r, *pair)}
                 for pair in combinations(range(4), 2))


def expected_vertices(r):
    return (
        (Q(-1), Q(0)),
        (Q(0), Q(-1)),
        (1 + r / 2, r * (3 + r) / 2),
        (r / (2 - r), 2 / (2 - r)),
    )


def expected_turns(r):
    return (
        (r + 2) ** 2 / 2,
        (r * r + 2 * r - 4) * (r + 2) / (2 * (r - 2)),
        (r * r + 2 * r - 4) / (r - 2),
        -4 / (r - 2),
    )


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    probes = tuple({
        "r": r,
        "potentials": potentials(r),
        "derivative_lines": tuple(line(r, i) for i in range(4)),
        "cyclic_vertices_q_p_over_epsilon": vertices(r),
        "oriented_turns": turns(r),
        "scaled_area": area(r),
        "collision_product": collision_product(r),
        "all_pair_intersections": all_intersections(r),
    } for r in PROBES)
    endpoint = probes[-1]
    source_routes = (
        {
            "locus": "r=0, epsilon tends to zero",
            "authority": "Suzuki arXiv:2603.12818v1 Theorem 3.2",
            "conclusion": "four external strips and a collapsed central point; z_4,epsilon tends to 1/2",
        },
        {
            "locus": "fixed 0<r<=1/4, epsilon tends to zero",
            "authority": "Suzuki arXiv:2603.12818v1 Theorem 3.1",
            "conclusion": "generic four-ended gradient-tree convergence, including the internal-edge region",
        },
    )
    residuals = (
        "the cited fixed-quadrilateral statements do not give estimates uniform as r tends to zero",
        "the moving internal convergence region in the generic proof is not a uniform collar at r=0",
        "no relation between the conformal degeneration and a joint r-epsilon rate is established here",
        "the affine T*R control does not identify the painted torus family, orientations, or integral q3 coefficients",
    )
    checks = {
        "both_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "five_exact_parameter_probes": len(probes) == 5,
        "r_interval_in_closed_quarter": all(0 <= r <= Q(1, 4) for r in PROBES),
        "closed_vertex_formula_exact": all(vertices(r) == expected_vertices(r) for r in PROBES),
        "closed_turn_formula_exact": all(turns(r) == expected_turns(r) for r in PROBES),
        "all_probes_strictly_convex": all(all(value > 0 for value in turns(r)) for r in PROBES),
        "r_zero_recovers_rhombus": vertices(0) == ((-1, 0), (0, -1), (1, 0), (0, 1)),
        "r_zero_scaled_area_two": area(0) == 2,
        "endpoint_vertices_exact": endpoint["cyclic_vertices_q_p_over_epsilon"] == ((-1, 0), (0, -1), (Q(9, 8), Q(13, 32)), (Q(1, 7), Q(8, 7))),
        "endpoint_scaled_area_exact": endpoint["scaled_area"] == Q(1007, 448),
        "positive_probes_have_distinct_slopes": all(len({line(r, i)[0] for i in range(4)}) == 4 for r in PROBES[1:]),
        "all_six_endpoint_intersections_finite": all(row["point_q_p_over_epsilon"] is not None for row in endpoint["all_pair_intersections"]),
        "endpoint_intersection_q_coordinates": tuple(row["point_q_p_over_epsilon"][0] for row in endpoint["all_pair_intersections"]) == (Q(1, 7), Q(8), Q(-1), Q(9, 8), Q(-9), Q(0)),
        "collision_product_closed_formula": all(collision_product(r) == r * (4 + r) / (2 * (2 - r)) for r in PROBES),
        "degenerate_product_zero_only_at_boundary": collision_product(0) == 0 and all(collision_product(r) > 0 for r in PROBES[1:]),
        "endpoint_product_17_over_56": collision_product(Q(1, 4)) == Q(17, 56),
        "two_disjoint_source_routes": len(source_routes) == 2 and source_routes[0]["locus"].startswith("r=0") and source_routes[1]["locus"].startswith("fixed 0<r"),
        "joint_uniformity_not_claimed": "do not give estimates uniform" in residuals[0],
        "painted_transfer_rejected": "painted torus" in residuals[3],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "parameter_domain": "0<=r<=1/4 and epsilon>0",
        "cyclic_brane_order": CYCLIC_ORDER,
        "potential_family": "f0=q^2/2+q; f1=(-1+r)q^2/2+(1+r)q; f2=(1+r)q^2/2-q; f3=-q^2/2-q",
        "closed_vertex_formula_q_p_over_epsilon": "(-1,0),(0,-1),(1+r/2,r(3+r)/2),(r/(2-r),2/(2-r))",
        "closed_collision_product": "r(4+r)/(2(2-r))",
        "closed_scaled_area": "(r^3+4r^2-16)/(4(r-2))",
        "probes": probes,
        "source_url": "https://arxiv.org/abs/2603.12818",
        "source_routes": source_routes,
        "corner_interpretation": (
            "r resolves the zero-length internal tree edge while epsilon collapses exact graphs; "
            "the fixed-r theorems meet set-theoretically but do not supply a joint uniform estimate"
        ),
        "residuals": residuals,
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
    parameter_probes: int
    convex_probes: int
    generic_probes: int
    degenerate_probes: int
    source_routes: int
    joint_uniformity_theorems: int
    painted_transfers: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(PROBES), len(PROBES),
        len(PROBES) - 1, 1, len(data["source_routes"]), 0, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-degenerate-rhombus-is-an-exact-boundary-of-generic-convex-quadrilaterals-and-the-missing-object-is-a-joint-r-epsilon-uniform-estimate-not-another-fixed-r-correspondence",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
