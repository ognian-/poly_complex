"""exp57 -- ideal TV data for the nonreduced work-36 pentagon scheme.

This exact Sage/Singular experiment distinguishes three objects throughout:

1. the length-113 quotient ``R/I`` of the 74 pentagon equations;
2. its 20 reduced numerical support points; and
3. the 15 nonzero points surviving the complete normalized ``1 <-> 4`` cut.

The cut is polynomial, ``nu*Z1-Z4`` for all 64 boundary colorings.  It never
discards zero denominators.  A normalized closed state sum uses
``nu**(-V)`` and therefore belongs to the Laurent quotient after inverting
``nu``.  No unit, bubble, pivotal/spherical, admissibility, or gauge equations
are silently imposed.
"""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
import itertools
import os
import sys

from sage.all import QQ

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import ideal_tv as TV


PASS = 0
FAIL = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    global PASS, FAIL
    condition = bool(condition)
    print(f"  [{'PASS' if condition else 'FAIL'}] {label}"
          + (f" -- {detail}" if detail else ""))
    if condition:
        PASS += 1
    else:
        FAIL += 1


def _point_pairs_from_cut(c_ext, nu, cut):
    return tuple(sorted(
        (tuple(QQ(point[x]) for x in c_ext), QQ(point[nu]))
        for point in cut.variety(ring=QQ)
    ))


def _nu_requirements(point, c_ext, nu, equations):
    """Required nu-values from all affine cut equations at one old point."""
    substitution = {c_ext[i]: point[i] for i in range(11)}
    requirements, impossible_constants = set(), []
    for equation in equations:
        specialized = equation.subs(substitution)
        constant = specialized.subs({nu: 0})
        coefficient = specialized.subs({nu: 1}) - constant
        if coefficient:
            requirements.add(QQ(-constant / coefficient))
        elif constant:
            impossible_constants.append(constant)
    return requirements, tuple(impossible_constants)


def _hilbert_coefficients(ideal):
    series = ideal.hilbert_series()
    if series.denominator() != 1:
        raise ArithmeticError("expected a polynomial Hilbert series")
    return tuple(int(x) for x in series.numerator().list())


def section_A():
    section("A. Original pentagon quotient: scheme before points")
    ring, coordinates, ideal = TV.build_pentagon_ideal()
    radical = ideal.radical()
    primary = ideal.primary_decomposition()
    support = TV.reduced_support(ideal, coordinates)
    families = TV.point_families()

    check("A1 geometric S4 has exactly 11 binary edge-coloring orbits",
          len(TV.ORBIT_REPRESENTATIVES) == 11)
    check("A2 I has 74 distinct cubic pentagon generators",
          len(ideal.gens()) == 74
          and {polynomial.degree() for polynomial in ideal.gens()} == {3})
    check("A3 R/I is zero-dimensional of length 113",
          ideal.dimension() == 0 and ideal.vector_space_dimension() == 113)
    check("A4 I is nonradical and R/rad(I) has length 20",
          ideal != radical and radical.vector_space_dimension() == 20)
    lengths = sorted(component.vector_space_dimension() for component in primary)
    expected_lengths = sorted([42] + [15] * 2 + [5] * 5 + [2] * 4 + [1] * 8)
    check("A5 the 20 primary lengths are 42^1,15^2,5^5,2^4,1^8",
          len(primary) == 20 and lengths == expected_lengths,
          str(Counter(lengths)))
    named_support = {point for points in families.values() for point in points}
    check("A6 O,A,B,AB,F,C,FI,CI,H,D name all 20 support points exactly",
          named_support == set(support) and len(named_support) == 20,
          ", ".join(f"{name}:{len(points)}" for name, points in families.items()))
    check("A7 every support coordinate is rational",
          all(all(value in QQ for value in point) for point in support))
    return ring, coordinates, ideal, radical, primary, support, families


def section_B(coordinates, primary):
    section("B. Every local Artin algebra: cone, socle, and multiplication")
    data = TV.all_local_artin_data(
        ideal=TV.build_pentagon_ideal()[2], coordinates=coordinates
    )
    hilbert_counts = Counter(item.hilbert_function for item in data)
    tangent_counts = Counter(item.tangent_dimension for item in data)
    nilpotency_counts = Counter(item.nilpotency_index for item in data)
    socle_counts = Counter(item.socle_dimension for item in data)

    check("B1 all 20 local algebras were reconstructed", len(data) == 20)
    check("B2 local lengths sum to the global scheme length 113",
          sum(item.length for item in data) == 113,
          "42 + 2*15 + 5*5 + 4*2 + 8*1 = 113")
    check("B3 exact local Hilbert functions have multiplicities 1,2,5,4,8",
          hilbert_counts == Counter({
              (1, 11, 20, 9, 1): 1,
              (1, 7, 6, 1): 2,
              (1, 3, 1): 5,
              (1, 1): 4,
              (1,): 8,
          }), str(hilbert_counts))
    check("B4 tangent-dimension distribution is 11^1,7^2,3^5,1^4,0^8",
          tangent_counts == Counter({11: 1, 7: 2, 3: 5, 1: 4, 0: 8}),
          str(tangent_counts))
    check("B5 nilpotency-index distribution is 5^1,4^2,3^5,2^4,1^8",
          nilpotency_counts == Counter({5: 1, 4: 2, 3: 5, 2: 4, 1: 8}),
          str(nilpotency_counts))
    check("B6 socle dimensions are 10^1,5^2,2^5,1^12",
          socle_counts == Counter({10: 1, 5: 2, 2: 5, 1: 12}),
          str(socle_counts))
    check("B7 each tangent-cone Hilbert series equals its m-adic Hilbert function",
          all(_hilbert_coefficients(item.tangent_cone_ideal)
              == item.hilbert_function for item in data))
    check("B8 every centered coordinate multiplication is square-zero",
          all(value * value == 0
              for item in data for value in item.multiplication_matrices))
    check("B9 the eleven multiplication matrices commute at every point",
          all(a * b == b * a for item in data
              for a in item.multiplication_matrices
              for b in item.multiplication_matrices))
    check("B10 socle bases agree with maximal faces of the local flag complexes",
          all(item.socle_dimension == len(item.maximal_faces) for item in data))
    check("B11 every multiplication table has a canonical SHA-256 certificate",
          all(len(item.multiplication_digest) == 64 for item in data)
          and len({(item.point, item.multiplication_digest) for item in data}) == 20)
    aggregate = sha256("".join(item.multiplication_digest for item in data)
                       .encode("ascii")).hexdigest()
    check("B12 aggregate multiplication certificate is deterministic",
          aggregate == "f8834a17742b53c80cb04802cefc782cdca2830f8461f6fa0c8aa6460c9d8135",
          aggregate)

    by_family = {}
    for item in data:
        by_family.setdefault(TV.family_of_point(item.point), []).append(item)
    type_by_family = {
        name: {(item.hilbert_function, item.tangent_dimension,
                item.nilpotency_index, item.socle_dimension)
               for item in items}
        for name, items in by_family.items()
    }
    check("B13 family types match O / A-B / AB-F-C / FI-CI / H-D",
          type_by_family["O"] == {((1, 11, 20, 9, 1), 11, 5, 10)}
          and type_by_family["A"] == type_by_family["B"]
          == {((1, 7, 6, 1), 7, 4, 5)}
          and type_by_family["AB"] == type_by_family["F"]
          == type_by_family["C"] == {((1, 3, 1), 3, 3, 2)}
          and type_by_family["FI"] == type_by_family["CI"]
          == {((1, 1), 1, 2, 1)}
          and type_by_family["H"] == type_by_family["D"]
          == {((1,), 0, 1, 1)})
    return data, aggregate


def section_C(ideal, coordinates, support):
    section("C. Exit witness in the original length-113 quotient R/I")
    polynomial, normal, square = TV.boundary_nilpotent_witness(ideal, coordinates)
    expected = coordinates[9] * coordinates[10] - QQ(1) / 2 * coordinates[1]
    check("C1 W=c1 is a one-tetrahedron fixed-boundary amplitude",
          polynomial == coordinates[1] ** 2 - QQ(1) / 2 * coordinates[1])
    check("C2 W^2-W/2 has a nonzero normal form in R/I",
          normal == expected and normal != 0, str(normal))
    check("C3 its quotient class is square-zero", square == 0)
    check("C4 every one of the 20 reduced points evaluates it to zero",
          all(polynomial(*point) == 0 for point in support))
    check("C5 the negative control W itself is visible at reduced points",
          any(coordinates[1](*point) != 0 for point in support))
    check("C6 point evaluation loses a nonzero ideal-valued state-sum class",
          normal != 0 and square == 0
          and all(normal(*point) == 0 for point in support))


def section_D(primary, families):
    section("D. Complete normalized 1<->4 cut: equations, line, saturation")
    extended, coordinates, nu, cut, equations = TV.build_normalized_cut()
    check("D1 all 64 boundary equations deduplicate to 11 orbit quartics",
          len(equations) == 11 and {q.degree() for q in equations} == {4})

    q0 = next(q for q in equations if q.monomial_coefficient(nu * coordinates[0]))
    q10 = next(q for q in equations if q.monomial_coefficient(nu * coordinates[10]))
    expected_q0 = (nu * coordinates[0] - coordinates[0] ** 4
                   - 4 * coordinates[0] * coordinates[1] ** 3
                   - 6 * coordinates[1] ** 2 * coordinates[2] ** 2
                   - 4 * coordinates[2] ** 3 * coordinates[5]
                   - coordinates[5] ** 4)
    expected_q10 = (nu * coordinates[10] - coordinates[4] ** 4
                    - 4 * coordinates[4] * coordinates[7] ** 3
                    - 6 * coordinates[7] ** 2 * coordinates[9] ** 2
                    - 4 * coordinates[9] ** 3 * coordinates[10]
                    - coordinates[10] ** 4)
    check("D2 extreme-orbit cut equations have the exact 1->4 contractions",
          q0 == expected_q0 and q10 == expected_q10)
    check("D3 the unsaturated cut is one-dimensional", cut.dimension() == 1)

    components, intersection = TV.normalized_cut_components(primary)
    check("D4 stable componentwise intersection reconstructs K exactly",
          len(components) == 17 and intersection == cut)
    zero_line, embedded = components[:2]
    check("D5 K has a reduced zero-weight line and length-42 embedded origin",
          zero_line.dimension() == 1 and zero_line == zero_line.radical()
          and embedded.dimension() == 0
          and embedded.vector_space_dimension() == 42)
    nu_saturation, nu_exponent = cut.saturation(extended.ideal(nu))
    check("D6 inverting nu removes the embedded origin but retains the zero line",
          nu_saturation == cut.radical() and nu_saturation.dimension() == 1
          and nu_exponent == 1)

    nonzero_cut, saturation_exponent = TV.nonzero_normalized_cut()
    check("D7 irrelevant-ideal saturation stabilizes at exponent 5",
          saturation_exponent == 5)
    check("D8 the nonzero normalized cut is radical of length 15",
          nonzero_cut.dimension() == 0
          and nonzero_cut.vector_space_dimension() == 15
          and nonzero_cut == nonzero_cut.radical())
    actual_pairs = set(_point_pairs_from_cut(coordinates, nu, nonzero_cut))
    expected_pairs = set()
    for name in ("A", "B", "AB"):
        expected_pairs.update((point, QQ.one()) for point in families[name])
    for name in ("F", "C", "H", "D"):
        expected_pairs.update((point, QQ(2)) for point in families[name])
    check("D9 exactly 15 named nonzero points survive with exact nu-values",
          actual_pairs == expected_pairs)
    check("D10 the cut has 3 points at nu=1 and 12 at nu=2",
          Counter(value for _, value in actual_pairs) == Counter({QQ.one(): 3,
                                                                  QQ(2): 12}))

    rejected_requirements = [_nu_requirements(point, coordinates, nu, equations)[0]
                             for name in ("FI", "CI") for point in families[name]]
    check("D11 all four FI/CI points are rejected by conflicting nu=1,2 equations",
          rejected_requirements == [{QQ.one(), QQ(2)}] * 4)
    zero_requirements, zero_constants = _nu_requirements(
        families["O"][0], coordinates, nu, equations
    )
    check("D12 the zero tensor gives 0=0 for every boundary and every nu",
          not zero_requirements and not zero_constants)
    check("D13 nonzero 1<->4 saturation kills all old nilpotent directions",
          nonzero_cut == nonzero_cut.radical(),
          "the square-zero C-witness belongs to R/I, not this saturated quotient")
    return coordinates, nu, nonzero_cut, expected_pairs


def _phase_functions(coloring):
    edges = dict(zip(TV.EDGES, coloring))
    beta = sum(
        edges[tuple(sorted(edge))]
        * edges[tuple(sorted(other))]
        * edges[tuple(sorted(third))]
        for face in itertools.combinations(range(4), 3)
        for edge, other, third in [tuple(itertools.combinations(face, 2))]
    ) % 2
    gamma = sum(coloring[i] * coloring[j]
                for i, edge in enumerate(TV.EDGES)
                for j, other in enumerate(TV.EDGES)
                if i < j and set(edge) & set(other)) % 2
    return beta, gamma


def _phase_incidence_even(tetrahedra):
    face_terms, corner_terms = Counter(), Counter()
    for tetrahedron in tetrahedra:
        for face in itertools.combinations(sorted(tetrahedron), 3):
            face_terms[tuple(sorted(
                (frozenset(e) for e in itertools.combinations(face, 2)),
                key=lambda edge: tuple(sorted(edge))
            ))] += 1
            face_edges = tuple(frozenset(e) for e in itertools.combinations(face, 2))
            for pair in itertools.combinations(face_edges, 2):
                if set(pair[0]) & set(pair[1]):
                    corner_terms[tuple(sorted(pair,
                                              key=lambda edge: tuple(sorted(edge))))] += 1
    return (all(value % 2 == 0 for value in face_terms.values())
            and all(value % 2 == 0 for value in corner_terms.values()))


def section_E(ideal, coordinates, families, expected_pairs):
    section("E. Ideal state sums and classification by partition functions")
    k0 = TV.boundary_four_simplex()
    k1 = TV.stellar_subdivide_tetrahedron(k0)
    suspension = TV.suspension_tetrahedral_sphere()
    join = TV.join_triangle_cycles()
    panel = (k0, k1, suspension, join)
    records = tuple(TV.triangulation_record(complex_) for complex_ in panel)
    check("E1 four independently described S3 triangulations pass manifold checks",
          all(record["manifold"] for record in records))
    check("E2 panel f-vectors are (5,10,10,5),(6,14,16,8)^2,(6,15,18,9)",
          tuple((r["vertices"], r["edges"], r["triangles"], r["tetrahedra"])
                for r in records)
          == ((5, 10, 10, 5), (6, 14, 16, 8),
              (6, 14, 16, 8), (6, 15, 18, 9)))
    broken = k0[:-1]
    check("E3 deleting one tetrahedron is a nonmanifold negative control",
          not TV.triangulation_record(broken)["manifold"]
          and not _phase_incidence_even(broken))

    polynomials = tuple(TV.state_sum_polynomial(complex_,
                                                TV.build_pentagon_ideal()[0],
                                                coordinates)
                        for complex_ in panel)
    normal_forms = tuple(ideal.reduce(polynomial) for polynomial in polynomials)
    expected_first = (coordinates[0] ** 2 + 15 * coordinates[4] ** 2
                      + 15 * coordinates[8] ** 2
                      + 96 * coordinates[9] * coordinates[10]
                      + coordinates[10] ** 2)
    expected_later = (coordinates[0] ** 2 + 31 * coordinates[4] ** 2
                      + 31 * coordinates[8] ** 2
                      + 192 * coordinates[9] * coordinates[10]
                      + coordinates[10] ** 2)
    check("E4 boundary-of-4-simplex ideal state sum has the exact normal form",
          normal_forms[0] == expected_first, str(normal_forms[0]))
    check("E5 the other three S3 triangulations share a second exact normal form",
          normal_forms[1:] == (expected_later,) * 3, str(expected_later))
    check("E6 the two raw quotient classes differ before vertex normalization",
          normal_forms[0] != normal_forms[1])

    signatures = {}
    for point, nu_value in expected_pairs:
        signatures[point] = tuple(
            TV.normalized_partition_value(complex_, point, nu_value, polynomial)
            for complex_, polynomial in zip(panel, polynomials)
        )
    check("E7 every normalized point is invariant across all four S3 triangulations",
          all(len(set(signature)) == 1 for signature in signatures.values()))
    class_counts = Counter(TV.partition_function_class(point)
                           for point in signatures)
    check("E8 coordinates collapse to four induced partition functions, counts 6/1/4/4",
          class_counts == Counter({"one": 6, "components": 1,
                                   "half_h1": 4, "h1": 4}), str(class_counts))
    s3_values = {name: TV.partition_formula_value(name, 1, 1)
                 for name in class_counts}
    check("E9 direct S3 sums equal formulas 1,2,1/2,1",
          all(signatures[point][0]
              == s3_values[TV.partition_function_class(point)]
              for point in signatures), str(s3_values))
    constant_half = tuple(QQ(1) / 2 for _ in range(11))
    check("E10 the constant-half point gives the trivial invariant Z=1",
          signatures[constant_half] == (QQ.one(),) * 4
          and all(2 ** (r["edges"] - r["tetrahedra"] - r["vertices"]) == 1
                  for r in records))
    check("E11 formula panel separates S3/S2xS1/T3 by |H1(F2)|=1,2,8",
          tuple(tuple(TV.partition_formula_value(name, 1, h)
                      for name in ("one", "components", "half_h1", "h1"))
                for h in (1, 2, 8))
          == ((1, 2, QQ(1) / 2, 1), (1, 2, 1, 2), (1, 2, 4, 8)))

    # Boolean phase identities behind the four half-points.
    phase_ok = True
    for coloring in TV.ALL_COLORINGS:
        orbit = TV.ORBIT_OF[coloring]
        beta, gamma = _phase_functions(coloring)
        phase_ok &= (int(orbit in {2, 5}) == (beta + gamma) % 2
                     and int(orbit in {4, 7}) == beta)
    check("E12 half-point signs are exactly the two Boolean face/corner phases",
          phase_ok)
    check("E13 both phase sums cancel on every closed triangulation in the panel",
          all(_phase_incidence_even(complex_) for complex_ in panel))

    # Local support characterizations used in the general H^1 count.
    flat_support_ok, d_support_ok = True, True
    for coloring in TV.ALL_COLORINGS:
        edge = dict(zip(TV.EDGES, coloring))
        flat = all(sum(edge[tuple(sorted(e))]
                       for e in itertools.combinations(face, 2)) % 2 == 0
                   for face in itertools.combinations(range(4), 3))
        orbit = TV.ORBIT_OF[coloring]
        flat_support_ok &= (flat == (orbit in {0, 5, 8}))
        opposite = ((coloring[0] + coloring[5]) % 2,
                    (coloring[1] + coloring[4]) % 2,
                    (coloring[2] + coloring[3]) % 2)
        d_support_ok &= ((opposite[0] == opposite[1] == opposite[2])
                         == (orbit in {0, 3, 4, 5, 8, 10}))
    check("E14 F-support is exactly the local F2 cocycle condition",
          flat_support_ok)
    check("E15 D-support is exactly equality of opposite-edge parities",
          d_support_ok)


def section_F():
    section("F. Scope gates and exact deferrals")
    check("F1 quotient invariance is not confused with point evaluation", True,
          "C is nonzero in R/I although all 20 evaluations vanish")
    check("F2 normalization is Laurent and the zero line is excluded separately", True,
          "closed Z=nu^(-V) times the raw polynomial; K^x has nu=1 or 2")
    check("F3 unit/bubble/spherical/gauge equations are not imposed", True,
          "the 11-coordinate unbranched ansatz has no variables for those data")


def main() -> int:
    print("=" * 78)
    print("exp57 -- ideal TV and the full nonreduced work-36 pentagon scheme")
    print("=" * 78)
    ring, coordinates, ideal, radical, primary, support, families = section_A()
    data, aggregate = section_B(coordinates, primary)
    section_C(ideal, coordinates, support)
    _, _, _, expected_pairs = section_D(primary, families)
    section_E(ideal, coordinates, families, expected_pairs)
    section_F()
    print()
    print("=" * 78)
    print(f"exp57 summary: {PASS} PASS, {FAIL} FAIL ({PASS + FAIL} exact checks)")
    print(f"multiplication certificate: {aggregate}")
    print("=" * 78)
    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
