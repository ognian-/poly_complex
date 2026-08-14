"""Exact polyhedral and lower-star invariants for the labelled hexagon.

This is the reusable SageMath layer for Work 55.  Four objects that are easy
to conflate are kept separate:

* the GKZ secondary polytope of one fixed rational realization;
* the convex hull of the labelled triangulation signatures;
* the nonnegative triangle-incidence slice over one fixed signature; and
* a normalized Billera--Sturmfels monotone-path fiber polytope for an explicit
  generic projection of the GKZ polytope to an interval.

The module also computes exact lower-star ``H_0`` persistence and its merge
quotient.  All filtration values are rational.  In particular, no floating
point comparison participates in a certificate.

SageMath is required.  The file is deliberately not imported by
``apoly.__init__`` so the ordinary SymPy-only API does not acquire that
dependency.
"""

from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from math import gcd, lcm
from typing import Iterable, Sequence

from sage.all import (
    HyperplaneArrangements,
    Polyhedron,
    QQ,
    ZZ,
    matrix,
)

from .secondary import flip_graph, triangulations_convex_ngon


PRIMARY_REALIZATION = (
    (0, 0), (2, 0), (3, 1), (2, 3), (0, 3), (-1, 1),
)
SECOND_REALIZATION = (
    (0, 0), (3, 0), (5, 1), (4, 4), (1, 5), (-1, 2),
)
PROJECTION_WEIGHTS = (1, 2, 4, 8, 16, 32)
DECLARED_SPECIALIZATION = (2, 5)

MONOMIAL_EXPONENTS = ((0, 0), (1, 0), (0, 1), (1, 1))
TRIANGLE_FACES = tuple(combinations(range(6), 3))


@dataclass(frozen=True)
class SecondaryPolytopeData:
    """Exact GKZ data for one strictly convex rational hexagon."""

    realization: tuple[tuple[object, object], ...]
    triangulations: tuple[tuple[tuple[int, int, int], ...], ...]
    gkz_vectors: tuple[tuple[object, ...], ...]
    polyhedron: object
    edges: tuple[tuple[int, int], ...]
    affine_equations: tuple[tuple[int, ...], ...]
    facet_inequalities: tuple[tuple[int, ...], ...]
    facet_vertices: tuple[tuple[int, ...], ...]


@dataclass(frozen=True)
class SignaturePolytopeData:
    """Signature image and one nonnegative incidence fiber slice."""

    signatures: tuple[tuple[int, int, int, int], ...]
    unique_signatures: tuple[tuple[int, int, int, int], ...]
    image_hull: object
    face_groups: tuple[tuple[int, ...], ...]
    target: tuple[int, int, int, int]
    fiber_slice: object
    geometric_target_indices: tuple[int, ...]
    geometric_target_hull: object


@dataclass(frozen=True)
class ParameterArrangementData:
    """All distinct potential-equality walls in ``QQ[a,b]``."""

    # A row (c,u,v) denotes c + u*a + v*b = 0.
    equations: tuple[tuple[int, int, int], ...]
    characteristic_polynomial: object
    region_count: int
    bounded_region_count: int
    face_vector: tuple[int, ...]
    common_intersection: tuple[object, object]
    selected_point: tuple[object, object]
    selected_sign_vector: tuple[int, ...]


@dataclass(frozen=True)
class MonotonePathFiberData:
    """Normalized interval fiber polytope for a generic linear projection."""

    weights: tuple[object, ...]
    heights: tuple[object, ...]
    source: int
    target: int
    image_interval: tuple[object, object]
    monotone_paths: tuple[tuple[int, ...], ...]
    path_integrals: tuple[tuple[object, ...], ...]
    polyhedron: object


@dataclass(frozen=True)
class PersistenceInterval:
    """A non-ephemeral lower-star ``H_0`` interval ``[birth, death)``."""

    birth: object
    death: object | None
    branch: int


@dataclass(frozen=True)
class MergeEvent:
    """A simultaneous merge of previously existing sublevel components."""

    height: object
    branches: tuple[int, ...]
    survivor: int


@dataclass(frozen=True)
class LowerStarData:
    """Full finite lower-star component filtration and merge quotient."""

    values: tuple[object, ...]
    edges: tuple[tuple[int, int], ...]
    levels: tuple[object, ...]
    components: tuple[tuple[tuple[int, ...], ...], ...]
    # (vertices, edges, components, beta_1) at each level.
    level_statistics: tuple[tuple[int, int, int, int], ...]
    intervals: tuple[PersistenceInterval, ...]
    merge_events: tuple[MergeEvent, ...]


@dataclass(frozen=True)
class CycleSyzygyProfile:
    """Work-53 image ranks of the cycle module in one sublevel graph."""

    height: object
    vertex_count: int
    edge_count: int
    component_count: int
    cycle_rank: int
    distinct_syzygy_rank: int
    minimal_syzygy_rank: int
    integral_coordinates: bool


def _as_qq(value: object, name: str = "value") -> object:
    """Coerce explicitly exact scalar data to ``QQ``; reject inexact types."""

    if isinstance(value, (bool, float)):
        raise TypeError(f"{name} must be exact rational data")
    # Sage's inexact real fields coerce to ``QQ`` by rational reconstruction.
    # That conversion is useful interactively but is not an exact certificate:
    # for example ``QQ(RR(pi))`` silently returns a nearby rational.  Reject an
    # element of any parent that explicitly reports itself as inexact before
    # asking ``QQ`` to coerce it.  SymPy Float has no Sage parent, so guard its
    # exact type marker separately without importing SymPy into this layer.
    parent_method = getattr(value, "parent", None)
    if callable(parent_method):
        value_parent = parent_method()
        is_exact = getattr(value_parent, "is_exact", None)
        if callable(is_exact) and not is_exact():
            raise TypeError(f"{name} must be exact rational data")
    if getattr(value, "is_Float", False):
        raise TypeError(f"{name} must be exact rational data")
    # NumPy's smaller/larger floating dtypes are not consistently registered
    # as Python ``float``.  Inspect the public dtype kind without depending on
    # NumPy at import time.
    if getattr(getattr(value, "dtype", None), "kind", None) in ("f", "c"):
        raise TypeError(f"{name} must be exact rational data")
    try:
        return QQ(value)
    except (TypeError, ValueError, ArithmeticError) as exc:
        raise TypeError(f"{name} must be exact rational data") from exc


def validate_realization(points: Sequence[Sequence[object]]) \
        -> tuple[tuple[object, object], ...]:
    """Return a canonical strictly convex rational hexagon realization."""

    if isinstance(points, (str, bytes)) or len(points) != 6:
        raise ValueError("Work 55 requires exactly six boundary points")
    canonical = []
    for index, point in enumerate(points):
        if isinstance(point, (str, bytes)) or len(point) != 2:
            raise ValueError("each realization point has two coordinates")
        canonical.append((
            _as_qq(point[0], f"point {index} x-coordinate"),
            _as_qq(point[1], f"point {index} y-coordinate"),
        ))
    result = tuple(canonical)
    if len(set(result)) != 6:
        raise ValueError("realization points must be distinct")

    turns = []
    for index in range(6):
        left = result[index]
        middle = result[(index + 1) % 6]
        right = result[(index + 2) % 6]
        turn = ((middle[0] - left[0]) * (right[1] - middle[1])
                - (middle[1] - left[1]) * (right[0] - middle[0]))
        if turn == 0:
            raise ValueError("realization is not strictly convex")
        turns.append(1 if turn > 0 else -1)
    if len(set(turns)) != 1:
        raise ValueError("points are not in strict convex boundary order")

    # Equal signs of consecutive turns are only a local condition: a
    # self-crossing permutation of vertices can satisfy it.  For a strictly
    # convex boundary cycle, every other vertex lies strictly on the same side
    # of each oriented boundary edge.  This global supporting-line test also
    # excludes self-intersections and hidden/non-extreme vertices.
    orientation = turns[0]
    for edge_index in range(6):
        first = result[edge_index]
        second = result[(edge_index + 1) % 6]
        for vertex_index, vertex in enumerate(result):
            if vertex_index in (edge_index, (edge_index + 1) % 6):
                continue
            side = ((second[0] - first[0]) * (vertex[1] - first[1])
                    - (second[1] - first[1]) * (vertex[0] - first[0]))
            if side == 0 or (1 if side > 0 else -1) != orientation:
                raise ValueError("points are not in strict convex boundary order")
    return result


def normalized_triangle_area(points: Sequence[Sequence[object]],
                             triangle: Sequence[int]) -> object:
    """Twice the Euclidean area of a triangle, as an exact rational."""

    realization = validate_realization(points)
    if len(triangle) != 3 or any(type(vertex) is not int for vertex in triangle):
        raise TypeError("a triangle uses three exact integer vertex names")
    if len(set(triangle)) != 3 or any(vertex not in range(6) for vertex in triangle):
        raise ValueError("triangle vertices must be distinct names in 0,...,5")
    first, second, third = (realization[vertex] for vertex in triangle)
    determinant = ((second[0] - first[0]) * (third[1] - first[1])
                   - (second[1] - first[1]) * (third[0] - first[0]))
    return abs(determinant)


def _canonical_triangulation(
    triangulation: Sequence[Sequence[int]],
) -> tuple[tuple[int, int, int], ...]:
    if isinstance(triangulation, (str, bytes)):
        raise TypeError("a triangulation is a finite face sequence")
    canonical = []
    for triangle in triangulation:
        if isinstance(triangle, (str, bytes)) or len(triangle) != 3:
            raise ValueError("each triangulation face has three vertices")
        if any(type(vertex) is not int for vertex in triangle):
            raise TypeError("triangulation vertices must be exact integers")
        if len(set(triangle)) != 3:
            raise ValueError("a triangle has three distinct vertices")
        canonical.append(tuple(sorted(triangle)))
    result = tuple(sorted(canonical))
    if len(set(result)) != len(result):
        raise ValueError("a triangulation cannot repeat a face")
    return result


def gkz_vector(points: Sequence[Sequence[object]],
               triangulation: Sequence[Sequence[int]]) -> tuple[object, ...]:
    """The normalized-area GKZ vector of one hexagon triangulation."""

    realization = validate_realization(points)
    canonical = _canonical_triangulation(triangulation)
    if canonical not in tuple(triangulations_convex_ngon(6)):
        raise ValueError("the supplied faces are not a complete hexagon triangulation")
    areas = {
        triangle: normalized_triangle_area(realization, triangle)
        for triangle in canonical
    }
    return tuple(
        sum((area for triangle, area in areas.items() if vertex in triangle), QQ(0))
        for vertex in range(6)
    )


def _primitive_integral_row(row: Sequence[object], *, equation: bool) \
        -> tuple[int, ...]:
    rationals = tuple(QQ(entry) for entry in row)
    denominator = 1
    for entry in rationals:
        denominator = lcm(denominator, int(entry.denominator()))
    integers = [int(entry * denominator) for entry in rationals]
    divisor = 0
    for entry in integers:
        divisor = gcd(divisor, abs(entry))
    if divisor:
        integers = [entry // divisor for entry in integers]
    if equation:
        first = next((entry for entry in integers if entry), 0)
        if first < 0:
            integers = [-entry for entry in integers]
    return tuple(integers)


def build_secondary_polytope(
    points: Sequence[Sequence[object]] = PRIMARY_REALIZATION,
) -> SecondaryPolytopeData:
    """Construct the exact GKZ secondary polytope of the fixed hexagon."""

    realization = validate_realization(points)
    triangulations = tuple(triangulations_convex_ngon(6))
    vectors = tuple(gkz_vector(realization, triangulation)
                    for triangulation in triangulations)
    if len(set(vectors)) != len(vectors):
        raise ArithmeticError("the realization collapsed distinct GKZ vertices")
    polyhedron = Polyhedron(vertices=vectors, base_ring=QQ)

    vector_index = {vector: index for index, vector in enumerate(vectors)}
    edges = tuple(sorted(
        tuple(sorted((vector_index[tuple(edge[0])], vector_index[tuple(edge[1])])))
        for edge in polyhedron.bounded_edges()
    ))

    affine_equations = tuple(sorted(
        _primitive_integral_row(tuple(equation), equation=True)
        for equation in polyhedron.equation_generator()
    ))
    inequalities_with_vertices = []
    for inequality in polyhedron.inequality_generator():
        row = _primitive_integral_row(tuple(inequality), equation=False)
        active = tuple(
            index for index, vector_ in enumerate(vectors)
            if row[0] + sum(row[position + 1] * vector_[position]
                            for position in range(6)) == 0
        )
        inequalities_with_vertices.append((row, active))
    inequalities_with_vertices.sort()
    return SecondaryPolytopeData(
        realization=realization,
        triangulations=triangulations,
        gkz_vectors=vectors,
        polyhedron=polyhedron,
        edges=edges,
        affine_equations=affine_equations,
        facet_inequalities=tuple(row for row, _ in inequalities_with_vertices),
        facet_vertices=tuple(active for _, active in inequalities_with_vertices),
    )


def active_facet_normals(data: SecondaryPolytopeData,
                         vertex: int) -> tuple[tuple[int, ...], ...]:
    """Primitive active facet rows generating a vertex normal cone."""

    if type(vertex) is not int:
        raise TypeError("vertex index must be an exact integer")
    if vertex not in range(len(data.gkz_vectors)):
        raise ValueError("vertex index is outside the secondary polytope")
    return tuple(
        row for row, active in zip(data.facet_inequalities, data.facet_vertices)
        if vertex in active
    )


def signature_coefficients(
    triangulation: Sequence[Sequence[int]],
) -> tuple[int, int, int, int]:
    """Coefficients of ``1,a,b,ab`` in the labelled triangle sum."""

    canonical = _canonical_triangulation(triangulation)
    if canonical not in tuple(triangulations_convex_ngon(6)):
        raise ValueError("signature requires a complete hexagon triangulation")
    counts = defaultdict(int)
    for triangle in canonical:
        exponent = (int(1 in triangle), int(2 in triangle))
        counts[exponent] += 1
    return tuple(counts[exponent] for exponent in MONOMIAL_EXPONENTS)


def triangle_incidence_vector(
    triangulation: Sequence[Sequence[int]],
) -> tuple[int, ...]:
    """The 20-coordinate zero-one triangle incidence vector."""

    canonical = _canonical_triangulation(triangulation)
    if canonical not in tuple(triangulations_convex_ngon(6)):
        raise ValueError("incidence vector requires a complete triangulation")
    support = set(canonical)
    return tuple(int(face in support) for face in TRIANGLE_FACES)


def build_signature_polytopes(
    target: Sequence[int] = (1, 1, 1, 1),
) -> SignaturePolytopeData:
    """Build the signature image hull and the exact nonnegative target slice."""

    if (isinstance(target, (str, bytes)) or len(target) != 4
            or any(type(entry) is not int for entry in target)):
        raise TypeError("target is a four-entry exact integer signature")
    target_tuple = tuple(target)
    if target_tuple != (1, 1, 1, 1):
        raise ValueError("Work 55 freezes the common target (1,1,1,1)")

    triangulations = tuple(triangulations_convex_ngon(6))
    signatures = tuple(signature_coefficients(triangulation)
                       for triangulation in triangulations)
    unique_signatures = tuple(sorted(set(signatures)))
    image_hull = Polyhedron(vertices=unique_signatures, base_ring=QQ)

    face_groups = []
    for exponent in MONOMIAL_EXPONENTS:
        face_groups.append(tuple(
            index for index, face in enumerate(TRIANGLE_FACES)
            if (int(1 in face), int(2 in face)) == exponent
        ))

    inequalities = []
    for index in range(len(TRIANGLE_FACES)):
        row = [0] * (len(TRIANGLE_FACES) + 1)
        row[index + 1] = 1
        inequalities.append(row)
    equations = []
    for target_entry, group in zip(target_tuple, face_groups):
        row = [-target_entry] + [0] * len(TRIANGLE_FACES)
        for index in group:
            row[index + 1] = 1
        equations.append(row)
    fiber_slice = Polyhedron(
        ieqs=inequalities, eqns=equations, base_ring=QQ,
    )

    geometric_indices = tuple(
        index for index, signature in enumerate(signatures)
        if signature == target_tuple
    )
    geometric_hull = Polyhedron(
        vertices=[triangle_incidence_vector(triangulations[index])
                  for index in geometric_indices],
        base_ring=QQ,
    )
    return SignaturePolytopeData(
        signatures=signatures,
        unique_signatures=unique_signatures,
        image_hull=image_hull,
        face_groups=tuple(face_groups),
        target=target_tuple,
        fiber_slice=fiber_slice,
        geometric_target_indices=geometric_indices,
        geometric_target_hull=geometric_hull,
    )


def signature_value(signature: Sequence[int], a_value: object,
                    b_value: object) -> object:
    """Evaluate a ``(1,a,b,ab)`` coefficient vector exactly."""

    if (isinstance(signature, (str, bytes)) or len(signature) != 4
            or any(type(entry) is not int for entry in signature)):
        raise TypeError("signature coefficients must be exact integers")
    a_exact = _as_qq(a_value, "a")
    b_exact = _as_qq(b_value, "b")
    return (signature[0] + signature[1] * a_exact
            + signature[2] * b_exact + signature[3] * a_exact * b_exact)


def _normalize_integer_polynomial(coefficients: Sequence[int]) \
        -> tuple[int, ...]:
    if any(type(entry) is not int for entry in coefficients):
        raise TypeError("polynomial coefficients must be exact integers")
    divisor = 0
    for entry in coefficients:
        divisor = gcd(divisor, abs(entry))
    if not divisor:
        raise ValueError("the zero polynomial has no wall")
    result = [entry // divisor for entry in coefficients]
    first = next(entry for entry in result if entry)
    if first < 0:
        result = [-entry for entry in result]
    return tuple(result)


def potential_equality_walls(
    signatures: Sequence[Sequence[int]] | None = None,
) -> tuple[tuple[int, int, int], ...]:
    """All distinct linear equality walls for the selected potentials.

    Every selected signature has ``ab`` coefficient one.  Pairwise
    differences therefore lie in ``QQ[a,b]`` with total degree at most one.
    The function checks that fact instead of silently dropping an ``ab``
    term.
    """

    if signatures is None:
        signatures = build_signature_polytopes().unique_signatures
    canonical = []
    for signature in signatures:
        if (isinstance(signature, (str, bytes)) or len(signature) != 4
                or any(type(entry) is not int for entry in signature)):
            raise TypeError("all signatures must have four exact integer entries")
        canonical.append(tuple(signature))
    unique = tuple(sorted(set(canonical)))
    walls = set()
    for left_index, left in enumerate(unique):
        for right in unique[left_index + 1:]:
            difference = tuple(left[i] - right[i] for i in range(4))
            if difference[3] != 0:
                raise ValueError("a nonlinear ab equality locus is not a hyperplane")
            walls.add(_normalize_integer_polynomial(difference[:3]))
    return tuple(sorted(walls))


def parameter_arrangement(
    selected_point: Sequence[object] = DECLARED_SPECIALIZATION,
) -> ParameterArrangementData:
    """The complete ten-wall arrangement controlling raw potential order."""

    if isinstance(selected_point, (str, bytes)) or len(selected_point) != 2:
        raise ValueError("a parameter point has coordinates (a,b)")
    point = (
        _as_qq(selected_point[0], "selected a"),
        _as_qq(selected_point[1], "selected b"),
    )
    walls = potential_equality_walls()
    arrangement_parent = HyperplaneArrangements(QQ, ("a", "b"))
    arrangement = arrangement_parent(walls)
    sign_vector = tuple(
        int((constant + a_coefficient * point[0]
             + b_coefficient * point[1]).sign())
        for constant, a_coefficient, b_coefficient in walls
    )
    return ParameterArrangementData(
        equations=walls,
        characteristic_polynomial=arrangement.characteristic_polynomial(),
        region_count=int(arrangement.n_regions()),
        bounded_region_count=int(arrangement.n_bounded_regions()),
        face_vector=tuple(int(entry) for entry in arrangement.face_vector()),
        common_intersection=(QQ(1), QQ(1)),
        selected_point=point,
        selected_sign_vector=sign_vector,
    )


def monotone_path_fiber_polytope(
    secondary: SecondaryPolytopeData | None = None,
    weights: Sequence[object] = PROJECTION_WEIGHTS,
    *,
    path_ceiling: int = 100_000,
) -> MonotonePathFiberData:
    """Compute a normalized Billera--Sturmfels interval fiber polytope.

    For ``h(x)=weights*x`` and a monotone edge path ``gamma``, the stored
    point is the normalized integral of its affine edge section,

    ``m_gamma = (1/Delta) sum_[u,v] (h(v)-h(u)) (u+v)/2``.

    The convex hull over all monotone paths is the monotone-path realization
    of the Billera--Sturmfels fiber polytope for ``h : P -> [h_min,h_max]``.
    This fixes the otherwise translation/scaling-dependent convention.
    """

    if secondary is None:
        secondary = build_secondary_polytope()
    if (isinstance(weights, (str, bytes)) or len(weights) != 6):
        raise ValueError("the projection has six exact weights")
    exact_weights = tuple(_as_qq(weight, "projection weight") for weight in weights)
    if type(path_ceiling) is not int:
        raise TypeError("path ceiling must be an exact integer")
    if path_ceiling <= 0:
        raise ValueError("path ceiling must be positive")

    heights = tuple(
        sum((weight * coordinate
             for weight, coordinate in zip(exact_weights, vector_)), QQ(0))
        for vector_ in secondary.gkz_vectors
    )
    if len(set(heights)) != len(heights):
        raise ValueError("the declared interval projection must be generic")
    source = min(range(len(heights)), key=lambda index: heights[index])
    target = max(range(len(heights)), key=lambda index: heights[index])

    adjacency = {index: [] for index in range(len(heights))}
    for left, right in secondary.edges:
        if heights[left] < heights[right]:
            adjacency[left].append(right)
        else:
            adjacency[right].append(left)
    for neighbours in adjacency.values():
        neighbours.sort()

    @lru_cache(maxsize=None)
    def paths_from(vertex: int) -> tuple[tuple[int, ...], ...]:
        if vertex == target:
            return ((target,),)
        result = []
        for neighbour in adjacency[vertex]:
            for suffix in paths_from(neighbour):
                result.append((vertex,) + suffix)
                if len(result) > path_ceiling:
                    raise OverflowError("monotone path ceiling exceeded")
        return tuple(result)

    paths = paths_from(source)
    if not paths:
        raise ArithmeticError("generic polytope orientation has no source-sink path")
    delta = heights[target] - heights[source]
    integrals = []
    for path in paths:
        coordinates = []
        for coordinate in range(6):
            integral = sum((
                (heights[right] - heights[left])
                * (secondary.gkz_vectors[left][coordinate]
                   + secondary.gkz_vectors[right][coordinate]) / 2
                for left, right in zip(path, path[1:])
            ), QQ(0)) / delta
            coordinates.append(integral)
        integrals.append(tuple(coordinates))
    polyhedron = Polyhedron(vertices=integrals, base_ring=QQ)
    return MonotonePathFiberData(
        weights=exact_weights,
        heights=heights,
        source=source,
        target=target,
        image_interval=(heights[source], heights[target]),
        monotone_paths=paths,
        path_integrals=tuple(integrals),
        polyhedron=polyhedron,
    )


def _canonical_edges(vertex_count: int,
                     edges: Iterable[Sequence[int]]) -> tuple[tuple[int, int], ...]:
    result = []
    for edge in edges:
        if isinstance(edge, (str, bytes)) or len(edge) != 2:
            raise ValueError("graph edges have two endpoints")
        left, right = edge
        if type(left) is not int or type(right) is not int:
            raise TypeError("graph endpoints must be exact integers")
        if left == right or left not in range(vertex_count) or right not in range(vertex_count):
            raise ValueError("graph edge endpoint is invalid")
        result.append(tuple(sorted((left, right))))
    canonical = tuple(sorted(result))
    if len(set(canonical)) != len(canonical):
        raise ValueError("graph edges must not be repeated")
    return canonical


def _components(vertices: Iterable[int], edges: Sequence[tuple[int, int]]) \
        -> tuple[frozenset[int], ...]:
    vertex_set = set(vertices)
    adjacency = {vertex: [] for vertex in vertex_set}
    for left, right in edges:
        if left in vertex_set and right in vertex_set:
            adjacency[left].append(right)
            adjacency[right].append(left)
    components = []
    seen = set()
    for root in sorted(vertex_set):
        if root in seen:
            continue
        component = {root}
        seen.add(root)
        queue = [root]
        for vertex in queue:
            for neighbour in sorted(adjacency[vertex]):
                if neighbour not in seen:
                    seen.add(neighbour)
                    component.add(neighbour)
                    queue.append(neighbour)
        components.append(frozenset(component))
    return tuple(components)


def lower_star_persistence(values: Sequence[object],
                           edges: Iterable[Sequence[int]] | None = None) \
        -> LowerStarData:
    """Exact batched lower-star ``H_0`` persistence of a finite graph.

    At a tied level, all vertices and all induced edges are inserted in one
    batch.  Components born and killed inside that same batch are therefore
    ephemeral and are not reported as persistence intervals.
    """

    if isinstance(values, (str, bytes)) or not values:
        raise ValueError("a lower-star filtration needs at least one value")
    exact_values = tuple(_as_qq(value, "filtration value") for value in values)
    if edges is None:
        if len(values) != 14:
            raise ValueError("default Work-55 graph has fourteen vertices")
        edge_data = tuple((left, right) for left, right, _ in flip_graph(6)["edges"])
    else:
        edge_data = tuple(edges)
    canonical_edges = _canonical_edges(len(exact_values), edge_data)

    levels = tuple(sorted(set(exact_values)))
    component_history = []
    statistics = []
    previous_components: tuple[frozenset[int], ...] = tuple()
    previous_branches: dict[frozenset[int], tuple[object, int]] = {}
    intervals = []
    merge_events = []
    next_branch = 0

    for level in levels:
        active = {index for index, value in enumerate(exact_values) if value <= level}
        active_edges = tuple(
            edge for edge in canonical_edges if edge[0] in active and edge[1] in active
        )
        current_components = _components(active, active_edges)
        current_branches = {}
        for component in current_components:
            parents = [
                previous_branches[old]
                for old in previous_components if old & component
            ]
            if not parents:
                branch = (level, next_branch)
                next_branch += 1
            else:
                branch = min(parents)
                if len(parents) > 1:
                    merge_events.append(MergeEvent(
                        height=level,
                        branches=tuple(sorted(parent[1] for parent in parents)),
                        survivor=branch[1],
                    ))
                    for parent in parents:
                        if parent != branch:
                            intervals.append(PersistenceInterval(
                                birth=parent[0], death=level, branch=parent[1],
                            ))
            current_branches[component] = branch

        component_history.append(tuple(
            tuple(sorted(component)) for component in current_components
        ))
        statistics.append((
            len(active), len(active_edges), len(current_components),
            len(active_edges) - len(active) + len(current_components),
        ))
        previous_components = current_components
        previous_branches = current_branches

    for birth, branch in previous_branches.values():
        intervals.append(PersistenceInterval(birth=birth, death=None, branch=branch))
    intervals.sort(key=lambda interval: (
        interval.birth,
        interval.death is None,
        QQ(0) if interval.death is None else interval.death,
        interval.branch,
    ))
    return LowerStarData(
        values=exact_values,
        edges=canonical_edges,
        levels=levels,
        components=tuple(component_history),
        level_statistics=tuple(statistics),
        intervals=tuple(intervals),
        merge_events=tuple(merge_events),
    )


def specialized_values(
    signatures: Sequence[Sequence[int]],
    point: Sequence[object] = DECLARED_SPECIALIZATION,
) -> tuple[object, ...]:
    """Evaluate every selected potential at one exact rational point."""

    if isinstance(point, (str, bytes)) or len(point) != 2:
        raise ValueError("specialization is an (a,b) pair")
    return tuple(signature_value(signature, point[0], point[1])
                 for signature in signatures)


def centered_absolute_values(values: Sequence[object],
                             base_vertex: int = 0) -> tuple[object, ...]:
    """Absolute scalar debt from one chosen base potential."""

    exact_values = tuple(_as_qq(value, "potential value") for value in values)
    if type(base_vertex) is not int:
        raise TypeError("base vertex must be an exact integer")
    if base_vertex not in range(len(exact_values)):
        raise ValueError("base vertex is outside the potential vector")
    base = exact_values[base_vertex]
    return tuple(abs(value - base) for value in exact_values)


def coefficient_l1_debt(
    signatures: Sequence[Sequence[int]], base_vertex: int = 0,
) -> tuple[int, ...]:
    """Work-40 coefficient ``l1`` debt from a selected signature."""

    canonical = []
    for signature in signatures:
        if (isinstance(signature, (str, bytes)) or len(signature) != 4
                or any(type(entry) is not int for entry in signature)):
            raise TypeError("signatures have four exact integer coefficients")
        canonical.append(tuple(signature))
    if type(base_vertex) is not int:
        raise TypeError("base vertex must be an exact integer")
    if base_vertex not in range(len(canonical)):
        raise ValueError("base vertex is outside the signature list")
    base = canonical[base_vertex]
    return tuple(sum(abs(entry - base_entry)
                     for entry, base_entry in zip(signature, base))
                 for signature in canonical)


def minimax_connection_threshold(data: LowerStarData, source: int,
                                 target: int) -> object | None:
    """First filtration level at which two vertices lie in one component."""

    if type(source) is not int or type(target) is not int:
        raise TypeError("connection endpoints must be exact integers")
    if source not in range(len(data.values)) or target not in range(len(data.values)):
        raise ValueError("connection endpoint is outside the graph")
    for level, components in zip(data.levels, data.components):
        if any(source in component and target in component for component in components):
            return level
    return None


def _forest_cycle_basis(vertices: Sequence[int],
                        edges: Sequence[tuple[int, int]]) -> object:
    """Integral fundamental-cycle columns for a possibly disconnected graph."""

    vertices = tuple(sorted(vertices))
    edge_index = {edge: index for index, edge in enumerate(edges)}
    adjacency = {vertex: [] for vertex in vertices}
    for left, right in edges:
        adjacency[left].append(right)
        adjacency[right].append(left)

    parent: dict[int, int | None] = {}
    depth: dict[int, int] = {}
    tree_edges = set()
    for root in vertices:
        if root in parent:
            continue
        parent[root] = None
        depth[root] = 0
        queue = [root]
        for vertex in queue:
            for neighbour in sorted(adjacency[vertex]):
                if neighbour not in parent:
                    parent[neighbour] = vertex
                    depth[neighbour] = depth[vertex] + 1
                    tree_edges.add(tuple(sorted((vertex, neighbour))))
                    queue.append(neighbour)

    def tree_path(left: int, right: int) -> tuple[int, ...]:
        left_chain = []
        cursor: int | None = left
        while cursor is not None:
            left_chain.append(cursor)
            cursor = parent[cursor]
        right_chain = []
        cursor = right
        while cursor is not None:
            right_chain.append(cursor)
            cursor = parent[cursor]
        left_positions = {vertex: index for index, vertex in enumerate(left_chain)}
        common = next(vertex for vertex in right_chain if vertex in left_positions)
        return tuple(
            left_chain[:left_positions[common] + 1]
            + list(reversed(right_chain[:right_chain.index(common)]))
        )

    columns = []
    for chord in edges:
        if chord in tree_edges:
            continue
        left, right = chord
        path = (left, right) + tree_path(right, left)[1:]
        column = [0] * len(edges)
        for source, target in zip(path, path[1:]):
            edge = tuple(sorted((source, target)))
            column[edge_index[edge]] += 1 if edge == (source, target) else -1
        columns.append(column)
    if not columns:
        return matrix(ZZ, len(edges), 0)
    return matrix(ZZ, len(edges), len(columns),
                  lambda row, column: columns[column][row])


def sublevel_cycle_syzygy_profile(
    values: Sequence[object], height: object, *, resolution=None,
) -> CycleSyzygyProfile:
    """Compare one sublevel graph cycle module with Work-53 syzygies."""

    from .defect_resolution import hexagon_defect_resolution

    exact_values = tuple(_as_qq(value, "potential value") for value in values)
    if len(exact_values) != 14:
        raise ValueError("the Work-53 comparison uses the 14-vertex hexagon graph")
    exact_height = _as_qq(height, "sublevel height")
    data = hexagon_defect_resolution() if resolution is None else resolution
    vertices = tuple(index for index, value in enumerate(exact_values)
                     if value <= exact_height)
    vertex_set = set(vertices)
    edges = tuple(edge for edge in data.edges if set(edge) <= vertex_set)
    components = _components(vertices, edges)
    cycles = _forest_cycle_basis(vertices, edges)

    embedded = matrix(ZZ, len(data.edges), cycles.ncols(), 0)
    global_index = {edge: index for index, edge in enumerate(data.edges)}
    for local_row, edge in enumerate(edges):
        for column in range(cycles.ncols()):
            embedded[global_index[edge], column] = cycles[local_row, column]

    integral = True
    if cycles.ncols():
        coordinates = data.cycle_basis.solve_right(embedded)
        integral = all(entry.denominator() == 1 for entry in coordinates.list())
        distinct_image = (
            data.occurrence_to_distinct_syzygies
            * data.cycles_to_occurrence_syzygies
            * coordinates
        )
        minimal_image = data.distinct_to_minimal_syzygy * distinct_image
        distinct_rank = int(distinct_image.rank())
        minimal_rank = int(minimal_image.rank())
    else:
        distinct_rank = 0
        minimal_rank = 0
    return CycleSyzygyProfile(
        height=exact_height,
        vertex_count=len(vertices),
        edge_count=len(edges),
        component_count=len(components),
        cycle_rank=int(cycles.ncols()),
        distinct_syzygy_rank=distinct_rank,
        minimal_syzygy_rank=minimal_rank,
        integral_coordinates=integral,
    )


def extension_complexity_bracket(polyhedron) -> tuple[int, int]:
    """Dimension lower bound and displayed-facet upper bound for ``xc``.

    This deliberately does not assert minimality of the displayed extension.
    """

    if not hasattr(polyhedron, "dimension") or not hasattr(polyhedron, "n_facets"):
        raise TypeError("extension-complexity bounds require a Sage polyhedron")
    dimension = int(polyhedron.dimension())
    if dimension < 0:
        raise ValueError("the empty polyhedron has no declared xc target")
    return (dimension + 1, int(polyhedron.n_facets()))


__all__ = [
    "PRIMARY_REALIZATION", "SECOND_REALIZATION", "PROJECTION_WEIGHTS",
    "DECLARED_SPECIALIZATION", "MONOMIAL_EXPONENTS", "TRIANGLE_FACES",
    "SecondaryPolytopeData", "SignaturePolytopeData",
    "ParameterArrangementData", "MonotonePathFiberData",
    "PersistenceInterval", "MergeEvent", "LowerStarData",
    "CycleSyzygyProfile", "validate_realization", "normalized_triangle_area",
    "gkz_vector", "build_secondary_polytope", "active_facet_normals",
    "signature_coefficients", "triangle_incidence_vector",
    "build_signature_polytopes", "signature_value",
    "potential_equality_walls", "parameter_arrangement",
    "monotone_path_fiber_polytope", "lower_star_persistence",
    "specialized_values", "centered_absolute_values", "coefficient_l1_debt",
    "minimax_connection_threshold", "sublevel_cycle_syzygy_profile",
    "extension_complexity_bracket",
]
