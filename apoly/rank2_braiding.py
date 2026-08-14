"""Exact fixed-rule rank-two braided, spherical, and ribbon data.

This module classifies braidings and ribbon structures only for the three
fusion-category inputs fixed in Work 56:

* the two normalized pointed ``Z/2`` associators;
* the Fibonacci associator; and
* its Yang--Lee Galois conjugate.

The nonpointed coefficient field is the exact degree-16 normal field

``L = QQ(zeta_5, b_F, b_Y)``

with ``b_F^2=zeta_5+zeta_5^-1`` and
``b_Y^2=zeta_5^2+zeta_5^-2``.  The selected complex embedding has
``b_F>0`` and ``Im(b_Y)>0``.  In particular, no floating-point equality is
used after this embedding has selected the roots.  The Yang--Lee spherical
square root is ``q_Y=1/b_Y=-i/sqrt(phi)``; this labelwise choice is
load-bearing for tetrahedral symmetry.

Gauge equivalence is normalized multiplicity-free vertex-basis gauge.  The
pointed gauge group acts trivially.  For ``X^2=1+X``, the full gauge torus is
``G_m^2`` and its effective coordinate is ``s=u_0/u_1^2``.  It acts on the
two off-diagonal entries by ``(b,c)->(s*b,s^-1*c)`` and fixes every
self-braiding ``R`` symbol.  Thus the symmetric slice has two representatives
``b`` and ``-b`` in one orbit; they are never counted as two categories.

SageMath supplies exact algebraic-number and matrix arithmetic.  This module
does not classify arbitrary based rings ``X^2=1+nX`` and deliberately stops
at ``modular-candidate`` until Work 57 computes the modular data.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import itertools
from typing import Iterable, Sequence

from sage.all import (
    QQ,
    QQbar,
    PolynomialRing,
    matrix,
    number_field_elements_from_algebraics,
)

from apoly.ideal_tv import (
    ALL_COLORINGS,
    ORBIT_OF,
    point_families,
)
from apoly.sixj import geometric_tetrahedral_edge_group

__all__ = [
    "Rank2ExactField",
    "AssociatorDatum",
    "PivotalDatum",
    "BraidingDatum",
    "RibbonOrbit",
    "GaugeModel",
    "RawWork42Map",
    "Work42Compatibility",
    "TransformationCertificate",
    "rank2_exact_field",
    "fixed_associators",
    "associator_by_key",
    "pivotal_structures",
    "braidings",
    "ribbon_orbits",
    "gauge_model",
    "gauge_transform_f111",
    "hexagon_residuals",
    "hexagon_solution_complete",
    "balancing_residuals",
    "monodromy_eigenvalues",
    "spherical_tetrahedral_residuals",
    "spherical_weighted_two_three_residuals",
    "spherical_bubble_residuals",
    "spherical_one_four_residuals",
    "reverse_associator_residuals",
    "reverse_ribbon_orbit",
    "complex_mirror_ribbon_orbit",
    "galois_ribbon_orbit",
    "raw_work42_map",
    "work42_compatibility_panel",
    "validate_ribbon_orbit",
]


LABELS = (0, 1)


def _exact_int(value: object, *, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an exact Python integer")
    return value


def _label(value: object) -> int:
    value = _exact_int(value, name="label")
    if value not in LABELS:
        raise ValueError("rank-two labels must be 0 or 1")
    return value


@dataclass(frozen=True)
class Rank2ExactField:
    """The declared exact common field and its two named automorphisms."""

    field: object
    embedding: object
    zeta5: object
    b_fibonacci: object
    b_yang_lee: object
    imaginary_unit: object
    galois_sigma: object
    complex_conjugation: object

    @property
    def degree(self) -> int:
        return int(self.field.degree())


@lru_cache(maxsize=1)
def rank2_exact_field() -> Rank2ExactField:
    """Build ``QQ(zeta_5,b_F,b_Y)`` with deterministic embedded roots.

    ``QQbar`` is used only to select the named complex embedding.  The
    returned coefficients live in the generated number field, where equality
    and every subsequent calculation are exact.
    """

    zeta_bar = QQbar.zeta(5)
    a_f_bar = zeta_bar + zeta_bar**-1
    a_y_bar = zeta_bar**2 + zeta_bar**-2
    b_f_bar = a_f_bar.sqrt()  # positive real root in this embedding
    b_y_bar = a_y_bar.sqrt()  # positive imaginary root in this embedding
    field, values, embedding = number_field_elements_from_algebraics(
        [zeta_bar, b_f_bar, b_y_bar], minimal=True
    )
    zeta, b_f, b_y = values
    automorphisms = tuple(field.automorphisms())

    sigma = tuple(
        action for action in automorphisms
        if action(zeta) == zeta**2
        and action(b_f) == b_y
        and action(b_y) == b_f
    )
    conjugation = tuple(
        action for action in automorphisms
        if action(zeta) == zeta**-1
        and action(b_f) == b_f
        and action(b_y) == -b_y
    )
    if len(sigma) != 1 or len(conjugation) != 1:
        raise ArithmeticError("the named exact field automorphisms were not unique")
    embedded_b_f = embedding(b_f)
    embedded_b_y = embedding(b_y)
    if not (
        embedded_b_f.imag() == 0
        and embedded_b_f.real() > 0
        and embedded_b_y.real() == 0
        and embedded_b_y.imag() > 0
    ):
        raise ArithmeticError("the generated field did not retain the selected roots")
    imaginary_unit = b_f * b_y
    if imaginary_unit**2 != -1:
        raise ArithmeticError("the selected F-symbol roots do not generate i")
    return Rank2ExactField(
        field=field,
        embedding=embedding,
        zeta5=zeta,
        b_fibonacci=b_f,
        b_yang_lee=b_y,
        imaginary_unit=imaginary_unit,
        galois_sigma=sigma[0],
        complex_conjugation=conjugation[0],
    )


@dataclass(frozen=True)
class AssociatorDatum:
    """One fixed normalized multiplicity-free rank-two associator."""

    key: str
    display_name: str
    rule: str
    pointed_lambda: int | None
    galois_exponent: int | None
    a: object
    b: object

    def __post_init__(self) -> None:
        if self.rule not in {"pointed_z2", "one_plus_x"}:
            raise ValueError("unknown fixed rank-two fusion rule")
        if self.rule == "pointed_z2":
            if self.pointed_lambda not in (-1, 1):
                raise ValueError("a pointed associator needs lambda=+1 or -1")
            if self.galois_exponent is not None:
                raise ValueError("pointed data has no Fibonacci Galois exponent")
        else:
            if self.pointed_lambda is not None:
                raise ValueError("nonpointed data has no pointed lambda")
            if self.galois_exponent not in (1, 2):
                raise ValueError("the retained nonpointed roots have exponent 1 or 2")
            if self.b == 0 or self.b**2 != self.a or self.a**2 + self.a - 1 != 0:
                raise ValueError("malformed nonpointed F-symbol root")

    def fusion(self, left: object, right: object) -> tuple[int, ...]:
        left, right = _label(left), _label(right)
        if left == 0:
            return (right,)
        if right == 0:
            return (left,)
        return (0,) if self.rule == "pointed_z2" else (0, 1)

    def admissible_channels(
        self, a: object, b: object, c: object, d: object
    ) -> tuple[tuple[int, ...], tuple[int, ...]]:
        a, b, c, d = map(_label, (a, b, c, d))
        rows = tuple(e for e in self.fusion(a, b) if d in self.fusion(e, c))
        cols = tuple(f for f in self.fusion(b, c) if d in self.fusion(a, f))
        return rows, cols

    def raw_f_args(
        self,
        a: object,
        b: object,
        c: object,
        d: object,
        e: object,
        f: object,
    ) -> object:
        a, b, c, d, e, f = map(_label, (a, b, c, d, e, f))
        field = rank2_exact_field().field
        rows, cols = self.admissible_channels(a, b, c, d)
        if e not in rows or f not in cols:
            return field.zero()
        if 0 in (a, b, c):
            return field.one()
        if self.rule == "pointed_z2":
            return field(self.pointed_lambda)
        if d == 0:
            return field.one()
        return {
            (0, 0): self.a,
            (0, 1): self.b,
            (1, 0): self.b,
            (1, 1): -self.a,
        }[(e, f)]

    def raw_f(self, edges: Sequence[object]) -> object:
        if not isinstance(edges, (tuple, list)) or len(edges) != 6:
            raise ValueError("a tetrahedron needs exactly six edge labels")
        g01, g02, g03, g12, g13, g23 = map(_label, edges)
        return self.raw_f_args(g01, g12, g23, g03, g02, g13)

    def f_matrix(self, a: object, b: object, c: object, d: object):
        a, b, c, d = map(_label, (a, b, c, d))
        rows, cols = self.admissible_channels(a, b, c, d)
        field = rank2_exact_field().field
        return rows, cols, matrix(
            field,
            [[self.raw_f_args(a, b, c, d, e, f) for f in cols] for e in rows],
        )


@lru_cache(maxsize=1)
def fixed_associators() -> tuple[AssociatorDatum, ...]:
    exact = rank2_exact_field()
    field = exact.field
    return (
        AssociatorDatum(
            "z2_trivial", "pointed Z/2, lambda=+1", "pointed_z2", 1, None,
            field.zero(), field.zero(),
        ),
        AssociatorDatum(
            "z2_cocycle", "pointed Z/2, lambda=-1", "pointed_z2", -1, None,
            field.zero(), field.zero(),
        ),
        AssociatorDatum(
            "fibonacci", "Fibonacci", "one_plus_x", None, 1,
            exact.b_fibonacci**2, exact.b_fibonacci,
        ),
        AssociatorDatum(
            "yang_lee", "Yang--Lee", "one_plus_x", None, 2,
            exact.b_yang_lee**2, exact.b_yang_lee,
        ),
    )


def associator_by_key(key: object) -> AssociatorDatum:
    if not isinstance(key, str):
        raise TypeError("associator key must be a string")
    matches = tuple(item for item in fixed_associators() if item.key == key)
    if len(matches) != 1:
        raise ValueError(f"unknown fixed associator: {key!r}")
    return matches[0]


@dataclass(frozen=True)
class PivotalDatum:
    """One pivotal structure, including its spherical dimensions and roots."""

    associator_key: str
    sign: int
    dimensions: tuple[object, object]
    dimension_roots: tuple[object, object]

    def __post_init__(self) -> None:
        if not isinstance(self.associator_key, str):
            raise TypeError("a pivotal datum needs a string associator key")
        associator = associator_by_key(self.associator_key)
        sign = _exact_int(self.sign, name="pivotal sign")
        if type(self.dimensions) is not tuple or len(self.dimensions) != 2:
            raise TypeError("pivotal dimensions must be an immutable rank-two tuple")
        if type(self.dimension_roots) is not tuple or len(self.dimension_roots) != 2:
            raise TypeError("dimension roots must be an immutable rank-two tuple")
        field = rank2_exact_field().field

        def coerce_exact(values: tuple[object, object], name: str) -> tuple:
            if any(isinstance(value, (bool, float, complex)) for value in values):
                raise TypeError(f"{name} must lie in the declared exact field")
            try:
                return tuple(field(value) for value in values)
            except (TypeError, ValueError) as exc:
                raise TypeError(f"{name} must lie in the declared exact field") from exc

        dimensions = coerce_exact(self.dimensions, "pivotal dimensions")
        roots = coerce_exact(self.dimension_roots, "dimension roots")
        exact = rank2_exact_field()
        if associator.rule == "pointed_z2":
            if sign not in (-1, 1):
                raise ValueError("a pointed pivotal sign must be +1 or -1")
            expected_dimensions = (field.one(), field(sign))
            expected_roots = (
                field.one(), field.one() if sign == 1 else exact.imaginary_unit
            )
        else:
            if sign != 1:
                raise ValueError("the retained nonpointed pivotal sign is uniquely +1")
            expected_dimensions = (field.one(), 1 / associator.a)
            expected_roots = (field.one(), 1 / associator.b)
        if dimensions != expected_dimensions or roots != expected_roots:
            raise ValueError("pivotal dimensions or roots violate the fixed convention")
        if any(root**2 != dimension for root, dimension in zip(roots, dimensions)):
            raise ValueError("dimension roots do not square to the pivotal dimensions")
        object.__setattr__(self, "sign", sign)
        object.__setattr__(self, "dimensions", dimensions)
        object.__setattr__(self, "dimension_roots", roots)

    @property
    def key(self) -> str:
        return f"{self.associator_key}.p{self.sign:+d}"


@lru_cache(maxsize=None)
def pivotal_structures(associator_key: str) -> tuple[PivotalDatum, ...]:
    datum = associator_by_key(associator_key)
    exact = rank2_exact_field()
    field = exact.field
    if datum.rule == "pointed_z2":
        return (
            PivotalDatum(datum.key, 1, (field.one(), field.one()),
                         (field.one(), field.one())),
            PivotalDatum(datum.key, -1, (field.one(), -field.one()),
                         (field.one(), exact.imaginary_unit)),
        )
    dimension = 1 / datum.a
    # The Galois-compatible square root is q_X=1/b.  For Yang--Lee this is
    # -i/sqrt(phi), not the opposite principal-product convention.
    root = 1 / datum.b
    return (PivotalDatum(
        datum.key, 1, (field.one(), dimension), (field.one(), root)
    ),)


def _pivotal_by_sign(associator_key: str, sign: object) -> PivotalDatum:
    sign = _exact_int(sign, name="pivotal sign")
    matches = tuple(p for p in pivotal_structures(associator_key) if p.sign == sign)
    if len(matches) != 1:
        raise ValueError("that pivotal structure is not available for this associator")
    return matches[0]


@dataclass(frozen=True)
class BraidingDatum:
    """A normalized self-braiding solution for one fixed associator."""

    associator_key: str
    chirality: int
    r_values: tuple[tuple[int, object], ...]

    def __post_init__(self) -> None:
        _exact_int(self.chirality, name="chirality")
        if self.chirality not in (-1, 1):
            raise ValueError("chirality must be +1 or -1")
        associator = associator_by_key(self.associator_key)
        if not isinstance(self.r_values, tuple):
            raise TypeError("R values must be an immutable tuple")
        if any(not isinstance(item, tuple) or len(item) != 2
               for item in self.r_values):
            raise TypeError("each R entry must be a (channel,value) tuple")
        if any(_exact_int(channel, name="R channel") not in LABELS
               for channel, _ in self.r_values):
            raise ValueError("R channels must be rank-two labels")
        if len({channel for channel, _ in self.r_values}) != len(self.r_values):
            raise ValueError("R channels must be unique")
        expected_channels = set(associator.fusion(1, 1))
        if {channel for channel, _ in self.r_values} != expected_channels:
            raise ValueError("R entries must cover every 1 tensor 1 channel exactly")
        field = rank2_exact_field().field
        coerced = []
        for channel, value in self.r_values:
            if isinstance(value, (bool, float, complex)):
                raise TypeError("R symbols must be exact field elements")
            try:
                value = field(value)
            except (TypeError, ValueError) as exc:
                raise TypeError("R symbols must lie in the declared exact field") from exc
            coerced.append((channel, value))
        object.__setattr__(self, "r_values", tuple(coerced))
        if any(value == 0 for _, value in self.r_values):
            raise ValueError("R symbols must be invertible")

    @property
    def key(self) -> str:
        return f"{self.associator_key}.chi{self.chirality:+d}"

    def self_r(self, channel: object) -> object:
        channel = _label(channel)
        table = dict(self.r_values)
        if channel not in table:
            raise ValueError("channel is not present in 1 tensor 1")
        return table[channel]

    def r(self, associator: AssociatorDatum, a: object, b: object, c: object) -> object:
        a, b, c = map(_label, (a, b, c))
        if associator.key != self.associator_key:
            raise ValueError("braiding and associator keys do not agree")
        if c not in associator.fusion(a, b):
            raise ValueError("R symbol requested on an inadmissible fusion channel")
        if a == 0 or b == 0:
            return rank2_exact_field().field.one()
        return self.self_r(c)


@lru_cache(maxsize=None)
def braidings(associator_key: str) -> tuple[BraidingDatum, ...]:
    datum = associator_by_key(associator_key)
    exact = rank2_exact_field()
    if datum.rule == "pointed_z2":
        positive = exact.field.one() if datum.pointed_lambda == 1 else exact.imaginary_unit
        return (
            BraidingDatum(datum.key, 1, ((0, positive),)),
            BraidingDatum(datum.key, -1, ((0, -positive),)),
        )
    exponent = datum.galois_exponent
    return tuple(
        BraidingDatum(
            datum.key,
            chirality,
            (
                (0, exact.zeta5 ** (2 * exponent * chirality)),
                (1, -(exact.zeta5 ** (exponent * chirality))),
            ),
        )
        for chirality in (1, -1)
    )


@dataclass(frozen=True)
class RibbonOrbit:
    """One gauge-equivalence class with compatible pivotal and twist data."""

    associator_key: str
    chirality: int
    pivotal_sign: int
    twists: tuple[object, object]
    disposition: str

    def __post_init__(self) -> None:
        if not isinstance(self.associator_key, str):
            raise TypeError("a ribbon orbit needs a string associator key")
        associator = associator_by_key(self.associator_key)
        chirality = _exact_int(self.chirality, name="chirality")
        pivotal_sign = _exact_int(self.pivotal_sign, name="pivotal sign")
        if chirality not in (-1, 1):
            raise ValueError("chirality must be +1 or -1")
        _pivotal_by_sign(associator.key, pivotal_sign)
        if type(self.twists) is not tuple or len(self.twists) != 2:
            raise TypeError("twists must be an immutable rank-two tuple")
        if any(isinstance(value, (bool, float, complex)) for value in self.twists):
            raise TypeError("twists must lie in the declared exact field")
        field = rank2_exact_field().field
        try:
            twists = tuple(field(value) for value in self.twists)
        except (TypeError, ValueError) as exc:
            raise TypeError("twists must lie in the declared exact field") from exc
        braid = tuple(
            item for item in braidings(associator.key)
            if item.chirality == chirality
        )[0]
        if associator.rule == "pointed_z2":
            expected_twist = pivotal_sign * braid.self_r(0)
            expected_disposition = (
                "degenerate" if associator.pointed_lambda == 1
                else "modular-candidate"
            )
        else:
            expected_twist = braid.self_r(1) ** -2
            expected_disposition = "modular-candidate"
        if twists != (field.one(), expected_twist):
            raise ValueError("twists violate the fixed pivotal/braiding convention")
        if self.disposition != expected_disposition:
            raise ValueError("ribbon disposition is inconsistent with monodromy")
        object.__setattr__(self, "chirality", chirality)
        object.__setattr__(self, "pivotal_sign", pivotal_sign)
        object.__setattr__(self, "twists", twists)

    @property
    def key(self) -> str:
        return (
            f"{self.associator_key}.chi{self.chirality:+d}."
            f"p{self.pivotal_sign:+d}"
        )


@lru_cache(maxsize=1)
def ribbon_orbits() -> tuple[RibbonOrbit, ...]:
    field = rank2_exact_field().field
    out: list[RibbonOrbit] = []
    for associator in fixed_associators():
        for braid in braidings(associator.key):
            if associator.rule == "pointed_z2":
                r = braid.self_r(0)
                for pivotal in pivotal_structures(associator.key):
                    twist = pivotal.sign * r
                    disposition = (
                        "degenerate" if associator.pointed_lambda == 1
                        else "modular-candidate"
                    )
                    out.append(RibbonOrbit(
                        associator.key, braid.chirality, pivotal.sign,
                        (field.one(), twist), disposition,
                    ))
            else:
                twist = braid.self_r(1) ** -2
                out.append(RibbonOrbit(
                    associator.key, braid.chirality, 1,
                    (field.one(), twist), "modular-candidate",
                ))
    return tuple(out)


def _ribbon_by_coordinates(
    associator_key: str, chirality: object, pivotal_sign: object
) -> RibbonOrbit:
    chirality = _exact_int(chirality, name="chirality")
    pivotal_sign = _exact_int(pivotal_sign, name="pivotal sign")
    matches = tuple(
        item for item in ribbon_orbits()
        if item.associator_key == associator_key
        and item.chirality == chirality
        and item.pivotal_sign == pivotal_sign
    )
    if len(matches) != 1:
        raise ValueError("unknown retained ribbon orbit")
    return matches[0]


@dataclass(frozen=True)
class GaugeModel:
    associator_key: str
    full_group: str
    effective_group: str
    stabilizer: str
    effective_stabilizer: str
    symmetric_slice_intersections: int
    r_is_gauge_invariant: bool


@lru_cache(maxsize=None)
def gauge_model(associator_key: str) -> GaugeModel:
    datum = associator_by_key(associator_key)
    if datum.rule == "pointed_z2":
        return GaugeModel(
            datum.key, "G_m", "trivial", "G_m", "trivial", 1, True
        )
    return GaugeModel(
        datum.key,
        "G_m^2 with coordinates (u_0,u_1)",
        "G_m with s=u_0/u_1^2",
        "{(u_1^2,u_1)} isomorphic to G_m",
        "trivial",
        2,
        True,
    )


def _nonzero_field_value(value: object, *, name: str) -> object:
    field = rank2_exact_field().field
    if isinstance(value, (bool, float, complex)):
        raise TypeError(f"{name} must be exact, not Boolean or floating-point")
    try:
        coerced = field(value)
    except (TypeError, ValueError) as exc:
        raise TypeError(f"{name} must lie in the declared exact field") from exc
    if coerced == 0:
        raise ZeroDivisionError(f"{name} must be nonzero")
    return coerced


def gauge_transform_f111(
    associator_key: str, u_zero_channel: object, u_one_channel: object | None = None
):
    """Return the nontrivial ``F`` block after normalized vertex gauge.

    The declared coordinate convention sends the upper-right entry by
    ``s=u_0/u_1^2`` and the lower-left entry by ``s^-1``.  Stating that order
    explicitly prevents comparison with an inverse-basis gauge convention
    from looking like a different orbit calculation.
    """

    datum = associator_by_key(associator_key)
    field = rank2_exact_field().field
    u_zero = _nonzero_field_value(u_zero_channel, name="u_0")
    if datum.rule == "pointed_z2":
        if u_one_channel is not None:
            raise ValueError("pointed Z/2 has no 1 tensor 1 -> 1 vertex scalar")
        return matrix(field, [[field(datum.pointed_lambda)]])
    if u_one_channel is None:
        raise ValueError("nonpointed gauge needs both u_0 and u_1")
    u_one = _nonzero_field_value(u_one_channel, name="u_1")
    scale = u_zero / u_one**2
    return matrix(field, [
        [datum.a, scale * datum.b],
        [datum.b / scale, -datum.a],
    ])


@dataclass(frozen=True)
class HexagonResidual:
    orientation: str
    indices: tuple[int, int, int, int, int, int]
    value: object


def hexagon_residuals(
    associator: AssociatorDatum, braid: BraidingDatum, orientation: str
) -> tuple[HexagonResidual, ...]:
    """Enumerate one complete multiplicity-free hexagon family.

    ``orientation='positive'`` is the right-handed family.  The negative
    family replaces every braid by the appropriate inverse.  Unit cases are
    included, giving 8 residuals for pointed data and 15 for nonpointed data.
    """

    if not isinstance(associator, AssociatorDatum):
        raise TypeError("associator must be an AssociatorDatum")
    if not isinstance(braid, BraidingDatum):
        raise TypeError("braid must be a BraidingDatum")
    if braid.associator_key != associator.key:
        raise ValueError("braiding and associator keys do not agree")
    if orientation not in {"positive", "negative"}:
        raise ValueError("orientation must be 'positive' or 'negative'")
    field = rank2_exact_field().field
    out: list[HexagonResidual] = []
    for a, b, c, d in itertools.product(LABELS, repeat=4):
        e_channels = tuple(
            e for e in associator.fusion(a, c) if d in associator.fusion(e, b)
        )
        g_channels = tuple(
            g for g in associator.fusion(c, b) if d in associator.fusion(a, g)
        )
        f_channels = tuple(
            f for f in associator.fusion(a, b) if d in associator.fusion(f, c)
        )
        for e, g in itertools.product(e_channels, g_channels):
            if orientation == "positive":
                left = (
                    braid.r(associator, a, c, e)
                    * associator.raw_f_args(a, c, b, d, e, g)
                    * braid.r(associator, b, c, g)
                )
                right = sum((
                    associator.raw_f_args(c, a, b, d, e, f)
                    * braid.r(associator, f, c, d)
                    * associator.raw_f_args(a, b, c, d, f, g)
                    for f in f_channels
                ), field.zero())
            else:
                left = (
                    braid.r(associator, c, a, e) ** -1
                    * associator.raw_f_args(a, c, b, d, e, g)
                    * braid.r(associator, c, b, g) ** -1
                )
                right = sum((
                    associator.raw_f_args(c, a, b, d, e, f)
                    * braid.r(associator, c, f, d) ** -1
                    * associator.raw_f_args(a, b, c, d, f, g)
                    for f in f_channels
                ), field.zero())
            out.append(HexagonResidual(
                orientation, (a, b, c, d, e, g), left - right
            ))
    return tuple(out)


def hexagon_solution_complete(associator_key: str) -> bool:
    """Certify that the displayed two solutions exhaust the fixed hexagons."""

    datum = associator_by_key(associator_key)
    candidates = braidings(datum.key)
    field = rank2_exact_field().field
    polynomial_ring = PolynomialRing(field, "r")
    r = polynomial_ring.gen()
    if datum.rule == "pointed_z2":
        polynomial = r**2 - datum.pointed_lambda
        expected = {braid.self_r(0) for braid in candidates}
        roots = {root for root, multiplicity in polynomial.roots(field)
                 for _ in range(multiplicity)}
    else:
        # The nontrivial positive hexagon block gives
        # r_1^2+a*r_1+1=0 and r_0=a(1-r_1)/r_1.  Its first diagonal
        # equation r_0^2=a+r_1 is checked as an independent consequence.
        polynomial = r**2 + datum.a * r + 1
        expected = {braid.self_r(1) for braid in candidates}
        roots = {root for root, multiplicity in polynomial.roots(field)
                 for _ in range(multiplicity)}
        for braid in candidates:
            r_one = braid.self_r(1)
            r_zero = braid.self_r(0)
            if r_zero != datum.a * (1 - r_one) / r_one:
                return False
            if r_zero**2 != datum.a + r_one:
                return False
    if roots != expected or len(expected) != 2:
        return False
    return all(
        residual.value == 0
        for braid in candidates
        for orientation in ("positive", "negative")
        for residual in hexagon_residuals(datum, braid, orientation)
    )


@dataclass(frozen=True)
class BalancingResidual:
    channel: tuple[int, int, int]
    value: object


def balancing_residuals(orbit: RibbonOrbit) -> tuple[BalancingResidual, ...]:
    validate_ribbon_orbit(orbit)
    associator = associator_by_key(orbit.associator_key)
    braid = tuple(
        item for item in braidings(associator.key)
        if item.chirality == orbit.chirality
    )[0]
    out = []
    for a, b in itertools.product(LABELS, repeat=2):
        for c in associator.fusion(a, b):
            value = (
                orbit.twists[c]
                - braid.r(associator, a, b, c)
                * braid.r(associator, b, a, c)
                * orbit.twists[a] * orbit.twists[b]
            )
            out.append(BalancingResidual((a, b, c), value))
    return tuple(out)


def monodromy_eigenvalues(orbit: RibbonOrbit) -> tuple[object, ...]:
    validate_ribbon_orbit(orbit)
    associator = associator_by_key(orbit.associator_key)
    braid = tuple(
        item for item in braidings(associator.key)
        if item.chirality == orbit.chirality
    )[0]
    return tuple(
        braid.r(associator, 1, 1, channel)
        * braid.r(associator, 1, 1, channel)
        for channel in associator.fusion(1, 1)
    )


def validate_ribbon_orbit(orbit: object) -> bool:
    if not isinstance(orbit, RibbonOrbit):
        raise TypeError("orbit must be a RibbonOrbit")
    canonical = _ribbon_by_coordinates(
        orbit.associator_key, orbit.chirality, orbit.pivotal_sign
    )
    if orbit != canonical:
        raise ValueError("forged or inconsistent ribbon-orbit data")
    if orbit.twists[0] != 1 or any(value == 0 for value in orbit.twists):
        raise ValueError("twists must be normalized and invertible")
    if any(residual.value != 0 for residual in balancing_residuals_unchecked(orbit)):
        raise ValueError("ribbon orbit fails balancing")
    return True


def balancing_residuals_unchecked(orbit: RibbonOrbit) -> tuple[BalancingResidual, ...]:
    """Internal balancing evaluator without the public certificate recursion."""

    associator = associator_by_key(orbit.associator_key)
    braid = tuple(
        item for item in braidings(associator.key)
        if item.chirality == orbit.chirality
    )[0]
    out = []
    for a, b in itertools.product(LABELS, repeat=2):
        for c in associator.fusion(a, b):
            out.append(BalancingResidual(
                (a, b, c),
                orbit.twists[c]
                - braid.r(associator, a, b, c)
                * braid.r(associator, b, a, c)
                * orbit.twists[a] * orbit.twists[b],
            ))
    return tuple(out)


def _tet(
    associator: AssociatorDatum, pivotal: PivotalDatum, edges: Sequence[object]
) -> object:
    if pivotal.associator_key != associator.key:
        raise ValueError("pivotal and associator keys do not agree")
    if not isinstance(edges, (tuple, list)) or len(edges) != 6:
        raise ValueError("a tetrahedron needs exactly six edge labels")
    labels = tuple(map(_label, edges))
    _, e, _, _, f, _ = labels
    return associator.raw_f(labels) / (
        pivotal.dimension_roots[e] * pivotal.dimension_roots[f]
    )


def spherical_tetrahedral_residuals(
    associator: AssociatorDatum, pivotal: PivotalDatum
) -> tuple[object, ...]:
    group = geometric_tetrahedral_edge_group()
    return tuple(
        _tet(associator, pivotal, edges)
        - _tet(associator, pivotal, tuple(edges[permutation[j]] for j in range(6)))
        for edges in ALL_COLORINGS
        for permutation in group
    )


_BIPYRAMID_BOUNDARY_EDGES = tuple(
    frozenset((i, j))
    for i in range(5) for j in range(i + 1, 5)
    if {i, j} != {3, 4}
)
_TETRAHEDRON_BOUNDARY_EDGES = tuple(
    frozenset((i, j)) for i in range(4) for j in range(i + 1, 4)
)


def _tetrahedron_edges(
    tetrahedron: Iterable[int], labels: dict[frozenset[int], int]
) -> tuple[int, ...]:
    vertices = sorted(tetrahedron)
    return tuple(
        labels[frozenset((vertices[i], vertices[j]))]
        for i in range(4) for j in range(i + 1, 4)
    )


def spherical_weighted_two_three_residuals(
    associator: AssociatorDatum, pivotal: PivotalDatum
) -> tuple[object, ...]:
    field = rank2_exact_field().field
    out = []
    for boundary in itertools.product(LABELS, repeat=9):
        labels = dict(zip(_BIPYRAMID_BOUNDARY_EDGES, boundary))
        left = _tet(associator, pivotal, _tetrahedron_edges((0, 1, 2, 3), labels))
        left *= _tet(associator, pivotal, _tetrahedron_edges((0, 1, 2, 4), labels))
        right = field.zero()
        for internal in LABELS:
            extended = dict(labels)
            extended[frozenset((3, 4))] = internal
            term = pivotal.dimensions[internal]
            for tetrahedron in ((0, 1, 3, 4), (1, 2, 3, 4), (0, 2, 3, 4)):
                term *= _tet(
                    associator, pivotal, _tetrahedron_edges(tetrahedron, extended)
                )
            right += term
        out.append(left - right)
    return tuple(out)


def spherical_bubble_residuals(
    associator: AssociatorDatum, pivotal: PivotalDatum
) -> tuple[object, ...]:
    field = rank2_exact_field().field
    out = []
    for a, b, c, d in itertools.product(LABELS, repeat=4):
        rows, cols = associator.admissible_channels(a, b, c, d)
        for e, e_prime in itertools.product(rows, repeat=2):
            left = field.zero()
            for f in cols:
                left += (
                    pivotal.dimensions[f]
                    * _tet(associator, pivotal, (a, e, d, b, f, c))
                    * _tet(associator, pivotal, (a, e_prime, d, b, f, c))
                )
            right = 1 / pivotal.dimensions[e] if e == e_prime else field.zero()
            out.append(left - right)
    return tuple(out)


def spherical_one_four_residuals(
    associator: AssociatorDatum, pivotal: PivotalDatum
) -> tuple[object, ...]:
    field = rank2_exact_field().field
    total_dimension_squared = sum(
        (value**2 for value in pivotal.dimensions), field.zero()
    )
    out = []
    for boundary in itertools.product(LABELS, repeat=6):
        labels = dict(zip(_TETRAHEDRON_BOUNDARY_EDGES, boundary))
        left = _tet(associator, pivotal, _tetrahedron_edges((0, 1, 2, 3), labels))
        right = field.zero()
        for internal in itertools.product(LABELS, repeat=4):
            extended = dict(labels)
            term = field.one()
            for vertex, label in enumerate(internal):
                extended[frozenset((vertex, 4))] = label
                term *= pivotal.dimensions[label]
            for tetrahedron in (
                (0, 1, 2, 4), (0, 1, 3, 4),
                (0, 2, 3, 4), (1, 2, 3, 4),
            ):
                term *= _tet(
                    associator, pivotal, _tetrahedron_edges(tetrahedron, extended)
                )
            right += term
        out.append(left - right / total_dimension_squared)
    return tuple(out)


def _reverse_f_args(
    associator: AssociatorDatum,
    a: int,
    b: int,
    c: int,
    d: int,
    e: int,
    f: int,
) -> object:
    """Coordinate formula for ``alpha_rev=alpha_{c,b,a}^{-1}``."""

    rev_rows, rev_cols = associator.admissible_channels(a, b, c, d)
    field = rank2_exact_field().field
    if e not in rev_rows or f not in rev_cols:
        return field.zero()
    old_rows, old_cols, old_matrix = associator.f_matrix(c, b, a, d)
    inverse = old_matrix.inverse()
    # rev left channel e is an old right channel; rev right channel f is an
    # old left channel.  The inverse matrix is correspondingly indexed.
    return inverse[old_cols.index(e), old_rows.index(f)]


def reverse_associator_residuals(
    associator: AssociatorDatum,
) -> tuple[object, ...]:
    return tuple(
        _reverse_f_args(associator, a, b, c, d, e, f)
        - associator.raw_f_args(a, b, c, d, e, f)
        for a, b, c, d, e, f in itertools.product(LABELS, repeat=6)
    )


@dataclass(frozen=True)
class TransformationCertificate:
    operation: str
    source_key: str
    target_key: str
    f_gauge_ratio: object
    dimension_root_sign: int
    exact: bool


def reverse_ribbon_orbit(orbit: RibbonOrbit) -> TransformationCertificate:
    validate_ribbon_orbit(orbit)
    associator = associator_by_key(orbit.associator_key)
    braid = tuple(
        item for item in braidings(associator.key)
        if item.chirality == orbit.chirality
    )[0]
    targets = tuple(
        candidate for candidate in ribbon_orbits()
        if candidate.associator_key == orbit.associator_key
        and candidate.pivotal_sign == orbit.pivotal_sign
        and all(
            tuple(b for b in braidings(associator.key)
                  if b.chirality == candidate.chirality)[0].r(
                      associator, a, b, c
                  ) == braid.r(associator, b, a, c) ** -1
            for a, b in itertools.product(LABELS, repeat=2)
            for c in associator.fusion(a, b)
        )
        and candidate.twists == tuple(value**-1 for value in orbit.twists)
    )
    exact = (
        len(targets) == 1
        and all(value == 0 for value in reverse_associator_residuals(associator))
    )
    return TransformationCertificate(
        "categorical-reverse", orbit.key,
        targets[0].key if len(targets) == 1 else "unmatched",
        rank2_exact_field().field.one(), 1, exact,
    )


def complex_mirror_ribbon_orbit(orbit: RibbonOrbit) -> TransformationCertificate:
    """Conjugate every coefficient and return the normalized reverse orbit.

    For Yang--Lee, conjugation sends ``(b,q)->(-b,-q)``.  Returning to the
    selected symmetric spherical convention uses effective gauge ``s=-1``
    and the matching dimension-root branch sign ``-1``.  This is why the
    operation is not represented merely by ``R -> R^-1``.
    """

    validate_ribbon_orbit(orbit)
    exact = rank2_exact_field()
    conjugate = exact.complex_conjugation
    associator = associator_by_key(orbit.associator_key)
    reverse = reverse_ribbon_orbit(orbit)
    target = tuple(item for item in ribbon_orbits() if item.key == reverse.target_key)
    if len(target) != 1:
        return TransformationCertificate(
            "complex-mirror", orbit.key, "unmatched", exact.field.zero(), 0, False
        )
    target = target[0]
    target_associator = associator_by_key(target.associator_key)
    target_pivotal = _pivotal_by_sign(target.associator_key, target.pivotal_sign)
    source_pivotal = _pivotal_by_sign(orbit.associator_key, orbit.pivotal_sign)

    if associator.rule == "one_plus_x":
        ratio = target_associator.b / conjugate(associator.b)
        if ratio not in (-1, 1):
            return TransformationCertificate(
                "complex-mirror", orbit.key, target.key, ratio, 0, False
            )
    else:
        ratio = exact.field.one()
    root_image = conjugate(source_pivotal.dimension_roots[1])
    root_sign = 1 if root_image == target_pivotal.dimension_roots[1] else -1
    root_ok = root_image * root_sign == target_pivotal.dimension_roots[1]

    source_braid = tuple(
        item for item in braidings(associator.key)
        if item.chirality == orbit.chirality
    )[0]
    target_braid = tuple(
        item for item in braidings(target.associator_key)
        if item.chirality == target.chirality
    )[0]
    coefficients_ok = (
        conjugate(associator.a) == target_associator.a
        and all(
            conjugate(source_braid.r(associator, a, b, c))
            == target_braid.r(target_associator, a, b, c)
            for a, b in itertools.product(LABELS, repeat=2)
            for c in associator.fusion(a, b)
        )
        and tuple(conjugate(value) for value in orbit.twists) == target.twists
        and tuple(conjugate(value) for value in source_pivotal.dimensions)
        == target_pivotal.dimensions
    )
    f_ok = (
        associator.rule == "pointed_z2"
        or (
            ratio * conjugate(associator.b) == target_associator.b
            and conjugate(associator.b) / ratio == target_associator.b
        )
    )
    return TransformationCertificate(
        "complex-mirror", orbit.key, target.key, ratio, root_sign,
        reverse.exact and root_ok and coefficients_ok and f_ok,
    )


def galois_ribbon_orbit(orbit: RibbonOrbit) -> TransformationCertificate:
    """Apply ``sigma(zeta)=zeta^2, sigma(b_F)=b_Y, sigma(b_Y)=b_F``."""

    validate_ribbon_orbit(orbit)
    source_associator = associator_by_key(orbit.associator_key)
    if source_associator.rule != "one_plus_x":
        raise ValueError("the named Fibonacci--Yang--Lee Galois map is nonpointed")
    exact = rank2_exact_field()
    sigma = exact.galois_sigma
    source_pivotal = _pivotal_by_sign(orbit.associator_key, orbit.pivotal_sign)
    source_braid = tuple(
        item for item in braidings(orbit.associator_key)
        if item.chirality == orbit.chirality
    )[0]
    candidates = []
    for target in ribbon_orbits():
        if associator_by_key(target.associator_key).rule != "one_plus_x":
            continue
        target_associator = associator_by_key(target.associator_key)
        target_pivotal = _pivotal_by_sign(target.associator_key, target.pivotal_sign)
        target_braid = tuple(
            item for item in braidings(target.associator_key)
            if item.chirality == target.chirality
        )[0]
        if (
            sigma(source_associator.a) == target_associator.a
            and sigma(source_associator.b) == target_associator.b
            and tuple(sigma(value) for value in source_pivotal.dimensions)
            == target_pivotal.dimensions
            and tuple(sigma(value) for value in source_pivotal.dimension_roots)
            == target_pivotal.dimension_roots
            and all(
                sigma(source_braid.r(source_associator, a, b, c))
                == target_braid.r(target_associator, a, b, c)
                for a, b in itertools.product(LABELS, repeat=2)
                for c in source_associator.fusion(a, b)
            )
            and tuple(sigma(value) for value in orbit.twists) == target.twists
        ):
            candidates.append(target)
    return TransformationCertificate(
        "galois-sigma", orbit.key,
        candidates[0].key if len(candidates) == 1 else "unmatched",
        exact.field.one(), 1, len(candidates) == 1,
    )


@dataclass(frozen=True)
class RawWork42Map:
    associator_key: str
    coordinate: tuple | None
    split_orbits: tuple[int, ...]
    irrational_orbits: tuple[int, ...]
    scope: str


@lru_cache(maxsize=None)
def raw_work42_map(associator_key: str) -> RawWork42Map:
    """The deliberately narrow raw-coordinate map used in Work 38.

    It exists only when the fixed raw ``F`` reading is geometric-``S4``
    constant and rational.  This forgets braiding and pivotal data and is not
    a map of categorical moduli spaces.
    """

    associator = associator_by_key(associator_key)
    values_by_orbit: dict[int, set] = {i: set() for i in range(11)}
    for coloring in ALL_COLORINGS:
        values_by_orbit[ORBIT_OF[coloring]].add(associator.raw_f(coloring))
    split = tuple(index for index, values in values_by_orbit.items() if len(values) != 1)
    irrational = tuple(
        index for index, values in values_by_orbit.items()
        if any(not value.is_rational() for value in values)
    )
    coordinate = None
    if not split and not irrational:
        coordinate = tuple(
            QQ(next(iter(values_by_orbit[index]))) for index in range(11)
        )
    return RawWork42Map(
        associator.key, coordinate, split, irrational,
        "literal fixed-gauge raw-F orbit coordinates only; not categorical realizability",
    )


@dataclass(frozen=True)
class Work42Compatibility:
    point_name: str
    point: tuple
    status: str
    preimage_orbits: tuple[str, ...]
    reason: str


@lru_cache(maxsize=1)
def work42_compatibility_panel() -> tuple[Work42Compatibility, ...]:
    """Test all 20 Work-42 support points against the declared finite map."""

    families = point_families()
    named = tuple(
        (f"{family}[{index}]", tuple(point))
        for family, points in families.items()
        for index, point in enumerate(points)
    )
    if len(named) != 20 or len({point for _, point in named}) != 20:
        raise ArithmeticError("Work-42 named support is not the expected 20-point set")
    partial_maps = {item.key: raw_work42_map(item.key) for item in fixed_associators()}
    out = []
    for name, point in named:
        preimages = tuple(
            orbit.key for orbit in ribbon_orbits()
            if partial_maps[orbit.associator_key].coordinate == point
        )
        if preimages:
            status = "literal-raw-image"
            reason = (
                "the trivial pointed raw F table is orbit-constant and equals this tuple; "
                "braiding and pivotal data are forgotten"
            )
        else:
            status = "outside-declared-raw-image"
            reason = (
                "exact inequality from the sole defined rational orbit tuple; this is "
                "not a categorical nonrealizability claim"
            )
        out.append(Work42Compatibility(name, point, status, preimages, reason))
    return tuple(out)
