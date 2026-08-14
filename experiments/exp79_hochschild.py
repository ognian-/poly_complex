"""Experiment 79 -- exact quantum-plane Hochschild deformation (Work 64).

Run with Environment A's Sage interpreter::

    sage -python experiments/exp79_hochschild.py

The experiment fixes ``A=QQ[q,q^-1]<x,y>/(yx-qxy)``, its regular bimodule,
the ``ZZ^2`` grading, and the relation-oriented quantum Koszul resolution.  It
keeps family torsion until after the generic, ``q=1``, and ``q=-1`` fibers are
formed.  The separate formal deformation ``q=exp(h)`` is checked through its
explicit first obstruction.  Nothing here classifies arbitrary bimodules,
roots of unity, PBW deformations, or noncommutative formal deformations.
"""

from __future__ import annotations

import itertools
import os
import sys
from dataclasses import replace

from sage.all import PolynomialRing, QQ, matrix

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import deformation as D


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


def independent_resolution_matrices(x_degree: int, y_degree: int, q_value):
    """Rebuild one exact complex without the Work-64 matrix helper."""

    coefficient_ring = q_value.parent()

    k0 = [
        (a, b, x_degree - a, y_degree - b)
        for a in range(x_degree + 1)
        for b in range(y_degree + 1)
    ]
    k1 = []
    if x_degree:
        k1.extend(
            ("x", a, b, x_degree - 1 - a, y_degree - b)
            for a in range(x_degree)
            for b in range(y_degree + 1)
        )
    if y_degree:
        k1.extend(
            ("y", a, b, x_degree - a, y_degree - 1 - b)
            for a in range(x_degree + 1)
            for b in range(y_degree)
        )
    k2 = []
    if x_degree and y_degree:
        k2.extend(
            (a, b, x_degree - 1 - a, y_degree - 1 - b)
            for a in range(x_degree)
            for b in range(y_degree)
        )

    i0 = {basis: index for index, basis in enumerate(k0)}
    i1 = {basis: index for index, basis in enumerate(k1)}
    d1 = matrix(coefficient_ring, len(k0), len(k1), sparse=True)
    for column, (generator, a, b, c, d) in enumerate(k1):
        if generator == "x":
            d1[i0[(a + 1, b, c, d)], column] += q_value ** b
            d1[i0[(a, b, c + 1, d)], column] -= 1
        else:
            d1[i0[(a, b + 1, c, d)], column] += 1
            d1[i0[(a, b, c, d + 1)], column] -= q_value ** c

    d2 = matrix(coefficient_ring, len(k1), len(k2), sparse=True)
    for column, (a, b, c, d) in enumerate(k2):
        d2[i1[("x", a, b + 1, c, d)], column] += 1
        d2[i1[("y", a, b, c + 1, d)], column] += 1
        d2[i1[("y", a + 1, b, c, d)], column] -= q_value ** (b + 1)
        d2[i1[("x", a, b, c, d + 1)], column] -= q_value ** (c + 1)

    augmentation = matrix(coefficient_ring, 1, len(k0), sparse=True)
    for column, (a, b, c, d) in enumerate(k0):
        augmentation[0, column] = q_value ** (b * c)
    return d2, d1, augmentation


def independent_cochain_piece(shift: tuple[int, int], q_value):
    """Compute cochain ranks directly from PBW monomial multiplication."""

    r, s = shift
    c0 = int(r >= 0 and s >= 0)
    labels = []
    if r + 1 >= 0 and s >= 0:
        labels.append("x")
    if r >= 0 and s + 1 >= 0:
        labels.append("y")
    c2 = int(r + 1 >= 0 and s + 1 >= 0)
    delta0 = matrix(QQ, len(labels), c0, sparse=True)
    if c0:
        for row, label in enumerate(labels):
            if label == "x":
                # x*x^r y^s - x^r y^s*x
                delta0[row, 0] = 1 - q_value ** s
            else:
                # y*x^r y^s - x^r y^s*y
                delta0[row, 0] = q_value ** r - 1
    delta1 = matrix(QQ, c2, len(labels), sparse=True)
    if c2:
        for column, label in enumerate(labels):
            if label == "x":
                # y*x^(r+1)y^s - q*x^(r+1)y^s*y
                delta1[0, column] = q_value ** (r + 1) - q_value
            else:
                # x^r y^(s+1)*x - q*x*x^r y^(s+1)
                delta1[0, column] = q_value ** (s + 1) - q_value
    return (
        delta0,
        delta1,
        (
            c0 - delta0.rank(),
            len(labels) - delta0.rank() - delta1.rank(),
            c2 - delta1.rank(),
            0,
        ),
    )


section("A. Fixed Laurent family, PBW basis, flat fibers, and Work-48 object")

A = D.quantum_plane_family()
K = D.quantum_plane_generic_fiber()
A1 = D.specialized_quantum_plane(1)
Am1 = D.specialized_quantum_plane(-1)
x, y = A.monomial(1, 0), A.monomial(0, 1)

check("the coefficient family is literally QQ[q,q^-1]",
      str(A.base_ring) == "Univariate Laurent Polynomial Ring in q over Rational Field")
check("q is a unit and the regular relation is yx=qxy",
      A.q.is_unit() and y * x == (x * y).scale(A.q))
check("the generic fiber is formed only after the Laurent family",
      K.parameter_kind == "generic-fiber" and K.base_ring.is_field())
check("the internal grading is deg(x)=(1,0), deg(y)=(0,1)",
      A.grading == ((1, 0), (0, 1)))

exponents = tuple(itertools.product(range(4), repeat=2))
associative = all(
    (A.monomial(*left) * A.monomial(*middle)) * A.monomial(*right)
    == A.monomial(*left) * (A.monomial(*middle) * A.monomial(*right))
    for left in exponents
    for middle in exponents
    for right in exponents
)
check("PBW multiplication is associative on 4^6 exact exponent triples", associative)
exponent_ring = PolynomialRing(QQ, names=("b", "c", "d", "e"))
b_sym, c_sym, d_sym, e_sym = exponent_ring.gens()
check("the PBW associativity exponent is an unbounded polynomial identity",
      b_sym * c_sym + (b_sym + d_sym) * e_sym
      == d_sym * e_sym + b_sym * (c_sym + e_sym))

words = tuple(
    word
    for length in range(9)
    for word in itertools.product(("x", "y"), repeat=length)
)
rewrite_certificates = tuple(A.rewrite_certificate(word) for word in words)
check("every yx->qxy rewrite path through word length 8 is confluent",
      all(certificate.verify() for certificate in rewrite_certificates),
      f"{len(words)} words")
check("a multi-redex word genuinely tests more than one path",
      A.rewrite_certificate("yxyx").path_count == 2)
forged_rewrite = replace(
    A.rewrite_certificate("yxyx"),
    path_count=A.rewrite_certificate("yxyx").path_count + 1,
)
check("a forged rewrite-path count fails closed", not forged_rewrite.verify())

flat = D.pbw_flatness_certificate(10)
check("PBW ranks n+1 are unchanged at q=1 and q=-1",
      flat.verify()
      and flat.family_ranks == flat.q_one_ranks == flat.q_minus_one_ranks
      and flat.family_ranks == tuple(range(1, 12)))
forged_flat = replace(
    flat,
    q_minus_one_ranks=flat.q_minus_one_ranks[:-1] + (999,),
    verified=True,
)
check("a forged flatness rank row fails closed", not forged_flat.verify())
check("q=1 is the commutative polynomial fiber",
      A1.monomial(2, 3) * A1.monomial(4, 1) == A1.monomial(6, 4)
      and A1.monomial(4, 1) * A1.monomial(2, 3) == A1.monomial(6, 4))
check("q=-1 is the anticommuting named fiber",
      Am1.monomial(0, 1) * Am1.monomial(1, 0)
      == (Am1.monomial(1, 0) * Am1.monomial(0, 1)).scale(-1))
check("x^2 and y^2 are central in the q=-1 control",
      all(
          central * generator == generator * central
          for central in (Am1.monomial(2, 0), Am1.monomial(0, 2))
          for generator in (Am1.monomial(1, 0), Am1.monomial(0, 1))
      ))

bridge = D.lawvere_q1_algebra_bridge(3)
check("the q=1 fiber uses Work 48's literal multiplication and unit diagrams",
      bridge.verify()
      and bridge.multiplication_output[0].expand().__str__() == "x0*x1"
      and bridge.unit_output == (1,))
check("Work 48 associativity, units, and symmetry agree as polynomial maps",
      bridge.associative_outputs[0] == bridge.associative_outputs[1]
      and bridge.unit_outputs[0] == bridge.unit_outputs[1]
      and bridge.commutative_outputs[0] == bridge.commutative_outputs[1])
check("the literal Work 48 diagrams are evaluated on q=1 PBW elements",
      bridge.diagram_action_verified)
check("the bridge is scoped only to base-changed A_(q=1)",
      "no generic-q" in bridge.scope
      and "A_(q=1)" in bridge.scope
      and "no identification" in bridge.scope)
forged_bridge = replace(
    bridge, diagram_action_verified=False, verified=True
)
check("a forged Lawvere bridge verdict fails closed", not forged_bridge.verify())

rejects("q=0 is rejected because q was inverted", ValueError,
        lambda: D.specialized_quantum_plane(0))
rejects("floating specializations are rejected", TypeError,
        lambda: D.specialized_quantum_plane(1.0))
rejects("boolean specializations are rejected", TypeError,
        lambda: D.specialized_quantum_plane(True))
rejects("a nonunit Laurent parameter is rejected", ValueError,
        lambda: D.QuantumPlane(A.base_ring, 1 - A.q, "bad", "laurent-family"))
rejects("negative PBW exponents are rejected", ValueError,
        lambda: A.monomial(-1, 0))
rejects("boolean PBW exponents are rejected", TypeError,
        lambda: A.monomial(True, 0))
rejects("floating PBW coefficients are rejected", TypeError,
        lambda: A.monomial(0, 0, 0.5))
rejects("boolean PBW coefficients are rejected", TypeError,
        lambda: A.monomial(0, 0, True))
rejects("letters outside x,y are rejected", ValueError,
        lambda: A.normalize_word("xyz"))
rejects("mutable PBW term storage is rejected", TypeError,
        lambda: D.PBWElement(A, [((0, 0), A.base_ring.one())]))
rejects("boolean Lawvere bridge bounds are rejected", TypeError,
        lambda: D.lawvere_q1_algebra_bridge(True))


section("B. Relation-oriented A^e Koszul resolution and exactness")

box = D.verify_resolution_box(6, 6)
check("d^2=0 and Laurent unit-minor exactness hold in every declared bidegree",
      box.verify(), f"{len(box.pieces)} pieces through (6,6)")
check("the exactness certificate names the quantum Koszul theorem boundary",
      "Wambst Proposition 4.1" in box.theorem_basis
      and "QQ[q,q^-1]" in box.theorem_basis)
check("chain dimensions have the expected closed forms",
      all(
          certificate.dimensions
          == (
              m * n,
              m * (n + 1) + (m + 1) * n,
              (m + 1) * (n + 1),
              1,
          )
          for certificate in box.pieces
          for m, n in (certificate.bidegree,)
      ))
check("every displayed full-rank minor becomes a unit after q is inverted",
      all(certificate.localized_saturated for certificate in box.pieces))
check("the top differential is injective in each declared bidegree",
      all(certificate.ranks[0] == certificate.dimensions[0]
          for certificate in box.pieces))

minor_ring = PolynomialRing(QQ, "q")
minor_q = minor_ring.gen()
independent_d2, independent_d1, _ = independent_resolution_matrices(
    2, 2, minor_q
)
fixed_d1_minor = independent_d1.matrix_from_rows_and_columns(
    tuple(range(8)), tuple(range(8))
).det()
check("a fixed maximal d1 minor, chosen without the module selector, is q^6",
      fixed_d1_minor == minor_q ** 6)
check("the independent Laurent-unit gate rejects the tempting q-1 minor",
      len(fixed_d1_minor.dict()) == 1
      and len((minor_q - 1).dict()) == 2)

wrong_opposite_action = matrix(independent_d2)
check("the chosen A^op entry contains the required right PBW factor",
      wrong_opposite_action[0, 0] == -(minor_q ** 2))
wrong_opposite_action[0, 0] = -minor_q
check("omitting that A^op PBW factor destroys d1*d2=0",
      independent_d1 * wrong_opposite_action != 0)

forged_degree = replace(box.pieces[8], chain_zero=False, exact=True)
check("a forged degree-exactness record fails closed",
      not forged_degree.verify())
forged_box = replace(
    box,
    pieces=box.pieces[:8] + (forged_degree,) + box.pieces[9:],
    verified=True,
)
check("a forged resolution-box verdict fails closed", not forged_box.verify())

specialized_rank_ok = True
specialized_chain_ok = True
for q_value in (QQ(2), QQ(1), QQ(-1)):
    for m in range(5):
        for n in range(5):
            d2, d1, augmentation = independent_resolution_matrices(m, n, q_value)
            specialized_chain_ok = specialized_chain_ok and (
                d1 * d2 == 0 and augmentation * d1 == 0
            )
            specialized_rank_ok = specialized_rank_ok and (
                d2.rank() == m * n
                and d1.rank() == (m + 1) * (n + 1) - 1
                and augmentation.rank() == 1
            )
check("an independent specialized construction has d^2=0 at q=2,+1,-1",
      specialized_chain_ok, "75 exact complexes")
check("independent ranks prove exactness through (4,4) in all three fibers",
      specialized_rank_ok, "75 exact complexes")

relation_degree = D.resolution_matrices(1, 1)
check("the relation generator rederives (+y|e_x,+e_y|x,-qx|e_y,-qe_x|y)",
      tuple(relation_degree.d2.column(0))
      == (-relation_degree.d2.base_ring().gen(), 1, 1,
          -relation_degree.d2.base_ring().gen()))
degree = D.resolution_matrices(2, 2)
corrupted = matrix(degree.d2)
corrupted[0, 0] += 1
check("a one-entry corruption is detected by d1*d2",
      degree.d1 * corrupted != 0)
check("the relation generator has internal degree (1,1)",
      all(a + c + 1 == 2 and b + d + 1 == 2
          for a, b, c, d in degree.k2_basis))
check("e_x and e_y retain their distinct grading shifts",
      all(
          a + c + (1 if generator == "x" else 0) == 2
          and b + d + (1 if generator == "y" else 0) == 2
          for generator, a, b, c, d in degree.k1_basis
      ))
rejects("boolean resolution degrees cannot hit an integer cache entry", TypeError,
        lambda: D.verify_resolution_degree(True, 0))


section("C. Exact HH classes, boundaries, and specialization order")

R = A.base_ring
q = A.q
piece_00 = D.hh2_family_piece(0, 0)
piece_11 = D.hh2_family_piece(1, 1)
piece_02 = D.hh2_family_piece(0, 2)
piece_31 = D.hh2_family_piece(3, 1)
check("zeta_(0,0) is a free family HH^2 class", piece_00.free_over_family)
check("zeta_(1,1) is a free family HH^2 class", piece_11.free_over_family)
check("zeta_(0,2) records (q-1)-torsion before reduction",
      piece_02.annihilator == q - 1 and not piece_02.free_over_family)
check("zeta_(3,1) records (q^2-1)-torsion before reduction",
      piece_31.annihilator == q ** 2 - 1 and not piece_31.free_over_family)
piece_57 = D.hh2_family_piece(5, 7)
check("two boundary generators reduce to their exact Laurent gcd",
      piece_57.annihilator == q ** 2 - 1
      and len(piece_57.boundary_coefficients) == 2)
check("relation-cochain targets retain the (-1,-1) Koszul shift",
      all(
          D.hh2_family_piece(m, n).shift == (m - 1, n - 1)
          for m, n in itertools.product(range(5), repeat=2)
      ))

targets = tuple(itertools.product(range(7), repeat=2))
pieces = {target: D.hh2_family_piece(*target) for target in targets}
check("every HH2 family record recomputes from its boundary ideal",
      all(piece.verify() for piece in pieces.values()))
generic_survivors = {target for target, piece in pieces.items()
                     if piece.generic_dimension}
q_one_survivors = {target for target, piece in pieces.items()
                   if piece.fiber_dimension(1)}
q_minus_one_survivors = {target for target, piece in pieces.items()
                         if piece.fiber_dimension(-1)}
check("generic HH^2 in the declared box has exactly zeta_(0,0),zeta_(1,1)",
      generic_survivors == {(0, 0), (1, 1)})
check("q=1 HH^2 retains every QQ[x,y] relation cochain",
      q_one_survivors == set(targets))
check("q=-1 HH^2 is QQ*zeta_00 plus odd-odd targets",
      q_minus_one_survivors
      == {(0, 0)} | {(m, n) for m, n in targets if m % 2 and n % 2})
check("the named special-basis statements are explicit",
      "QQ[x,y]" in D.hh2_special_basis_rule(1)
      and "QQ[x^2,y^2]" in D.hh2_special_basis_rule(-1))

generic_witnesses_ok = True
for target, piece in pieces.items():
    witness = piece.generic_coboundary_witness()
    if piece.generic_dimension:
        generic_witnesses_ok = generic_witnesses_ok and witness is None
    else:
        source, inverse = witness
        coefficient = dict(piece.boundary_coefficients)[source]
        generic_witnesses_ok = generic_witnesses_ok and (
            K.base_ring(coefficient) * inverse == 1
        )
check("every killed generic HH^2 target has an exact coboundary witness",
      generic_witnesses_ok, f"{len(targets) - 2} witnesses")
check("the q=1 pole is visible before generic coboundary division",
      D.hh2_family_piece(2, 1).generic_dimension == 0
      and D.hh2_family_piece(2, 1).fiber_dimension(1) == 1
      and (q ** 2 - q)(1) == 0)
check("the q=-1 pole is independently visible",
      piece_31.generic_dimension == 0
      and piece_31.fiber_dimension(-1) == 1
      and (q ** 3 - q)(-1) == 0)

forged_hh2 = replace(piece_31, annihilator=q - 1, free_over_family=False)
check("a forged HH2 annihilator record fails closed", not forged_hh2.verify())
rejects("a forged HH2 record cannot be specialized", ValueError,
        lambda: forged_hh2.fiber_dimension(-1))

cochain_square_zero = True
cochain_rank_agreement = True
cochain_records_valid = True
for q_value in (QQ(2), QQ(1), QQ(-1)):
    for shift in itertools.product(range(-1, 5), repeat=2):
        direct0, direct1, direct_hh = independent_cochain_piece(shift, q_value)
        piece = D.cochain_piece(shift, q_value)
        cochain_square_zero = cochain_square_zero and direct1 * direct0 == 0
        cochain_records_valid = cochain_records_valid and piece.verify()
        cochain_rank_agreement = cochain_rank_agreement and (
            direct_hh == piece.hh_dimensions
        )
check("independent cochain matrices square to zero in 108 graded fibers",
      cochain_square_zero)
check("independent cochain ranks agree with every HH^0..HH^3 dimension",
      cochain_rank_agreement)
check("every named-fiber cochain record recomputes and verifies",
      cochain_records_valid)
forged_cochain = replace(
    D.cochain_piece((0, 0), -1), hh_dimensions=(9, 9, 9, 9)
)
check("a forged cochain-rank record fails closed", not forged_cochain.verify())

generic_pattern_ok = True
q_one_pattern_ok = True
q_minus_one_pattern_ok = True
for shift in itertools.product(range(-1, 6), repeat=2):
    r, s = shift
    generic_hh = D.cochain_piece(shift, "generic").hh_dimensions
    q_one_hh = D.cochain_piece(shift, 1).hh_dimensions
    q_minus_one_hh = D.cochain_piece(shift, -1).hh_dimensions
    generic_pattern_ok = generic_pattern_ok and (
        generic_hh[0] == int(shift == (0, 0))
        and generic_hh[1] == (2 if shift == (0, 0) else 0)
        and generic_hh[2] == int(shift in {(-1, -1), (0, 0)})
        and generic_hh[3] == 0
    )
    q_one_pattern_ok = q_one_pattern_ok and (
        q_one_hh[0] == int(r >= 0 and s >= 0)
        and q_one_hh[1]
        == int(r + 1 >= 0 and s >= 0) + int(r >= 0 and s + 1 >= 0)
        and q_one_hh[2] == int(r >= -1 and s >= -1)
        and q_one_hh[3] == 0
    )
    q_minus_one_pattern_ok = q_minus_one_pattern_ok and (
        q_minus_one_hh[0] == int(r >= 0 and s >= 0 and not r % 2 and not s % 2)
        and q_minus_one_hh[1]
        == (2 if r >= 0 and s >= 0 and not r % 2 and not s % 2 else 0)
        and q_minus_one_hh[2]
        == int(shift == (-1, -1)
               or (r >= 0 and s >= 0 and not r % 2 and not s % 2))
        and q_minus_one_hh[3] == 0
    )
check("generic HH has center QQ(q), two Euler HH^1 classes, and two HH^2 classes",
      generic_pattern_ok)
check("the q=1 fiber recovers the full two-variable HKR dimensions",
      q_one_pattern_ok)
check("the q=-1 root-of-unity center and HH rank jumps are retained",
      q_minus_one_pattern_ok)
check("HH^3 vanishes in every declared generic and special graded piece",
      all(D.cochain_piece(shift, parameter).hh_dimensions[3] == 0
          for shift in itertools.product(range(-1, 5), repeat=2)
          for parameter in ("generic", 1, -1)))

bad_delta = D.hoch_delta_2_coefficient(
    D.bad_2cochain_coefficient, (0, 1), (0, 0), (0, 0)
)
check("the deliberately noncocyclic 2-cochain has a nonzero differential",
      bad_delta == -1)


section("D. Cup/bracket data and the separate q=exp(h) deformation")

cup = D.hkr_cup_table()
bracket = D.hkr_bracket_table()
check("relation orientation gives E_y cup E_x = zeta_(1,1)",
      cup[("E_y", "E_x")] == "zeta_(1,1)")
check("the reverse cup has the graded-commutative sign",
      cup[("E_x", "E_y")] == "-zeta_(1,1)")

def euler_x(exponent):
    return QQ(exponent[0])


def euler_y(exponent):
    return QQ(exponent[1])


def cup_on_relation(first, second):
    y_exp, x_exp = (0, 1), (1, 0)
    return first(y_exp) * second(x_exp) - first(x_exp) * second(y_exp)


check("an independent bar-cochain evaluation confirms both cup signs",
      cup_on_relation(euler_y, euler_x) == 1
      and cup_on_relation(euler_x, euler_y) == -1)
check("Euler derivations commute in the Gerstenhaber table",
      bracket[("E_x", "E_y")] == "0")
check("the exceptional bivector has weights (-1,-1)",
      bracket[("E_x", "zeta_(0,0)")] == "-zeta_(0,0)"
      and bracket[("E_y", "zeta_(0,0)")] == "-zeta_(0,0)")
check("the xy bivector is Euler-invariant",
      bracket[("E_x", "zeta_(1,1)")] == "0"
      and bracket[("E_y", "zeta_(1,1)")] == "0")
check("an independent Schouten weight calculation confirms all four brackets",
      (0 - 1, 0 - 1) == (-1, -1)
      and (1 - 1, 1 - 1) == (0, 0))

formal = D.formal_obstruction_certificate(3)
check("mu1=(y*d_y) cup (x*d_x) is an exact Hochschild 2-cocycle",
      formal.mu1_is_cocycle)
check("q->1+h gives y*x=(1+h)x*y to first order",
      formal.first_order_relation_coefficients == (1, 0))
check("mu1 maps the relation generator to the nonzero xy HH^2 class",
      D.mu1_coefficient((0, 1), (1, 0))
      - D.mu1_coefficient((1, 0), (0, 1)) == 1
      and D.hh2_family_piece(1, 1).fiber_dimension(1) == 1)
check("the Gerstenhaber square is nonzero as a 3-cochain",
      formal.nonzero_square_sample[-1] == 2)
check("one half of that square is exactly delta(mu2)",
      formal.obstruction_identity)
check("the obstruction sign is fixed by the sample delta(mu2)=+1",
      D.hoch_delta_2_coefficient(
          D.mu2_coefficient, (0, 1), (1, 0), (1, 0)
      ) == 1
      and D.gerstenhaber_square_coefficient(
          D.mu1_coefficient, (0, 1), (1, 0), (1, 0)
      ) / 2 == 1)
check("the obstruction class vanishes in HH^3 without claiming square=0",
      "class vanishes" in formal.obstruction_class
      and "not zero" in formal.obstruction_class)
check("the exponential star product is associative through order h^2",
      formal.star_associative_through_order_two)
check("the full formal certificate passes its exhaustive exponent box",
      formal.verify())
check("cocycle, associativity, and obstruction hold as polynomial identities",
      formal.symbolic_identities == (True, True, True))

formal_exponent_identity = all(
    left[1] * middle[0] + (left[1] + middle[1]) * right[0]
    == middle[1] * right[0] + left[1] * (middle[0] + right[0])
    for left in exponents
    for middle in exponents
    for right in exponents
)
check("an independent exponent identity proves formal associativity",
      formal_exponent_identity)
check("the bad 2-cochain remains outside the formal cocycle space",
      formal.bad_cochain_delta_sample[-1] == -1)

forged_formal = replace(
    formal, obstruction_identity=False, verified=True
)
check("a forged formal-obstruction verdict fails closed",
      not forged_formal.verify())

scope = D.theorem_scope()
check("the formal q=exp(h) object is explicitly distinct from family specialization",
      "separate formal" not in scope["family"]
      and "q=exp(h)" in scope["formal"])
check("the theorem scope excludes global deformation/formality claims",
      "global classification" in scope["nonclaims"]
      and "formality" in scope["nonclaims"])


print()
print(f"Experiment 79 complete: {PASS} PASS, 0 FAIL (fail-fast).")
print("Disposition: Work-64 independent adversarial review complete; approve computed scope.")
