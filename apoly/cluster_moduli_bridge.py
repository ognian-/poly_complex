"""Exact finite cluster/tropical/moduli comparisons for Work 71.

The module keeps five different objects separate:

* the fourteen triangulations of a labelled convex hexagon;
* the fourteen type-``A3`` clusters of its nine diagonals;
* the fourteen cyclic-planar trivalent tree types in positive tropical
  ``Gr(2,6)``;
* all 105 labelled trivalent tree types in full tropical ``Gr(2,6)``; and
* the complete nine-dimensional quotient ambient Groebner fan.

Only the first four finite combinatorial sets are enumerated.  Representative
exact Pluecker initial forms exhibit a positive tropical weight, a non-positive
full-tropical weight, and a non-tropical Groebner-ambient weight.  No count of
all Groebner cones or initial ideals is asserted.

For the moduli comparison, marking ``i`` labels the polygon side from vertex
``i`` to ``i+1``.  This explicit one-step convention identifies a polygon
diagonal with the circular split of the side labels that it cuts off.  The
chosen real chamber has cyclic marking order ``0,1,...,5`` and the fixed
complex chart

``(infinity, 0, 1, u, v, w)``.

All fifteen retain-four maps are computed by the Work-65 cross-ratio
convention.  Their compact boundary behavior is classified combinatorially by
restricting stable splits.  Kapranov's Chow-quotient and stable-forgetful-map
statements remain imported source contracts; they are not reproved here.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from typing import Iterable, Sequence

import sympy as sp

from .secondary import (
    chords_cross,
    triangulation_diagonals,
    triangulations_convex_ngon,
)


__all__ = [
    "HEXAGON_LABELS",
    "CHART_SYMBOLS",
    "TrivalentTreeType",
    "ClusterTreeRow",
    "ClusterTropicalCertificate",
    "InitialFormRecord",
    "InitialFormPanel",
    "FanSeparationCertificate",
    "AssociahedralFace",
    "RealChamberFacePosetCertificate",
    "BoundaryStratumImage",
    "ForgetfulMapCertificate",
    "ForgetfulFamilyCertificate",
    "FactorizationFailure",
    "IntertwiningObstructionCertificate",
    "Work71BridgeCertificate",
    "canonical_split",
    "all_nontrivial_splits",
    "splits_compatible",
    "hexagon_diagonals",
    "diagonal_to_split",
    "split_to_diagonal",
    "is_cyclic_split",
    "cluster_from_triangulation",
    "all_trivalent_tree_types",
    "positive_trivalent_tree_types",
    "cluster_tropical_certificate",
    "tree_weight_vector",
    "initial_form_panel_for_tree",
    "generic_groebner_weight_vector",
    "fan_separation_certificate",
    "associahedral_faces",
    "real_chamber_face_poset_certificate",
    "fixed_six_point_chart",
    "forgetful_cross_ratio",
    "forgetful_map_certificates",
    "forgetful_family_certificate",
    "work55_potential_expressions",
    "intertwining_obstruction_certificate",
    "work71_bridge_certificate",
]


HEXAGON_LABELS = tuple(range(6))
CHART_SYMBOLS = sp.symbols("u v w")
U, V, W = CHART_SYMBOLS
PLUCKER_PAIRS = tuple(combinations(HEXAGON_LABELS, 2))
PLUCKER_QUADRUPLES = tuple(combinations(HEXAGON_LABELS, 4))
PLUCKER_COEFFICIENTS = (1, -1, 1)

_OPEN_INTERVAL = "open-real-chamber-(1,infinity)"
_BOUNDARY_ZERO = "lambda=0"
_BOUNDARY_ONE = "lambda=1"
_BOUNDARY_INFINITY = "lambda=infinity"


def _exact_int(value: object, name: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{name} must be an exact integer")
    return value


def _label_tuple(values: Iterable[int], *, universe: Sequence[int]) -> tuple[int, ...]:
    if isinstance(values, (str, bytes)):
        raise TypeError("a split side must be an iterable of exact labels")
    result = tuple(values)
    if any(type(value) is not int for value in result):
        raise TypeError("split labels must be exact integers")
    if len(result) != len(set(result)):
        raise ValueError("split labels must be distinct")
    if not set(result) <= set(universe):
        raise ValueError("split labels lie outside the declared universe")
    return tuple(sorted(result))


def canonical_split(side: Iterable[int],
                    universe: Sequence[int] = HEXAGON_LABELS) -> tuple[int, ...]:
    """Canonical representative of a stable unordered bipartition.

    The shorter side is selected; for an equal split the lexicographically
    smaller side is selected.  Both sides must contain at least two labels.
    """

    labels = _label_tuple(universe, universe=universe)
    if len(labels) != len(set(labels)) or len(labels) < 4:
        raise ValueError("a stable split universe needs at least four labels")
    first = _label_tuple(side, universe=labels)
    second = tuple(label for label in labels if label not in set(first))
    if len(first) < 2 or len(second) < 2:
        raise ValueError("both sides of a stable split need at least two labels")
    if len(first) < len(second):
        return first
    if len(second) < len(first):
        return second
    return min(first, second)


def all_nontrivial_splits() -> tuple[tuple[int, ...], ...]:
    """All 25 nontrivial splits of six labelled leaves."""

    return tuple(sorted({
        canonical_split(side)
        for size in range(2, 5)
        for side in combinations(HEXAGON_LABELS, size)
    }))


def _split_sides(split: Sequence[int],
                 universe: Sequence[int] = HEXAGON_LABELS) \
        -> tuple[set[int], set[int]]:
    first = set(canonical_split(split, universe))
    return first, set(universe) - first


def splits_compatible(first: Sequence[int], second: Sequence[int],
                      universe: Sequence[int] = HEXAGON_LABELS) -> bool:
    """Buneman compatibility of two unordered splits."""

    a, ac = _split_sides(first, universe)
    b, bc = _split_sides(second, universe)
    return any(not intersection for intersection in (
        a & b, a & bc, ac & b, ac & bc,
    ))


def hexagon_diagonals() -> tuple[tuple[int, int], ...]:
    return tuple(
        (left, right)
        for left, right in combinations(HEXAGON_LABELS, 2)
        if right != left + 1 and (left, right) != (0, 5)
    )


def _canonical_diagonal(diagonal: Sequence[int]) -> tuple[int, int]:
    if isinstance(diagonal, (str, bytes)) or len(diagonal) != 2:
        raise ValueError("a diagonal needs two endpoint labels")
    if any(type(value) is not int for value in diagonal):
        raise TypeError("diagonal endpoints must be exact integers")
    result = tuple(sorted(diagonal))
    if result not in hexagon_diagonals():
        raise ValueError("the endpoints do not define a hexagon diagonal")
    return result  # type: ignore[return-value]


def diagonal_to_split(diagonal: Sequence[int]) -> tuple[int, ...]:
    """Map a vertex diagonal to its circular split of boundary-side labels."""

    left, right = _canonical_diagonal(diagonal)
    return canonical_split(range(left, right))


def split_to_diagonal(split: Sequence[int]) -> tuple[int, int]:
    canonical = canonical_split(split)
    matches = tuple(
        diagonal for diagonal in hexagon_diagonals()
        if diagonal_to_split(diagonal) == canonical
    )
    if len(matches) != 1:
        raise ValueError("the split is not cyclic for the fixed hexagon order")
    return matches[0]


def is_cyclic_split(split: Sequence[int]) -> bool:
    try:
        split_to_diagonal(split)
    except (TypeError, ValueError):
        return False
    return True


def _canonical_triangulation(triangulation: Sequence[Sequence[int]]) \
        -> tuple[tuple[int, int, int], ...]:
    if isinstance(triangulation, (str, bytes)):
        raise TypeError("a triangulation must be an exact triangle sequence")
    result = []
    for triangle in triangulation:
        if isinstance(triangle, (str, bytes)) or len(triangle) != 3:
            raise ValueError("each triangle needs three labels")
        if any(type(value) is not int for value in triangle):
            raise TypeError("triangle labels must be exact integers")
        canonical = tuple(sorted(triangle))
        if len(set(canonical)) != 3 or not set(canonical) <= set(HEXAGON_LABELS):
            raise ValueError("triangle labels must be three distinct hexagon vertices")
        result.append(canonical)
    canonical_result = tuple(sorted(result))
    if canonical_result not in tuple(triangulations_convex_ngon(6)):
        raise ValueError("the triangles do not form a complete hexagon triangulation")
    return canonical_result


def cluster_from_triangulation(
    triangulation: Sequence[Sequence[int]],
) -> tuple[tuple[int, int], ...]:
    canonical = _canonical_triangulation(triangulation)
    return tuple(sorted(triangulation_diagonals(canonical, 6)))


@dataclass(frozen=True)
class TrivalentTreeType:
    """A labelled unrooted trivalent tree encoded by its three splits."""

    splits: tuple[tuple[int, ...], ...]

    def __post_init__(self) -> None:
        if type(self.splits) is not tuple or len(self.splits) != 3:
            raise ValueError("a six-leaf trivalent tree needs exactly three splits")
        canonical = tuple(sorted(canonical_split(split) for split in self.splits))
        if canonical != self.splits or len(set(canonical)) != 3:
            raise ValueError("tree splits must be distinct and canonically ordered")
        if not all(splits_compatible(left, right)
                   for left, right in combinations(canonical, 2)):
            raise ValueError("tree splits must be pairwise compatible")

    @property
    def cyclic_planar(self) -> bool:
        return all(is_cyclic_split(split) for split in self.splits)


@lru_cache(maxsize=1)
def all_trivalent_tree_types() -> tuple[TrivalentTreeType, ...]:
    result = tuple(
        TrivalentTreeType(tuple(candidate))
        for candidate in combinations(all_nontrivial_splits(), 3)
        if all(splits_compatible(left, right)
               for left, right in combinations(candidate, 2))
    )
    if len(result) != 105:
        raise AssertionError("the six-leaf trivalent-tree census must have size 105")
    return result


@lru_cache(maxsize=1)
def positive_trivalent_tree_types() -> tuple[TrivalentTreeType, ...]:
    result = tuple(tree for tree in all_trivalent_tree_types()
                   if tree.cyclic_planar)
    if len(result) != 14:
        raise AssertionError("the cyclic-planar tree census must have size 14")
    return result


def _tree_from_cluster(cluster: Sequence[Sequence[int]]) -> TrivalentTreeType:
    if isinstance(cluster, (str, bytes)) or len(cluster) != 3:
        raise ValueError("an A3 cluster needs exactly three diagonals")
    diagonals = tuple(sorted(_canonical_diagonal(item) for item in cluster))
    if len(set(diagonals)) != 3:
        raise ValueError("cluster diagonals must be distinct")
    if any(chords_cross(left, right)
           for left, right in combinations(diagonals, 2)):
        raise ValueError("cluster diagonals must be pairwise noncrossing")
    return TrivalentTreeType(tuple(sorted(
        diagonal_to_split(diagonal) for diagonal in diagonals
    )))


@dataclass(frozen=True)
class ClusterTreeRow:
    index: int
    triangulation: tuple[tuple[int, int, int], ...]
    cluster: tuple[tuple[int, int], ...]
    tree: TrivalentTreeType

    def __post_init__(self) -> None:
        _exact_int(self.index, "row index")
        if type(self.triangulation) is not tuple or type(self.cluster) is not tuple:
            raise TypeError("triangulation and cluster rows must be immutable tuples")
        if not isinstance(self.tree, TrivalentTreeType):
            raise TypeError("a cluster row needs a TrivalentTreeType")


@dataclass(frozen=True)
class ClusterTropicalCertificate:
    rows: tuple[ClusterTreeRow, ...]
    all_tree_types: tuple[TrivalentTreeType, ...]
    positive_tree_types: tuple[TrivalentTreeType, ...]
    leaf_label_convention: str

    def verifies(self) -> bool:
        return self == _build_cluster_tropical_certificate()


@lru_cache(maxsize=1)
def _build_cluster_tropical_certificate() -> ClusterTropicalCertificate:
    triangulations = tuple(triangulations_convex_ngon(6))
    rows = tuple(
        ClusterTreeRow(
            index,
            triangulation,
            cluster_from_triangulation(triangulation),
            _tree_from_cluster(cluster_from_triangulation(triangulation)),
        )
        for index, triangulation in enumerate(triangulations)
    )
    result = ClusterTropicalCertificate(
        rows=rows,
        all_tree_types=all_trivalent_tree_types(),
        positive_tree_types=positive_trivalent_tree_types(),
        leaf_label_convention=(
            "marking i labels the boundary side from polygon vertex i to i+1"
        ),
    )
    if (
        len(rows) != 14
        or len({row.triangulation for row in rows}) != 14
        or len({row.cluster for row in rows}) != 14
        or {row.tree for row in rows} != set(result.positive_tree_types)
    ):
        raise AssertionError("the triangulation/cluster/positive-tree maps are not bijective")
    return result


def cluster_tropical_certificate() -> ClusterTropicalCertificate:
    return _build_cluster_tropical_certificate()


def _separates(split: Sequence[int], left: int, right: int) -> bool:
    side = set(canonical_split(split))
    return (left in side) != (right in side)


def tree_weight_vector(tree: TrivalentTreeType) \
        -> tuple[tuple[tuple[int, int], int], ...]:
    """An exact tropical Pluecker weight: minus a positive tree metric."""

    if not isinstance(tree, TrivalentTreeType):
        raise TypeError("tree weights require a TrivalentTreeType")
    split_lengths = tuple(1 << index for index in range(3))
    return tuple(
        (pair, -sum(
            length for split, length in zip(tree.splits, split_lengths)
            if _separates(split, *pair)
        ))
        for pair in PLUCKER_PAIRS
    )


def generic_groebner_weight_vector() \
        -> tuple[tuple[tuple[int, int], int], ...]:
    """A generic exact ambient weight; it is deliberately not tropical."""

    return tuple((pair, 1 << index)
                 for index, pair in enumerate(PLUCKER_PAIRS))


def _validate_weight_vector(
    weight_vector: Sequence[tuple[Sequence[int], int]],
) -> tuple[tuple[tuple[int, int], int], ...]:
    if type(weight_vector) is not tuple or len(weight_vector) != 15:
        raise ValueError("a Gr(2,6) weight vector needs all fifteen p_ij entries")
    result = []
    for item in weight_vector:
        if type(item) is not tuple or len(item) != 2:
            raise TypeError("weight entries must be immutable (pair,value) tuples")
        pair = tuple(item[0])
        if (len(pair) != 2 or any(type(value) is not int for value in pair)
                or tuple(sorted(pair)) != pair or pair not in PLUCKER_PAIRS):
            raise ValueError("weight coordinates must be canonical Pluecker pairs")
        value = _exact_int(item[1], "Pluecker weight")
        result.append((pair, value))
    canonical = tuple(result)
    if tuple(pair for pair, _value in canonical) != PLUCKER_PAIRS:
        raise ValueError("weight coordinates must occur once in lexicographic order")
    return canonical


@dataclass(frozen=True)
class InitialFormRecord:
    quadruple: tuple[int, int, int, int]
    terms: tuple[tuple[tuple[int, int], tuple[int, int]], ...]
    coefficients: tuple[int, int, int]
    term_weights: tuple[int, int, int]
    minimum_indices: tuple[int, ...]

    def __post_init__(self) -> None:
        if type(self.quadruple) is not tuple or self.quadruple not in PLUCKER_QUADRUPLES:
            raise ValueError("an initial-form record needs a canonical quadruple")
        if type(self.terms) is not tuple or len(self.terms) != 3:
            raise ValueError("a Pluecker quadric needs three terms")
        if self.coefficients != PLUCKER_COEFFICIENTS:
            raise ValueError("the Pluecker sign convention is (+,-,+)")
        if type(self.term_weights) is not tuple or any(
                type(value) is not int for value in self.term_weights):
            raise TypeError("initial term weights must be exact integers")
        if (type(self.minimum_indices) is not tuple
                or not self.minimum_indices
                or any(type(value) is not int or value not in range(3)
                       for value in self.minimum_indices)):
            raise ValueError("minimum indices must be a nonempty exact tuple")

    @property
    def is_tropical(self) -> bool:
        return len(self.minimum_indices) >= 2

    @property
    def is_positive(self) -> bool:
        return self.is_tropical and {
            self.coefficients[index] > 0 for index in self.minimum_indices
        } == {False, True}


def _initial_forms(weight_vector: Sequence[tuple[Sequence[int], int]]) \
        -> tuple[InitialFormRecord, ...]:
    canonical = _validate_weight_vector(weight_vector)
    weights = dict(canonical)
    result = []
    for quadruple in PLUCKER_QUADRUPLES:
        i, j, k, ell = quadruple
        terms = (
            ((i, j), (k, ell)),
            ((i, k), (j, ell)),
            ((i, ell), (j, k)),
        )
        term_weights = tuple(weights[left] + weights[right]
                             for left, right in terms)
        minimum = min(term_weights)
        result.append(InitialFormRecord(
            quadruple,
            terms,
            PLUCKER_COEFFICIENTS,
            term_weights,
            tuple(index for index, value in enumerate(term_weights)
                  if value == minimum),
        ))
    return tuple(result)


@dataclass(frozen=True)
class InitialFormPanel:
    label: str
    tree: TrivalentTreeType | None
    weight_vector: tuple[tuple[tuple[int, int], int], ...]
    forms: tuple[InitialFormRecord, ...]
    tropical: bool
    positive_tropical: bool
    groebner_ambient: bool

    def __post_init__(self) -> None:
        if type(self.label) is not str or not self.label:
            raise TypeError("an initial-form panel needs a nonempty label")
        _validate_weight_vector(self.weight_vector)
        if type(self.forms) is not tuple or len(self.forms) != 15:
            raise ValueError("a panel must retain all fifteen Pluecker quadrics")
        if any(type(flag) is not bool for flag in (
                self.tropical, self.positive_tropical, self.groebner_ambient)):
            raise TypeError("initial-form classifications must be booleans")

    def verifies(self) -> bool:
        expected_forms = _initial_forms(self.weight_vector)
        expected_tropical = all(form.is_tropical for form in expected_forms)
        expected_positive = expected_tropical and all(
            form.is_positive for form in expected_forms
        )
        if self.tree is not None:
            if self.weight_vector != tree_weight_vector(self.tree):
                return False
            expected_label = (
                "positive-cyclic-tree" if self.tree.cyclic_planar
                else "full-tropical-nonplanar-tree"
            )
        else:
            if self.weight_vector != generic_groebner_weight_vector():
                return False
            expected_label = "generic-full-groebner-ambient"
        return (
            self.label == expected_label
            and self.forms == expected_forms
            and self.tropical == expected_tropical
            and self.positive_tropical == expected_positive
            and self.groebner_ambient
        )


def initial_form_panel_for_tree(tree: TrivalentTreeType) -> InitialFormPanel:
    weights = tree_weight_vector(tree)
    forms = _initial_forms(weights)
    return InitialFormPanel(
        label=("positive-cyclic-tree" if tree.cyclic_planar
               else "full-tropical-nonplanar-tree"),
        tree=tree,
        weight_vector=weights,
        forms=forms,
        tropical=all(form.is_tropical for form in forms),
        positive_tropical=all(form.is_positive for form in forms),
        groebner_ambient=True,
    )


def _generic_initial_form_panel() -> InitialFormPanel:
    weights = generic_groebner_weight_vector()
    forms = _initial_forms(weights)
    return InitialFormPanel(
        label="generic-full-groebner-ambient",
        tree=None,
        weight_vector=weights,
        forms=forms,
        tropical=all(form.is_tropical for form in forms),
        positive_tropical=all(form.is_positive for form in forms),
        groebner_ambient=True,
    )


@dataclass(frozen=True)
class FanSeparationCertificate:
    split_ray_count: int
    full_tropical_tree_count: int
    positive_tropical_tree_count: int
    reduced_tropical_dimension: int
    reduced_groebner_ambient_dimension: int
    positive_panel: InitialFormPanel
    nonplanar_tropical_panel: InitialFormPanel
    generic_groebner_panel: InitialFormPanel
    full_groebner_fan_enumerated: bool
    imported_contracts: tuple[str, ...]

    def verifies(self) -> bool:
        return self == _build_fan_separation_certificate() and all(
            panel.verifies() for panel in (
                self.positive_panel,
                self.nonplanar_tropical_panel,
                self.generic_groebner_panel,
            )
        )


@lru_cache(maxsize=1)
def _build_fan_separation_certificate() -> FanSeparationCertificate:
    positive = positive_trivalent_tree_types()[0]
    nonplanar = next(tree for tree in all_trivalent_tree_types()
                     if not tree.cyclic_planar)
    return FanSeparationCertificate(
        split_ray_count=len(all_nontrivial_splits()),
        full_tropical_tree_count=len(all_trivalent_tree_types()),
        positive_tropical_tree_count=len(positive_trivalent_tree_types()),
        reduced_tropical_dimension=3,
        reduced_groebner_ambient_dimension=9,
        positive_panel=initial_form_panel_for_tree(positive),
        nonplanar_tropical_panel=initial_form_panel_for_tree(nonplanar),
        generic_groebner_panel=_generic_initial_form_panel(),
        full_groebner_fan_enumerated=False,
        imported_contracts=(
            "Speyer-Sturmfels: tropical Gr(2,6) is the tree fan and a Groebner subfan",
            "Speyer-Williams: positive tropical Gr(2,6) is the cyclic-planar subfan",
        ),
    )


def fan_separation_certificate() -> FanSeparationCertificate:
    return _build_fan_separation_certificate()


@dataclass(frozen=True)
class AssociahedralFace:
    fixed_diagonals: tuple[tuple[int, int], ...]
    dimension: int
    vertex_indices: tuple[int, ...]

    def __post_init__(self) -> None:
        if type(self.fixed_diagonals) is not tuple:
            raise TypeError("fixed diagonals must be an immutable tuple")
        if any(_canonical_diagonal(item) != item for item in self.fixed_diagonals):
            raise ValueError("face diagonals must be canonical")
        if tuple(sorted(self.fixed_diagonals)) != self.fixed_diagonals:
            raise ValueError("face diagonals must be sorted")
        if self.dimension != 3 - len(self.fixed_diagonals):
            raise ValueError("associahedral face dimension must be 3-codimension")
        if type(self.vertex_indices) is not tuple or any(
                type(index) is not int for index in self.vertex_indices):
            raise TypeError("face vertices must be exact indices")


@lru_cache(maxsize=1)
def associahedral_faces() -> tuple[AssociahedralFace, ...]:
    clusters = tuple(row.cluster for row in cluster_tropical_certificate().rows)
    fixed_sets = {
        tuple(subset)
        for cluster in clusters
        for size in range(4)
        for subset in combinations(cluster, size)
    }
    result = tuple(
        AssociahedralFace(
            fixed,
            3 - len(fixed),
            tuple(index for index, cluster in enumerate(clusters)
                  if set(fixed) <= set(cluster)),
        )
        for fixed in sorted(fixed_sets, key=lambda item: (len(item), item))
    )
    if len(result) != 45 or Counter(face.dimension for face in result) \
            != Counter({0: 14, 1: 21, 2: 9, 3: 1}):
        raise AssertionError("the nonempty associahedron face census is incorrect")
    return result


def _face_covers() -> tuple[tuple[int, int], ...]:
    faces = associahedral_faces()
    result = []
    for lower_index, lower in enumerate(faces):
        for upper_index, upper in enumerate(faces):
            if (upper.dimension == lower.dimension + 1
                    and set(lower.fixed_diagonals)
                    > set(upper.fixed_diagonals)):
                result.append((lower_index, upper_index))
    return tuple(result)


@dataclass(frozen=True)
class RealChamberFacePosetCertificate:
    index_n: int
    selected_closed_chambers: int
    whole_real_chamber_count: int
    faces: tuple[AssociahedralFace, ...]
    cover_relations: tuple[tuple[int, int], ...]
    augmented_f_vector: tuple[int, int, int, int, int]
    chamber_to_polytope_map: tuple[
        tuple[tuple[tuple[int, int], ...], tuple[tuple[int, int], ...]], ...
    ]
    whole_real_space_identified_with_polytope: bool
    imported_source_contract: str

    def verifies(self) -> bool:
        return self == _build_real_chamber_certificate()


@lru_cache(maxsize=1)
def _build_real_chamber_certificate() -> RealChamberFacePosetCertificate:
    faces = associahedral_faces()
    return RealChamberFacePosetCertificate(
        index_n=6,
        selected_closed_chambers=1,
        whole_real_chamber_count=60,
        faces=faces,
        cover_relations=_face_covers(),
        augmented_f_vector=(1, 14, 21, 9, 1),
        chamber_to_polytope_map=tuple(
            (face.fixed_diagonals, face.fixed_diagonals) for face in faces
        ),
        whole_real_space_identified_with_polytope=False,
        imported_source_contract=(
            "Devadoss: one closed Mbar_(0,6)(R) chamber has the associahedral "
            "face poset; the whole real space has 60 chambers"
        ),
    )


def real_chamber_face_poset_certificate() -> RealChamberFacePosetCertificate:
    return _build_real_chamber_certificate()


def fixed_six_point_chart() -> tuple[tuple[sp.Expr, sp.Expr], ...]:
    """The ordered chart ``(infinity,0,1,u,v,w)`` on ``M_(0,6)``."""

    return (
        (sp.Integer(1), sp.Integer(0)),
        (sp.Integer(0), sp.Integer(1)),
        (sp.Integer(1), sp.Integer(1)),
        (U, sp.Integer(1)),
        (V, sp.Integer(1)),
        (W, sp.Integer(1)),
    )


def _validate_retained(retained: Sequence[int]) -> tuple[int, int, int, int]:
    if isinstance(retained, (str, bytes)) or len(retained) != 4:
        raise ValueError("a retain-four map needs exactly four marking labels")
    if any(type(value) is not int for value in retained):
        raise TypeError("retained marking labels must be exact integers")
    result = tuple(retained)
    if result != tuple(sorted(result)) or len(set(result)) != 4 \
            or not set(result) <= set(HEXAGON_LABELS):
        raise ValueError("retained labels must be four distinct increasing labels in 0..5")
    return result  # type: ignore[return-value]


def _chart_minor(left: int, right: int) -> sp.Expr:
    columns = fixed_six_point_chart()
    first, second = columns[left], columns[right]
    return sp.expand(first[0] * second[1] - second[0] * first[1])


def forgetful_cross_ratio(retained: Sequence[int]) -> sp.Expr:
    """Cross ratio after retaining four increasing labels.

    For ``a<b<c<d`` the Work-65 convention is
    ``p_ac*p_bd/(p_ad*p_bc)``.
    """

    a, b, c, d = _validate_retained(retained)
    denominator = _chart_minor(a, d) * _chart_minor(b, c)
    if denominator == 0:
        raise ZeroDivisionError("the retained chart has a zero cross-ratio denominator")
    return sp.cancel(
        _chart_minor(a, c) * _chart_minor(b, d) / denominator
    )


def _restricted_partition(
    fixed_diagonals: Sequence[Sequence[int]],
    retained: tuple[int, int, int, int],
) -> tuple[int, ...] | None:
    partitions = set()
    for diagonal in fixed_diagonals:
        global_side = set(diagonal_to_split(diagonal))
        side = tuple(label for label in retained if label in global_side)
        if len(side) == 2:
            partitions.add(canonical_split(side, retained))
    if len(partitions) > 1:
        raise AssertionError("compatible source splits induced incompatible Mbar_(0,4) boundaries")
    return next(iter(partitions)) if partitions else None


def _partition_boundary_point(partition: Sequence[int],
                              retained: tuple[int, int, int, int]) -> str:
    side = set(canonical_split(partition, retained))
    a, b, c, d = retained
    if side in ({a, b}, {c, d}):
        return _BOUNDARY_ONE
    if side in ({a, c}, {b, d}):
        return _BOUNDARY_ZERO
    if side in ({a, d}, {b, c}):
        return _BOUNDARY_INFINITY
    raise AssertionError("a 2+2 partition did not match an Mbar_(0,4) boundary")


@dataclass(frozen=True)
class BoundaryStratumImage:
    fixed_diagonals: tuple[tuple[int, int], ...]
    source_dimension: int
    target_locus: str
    retained_partition: tuple[int, ...]

    def __post_init__(self) -> None:
        if type(self.fixed_diagonals) is not tuple:
            raise TypeError("a stratum key must be immutable")
        if type(self.source_dimension) is not int or self.source_dimension not in range(4):
            raise ValueError("source stratum dimension must lie in 0..3")
        if self.target_locus not in {
            _OPEN_INTERVAL, _BOUNDARY_ZERO, _BOUNDARY_ONE,
            _BOUNDARY_INFINITY,
        }:
            raise ValueError("unknown Mbar_(0,4) target locus")
        if type(self.retained_partition) is not tuple:
            raise TypeError("a retained partition must be immutable")


@dataclass(frozen=True)
class ForgetfulMapCertificate:
    retained: tuple[int, int, int, int]
    formula: sp.Expr
    stratum_images: tuple[BoundaryStratumImage, ...]
    open_complex_map: str
    compact_complex_map: str
    selected_real_chamber_image: str

    def __post_init__(self) -> None:
        _validate_retained(self.retained)
        if not isinstance(self.formula, sp.Expr):
            raise TypeError("a forgetful formula must be an exact SymPy expression")
        if type(self.stratum_images) is not tuple or len(self.stratum_images) != 45:
            raise ValueError("every retain-four map must classify all 45 nonempty strata")
        for field in (self.open_complex_map, self.compact_complex_map,
                      self.selected_real_chamber_image):
            if type(field) is not str or not field:
                raise TypeError("forgetful-map locus tags must be nonempty strings")

    def verifies(self) -> bool:
        return self == _build_forgetful_map(self.retained)


@lru_cache(maxsize=None)
def _build_forgetful_map(
    retained: tuple[int, int, int, int],
) -> ForgetfulMapCertificate:
    retained = _validate_retained(retained)
    images = []
    for face in associahedral_faces():
        partition = _restricted_partition(face.fixed_diagonals, retained)
        locus = (_OPEN_INTERVAL if partition is None
                 else _partition_boundary_point(partition, retained))
        images.append(BoundaryStratumImage(
            fixed_diagonals=face.fixed_diagonals,
            source_dimension=face.dimension,
            target_locus=locus,
            retained_partition=tuple() if partition is None else partition,
        ))
    result = ForgetfulMapCertificate(
        retained=retained,
        formula=forgetful_cross_ratio(retained),
        stratum_images=tuple(images),
        open_complex_map="M_(0,6)(C) -> M_(0,4)(C)",
        compact_complex_map="Mbar_(0,6)(C) -> Mbar_(0,4)(C) [imported stable extension]",
        selected_real_chamber_image="closed real Mbar_(0,4) chamber [1,infinity]",
    )
    loci = Counter(item.target_locus for item in images)
    if (_BOUNDARY_ZERO in loci or loci[_BOUNDARY_ONE] == 0
            or loci[_BOUNDARY_INFINITY] == 0 or loci[_OPEN_INTERVAL] == 0):
        raise AssertionError("the cyclic real chamber has the wrong retain-four boundary image")
    return result


@lru_cache(maxsize=1)
def forgetful_map_certificates() -> tuple[ForgetfulMapCertificate, ...]:
    return tuple(_build_forgetful_map(retained)
                 for retained in combinations(HEXAGON_LABELS, 4))


@dataclass(frozen=True)
class ForgetfulFamilyCertificate:
    chart: tuple[tuple[sp.Expr, sp.Expr], ...]
    maps: tuple[ForgetfulMapCertificate, ...]
    chamber: RealChamberFacePosetCertificate
    kapranov_chow_contract_imported: bool
    stable_forgetful_extension_imported: bool
    real_chamber_is_whole_space: bool
    source_target_boundary: tuple[str, ...]

    def verifies(self) -> bool:
        return (
            self == _build_forgetful_family()
            and self.chamber.verifies()
            and all(item.verifies() for item in self.maps)
        )


@lru_cache(maxsize=1)
def _build_forgetful_family() -> ForgetfulFamilyCertificate:
    return ForgetfulFamilyCertificate(
        chart=fixed_six_point_chart(),
        maps=forgetful_map_certificates(),
        chamber=real_chamber_face_poset_certificate(),
        kapranov_chow_contract_imported=True,
        stable_forgetful_extension_imported=True,
        real_chamber_is_whole_space=False,
        source_target_boundary=(
            "complex open M_(0,6) and M_(0,4) are used for formulas",
            "complex compact Mbar spaces are used for stable boundary maps",
            "one real closed chamber is used only for its finite face poset",
            "Kapranov's Chow-quotient isomorphism is an imported contract",
        ),
    )


def forgetful_family_certificate() -> ForgetfulFamilyCertificate:
    return _build_forgetful_family()


def _work55_signatures() -> tuple[tuple[int, int, int, int], ...]:
    monomial_exponents = ((0, 0), (1, 0), (0, 1), (1, 1))
    result = []
    for triangulation in triangulations_convex_ngon(6):
        counts = Counter(
            (int(1 in triangle), int(2 in triangle))
            for triangle in triangulation
        )
        result.append(tuple(counts[exponent] for exponent in monomial_exponents))
    return tuple(result)


def work55_potential_expressions() -> tuple[sp.Expr, ...]:
    """Work-55 potentials under the declared trial substitution ``a=u,b=v``."""

    return tuple(sp.expand(c0 + ca * U + cb * V + cab * U * V)
                 for c0, ca, cb, cab in _work55_signatures())


@dataclass(frozen=True)
class FactorizationFailure:
    retained: tuple[int, int, int, int]
    triangulation_index: int
    variable_pair: tuple[str, str]
    jacobian_minor: sp.Expr

    def __post_init__(self) -> None:
        _validate_retained(self.retained)
        if type(self.triangulation_index) is not int \
                or self.triangulation_index not in range(14):
            raise ValueError("a factorization witness needs a triangulation index")
        if (type(self.variable_pair) is not tuple or len(self.variable_pair) != 2
                or any(value not in {"u", "v", "w"} for value in self.variable_pair)):
            raise ValueError("a factorization witness needs two chart variables")
        if not isinstance(self.jacobian_minor, sp.Expr) or self.jacobian_minor == 0:
            raise ValueError("a factorization obstruction must be a nonzero exact expression")


def _first_factorization_failure(retained: tuple[int, int, int, int],
                                 triangulation_index: int,
                                 potential: sp.Expr) -> FactorizationFailure:
    coordinate = forgetful_cross_ratio(retained)
    for left, right in combinations(CHART_SYMBOLS, 2):
        minor = sp.factor(
            sp.diff(potential, left) * sp.diff(coordinate, right)
            - sp.diff(potential, right) * sp.diff(coordinate, left)
        )
        if minor != 0:
            return FactorizationFailure(
                retained,
                triangulation_index,
                (str(left), str(right)),
                minor,
            )
    raise AssertionError("a Work-55 potential unexpectedly factors through one cross ratio")


@dataclass(frozen=True)
class IntertwiningObstructionCertificate:
    declared_trial_substitution: str
    factorization_failures: tuple[FactorizationFailure, ...]
    specialized_work55_values: tuple[int, ...]
    selected_real_chamber_pi1_rank: int
    work65_generator: str
    work65_projective_matrix: tuple[tuple[int, int], tuple[int, int]]
    work65_generator_nontrivial: bool
    genuine_intertwiners: tuple[str, ...]
    obstruction_codes: tuple[str, ...]
    exact_nonclaim: str

    def verifies(self) -> bool:
        return self == _build_intertwining_obstruction()


@lru_cache(maxsize=1)
def _build_intertwining_obstruction() -> IntertwiningObstructionCertificate:
    # Import locally: the finite cluster/moduli layer stays usable without
    # importing the braid/monodromy machinery until this final comparison.
    from . import realization_monodromy as rm

    potentials = work55_potential_expressions()
    failures = tuple(
        _first_factorization_failure(retained, index, potential)
        for retained in combinations(HEXAGON_LABELS, 4)
        for index, potential in enumerate(potentials)
    )
    specialized = tuple(
        c0 + 2 * ca + 5 * cb + 10 * cab
        for c0, ca, cb, cab in _work55_signatures()
    )
    separator = rm.equal_phi_separator()
    return IntertwiningObstructionCertificate(
        declared_trial_substitution="a=u, b=v on the fixed six-point chart",
        factorization_failures=failures,
        specialized_work55_values=specialized,
        selected_real_chamber_pi1_rank=0,
        work65_generator="gamma_0",
        work65_projective_matrix=separator.projective_matrix,
        work65_generator_nontrivial=separator.refinement_changed,
        genuine_intertwiners=tuple(),
        obstruction_codes=(
            "none-of-210-map-potential-pairs-factors-through-one-cross-ratio",
            "selected-real-associahedral-chamber-is-contractible",
            "work65-gamma0-monodromy-is-nontrivial-on-projective-H1",
            "work55-scalar-filtration-and-work65-local-system-have-different-types",
        ),
        exact_nonclaim=(
            "The Jacobian minors rule out only the declared chart factorization. "
            "Restriction to the selected contractible real chamber has trivial "
            "monodromy and therefore cannot witness the global gamma_0 action; "
            "it does not rule out a morphism between restricted local systems or "
            "pullback along the full complex forgetful morphism."
        ),
    )


def intertwining_obstruction_certificate() \
        -> IntertwiningObstructionCertificate:
    return _build_intertwining_obstruction()


@dataclass(frozen=True)
class Work71BridgeCertificate:
    cluster_tropical: ClusterTropicalCertificate
    fan_separation: FanSeparationCertificate
    real_chamber: RealChamberFacePosetCertificate
    forgetful_family: ForgetfulFamilyCertificate
    obstruction: IntertwiningObstructionCertificate
    imported_claims: tuple[str, ...]
    exact_nonclaims: tuple[str, ...]

    def verifies(self) -> bool:
        return (
            self == _build_work71_bridge_certificate()
            and self.cluster_tropical.verifies()
            and self.fan_separation.verifies()
            and self.real_chamber.verifies()
            and self.forgetful_family.verifies()
            and self.obstruction.verifies()
        )


@lru_cache(maxsize=1)
def _build_work71_bridge_certificate() -> Work71BridgeCertificate:
    return Work71BridgeCertificate(
        cluster_tropical=cluster_tropical_certificate(),
        fan_separation=fan_separation_certificate(),
        real_chamber=real_chamber_face_poset_certificate(),
        forgetful_family=forgetful_family_certificate(),
        obstruction=intertwining_obstruction_certificate(),
        imported_claims=(
            "Speyer-Sturmfels tree-fan theorem",
            "Speyer-Williams positive tropical associahedral theorem",
            "Devadoss one-real-chamber face-poset theorem",
            "Kapranov complex Chow-quotient theorem",
            "stable retain-four forgetful morphisms on Mbar_(0,n)",
        ),
        exact_nonclaims=(
            "the full Groebner fan is not enumerated or identified with the associahedron",
            "the whole real Mbar_(0,6)(R) is not one polytope",
            "GKZ height coordinates are not cross ratios",
            "M_(0,4) is not a fixed-surface Fock-Goncharov X-moduli space",
            "no Work-55 filtration/Work-65 monodromy intertwiner is constructed",
            "restricted local-system morphisms are not ruled out on the contractible chamber",
        ),
    )


def work71_bridge_certificate() -> Work71BridgeCertificate:
    return _build_work71_bridge_certificate()
