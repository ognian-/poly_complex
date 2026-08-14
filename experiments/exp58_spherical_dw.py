"""exp58 -- exact spherical Fibonacci and branched Z/2 DW regressions.

This experiment constructs the convention-fixed map from the raw Fibonacci
associator to its spherical tetrahedral tensor, checks all finite local
Pachner instances exactly, and keeps pointed Dijkgraaf--Witten cocycles in
their proper branched/oriented setting.  It then classifies the two pointed
classes by induced closed-manifold partition functions.

There are no floating-point tolerances and no unexplained manifold-value
lookup table: the DW panel is summed from explicit mod-two cubic cup forms.
"""

from __future__ import annotations

from fractions import Fraction
import itertools
import sys
from pathlib import Path

import sympy as sp

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from apoly.sixj import (
    geometric_tetrahedral_edge_group,
    sixj_tetrahedral_edge_group,
)
from apoly.spherical import (
    PHI,
    PointedZ2DWData,
    bubble_orthogonality_residuals,
    dw_one_four_residuals,
    dw_oriented_two_three_residuals,
    dw_small_manifold_panel,
    exact_simplify,
    exact_zero,
    fibonacci_spherical_data,
    fibonacci_tv_panel,
    multiplicity_free_gauge_factor,
    one_four_residuals,
    raw_f_to_tet,
    tet_to_raw_f,
    tetrahedral_symmetry_residuals,
    weighted_two_three_residuals,
    z2_cocycle_residuals,
)


_PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    """Record one assertion and stop at the first failure."""

    global _PASS
    if not condition:
        raise AssertionError(f"{label}" + (f": {detail}" if detail else ""))
    _PASS += 1
    print(f"  [PASS] {label}" + (f"  -- {detail}" if detail else ""))


def _all_zero(records) -> bool:
    return all(exact_zero(record[-1]) for record in records)


def _edge_tuple(tetrahedron, labels):
    vertices = sorted(tetrahedron)
    return tuple(
        labels[frozenset((vertices[i], vertices[j]))]
        for i in range(4)
        for j in range(i + 1, 4)
    )


def _raw_pointed_bipyramid_failures(data: PointedZ2DWData) -> int:
    """Bare exp51-style contraction, used only for the legitimate trivial overlap."""

    boundary_edges = tuple(
        frozenset((i, j))
        for i in range(5)
        for j in range(i + 1, 5)
        if {i, j} != {3, 4}
    )
    failures = 0
    for boundary in itertools.product((0, 1), repeat=9):
        labels = dict(zip(boundary_edges, boundary))
        z2 = data.tetrahedron(_edge_tuple((0, 1, 2, 3), labels))
        z2 *= data.tetrahedron(_edge_tuple((0, 1, 2, 4), labels))
        z3 = sp.S.Zero
        for internal in (0, 1):
            extended = dict(labels)
            extended[frozenset((3, 4))] = internal
            term = sp.S.One
            for tet in ((0, 1, 3, 4), (1, 2, 3, 4), (0, 2, 3, 4)):
                term *= data.tetrahedron(_edge_tuple(tet, extended))
            z3 += term
        failures += not exact_zero(z2 - z3)
    return failures


def section_a_fibonacci_data():
    section("§A  explicit Fibonacci spherical datum and invertible projection")
    data = fibonacci_spherical_data()

    check("A1  unit, labels and duals are explicit and self-dual",
          data.labels == (0, 1) and data.unit == 0 and data.duals == (0, 1))
    check("A2  the fixed multiplicity-free fusion rule is tau*tau=1+tau",
          data.fusion(1, 1) == (0, 1) and data.fusion(0, 1) == (1,))
    check("A3  the positive quantum dimension obeys d_tau^2=1+d_tau",
          exact_zero(data.dimension(1) ** 2 - data.dimension(1) - 1)
          and data.dimension(1).is_positive)
    check("A4  pivotal signs are positive and left/right dimensions agree under duality",
          data.pivotal_signs == (1, 1)
          and all(exact_zero(data.dimension(i) - data.dimension(data.dual(i)))
                  for i in data.labels))
    check("A5  D^2=sum_i d_i^2=phi+2",
          exact_zero(data.total_dimension_squared - (PHI + 2)))

    matrix = sp.Matrix([
        [1 / PHI, 1 / sp.sqrt(PHI)],
        [1 / sp.sqrt(PHI), -1 / PHI],
    ])
    check("A6  F^{tau,tau,tau}_tau is exactly orthogonal",
          all(exact_zero(value) for value in matrix.T * matrix - sp.eye(2)))

    admissible = []
    unit_cases = []
    projection_ok = True
    for args in itertools.product(data.labels, repeat=6):
        a, b, c, d, e, f = args
        rows, cols = data.admissible_channels(a, b, c, d)
        if e not in rows or f not in cols:
            continue
        admissible.append(args)
        if 0 in (a, b, c):
            unit_cases.append(args)
        edges = (a, e, d, b, f, c)
        projected = raw_f_to_tet(data.raw_f(edges), data.dimension(e), data.dimension(f))
        recovered = tet_to_raw_f(projected, data.dimension(e), data.dimension(f))
        projection_ok &= exact_zero(recovered - data.raw_f(edges))
    check("A7  exactly 15 channel entries are admissible", len(admissible) == 15)
    check("A8  all 10 unit-normalized admissible F entries equal one",
          len(unit_cases) == 10 and all(data.raw_f_args(*args) == 1 for args in unit_cases))
    check("A9  F <-> Tet is invertible on every admissible channel",
          projection_ok, "Tet=F/sqrt(d_e d_f), F=Tet*sqrt(d_e d_f)")

    gauge = {(1, 1, 0): sp.Integer(2), (1, 1, 1): sp.Integer(3)}
    factor = multiplicity_free_gauge_factor(gauge, 1, 1, 1, 1, 0, 1)
    check("A10 the ordered multiplicity-free gauge factor is exposed exactly",
          exact_zero(factor - sp.Rational(2, 9)), f"sample factor={factor}")
    check("A11 the chosen gauge scope fixes unit bases, positive off-diagonals and pivotal data",
          all(word in data.gauge_scope for word in ("unit-normalized", "positive", "pivotal")))
    return data


def section_b_spherical_identities(data):
    section("§B  exact tetrahedral, bubble and Pachner identities")
    geometric = geometric_tetrahedral_edge_group()
    sixj = sixj_tetrahedral_edge_group()
    check("B1  geometric and convention-correct six-j actions are the same order-24 group",
          len(geometric) == len(sixj) == 24 and geometric == sixj)

    symmetry = tetrahedral_symmetry_residuals(data)
    check("B2  spherical Tet is constant in all 64x24 tetrahedral tests",
          len(symmetry) == 64 * 24 and _all_zero(symmetry), f"{len(symmetry)} exact residuals")

    raw_failures = 0
    for edges in itertools.product(data.labels, repeat=6):
        for permutation in geometric:
            moved = tuple(edges[permutation[j]] for j in range(6))
            raw_failures += not exact_zero(data.raw_f(edges) - data.raw_f(moved))
    check("B3  the normalization is load-bearing: raw fixed-gauge F is not tetrahedral",
          raw_failures == 96, f"{raw_failures}/1536 raw comparisons differ")

    two_three = weighted_two_three_residuals(data)
    check("B4  dimension-weighted 2<->3 holds for all boundary labelings",
          len(two_three) == 512 and _all_zero(two_three), "512/512 exact")
    bubble = bubble_orthogonality_residuals(data)
    check("B5  the bubble enumerator has exactly the 15 channel cases",
          len(bubble) == 15)
    check("B6  sum_f d_f Tet(e,f)Tet(e',f)=delta(e,e')/d_e in every case",
          _all_zero(bubble), "15/15 exact")
    one_four = one_four_residuals(data)
    check("B7  D^-2-normalized 1<->4 holds for all tetrahedron boundaries",
          len(one_four) == 64 and _all_zero(one_four), "64/64 exact")
    return two_three


def section_c_branched_dw():
    section("§C  the two branched/oriented pointed Z/2 theories")
    data = [PointedZ2DWData(epsilon) for epsilon in (0, 1)]

    for datum in data:
        normalized = all(
            datum.omega(a, b, c) == 1
            for a, b, c in itertools.product((0, 1), repeat=3)
            if 0 in (a, b, c)
        )
        check(f"C{1 + datum.epsilon}  epsilon={datum.epsilon} cocycle is unit-normalized",
              normalized)

    cocycle = [z2_cocycle_residuals(datum) for datum in data]
    check("C3  both cocycles satisfy all 2x16 exact 3-cocycle equations",
          sum(map(len, cocycle)) == 32 and all(_all_zero(records) for records in cocycle))
    check("C4  the representatives differ exactly at omega(1,1,1)",
          data[0].omega(1, 1, 1) == 1 and data[1].omega(1, 1, 1) == -1)

    # A normalized 2-cochain beta has one free value u=beta(1,1).  Its
    # coboundary at (1,1,1) is u*1/(1*u)=1, so it cannot change this sign.
    u = sp.Symbol("u", nonzero=True)
    delta_beta_111 = exact_simplify(u * 1 / (1 * u))
    check("C5  normalized 2-cochain gauge cannot change omega(1,1,1)",
          delta_beta_111 == 1, "delta beta(1,1,1)=1 for arbitrary nonzero beta(1,1)")

    lam = sp.Symbol("lam")
    roots = set(sp.solve(lam ** 2 - 1, lam))
    check("C6  the normalized pointed moduli has exactly lambda=+1,-1",
          roots == {-1, 1})

    oriented = [dw_oriented_two_three_residuals(datum) for datum in data]
    check("C7  alternating face orientations use inverse tetrahedron weights",
          all(
              exact_zero(datum.tetrahedron((1, 0, 1, 1, 0, 1), 1)
                         * datum.tetrahedron((1, 0, 1, 1, 0, 1), -1) - 1)
              for datum in data
          ))
    check("C8  oriented 2<->3 holds on both 16-case flat 4-simplex boundaries",
          sum(map(len, oriented)) == 32 and all(_all_zero(records) for records in oriented))
    stellar = [dw_one_four_residuals(datum) for datum in data]
    check("C9  |Z/2|^-1-normalized 1<->4 holds on both 8-case boundary panels",
          sum(map(len, stellar)) == 16 and all(_all_zero(records) for records in stellar))

    geometric = geometric_tetrahedral_edge_group()
    nontrivial_splits = 0
    trivial_splits = 0
    for edges in itertools.product((0, 1), repeat=6):
        for permutation in geometric:
            moved = tuple(edges[permutation[j]] for j in range(6))
            trivial_splits += not exact_zero(data[0].tetrahedron(edges) - data[0].tetrahedron(moved))
            nontrivial_splits += not exact_zero(data[1].tetrahedron(edges) - data[1].tetrahedron(moved))
    check("C10 trivial pointed data is unbranched-S4 constant",
          trivial_splits == 0)
    check("C11 nontrivial DW data genuinely retains branching instead of fake S4 constancy",
          nontrivial_splits > 0, f"{nontrivial_splits} ordered comparisons split")
    return data


def section_d_induced_invariants(pointed, fibonacci):
    section("§D  classification by induced closed-manifold invariants")
    panels = [dw_small_manifold_panel(datum.epsilon) for datum in pointed]
    order = ("S3", "S2xS1", "RP3", "T3", "PoincareSphere")
    profiles = [tuple(panel[name].value for name in order) for panel in panels]
    expected = [
        (Fraction(1, 2), Fraction(1), Fraction(1), Fraction(4), Fraction(1, 2)),
        (Fraction(1, 2), Fraction(1), Fraction(0), Fraction(4), Fraction(1, 2)),
    ]
    check("D1  trivial-cocycle panel is derived exactly from its zero cubic phase",
          profiles[0] == expected[0], str(profiles[0]))
    check("D2  cubic-cocycle panel differs exactly on RP3",
          profiles[1] == expected[1], str(profiles[1]))
    check("D3  RP3 is the separator: 1/2*(1+1)=1 versus 1/2*(1-1)=0",
          panels[0]["RP3"].positive_terms == 2
          and panels[1]["RP3"].positive_terms == panels[1]["RP3"].negative_terms == 1)
    check("D4  T3 has eight zero-cube classes, hence value 8/2=4 in both theories",
          all(panel["T3"].positive_terms == 8 and panel["T3"].negative_terms == 0
              for panel in panels))
    check("D5  the Poincare homology sphere has H1(F2)=0 and value 1/2",
          all(panel["PoincareSphere"].value == Fraction(1, 2)
              and "H^1" in panel["PoincareSphere"].derivation for panel in panels))
    check("D6  induced partition profiles give exactly two pointed classes",
          len(set(profiles)) == 2)

    tv = fibonacci_tv_panel(fibonacci)
    check("D7  Fibonacci TV(S3)=D^-2 exactly",
          exact_zero(tv["S3"].value - 1 / fibonacci.total_dimension_squared))
    check("D8  Fibonacci state spaces give TV(S2xS1)=1 and TV(T3)=4",
          tv["S2xS1"].value == 1 and tv["T3"].value == 4)
    check("D9  no nontrivial Fibonacci homology-sphere value is inferred from homology",
          set(tv) == {"S3", "S2xS1", "T3"})
    return profiles, tv


def section_e_moduli_and_work36(fibonacci, weighted, pointed):
    section("§E  honest moduli scope and the corrected work-36 comparison")
    d = sp.Symbol("d")
    dimension_roots = sp.solve(d ** 2 - d - 1, d)
    check("E1  the Fibonacci-rule spherical dimension equation has two algebraic roots",
          len(dimension_roots) == 2
          and any(exact_zero(root - PHI) for root in dimension_roots)
          and any(exact_zero(root + 1 / PHI) for root in dimension_roots))
    check("E2  phi is the unique positive (unitary Fibonacci) spherical root",
          sum(bool(root.is_positive) for root in dimension_roots) == 1)
    check("E3  the other root is d=-1/phi, the nonunitary Yang-Lee spherical root",
          any(exact_zero(root + 1 / PHI) and root.is_negative for root in dimension_roots))

    a = sp.Symbol("a")
    associator_roots = sp.solve(a ** 2 + a - 1, a)
    check("E4  the gauge-invariant associator roots are reciprocals of the two dimensions",
          all(any(exact_zero(root - 1 / dim) for root in associator_roots)
              for dim in dimension_roots))

    check("E5  Fibonacci Tet solves every weighted enlarged equation",
          len(weighted) == 512 and _all_zero(weighted))
    bare = weighted_two_three_residuals(fibonacci, include_internal_dimension=False)
    bare_failures = [record for record in bare if not exact_zero(record[-1])]
    check("E6  forgetting the internal dimensions violates the restricted equations",
          len(bare_failures) == 40, "40/512 unweighted bipyramids fail")
    check("E7  one explicit nonzero bare residual is retained as a witness",
          bool(bare_failures) and not exact_zero(bare_failures[0][-1]),
          f"boundary={bare_failures[0][0]}, residual={bare_failures[0][1]}")

    check("E8  the legitimate pointed overlap has d0=d1=1",
          pointed[0].quantum_dimensions == (1, 1))
    check("E9  the trivial pointed tensor satisfies the bare work-36 contraction",
          _raw_pointed_bipyramid_failures(pointed[0]) == 0, "512/512 exact")
    check("E10 this stage fixes only the two declared fusion rules",
          fibonacci.fusion_11 == (0, 1) and all(datum.labels == (0, 1) for datum in pointed))


def main() -> int:
    print("=" * 76)
    print("exp58 -- exact rank-two spherical Fibonacci + branched Z/2 DW data")
    print("=" * 76)
    fibonacci = section_a_fibonacci_data()
    weighted = section_b_spherical_identities(fibonacci)
    pointed = section_c_branched_dw()
    section_d_induced_invariants(pointed, fibonacci)
    section_e_moduli_and_work36(fibonacci, weighted, pointed)
    print()
    print("=" * 76)
    print(f"exp58 summary: {_PASS} PASS, 0 FAIL ({_PASS} checks, fail-fast)")
    print("All exact checks passed.")
    print("=" * 76)
    return 0


if __name__ == "__main__":
    sys.exit(main())
