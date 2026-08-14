"""Exact modular, center, and closed-state-sum data for Work 57.

The input is *only* the twelve convention-fixed ribbon orbits constructed in
``apoly.rank2_braiding``.  This module deliberately keeps three layers apart.

* Every input is spherical, so it has the finite Turaev--Viro-style state sum
  implemented below.  The local tensor is the oriented associator coefficient
  divided by the two fixed dimension roots, every interior edge has weight
  ``d_i``, and every vertex has weight ``Dim(C)^-1``.
* Every input has a modular Drinfeld center.  Pointed centers are constructed
  from their projective half-braidings; nonpointed centers use the checked
  product presentation ``C x C^rev`` after the direct braiding is proved
  nondegenerate.
* Reshetikhin--Turaev surgery and Verlinde are exposed only when the direct
  Hopf-link matrix is nonsingular.  The four symmetric pointed branches fail
  closed at those APIs rather than being called modular.

All arithmetic is exact Sage algebra.  ``QQbar`` is used only to display the
normalized ``S = s_hat/sqrt(Dim(C))`` with the positive square root selected by
the Work-56 embedding; all classification, state-sum, Galois, and surgery
identities are calculated in the declared Work-56 number field.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import itertools
from math import lcm
from typing import Mapping, Sequence

from sage.all import QQbar, ZZ, identity_matrix, matrix

from apoly.rank2_braiding import (
    AssociatorDatum,
    BraidingDatum,
    PivotalDatum,
    RibbonOrbit,
    associator_by_key,
    braidings,
    pivotal_structures,
    rank2_exact_field,
    reverse_ribbon_orbit,
    ribbon_orbits,
    spherical_one_four_residuals,
    spherical_weighted_two_three_residuals,
    validate_ribbon_orbit,
)

__all__ = [
    "ModularDatum",
    "PremodularQuotient",
    "CenterDatum",
    "FrobeniusSchurDatum",
    "TrefoilDatum",
    "ClosedManifoldPanel",
    "VertexGauge",
    "OrientedTetrahedron",
    "BranchedTriangulation",
    "StateSumEvaluation",
    "LocalMoveProfile",
    "modular_datum",
    "premodular_quotient",
    "verlinde_coefficients",
    "center_datum",
    "frobenius_schur_datum",
    "trefoil_datum",
    "zero_framed_trefoil",
    "trefoil_surgery_value",
    "e8_plumbing_linking_matrix",
    "e8_plumbing_value",
    "closed_manifold_panel",
    "boundary_four_simplex",
    "subdivide_tetrahedron",
    "relabel_triangulation",
    "validate_triangulation",
    "closed_state_sum",
    "local_move_profile",
]


LABELS = (0, 1)
_E8_EDGES = (
    (0, 1), (1, 2), (2, 3), (3, 4),
    (4, 5), (5, 6), (2, 7),
)


def _exact_int(value: object, *, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an exact Python integer")
    return value


def _label(value: object) -> int:
    value = _exact_int(value, name="label")
    if value not in LABELS:
        raise ValueError("rank-two labels must be 0 or 1")
    return value


def _freeze_matrix(value: object) -> object:
    """Make a Sage matrix safe to expose through a cached frozen payload."""

    value.set_immutable()
    return value


def _has_inexact_parent(value: object) -> bool:
    """Detect Sage scalar parents whose coercions would rationalize floats."""

    parent_method = getattr(value, "parent", None)
    if not callable(parent_method):
        return False
    source_parent = parent_method()
    is_exact = getattr(source_parent, "is_exact", None)
    return callable(is_exact) and not bool(is_exact())


def _canonical_orbit(orbit: object) -> RibbonOrbit:
    validate_ribbon_orbit(orbit)
    matches = tuple(item for item in ribbon_orbits() if item.key == orbit.key)
    if len(matches) != 1 or matches[0] != orbit:
        raise ValueError("ribbon datum is not a retained Work-56 orbit")
    return matches[0]


def _orbit_by_key(key: str) -> RibbonOrbit:
    matches = tuple(item for item in ribbon_orbits() if item.key == key)
    if len(matches) != 1:
        raise ValueError(f"unknown retained ribbon orbit: {key!r}")
    return matches[0]


def _inputs(orbit: RibbonOrbit) -> tuple[AssociatorDatum, PivotalDatum, BraidingDatum]:
    associator = associator_by_key(orbit.associator_key)
    pivot = tuple(
        item for item in pivotal_structures(associator.key)
        if item.sign == orbit.pivotal_sign
    )
    braid = tuple(
        item for item in braidings(associator.key)
        if item.chirality == orbit.chirality
    )
    if len(pivot) != 1 or len(braid) != 1:
        raise ValueError("ribbon orbit does not determine unique Work-56 inputs")
    return associator, pivot[0], braid[0]


def _positive_sqrt_in_embedding(value: object):
    embedded = QQbar(rank2_exact_field().embedding(value))
    root = embedded.sqrt()
    if root.imag() != 0:
        raise ArithmeticError("global dimension did not embed as a positive real")
    if root.real() < 0:
        root = -root
    if root * root != embedded:
        raise ArithmeticError("the selected global-dimension root is not exact")
    return root


def _direct_modular_core(orbit: RibbonOrbit) -> dict:
    associator, pivot, braid = _inputs(orbit)
    field = rank2_exact_field().field
    dimensions = tuple(pivot.dimensions)
    twists = tuple(orbit.twists)
    global_dimension = sum((value**2 for value in dimensions), field.zero())
    s_hat = matrix(field, 2, 2)
    for left, right in itertools.product(LABELS, repeat=2):
        s_hat[left, right] = sum((
            dimensions[channel]
            * braid.r(associator, left, right, channel)
            * braid.r(associator, right, left, channel)
            for channel in associator.fusion(left, right)
        ), field.zero())
    determinant = s_hat.det()
    nondegenerate = determinant != 0
    gauss_plus = sum(
        (dimensions[label] ** 2 * twists[label] for label in LABELS),
        field.zero(),
    )
    gauss_minus = sum(
        (dimensions[label] ** 2 / twists[label] for label in LABELS),
        field.zero(),
    )
    dimension_root = _positive_sqrt_in_embedding(global_dimension)
    embedding = rank2_exact_field().embedding
    s_normalized = matrix(
        QQbar,
        [[QQbar(embedding(s_hat[row, column])) / dimension_root
          for column in LABELS] for row in LABELS],
    )
    t_matrix = matrix.diagonal(field, twists)
    projective_anomaly = None
    if nondegenerate:
        projective_anomaly = QQbar(embedding(gauss_plus)) / dimension_root
        if s_hat * s_hat != global_dimension * identity_matrix(field, 2):
            raise AssertionError("nondegenerate Hopf-link matrix has wrong square")
        if gauss_plus * gauss_minus != global_dimension:
            raise AssertionError("modular Gauss sums have the wrong product")
        if s_normalized * s_normalized != identity_matrix(QQbar, 2):
            raise AssertionError("normalized modular S does not square to charge conjugation")
        embedded_t = matrix.diagonal(
            QQbar, [QQbar(embedding(twist)) for twist in twists]
        )
        if (
            (s_normalized * embedded_t) ** 3
            != projective_anomaly * s_normalized**2
        ):
            raise AssertionError("unshifted modular S,T have the wrong anomaly")
    _freeze_matrix(s_hat)
    _freeze_matrix(s_normalized)
    _freeze_matrix(t_matrix)
    return {
        "associator": associator,
        "pivot": pivot,
        "braid": braid,
        "dimensions": dimensions,
        "twists": twists,
        "global_dimension": global_dimension,
        "dimension_root": dimension_root,
        "s_hat": s_hat,
        "s_normalized": s_normalized,
        "t_matrix": t_matrix,
        "determinant": determinant,
        "nondegenerate": nondegenerate,
        "gauss_plus": gauss_plus,
        "gauss_minus": gauss_minus,
        "projective_anomaly": projective_anomaly,
    }


@dataclass(frozen=True)
class ModularDatum:
    """Normalization-fixed direct premodular/modular data for one orbit."""

    orbit_key: str
    dimensions: tuple[object, object]
    twists: tuple[object, object]
    global_dimension: object
    dimension_root: object
    s_hat: object
    s_normalized: object
    t_matrix: object
    determinant: object
    rank: int
    nondegenerate: bool
    gauss_plus: object
    gauss_minus: object
    projective_anomaly: object | None
    convention: str


@lru_cache(maxsize=None)
def _modular_datum_by_key(key: str) -> ModularDatum:
    orbit = _orbit_by_key(key)
    core = _direct_modular_core(orbit)
    if core["nondegenerate"] != (orbit.disposition == "modular-candidate"):
        raise AssertionError("Work-56 monodromy disposition disagrees with det(s_hat)")
    return ModularDatum(
        orbit_key=orbit.key,
        dimensions=core["dimensions"],
        twists=core["twists"],
        global_dimension=core["global_dimension"],
        dimension_root=core["dimension_root"],
        s_hat=core["s_hat"],
        s_normalized=core["s_normalized"],
        t_matrix=core["t_matrix"],
        determinant=core["determinant"],
        rank=int(core["s_hat"].rank()),
        nondegenerate=core["nondegenerate"],
        gauss_plus=core["gauss_plus"],
        gauss_minus=core["gauss_minus"],
        projective_anomaly=core["projective_anomaly"],
        convention=(
            "s_hat[i,j]=Tr(c_{j,i}c_{i,j}); "
            "S=s_hat/sqrt(sum_i d_i^2) with the positive embedded root; "
            "T=diag(theta_i) without an anomaly scalar; "
            "(S*T)^3=(p_plus/sqrt(Dim(C)))*S^2"
        ),
    )


def modular_datum(orbit: RibbonOrbit) -> ModularDatum:
    orbit = _canonical_orbit(orbit)
    return _modular_datum_by_key(orbit.key)


@dataclass(frozen=True)
class PremodularQuotient:
    orbit_key: str
    transparent_labels: tuple[int, ...]
    muger_center_rank: int
    quotient_status: str
    quotient_rank: int | None
    reason: str


@lru_cache(maxsize=None)
def _premodular_quotient_by_key(key: str) -> PremodularQuotient:
    orbit = _orbit_by_key(key)
    associator, _, braid = _inputs(orbit)
    source = modular_datum(orbit)
    transparent = tuple(
        label for label in LABELS
        if all(
            braid.r(associator, label, other, channel)
            * braid.r(associator, other, label, channel) == 1
            for other in LABELS
            for channel in associator.fusion(label, other)
        )
    )
    if (transparent == (0,)) != source.nondegenerate:
        raise AssertionError(
            "transparent-sector and Hopf-link determinant gates disagree"
        )
    if transparent == (0,):
        return PremodularQuotient(
            orbit.key, transparent, 1, "already-modular", 2,
            "the direct Hopf-link matrix is nonsingular; no quotient is taken",
        )
    if associator.key != "z2_trivial" or transparent != (0, 1):
        raise AssertionError("unexpected fixed-rank-two transparent sector")
    self_braid = braid.self_r(0)
    twist = orbit.twists[1]
    if self_braid == 1 and twist == 1:
        status = "tannakian-ribbon-modularization"
        quotient_rank = 1
        reason = "the transparent Z/2 object has trivial self-braiding and twist"
    elif self_braid == 1:
        status = "braided-tannakian-but-twist-obstructed"
        quotient_rank = None
        reason = "the braided transparent object is bosonic but its chosen ribbon twist is -1"
    else:
        status = "super-transparent-no-bosonic-quotient"
        quotient_rank = None
        reason = "the transparent generator has self-braiding -1, so no ordinary bosonic modularization is asserted"
    return PremodularQuotient(
        orbit.key, transparent, 2, status, quotient_rank, reason
    )


def premodular_quotient(orbit: RibbonOrbit) -> PremodularQuotient:
    orbit = _canonical_orbit(orbit)
    return _premodular_quotient_by_key(orbit.key)


def verlinde_coefficients(orbit: RibbonOrbit) -> tuple:
    """Return the exact fusion coefficients, rejecting degenerate ``S``."""

    orbit = _canonical_orbit(orbit)
    datum = modular_datum(orbit)
    if not datum.nondegenerate:
        raise ValueError("Verlinde requires a proved nondegenerate Hopf-link matrix")
    out = []
    for left, right in itertools.product(LABELS, repeat=2):
        row = []
        for target in LABELS:
            value = sum((
                datum.s_hat[left, channel]
                * datum.s_hat[right, channel]
                * datum.s_hat[target, channel]
                / datum.dimensions[channel]
                for channel in LABELS
            ), rank2_exact_field().field.zero()) / datum.global_dimension
            try:
                integer = ZZ(value)
            except (TypeError, ValueError) as exc:
                raise ArithmeticError("Verlinde coefficient is not integral") from exc
            if integer != value or integer < 0:
                raise ArithmeticError("Verlinde produced a negative or nonintegral value")
            row.append(int(integer))
        out.append(tuple(row))
    return tuple(out)


def _fusion_vector(associator: AssociatorDatum, left: int, right: int) -> tuple[int, int]:
    summands = associator.fusion(left, right)
    return tuple(summands.count(label) for label in LABELS)


def _tube_dimension(associator: AssociatorDatum) -> int:
    return sum(
        int(left_channel == right_channel)
        for i, j, k in itertools.product(LABELS, repeat=3)
        for left_channel in associator.fusion(i, j)
        for right_channel in associator.fusion(j, k)
    )


@dataclass(frozen=True)
class CenterDatum:
    """Four-simple Drinfeld-center/tube profile for one fixed input."""

    orbit_key: str
    construction: str
    simple_keys: tuple[str, ...]
    dimensions: tuple[object, ...]
    twists: tuple[object, ...]
    forgetful_multiplicities: tuple[tuple[int, int], ...]
    s_hat: object
    global_dimension: object
    tube_block_sizes: tuple[int, ...]
    tube_dimension: int
    direct_embedding: tuple[int, int]
    direct_embedding_ok: bool
    product_comparison_permutation: tuple[int, ...] | None
    modular: bool


def _product_center_arrays(orbit: RibbonOrbit) -> dict:
    source = modular_datum(orbit)
    if not source.nondegenerate:
        raise ValueError("the product-center presentation needs direct modularity")
    reverse_certificate = reverse_ribbon_orbit(orbit)
    if not reverse_certificate.exact:
        raise AssertionError("the product center needs an exact reverse certificate")
    reverse = _orbit_by_key(reverse_certificate.target_key)
    reverse_data = modular_datum(reverse)
    if (
        reverse_data.dimensions != source.dimensions
        or reverse_data.twists != tuple(twist**-1 for twist in source.twists)
    ):
        raise AssertionError("the reverse modular datum violates dimension/twist transport")
    associator = associator_by_key(orbit.associator_key)
    pairs = tuple(itertools.product(LABELS, repeat=2))
    dimensions = tuple(
        source.dimensions[left] * reverse_data.dimensions[right]
        for left, right in pairs
    )
    twists = tuple(
        source.twists[left] * reverse_data.twists[right]
        for left, right in pairs
    )
    forgetful = tuple(
        _fusion_vector(associator, left, right) for left, right in pairs
    )
    s_hat = source.s_hat.tensor_product(reverse_data.s_hat)
    return {
        "pairs": pairs,
        "dimensions": dimensions,
        "twists": twists,
        "forgetful": forgetful,
        "s_hat": s_hat,
    }


def _matching_center_permutation(explicit: dict, product: dict) -> tuple[int, ...] | None:
    matches = []
    for permutation in itertools.permutations(range(4)):
        if all(
            explicit["dimensions"][index]
            == product["dimensions"][permutation[index]]
            and explicit["twists"][index]
            == product["twists"][permutation[index]]
            and all(
                explicit["s_hat"][index, other]
                == product["s_hat"][permutation[index], permutation[other]]
                for other in range(4)
            )
            for index in range(4)
        ):
            matches.append(tuple(permutation))
    return matches[0] if len(matches) == 1 else None


@lru_cache(maxsize=None)
def _center_datum_by_key(key: str) -> CenterDatum:
    orbit = _orbit_by_key(key)
    source = modular_datum(orbit)
    associator, pivot, braid = _inputs(orbit)
    field = rank2_exact_field().field
    product_permutation = None
    if associator.rule == "pointed_z2":
        roots = tuple(item.self_r(0) for item in braidings(associator.key))
        half_braidings = (
            (0, field.one()), (0, -field.one()),
            (1, roots[0]), (1, roots[1]),
        )
        if any(
            half**2 != field(associator.pointed_lambda)**flux
            for flux, half in half_braidings
        ):
            raise AssertionError("pointed center half-braiding is not projective")
        dimensions = tuple(pivot.dimensions[flux] for flux, _ in half_braidings)
        twists = tuple(
            field.one() if flux == 0 else pivot.sign * half
            for flux, half in half_braidings
        )
        forgetful = tuple(
            (1, 0) if flux == 0 else (0, 1)
            for flux, _ in half_braidings
        )
        s_hat = matrix(field, 4, 4)
        for row, (flux, half) in enumerate(half_braidings):
            for column, (other_flux, other_half) in enumerate(half_braidings):
                s_hat[row, column] = (
                    pivot.dimensions[flux ^ other_flux]
                    * half**other_flux * other_half**flux
                )
        simple_keys = tuple(
            f"flux{flux}.half={half}" for flux, half in half_braidings
        )
        direct_one = tuple(
            index for index, (flux, half) in enumerate(half_braidings)
            if flux == 1 and half == braid.self_r(0)
        )
        if len(direct_one) != 1:
            raise AssertionError("direct pointed half-braiding is not unique")
        direct_embedding = (0, direct_one[0])
        construction = "explicit Z/2 projective half-braidings (tube simples)"
        explicit = {
            "dimensions": dimensions,
            "twists": twists,
            "s_hat": s_hat,
        }
        if source.nondegenerate:
            product_permutation = _matching_center_permutation(
                explicit, _product_center_arrays(orbit)
            )
            if product_permutation is None:
                raise AssertionError(
                    "pointed tube center lacks a unique C x C^rev comparison"
                )
    else:
        product = _product_center_arrays(orbit)
        dimensions = product["dimensions"]
        twists = product["twists"]
        forgetful = product["forgetful"]
        s_hat = product["s_hat"]
        simple_keys = tuple(
            f"{left}|{right}^rev" for left, right in product["pairs"]
        )
        direct_embedding = (
            product["pairs"].index((0, 0)),
            product["pairs"].index((1, 0)),
        )
        product_permutation = tuple(range(4))
        construction = "Muger equivalence Z(C)=C x C^rev after direct nondegeneracy"

    global_dimension = source.global_dimension**2
    if s_hat * s_hat != global_dimension * identity_matrix(field, 4):
        raise AssertionError("center S matrix is not modular")
    center_s = s_hat / source.global_dimension
    center_t = matrix.diagonal(field, twists)
    center_gauss_plus = sum((
        dimensions[index] ** 2 * twists[index]
        for index in range(4)
    ), field.zero())
    center_gauss_minus = sum((
        dimensions[index] ** 2 / twists[index]
        for index in range(4)
    ), field.zero())
    if center_gauss_plus != source.global_dimension \
            or center_gauss_minus != source.global_dimension:
        raise AssertionError("the center does not have trivial anomaly")
    if (center_s * center_t) ** 3 != center_s**2:
        raise AssertionError("center S,T violate the anomaly-free modular relation")
    block_sizes = tuple(sum(multiplicities) for multiplicities in forgetful)
    tube_dimension = _tube_dimension(associator)
    if len(simple_keys) != 4 or len(set(simple_keys)) != 4:
        raise AssertionError("center simples are not listed uniquely and completely")
    if sum(size**2 for size in block_sizes) != tube_dimension:
        raise AssertionError("tube block dimensions do not exhaust the tube algebra")
    embedded = direct_embedding
    if len(set(embedded)) != 2 or any(index not in range(4) for index in embedded):
        raise AssertionError("direct center embedding is not an injective rank-two map")
    direct_ok = (
        all(dimensions[embedded[label]] == source.dimensions[label]
            and twists[embedded[label]] == source.twists[label]
            for label in LABELS)
        and all(
            s_hat[embedded[left], embedded[right]] == source.s_hat[left, right]
            for left, right in itertools.product(LABELS, repeat=2)
        )
    )
    if not direct_ok:
        raise AssertionError("direct braided embedding does not match center data")
    _freeze_matrix(s_hat)
    return CenterDatum(
        orbit_key=orbit.key,
        construction=construction,
        simple_keys=simple_keys,
        dimensions=dimensions,
        twists=twists,
        forgetful_multiplicities=forgetful,
        s_hat=s_hat,
        global_dimension=global_dimension,
        tube_block_sizes=block_sizes,
        tube_dimension=tube_dimension,
        direct_embedding=direct_embedding,
        direct_embedding_ok=True,
        product_comparison_permutation=product_permutation,
        modular=True,
    )


def center_datum(orbit: RibbonOrbit) -> CenterDatum:
    orbit = _canonical_orbit(orbit)
    return _center_datum_by_key(orbit.key)


@dataclass(frozen=True)
class FrobeniusSchurDatum:
    orbit_key: str
    second_indicators: tuple[object, object]
    fs_exponent: int
    center_trace_formula_ok: bool
    modular_formula_ok: bool | None


@lru_cache(maxsize=None)
def _frobenius_schur_by_key(key: str) -> FrobeniusSchurDatum:
    orbit = _orbit_by_key(key)
    source = modular_datum(orbit)
    center = center_datum(orbit)
    field = rank2_exact_field().field
    indicators = []
    for label in LABELS:
        value = sum((
            center.forgetful_multiplicities[index][label]
            * center.dimensions[index] * center.twists[index]**2
            for index in range(4)
        ), field.zero()) / source.global_dimension
        indicators.append(value)
    try:
        twist_orders = tuple(
            int(twist.multiplicative_order()) for twist in center.twists
        )
    except (ArithmeticError, OverflowError, TypeError, ValueError) as exc:
        raise ArithmeticError("a center twist does not have finite exact order") from exc
    exponent = lcm(*twist_orders)
    if exponent <= 0 or any(twist**exponent != 1 for twist in center.twists):
        raise AssertionError("the exact center-twist order certificate failed")
    modular_ok = None
    if source.nondegenerate:
        formula = []
        associator = associator_by_key(orbit.associator_key)
        for target in LABELS:
            value = sum((
                int(target in associator.fusion(left, right))
                * source.dimensions[left] * source.dimensions[right]
                * (source.twists[left] / source.twists[right])**2
                for left, right in itertools.product(LABELS, repeat=2)
            ), field.zero()) / source.global_dimension
            formula.append(value)
        modular_ok = tuple(formula) == tuple(indicators)
        if not modular_ok:
            raise AssertionError("Ng--Schauenburg modular indicator formula disagrees")
    if indicators[0] != 1 or indicators[1] not in (-1, 1):
        raise AssertionError("fixed self-dual simple has an invalid second FS indicator")
    return FrobeniusSchurDatum(
        orbit.key, tuple(indicators), exponent, True, modular_ok
    )


def frobenius_schur_datum(orbit: RibbonOrbit) -> FrobeniusSchurDatum:
    orbit = _canonical_orbit(orbit)
    return _frobenius_schur_by_key(orbit.key)


def zero_framed_trefoil(
    orbit: RibbonOrbit, label: int, handedness: str = "right"
) -> object:
    """Zero-framed colored trefoil from the closure of ``sigma_1^(+/-3)``.

    Positive crossings define ``handedness='right'``.  The braid closure has
    blackboard writhe ``+/-3``; multiplication by ``theta^(-/+3)`` converts it
    to the declared Seifert zero framing.
    """

    orbit = _canonical_orbit(orbit)
    label = _label(label)
    if handedness not in {"right", "left"}:
        raise ValueError("handedness must be 'right' or 'left'")
    associator, pivot, braid = _inputs(orbit)
    exponent = 3 if handedness == "right" else -3
    blackboard = sum((
        pivot.dimensions[channel]
        * braid.r(associator, label, label, channel)**exponent
        for channel in associator.fusion(label, label)
    ), rank2_exact_field().field.zero())
    return orbit.twists[label]**(-exponent) * blackboard


def trefoil_surgery_value(
    orbit: RibbonOrbit,
    framing: int,
    handedness: str = "right",
) -> object:
    """RT value normalized by ``tau(S^3)=1`` for a ``+/-1`` surgery.

    The formula is the Kirby-color sum divided by the matching Gauss sum.
    It is intentionally unavailable for a singular direct ``S`` matrix.
    """

    orbit = _canonical_orbit(orbit)
    framing = _exact_int(framing, name="surgery framing")
    if framing not in (-1, 1):
        raise ValueError("this normalization-fixed panel accepts only +/-1 framing")
    datum = modular_datum(orbit)
    if not datum.nondegenerate:
        raise ValueError("RT surgery requires direct modularity; use the center/TV panel")
    denominator = datum.gauss_plus if framing == 1 else datum.gauss_minus
    if denominator == 0:
        raise ZeroDivisionError("the required modular Gauss sum vanishes")
    numerator = sum((
        datum.dimensions[label] * datum.twists[label]**framing
        * zero_framed_trefoil(orbit, label, handedness)
        for label in LABELS
    ), rank2_exact_field().field.zero())
    return numerator / denominator


@lru_cache(maxsize=2)
def e8_plumbing_linking_matrix(sign: int = 1) -> object:
    """Return the exact unimodular definite linking matrix used for E8.

    The plumbing graph has diagonal ``2*sign`` and positive edge linkings.
    Sylvester's criterion certifies signature ``8*sign``; changing component
    orientations identifies the positive case with the usual E8 Cartan sign
    convention.
    """

    sign = _exact_int(sign, name="E8 plumbing sign")
    if sign not in (-1, 1):
        raise ValueError("E8 plumbing sign must be +1 or -1")
    linking = matrix(ZZ, 8, 8)
    for vertex in range(8):
        linking[vertex, vertex] = 2 * sign
    for left, right in _E8_EDGES:
        linking[left, right] = linking[right, left] = 1
    leading_minors = tuple(
        linking[:size, :size].det() for size in range(1, 9)
    )
    if linking.det() != 1 or any(
        sign**size * determinant <= 0
        for size, determinant in enumerate(leading_minors, start=1)
    ):
        raise AssertionError("the declared E8 plumbing lattice is not unimodular definite")
    return _freeze_matrix(linking)


def e8_plumbing_value(orbit: RibbonOrbit, sign: int = 1) -> object:
    """Independent 256-color Kirby sum for the uniform ``+/-2`` E8 plumbing.

    ``sign=+1`` is the orientation convention matched to ``+1`` surgery on
    the positive two-braid trefoil in this module.  The invariant is normalized
    by ``tau(S^3)=1``.  This is a second surgery presentation, not a lookup.
    """

    orbit = _canonical_orbit(orbit)
    sign = _exact_int(sign, name="E8 plumbing sign")
    if sign not in (-1, 1):
        raise ValueError("E8 plumbing sign must be +1 or -1")
    linking = e8_plumbing_linking_matrix(sign)
    datum = modular_datum(orbit)
    if not datum.nondegenerate:
        raise ValueError("the direct E8 RT sum requires a modular ribbon orbit")
    degrees = [0] * 8
    for left, right in _E8_EDGES:
        degrees[left] += 1
        degrees[right] += 1
    total = rank2_exact_field().field.zero()
    for coloring in itertools.product(LABELS, repeat=8):
        term = rank2_exact_field().field.one()
        for vertex, label in enumerate(coloring):
            # One Kirby coefficient d_i and the tree-link evaluation
            # d_i^(1-deg(v)) give d_i^(2-deg(v)).
            term *= (
                datum.dimensions[label] ** (2 - degrees[vertex])
                * datum.twists[label] ** int(linking[vertex, vertex])
            )
        for left, right in _E8_EDGES:
            term *= datum.s_hat[coloring[left], coloring[right]]
        total += term
    gauss = datum.gauss_plus if sign == 1 else datum.gauss_minus
    return total / gauss**8


@dataclass(frozen=True)
class TrefoilDatum:
    orbit_key: str
    right_zero_framed: tuple[object, object]
    left_zero_framed: tuple[object, object]
    direct_modular: bool
    plus_one_right_surgery: object | None
    minus_one_right_surgery: object | None
    plus_e8_value: object | None
    independent_poincare_match: bool | None


@lru_cache(maxsize=None)
def _trefoil_datum_by_key(key: str) -> TrefoilDatum:
    orbit = _orbit_by_key(key)
    datum = modular_datum(orbit)
    right = tuple(zero_framed_trefoil(orbit, label, "right") for label in LABELS)
    left = tuple(zero_framed_trefoil(orbit, label, "left") for label in LABELS)
    if not datum.nondegenerate:
        return TrefoilDatum(
            orbit.key, right, left, False, None, None, None, None
        )
    plus = trefoil_surgery_value(orbit, 1, "right")
    minus = trefoil_surgery_value(orbit, -1, "right")
    e8 = e8_plumbing_value(orbit, 1)
    if plus != e8:
        raise AssertionError("trefoil and E8 Poincare presentations disagree")
    return TrefoilDatum(
        orbit.key, right, left, True, plus, minus, e8, True
    )


def trefoil_datum(orbit: RibbonOrbit) -> TrefoilDatum:
    orbit = _canonical_orbit(orbit)
    return _trefoil_datum_by_key(orbit.key)


def _center_lens_value(center: CenterDatum, power: int) -> object:
    power = _exact_int(power, name="lens-space surgery power")
    if power == 0:
        raise ValueError("the closed panel uses only nonzero lens surgery")
    field = rank2_exact_field().field
    gauss = sum((
        center.dimensions[index] ** 2 * center.twists[index]**power
        for index in range(4)
    ), field.zero())
    denominator = sum((
        center.dimensions[index] ** 2
        * center.twists[index] ** (1 if power > 0 else -1)
        for index in range(4)
    ), field.zero())
    # sqrt(Dim Z(C)) = Dim(C) in the selected positive embedding.
    source_dimension = modular_datum(_orbit_by_key(center.orbit_key)).global_dimension
    return gauss / denominator / source_dimension


@dataclass(frozen=True)
class ClosedManifoldPanel:
    orbit_key: str
    theory: str
    values: tuple[tuple[str, object], ...]
    orientation_independent: bool
    direct_rt_available: bool

    def value(self, manifold: str) -> object:
        matches = tuple(value for name, value in self.values if name == manifold)
        if len(matches) != 1:
            raise ValueError(f"unknown closed-manifold panel entry: {manifold!r}")
        return matches[0]


@lru_cache(maxsize=None)
def _closed_panel_by_key(key: str) -> ClosedManifoldPanel:
    orbit = _orbit_by_key(key)
    source = modular_datum(orbit)
    center = center_datum(orbit)
    field = rank2_exact_field().field
    s3 = 1 / source.global_dimension
    rp3 = _center_lens_value(center, 2)
    l5 = _center_lens_value(center, 5)
    if source.nondegenerate:
        reverse_certificate = reverse_ribbon_orbit(orbit)
        if not reverse_certificate.exact:
            raise AssertionError("the doubled RT panel needs an exact reverse certificate")
        reverse = _orbit_by_key(reverse_certificate.target_key)
        poincare = (
            trefoil_surgery_value(orbit, 1, "right")
            * trefoil_surgery_value(reverse, 1, "right")
            / source.global_dimension
        )
    else:
        # The only degenerate inputs are Vec_{Z/2} with trivial cocycle.
        # The Poincare sphere has H^1(-;Z/2)=0, so its exact DW/TV sum is 1/2.
        if orbit.associator_key != "z2_trivial":
            raise AssertionError("unexpected nonpointed degenerate branch")
        poincare = s3
    values = (
        ("S3", s3),
        ("S2xS1", field.one()),
        ("RP3", rp3),
        ("L(5,1)", l5),
        ("T3", field(4)),
        ("Poincare(+1 RH trefoil)", poincare),
    )
    return ClosedManifoldPanel(
        orbit.key,
        "Turaev-Viro = RT of the explicitly constructed Drinfeld center",
        values,
        True,
        source.nondegenerate,
    )


def closed_manifold_panel(orbit: RibbonOrbit) -> ClosedManifoldPanel:
    orbit = _canonical_orbit(orbit)
    return _closed_panel_by_key(orbit.key)


@dataclass(frozen=True)
class VertexGauge:
    """Normalized multiplicity-free trivalent basis gauge."""

    u_zero_channel: object
    u_one_channel: object | None = None


def _validated_gauge(associator: AssociatorDatum, gauge: VertexGauge | None) -> VertexGauge:
    field = rank2_exact_field().field
    if gauge is None:
        return VertexGauge(field.one(), None if associator.rule == "pointed_z2" else field.one())
    if not isinstance(gauge, VertexGauge):
        raise TypeError("gauge must be a VertexGauge")

    def coerce(value: object, name: str):
        if isinstance(value, (bool, float, complex)) or _has_inexact_parent(value):
            raise TypeError(f"{name} must be an exact nonzero field element")
        try:
            value = field(value)
        except (TypeError, ValueError) as exc:
            raise TypeError(f"{name} must lie in the Work-56 exact field") from exc
        if value == 0:
            raise ZeroDivisionError(f"{name} must be nonzero")
        return value

    u_zero = coerce(gauge.u_zero_channel, "u_0")
    if associator.rule == "pointed_z2":
        if gauge.u_one_channel is not None:
            raise ValueError("pointed gauge has no 1 tensor 1 -> 1 coordinate")
        return VertexGauge(u_zero, None)
    if gauge.u_one_channel is None:
        raise ValueError("nonpointed gauge requires u_0 and u_1")
    return VertexGauge(u_zero, coerce(gauge.u_one_channel, "u_1"))


@dataclass(frozen=True)
class OrientedTetrahedron:
    vertices: tuple[int, int, int, int]
    orientation: int


@dataclass(frozen=True)
class BranchedTriangulation:
    """Finite carrier with declared provenance, not a manifold recognizer.

    ``certified_manifold`` is propagated metadata.  The evaluator validates
    the closed coherently oriented pseudomanifold structure but never infers
    or authenticates that topological name.
    """

    name: str
    vertices: tuple[int, ...]
    tetrahedra: tuple[OrientedTetrahedron, ...]
    certified_manifold: str


def _permutation_sign(values: Sequence[int]) -> int:
    inversions = sum(
        values[left] > values[right]
        for left in range(len(values))
        for right in range(left + 1, len(values))
    )
    return -1 if inversions % 2 else 1


def validate_triangulation(triangulation: BranchedTriangulation) -> bool:
    """Validate the finite oriented closed pseudomanifold carrier."""

    if not isinstance(triangulation, BranchedTriangulation):
        raise TypeError("triangulation must be a BranchedTriangulation")
    if not isinstance(triangulation.name, str) or not triangulation.name:
        raise ValueError("triangulation needs a nonempty name")
    if type(triangulation.vertices) is not tuple:
        raise TypeError("triangulation vertices must be an immutable tuple")
    vertices = triangulation.vertices
    if any(isinstance(vertex, bool) or not isinstance(vertex, int) for vertex in vertices):
        raise TypeError("triangulation vertices must be exact Python integers")
    if len(vertices) != len(set(vertices)) or not vertices:
        raise ValueError("triangulation vertices must be nonempty and unique")
    if type(triangulation.tetrahedra) is not tuple:
        raise TypeError("triangulation tetrahedra must be an immutable tuple")
    if not triangulation.tetrahedra:
        raise ValueError("triangulation needs a nonempty tetrahedron list")
    if (not isinstance(triangulation.certified_manifold, str)
            or not triangulation.certified_manifold):
        raise ValueError("triangulation provenance needs a nonempty manifold declaration")
    faces: dict[tuple[int, int, int], list[tuple[tuple[int, int, int], int]]] = {}
    for tetrahedron in triangulation.tetrahedra:
        if not isinstance(tetrahedron, OrientedTetrahedron):
            raise TypeError("every tetrahedron must retain orientation data")
        local = tetrahedron.vertices
        if type(local) is not tuple:
            raise TypeError("oriented tetrahedron vertices must be an immutable tuple")
        if len(local) != 4 or len(set(local)) != 4:
            raise ValueError("an oriented tetrahedron needs four distinct vertices")
        if any(vertex not in vertices for vertex in local):
            raise ValueError("a tetrahedron uses a vertex outside the carrier")
        orientation = _exact_int(tetrahedron.orientation, name="tetrahedron orientation")
        if orientation not in (-1, 1):
            raise ValueError("tetrahedron orientation must be +1 or -1")
        for omitted in range(4):
            ordered_face = tuple(local[index] for index in range(4) if index != omitted)
            canonical = tuple(sorted(ordered_face))
            induced = orientation * (-1 if omitted % 2 else 1)
            induced *= _permutation_sign(ordered_face)
            faces.setdefault(canonical, []).append((ordered_face, induced))
    if any(
        len(records) != 2
        or records[0][0] != records[1][0]
        or records[0][1] + records[1][1] != 0
        for records in faces.values()
    ):
        raise ValueError("every triangular face must occur twice with opposite orientation")
    # Connectedness through shared triangular faces is enough for these fixed fixtures.
    tetrahedra = triangulation.tetrahedra
    face_sets = [
        {frozenset(face) for face in itertools.combinations(tetra.vertices, 3)}
        for tetra in tetrahedra
    ]
    reached = {0}
    frontier = [0]
    while frontier:
        current = frontier.pop()
        for candidate in range(len(tetrahedra)):
            if candidate not in reached and face_sets[current] & face_sets[candidate]:
                reached.add(candidate)
                frontier.append(candidate)
    if len(reached) != len(tetrahedra):
        raise ValueError("the closed tetrahedron carrier is disconnected")
    return True


@lru_cache(maxsize=1)
def boundary_four_simplex() -> BranchedTriangulation:
    """The oriented five-tetrahedron boundary of ``[0,1,2,3,4]``."""

    vertices = tuple(range(5))
    tetrahedra = tuple(
        OrientedTetrahedron(
            tuple(vertex for vertex in vertices if vertex != omitted),
            1 if omitted % 2 == 0 else -1,
        )
        for omitted in vertices
    )
    result = BranchedTriangulation(
        "boundary of the oriented 4-simplex", vertices, tetrahedra, "S3"
    )
    validate_triangulation(result)
    return result


def subdivide_tetrahedron(
    triangulation: BranchedTriangulation,
    tetrahedron_index: int,
    new_vertex: int,
) -> BranchedTriangulation:
    """Perform the convention-fixed oriented ``1 -> 4`` stellar move."""

    validate_triangulation(triangulation)
    tetrahedron_index = _exact_int(tetrahedron_index, name="tetrahedron index")
    new_vertex = _exact_int(new_vertex, name="new vertex")
    if tetrahedron_index < 0 or tetrahedron_index >= len(triangulation.tetrahedra):
        raise IndexError("tetrahedron index is outside the carrier")
    if new_vertex in triangulation.vertices:
        raise ValueError("the stellar vertex must be new")
    selected = triangulation.tetrahedra[tetrahedron_index]
    a, b, c, d = selected.vertices
    sign = selected.orientation
    children = (
        OrientedTetrahedron((a, b, c, new_vertex), sign),
        OrientedTetrahedron((a, b, d, new_vertex), -sign),
        OrientedTetrahedron((a, c, d, new_vertex), sign),
        OrientedTetrahedron((b, c, d, new_vertex), -sign),
    )
    result = BranchedTriangulation(
        f"{triangulation.name}; stellar subdivision at tetrahedron {tetrahedron_index}",
        triangulation.vertices + (new_vertex,),
        triangulation.tetrahedra[:tetrahedron_index]
        + children + triangulation.tetrahedra[tetrahedron_index + 1:],
        triangulation.certified_manifold,
    )
    validate_triangulation(result)
    return result


def relabel_triangulation(
    triangulation: BranchedTriangulation,
    relabeling: Mapping[int, int],
) -> BranchedTriangulation:
    validate_triangulation(triangulation)
    if not isinstance(relabeling, Mapping):
        raise TypeError("relabeling must be a vertex mapping")
    if set(relabeling) != set(triangulation.vertices):
        raise ValueError("relabeling must cover the vertex set exactly")
    values = tuple(relabeling[vertex] for vertex in triangulation.vertices)
    if any(isinstance(value, bool) or not isinstance(value, int) for value in values):
        raise TypeError("relabeling values must be exact Python integers")
    if len(set(values)) != len(values):
        raise ValueError("relabeling must be injective")
    result = BranchedTriangulation(
        f"{triangulation.name}; relabeled",
        values,
        tuple(
            OrientedTetrahedron(
                tuple(relabeling[vertex] for vertex in tetrahedron.vertices),
                tetrahedron.orientation,
            )
            for tetrahedron in triangulation.tetrahedra
        ),
        triangulation.certified_manifold,
    )
    validate_triangulation(result)
    return result


def _gauge_scalar(
    associator: AssociatorDatum,
    gauge: VertexGauge,
    left: int,
    right: int,
    target: int,
) -> object:
    field = rank2_exact_field().field
    if left == 0 or right == 0:
        return field.one()
    if target == 0:
        return gauge.u_zero_channel
    if associator.rule == "pointed_z2" or gauge.u_one_channel is None:
        raise ValueError("gauge scalar requested on an absent fusion channel")
    return gauge.u_one_channel


def _gauged_f_matrix(
    associator: AssociatorDatum,
    gauge: VertexGauge,
    a: int,
    b: int,
    c: int,
    d: int,
):
    rows, columns, raw = associator.f_matrix(a, b, c, d)
    field = rank2_exact_field().field
    transformed = matrix(field, len(rows), len(columns))
    for row, e in enumerate(rows):
        for column, f in enumerate(columns):
            factor = (
                _gauge_scalar(associator, gauge, a, b, e)
                * _gauge_scalar(associator, gauge, e, c, d)
                / _gauge_scalar(associator, gauge, b, c, f)
                / _gauge_scalar(associator, gauge, a, f, d)
            )
            transformed[row, column] = raw[row, column] * factor
    return rows, columns, transformed


def _tetrahedral_weight(
    associator: AssociatorDatum,
    pivot: PivotalDatum,
    gauge: VertexGauge,
    edges: tuple[int, int, int, int, int, int],
    orientation: int,
) -> object:
    g01, g02, g03, g12, g13, g23 = edges
    a, b, c, d, e, f = g01, g12, g23, g03, g02, g13
    rows, columns, f_matrix = _gauged_f_matrix(
        associator, gauge, a, b, c, d
    )
    if e not in rows or f not in columns:
        return rank2_exact_field().field.zero()
    if orientation == 1:
        coefficient = f_matrix[rows.index(e), columns.index(f)]
    else:
        inverse = f_matrix.inverse()
        coefficient = inverse[columns.index(f), rows.index(e)]
    return coefficient / (
        pivot.dimension_roots[e] * pivot.dimension_roots[f]
    )


@dataclass(frozen=True)
class StateSumEvaluation:
    orbit_key: str
    spherical_key: tuple[str, int]
    triangulation_name: str
    vertex_count: int
    edge_count: int
    tetrahedron_count: int
    coloring_count: int
    unnormalized_sum: object
    vertex_normalization: object
    value: object
    gauge_coordinates: tuple[object, object | None]


def closed_state_sum(
    orbit: RibbonOrbit,
    triangulation: BranchedTriangulation,
    gauge: VertexGauge | None = None,
    *,
    max_colorings: int = 1_000_000,
) -> StateSumEvaluation:
    """Evaluate the exact oriented rank-two spherical state sum.

    The carrier must be a validated finite oriented closed pseudomanifold.  A
    finite coloring cap is explicit and affects only resource use, never a
    mathematical zero/nonzero decision.
    """

    orbit = _canonical_orbit(orbit)
    validate_triangulation(triangulation)
    max_colorings = _exact_int(max_colorings, name="maximum coloring count")
    if max_colorings <= 0:
        raise ValueError("maximum coloring count must be positive")
    associator, pivot, _ = _inputs(orbit)
    gauge = _validated_gauge(associator, gauge)
    edges = tuple(sorted({
        tuple(sorted((tetrahedron.vertices[left], tetrahedron.vertices[right])))
        for tetrahedron in triangulation.tetrahedra
        for left in range(4) for right in range(left + 1, 4)
    }))
    coloring_count = 2 ** len(edges)
    if coloring_count > max_colorings:
        raise ValueError(
            f"state sum has {coloring_count} edge colorings, above the declared cap"
        )
    edge_index = {edge: index for index, edge in enumerate(edges)}
    tetrahedron_uses = tuple(
        (
            tuple(
                edge_index[tuple(sorted((tetrahedron.vertices[left], tetrahedron.vertices[right])))]
                for left in range(4) for right in range(left + 1, 4)
            ),
            tetrahedron.orientation,
        )
        for tetrahedron in triangulation.tetrahedra
    )
    weight_cache = {
        (labels, orientation): _tetrahedral_weight(
            associator, pivot, gauge, labels, orientation
        )
        for labels in itertools.product(LABELS, repeat=6)
        for orientation in (-1, 1)
    }
    field = rank2_exact_field().field
    total = field.zero()
    for coloring in itertools.product(LABELS, repeat=len(edges)):
        term = field.one()
        for label in coloring:
            term *= pivot.dimensions[label]
        for used_edges, orientation in tetrahedron_uses:
            term *= weight_cache[
                (tuple(coloring[index] for index in used_edges), orientation)
            ]
            if term == 0:
                break
        total += term
    global_dimension = sum(
        (value**2 for value in pivot.dimensions), field.zero()
    )
    normalization = global_dimension ** (-len(triangulation.vertices))
    return StateSumEvaluation(
        orbit.key,
        (associator.key, pivot.sign),
        triangulation.name,
        len(triangulation.vertices),
        len(edges),
        len(triangulation.tetrahedra),
        coloring_count,
        total,
        normalization,
        total * normalization,
        (gauge.u_zero_channel, gauge.u_one_channel),
    )


@dataclass(frozen=True)
class LocalMoveProfile:
    spherical_key: tuple[str, int]
    two_three_count: int
    one_four_count: int
    two_three_exact: bool
    one_four_exact: bool


@lru_cache(maxsize=None)
def _local_move_profile(associator_key: str, pivotal_sign: int) -> LocalMoveProfile:
    associator = associator_by_key(associator_key)
    pivots = tuple(
        pivot for pivot in pivotal_structures(associator_key)
        if pivot.sign == pivotal_sign
    )
    if len(pivots) != 1:
        raise ValueError("unknown pivotal structure for local-move profile")
    two_three = spherical_weighted_two_three_residuals(associator, pivots[0])
    one_four = spherical_one_four_residuals(associator, pivots[0])
    return LocalMoveProfile(
        (associator_key, pivotal_sign),
        len(two_three),
        len(one_four),
        all(value == 0 for value in two_three),
        all(value == 0 for value in one_four),
    )


def local_move_profile(orbit: RibbonOrbit) -> LocalMoveProfile:
    orbit = _canonical_orbit(orbit)
    return _local_move_profile(orbit.associator_key, orbit.pivotal_sign)
