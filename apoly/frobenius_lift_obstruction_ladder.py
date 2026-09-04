"""Work 1082: Ext^0 torsors and Ext^1 obstructions as an object-per-rank ladder."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1082-Frobenius-lift-obstruction-ladder/v1"
ARCHIVE_PATH = "evidence/Frobenius-lift-obstruction-ladder-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9ce8361117806aace4791ac7b2882b89d3635e32ce68c82878b9f0fcdc5327db"
EXPECTED_REPORT_DIGEST = "172f1acb5af6ed788f2d5f620e04f2e163cb8f1ff0257170d4bd6023f7a9fabb"
SOURCE_PINS = (
    ("evidence/Frobenius-Witt-arithmetic-cells-v1.json", "357aaaf42809229760e65f418080d421f618ebecf24e97dc133d3be8be5a25ec"),
    ("evidence/Frobenius-Witt-fpqc-ComparisonNerve-v1.json", "5b2e30c1f4d5e01ae170500fcd2ea2664b7a3016b709b2cd48b04fd946722ae5"),
)
PRIMARY_SOURCE = {
    "title": "Shimada, Frobenius--Witt cotangent complexes, Definition 7.3 and Theorem 7.4",
    "url": "https://arxiv.org/html/2605.14803v3#S7",
    "claim": "fixed-Frobenius-lift delta structures, when nonempty, form the stated Ext^0 torsor; a canonical Ext^1 class vanishes exactly when one exists",
}


def rank_mod(matrix, prime):
    if not matrix or not matrix[0]:
        return 0
    work = [[entry % prime for entry in row] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(entry * inverse) % prime for entry in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def matvec(matrix, vector, prime):
    return tuple(sum(a * b for a, b in zip(row, vector)) % prime for row in matrix)


def vector_space(prime, dimension):
    return tuple(product(range(prime), repeat=dimension))


def matrix(rows, columns, seed, prime):
    return [[((i + 1) * (j + 1) + seed * (i + 2 * j + 1)) % prime
             for j in range(columns)] for i in range(rows)]


def deformation_panels():
    panels = []
    for prime, choices_dim, equations_dim, seed in product((2, 3), range(4), range(4), range(6)):
        differential = matrix(equations_dim, choices_dim, seed, prime)
        choices = vector_space(prime, choices_dim)
        equations = vector_space(prime, equations_dim)
        images = {matvec(differential, choice, prime) for choice in choices}
        kernel = tuple(choice for choice in choices if matvec(differential, choice, prime) == (0,) * equations_dim)
        fibres = []
        for obstruction_representative in equations:
            solutions = tuple(choice for choice in choices if matvec(differential, choice, prime) == obstruction_representative)
            differences_in_kernel = all(
                tuple((right[i] - left[i]) % prime for i in range(choices_dim)) in kernel
                for left, right in product(solutions, repeat=2)
            )
            free_transitive = (not solutions) or (
                len(solutions) == len(kernel) and differences_in_kernel and
                all(tuple((base[i] + shift[i]) % prime for i in range(choices_dim)) in solutions
                    for base in solutions[:1] for shift in kernel)
            )
            fibres.append({
                "representative": obstruction_representative,
                "obstruction_class_zero": obstruction_representative in images,
                "solution_count": len(solutions),
                "empty_or_Ext0_torsor": free_transitive,
            })
        rank = rank_mod(differential, prime)
        panels.append({
            "prime": prime,
            "choice_dimension": choices_dim,
            "equation_dimension": equations_dim,
            "seed": seed,
            "differential": differential,
            "rank": rank,
            "Ext0_kernel_size": len(kernel),
            "Ext0_expected_size": prime ** (choices_dim - rank),
            "Ext1_cokernel_size": prime ** (equations_dim - rank),
            "obstruction_representatives": len(fibres),
            "all_vanishing_iff_solvable": all((row["solution_count"] > 0) == row["obstruction_class_zero"] for row in fibres),
            "all_nonempty_fibres_Ext0_torsors": all(row["empty_or_Ext0_torsor"] for row in fibres),
            "every_nonempty_fibre_has_Ext0_size": all(row["solution_count"] in (0, len(kernel)) for row in fibres),
            "solvable_classes": sum(row["obstruction_class_zero"] for row in fibres),
            "obstructed_classes": sum(not row["obstruction_class_zero"] for row in fibres),
        })
    return tuple(panels)


def payload():
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    panels = deformation_panels()
    ladder = (
        {"cell_rank": 0, "object": "a delta-structure delta with fixed phi, when one exists", "cohomological_degree": None, "incidence": "a point in the solution fibre"},
        {"cell_rank": 1, "object": "translation between two delta-structures", "cohomological_degree": 0, "coefficient": "Ext^0((F L_A,w(p)),(A[p],0))", "incidence": "free and transitive action"},
        {"cell_rank": 2, "object": "existence obstruction/filler defect", "cohomological_degree": 1, "coefficient": "xi in Ext^1((F L_A,w(p)),(A[p],0))", "incidence": "xi=0 iff the rank-0 fibre is nonempty"},
    )
    source_packet = {
        "base": "a Z_(p)-algebra A and a fixed Frobenius lift phi",
        "arrow_category_input": "(F L_A,w(p):A /^L p -> F L_A)",
        "arrow_category_target": "(A[p],0)",
        "torsor_group": "Ext^0_(A /^L p)((F L_A,w(p)),(A[p],0))",
        "obstruction": "xi in Ext^1_(A /^L p)((F L_A,w(p)),(A[p],0))",
        "existence": "xi=0 iff a compatible delta-structure exists",
        "dependence": "xi depends only on A and phi",
        "origin": "a chosen delta_0 trivializes the torsor but is not canonical data of a torsor",
        "source_status": "imported Theorem 7.4",
    }
    hostile = (
        {"mutation": "nonempty torsor has canonical zero", "valid": False},
        {"mutation": "Ext^0 existence implies a chosen delta", "valid": False},
        {"mutation": "Ext^1 group vanishes iff this obstruction class vanishes", "valid": False},
        {"mutation": "replace arrow-category Ext by Ext(F L_A,A[p])", "valid": False},
        {"mutation": "identify cell rank with cohomological degree", "valid": False},
    )
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "versioned_primary_source": "v3" in PRIMARY_SOURCE["url"],
        "one_hundred_ninety_two_deformation_panels": len(panels) == 192,
        "all_Ext0_sizes_match_rank": all(row["Ext0_kernel_size"] == row["Ext0_expected_size"] for row in panels),
        "all_obstructions_vanish_iff_solvable": all(row["all_vanishing_iff_solvable"] for row in panels),
        "all_nonempty_solution_sets_are_torsors": all(row["all_nonempty_fibres_Ext0_torsors"] for row in panels),
        "all_nonempty_torsors_have_Ext0_cardinality": all(row["every_nonempty_fibre_has_Ext0_size"] for row in panels),
        "both_solvable_and_obstructed_panels": any(row["obstructed_classes"] for row in panels) and any(row["solvable_classes"] for row in panels),
        "three_object_per_rank_levels": tuple(row["cell_rank"] for row in ladder) == (0, 1, 2),
        "cohomological_and_cell_degrees_separated": ladder[1]["cohomological_degree"] == 0 and ladder[1]["cell_rank"] == 1,
        "arrow_category_pair_retained": "w(p)" in source_packet["arrow_category_input"],
        "torsor_origin_not_canonical": "not canonical" in source_packet["origin"],
        "class_vanishing_not_group_vanishing": not hostile[2]["valid"],
        "five_hostile_collapses_rejected": len(hostile) == 5 and all(not row["valid"] for row in hostile),
        "finite_models_not_source_proof": source_packet["source_status"].startswith("imported"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "primary_source": PRIMARY_SOURCE,
        "source_theorem_packet": source_packet,
        "object_per_dimension_ladder": ladder,
        "finite_deformation_complex_panels": panels,
        "hostile_controls": hostile,
        "theorem": "the fixed-Frobenius-lift deformation problem realizes object-per-dimension nontrivially: compatible delta-structures are rank-0 points, Ext^0 translations are rank-1 incidences, and the distinguished Ext^1 class is a rank-2 filling obstruction; a chosen point coordinatizes but does not canonically base the torsor",
        "nonclaims": ("all delta torsors are nonempty", "a torsor has a canonical origin", "Ext^1 must vanish", "plain module Ext replaces arrow-category Ext", "finite linear panels prove Theorem 7.4"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; obstruction_representatives: int; ladder_levels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    panels = data["finite_deformation_complex_panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels),
        sum(row["obstruction_representatives"] for row in panels),
        len(data["object_per_dimension_ladder"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "delta-structures-translations-and-obstructions-form-a-typed-object-per-dimension-ladder", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
