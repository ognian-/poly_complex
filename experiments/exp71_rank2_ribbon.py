"""Experiment 71 -- exact fixed rank-two braided/ribbon gauge classes.

Run with Environment A's Sage interpreter::

    sage -python experiments/exp71_rank2_ribbon.py

The experiment exhausts the two pointed ``Z/2`` associators and the fixed
Fibonacci/Yang--Lee pair.  It solves both hexagon families, quotients the
declared normalized vertex gauge, checks ribbon balancing and full
reverse/mirror/Galois convention data, and records a literal compatibility
test for each of Work 42's 20 reduced points.  It does not range over
``X^2=1+nX`` for arbitrary ``n`` and does not promote modular candidates to
modular categories before Work 57's exact ``S`` calculation.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import itertools
import os
import sys

from sage.all import PolynomialRing, QQ, matrix

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import rank2_braiding as R2


PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    global PASS
    condition = bool(condition)
    print(f"  [{'PASS' if condition else 'FAIL'}] {label}"
          + (f" -- {detail}" if detail else ""))
    if not condition:
        raise AssertionError(label)
    PASS += 1


def rejects(label: str, exception: type[BaseException], action) -> None:
    try:
        action()
    except exception:
        check(label, True)
        return
    check(label, False, f"expected {exception.__name__}")


def _zero(values) -> bool:
    return all(value == 0 for value in values)


def _orbit(key: str) -> R2.RibbonOrbit:
    return tuple(item for item in R2.ribbon_orbits() if item.key == key)[0]


def independent_positive_hexagon_ideal(associator: R2.AssociatorDatum) -> bool:
    """Rebuild the positive hexagon ideal without the module's braid objects.

    This is the scalar form of Bonderson's multiplicity-free hexagon equation
    (2.78).  Equality with the displayed ideal is a completeness certificate,
    rather than a scan through candidate roots of unity.
    """

    field = R2.rank2_exact_field().field
    if associator.rule == "pointed_z2":
        polynomial_ring = PolynomialRing(field, "r0")
        r_zero = polynomial_ring.gen()
        r_values = {0: r_zero}
    else:
        polynomial_ring = PolynomialRing(field, names=("r0", "r1"))
        r_zero, r_one = polynomial_ring.gens()
        r_values = {0: r_zero, 1: r_one}

    def raw_r(a: int, b: int, c: int):
        return polynomial_ring.one() if a == 0 or b == 0 else r_values[c]

    residuals = []
    for a, b, c, d in itertools.product(R2.LABELS, repeat=4):
        e_channels = tuple(
            e for e in associator.fusion(a, c)
            if d in associator.fusion(e, b)
        )
        g_channels = tuple(
            g for g in associator.fusion(c, b)
            if d in associator.fusion(a, g)
        )
        f_channels = tuple(
            f for f in associator.fusion(a, b)
            if d in associator.fusion(f, c)
        )
        for e, g in itertools.product(e_channels, g_channels):
            left = (
                raw_r(a, c, e)
                * associator.raw_f_args(a, c, b, d, e, g)
                * raw_r(b, c, g)
            )
            right = sum((
                associator.raw_f_args(c, a, b, d, e, f)
                * raw_r(f, c, d)
                * associator.raw_f_args(a, b, c, d, f, g)
                for f in f_channels
            ), polynomial_ring.zero())
            residuals.append(polynomial_ring(left - right))
    actual = polynomial_ring.ideal(residuals)
    if associator.rule == "pointed_z2":
        expected = polynomial_ring.ideal([
            r_zero**2 - associator.pointed_lambda
        ])
    else:
        expected = polynomial_ring.ideal([
            r_one**2 + associator.a * r_one + 1,
            r_zero * r_one - associator.a * (1 - r_one),
        ])
    return actual == expected


def independent_balancing_twists(
    associator: R2.AssociatorDatum, braid: R2.BraidingDatum
) -> set:
    """Solve every rank-two balancing equation as one univariate gcd."""

    field = R2.rank2_exact_field().field
    polynomial_ring = PolynomialRing(field, "theta")
    theta = polynomial_ring.gen()
    twists = (polynomial_ring.one(), theta)
    common = None
    for a, b in itertools.product(R2.LABELS, repeat=2):
        for c in associator.fusion(a, b):
            residual = polynomial_ring(
                twists[c]
                - braid.r(associator, a, b, c)
                * braid.r(associator, b, a, c)
                * twists[a] * twists[b]
            )
            if residual:
                common = residual if common is None else common.gcd(residual)
    if common is None:
        raise AssertionError("balancing oracle found no nontrivial equation")
    return {root for root, _ in common.roots(field) if root != 0}


def section_a() -> None:
    section("A. Exact fields and the Galois-compatible Yang--Lee spherical datum")
    exact = R2.rank2_exact_field()
    field = exact.field
    zeta = exact.zeta5
    b_f = exact.b_fibonacci
    b_y = exact.b_yang_lee

    check("A1 L=QQ(zeta_5,b_F,b_Y) is represented as an exact degree-16 field",
          exact.degree == 16 and len(field.automorphisms()) == 16)
    check("A2 zeta_5 is a primitive fifth root in the declared embedding",
          zeta**5 == 1 and zeta != 1
          and zeta**4 + zeta**3 + zeta**2 + zeta + 1 == 0)
    embedded_b_f = exact.embedding(b_f)
    embedded_b_y = exact.embedding(b_y)
    check("A3 b_F and b_Y are the selected real-positive/imaginary-positive roots",
          b_f**4 + b_f**2 - 1 == 0
          and b_y**4 + b_y**2 - 1 == 0
          and b_f**2 == zeta + zeta**-1
          and b_y**2 == zeta**2 + zeta**-2
          and embedded_b_f.imag() == 0 and embedded_b_f.real() > 0
          and embedded_b_y.real() == 0 and embedded_b_y.imag() > 0)
    check("A4 i=b_F*b_Y is exact and the pointed field is at most QQ(i)",
          exact.imaginary_unit == b_f * b_y
          and exact.imaginary_unit**2 == -1)
    check("A5 the named automorphisms act on every chosen generator",
          exact.galois_sigma(zeta) == zeta**2
          and exact.galois_sigma(b_f) == b_y
          and exact.galois_sigma(b_y) == b_f
          and exact.complex_conjugation(zeta) == zeta**-1
          and exact.complex_conjugation(b_f) == b_f
          and exact.complex_conjugation(b_y) == -b_y)

    associators = {item.key: item for item in R2.fixed_associators()}
    check("A6 exactly the two pointed and two nonpointed associators are retained",
          tuple(associators) == (
              "z2_trivial", "z2_cocycle", "fibonacci", "yang_lee"
          ))
    fibonacci = associators["fibonacci"]
    yang_lee = associators["yang_lee"]
    fib_pivotal = R2.pivotal_structures("fibonacci")[0]
    yl_pivotal = R2.pivotal_structures("yang_lee")[0]
    check("A7 both nonpointed F blocks obey a^2+a=1, b^2=a and F^2=1",
          all(
              datum.a**2 + datum.a == 1
              and datum.b**2 == datum.a
              and datum.f_matrix(1, 1, 1, 1)[2]**2 == matrix(field, 2, 2, 1)
              for datum in (fibonacci, yang_lee)
          ))
    check("A8 the spherical dimensions are the two roots of d^2=d+1",
          fib_pivotal.dimensions[1] == 1 / fibonacci.a
          and yl_pivotal.dimensions[1] == 1 / yang_lee.a
          and all(p.dimensions[1]**2 == p.dimensions[1] + 1
                  for p in (fib_pivotal, yl_pivotal)))
    check("A9 Yang--Lee fixes q_X=1/b_Y=-i/sqrt(phi), not its opposite branch",
          fib_pivotal.dimension_roots[1] == 1 / b_f
          and yl_pivotal.dimension_roots[1] == 1 / b_y
          and exact.galois_sigma(fib_pivotal.dimension_roots[1])
          == yl_pivotal.dimension_roots[1])

    galois_tet = all(
        exact.galois_sigma(
            fibonacci.raw_f(edges)
            / (fib_pivotal.dimension_roots[edges[1]]
               * fib_pivotal.dimension_roots[edges[4]])
        )
        == (
            yang_lee.raw_f(edges)
            / (yl_pivotal.dimension_roots[edges[1]]
               * yl_pivotal.dimension_roots[edges[4]])
        )
        for edges in R2.ALL_COLORINGS
    )
    check("A10 sigma sends all 64 Fibonacci spherical Tet entries to Yang--Lee",
          galois_tet)

    symmetry = R2.spherical_tetrahedral_residuals(yang_lee, yl_pivotal)
    check("A11 Yang--Lee Tet passes all 64x24 tetrahedral comparisons exactly",
          len(symmetry) == 1536 and _zero(symmetry), "1536/1536")
    two_three = R2.spherical_weighted_two_three_residuals(yang_lee, yl_pivotal)
    check("A12 Yang--Lee passes all dimension-weighted 2<->3 instances",
          len(two_three) == 512 and _zero(two_three), "512/512")
    bubble = R2.spherical_bubble_residuals(yang_lee, yl_pivotal)
    check("A13 Yang--Lee passes every spherical bubble/channel identity",
          len(bubble) == 15 and _zero(bubble), "15/15")
    one_four = R2.spherical_one_four_residuals(yang_lee, yl_pivotal)
    check("A14 Yang--Lee passes every D^-2-normalized 1<->4 identity",
          len(one_four) == 64 and _zero(one_four), "64/64")


def section_b() -> None:
    section("B. Pivotal choices, gauge quotient, and stabilizers before counting")
    associators = R2.fixed_associators()
    pivotal = {item.key: R2.pivotal_structures(item.key) for item in associators}
    check("B1 each pointed associator has exactly the two characters p_X=+1,-1",
          all(tuple(p.sign for p in pivotal[key]) == (1, -1)
              for key in ("z2_trivial", "z2_cocycle")))
    check("B2 Fibonacci and Yang--Lee each have the unique character p_X=+1",
          all(tuple(p.sign for p in pivotal[key]) == (1,)
              for key in ("fibonacci", "yang_lee")))

    monoidal = True
    dimension_character = True
    root_convention = True
    self_dual = True
    for associator in associators:
        self_dual &= all(
            tuple(
                dual for dual in R2.LABELS
                if 0 in associator.fusion(label, dual)
                and 0 in associator.fusion(dual, label)
            ) == (label,)
            for label in R2.LABELS
        )
        for pivot in pivotal[associator.key]:
            signs = (1, pivot.sign)
            for a in R2.LABELS:
                for b in R2.LABELS:
                    for c in associator.fusion(a, b):
                        monoidal &= signs[a] * signs[b] == signs[c]
                    dimension_character &= (
                        pivot.dimensions[a] * pivot.dimensions[b]
                        == sum(pivot.dimensions[c]
                               for c in associator.fusion(a, b))
                    )
            root_convention &= all(
                pivot.dimension_roots[label] ** 2 == pivot.dimensions[label]
                for label in R2.LABELS
            )
    check("B3 all six retained pivotal structures satisfy every fusion summand relation",
          monoidal and sum(map(len, pivotal.values())) == 6)
    check("B4 unique self-duality, dimension characters, and all root squares are explicit",
          self_dual and dimension_character and root_convention)

    pointed_models = [R2.gauge_model(key)
                      for key in ("z2_trivial", "z2_cocycle")]
    nonpointed_models = [R2.gauge_model(key)
                         for key in ("fibonacci", "yang_lee")]
    check("B5 pointed normalized gauge G_m acts trivially with stabilizer G_m",
          all(model.full_group == "G_m" and model.effective_group == "trivial"
              and model.stabilizer == "G_m" and model.r_is_gauge_invariant
              for model in pointed_models))
    check("B6 nonpointed G_m^2 has effective ratio s=u_0/u_1^2",
          all("u_0/u_1^2" in model.effective_group
              and "u_1^2" in model.stabilizer
              and model.effective_stabilizer == "trivial"
              for model in nonpointed_models))

    for key in ("z2_trivial", "z2_cocycle"):
        datum = R2.associator_by_key(key)
        transformed = R2.gauge_transform_f111(key, 7)
        check(f"B{7 if key == 'z2_trivial' else 8} {key} lambda is fixed by arbitrary gauge",
              transformed[0, 0] == datum.pointed_lambda)

    fibonacci = R2.associator_by_key("fibonacci")
    original = fibonacci.f_matrix(1, 1, 1, 1)[2]
    kernel = R2.gauge_transform_f111("fibonacci", 4, 2)
    slice_partner = R2.gauge_transform_f111("fibonacci", -1, 1)
    generic = R2.gauge_transform_f111("fibonacci", 2, 3)
    check("B9 u_0=u_1^2 is exactly a displayed full-gauge stabilizer sample",
          kernel == original)
    check("B10 s=-1 exchanges b and -b inside one symmetric-slice orbit",
          slice_partner[0, 1] == slice_partner[1, 0] == -fibonacci.b
          and R2.gauge_model("fibonacci").symmetric_slice_intersections == 2)
    check("B11 a generic effective gauge leaves the symmetric coordinate slice",
          generic[0, 1] != generic[1, 0]
          and generic[0, 1] * generic[1, 0] == fibonacci.a)
    check("B12 the unit-fixed rank-two label automorphism group is trivial",
          tuple(permutation for permutation in ((0, 1), (1, 0))
                if permutation[0] == 0) == ((0, 1),))


def section_c() -> None:
    section("C. Complete exact solution of both hexagon families")
    associators = R2.fixed_associators()
    for index, associator in enumerate(associators, start=1):
        check(f"C{index} {associator.key} has exactly the displayed two solutions",
              R2.hexagon_solution_complete(associator.key))

    check("C5 independent positive-hexagon ideals equal the four claimed elimination ideals",
          all(independent_positive_hexagon_ideal(associator)
              for associator in associators))

    positive = []
    negative = []
    for associator in associators:
        for braid in R2.braidings(associator.key):
            positive.extend(R2.hexagon_residuals(associator, braid, "positive"))
            negative.extend(R2.hexagon_residuals(associator, braid, "negative"))
    check("C6 the positive family contains all 92 admissible fixed-rule instances",
          len(positive) == 92 and all(item.value == 0 for item in positive))
    check("C7 the independent negative family also has 92/92 exact zeros",
          len(negative) == 92 and all(item.value == 0 for item in negative))
    check("C8 pointed and nonpointed per-solution panels have sizes 8 and 15",
          all(len(R2.hexagon_residuals(associator, braid, "positive"))
              == (8 if associator.rule == "pointed_z2" else 15)
              for associator in associators
              for braid in R2.braidings(associator.key)))

    exact = R2.rank2_exact_field()
    zeta = exact.zeta5
    expected = {
        "fibonacci": (
            ((0, zeta**2), (1, -zeta)),
            ((0, zeta**-2), (1, -zeta**-1)),
        ),
        "yang_lee": (
            ((0, zeta**4), (1, -zeta**2)),
            ((0, zeta**-4), (1, -zeta**-2)),
        ),
    }
    check("C9 Fibonacci uses the fixed Trebst chirality and its inverse",
          tuple(item.r_values for item in R2.braidings("fibonacci"))
          == expected["fibonacci"])
    check("C10 Yang--Lee is the exact zeta->zeta^2 conjugate and its inverse",
          tuple(item.r_values for item in R2.braidings("yang_lee"))
          == expected["yang_lee"])
    check("C11 pointed solutions are r^2=lambda, including semion +/-i",
          all(
              braid.self_r(0)**2 == associator.pointed_lambda
              for associator in associators if associator.rule == "pointed_z2"
              for braid in R2.braidings(associator.key)
          ))


def section_d() -> None:
    section("D. Gauge-orbit counts, ribbon balancing, and degeneracy disposition")
    associators = R2.fixed_associators()
    braided = tuple(
        braid for associator in associators for braid in R2.braidings(associator.key)
    )
    pivots = tuple(
        pivot for associator in associators
        for pivot in R2.pivotal_structures(associator.key)
    )
    orbits = R2.ribbon_orbits()
    check("D1 the fixed inputs have 8 braided gauge classes",
          len(braided) == 8)
    check("D2 they have 6 pivotal/spherical structures before braiding",
          len(pivots) == 6)
    check("D3 compatible pairing gives exactly 12 ribbon gauge classes",
          len(orbits) == 12 and len({orbit.key for orbit in orbits}) == 12)

    balancing = tuple(
        residual for orbit in orbits for residual in R2.balancing_residuals(orbit)
    )
    check("D4 all 52 admissible balancing equations hold exactly",
          len(balancing) == 52 and all(item.value == 0 for item in balancing))
    check("D5 pointed twists are theta_X=p_X*r and realize both pivotal signs",
          all(
              orbit.twists[1]
              == orbit.pivotal_sign * tuple(
                  braid for braid in R2.braidings(orbit.associator_key)
                  if braid.chirality == orbit.chirality
              )[0].self_r(0)
              for orbit in orbits
              if R2.associator_by_key(orbit.associator_key).rule == "pointed_z2"
          ))
    check("D6 nonpointed twists are the unique theta_X=(R_X)^-2",
          all(
              orbit.twists[1]
              == tuple(
                  braid for braid in R2.braidings(orbit.associator_key)
                  if braid.chirality == orbit.chirality
              )[0].self_r(1)**-2
              for orbit in orbits
              if R2.associator_by_key(orbit.associator_key).rule == "one_plus_x"
          ))

    check("D7 independent balancing gcds recover exactly every compatible twist",
          all(
              independent_balancing_twists(associator, braid)
              == {
                  orbit.twists[1] for orbit in orbits
                  if orbit.associator_key == associator.key
                  and orbit.chirality == braid.chirality
              }
              for associator in associators
              for braid in R2.braidings(associator.key)
          ))

    zeta = R2.rank2_exact_field().zeta5
    twists = {
        (orbit.associator_key, orbit.chirality): orbit.twists[1]
        for orbit in orbits
        if R2.associator_by_key(orbit.associator_key).rule == "one_plus_x"
    }
    check("D8 exact nonpointed twists are zeta^-2,zeta^2,zeta^-4,zeta^4",
          twists == {
              ("fibonacci", 1): zeta**-2,
              ("fibonacci", -1): zeta**2,
              ("yang_lee", 1): zeta**-4,
              ("yang_lee", -1): zeta**4,
          })
    dispositions = Counter(orbit.disposition for orbit in orbits)
    check("D9 the exact disposition is 4 degenerate and 8 modular-candidate",
          dispositions == Counter({"modular-candidate": 8, "degenerate": 4}),
          str(dispositions))
    check("D10 precisely lambda=+1 has transparent nontrivial object",
          all(
              (all(value == 1 for value in R2.monodromy_eigenvalues(orbit)))
              == (orbit.disposition == "degenerate")
              for orbit in orbits
          ))
    check("D11 every retained ribbon orbit is premodular, but none is promoted here",
          all(orbit.disposition in {"degenerate", "modular-candidate"}
              for orbit in orbits))


def section_e() -> None:
    section("E. Full reverse-category, complex mirror, and exact Galois action")
    associators = R2.fixed_associators()
    reverse_f = tuple(
        value for associator in associators
        for value in R2.reverse_associator_residuals(associator)
    )
    check("E1 alpha_rev=alpha_(c,b,a)^-1 is evaluated on all 4x64 coordinates",
          len(reverse_f) == 4 * 64 and _zero(reverse_f))

    orbits = R2.ribbon_orbits()
    reverse = {orbit.key: R2.reverse_ribbon_orbit(orbit) for orbit in orbits}
    check("E2 categorical reverse transforms F, fusion order, R, pivotal and twist",
          all(certificate.exact for certificate in reverse.values()))
    check("E3 reverse is an involution on all 12 quotient orbits",
          all(reverse[certificate.target_key].target_key == source
              for source, certificate in reverse.items()))
    check("E4 its fixed set is exactly the four lambda=+1 ribbon orbits",
          sum(source == certificate.target_key
              for source, certificate in reverse.items()) == 4
          and all(source.startswith("z2_trivial")
                  for source, certificate in reverse.items()
                  if source == certificate.target_key))

    mirrors = {orbit.key: R2.complex_mirror_ribbon_orbit(orbit) for orbit in orbits}
    check("E5 complex conjugation of every convention coordinate reaches reverse",
          all(certificate.exact for certificate in mirrors.values())
          and all(mirrors[key].target_key == reverse[key].target_key for key in mirrors))
    yl_mirrors = [certificate for key, certificate in mirrors.items()
                  if key.startswith("yang_lee")]
    check("E6 Yang--Lee mirror needs both s=-1 F-gauge and q-root sign -1",
          len(yl_mirrors) == 2
          and all(certificate.f_gauge_ratio == -1
                  and certificate.dimension_root_sign == -1
                  for certificate in yl_mirrors))
    check("E7 Fibonacci mirror is literal in the selected real spherical gauge",
          all(certificate.f_gauge_ratio == 1
              and certificate.dimension_root_sign == 1
              for key, certificate in mirrors.items()
              if key.startswith("fibonacci")))
    check("E8 negative pointed dimensions expose, rather than hide, q=i -> -i",
          all(certificate.dimension_root_sign == -1
              for key, certificate in mirrors.items() if key.endswith("p-1")))

    nonpointed = tuple(
        orbit for orbit in orbits
        if R2.associator_by_key(orbit.associator_key).rule == "one_plus_x"
    )
    galois = {orbit.key: R2.galois_ribbon_orbit(orbit) for orbit in nonpointed}
    check("E9 sigma maps all F,d,q,R,theta coordinates exactly",
          len(galois) == 4 and all(item.exact for item in galois.values()))
    expected_cycle = (
        "fibonacci.chi+1.p+1",
        "yang_lee.chi+1.p+1",
        "fibonacci.chi-1.p+1",
        "yang_lee.chi-1.p+1",
    )
    actual_cycle = [expected_cycle[0]]
    for _ in range(4):
        actual_cycle.append(galois[actual_cycle[-1]].target_key)
    check("E10 the four nonpointed ribbon classes form one exact Galois 4-cycle",
          tuple(actual_cycle[:-1]) == expected_cycle
          and actual_cycle[-1] == expected_cycle[0], str(actual_cycle))

    conjugate = R2.rank2_exact_field().complex_conjugation
    check("E11 mirror transporters compose to identity, including gauge and root signs",
          all(
              mirrors[certificate.target_key].target_key == source
              and conjugate(certificate.f_gauge_ratio)
              * mirrors[certificate.target_key].f_gauge_ratio == 1
              and certificate.dimension_root_sign
              * mirrors[certificate.target_key].dimension_root_sign == 1
              for source, certificate in mirrors.items()
          ))
    check("E12 every conjugated nontrivial F block is restored by the recorded gauge",
          all(
              (
                  associator.rule == "pointed_z2"
                  and conjugate(associator.pointed_lambda)
                  == R2.associator_by_key(
                      _orbit(certificate.target_key).associator_key
                  ).pointed_lambda
              )
              or (
                  associator.rule == "one_plus_x"
                  and matrix(R2.rank2_exact_field().field, [
                      [
                          conjugate(associator.a),
                          certificate.f_gauge_ratio * conjugate(associator.b),
                      ],
                      [
                          conjugate(associator.b) / certificate.f_gauge_ratio,
                          -conjugate(associator.a),
                      ],
                  ])
                  == R2.associator_by_key(
                      _orbit(certificate.target_key).associator_key
                  ).f_matrix(1, 1, 1, 1)[2]
              )
              for source, certificate in mirrors.items()
              for associator in (R2.associator_by_key(
                  _orbit(source).associator_key
              ),)
          ))


def section_f() -> None:
    section("F. Explicit finite compatibility map over all 20 Work-42 points")
    maps = {item.key: R2.raw_work42_map(item.key)
            for item in R2.fixed_associators()}
    check("F1 only trivial pointed raw F is rational and geometric-S4 constant",
          maps["z2_trivial"].coordinate
          == (1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0)
          and maps["z2_cocycle"].coordinate is None
          and maps["fibonacci"].coordinate is None
          and maps["yang_lee"].coordinate is None)
    check("F2 the exact raw orbit-splitting obstructions reproduce Work 38",
          maps["z2_cocycle"].split_orbits == (8,)
          and maps["fibonacci"].split_orbits == (8, 9)
          and maps["yang_lee"].split_orbits == (8, 9))
    check("F3 both nonpointed raw tables also expose irrational orbit values",
          maps["fibonacci"].irrational_orbits == (8, 9, 10)
          and maps["yang_lee"].irrational_orbits == (8, 9, 10))

    panel = R2.work42_compatibility_panel()
    check("F4 the panel names 20 distinct exact rational support tuples",
          len(panel) == len({item.point for item in panel}) == 20
          and all(all(value in QQ for value in item.point) for item in panel))
    image = tuple(item for item in panel if item.status == "literal-raw-image")
    check("F5 the declared partial map has one image point with four forgotten preimages",
          len(image) == 1 and image[0].point_name == "F[1]"
          and len(image[0].preimage_orbits) == 4)

    for index, item in enumerate(panel, start=1):
        expected = "literal-raw-image" if item.point_name == "F[1]" \
            else "outside-declared-raw-image"
        check(
            f"F5.{index:02d} {item.point_name} has its exact finite-map disposition",
            item.status == expected
            and (bool(item.preimage_orbits) == (expected == "literal-raw-image")),
            item.status,
        )
    check("F6 every negative result retains the categorical nonrealizability nonclaim",
          all("not a categorical nonrealizability" in item.reason
              for item in panel if item.status != "literal-raw-image"))


def section_g() -> None:
    section("G. Malformed certificates, deletion controls, and predecessor invariants")
    fibonacci = R2.associator_by_key("fibonacci")
    fib_braid = R2.braidings("fibonacci")[0]
    orbit = _orbit("fibonacci.chi+1.p+1")
    exact = R2.rank2_exact_field()

    rejects("G1 unknown associator keys are rejected", ValueError,
            lambda: R2.associator_by_key("not-a-category"))
    rejects("G2 Boolean labels cannot alias the simple-object indices", TypeError,
            lambda: fibonacci.raw_f((True, 0, 0, 0, 0, 0)))
    rejects("G3 malformed five-edge tetrahedra are rejected", ValueError,
            lambda: fibonacci.raw_f((0, 0, 0, 0, 0)))
    rejects("G4 zero R symbols cannot forge a braiding", ValueError,
            lambda: R2.BraidingDatum("fibonacci", 1, ((0, 0), (1, 1))))
    rejects("G5 a braiding cannot be checked against another associator", ValueError,
            lambda: R2.hexagon_residuals(
                R2.associator_by_key("yang_lee"), fib_braid, "positive"
            ))
    rejects("G6 a zero vertex gauge scalar is rejected", ZeroDivisionError,
            lambda: R2.gauge_transform_f111("fibonacci", 0, 1))
    rejects("G7 nonpointed gauge requires both channel scalars", ValueError,
            lambda: R2.gauge_transform_f111("fibonacci", 1))
    rejects("G8 pointed gauge rejects a nonexistent second vertex scalar", ValueError,
            lambda: R2.gauge_transform_f111("z2_trivial", 1, 1))
    rejects("G9 an altered twist cannot forge a ribbon certificate", ValueError,
            lambda: R2.validate_ribbon_orbit(
                replace(orbit, twists=(exact.field.one(), exact.field.one()))
            ))
    rejects("G10 inconsistent pivotal dimensions fail at construction", ValueError,
            lambda: R2.PivotalDatum(
                "fibonacci", 1,
                (exact.field.one(), exact.field.one()),
                (exact.field.one(), exact.field.one()),
            ))
    rejects("G11 monodromy disposition cannot be forged", ValueError,
            lambda: replace(orbit, disposition="degenerate"))
    rejects("G12 unknown hexagon handedness is rejected", ValueError,
            lambda: R2.hexagon_residuals(fibonacci, fib_braid, "clockwise-ish"))
    rejects("G13 the named Galois transform rejects pointed scope expansion", ValueError,
            lambda: R2.galois_ribbon_orbit(_orbit("z2_trivial.chi+1.p+1")))
    rejects("G14 Boolean chirality cannot forge an orbit lookup", TypeError,
            lambda: R2.BraidingDatum("fibonacci", True,
                                     ((0, exact.zeta5**2), (1, -exact.zeta5))))
    rejects("G15 floating gauge scalars cannot enter the exact field", TypeError,
            lambda: R2.gauge_transform_f111("fibonacci", 1.0, 1))

    check("G16 deleting the nontrivial R phase fails a Fibonacci hexagon",
          any(item.value != 0 for item in R2.hexagon_residuals(
              fibonacci,
              R2.BraidingDatum("fibonacci", 1, ((0, exact.field.one()),
                                                 (1, exact.field.one()))),
              "positive",
          )))
    check("G17 predecessor Fibonacci a,b,d conventions are retained literally",
          fibonacci.a == exact.zeta5 + exact.zeta5**-1
          and fibonacci.b**2 == fibonacci.a
          and R2.pivotal_structures("fibonacci")[0].dimensions[1]
          == 1 / fibonacci.a)
    check("G18 the API states the all-rank-two and modularity boundaries",
          "does not classify arbitrary" in (R2.__doc__ or "")
          and "modular-candidate" in (R2.__doc__ or ""))


def main() -> None:
    section_a()
    section_b()
    section_c()
    section_d()
    section_e()
    section_f()
    section_g()
    print()
    print(f"exp71 summary: {PASS} PASS, 0 FAIL")


if __name__ == "__main__":
    main()
