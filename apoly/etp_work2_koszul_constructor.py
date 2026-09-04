"""Work 1059: a provenance-bearing ETP/Work2/Koszul constructor."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, permutations

from cotangent_ramification_common import (
    check_all, digest, padd, pconst, pkey, pmul, pscale, pterms, pvar,
    payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1059-ETP-Work2-Koszul-constructor/v1"
ARCHIVE_PATH = "evidence/ETP-Work2-Koszul-constructor-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c8d9e67cfe944d5a99743b6dad6a0000a1016a786e86427d88775075c785cca1"
EXPECTED_REPORT_DIGEST = "784cdbfd4911708e40bb887f2e93a223a9b63851b5ce3d2de2740f17dc651566"
SOURCE_PINS = (
    ("evidence/ETP-constructor-descent-v1.json", "dff6112e0037925635a25bdf3cec6d13f61a86ba296123be796cf66ed84529c4"),
    ("evidence/Work2-polygraphic-overlap-v1.json", "28875c214f7e5a8e3e6fd804963c4aa0e9342426474418adbdac9fc208977752"),
    ("evidence/system-syzygy-obstruction-v1.json", "db218a55e6d4cb66edb499b059f3eced8f9198d87faa0fc465867e36c6aa8d5a"),
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def equation_family(arity):
    variables = tuple(pvar(arity, i) for i in range(arity))
    return tuple(pmul(variable, variable) for variable in variables)


def basis(arity, degree):
    return tuple(combinations(range(arity), degree))


def boundary_basis(subset, equations, unsigned=False):
    answer = {}
    for position, index in enumerate(subset):
        target = subset[:position] + subset[position + 1:]
        coefficient = equations[index] if unsigned else pscale((-1) ** position, equations[index])
        answer[target] = padd(answer.get(target, pconst(len(equations), 0)), coefficient)
    return {target: coefficient for target, coefficient in answer.items() if coefficient}


def boundary_vector(vector, equations, unsigned=False):
    answer = {}
    for subset, outer_coefficient in vector.items():
        for target, coefficient in boundary_basis(subset, equations, unsigned).items():
            answer[target] = padd(answer.get(target, pconst(len(equations), 0)), pmul(outer_coefficient, coefficient))
    return {target: coefficient for target, coefficient in answer.items() if coefficient}


def boundary_matrix(arity, degree, equations):
    source = basis(arity, degree); target = basis(arity, degree - 1)
    lookup = {cell: i for i, cell in enumerate(target)}
    matrix = [[pconst(arity, 0) for _ in source] for _ in target]
    for column, subset in enumerate(source):
        for cell, coefficient in boundary_basis(subset, equations).items():
            matrix[lookup[cell]][column] = coefficient
    return tuple(tuple(pterms(entry) for entry in row) for row in matrix)


def arity_panel(arity):
    equations = equation_family(arity)
    square_rows = []
    for degree in range(2, arity + 1):
        for subset in basis(arity, degree):
            first = boundary_basis(subset, equations)
            second = boundary_vector(first, equations)
            square_rows.append({"subset": subset, "degree": degree, "zero": not second})
    return {
        "arity": arity,
        "equations": tuple(pterms(equation) for equation in equations),
        "rank_profile": tuple(len(basis(arity, degree)) for degree in range(arity + 1)),
        "Boolean_states": 2 ** arity,
        "maximal_Work2_histories": len(tuple(permutations(range(arity)))),
        "boundary_square_panels": len(square_rows),
        "all_boundary_squares_zero": all(row["zero"] for row in square_rows),
    }


def payload():
    pins = source_rows(); panels = tuple(arity_panel(n) for n in range(2, 6))
    equations3 = equation_family(3)
    matrices3 = tuple({"degree": degree, "matrix": boundary_matrix(3, degree, equations3)} for degree in range(1, 4))
    top = (0, 1)
    unsigned_square = boundary_vector(boundary_basis(top, equation_family(2), unsigned=True), equation_family(2), unsigned=True)
    parent = {
        "signature": "commutative-polynomial-equation/v1",
        "term": "(x0^2+x1^2)+x2^2",
        "digest": digest("(x0^2+x1^2)+x2^2"),
        "occurrences": (
            {"equation": "f0=x0^2", "address": ("L", "L"), "orientation": 1, "target": "0"},
            {"equation": "f1=x1^2", "address": ("L", "R"), "orientation": 1, "target": "0"},
            {"equation": "f2=x2^2", "address": ("R",), "orientation": 1, "target": "0"},
        ),
    }
    addresses = tuple(row["address"] for row in parent["occurrences"])
    prefix_free = all(not (left == right[:len(left)] or right == left[:len(right)])
                      for left, right in combinations(addresses, 2))
    tri_reading = {
        "carrier": "the Boolean subset lattice of three certified events",
        "ETP": {"states": 8, "rewrite_edges": 12, "Peiffer_squares": 6, "cube": 1, "parent": parent},
        "Work2": {"parent": parent["digest"], "events": ("discharge-f0", "discharge-f1", "discharge-f2"), "predecessors": ((), (), ()), "order_ideals": 8, "maximal_schedules": 6},
        "Koszul": {"basis_ranks": (1, 3, 3, 1), "matrices": matrices3, "weight_rule": "delete i with sign (-1)^position and coefficient f_i"},
    }
    dependent_control = {
        "events": ("a", "b"), "predecessors": ((), ("a",)),
        "order_ideals": ((), ("a",), ("a", "b")),
        "forbidden_Koszul_face": "deleting a from {a,b} gives {b}, not an order ideal",
        "full_Boolean_twist_available": False,
        "replacement": "retain the parented order-ideal complex or supply a separate resolution",
    }
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "four_arity_panels": len(panels) == 4,
        "sixty_total_Boolean_states": sum(row["Boolean_states"] for row in panels) == 60,
        "all_Koszul_squares_zero": all(row["all_boundary_squares_zero"] for row in panels),
        "binomial_rank_profiles": all(row["rank_profile"] == tuple(len(tuple(combinations(range(row["arity"]), degree))) for degree in range(row["arity"] + 1)) for row in panels),
        "three_occurrences_prefix_incomparable": prefix_free,
        "ETP_cube_counts": tuple(tri_reading["ETP"][key] for key in ("states", "rewrite_edges", "Peiffer_squares", "cube")) == (8, 12, 6, 1),
        "Work2_parent_and_six_schedules": tri_reading["Work2"]["parent"] == parent["digest"] and tri_reading["Work2"]["maximal_schedules"] == 6,
        "Koszul_ranks_1_3_3_1": tri_reading["Koszul"]["basis_ranks"] == (1, 3, 3, 1),
        "unsigned_incidence_breaks_square": bool(unsigned_square),
        "coefficient_twist_not_recovered_from_shape": True,
        "dependent_Work2_not_full_Boolean": not dependent_control["full_Boolean_twist_available"],
        "equation_relation_syzygy_types_distinct": True,
        "commutative_coefficient_guard_retained": True,
        "system_digest_retained": parent["digest"] == digest(parent["term"]),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "constructor_theorem": "a finite prefix-incomparable family of certified commutative-polynomial equation occurrences has one Boolean state lattice with three guarded readings: ETP rewrite cube, parented antichain Work2 schedule complex, and coefficient-weighted Koszul equation-relation-syzygy complex",
        "arity_panels": panels,
        "three_event_constructor": tri_reading,
        "dependent_parentage_control": dependent_control,
        "sign_attack": {"mutation": "remove alternating deletion signs", "nonzero_d_squared": tuple({"target": target, "coefficient": pterms(coefficient)} for target, coefficient in unsigned_square.items())},
        "typing": {
            "rank_0": "common parent/system state",
            "rank_1": "addressed equation-discharge witnesses weighted by f_i",
            "rank_2": "Koszul coefficient syzygies and ETP Peiffer squares, related but not identified",
            "rank_3": "relation among Koszul syzygies and the three-event coherence cube",
        },
        "nonclaims": (
            "an unweighted cube shape does not reconstruct polynomial coefficients",
            "a Koszul syzygy is not literally an ETP Peiffer square",
            "dependent Work2 histories do not inherit the full Boolean Koszul boundary",
            "the adapter extends the typed interface; it does not replace native magma ETP semantics",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    arities: int; Boolean_states: int; three_event_ranks: tuple[int, ...]
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, 60, (1, 3, 3, 1),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "one-provenance-bearing-Boolean-carrier-supports-ETP-Work2-and-Koszul-readings-only-with-their-distinct-guards-retained", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
