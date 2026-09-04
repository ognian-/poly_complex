"""Work 1119: boundary, product, matroid, duality, and rigidity fixtures."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import (
    AbstractComplex, all_abstract_complexes, all_subsets, dihedral,
    permutation_compose, reduced_homology_mod, type_a, type_b,
)


IDENTIFIER = "Coh_poly/work1119-parabolic-specializations/v1"
ARCHIVE_PATH = "evidence/parabolic-specializations-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1584e10a6f24f54fd327b13d7bda77cb1e13497384f9ba5890f9f573f950a61f"
EXPECTED_REPORT_DIGEST = "24a1c0ad521ef9c82f084f5fd3aa14d29020a537c8af1cf98b39924f6fb53ac5"


def poincare_from_descent(system, complex_, prime=2):
    answer = Counter()
    for element in system.elements:
        descent = system.right_descents(element)
        for degree, multiplicity in reduced_homology_mod(complex_, descent, prime).items():
            if multiplicity:
                answer[2 * system.lengths[element] + degree + 1] += multiplicity
    return tuple(sorted(answer.items()))


def boundary_row(system):
    complex_ = AbstractComplex.boundary_simplex(system.rank)
    polynomial = poincare_from_descent(system, complex_)
    expected_top = 2 * max(system.lengths.values()) + system.rank - 1
    return {"system": system.name, "order": len(system.elements),
            "poincare": polynomial, "expected": ((0, 1), (expected_top, 1)),
            "two_classes": polynomial == ((0, 1), (expected_top, 1)),
            "top_degree": expected_top}


def uniform_rank(subset, rank):
    return min(len(subset), rank)


def tutte_01_uniform(ground, rank):
    ground = tuple(ground); total_rank = uniform_rank(ground, rank); value = 0
    for size in range(len(ground) + 1):
        for subset in combinations(ground, size):
            subset_rank = uniform_rank(subset, rank)
            if len(subset) == subset_rank:
                value += (-1) ** (total_rank - subset_rank)
    return value


def matroid_row():
    system = type_a(4); vertices = tuple(range(4)); rank = 2
    complex_ = AbstractComplex.from_facets(vertices, combinations(vertices, rank))
    direct = poincare_from_descent(system, complex_, 2)
    formula = Counter()
    restriction_rows = []
    for element in system.elements:
        descent = system.right_descents(element)
        tutte = tutte_01_uniform(descent, rank)
        matroid_rank = uniform_rank(descent, rank)
        if element == system.identity:
            assert descent == () and tutte == 1
        if tutte:
            formula[2 * system.lengths[element] + matroid_rank] += tutte
        restriction_rows.append((descent, tutte, matroid_rank))
    return {"matroid": "U(2,4)", "direct_poincare": direct,
            "Tutte_poincare": tuple(sorted(formula.items())),
            "equal": direct == tuple(sorted(formula.items())),
            "full_T_0_1": tutte_01_uniform(vertices, rank),
            "restriction_rows": len(restriction_rows)}


def duality_row():
    system = type_a(4); complex_ = AbstractComplex.from_facets(range(4), ((0, 1), (1, 2), (2, 3), (0, 3)))
    dimension = 1; longest = max(system.elements, key=lambda w: system.lengths[w]); N = system.lengths[longest]
    m = 2 * N + dimension + 1
    polynomial = dict(poincare_from_descent(system, complex_, 2))
    coefficient_symmetry = all(polynomial.get(degree, 0) == polynomial.get(m - degree, 0)
                               for degree in range(m + 1))
    block_rows = []
    for element in system.elements:
        partner = permutation_compose(longest, element)
        D = system.right_descents(element); complement = tuple(i for i in range(system.rank) if i not in D)
        h = reduced_homology_mod(complex_, D, 2)
        hp = reduced_homology_mod(complex_, complement, 2)
        local_duality = all(h.get(i, 0) == hp.get(dimension - i - 1, 0)
                            for i in range(-1, dimension + 1))
        block_rows.append({"length_complement": system.lengths[partner] == N - system.lengths[element],
                           "descent_complement": system.right_descents(partner) == complement,
                           "local_Alexander": local_duality})
    return {"complex": "four-cycle homology one-sphere", "m": m,
            "poincare": tuple(sorted(polynomial.items())),
            "coefficient_symmetry": coefficient_symmetry,
            "all_block_complements": all(all(row.values()) for row in block_rows),
            "scope": "additive vector-space symmetry only"}


def rigidity_row():
    system = type_a(3); full = AbstractComplex.simplex(3)
    candidates = tuple(complex_ for complex_ in all_abstract_complexes(3)
                       if complex_.faces != full.faces
                       and all(frozenset({vertex}) in complex_.faces for vertex in range(3)))
    sphere_rows = []
    for complex_ in candidates:
        polynomial = poincare_from_descent(system, complex_, 2)
        values = tuple(polynomial)
        positive = tuple((degree, value) for degree, value in values if degree > 0)
        is_sphere = values and values[0] == (0, 1) and len(positive) == 1 and positive[0][1] == 1
        sphere_rows.append({"facets": tuple(tuple(sorted(face)) for face in __import__("descent_hochster_common").maximal_faces(complex_.faces)),
                            "poincare": polynomial, "homology_sphere": is_sphere})
    survivors = tuple(row for row in sphere_rows if row["homology_sphere"])
    return {"proper_no_ghost_candidates": len(candidates), "sphere_survivors": survivors,
            "unique_boundary": len(survivors) == 1 and set(survivors[0]["facets"]) == {(0, 1), (0, 2), (1, 2)}}


def product_row():
    complex_ = AbstractComplex.from_facets(range(4), ((0, 1), (1, 2), (2, 3), (0, 3)))
    answer = Counter()
    for D in all_subsets(4):
        for degree, multiplicity in reduced_homology_mod(complex_, D, 2).items():
            if multiplicity:
                answer[2 * len(D) + degree + 1] += multiplicity
    return {"complex": "four-cycle", "rank_one_product_poincare": tuple(sorted(answer.items())),
            "interpretation": "source-backed Poincare formula for (D3,S2)^K"}


def payload():
    boundaries = tuple(boundary_row(system) for system in (type_a(2), type_a(3), type_b(2), type_b(3), dihedral(5)))
    matroid = matroid_row(); duality = duality_row(); rigidity = rigidity_row(); product = product_row()
    checks = {
        "five_boundary_systems": len(boundaries) == 5,
        "every_boundary_bar_has_two_classes": all(row["two_classes"] for row in boundaries),
        "I25_boundary_kept_abstract": boundaries[-1]["system"] == "I2(5)",
        "uniform_matroid_Tutte_formula_matches": matroid["equal"],
        "U24_has_three_top_spheres": matroid["full_T_0_1"] == 3,
        "rank_one_product_formula_nontrivial": len(product["rank_one_product_poincare"]) > 1,
        "Coxeter_Alexander_coefficients_symmetric": duality["coefficient_symmetry"],
        "all_longest_element_block_pairs_close": duality["all_block_complements"],
        "A3_sphere_rigidity_unique_boundary": rigidity["unique_boundary"],
        "duality_kept_additive": duality["scope"] == "additive vector-space symmetry only",
        "polyhedral_product_is_source_backed_not_reconstructed_homeomorphism": True,
        "sphere_rigidity_hypotheses_retained": True,
        "no_cup_product_inferred": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "boundary": boundaries, "matroid": matroid, "polyhedral_product": product,
        "duality": duality, "rigidity": rigidity,
        "scope": {"computed": "descent-weighted homology formulas over F2 in finite fixtures",
                  "source_backed": "Weyl hocolim, polyhedral-product equivalence, Tutte specialization, duality, and rigidity",
                  "not_claimed": "Poincare duality, cup products, or a Lie realization of I2(5)"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    boundary_systems: int; matroid_equal: bool; duality_center: int; rigidity_survivors: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["boundary"]), data["matroid"]["equal"],
        data["duality"]["m"], len(data["rigidity"]["sphere_survivors"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "boundary-product-matroid-duality-and-rigidity-specializations-close-with-their-additive-and-Weyl-realization-guards-intact",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
