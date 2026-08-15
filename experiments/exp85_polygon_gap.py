"""Experiment 85 -- Work 70 bounded adjacent-polygon gap panel.

Run with Environment A's Sage interpreter::

    sage -python experiments/exp85_polygon_gap.py

The experiment exhausts only ``n=5,6,7``.  It independently reconstructs
polygon triangulations and associahedral two-faces, replays every typed
cellular-to-defect matrix identity, checks exact graded resolutions, and
retains the cyclic-root counterexample to the Work-53 signed compression.  It
also exhausts the chosen-ear facet embeddings for ``5 -> 6`` and ``6 -> 7``.
No value in this finite panel is promoted beyond those two adjacent sizes.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
from itertools import combinations
from math import comb
import os
import sys

from sage.all import QQ, ZZ, PolynomialRing, matrix

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import defect_resolution as DR
from apoly import polygon_gap as PG


PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    """Print and fail immediately on a false exact predicate."""

    global PASS
    condition = bool(condition)
    print(f"  [{'PASS' if condition else 'FAIL'}] {label}"
          + (f" -- {detail}" if detail else ""))
    if not condition:
        raise AssertionError(label)
    PASS += 1


def raises(exception, function, *args, **kwargs) -> bool:
    try:
        function(*args, **kwargs)
    except exception:
        return True
    return False


def _crosses(first: tuple[int, int], second: tuple[int, int]) -> bool:
    """Independent strict-interleaving test for polygon chords."""

    a, c = sorted(first)
    b, d = sorted(second)
    if {a, c} & {b, d}:
        return False
    return (a < b < c) != (a < d < c)


def _independent_diagonals(n: int) -> tuple[tuple[int, int], ...]:
    return tuple(
        (source, target)
        for source, target in combinations(range(n), 2)
        if target != source + 1 and (source, target) != (0, n - 1)
    )


def independent_triangulations(n: int) -> tuple[tuple, ...]:
    """All maximal noncrossing diagonal sets, without apoly.secondary."""

    diagonals = _independent_diagonals(n)
    return tuple(sorted(
        tuple(chosen)
        for chosen in combinations(diagonals, n - 3)
        if all(not _crosses(left, right)
               for left, right in combinations(chosen, 2))
    ))


def independent_edges(triangulations: tuple[tuple, ...]) \
        -> tuple[tuple[int, int], ...]:
    sets = tuple(set(triangulation) for triangulation in triangulations)
    return tuple(
        (source, target)
        for source, target in combinations(range(len(sets)), 2)
        if len(sets[source] ^ sets[target]) == 2
    )


def independent_two_face_supports(
    n: int, triangulations: tuple[tuple, ...]
) -> tuple[frozenset[int], ...]:
    """Two-faces from fixed noncrossing ``n-5`` diagonal subsets."""

    diagonals = _independent_diagonals(n)
    triangulation_sets = tuple(map(set, triangulations))
    supports = set()
    for chosen in combinations(diagonals, n - 5):
        if not all(not _crosses(left, right)
                   for left, right in combinations(chosen, 2)):
            continue
        fixed = set(chosen)
        support = frozenset(
            index for index, triangulation in enumerate(triangulation_sets)
            if fixed <= triangulation
        )
        if len(support) not in (4, 5):
            raise ArithmeticError("partial triangulation is not a two-face")
        supports.add(support)
    return tuple(sorted(supports, key=lambda support: tuple(sorted(support))))


def profile_tuple(profile: PG.IntegralMapProfile) -> tuple:
    return (
        profile.source_rank,
        profile.target_rank,
        profile.rank,
        profile.kernel_rank,
        profile.cokernel_free_rank,
        profile.torsion_invariants,
    )


def section_a(panel: tuple[PG.PolygonGapData, ...]) -> None:
    section("A. Scope and canonical-ingredient audit")
    audit = PG.ingredient_audit()
    check("A1 exactly three declared evaluation variants are present",
          PG.VARIANTS == (
              PG.DIRECT_FACE_LABELS,
              PG.UNIVERSAL_TRIANGLE_VARIABLES,
              PG.ROOTED_TWO_PARAMETER,
          ))
    check("A2 the panel contains exactly three variants times n=5,6,7",
          len(panel) == 9
          and {(entry.n, entry.variant) for entry in panel}
          == {(n, variant) for n in (5, 6, 7) for variant in PG.VARIANTS})
    check("A3 polygon/flip/face data are classified as canonical",
          len(audit.canonical_polygonal) == 5
          and "square and pentagon two-face boundaries"
          in audit.canonical_polygonal)
    check("A4 labels, rings, ideals, and gradings are evaluation dependent",
          "defect ideal and its minimal graded resolution"
          in audit.evaluation_dependent)
    check("A5 roots, signs, representatives, and tree coordinates are choices",
          len(audit.presentation_dependent) == 4
          and "orientation-sensitive signed deduplication"
          in audit.presentation_dependent)
    check("A6 the public builder rejects every polygon outside the resource cap",
          raises(ValueError, PG.build_polygon_gap, 4, PG.DIRECT_FACE_LABELS)
          and raises(ValueError, PG.build_polygon_gap, 8,
                     PG.DIRECT_FACE_LABELS)
          and raises(ValueError, PG.build_polygon_gap, True,
                     PG.DIRECT_FACE_LABELS))
    check("A7 undeclared variants and misplaced roots fail closed",
          raises(ValueError, PG.build_polygon_gap, 6, "fourth-variant")
          and raises(ValueError, PG.build_polygon_gap, 6,
                     PG.DIRECT_FACE_LABELS, root_edge=(1, 2))
          and raises(ValueError, PG.build_polygon_gap, 6,
                     PG.ROOTED_TWO_PARAMETER, root_edge=(1, 3)))


def section_b(by_key: dict[tuple[str, int], PG.PolygonGapData]) -> None:
    section("B. Independent triangulations, flips, and all two-faces")
    expected = {
        5: (5, 5, 1, 0, 1),
        6: (14, 21, 8, 3, 6),
        7: (42, 84, 43, 28, 28),
    }
    for n in (5, 6, 7):
        data = by_key[(PG.DIRECT_FACE_LABELS, n)]
        independent = independent_triangulations(n)
        independent_flip_edges = independent_edges(independent)
        supports = independent_two_face_supports(n, independent)
        displayed_supports = {
            frozenset(cycle) for cycle in data.face_cycles
        }
        vertices, edges, beta, squares, pentagons = expected[n]
        check(f"B{n}a independent diagonal enumeration gives C_{n - 2}",
              independent == data.triangulation_keys
              and len(independent) == vertices)
        check(f"B{n}b independent symmetric-difference flips match exactly",
              independent_flip_edges == data.edges
              and len(independent_flip_edges) == edges)
        check(f"B{n}c graph Euler rank and square/pentagon counts are exact",
              data.cycle_basis.ncols() == beta
              and sum(name.startswith("square") for name in data.face_names)
              == squares
              and sum(name.startswith("pentagon")
                      for name in data.face_names) == pentagons)
        check(f"B{n}d fixed-partial-triangulation faces match graph cycles",
              set(supports) == displayed_supports
              and len(supports) == squares + pentagons)


def section_c(panel: tuple[PG.PolygonGapData, ...]) -> None:
    section("C. Literal cellular-to-defect comparison maps")
    check("C1 every incidence matrix kills cycles and two-face boundaries",
          all(
              entry.incidence * entry.cycle_basis
              == matrix(ZZ, len(entry.triangulation_keys),
                        entry.cycle_basis.ncols(), 0)
              and entry.incidence * entry.face_boundaries
              == matrix(ZZ, len(entry.triangulation_keys),
                        entry.face_boundaries.ncols(), 0)
              for entry in panel
          ))
    check("C2 every face boundary is replayed in fundamental-cycle coordinates",
          all(entry.cycle_basis * entry.face_to_cycles
              == entry.face_boundaries for entry in panel))
    check("C3 every potential difference telescopes around every graph cycle",
          all(
              entry.occurrence_d1 * matrix(entry.ring, entry.cycle_basis)
              == matrix(entry.ring, 1, entry.cycle_basis.ncols(), 0)
              for entry in panel
          ))
    check("C4 occurrence defects factor through sign-normalised classes",
          all(
              entry.distinct_d1
              * matrix(entry.ring, entry.occurrence_to_distinct)
              == entry.occurrence_d1
              for entry in panel
          ))
    check("C5 first and last occurrence choices are both literal sections",
          all(
              entry.occurrence_to_distinct
              * entry.first_occurrence_section
              == matrix.identity(ZZ, len(entry.distinct_defects))
              and entry.occurrence_to_distinct
              * entry.last_occurrence_section
              == matrix.identity(ZZ, len(entry.distinct_defects))
              for entry in panel
          ))
    check("C6 coefficient kernels are saturated constant relation lattices",
          all(
              entry.coefficient_matrix * entry.constant_syzygies
              == matrix(ZZ, entry.coefficient_matrix.nrows(),
                        entry.constant_syzygies.ncols(), 0)
              and entry.constant_syzygies.rank()
              == entry.constant_syzygies.ncols()
              and entry.smith_profile(
                  "constant-to-distinct").torsion_invariants == ()
              and set(entry.smith_profile(
                  "constant-to-distinct").nonzero_invariants) == {1}
              for entry in panel
          ))
    check("C7 graph cycles factor exactly through constant relations",
          all(
              entry.constant_syzygies * entry.cycles_to_constant
              == entry.occurrence_to_distinct * entry.cycle_basis
              for entry in panel
          ))
    check("C8 face-to-defect comparison is the same map by both routes",
          all(
              entry.constant_syzygies * entry.faces_to_constant
              == entry.occurrence_to_distinct * entry.face_boundaries
              for entry in panel
          ))
    check("C9 every graph cycle becomes the literal zero minimal relation vector",
          all(
              entry.cycles_to_minimal_relations
              == matrix(QQ, entry.minimal_d1.ncols(),
                        entry.cycle_basis.ncols(), 0)
              for entry in panel
          ))
    check("C10 every two-face system spans the integral cycle lattice saturatedly",
          all(
              (profile := entry.smith_profile("faces-to-cycles")).rank
              == entry.cycle_basis.ncols()
              and profile.cokernel_free_rank == 0
              and profile.torsion_invariants == ()
              and set(profile.nonzero_invariants) == {1}
              for entry in panel
          ))


def section_d(by_key: dict[tuple[str, int], PG.PolygonGapData]) -> None:
    section("D. Exact bounded gap profiles and the common simplicial boundary")
    expected_beta = {5: 1, 6: 8, 7: 43}
    expected_zero = {5: 0, 6: 2, 7: 16}
    for n in (5, 6, 7):
        direct = by_key[(PG.DIRECT_FACE_LABELS, n)]
        universal = by_key[(PG.UNIVERSAL_TRIANGLE_VARIABLES, n)]
        rooted = by_key[(PG.ROOTED_TWO_PARAMETER, n)]
        distinct = comb(n, 4)
        coefficient_rank = comb(n - 1, 3)
        constant_rank = comb(n - 1, 4)
        beta = expected_beta[n]
        check(f"D{n}a direct and universal evaluations have the same atoms",
              direct.coefficient_atoms == universal.coefficient_atoms
              == tuple(combinations(range(n), 3)))
        check(f"D{n}b their entire tetrahedral-boundary matrix is identical",
              direct.coefficient_matrix == universal.coefficient_matrix
              and direct.occurrence_to_distinct
              == universal.occurrence_to_distinct)
        check(f"D{n}c bounded generic ranks are D/r/s={distinct}/{coefficient_rank}/{constant_rank}",
              len(direct.distinct_defects) == distinct
              and direct.coefficient_matrix.rank() == coefficient_rank
              and direct.constant_syzygies.ncols() == constant_rank)
        check(f"D{n}d graph cycles exhaust all constant generic relations",
              profile_tuple(direct.smith_profile("cycles-to-constant"))
              == (beta, constant_rank, constant_rank,
                  beta - constant_rank, 0, ())
              and set(direct.smith_profile(
                  "cycles-to-constant").nonzero_invariants) == {1})
        check(f"D{n}e generic full/minimal algebraic gaps agree but stay nonzero",
              direct.gap_profile(
                  "all-distinct-syzygies").cokernel_generic_rank
              == coefficient_rank - 1
              and direct.gap_profile(
                  "minimal-generator-syzygies").cokernel_generic_rank
              == coefficient_rank - 1
              and direct.gap_profile(
                  "minimal-generator-syzygies").image_rank == 0)
        check(f"D{n}f rooted specialization has the uniform 3/2/1 rank panel",
              len(rooted.distinct_defects) == 3
              and rooted.coefficient_matrix.rank() == 2
              and rooted.constant_syzygies.ncols() == 1
              and rooted.cycles_to_constant.rank() == 1
              and rooted.zero_occurrence_count == expected_zero[n])
        check(f"D{n}g rooted graph cycles still miss the one Koszul direction",
              rooted.gap_profile(
                  "all-distinct-syzygies").cokernel_generic_rank == 1
              and rooted.gap_profile(
                  "minimal-generator-syzygies").cokernel_generic_rank == 1
              and rooted.gap_profile(
                  "minimal-generator-syzygies").image_rank == 0)


def section_e(by_key: dict[tuple[str, int], PG.PolygonGapData]) -> None:
    section("E. Exact ideals and graded resolutions")
    direct_betti = {
        5: ((0, 0, 1), (1, 3, 4), (2, 4, 1), (2, 6, 6),
            (3, 7, 4), (3, 8, 1), (4, 8, 1)),
        6: ((0, 0, 1), (1, 3, 10), (2, 4, 10), (2, 5, 5),
            (3, 5, 1), (3, 7, 10), (4, 8, 5), (4, 9, 1),
            (5, 9, 1)),
        7: ((0, 0, 1), (1, 3, 20), (2, 4, 36), (2, 5, 14),
            (3, 5, 20), (3, 6, 21), (4, 6, 1), (4, 8, 15),
            (5, 9, 6), (5, 10, 1), (6, 10, 1)),
    }
    for n in (5, 6, 7):
        direct = by_key[(PG.DIRECT_FACE_LABELS, n)]
        universal = by_key[(PG.UNIVERSAL_TRIANGLE_VARIABLES, n)]
        rooted = by_key[(PG.ROOTED_TWO_PARAMETER, n)]
        linear_rank = comb(n - 1, 3)
        expected_koszul = tuple(
            (degree, degree, comb(linear_rank, degree))
            for degree in range(linear_rank + 1)
        )
        check(f"E{n}a Singular returns the frozen cubic Betti table",
              direct.graded_betti == direct_betti[n]
              and direct.quotient_dimension == 2)
        check(f"E{n}b universal generators are independent linear forms",
              universal.coefficient_matrix.rank() == linear_rank
              and universal.ring.ideal(
                  universal.distinct_defects).dimension()
              == universal.ring.ngens() - linear_rank)
        check(f"E{n}c the resulting exact resolution is the Koszul table",
              universal.graded_betti == expected_koszul
              and universal.quotient_dimension
              == universal.ring.ngens() - linear_rank)
        a, b = rooted.variables
        check(f"E{n}d the rooted affine ideal is exactly <a-1,b-1>",
              rooted.ring.ideal(rooted.distinct_defects)
              == rooted.ring.ideal(a - 1, b - 1)
              and rooted.quotient_dimension == 0)
        check(f"E{n}e its standard homogenisation has the two-form Koszul table",
              rooted.graded_betti
              == ((0, 0, 1), (1, 1, 2), (2, 2, 1)))


def section_f(by_key: dict[tuple[str, int], PG.PolygonGapData]) -> None:
    section("F. Root, representative, label, variable, and fan controls")
    direct6 = by_key[(PG.DIRECT_FACE_LABELS, 6)]
    alternate = PG.build_polygon_gap(
        6, PG.DIRECT_FACE_LABELS, cycle_root=13
    )
    check("F1 changing the spanning-tree root changes coordinates, not profiles",
          alternate.cycle_basis != direct6.cycle_basis
          and tuple(profile_tuple(profile) for _, profile
                    in alternate.smith_profiles)
          == tuple(profile_tuple(profile) for _, profile
                   in direct6.smith_profiles)
          and alternate.gap_profiles == direct6.gap_profiles)
    check("F2 invalid root-triangulation indices fail closed",
          raises(ValueError, PG.build_polygon_gap, 6,
                 PG.DIRECT_FACE_LABELS, cycle_root=True)
          and raises(ValueError, PG.build_polygon_gap, 6,
                     PG.DIRECT_FACE_LABELS, cycle_root=14))
    check("F3 first and last representatives differ but split the same map",
          direct6.first_occurrence_section
          != direct6.last_occurrence_section
          and direct6.occurrence_to_distinct
          * direct6.first_occurrence_section
          == direct6.occurrence_to_distinct
          * direct6.last_occurrence_section)

    rooted_rotations = tuple(
        PG.build_polygon_gap(
            6, PG.ROOTED_TWO_PARAMETER,
            root_edge=(source, (source + 1) % 6),
        )
        for source in range(6)
    )
    check("F4 every cyclic root has the same sign-normalised gap profile",
          len({entry.gap_profiles for entry in rooted_rotations}) == 1
          and {len(entry.distinct_defects)
               for entry in rooted_rotations} == {3})
    check("F5 signed deduplication nevertheless varies between three and six",
          {len(entry.signed_distinct_defects)
           for entry in rooted_rotations} == {3, 6})
    obstruction = PG.signed_compression_obstruction()
    check("F6 the historical hexagon obstruction is roots (0,1) vs (1,2)",
          obstruction.first_signed_count == 3
          and obstruction.second_signed_count == 6
          and obstruction.normalized_count == 3
          and "not of the unrooted hexagon" in obstruction.conclusion)

    historical = DR.hexagon_defect_resolution()
    rooted6 = by_key[(PG.ROOTED_TWO_PARAMETER, 6)]
    check("F7 the default root recovers Work 53's exact label word and signed set",
          PG.rooted_label_word(6) == (1, "a", "b", 1, 1, 1)
          and set(map(str, rooted6.signed_distinct_defects))
          == set(map(str, historical.distinct_defects))
          and rooted6.zero_occurrence_count == 2)

    a, b = rooted6.variables
    univariate = PolynomialRing(QQ, "a")
    ua = univariate.gen()
    specialized = tuple(
        univariate(str(polynomial.subs({b: 1})))
        for polynomial in rooted6.distinct_defects
    )
    check("F8 the declared b=1 specialization collapses rank two to rank one",
          univariate.ideal(specialized) == univariate.ideal(ua - 1)
          and rooted6.ring.ideal(rooted6.distinct_defects)
          != rooted6.ring.ideal(a - 1))

    universal7 = by_key[(PG.UNIVERSAL_TRIANGLE_VARIABLES, 7)]
    check("F9 identifying every triangle variable annihilates every defect",
          [sum(universal7.coefficient_matrix.column(column))
           for column in range(universal7.coefficient_matrix.ncols())]
          == [0] * universal7.coefficient_matrix.ncols()
          and universal7.coefficient_matrix.rank() == 20,
          "independence of triangle variables is declared, not an implicit choice")
    direct7 = by_key[(PG.DIRECT_FACE_LABELS, 7)]
    check("F10 identifying all vertex labels likewise annihilates direct defects",
          [sum(direct7.coefficient_matrix.column(column))
           for column in range(direct7.coefficient_matrix.ncols())]
          == [0] * direct7.coefficient_matrix.ncols()
          and direct7.coefficient_matrix.rank() == 20)

    insertion56 = PG.unit_insertion_certificate(5, (1, 2), 3)
    insertion67 = PG.unit_insertion_certificate(6, (1, 2), 4)
    check("F11 unit insertion preserves the rooted words through n=5,6,7",
          insertion56.target_word == PG.rooted_label_word(
              6, insertion56.target_root_edge)
          and insertion67.target_word == PG.rooted_label_word(
              7, insertion67.target_root_edge))
    check("F12 the chosen ears give exact cellular facet embeddings",
          insertion56.verifies() and insertion67.verifies()
          and insertion56.cellular_map_constructed
          and insertion67.cellular_map_constructed
          and (len(insertion56.vertex_map), len(insertion56.edge_map),
               len(insertion56.face_map)) == (5, 5, 1)
          and (len(insertion67.vertex_map), len(insertion67.edge_map),
               len(insertion67.face_map)) == (14, 21, 9)
          and insertion56.image_is_fixed_diagonal_facet
          and insertion67.image_is_fixed_diagonal_facet)

    generic_insertions = tuple(
        PG.ear_insertion_certificate(n, variant, site)
        for n in (5, 6)
        for variant in (PG.DIRECT_FACE_LABELS,
                        PG.UNIVERSAL_TRIANGLE_VARIABLES)
        for site in range(n)
    )
    check("F12a every generic site preserves cells and potentials up to its ear",
          len(generic_insertions) == 22
          and all(item.verifies()
                  and item.triangle_map_exact
                  and item.cellular_map_constructed
                  and item.potential_natural_up_to_ear
                  and item.defects_natural
                  for item in generic_insertions)
          and all(len(item.vertex_map) == (5 if item.source_n == 5 else 14)
                  and len(item.face_map) == (1 if item.source_n == 5 else 9)
                  for item in generic_insertions))

    rooted_insertions = tuple(
        PG.ear_insertion_certificate(
            n,
            PG.ROOTED_TWO_PARAMETER,
            site,
            root_edge=(root, (root + 1) % n),
        )
        for n in (5, 6)
        for root in range(n)
        for site in range(n)
        if site != root
    )
    deltas5 = Counter(str(item.potential_delta) for item in rooted_insertions
                      if item.source_n == 5)
    deltas6 = Counter(str(item.potential_delta) for item in rooted_insertions
                      if item.source_n == 6)
    check("F12b all fifty rooted/site choices preserve defects with exact deltas",
          len(rooted_insertions) == 50
          and all(item.verifies() and item.defects_natural
                  for item in rooted_insertions)
          and deltas5 == Counter({"1": 10, "a": 5, "b": 5})
          and deltas6 == Counter({"1": 18, "a": 6, "b": 6}))
    check("F12c the site is essential data and a forged ear delta fails replay",
          "bare label word does not choose the site" in insertion67.scope
          and not replace(insertion56, potential_delta=0).verifies())
    check("F13 inserting between a and b or past n=7 is rejected",
          raises(ValueError, PG.unit_insertion_certificate,
                 5, (1, 2), 1)
          and raises(ValueError, PG.unit_insertion_certificate,
                     7, (1, 2), 3))

    fan_keys = {
        root: tuple(
            key for key in direct6.triangulation_keys
            if all(root in diagonal for diagonal in key)
        )
        for root in range(6)
    }
    check("F14 no fan was selected: all 14 triangulations strictly exceed six fans",
          all(len(keys) == 1 for keys in fan_keys.values())
          and len({keys[0] for keys in fan_keys.values()}) == 6
          and len(direct6.triangulation_keys) == 14)

    corrupt_edge = next(
        occurrence
        for occurrence, defect in enumerate(direct6.occurrence_defects)
        if defect != 0 and any(direct6.cycle_basis[occurrence, column] != 0
                               for column in range(
                                   direct6.cycle_basis.ncols()))
    )
    corrupted = list(direct6.occurrence_defects)
    corrupted[corrupt_edge] = -corrupted[corrupt_edge]
    check("F15 corrupting one declared edge orientation destroys telescoping",
          matrix(direct6.ring, 1, len(corrupted), corrupted)
          * matrix(direct6.ring, direct6.cycle_basis)
          != matrix(direct6.ring, 1, direct6.cycle_basis.ncols(), 0))


def main() -> None:
    print("Experiment 85 -- bounded adjacent-polygon comparison gaps")
    panel = PG.build_bounded_panel()
    by_key = {(entry.variant, entry.n): entry for entry in panel}
    section_a(panel)
    section_b(by_key)
    section_c(panel)
    section_d(by_key)
    section_e(by_key)
    section_f(by_key)
    section("G. Deterministic bounded conclusion")
    print(f"  exact assertions passed                  : {PASS}")
    print("  polygons exhausted                       : n=5,6,7 only")
    print("  generic constant-relation ranks          : 1, 5, 15")
    print("  rooted normalized D/r/constant ranks     : 3 / 2 / 1")
    print("  historical signed-root counts            : 3 versus 6")
    print("  chosen-ear adjacent maps                 : 72 exact facet embeddings")
    print()
    print(f"ALL {PASS} WORK-70 ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
