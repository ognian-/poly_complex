"""The ``Z``-coefficient ``A_cup`` contract: ordered faces, graded-
commutative rings, signed ``Phi_M``, the signed move defects, and the
integral Poincare-duality table (lineage 2, Work 2-20; charter
``work2-1.md`` section 2, the repair-D2 coefficient typing; the
deferral registered in Work 2-2 section 4 and repeated in every
nonclaims block since; ``work2-19.md`` section 6 names it among the
remaining directions).

Charter repair D2 froze the contract this module implements:

* ``F_2`` was the lineage default *because* graded-commutativity signs
  are invisible there; ``Z``-coefficient ``A_cup`` additionally
  requires a **closed oriented** carrier ``M`` and a **declared
  ordered-face convention**.  Both are delivered here as frozen data:

  - ``ORDER_CONVENTION``: ``m(F)`` is the left-to-right cup fold along
    the Work-2-3 canonical face tuple (for triangular faces this is
    ascending vertex order — the new vertex of a stellar move, id
    ``max + 1``, therefore cups in LAST position on every star face);
  - the oriented fixtures are the frozen ``T^2`` grid, ``Sigma_2`` and
    ``S^2`` (all three measured orientable); the Klein bottle and
    ``RP^2`` are excluded honestly (non-orientable, charter repair D2:
    ``F_2`` only) — :class:`OrientationExclusionNote` records the
    verdicts, it does not repair them.

* Label algebras are now **graded-commutative presented ``Z``-rings**
  (:class:`GradedZRing`): generators with degrees, an explicit finite
  monomial basis (the relation ideal as data), integer coefficients,
  and the Koszul sign in every product.  ``M = pt`` is the degree-0
  point ring (the descent instantiation of charter section 3).

Headline measurements (all fail-closed, all replayable):

* the **ordered-face permutation law**: reordering a face's
  left-to-right fold multiplies ``m(F)`` by the sign of the induced
  permutation on the odd-degree labels — measured over ``Z`` on every
  permutation of the frozen witnesses, while the *same* permutations
  over the frozen ``F_2`` rings change nothing (the sign structure
  ``F_2`` was designed to hide, now exhibited as data);
* **signed defects**: over ``Z`` the stellar defect is
  ``(AB+AC+BC)U - ABC`` and the flip defect is ``ACD+BCD-ABC-ABD`` —
  each equals the tetrahedral boundary sum *minus twice the killed
  faces' values* (measured identity, every generator-box quadruple).
  The Work-2-3 universality "defect = Theta" is therefore an ``F_2``
  phenomenon: over ``Z`` the killed-face terms survive with a minus
  sign, and the difference ``2 * killed`` is exactly the even
  (``F_2``-blind) part.  The even-defect census counts it on the
  generator boxes; the all-ones configuration defects ``2`` over ``Z``
  and ``0`` over ``F_2`` on every ring (the Work-2-3 ``M = pt`` shadow,
  now family-wide);
* mod-2 bridges: ``Phi_Z`` reduced mod 2 equals the frozen ``F_2``
  ``Phi_M`` on every frozen carrier, and the ``Z``-defect reduced mod 2
  equals the frozen :func:`~apoly.phi_m.theta` on every generator-box
  quadruple (where the frozen quotient ring exists);
* the **integral Poincare-duality table**: on the oriented grid torus
  the signed Alexander-Whitney cup of the integral dual cocycles
  measures ``<(p a + q b) smile (r a + s b), [T^2]> == kappa(ps - qr)``
  on the full ``[-2,2]^4`` box — the cited determinant intersection
  form (Work 2-19's P5 citation) *computed* on the fixture, with the
  measured orientation constant ``kappa = +-1``; on ``Sigma_2`` the
  4x4 cup table is antisymmetric with two measured handle constants
  and all cross-handle terms zero — certifying the presented ring's
  structure constants against the fixture; the cap-adjunction identity
  holds in its swapped-argument integral form ``<g, c cap [M]> =
  <c smile g, [M]>`` (over ``F_2`` the swap was invisible).

Scope guards (Work 2-20 nonclaims, honored): no proof of any cited
line (Poincare duality, the determinant form, the cohomology rings of
the fixtures — all computed here only as *measured tables* with
fail-closed screens); the defect classifications are exhaustive only
over the declared generator boxes and integer boxes (the rings are
infinite; multilinearity is screened on witnesses, and the module
refuses to enumerate an infinite algebra); no move-invariance claim
(the Work-2-3 verdict stands — over ``Z`` the defects are larger, never
smaller); no integral labels on non-orientable carriers; no
``Z``-coefficient remedies (Work 2-6 stays ``F_2``); nothing in
dimension 3; no covers, no ``K^vee``, no state sums; constructor
stance throughout.

Anti-forgery discipline (Work 79, verbatim): no certificate consults
``Phi`` or any polynomial-equality oracle; canonical witnesses are
lexicographic over payload tuples alone; every tampered certificate,
illegal move, or forged table fails closed with :class:`PhiZError`.
This module only *reads* frozen modules (``apoly.phi_m``,
``apoly.homology_labels``, ``apoly.algebra_comparison``,
``apoly.gauge_intersection``) and never mutates them.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import permutations, product
from typing import Optional, Sequence

from apoly import homology_labels as hl
from apoly import phi_m as pm

__all__ = [
    "PhiZError",
    "ORDER_CONVENTION",
    "GradedZRing",
    "ZRingElement",
    "point_ring_z",
    "torus_ring_z",
    "s2_ring_z",
    "sigma2_ring_z",
    "koszul_permutation_sign",
    "ordered_face_value",
    "PermutationLawRow",
    "permutation_law_row",
    "frozen_carriers",
    "z_stellar_subdivide",
    "z_edge_flip",
    "z_vertex_remove",
    "z_run_history",
    "theta_z",
    "theta_z_face_order",
    "stellar_defect_z",
    "flip_defect_z",
    "ZDefectBox",
    "classify_z_defects",
    "multilinearity_screens",
    "OrientationExclusionNote",
    "orientation_menu",
    "oriented_triangles",
    "orientation_signs",
    "oriented_walk_chain",
    "d2_z",
    "d1_z",
    "solve_dual_cocycles",
    "cup_aw_z",
    "fundamental_pairing",
    "cap_z_1",
    "cap_z_2",
    "IntegralDualityTable",
    "integral_duality",
    "Sigma2RingCertification",
    "sigma2_ring_certification",
    "PDReadingZ",
    "pd_reading_z",
    "phi_z_table",
]


class PhiZError(ValueError):
    """Fail-closed error raised before any Z-coefficient fact is advertised."""


# ---------------------------------------------------------------------------
# The graded-commutative Z-rings
# ---------------------------------------------------------------------------

ORDER_CONVENTION = (
    "left-to-right cup fold along the Work-2-3 canonical face tuple "
    "(triangular faces: ascending vertex order)"
)


@dataclass(frozen=True)
class GradedZRing(pm.LabelAlgebra):
    """A graded-commutative presented ring over ``Z``.

    ``basis`` is the explicit finite monomial basis (exponent vectors,
    sorted, containing the empty monomial); monomials outside it are
    killed by multiplication — the relation ideal as data.  Products
    carry the Koszul sign ``(-1)^{deg_i deg_j}`` for every factor of
    generator ``j`` moving past a factor of generator ``i > j``.
    ``f2_ring``/``f2_map`` (optional) declare the frozen ``F_2``
    quotient ring and the monomial map realising the coefficient
    reduction (screened to be a product homomorphism on monomials).
    """

    name: str
    gens: tuple[str, ...]
    degrees: tuple[int, ...]
    basis: tuple[tuple[int, ...], ...]
    f2_ring: Optional[hl.QuotientMonomialAlgebraF2] = None
    f2_map: tuple[tuple[int, ...], ...] = ()

    finite = False

    def __post_init__(self) -> None:
        if len(self.gens) != len(self.degrees):
            raise PhiZError("one degree per generator is required")
        if len(set(self.gens)) != len(self.gens):
            raise PhiZError("generators must be distinct")
        if any(d < 1 for d in self.degrees):
            raise PhiZError("generator degrees must be positive")
        if tuple(sorted(self.basis)) != self.basis or len(set(self.basis)) != len(self.basis):
            raise PhiZError("the monomial basis must be sorted and distinct")
        for mono in self.basis:
            if len(mono) != len(self.gens) or any(e < 0 for e in mono):
                raise PhiZError("basis monomials are nonnegative exponent vectors")
        if (0,) * len(self.gens) not in self.basis:
            raise PhiZError("the monomial basis must contain the unit monomial")
        for position in range(len(self.gens)):
            unit = tuple(1 if i == position else 0 for i in range(len(self.gens)))
            if unit not in self.basis:
                raise PhiZError("each generator's monomial must lie in the basis")
        if self.f2_ring is None:
            if self.f2_map:
                raise PhiZError("an f2 map needs its frozen f2 ring")
        else:
            if type(self.f2_ring) is not hl.QuotientMonomialAlgebraF2:
                raise PhiZError("the f2 link must be an exact frozen quotient ring")
            if len(self.f2_map) != len(self.basis):
                raise PhiZError("the f2 map covers the whole basis")
            if any(len(m) != len(self.f2_ring.gens) for m in self.f2_map):
                raise PhiZError("f2 map monomials live in the f2 ring's generators")
            if any(
                any(e >= k for e, k in zip(m, self.f2_ring.truncations))
                for m in self.f2_map
            ):
                raise PhiZError("an f2 map monomial is truncated away")
            if len(set(self.f2_map)) != len(self.f2_map):
                raise PhiZError("the f2 map must be injective on monomials")
        # -- arithmetic screens (fail-closed; single raise site) ----------
        unit = self.unit()
        monomials = [self.monomial_element(m) for m in self.basis]
        for x in monomials:
            if self.multiply(unit, x) != x or self.multiply(x, unit) != x:
                raise PhiZError("the unit law failed replay")
        for x in monomials:
            for y in monomials:
                if self.multiply(x, y) != self._scaled_commutator(x, y):
                    raise PhiZError("graded commutativity failed replay")
                for z in monomials:
                    if self.multiply(self.multiply(x, y), z) != self.multiply(
                        x, self.multiply(y, z)
                    ):
                        raise PhiZError("associativity failed replay")
        if self.f2_ring is not None:
            for x, ex in zip(monomials, self.basis):
                for y, ey in zip(monomials, self.basis):
                    if not self._f2_product_agrees(x, ex, y, ey):
                        raise PhiZError("the f2 link is not a product homomorphism")

    def _scaled_commutator(self, x: "ZRingElement", y: "ZRingElement") -> "ZRingElement":
        """``(-1)^{|x||y|} x y`` — the graded-commutativity expectation."""
        sign = -1 if (self.degree_of(x) * self.degree_of(y)) % 2 else 1
        return self._scale(self.multiply(y, x), sign)

    # -- monomial bookkeeping ---------------------------------------------
    @property
    def monomial_index(self) -> dict[tuple[int, ...], int]:
        return {mono: i for i, mono in enumerate(self.basis)}

    def monomial_element(self, mono: Sequence[int]) -> "ZRingElement":
        index = self.monomial_index.get(tuple(mono))
        if index is None:
            raise PhiZError(f"monomial {tuple(mono)!r} is outside the declared basis")
        coefficients = [0] * len(self.basis)
        coefficients[index] = 1
        return ZRingElement(self, tuple(coefficients))

    def degree_of(self, element: "ZRingElement") -> int:
        degrees = [
            sum(e * d for e, d in zip(mono, self.degrees))
            for mono, c in zip(self.basis, element.coefficients)
            if c
        ]
        if not degrees:
            return 0
        if len(set(degrees)) != 1:
            raise PhiZError("the degree of an inhomogeneous element is undefined")
        return degrees[0]

    def _koszul_sign(self, e: Sequence[int], f: Sequence[int]) -> int:
        """The sign for multiplying monomials ``e * f``: each letter of
        ``f`` (generator ``j``) moves left past each letter of ``e``
        (generator ``i > j``) when sorting the concatenation into
        canonical order, contributing ``(-1)^{deg_i deg_j}`` per pair."""
        sign = 1
        for i, ei in enumerate(e):
            if not ei:
                continue
            for j, fj in enumerate(f):
                if j < i and fj and (self.degrees[i] * self.degrees[j]) % 2:
                    sign *= -1
        return sign

    def _scale(self, x: "ZRingElement", factor: int) -> "ZRingElement":
        return ZRingElement(self, tuple(factor * c for c in x.coefficients))

    def _f2_image(self, mono: Sequence[int]):
        index = self.basis.index(tuple(mono))
        target = self.f2_map[index]
        coefficients = [0] * self.f2_ring.dimension
        coefficients[self.f2_ring.monomial_index[tuple(target)]] = 1
        return self.f2_ring.Element(self.f2_ring, tuple(coefficients))

    def _f2_product_agrees(self, x, ex, y, ey) -> bool:
        """Monomial-pair screen: the Z product is alive iff the F2
        product of the images is, and the merged monomial maps."""
        merged = tuple(a + b for a, b in zip(ex, ey))
        z_product = self.multiply(x, y)
        f2_product = self.f2_ring.multiply(self._f2_image(ex), self._f2_image(ey))
        if merged in self.monomial_index:
            if z_product.is_zero or f2_product.is_zero:
                return False
            expected_position = self.f2_ring.monomial_index[
                tuple(self.f2_map[self.basis.index(merged)])
            ]
            supported = [
                i for i, c in enumerate(f2_product.coefficients) if c
            ]
            return supported == [expected_position]
        return z_product.is_zero and f2_product.is_zero

    # -- the LabelAlgebra interface ----------------------------------------
    def zero(self) -> "ZRingElement":
        return ZRingElement(self, tuple(0 for _ in self.basis))

    def unit(self) -> "ZRingElement":
        return self.monomial_element((0,) * len(self.gens))

    def add(self, x: "ZRingElement", y: "ZRingElement") -> "ZRingElement":
        self._require(x, y)
        return ZRingElement(
            self, tuple(a + b for a, b in zip(x.coefficients, y.coefficients))
        )

    def negate(self, x: "ZRingElement") -> "ZRingElement":
        self._require(x)
        return ZRingElement(self, tuple(-c for c in x.coefficients))

    def multiply(self, x: "ZRingElement", y: "ZRingElement") -> "ZRingElement":
        self._require(x, y)
        index = self.monomial_index
        result = [0] * len(self.basis)
        for i, ei in enumerate(self.basis):
            if not x.coefficients[i]:
                continue
            for j, fj in enumerate(self.basis):
                if not y.coefficients[j]:
                    continue
                merged = tuple(a + b for a, b in zip(ei, fj))
                position = index.get(merged)
                if position is None:
                    continue
                result[position] += (
                    x.coefficients[i] * y.coefficients[j] * self._koszul_sign(ei, fj)
                )
        return ZRingElement(self, tuple(result))

    def payload(self, x) -> tuple:
        self._require(x)
        return x.coefficients

    def from_payload(self, payload) -> "ZRingElement":
        if type(payload) is not tuple or len(payload) != len(self.basis):
            raise PhiZError(f"malformed Z payload {payload!r}")
        if any(type(c) is not int for c in payload):
            raise PhiZError("Z payloads are tuples of exact ints")
        return ZRingElement(self, payload)

    def all_elements(self):  # pragma: no cover - guard, never used
        raise PhiZError("a Z ring is infinite; exhaustive enumeration is refused")

    def describe(self, x) -> str:
        self._require(x)
        terms = []
        for mono, coeff in zip(self.basis, x.coefficients):
            if not coeff:
                continue
            factors = [
                (gen if exp == 1 else f"{gen}^{exp}")
                for gen, exp in zip(self.gens, mono)
                if exp
            ]
            body = "*".join(factors) if factors else "1"
            magnitude = body if abs(coeff) == 1 and factors else (
                str(abs(coeff)) if not factors else f"{abs(coeff)}*{body}"
            )
            if not terms:
                terms.append(f"-{magnitude}" if coeff < 0 else magnitude)
            else:
                terms.append((" - " if coeff < 0 else " + ") + magnitude)
        return "".join(terms) if terms else "0"

    def _require(self, *elements) -> None:
        for element in elements:
            if type(element) is not ZRingElement or element.ring != self:
                raise PhiZError("elements must belong to the exact ring")

    # -- the generator box and the mod-2 bridge ----------------------------
    def generator_box(self) -> tuple["ZRingElement", ...]:
        """The declared generator box: zero plus EVERY basis monomial
        (the unit monomial included — it is not the zero element)."""
        box = [self.zero()]
        for mono in self.basis:
            box.append(self.monomial_element(mono))
        return tuple(box)

    def mod2_reduce(self, x: "ZRingElement"):
        """The declared reduction to the frozen F2 ring (fail-closed)."""
        self._require(x)
        if self.f2_ring is None:
            raise PhiZError("this ring declares no frozen F2 quotient")
        coefficients = [0] * self.f2_ring.dimension
        for position, coeff in enumerate(x.coefficients):
            if coeff % 2:
                target = self.f2_map[position]
                coefficients[self.f2_ring.monomial_index[tuple(target)]] ^= 1
        return self.f2_ring.Element(self.f2_ring, tuple(coefficients))


@dataclass(frozen=True)
class ZRingElement:
    """An element of a :class:`GradedZRing`: integer coefficients over
    the declared monomial basis."""

    ring: GradedZRing
    coefficients: tuple[int, ...]

    def __post_init__(self) -> None:
        if type(self.ring) is not GradedZRing:
            raise PhiZError("an element needs its exact ring")
        if len(self.coefficients) != len(self.ring.basis):
            raise PhiZError("coefficient tuple length mismatch")
        if any(type(c) is not int for c in self.coefficients):
            raise PhiZError("coefficients are exact ints")

    @property
    def is_zero(self) -> bool:
        return not any(self.coefficients)

    def __eq__(self, other: object) -> bool:
        return (
            type(other) is ZRingElement
            and self.ring == other.ring
            and self.coefficients == other.coefficients
        )

    def __hash__(self) -> int:
        return hash(
            (self.ring.name, self.ring.gens, self.ring.degrees,
             self.ring.basis, self.coefficients)
        )

    def __repr__(self) -> str:
        return self.ring.describe(self)


def point_ring_z() -> GradedZRing:
    """``H^*(pt; Z) = Z`` in degree 0 — the descent instantiation."""
    return GradedZRing("Z (M = pt, degree 0)", (), (), ((),))


def torus_ring_z() -> GradedZRing:
    """``H^*(T^2; Z) = Z[a,b]/(a^2, b^2)``, ``|a| = |b| = 1`` (graded-
    commutative: ``ba = -ab``), linked to the frozen ``F_2`` ring."""
    return GradedZRing(
        "H^*(T^2; Z)",
        ("alpha", "beta"),
        (1, 1),
        ((0, 0), (0, 1), (1, 0), (1, 1)),
        f2_ring=hl.torus_cohomology_f2(),
        f2_map=((0, 0), (0, 1), (1, 0), (1, 1)),
    )


def s2_ring_z() -> GradedZRing:
    """``H^*(S^2; Z) = Z[u]/(u^2)``, ``|u| = 2`` (even: commutes)."""
    return GradedZRing(
        "H^*(S^2; Z)",
        ("u",),
        (2,),
        ((0,), (1,)),
        f2_ring=hl.QuotientMonomialAlgebraF2("H^*(S^2; F_2)", ("u",), (2,)),
        f2_map=((0,), (1,)),
    )


def sigma2_ring_z() -> GradedZRing:
    """``H^*(Sigma_2; Z)``: four degree-1 generators, top classes
    ``a1*b1`` and ``a2*b2``; all cross-handle products killed (the
    relation ideal as data).  No frozen monomial ``F_2`` ring exists
    (the Work-2-7 Sigma_2 engine is a cochain table, not a quotient
    monomial ring) — the mod-2 bridge runs through the fixture cups."""
    return GradedZRing(
        "H^*(Sigma_2; Z)",
        ("a1", "b1", "a2", "b2"),
        (1, 1, 1, 1),
        (
            (0, 0, 0, 0),
            (0, 0, 0, 1), (0, 0, 1, 0), (0, 0, 1, 1),
            (0, 1, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0),
        ),
    )


# ---------------------------------------------------------------------------
# The ordered-face convention and the permutation law
# ---------------------------------------------------------------------------

def koszul_permutation_sign(order: Sequence[int], degrees: Sequence[int]) -> int:
    """The sign of the induced permutation on odd-degree labels.

    Reordering a left-to-right fold of homogeneous labels multiplies the
    product by the parity of the permutation restricted to the
    odd-degree positions (even-degree labels commute freely).
    """
    odd_positions = [i for i, d in enumerate(degrees) if d % 2]
    positions = [order.index(p) for p in odd_positions]
    inversions = sum(
        1
        for i in range(len(positions))
        for j in range(i + 1, len(positions))
        if positions[i] > positions[j]
    )
    return -1 if inversions % 2 else 1


def ordered_face_value(ring: GradedZRing, labels: Sequence[ZRingElement]):
    """``m(F)`` under the frozen ordered-face convention."""
    value = ring.unit()
    for label in labels:
        value = ring.multiply(value, label)
    return value


@dataclass(frozen=True)
class PermutationLawRow:
    """The ordered-face permutation law, measured on one witness face.

    ``pattern_degrees``: the homogeneous degrees of the witness labels.
    ``z_law``: every permutation of the fold reproduces the stored value
    times the Koszul sign (screened fail-closed at construction).
    ``sign_witness``: the measured sign of the first odd transposition
    (``-1`` whenever two odd labels trade places; ``1`` when no odd
    pair exists — recorded, never assumed).  ``f2_invisible``: the same
    permutations over the frozen ``F_2`` ring change nothing.
    """

    ring_name: str
    pattern_degrees: tuple[int, ...]
    permutations_checked: int
    z_law: bool
    sign_witness: int
    f2_invisible: bool

    def verifies(self, ring: GradedZRing) -> bool:
        if ring.name != self.ring_name:
            return False
        pattern = _witness_pattern(ring)
        degrees = tuple(ring.degree_of(p) for p in pattern)
        base = ordered_face_value(ring, pattern)
        z_law = True
        count = 0
        for order in permutations(range(len(pattern))):
            value = ordered_face_value(ring, [pattern[i] for i in order])
            if value != ring._scale(base, koszul_permutation_sign(order, degrees)):
                z_law = False
            count += 1
        return (
            degrees == self.pattern_degrees
            and count == self.permutations_checked
            and z_law == self.z_law
            and self.z_law
            and self.sign_witness == _sign_witness(ring)
        )


def _witness_pattern(ring: GradedZRing) -> list[ZRingElement]:
    """The frozen witness pattern: ``(1, gen_0, gen_1)`` where the ring
    admits two generators (a nondegenerate mixed-degree pattern — the
    product lives, and swapping the odd pair flips its sign),
    ``(1, gen, gen)`` for one generator, ``(1, 1, 1)`` for the point."""
    unit = ring.unit()
    if len(ring.gens) >= 2:
        g0 = ring.monomial_element(tuple(1 if i == 0 else 0 for i in range(len(ring.gens))))
        g1 = ring.monomial_element(tuple(1 if i == 1 else 0 for i in range(len(ring.gens))))
        return [unit, g0, g1]
    if len(ring.gens) == 1:
        return [unit, ring.monomial_element((1,)), ring.monomial_element((1,))]
    return [unit, unit, unit]


def _sign_witness(ring: GradedZRing) -> int:
    """The measured sign of swapping the first two odd-degree labels
    of the witness pattern (``1`` recorded when fewer than two odd
    labels exist — S^2 has none)."""
    pattern = _witness_pattern(ring)
    odd = [i for i, p in enumerate(pattern) if ring.degree_of(p) % 2]
    if len(odd) < 2:
        return 1
    i, j = odd[0], odd[1]
    swapped_pattern = list(pattern)
    swapped_pattern[i], swapped_pattern[j] = pattern[j], pattern[i]
    straight = ordered_face_value(ring, pattern)
    swapped = ordered_face_value(ring, swapped_pattern)
    if swapped == straight:
        return 1
    if swapped == ring.negate(straight):
        return -1
    raise PhiZError("the swap witness is not a sign multiple")


def permutation_law_row(ring: GradedZRing, f2_pairing=None) -> PermutationLawRow:
    """Measure the permutation law on the canonical witness face."""
    pattern = _witness_pattern(ring)
    degrees = tuple(ring.degree_of(p) for p in pattern)
    base = ordered_face_value(ring, pattern)
    z_ok = True
    count = 0
    for order in permutations(range(len(pattern))):
        value = ordered_face_value(ring, [pattern[i] for i in order])
        if value != ring._scale(base, koszul_permutation_sign(order, degrees)):
            z_ok = False
        count += 1
    f2_ok = True
    if f2_pairing is not None:
        reference = f2_pairing(tuple(range(len(pattern))))
        for order in permutations(range(len(pattern))):
            if f2_pairing(order) != reference:
                f2_ok = False
    row = PermutationLawRow(
        ring_name=ring.name,
        pattern_degrees=degrees,
        permutations_checked=count,
        z_law=z_ok,
        sign_witness=_sign_witness(ring),
        f2_invisible=f2_ok,
    )
    if not row.z_law:
        raise PhiZError("the ordered-face permutation law failed over Z")
    if not row.verifies(ring):
        raise PhiZError("the permutation-law row failed replay")
    return row


# ---------------------------------------------------------------------------
# Frozen carriers (Work-2-3 payloads, read-only reuse of pm.CupCarrier)
# ---------------------------------------------------------------------------

def frozen_carriers(ring: GradedZRing):
    """The Work-2-3 carrier menu, instantiated over one Z ring.

    Payloads mirror ``exp202``: the triangle ``(1, alpha, beta)``; the
    founding square quad ``(0,1,3,2)`` with labels ``(1, alpha, 1,
    beta)``; the closed tetrahedron boundary with labels ``(1, alpha,
    beta, 1)``; the closed octahedron with labels ``{0:1, 1:alpha,
    2:beta, 3:alpha, 4:1, 5:1}`` (the ring's first two generators in
    the alpha/beta slots).
    """
    if len(ring.gens) < 2:
        raise PhiZError("the frozen carrier menu needs a two-generator ring")
    one = ring.unit()
    g1 = ring.monomial_element(tuple(1 if i == 0 else 0 for i in range(len(ring.gens))))
    g2 = ring.monomial_element(tuple(1 if i == 1 else 0 for i in range(len(ring.gens))))
    triangle = pm.CupCarrier(
        ring, "triangle (Z)",
        (0, 1, 2), ((0, 1, 2),),
        ((0, ring.payload(one)), (1, ring.payload(g1)), (2, ring.payload(g2))),
    )
    square = pm.CupCarrier(
        ring, "founding square (Z)",
        (0, 1, 2, 3), ((0, 1, 3, 2),),
        ((0, ring.payload(one)), (1, ring.payload(g1)),
         (2, ring.payload(one)), (3, ring.payload(g2))),
    )
    from itertools import combinations

    faces = tuple(sorted(pm.canonical_face(t) for t in combinations(range(4), 3)))
    tet = pm.CupCarrier(
        ring, "dT3-on-T2 (Z)",
        (0, 1, 2, 3), faces,
        ((0, ring.payload(one)), (1, ring.payload(g1)),
         (2, ring.payload(g2)), (3, ring.payload(one))),
        closed=True,
    )
    octa_faces = tuple(sorted(pm.canonical_face(t) for t in product((0, 3), (1, 4), (2, 5))))
    labels = {0: one, 1: g1, 2: g2, 3: g1, 4: one, 5: one}
    octa = pm.CupCarrier(
        ring, "octahedron-on-T2 (Z)", tuple(range(6)), octa_faces,
        tuple(sorted((v, ring.payload(labels[v])) for v in labels)), closed=True,
    )
    return {"triangle": triangle, "square": square, "tetrahedron": tet, "octahedron": octa}


# ---------------------------------------------------------------------------
# Guarded Z moves: defect = Phi_after - Phi_before (the frozen certificate
# replay works verbatim: before + defect == after over Z)
# ---------------------------------------------------------------------------

def _z_finish(kind, name, descriptor, before, after, defect) -> pm.MoveCertificate:
    certificate = pm.MoveCertificate(
        kind=kind, name=name, descriptor=descriptor,
        vertices_before=before.vertices, faces_before=before.face_tuple,
        labels_before=before.labels,
        vertices_after=after.vertices, faces_after=after.face_tuple,
        labels_after=after.labels,
        defect=before.algebra.payload(defect), closed=before.closed,
        digest="pending",
    )
    import json

    object.__setattr__(
        certificate, "digest",
        sha256(json.dumps(certificate._digest_input()).encode("utf-8")).hexdigest(),
    )
    return certificate


def z_stellar_subdivide(carrier: pm.CupCarrier, face, new_label) -> pm.MoveCertificate:
    """Guarded 1-3 over Z: identical locality contract to the frozen
    Work-2-3 move; the defect is ``Phi_after - Phi_before``."""
    face_c = pm.canonical_face(tuple(face))
    if face_c not in carrier.face_tuple:
        raise PhiZError(f"stellar subdivision needs an existing face, got {face}")
    ring = carrier.algebra
    new_vid = max(carrier.vertices) + 1
    faces_new = [f for f in carrier.face_tuple if f != face_c]
    n = len(face_c)
    for i in range(n):
        faces_new.append(pm.canonical_face((face_c[i], face_c[(i + 1) % n], new_vid)))
    after = pm.CupCarrier(
        ring, carrier.name + "'",
        tuple(sorted(carrier.vertices + (new_vid,))),
        tuple(sorted(faces_new)),
        tuple(sorted(carrier.labels + ((new_vid, ring.payload(new_label)),))),
        carrier.closed,
    )
    defect = ring.add(after.phi_m(), ring.negate(carrier.phi_m()))
    descriptor = ("1-3", face_c, new_vid, ring.payload(new_label))
    certificate = _z_finish("1-3", carrier.name, descriptor, carrier, after, defect)
    if not certificate.verifies(ring):
        raise PhiZError("the Z stellar-move certificate failed replay")
    return certificate


def z_vertex_remove(carrier: pm.CupCarrier, vid: int) -> pm.MoveCertificate:
    """Guarded 3-1 over Z (the Work-2-3 guards, verbatim)."""
    if vid not in carrier.vertices:
        raise PhiZError("3-1 needs an existing vertex")
    ring = carrier.algebra
    faces = carrier.face_tuple
    star = [f for f in faces if vid in f]
    if len(star) != 3 or any(len(f) != 3 for f in star):
        raise PhiZError(f"3-1 guard: vertex {vid} must have exactly 3 triangular faces")
    link = tuple(sorted({v for f in star for v in f if v != vid}))
    if len(link) != 3:
        raise PhiZError("3-1 guard: the link of the vertex must be a 3-cycle")
    replacement = pm.canonical_face(link)
    if replacement in faces:
        raise PhiZError("3-1 guard: the replacement face already exists")
    faces_new = [f for f in faces if f not in star] + [replacement]
    after = pm.CupCarrier(
        ring, carrier.name + "'",
        tuple(v for v in carrier.vertices if v != vid),
        tuple(sorted(faces_new)),
        tuple(sorted((v, p) for v, p in carrier.labels if v != vid)),
        carrier.closed,
    )
    defect = ring.add(after.phi_m(), ring.negate(carrier.phi_m()))
    certificate = _z_finish("3-1", carrier.name, ("3-1", vid), carrier, after, defect)
    if not certificate.verifies(ring):
        raise PhiZError("the Z 3-1 certificate failed replay")
    return certificate


def z_edge_flip(carrier: pm.CupCarrier, edge) -> pm.MoveCertificate:
    """Guarded 2-2 over Z (the Work-2-3 guards, verbatim)."""
    key = tuple(sorted(edge))
    if key not in carrier.edge_set():
        raise PhiZError("2-2 needs an existing edge")
    ring = carrier.algebra
    faces = carrier.face_tuple
    incident = [f for f in faces if len(f) == 3 and set(key) <= set(f)]
    if len(incident) != 2:
        raise PhiZError("2-2 guard: the edge must lie in exactly two triangular faces")
    a, b = key
    c = pm._opposite_vertex(incident[0], a, b)
    d = pm._opposite_vertex(incident[1], a, b)
    if c == d:
        raise PhiZError("2-2 guard: degenerate quadrilateral")
    if tuple(sorted((c, d))) in carrier.edge_set():
        raise PhiZError("2-2 guard: the new diagonal is already an edge")
    g1, g2 = pm.canonical_face((a, c, d)), pm.canonical_face((b, d, c))
    if g1 in faces or g2 in faces:
        raise PhiZError("2-2 guard: a flipped face already exists")
    faces_new = [f for f in faces if f not in incident] + [g1, g2]
    after = pm.CupCarrier(
        ring, carrier.name + "'",
        carrier.vertices, tuple(sorted(faces_new)), carrier.labels, carrier.closed,
    )
    defect = ring.add(after.phi_m(), ring.negate(carrier.phi_m()))
    certificate = _z_finish("2-2", carrier.name, ("2-2", key), carrier, after, defect)
    if not certificate.verifies(ring):
        raise PhiZError("the Z 2-2 certificate failed replay")
    return certificate


def z_run_history(name, carrier, steps) -> pm.MoveHistory:
    """Run guarded Z moves step by step (fail-fast, telescoping replay).

    The frozen ``MoveHistory`` check ``Phi_last = Phi_first + sum of
    defects`` holds over ``Z`` verbatim because every defect is signed.
    """
    current = carrier
    moves = []
    for step in steps:
        kind = step[0]
        if kind == "1-3":
            certificate = z_stellar_subdivide(current, step[1], step[2])
        elif kind == "3-1":
            certificate = z_vertex_remove(current, step[1])
        elif kind == "2-2":
            certificate = z_edge_flip(current, step[1])
        else:
            raise PhiZError(f"unknown move kind {kind!r}")
        moves.append(certificate)
        current = pm.CupCarrier(
            current.algebra, current.name + "'",
            certificate.vertices_after, certificate.faces_after,
            certificate.labels_after, certificate.closed,
        )
    history = pm.MoveHistory(name, tuple(moves))
    if not history.verifies(carrier.algebra):
        raise PhiZError("the Z move history failed telescoping replay")
    return history


# ---------------------------------------------------------------------------
# The signed defect cochains and the generator-box classification
# ---------------------------------------------------------------------------

def theta_z(ring, w, x, y, z):
    """``Theta_Z(w,x,y,z) = wxy + wxz + wyz + xyz`` in argument order —
    the graded tetrahedral boundary sum (the Work-2-3 ``Theta`` shape,
    now with Koszul signs)."""
    mul = ring.multiply
    add = ring.add
    return add(
        add(add(mul(mul(w, x), y), mul(mul(w, x), z)), mul(mul(w, y), z)),
        mul(mul(x, y), z),
    )


def theta_z_face_order(ring, a, b, c, u):
    """The tetrahedral boundary sum in the *move's* face order (the new
    vertex last — its id is ``max + 1``, so every canonical star face
    ends in it)."""
    mul = ring.multiply
    add = ring.add
    return add(
        add(add(mul(mul(a, b), u), mul(mul(a, c), u)), mul(mul(b, c), u)),
        mul(mul(a, b), c),
    )


def stellar_defect_z(ring, a, b, c, u):
    """Payload-level 1-3 defect over Z: ``(AB+AC+BC)U - ABC``."""
    mul = ring.multiply
    add = ring.add
    return add(
        add(add(mul(mul(a, b), u), mul(mul(a, c), u)), mul(mul(b, c), u)),
        ring.negate(mul(mul(a, b), c)),
    )


def flip_defect_z(ring, a, b, c, d):
    """Payload-level 2-2 defect over Z: ``ACD + BCD - ABC - ABD``."""
    mul = ring.multiply
    add = ring.add
    return add(
        add(mul(mul(a, c), d), mul(mul(b, c), d)),
        ring.negate(add(mul(mul(a, b), c), mul(mul(a, b), d))),
    )


def _defect_engine(ring, move, args):
    """The payload-level defect.  Slot convention: for the stellar move
    ``args = (a, b, c, u)`` — the face labels in ascending-vertex order
    followed by the new vertex's label (last, matching the canonical
    star faces); for the flip ``args = (a, b, c, d)`` as in the frozen
    Work-2-3 move."""
    if move == "1-3":
        return stellar_defect_z(ring, args[0], args[1], args[2], args[3])
    return flip_defect_z(ring, args[0], args[1], args[2], args[3])


@dataclass(frozen=True)
class ZDefectBox:
    """The signed-defect classification over one generator box.

    The ring is infinite; the honest universe is the **generator box**
    (zero plus every basis monomial).  The payload-level defect is
    Z-multilinear in its arguments (screened separately on witnesses),
    so the box determines the whole lattice defect — but *densities*
    are box-scoped, and no lattice claim is made.  ``even_nonzero``
    counts the F2-blind defects: nonzero over Z, zero mod 2.
    ``all_ones_even``: the all-unit configuration defects ``2`` on
    every ring (the Work-2-3 ``M = pt`` shadow, family-wide).
    ``carrier_agreement``/``carrier_witnesses``: the payload engine
    agrees with *certificate-level* defects (real guarded moves, both
    ``Phi`` values recomputed from carriers) on the lex-first
    zero/nonzero/even quadruples plus a deterministic strided sample.
    """

    ring_name: str
    move: str
    box_size: int
    total: int
    zero_count: int
    even_nonzero: int
    all_ones_even: bool
    carrier_agreement: bool
    carrier_witnesses: int
    lex_first_zero: tuple
    lex_first_nonzero: tuple
    lex_first_even: tuple

    def verifies(self, ring: GradedZRing) -> bool:
        if ring.name != self.ring_name or self.move not in ("1-3", "2-2"):
            return False
        data = _enumerate_z_defects(ring, self.move)
        return (
            data["box_size"] == self.box_size
            and data["total"] == self.total
            and data["zero"] == self.zero_count
            and data["even_nonzero"] == self.even_nonzero
            and data["all_ones_even"] == self.all_ones_even
            and data["carrier_agreement"] == self.carrier_agreement
            and data["carrier_witnesses"] == self.carrier_witnesses
            and data["first_zero"] == self.lex_first_zero
            and data["first_nonzero"] == self.lex_first_nonzero
            and data["first_even"] == self.lex_first_even
        )


def _carrier_defect(ring: GradedZRing, move: str, args) -> tuple:
    """The certificate-level defect: a real guarded move on a real
    labelled carrier, both ``Phi`` values recomputed from raw carrier
    data by the frozen replay (never from any formula)."""
    if move == "1-3":
        a, b, c, u = args
        carrier = pm.CupCarrier(
            ring, "box witness", (0, 1, 2), ((0, 1, 2),),
            ((0, ring.payload(a)), (1, ring.payload(b)), (2, ring.payload(c))),
        )
        certificate = z_stellar_subdivide(carrier, (0, 1, 2), u)
    else:
        a, b, c, d = args
        carrier = pm.CupCarrier(
            ring, "box witness", (0, 1, 2, 3), ((0, 1, 2), (0, 1, 3)),
            ((0, ring.payload(a)), (1, ring.payload(b)),
             (2, ring.payload(c)), (3, ring.payload(d))),
        )
        certificate = z_edge_flip(carrier, (0, 1))
    return certificate.defect


def _enumerate_z_defects(ring: GradedZRing, move: str) -> dict:
    box = ring.generator_box()
    total = zero = even = 0
    first_zero = first_nonzero = first_even = None
    quadruples = []
    for w in box:
        for x in box:
            for y in box:
                for z in box:
                    args = (w, x, y, z)
                    defect = _defect_engine(ring, move, args)
                    total += 1
                    if defect.is_zero:
                        zero += 1
                        if first_zero is None:
                            first_zero = tuple(ring.payload(e) for e in args)
                    else:
                        if first_nonzero is None:
                            first_nonzero = tuple(ring.payload(e) for e in args)
                        if all(c % 2 == 0 for c in defect.coefficients):
                            even += 1
                            if first_even is None:
                                first_even = tuple(ring.payload(e) for e in args)
                    quadruples.append(args)
    # carrier agreement: lex-first zero/nonzero/even + a strided sample
    stride = max(1, total // 12)
    witnesses = []
    for payload in (first_zero, first_nonzero, first_even):
        if payload is not None:
            witnesses.append(tuple(ring.from_payload(p) for p in payload))
    witnesses.extend(quadruples[::stride])
    agreement = True
    for args in witnesses:
        payload_defect = _defect_engine(ring, move, args)
        if _carrier_defect(ring, move, args) != ring.payload(payload_defect):
            agreement = False
    unit = ring.unit()
    all_ones = _defect_engine(ring, move, (unit, unit, unit, unit))
    all_ones_even = (not all_ones.is_zero) and all(
        c % 2 == 0 for c in all_ones.coefficients
    )
    return {
        "box_size": len(box), "total": total, "zero": zero,
        "even_nonzero": even, "all_ones_even": all_ones_even,
        "carrier_agreement": agreement, "carrier_witnesses": len(witnesses),
        "first_zero": first_zero, "first_nonzero": first_nonzero,
        "first_even": first_even,
    }


def classify_z_defects(ring: GradedZRing, move: str) -> ZDefectBox:
    data = _enumerate_z_defects(ring, move)
    box = ZDefectBox(
        ring_name=ring.name, move=move, box_size=data["box_size"],
        total=data["total"], zero_count=data["zero"],
        even_nonzero=data["even_nonzero"], all_ones_even=data["all_ones_even"],
        carrier_agreement=data["carrier_agreement"],
        carrier_witnesses=data["carrier_witnesses"],
        lex_first_zero=data["first_zero"], lex_first_nonzero=data["first_nonzero"],
        lex_first_even=data["first_even"],
    )
    if not box.verifies(ring):
        raise PhiZError("the Z defect classification failed replay")
    if not box.carrier_agreement:
        raise PhiZError("the payload engine disagreed with a certificate defect")
    return box


def multilinearity_screens(ring: GradedZRing, move: str) -> dict:
    """Fail-closed additivity/negation screens for the defect in each slot
    plus the measured S4 behaviour of ``theta_z``.

    Witnesses: the generator-box elements and the sum ``g1 + g2``
    (genuine Z-linear combinations, invisible to any F2 enumeration).
    The swap probe measures that ``theta_z`` is NEITHER symmetric NOR
    antisymmetric under swapping two odd arguments over Z — the S4
    symmetry of the F2 ``Theta`` (Work 2-17 R3) is an F2 phenomenon;
    only the per-term Koszul signs survive (the ring's graded-
    commutativity screen).  Recorded as data, never repaired.
    """
    box = ring.generator_box()
    x0 = box[1]
    y0 = box[2] if len(box) > 2 else box[1]
    x_sum = ring.add(x0, y0)
    for slot in range(4):
        base = [x0, y0, y0, y0]
        summed = list(base)
        summed[slot] = x_sum
        left = _defect_engine(ring, move, tuple(summed))
        a = list(base)
        a[slot] = x0
        b = list(base)
        b[slot] = y0
        right = ring.add(
            _defect_engine(ring, move, tuple(a)),
            _defect_engine(ring, move, tuple(b)),
        )
        if left != right:
            raise PhiZError(f"additivity failed in slot {slot}")
        negated = list(base)
        negated[slot] = ring.negate(base[slot])
        if _defect_engine(ring, move, tuple(negated)) != ring.negate(
            _defect_engine(ring, move, tuple(base))
        ):
            raise PhiZError(f"negation failed in slot {slot}")
    unit = ring.unit()
    odd = [element for element in box if ring.degree_of(element) % 2]
    if len(odd) >= 2:
        first, second = odd[0], odd[1]
    else:
        first, second = x0, y0
    straight = theta_z(ring, first, second, unit, unit)
    swapped = theta_z(ring, second, first, unit, unit)
    if swapped == straight:
        swap_behaviour = "symmetric"
    elif swapped == ring.negate(straight):
        swap_behaviour = "antisymmetric"
    else:
        swap_behaviour = "neither"
    return {
        "slots": 4,
        "witness_elements": len(box),
        "swap_behaviour": swap_behaviour,
        "swap_straight": ring.payload(straight),
        "swap_swapped": ring.payload(swapped),
    }


# ---------------------------------------------------------------------------
# Orientation: the oriented fixtures and the honest exclusions
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class OrientationExclusionNote:
    """The five frozen surfaces with measured orientability verdicts.

    The Klein bottle and RP^2 are excluded from the Z contract by
    charter repair D2 (non-orientable: F2 only).  Recorded, never
    repaired — the exclusion is a measured verdict, not an engine
    limitation.
    """

    verdicts: tuple[tuple[str, bool], ...]
    excluded: tuple[str, ...]

    def verifies(self) -> bool:
        return len(self.verdicts) == 5 and len(self.excluded) == 2


def orientation_menu() -> OrientationExclusionNote:
    from apoly import algebra_comparison as ac
    from apoly import gauge_intersection as gl

    fixtures = [
        hl.torus_grid(3),
        hl.rp2_minimal(),
        ac.klein_bottle(3),
        ac.genus_two_surface(3)[0],
        pm.s2_boundary(),
    ]
    verdicts = tuple((fx.name, fx.orientable()) for fx in fixtures)
    excluded = tuple(name for name, ok in verdicts if not ok)
    note = OrientationExclusionNote(verdicts=verdicts, excluded=excluded)
    if not note.verifies() or set(note.excluded) != {
        "minimal RP^2 (antipodal icosahedron boundary)",
        "Klein bottle N_2 (flip grid n=3)",
    }:
        raise PhiZError("the orientation menu drifted from the frozen five surfaces")
    gl.surface_menu()  # the frozen menu re-certifies (drift guard)
    return note


def oriented_triangles(fixture) -> tuple[tuple[int, int, int], ...]:
    """A deterministic consistent orientation of every triangle.

    Seed: triangle 0 in its stored (sorted) order; propagation across
    shared edges by DFS (neighbours in index order); fail-closed on
    inconsistency (non-orientable surfaces raise here).
    """
    if not fixture.is_closed_surface():
        raise PhiZError("orientation needs a closed surface")
    triangles = list(fixture.triangles)
    edge_to_triangles: dict[tuple[int, int], list[int]] = {}
    for index, t in enumerate(triangles):
        for i in range(3):
            key = tuple(sorted((t[i], t[(i + 1) % 3])))
            edge_to_triangles.setdefault(key, []).append(index)
    orientations: dict[int, tuple[int, int, int]] = {0: tuple(triangles[0])}
    stack = [0]
    while stack:
        current = stack.pop()
        t = orientations[current]
        for i in range(3):
            a, b = t[i], t[(i + 1) % 3]
            key = tuple(sorted((a, b)))
            for other in edge_to_triangles[key]:
                if other == current or other in orientations:
                    continue
                u = triangles[other]
                # the neighbour must traverse the shared edge b -> a;
                # the cyclic order (b, a, w) does exactly that (w the
                # third vertex) regardless of its stored order
                w = next(v for v in u if v not in (a, b))
                orientations[other] = (b, a, w)
                stack.append(other)
    if len(orientations) != len(triangles):
        raise PhiZError("orientation propagation failed (non-orientable fixture)")
    result = tuple(orientations[i] for i in range(len(triangles)))
    # screen: every edge traversed exactly once in each direction (the
    # directed boundary edges of [v0,v1,v2] are v0->v1, v1->v2, v2->v0)
    balance: dict[tuple[int, int], int] = {}
    for v0, v1, v2 in result:
        for a, b in ((v0, v1), (v1, v2), (v2, v0)):
            key = (a, b) if a < b else (b, a)
            balance[key] = balance.get(key, 0) + (1 if a < b else -1)
    if any(value != 0 for value in balance.values()):
        raise PhiZError("the oriented triangles failed the opposite-direction screen")
    return result


def orientation_signs(fixture) -> tuple[int, ...]:
    """``+1`` where the oriented triple is an even permutation of the
    sorted order, else ``-1`` (converts canonical triangle coordinates
    to oriented-class evaluations)."""
    signs = []
    for oriented in oriented_triangles(fixture):
        base = sorted(oriented)
        positions = [base.index(v) for v in oriented]
        inversions = sum(
            1
            for i in range(3)
            for j in range(i + 1, 3)
            if positions[i] > positions[j]
        )
        signs.append(1 if inversions % 2 == 0 else -1)
    return tuple(signs)


def oriented_walk_chain(fixture, edges: Sequence[tuple[int, int]]) -> tuple[int, ...]:
    """The integral 1-chain of a named cycle, in canonical fixture-edge
    coordinates: ``+1`` on each edge traversed along its canonical
    (ascending) direction, ``-1`` against (fail-closed).

    Convention (frozen): the cycle's orientation is the traversal of
    its stored edge sequence — consecutive edges (including the closing
    wrap) share exactly one vertex.
    """
    if len(edges) < 2:
        raise PhiZError("a named cycle has at least two edges")
    for edge in edges:
        if tuple(sorted(edge)) != tuple(edge):
            raise PhiZError("named-cycle edges are canonical sorted pairs")
    edge_index = {tuple(e): i for i, e in enumerate(fixture.edges)}
    if any(tuple(e) not in edge_index for e in edges):
        raise PhiZError("a named-cycle edge is not an edge of the fixture")
    if len(set(edges)) != len(edges):
        raise PhiZError("named-cycle edges must be distinct")
    # entry vertex: the endpoint of edges[0] NOT shared with edges[1]
    shared01 = set(edges[0]) & set(edges[1])
    if len(shared01) != 1:
        raise PhiZError("the first two edges share exactly one vertex")
    entry = (set(edges[0]) - shared01).pop()
    chain = [0] * len(fixture.edges)
    current = entry
    for edge in edges:
        a, b = edge
        if current == a:
            start, end = a, b
        elif current == b:
            start, end = b, a
        else:
            raise PhiZError("the edge sequence is not a walk (no shared vertex)")
        chain[edge_index[edge]] += 1 if start < end else -1
        current = end
    if current != entry:
        raise PhiZError("the walk does not close")
    return tuple(chain)


def d2_z(fixture) -> tuple[tuple[int, ...], ...]:
    """Integral ``d2`` matrix: rows = canonical edges, columns =
    triangles, entries signed by the declared orientation.

    ``d[v0,v1,v2] = [v1,v2] - [v0,v2] + [v0,v1]`` — note the MINUS on
    the ``[v0,v2]`` term (the directed boundary edge is ``v2->v0``)."""
    edge_index = {e: i for i, e in enumerate(fixture.edges)}
    columns = []
    for oriented in oriented_triangles(fixture):
        v0, v1, v2 = oriented
        column = [0] * len(fixture.edges)
        for a, b, factor in ((v1, v2, 1), (v0, v2, -1), (v0, v1, 1)):
            key = (a, b) if a < b else (b, a)
            column[edge_index[key]] += factor * (1 if a < b else -1)
        columns.append(tuple(column))
    return tuple(columns)


def d1_z(fixture) -> tuple[tuple[int, ...], ...]:
    """Integral ``d1`` matrix: rows = vertices, columns = canonical edges."""
    columns = []
    for a, b in fixture.edges:
        column = [0] * len(fixture.vertices)
        column[b] += 1
        column[a] -= 1
        columns.append(tuple(column))
    return tuple(columns)


def _matvec(matrix: Sequence[Sequence[int]], vector: Sequence[int]) -> tuple[int, ...]:
    if not matrix:
        return ()
    return tuple(sum(row[i] * vector[i] for i in range(len(vector))) for row in matrix)


def _boundary(columns: Sequence[Sequence[int]], chain: Sequence[int]) -> tuple[int, ...]:
    """Apply a boundary operator given as per-cell columns:
    ``sum_c chain[c] * columns[c]``."""
    if not columns:
        return ()
    width = len(columns[0])
    result = [0] * width
    for coefficient, column in zip(chain, columns):
        if coefficient:
            for i in range(width):
                result[i] += coefficient * column[i]
    return tuple(result)


def _solve_exact(matrix: Sequence[Sequence[int]], rhs: Sequence[int], columns: int):
    """Gaussian elimination over ``Fraction``; pivots lexicographic,
    free variables zero.  Returns ``None`` when inconsistent."""
    rows = [list(map(Fraction, row)) + [Fraction(rhs[i])] for i, row in enumerate(matrix)]
    pivot_columns: list[int] = []
    row_index = 0
    for column in range(columns):
        pivot = next((r for r in range(row_index, len(rows)) if rows[r][column] != 0), None)
        if pivot is None:
            continue
        rows[row_index], rows[pivot] = rows[pivot], rows[row_index]
        factor = rows[row_index][column]
        rows[row_index] = [value / factor for value in rows[row_index]]
        for r in range(len(rows)):
            if r != row_index and rows[r][column] != 0:
                scale = rows[r][column]
                rows[r] = [
                    value - scale * pivot_value
                    for value, pivot_value in zip(rows[r], rows[row_index])
                ]
        pivot_columns.append(column)
        row_index += 1
        if row_index == len(rows):
            break
    for row in rows:
        if all(value == 0 for value in row[:-1]) and row[-1] != 0:
            return None
    solution = [Fraction(0)] * columns
    for r, column in enumerate(pivot_columns):
        solution[column] = rows[r][-1]
    return solution


def solve_dual_cocycles(
    fixture, named_cycles: Sequence[tuple[str, Sequence[tuple[int, int]]]]
) -> tuple[tuple[int, ...], ...]:
    """Integral cocycles dual to the named cycle basis (canonical, exact).

    Constraints per cocycle: ``d a = 0`` (one equation per triangle) and
    ``<a, z_i> = delta_ij`` (one per named cycle).  Solved over
    ``Fraction`` with lexicographic pivots and free variables zero
    (deterministic); the solution is screened integral and re-measured
    fail-closed (coclosedness + the pairing identity).
    """
    coboundary_rows = d2_z(fixture)  # row t = d2[t] (edge-vector); (da)(t) = <d2[t], a>
    pairing_rows = [oriented_walk_chain(fixture, edges) for _, edges in named_cycles]
    matrix = [list(row) for row in coboundary_rows] + [list(row) for row in pairing_rows]
    rhs_base = [0] * len(coboundary_rows)
    duals = []
    for position in range(len(named_cycles)):
        rhs = rhs_base + [1 if i == position else 0 for i in range(len(named_cycles))]
        solution = _solve_exact(matrix, rhs, len(fixture.edges))
        if solution is None:
            raise PhiZError("the dual cocycle system is inconsistent")
        if any(value.denominator != 1 for value in solution):
            raise PhiZError("the canonical dual cocycle is not integral")
        vector = tuple(int(value) for value in solution)
        if any(_matvec(coboundary_rows, vector)):
            raise PhiZError("the dual cocycle failed its coclosedness screen")
        for index, row in enumerate(pairing_rows):
            value = sum(row[i] * vector[i] for i in range(len(vector)))
            expected = 1 if index == position else 0
            if value != expected:
                raise PhiZError("the dual cocycle failed its pairing screen")
        duals.append(vector)
    return tuple(duals)


_EDGE_POSITION: dict[tuple[int, int], int] = {}


def bind_fixture_edges(fixture) -> None:
    """Freeze the edge coordinate table for one fixture (deterministic)."""
    _EDGE_POSITION.clear()
    for index, edge in enumerate(fixture.edges):
        _EDGE_POSITION[tuple(edge)] = index


def _directed_value(cochain: Sequence[int], u: int, v: int) -> int:
    """A 1-cochain evaluated on a directed edge: ``+c[e]`` along the
    canonical direction, ``-c[e]`` against it."""
    if u < v:
        return cochain[_EDGE_POSITION[(u, v)]]
    return -cochain[_EDGE_POSITION[(v, u)]]


def cup_aw_z(cochain_a: Sequence[int], cochain_b: Sequence[int], fixture) -> tuple[int, ...]:
    """The signed Alexander-Whitney cup on integral 1-cochains.

    ``(a smile b)(v0,v1,v2) = a(v0->v1) * b(v1->v2)`` with the GLOBAL
    vertex-id ordering (the sorted triple) supplying the front/back
    split — the frozen Work-2-2/2-3 convention, now with signed edge
    values.  The orientation of the fundamental class enters ONLY
    through :func:`fundamental_pairing` (evaluating a cup on the
    propagated per-triangle orientations would not define a cup
    representative at all: reordering the split is not antisymmetric).
    """
    bind_fixture_edges(fixture)
    values = []
    for triangle in fixture.triangles:
        s0, s1, s2 = triangle
        values.append(
            _directed_value(cochain_a, s0, s1) * _directed_value(cochain_b, s1, s2)
        )
    return tuple(values)


def fundamental_pairing(cochain2: Sequence[int], fixture) -> int:
    """``<c, [M]>`` over Z: the sum over the oriented fundamental class
    (``[M] = sum_i sign_i [sorted_i]`` with the declared orientation)."""
    signs = orientation_signs(fixture)
    return sum(sign * value for sign, value in zip(signs, cochain2))


def cap_z_1(cochain: Sequence[int], fixture) -> tuple[int, ...]:
    """``c cap [M]`` for a 1-cochain: the integral 1-chain
    ``sum_i sign_i * c(s0->s1) * [s1->s2]`` (sorted ordering, signs
    through the oriented fundamental class — consistent with
    :func:`cup_aw_z` and the adjunction ``<g, c cap [M]> = <c smile g,
    [M]>``)."""
    bind_fixture_edges(fixture)
    signs = orientation_signs(fixture)
    chain = [0] * len(fixture.edges)
    for triangle, sign in zip(fixture.triangles, signs):
        s0, s1, s2 = triangle
        coefficient = sign * _directed_value(cochain, s0, s1)
        if coefficient:
            key = (s1, s2) if s1 < s2 else (s2, s1)
            index = _EDGE_POSITION[key]
            chain[index] += coefficient if s1 < s2 else -coefficient
    return tuple(chain)


def cap_z_2(cochain2: Sequence[int], fixture) -> tuple[int, ...]:
    """``c cap [M]`` for a 2-cochain: the 0-chain
    ``sum_i sign_i * c[i] * s2(i)`` (values in canonical coordinates)."""
    signs = orientation_signs(fixture)
    chain = [0] * len(fixture.vertices)
    for triangle, value, sign in zip(fixture.triangles, cochain2, signs):
        if value:
            chain[triangle[2]] += sign * value
    return tuple(chain)


# ---------------------------------------------------------------------------
# The integral Poincare-duality table
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class IntegralDualityTable:
    """The signed cup table on one oriented fixture (all measured).

    ``cup_matrix``: ``<dual_i smile dual_j, [M]>`` (antisymmetric,
    screened).  ``kappa``: the measured orientation constant ``<dual_0
    smile dual_1, [M]>`` (= +-1, screened) on two-generator fixtures.
    ``det_table_checked``/``det_table_agrees``: the box-measured
    identity ``<(p a + q b) smile (r a + s b), [M]> == kappa(ps - qr)``
    on ``[-2,2]^4`` (the cited determinant form, computed on the
    fixture).  ``cap_adjunction``: ``<g, c cap [M]> == <c smile g,
    [M]>`` for every dual pair (the swapped-argument integral form).
    """

    fixture_name: str
    cycle_names: tuple[str, ...]
    cup_matrix: tuple[tuple[int, ...], ...]
    kappa: int
    det_table_checked: int
    det_table_agrees: bool
    antisymmetry: bool
    cap_adjunction: bool

    def verifies(self, fixture, named_cycles) -> bool:
        if fixture.name != self.fixture_name:
            return False
        d1 = d1_z(fixture)
        for _, edges in named_cycles:
            if any(_boundary(d1, oriented_walk_chain(fixture, edges))):
                return False
        duals = solve_dual_cocycles(fixture, named_cycles)
        matrix = []
        for a in duals:
            row = []
            for b in duals:
                row.append(fundamental_pairing(cup_aw_z(a, b, fixture), fixture))
            matrix.append(tuple(row))
        antisymmetry = all(
            matrix[i][j] == -matrix[j][i]
            for i in range(len(duals))
            for j in range(len(duals))
        )
        adjunction = all(
            sum(
                gamma[e] * cap_z_1(c, fixture)[e] for e in range(len(fixture.edges))
            )
            == fundamental_pairing(cup_aw_z(c, gamma, fixture), fixture)
            for c in duals
            for gamma in duals
        )
        kappa = 0
        checked = 0
        agrees = True
        if len(duals) == 2:
            alpha, beta = duals
            kappa = fundamental_pairing(cup_aw_z(alpha, beta, fixture), fixture)
            for p, q, r, s in product(range(-2, 3), repeat=4):
                c1 = [p * alpha[i] + q * beta[i] for i in range(len(alpha))]
                c2 = [r * alpha[i] + s * beta[i] for i in range(len(alpha))]
                checked += 1
                if fundamental_pairing(cup_aw_z(c1, c2, fixture), fixture) != kappa * (
                    p * s - q * r
                ):
                    agrees = False
        return (
            tuple(matrix) == self.cup_matrix
            and kappa == self.kappa
            and checked == self.det_table_checked
            and agrees == self.det_table_agrees
            and self.det_table_agrees
            and antisymmetry == self.antisymmetry
            and self.antisymmetry
            and adjunction == self.cap_adjunction
            and self.cap_adjunction
        )


def integral_duality(
    fixture, named_cycles: Sequence[tuple[str, Sequence[tuple[int, int]]]]
) -> IntegralDualityTable:
    """Measure the integral duality table on one oriented fixture.

    Screens (fail-closed, in the builder): every named cycle is an
    integral cycle (``d1 z = 0``); the duals solve the exact system;
    ``|kappa| = 1`` on two-generator fixtures; antisymmetry; the
    determinant box; the swapped-argument cap adjunction; full replay.
    """
    d1 = d1_z(fixture)
    for name, edges in named_cycles:
        if any(_boundary(d1, oriented_walk_chain(fixture, edges))):
            raise PhiZError(f"cycle {name} failed its integral cycle screen")
    duals = solve_dual_cocycles(fixture, named_cycles)
    matrix = []
    for a in duals:
        row = []
        for b in duals:
            row.append(fundamental_pairing(cup_aw_z(a, b, fixture), fixture))
        matrix.append(tuple(row))
    if not all(
        matrix[i][j] == -matrix[j][i]
        for i in range(len(duals))
        for j in range(len(duals))
    ):
        raise PhiZError("the fixture cup table failed antisymmetry")
    for c in duals:
        if any(_boundary(d1, cap_z_1(c, fixture))):
            raise PhiZError("the cap of a cocycle failed its cycle screen")
    for c in duals:
        for gamma in duals:
            left = sum(
                gamma[e] * cap_z_1(c, fixture)[e] for e in range(len(fixture.edges))
            )
            right = fundamental_pairing(cup_aw_z(c, gamma, fixture), fixture)
            if left != right:
                raise PhiZError("the swapped-argument cap adjunction failed")
    kappa = 0
    checked = 0
    if len(duals) == 2:
        alpha, beta = duals
        kappa = fundamental_pairing(cup_aw_z(alpha, beta, fixture), fixture)
        if abs(kappa) != 1:
            raise PhiZError("the orientation constant kappa must be +-1")
        for p, q, r, s in product(range(-2, 3), repeat=4):
            c1 = [p * alpha[i] + q * beta[i] for i in range(len(alpha))]
            c2 = [r * alpha[i] + s * beta[i] for i in range(len(alpha))]
            checked += 1
            if fundamental_pairing(cup_aw_z(c1, c2, fixture), fixture) != kappa * (
                p * s - q * r
            ):
                raise PhiZError(
                    "the measured cup pairing disagreed with the determinant form"
                )
    table = IntegralDualityTable(
        fixture_name=fixture.name,
        cycle_names=tuple(name for name, _ in named_cycles),
        cup_matrix=tuple(matrix),
        kappa=kappa,
        det_table_checked=checked,
        det_table_agrees=True,
        antisymmetry=True,
        cap_adjunction=True,
    )
    if not table.verifies(fixture, named_cycles):
        raise PhiZError("the integral duality table failed replay")
    return table


@dataclass(frozen=True)
class Sigma2RingCertification:
    """The presented ``Sigma_2`` Z-ring's structure constants vs the
    fixture cups: the transport ``a_i -> dual_i`` matches every product
    — cross-handle products die in both, handle products live in both,
    with the two measured handle constants ``kappa_1, kappa_2 = +-1``
    and matching antisymmetric signs (fail-closed)."""

    handle_constants: tuple[int, int]
    cross_terms_zero: bool
    ring_products: tuple[tuple[int, int, int], ...]

    def verifies(self, ring: GradedZRing, table: IntegralDualityTable) -> bool:
        if len(table.cup_matrix) != 4:
            return False
        matrix = table.cup_matrix
        constants = (matrix[0][1], matrix[2][3])
        if any(abs(c) != 1 for c in constants):
            return False
        handle_of = lambda i: i // 2
        cross_zero = all(
            matrix[i][j] == 0
            for i in range(4)
            for j in range(4)
            if handle_of(i) != handle_of(j)
        )
        products = _sigma2_top_products(ring)
        return (
            constants == self.handle_constants
            and cross_zero == self.cross_terms_zero
            and self.cross_terms_zero
            and products == self.ring_products
            and all(
                matrix[i][j]
                == constants[handle_of(i)] * coefficient
                for (i, j, coefficient) in products
            )
        )


def _sigma2_top_products(ring: GradedZRing) -> tuple[tuple[int, int, int], ...]:
    """The ring's H1xH1 top coefficients: ``(i, j, c)`` with
    ``gen_i * gen_j = c * top + (dead cross terms)``."""
    products = []
    for i in range(4):
        for j in range(4):
            left = ring.monomial_element(tuple(1 if k == i else 0 for k in range(4)))
            right = ring.monomial_element(tuple(1 if k == j else 0 for k in range(4)))
            product = ring.multiply(left, right)
            top = (
                product.coefficients[ring.monomial_index[(1, 1, 0, 0)]]
                + product.coefficients[ring.monomial_index[(0, 0, 1, 1)]]
            )
            if top:
                products.append((i, j, top))
    return tuple(products)


def sigma2_ring_certification(
    ring: GradedZRing, table: IntegralDualityTable
) -> Sigma2RingCertification:
    matrix = table.cup_matrix
    certification = Sigma2RingCertification(
        handle_constants=(matrix[0][1], matrix[2][3]),
        cross_terms_zero=all(
            matrix[i][j] == 0
            for i in range(4)
            for j in range(4)
            if i // 2 != j // 2
        ),
        ring_products=_sigma2_top_products(ring),
    )
    if not certification.verifies(ring, table):
        raise PhiZError("the Sigma_2 ring certification failed")
    return certification


# ---------------------------------------------------------------------------
# Z(K) = PD(Phi_Z(K)) over Z: the transported reading
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class PDReadingZ:
    """``Z(K) = PD(Phi_Z(K))`` on one oriented fixture (all measured).

    The ring's degree-1 part transports along the declared map
    (generator k -> the k-th integral dual cocycle) and caps to an
    integral 1-chain; the degree-2 part transports to the declared top
    representative (the unit cochain on the lex-first triangle, scaled
    by its orientation sign so it pairs ``+1`` with ``[M]``) and caps
    to a 0-chain.  ``pairings`` are the class coordinates
    ``<dual_i, Z_1>`` (well-defined); ``total_zero_weight`` is the
    0-chain total (the well-defined part of the top reading).  The
    mod-2 reduction of the coordinates is the frozen Work-2-3 F2
    reading's class (screened in the experiment).
    """

    carrier_name: str
    phi_payload: tuple
    one_chain: tuple[int, ...]
    zero_chain: tuple[int, ...]
    pairings: tuple[int, ...]
    total_zero_weight: int

    def verifies(self, ring, carrier, fixture, named_cycles) -> bool:
        if carrier.name != self.carrier_name:
            return False
        replay = _pd_reading_measure(ring, carrier, fixture, named_cycles)
        return (
            replay.phi_payload == self.phi_payload
            and replay.one_chain == self.one_chain
            and replay.zero_chain == self.zero_chain
            and replay.pairings == self.pairings
            and replay.total_zero_weight == self.total_zero_weight
        )


def _top_representative(fixture) -> tuple[int, ...]:
    """The declared top 2-cochain: unit on the lex-first triangle, with
    the orientation sign making ``<top, [M]> = +1`` (deterministic)."""
    signs = orientation_signs(fixture)
    values = [0] * len(fixture.triangles)
    values[0] = signs[0]
    if fundamental_pairing(values, fixture) != 1:
        raise PhiZError("the declared top representative must pair +1 with [M]")
    return tuple(values)


def _pd_reading_measure(ring, carrier, fixture, named_cycles) -> PDReadingZ:
    """The reading measurement (no replay)."""
    if carrier.algebra is not ring and carrier.algebra != ring:
        raise PhiZError("the carrier belongs to another ring")
    if len(ring.gens) != len(named_cycles):
        raise PhiZError("one named cycle per ring generator (the transport)")
    duals = solve_dual_cocycles(fixture, named_cycles)
    phi = carrier.phi_m()
    one_chain = [0] * len(fixture.edges)
    for position, mono in enumerate(ring.basis):
        coefficient = phi.coefficients[position]
        if not coefficient:
            continue
        if sum(mono) == 1:
            dual = duals[mono.index(1)]
            for e in range(len(fixture.edges)):
                one_chain[e] += coefficient * dual[e]
    top = _top_representative(fixture)
    zero_values = [0] * len(fixture.triangles)
    for position, mono in enumerate(ring.basis):
        coefficient = phi.coefficients[position]
        if not coefficient:
            continue
        if sum(mono) == 2:
            for t in range(len(fixture.triangles)):
                zero_values[t] += coefficient * top[t]
    zero_chain = cap_z_2(zero_values, fixture)
    coboundary_rows = d2_z(fixture)
    if any(sum(row[e] * one_chain[e] for e in range(len(one_chain))) for row in coboundary_rows):
        raise PhiZError("the transported cochain failed its cocycle screen")
    d1 = d1_z(fixture)
    one_chain = cap_z_1(one_chain, fixture)
    if any(_boundary(d1, one_chain)):
        raise PhiZError("the transported 1-chain failed its cycle screen")
    pairings = tuple(
        sum(dual[e] * one_chain[e] for e in range(len(one_chain))) for dual in duals
    )
    reading = PDReadingZ(
        carrier_name=carrier.name,
        phi_payload=ring.payload(phi),
        one_chain=tuple(one_chain),
        zero_chain=tuple(zero_chain),
        pairings=pairings,
        total_zero_weight=sum(zero_chain),
    )
    return reading


def pd_reading_z(ring, carrier, fixture, named_cycles) -> PDReadingZ:
    """Measure the integral geometric reading of one Z carrier (with
    full replay: the measurement runs twice and must agree)."""
    reading = _pd_reading_measure(ring, carrier, fixture, named_cycles)
    if not reading.verifies(ring, carrier, fixture, named_cycles):
        raise PhiZError("the integral PD reading failed replay")
    return reading


# ---------------------------------------------------------------------------
# The table: every certificate in one deterministic pass
# ---------------------------------------------------------------------------

def phi_z_table() -> dict[str, object]:
    """Every certificate of this module, in one deterministic pass."""
    from apoly import algebra_comparison as ac
    from apoly import gauge_intersection as gl

    note = orientation_menu()
    rings = {
        "point": point_ring_z(),
        "torus": torus_ring_z(),
        "s2": s2_ring_z(),
        "sigma2": sigma2_ring_z(),
    }
    permutation_rows = {
        key: permutation_law_row(rings[key]) for key in ("torus", "s2", "sigma2")
    }
    carriers = frozen_carriers(rings["torus"])
    boxes = {
        (key, move): classify_z_defects(rings[key], move)
        for key in ("torus", "s2", "sigma2")
        for move in ("1-3", "2-2")
    }
    multilinearity = {
        (key, move): multilinearity_screens(rings[key], move)
        for key in ("torus", "s2", "sigma2")
        for move in ("1-3", "2-2")
    }
    duality = {
        "torus": integral_duality(
            hl.torus_grid(3),
            [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))],
        ),
        "sigma2": integral_duality(
            ac.genus_two_surface(3)[0], list(gl.sigma2_named_cycles())
        ),
    }
    certification = sigma2_ring_certification(rings["sigma2"], duality["sigma2"])
    readings = {
        name: pd_reading_z(
            rings["torus"], carrier, hl.torus_grid(3),
            [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))],
        )
        for name, carrier in carriers.items()
    }
    return {
        "note": note,
        "rings": rings,
        "permutation_rows": permutation_rows,
        "carriers": carriers,
        "boxes": boxes,
        "multilinearity": multilinearity,
        "duality": duality,
        "sigma2_certification": certification,
        "readings": readings,
    }
