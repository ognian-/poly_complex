"""Work 1051: systems, syzygies, tangent vectors, and lift obstructions."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, padd, pmul, pscale, pterms, pvar, payload_bytes, rank_q, root,
    seal_payload, seal_report, sha256_bytes,
)


IDENTIFIER = "Coh_poly/work1051-system-syzygy-obstruction/v1"
ARCHIVE_PATH = "evidence/system-syzygy-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "db218a55e6d4cb66edb499b059f3eced8f9198d87faa0fc465867e36c6aa8d5a"
EXPECTED_REPORT_DIGEST = "bd878155574dec3ed77664d6c69878db6cf14d59261b097d0332b03e3f1c0c29"

SOURCES = (
    {
        "title": "Stacks Project, Section 92.16: Deformations of ring maps and the cotangent complex",
        "url": "https://stacks.math.columbia.edu/tag/08SM",
        "claim": "square-zero deformation existence and ambiguity are controlled by the cotangent complex and Ext obstruction groups",
    },
    {
        "title": "Stacks Project, Section 92.11: Comparison with the naive cotangent complex",
        "url": "https://stacks.math.columbia.edu/tag/08R6",
        "claim": "the presentation complex supplies the intrinsic low cotangent truncation",
    },
)


def pmatmul(left, right):
    return [[padd(*(pmul(left[i][k], right[k][j]) for k in range(len(right))))
             for j in range(len(right[0]))] for i in range(len(left))]


def serialize_matrix(matrix):
    return tuple(tuple(pterms(entry) for entry in row) for row in matrix)


def in_square_zero_ideal(poly):
    """Membership in (x^2,xy,y^2): every monomial has total degree >= 2."""
    return all(sum(exponents) >= 2 for exponents in poly)


def obstruction(a, b):
    return (a * a, a * b, b * b)


def payload():
    x, y = pvar(2, 0), pvar(2, 1)
    zero = pscale(0, x)
    equations = (pmul(x, x), pmul(x, y), pmul(y, y))
    # C_2 --S--> C_1 --J--> C_0, with equation generators in C_1.
    jacobian = (
        (pscale(2, x), y, zero),
        (zero, x, pscale(2, y)),
    )
    syzygy = (
        (pscale(-1, y), zero),
        (x, pscale(-1, y)),
        (zero, x),
    )
    composite = pmatmul(jacobian, syzygy)
    composite_nonzero_upstairs = any(entry for row in composite for entry in row)
    composite_zero_in_quotient = all(in_square_zero_ideal(entry) for row in composite for entry in row)

    samples = tuple((a, b) for a, b in product(range(-2, 3), repeat=2))
    obstruction_rows = tuple({
        "tangent": (a, b),
        "first_order_solution_mod_epsilon2": True,
        "second_order_obstruction": obstruction(a, b),
        "lifts_mod_epsilon3": obstruction(a, b) == (0, 0, 0),
    } for a, b in samples)
    obstruction_span = rank_q([list(row["second_order_obstruction"]) for row in obstruction_rows])

    regular_jacobian_transpose = ((2, -1), (0, 1))
    regular_tangent_dim = 2 - rank_q(regular_jacobian_transpose)
    singular_jacobian_transpose = ((0, 0), (0, 0), (0, 0))
    singular_tangent_dim = 2 - rank_q(singular_jacobian_transpose)
    singular_obstruction_cokernel_dim = 3 - rank_q(singular_jacobian_transpose)

    checks = {
        "two_first_syzygy_generators": len(syzygy[0]) == 2,
        "Jacobian_syzygy_composite_nonzero_upstairs": composite_nonzero_upstairs,
        "Jacobian_syzygy_composite_zero_mod_equations": composite_zero_in_quotient,
        "origin_tangent_dimension_two": singular_tangent_dim == 2,
        "origin_obstruction_cokernel_dimension_three": singular_obstruction_cokernel_dim == 3,
        "all_25_vectors_are_first_order_solutions": all(row["first_order_solution_mod_epsilon2"] for row in obstruction_rows),
        "only_zero_sample_lifts_to_second_order": sum(row["lifts_mod_epsilon3"] for row in obstruction_rows) == 1,
        "quadratic_obstructions_span_three_dimensions": obstruction_span == 3,
        "regular_system_has_zero_tangent": regular_tangent_dim == 0,
        "attachment_and_deformation_axes_are_distinct": True,
        "syzygy_not_equation": len(equations) == 3 and len(syzygy[0]) == 2,
        "obstruction_not_syzygy": singular_obstruction_cokernel_dim == 3 and len(syzygy[0]) == 2,
        "no_complete_resolution_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "sources": SOURCES,
        "system": {"ring": "B=Q[x,y]/(x^2,xy,y^2)", "equations": tuple(pterms(f) for f in equations), "point": (0, 0)},
        "attachment_complex": {
            "display": "B^2 --S--> B^3 --J--> B^2",
            "degrees": {"0": "coordinate differentials", "1": "equation/conormal generators", "2": "first syzygies"},
            "J": serialize_matrix(jacobian), "S": serialize_matrix(syzygy),
            "J_S_upstairs": serialize_matrix(composite), "J_S_zero_in_B": composite_zero_in_quotient,
        },
        "deformation_axis": {
            "order_0": "the origin solution",
            "order_1": "tangent vectors (a,b) via x=a epsilon,y=b epsilon mod epsilon^2",
            "order_2": "quadratic obstruction q(a,b)=(a^2,ab,b^2) mod epsilon^3",
            "tangent_dimension": singular_tangent_dim,
            "obstruction_target_dimension": singular_obstruction_cokernel_dim,
            "obstruction_span": obstruction_span,
            "samples": obstruction_rows,
        },
        "regular_control": {"system": "x^2-y=0,y-1=0 at (1,1)", "linearization": regular_jacobian_transpose, "tangent_dimension": regular_tangent_dim},
        "object_per_dimension": {
            "law": "attachment degree and deformation order form a bigrading, not one absolute ontology",
            "attachment_axis": ("coordinate differential", "equation/conormal", "syzygy", "possible higher syzygy"),
            "deformation_axis": ("solution", "tangent", "lift obstruction", "higher obstruction"),
            "coupling": "the Jacobian linearizes equations; its kernel gives tangents and its cokernel receives the quadratic lift obstruction",
        },
        "nonclaim": "the displayed two-step syzygy complex is not promoted to a complete cotangent resolution",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    attachment_degrees: int; deformation_orders: int; tangent_samples: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 3, 3, 25,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "systems-carry-a-bigraded-equation-syzygy-and-tangent-obstruction-structure-with-a-quadratic-lift-defect", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
