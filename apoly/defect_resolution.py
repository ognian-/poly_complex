"""Exact resolutions for the labelled hexagon defect presentation.

This module is the Sage/Singular layer of Work 53.  It keeps three distinct
objects separate throughout:

* the 21 oriented *occurrences* in the finite hexagon flip graph;
* the six distinct nonzero scalar defect polynomials carried by those
  occurrences; and
* the two minimal generators of their ideal ``I = <a-1, b-1>``.

The resulting free resolutions are exact over ``R = QQ[a,b]``.  Their graph
cycle submodule is smaller: graph cycles give occurrence-level scalar
identities, but they neither exhaust the algebraic syzygies nor acquire a
polygraphic interpretation merely by being boundaries of associahedral
two-faces.

SageMath (and its Singular backend) is required.  The file is deliberately
not imported by :mod:`apoly.__init__`, so the ordinary SymPy-only package
surface does not acquire that dependency.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from typing import Iterable, Sequence

import sympy as sp
from sage.all import QQ, ZZ, PolynomialRing, matrix, vector

from .defect_algebra import orlik_terao_polynomials
from .secondary import (
    flip_graph,
    secondary_polytope_2faces,
    triangulation_value,
)


@dataclass(frozen=True)
class SmithProfile:
    """Kernel/cokernel data for a constant integral comparison matrix."""

    source_rank: int
    target_rank: int
    rank: int
    kernel_rank: int
    cokernel_free_rank: int
    torsion_invariants: tuple[int, ...]
    nonzero_invariants: tuple[int, ...]


@dataclass(frozen=True)
class DefectResolutionData:
    """The occurrence, deduplicated, minimal, and graph comparison complexes."""

    ring: object
    a: object
    b: object
    vertices: tuple[int, ...]
    edges: tuple[tuple[int, int], ...]
    potentials: tuple[object, ...]
    occurrence_defects: tuple[object, ...]
    distinct_defects: tuple[object, ...]

    # Degree-one maps R^21 -> R, R^6 -> R, and R^2 -> R.
    occurrence_d1: object
    distinct_d1: object
    minimal_d1: object

    # Factorisation R^21 --deduplicate--> R^6 --distinct_d1--> I.
    deduplicate: object
    occurrence_section: object
    minimalize: object

    # Free syzygy bases, stored as columns.
    occurrence_d2: object
    distinct_d2: object
    minimal_d2: object

    # Graph incidence and cycle/face columns in occurrence coordinates.
    incidence: object
    cycle_basis: object
    face_boundaries: object
    face_names: tuple[str, ...]

    # Coordinate maps between the displayed free bases.
    face_to_cycles: object
    cycles_to_occurrence_syzygies: object
    occurrence_to_distinct_syzygies: object
    distinct_to_minimal_syzygy: object

    # Homological degrees of the displayed second modules after homogenising.
    occurrence_syzygy_degrees: tuple[int, ...]
    distinct_syzygy_degrees: tuple[int, ...]


@dataclass(frozen=True)
class HomogeneousResolutionData:
    """The fixed standard homogenisation over ``QQ[a,b,h]``."""

    ring: object
    variables: tuple[object, ...]
    ideal: object
    occurrence_d1: object
    occurrence_d2: object
    distinct_d1: object
    distinct_d2: object
    minimal_d1: object
    minimal_d2: object
    # Graded free ranks of the two deliberately nonminimal displayed
    # resolutions.  These are not module Betti invariants.
    raw_graded_ranks: tuple[tuple[int, int, int], ...]
    distinct_graded_ranks: tuple[tuple[int, int, int], ...]
    # Genuine graded Betti data from the minimal resolution.
    minimal_betti: tuple[tuple[int, int, int], ...]
    hilbert_numerator: object
    hilbert_series: object
    singular_betti: tuple[tuple[int, int, int], ...]


@dataclass(frozen=True)
class ReciprocalClosureData:
    """Circuit, saturation, and elimination ideals for represented U(2,4)."""

    ring: object
    variables: tuple[object, ...]
    circuit_generators: tuple[object, ...]
    circuit_ideal: object
    saturation: object
    saturation_exponent: int
    elimination_closure: object
    coordinate_product: object


def _column_matrix(base_ring, columns: Sequence[Sequence]) -> object:
    """Build a matrix whose columns are the supplied equal-length vectors."""

    if not columns:
        return matrix(base_ring, 0, 0)
    nrows = len(columns[0])
    if any(len(column) != nrows for column in columns):
        raise ValueError("column lengths differ")
    return matrix(base_ring, nrows, len(columns),
                  lambda i, j: base_ring(columns[j][i]))


def _path_vector(path: Sequence[int],
                 edge_index: dict[tuple[int, int], int]) -> tuple[int, ...]:
    """Signed occurrence vector of a path in the fixed edge orientation."""

    result = [0] * len(edge_index)
    for source, target in zip(path, path[1:]):
        if (source, target) in edge_index:
            result[edge_index[(source, target)]] += 1
        elif (target, source) in edge_index:
            result[edge_index[(target, source)]] -= 1
        else:
            raise ValueError(f"path step {(source, target)!r} is not an edge")
    return tuple(result)


def _tree_path(tree_adjacency: dict[int, list[int]],
               start: int, target: int) -> tuple[int, ...]:
    """Unique path in a finite tree, found in deterministic neighbour order."""

    queue = [start]
    parent: dict[int, int | None] = {start: None}
    for vertex in queue:
        if vertex == target:
            break
        for neighbour in sorted(tree_adjacency[vertex]):
            if neighbour not in parent:
                parent[neighbour] = vertex
                queue.append(neighbour)
    if target not in parent:
        raise ArithmeticError("spanning tree was disconnected")
    reversed_path = []
    current: int | None = target
    while current is not None:
        reversed_path.append(current)
        current = parent[current]
    return tuple(reversed(reversed_path))


def fundamental_cycle_basis(vertices: Sequence[int],
                            edges: Sequence[tuple[int, int]]) -> object:
    """Return the integral fundamental-cycle columns of a deterministic tree."""

    vertices = tuple(vertices)
    edges = tuple(edges)
    adjacency = {vertex: [] for vertex in vertices}
    for source, target in edges:
        adjacency[source].append(target)
        adjacency[target].append(source)

    root = min(vertices)
    queue = [root]
    seen = {root}
    tree_edges: set[tuple[int, int]] = set()
    for vertex in queue:
        for neighbour in sorted(adjacency[vertex]):
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append(neighbour)
                tree_edges.add(tuple(sorted((vertex, neighbour))))
    if seen != set(vertices):
        raise ValueError("cycle basis requires a connected graph")

    tree_adjacency = {vertex: [] for vertex in vertices}
    for source, target in tree_edges:
        tree_adjacency[source].append(target)
        tree_adjacency[target].append(source)
    edge_index = {edge: index for index, edge in enumerate(edges)}

    columns = []
    for source, target in edges:
        if tuple(sorted((source, target))) in tree_edges:
            continue
        # Traverse the chord source -> target, then the tree target -> source.
        path = (source, target) + _tree_path(
            tree_adjacency, target, source)[1:]
        columns.append(_path_vector(path, edge_index))
    return _column_matrix(ZZ, columns)


def _induced_square_cycles(adjacency) -> tuple[tuple[int, ...], ...]:
    """All induced square boundaries of this finite flip graph."""

    vertices = tuple(sorted(adjacency))
    squares = []
    for chosen in combinations(vertices, 4):
        chosen_set = set(chosen)
        neighbours = {
            vertex: sorted(set(adjacency[vertex]) & chosen_set)
            for vertex in chosen
        }
        if not all(len(neighbours[vertex]) == 2 for vertex in chosen):
            continue
        start = min(chosen)
        second = neighbours[start][0]
        third = next(vertex for vertex in neighbours[second]
                     if vertex != start)
        fourth = next(vertex for vertex in neighbours[third]
                      if vertex != second)
        if start in neighbours[fourth]:
            squares.append((start, second, third, fourth, start))
    return tuple(squares)


def associahedron_face_boundaries(edges: Sequence[tuple[int, int]], adjacency) \
        -> tuple[object, tuple[str, ...]]:
    """The six pentagon and three square boundary columns for the hexagon."""

    pentagons = tuple(tuple(face) + (face[0],)
                      for face in secondary_polytope_2faces(6))
    squares = _induced_square_cycles(adjacency)
    paths = pentagons + squares
    names = (tuple(f"pentagon-{index}" for index in range(len(pentagons)))
             + tuple(f"square-{index}" for index in range(len(squares))))
    edge_index = {edge: index for index, edge in enumerate(edges)}
    columns = [_path_vector(path, edge_index) for path in paths]
    return _column_matrix(ZZ, columns), names


def _integral_solution(left, right) -> object:
    """Solve ``left * X = right`` over QQ and require an integral answer."""

    solution = matrix(QQ, left).solve_right(matrix(QQ, right))
    if any(entry.denominator() != 1 for entry in solution.list()):
        raise ArithmeticError("comparison coordinates were not integral")
    return matrix(ZZ, solution.nrows(), solution.ncols(),
                  [ZZ(entry) for entry in solution.list()])


def hexagon_defect_resolution() -> DefectResolutionData:
    """Construct all three exact defect resolutions and their graph maps."""

    ring = PolynomialRing(QQ, names=("a", "b"), order="degrevlex")
    a, b = ring.gens()
    graph = flip_graph(6)
    vertices = tuple(range(len(graph["triangulations"])))
    edges = tuple((source, target) for source, target, _ in graph["edges"])

    sym_a, sym_b = sp.symbols("a b")
    labels = (1, sym_a, sym_b, 1, 1, 1)
    potentials = tuple(
        ring(str(sp.expand(triangulation_value(triangulation, labels))))
        for triangulation in graph["triangulations"]
    )
    occurrence_defects = tuple(
        potentials[source] - potentials[target] for source, target in edges
    )
    # Freeze an algebraically meaningful order: opposite pairs for
    # ``a-b``, ``a-1``, and ``b-1``.  Lexicographic pretty-printer order is
    # backend-sensitive and would obscure the comparison matrices below.
    distinct_defects = (-a + b, 1 - a, 1 - b,
                        a - 1, a - b, b - 1)
    if set(distinct_defects) != {
            defect for defect in occurrence_defects if defect != 0}:
        raise ArithmeticError("unexpected distinct defect polynomials")
    if len(vertices) != 14 or len(edges) != 21 or len(distinct_defects) != 6:
        raise ArithmeticError("unexpected finite hexagon presentation")

    occurrence_d1 = matrix(ring, 1, 21, occurrence_defects)
    distinct_d1 = matrix(ring, 1, 6, distinct_defects)
    deduplicate = matrix(ring, 6, 21, 0)
    representatives: list[int | None] = [None] * 6
    for occurrence, defect in enumerate(occurrence_defects):
        if defect == 0:
            continue
        generator = distinct_defects.index(defect)
        deduplicate[generator, occurrence] = 1
        if representatives[generator] is None:
            representatives[generator] = occurrence
    if any(index is None for index in representatives):
        raise ArithmeticError("a distinct generator has no occurrence")

    occurrence_section = matrix(ring, 21, 6, 0)
    for generator, occurrence in enumerate(representatives):
        occurrence_section[int(occurrence), generator] = 1

    # Write the six defects in the minimal basis x=a-1, y=b-1.
    x, y = a - 1, b - 1
    minimal_d1 = matrix(ring, 1, 2, [x, y])
    minimalize = matrix(ring, [
        [-1, -1, 0, 1, 1, 0],
        [1, 0, -1, 0, -1, 1],
    ])
    if minimal_d1 * minimalize != distinct_d1:
        raise ArithmeticError("six-to-two generator factorisation failed")

    # Four constant redundancies of the six generators plus the essential
    # Koszul relation.  The split map to R^2 proves this is a free basis.
    constant_distinct_syzygies = matrix(ring, [
        [1, 0, 0, 1],
        [0, 1, 0, -1],
        [0, 0, 1, 1],
        [0, 1, 0, 0],
        [1, 0, 0, 0],
        [0, 0, 1, 0],
    ])
    koszul_lift = matrix(ring, 6, 1, [0, 0, 0, -y, 0, x])
    distinct_d2 = constant_distinct_syzygies.augment(koszul_lift)
    minimal_d2 = matrix(ring, 2, 1, [-y, x])

    # ker(deduplicate) has 2 zero-occurrence columns and 13 duplicate
    # differences.  A section then lifts the five distinct syzygies.
    dedup_kernel_columns = []
    for occurrence, defect in enumerate(occurrence_defects):
        column = [0] * 21
        if defect == 0:
            column[occurrence] = 1
            dedup_kernel_columns.append(column)
            continue
        generator = distinct_defects.index(defect)
        representative = int(representatives[generator])
        if occurrence != representative:
            column[occurrence] = 1
            column[representative] = -1
            dedup_kernel_columns.append(column)
    dedup_kernel = _column_matrix(ring, dedup_kernel_columns)
    if dedup_kernel.ncols() != 15:
        raise ArithmeticError("unexpected deduplication-kernel rank")
    occurrence_d2 = dedup_kernel.augment(occurrence_section * distinct_d2)

    incidence = matrix(ZZ, len(vertices), len(edges), 0)
    for occurrence, (source, target) in enumerate(edges):
        incidence[source, occurrence] = -1
        incidence[target, occurrence] = 1
    cycle_basis = fundamental_cycle_basis(vertices, edges)
    face_boundaries, face_names = associahedron_face_boundaries(
        edges, graph["adj"])

    # Coordinates of graph cycles in the raw free syzygy basis.  First solve
    # their deduplicated constant identities, then the residual duplicate
    # occurrence relation.  No polynomial division is hidden here.
    dedup_cycle = matrix(ZZ, deduplicate) * cycle_basis
    constant_coordinates = _integral_solution(
        matrix(ZZ, constant_distinct_syzygies), dedup_cycle)
    distinct_coordinates = constant_coordinates.stack(
        matrix(ZZ, 1, cycle_basis.ncols(), 0))
    # Graph cycles have constant coefficients, so their essential Koszul
    # coordinate is zero.  Keep this conversion over ZZ instead of trying to
    # coerce the unused polynomial Koszul column to integers.
    lifted = matrix(ZZ, occurrence_section * constant_distinct_syzygies) \
        * constant_coordinates
    residual = cycle_basis - lifted
    kernel_coordinates = _integral_solution(
        matrix(ZZ, dedup_kernel), residual)
    cycles_to_occurrence = kernel_coordinates.stack(distinct_coordinates)

    occurrence_to_distinct = matrix(ZZ, 5, 20, 0)
    for index in range(5):
        occurrence_to_distinct[index, 15 + index] = 1
    distinct_to_minimal = matrix(ZZ, 1, 5, [0, 0, 0, 0, 1])
    face_to_cycles = _integral_solution(cycle_basis, face_boundaries)

    data = DefectResolutionData(
        ring=ring,
        a=a,
        b=b,
        vertices=vertices,
        edges=edges,
        potentials=potentials,
        occurrence_defects=occurrence_defects,
        distinct_defects=distinct_defects,
        occurrence_d1=occurrence_d1,
        distinct_d1=distinct_d1,
        minimal_d1=minimal_d1,
        deduplicate=deduplicate,
        occurrence_section=occurrence_section,
        minimalize=minimalize,
        occurrence_d2=occurrence_d2,
        distinct_d2=distinct_d2,
        minimal_d2=minimal_d2,
        incidence=incidence,
        cycle_basis=cycle_basis,
        face_boundaries=face_boundaries,
        face_names=face_names,
        face_to_cycles=face_to_cycles,
        cycles_to_occurrence_syzygies=cycles_to_occurrence,
        occurrence_to_distinct_syzygies=occurrence_to_distinct,
        distinct_to_minimal_syzygy=distinct_to_minimal,
        occurrence_syzygy_degrees=(1,) * 19 + (2,),
        distinct_syzygy_degrees=(1,) * 4 + (2,),
    )
    _validate_resolution_data(data)
    return data


def _validate_resolution_data(data: DefectResolutionData) -> None:
    """Fail closed if any displayed factorisation or differential is wrong."""

    ring = data.ring
    if data.distinct_d1 * data.deduplicate != data.occurrence_d1:
        raise ArithmeticError("occurrence factorisation failed")
    if data.deduplicate * data.occurrence_section \
            != matrix.identity(ring, 6):
        raise ArithmeticError("deduplication section failed")
    if data.occurrence_d1 * data.occurrence_d2 \
            != matrix(ring, 1, 20, 0):
        raise ArithmeticError("raw differential does not square to zero")
    if data.distinct_d1 * data.distinct_d2 \
            != matrix(ring, 1, 5, 0):
        raise ArithmeticError("six-generator differential does not square to zero")
    if data.minimal_d1 * data.minimal_d2 \
            != matrix(ring, 1, 1, 0):
        raise ArithmeticError("minimal differential does not square to zero")
    if data.incidence * data.cycle_basis \
            != matrix(ZZ, 14, 8, 0):
        raise ArithmeticError("fundamental columns are not graph cycles")
    if data.cycle_basis * data.face_to_cycles != data.face_boundaries:
        raise ArithmeticError("two-face boundaries do not lie in the cycle basis")
    if matrix(ring, data.occurrence_d2) \
            * matrix(ring, data.cycles_to_occurrence_syzygies) \
            != matrix(ring, data.cycle_basis):
        raise ArithmeticError("cycle-to-occurrence comparison failed")
    if matrix(ring, data.deduplicate) * matrix(ring, data.occurrence_d2) \
            != matrix(ring, data.distinct_d2) \
            * matrix(ring, data.occurrence_to_distinct_syzygies):
        raise ArithmeticError("raw-to-distinct syzygy comparison failed")
    if data.minimalize * data.distinct_d2 \
            != data.minimal_d2 \
            * matrix(ring, data.distinct_to_minimal_syzygy):
        raise ArithmeticError("distinct-to-minimal syzygy comparison failed")


def smith_profile(comparison) -> SmithProfile:
    """Classify a constant integral comparison map by Smith normal form."""

    integral = matrix(ZZ, comparison)
    smith, _, _ = integral.smith_form()
    diagonal = tuple(abs(int(smith[index, index]))
                     for index in range(min(smith.nrows(), smith.ncols()))
                     if smith[index, index] != 0)
    rank = len(diagonal)
    return SmithProfile(
        source_rank=integral.ncols(),
        target_rank=integral.nrows(),
        rank=rank,
        kernel_rank=integral.ncols() - rank,
        cokernel_free_rank=integral.nrows() - rank,
        torsion_invariants=tuple(value for value in diagonal if value != 1),
        nonzero_invariants=diagonal,
    )


def comparison_profiles(data: DefectResolutionData | None = None) \
        -> dict[str, SmithProfile]:
    """Kernel/cokernel profiles of all named presentation comparisons."""

    if data is None:
        data = hexagon_defect_resolution()
    cycle_to_six = (data.occurrence_to_distinct_syzygies
                    * data.cycles_to_occurrence_syzygies)
    cycle_to_minimal = data.distinct_to_minimal_syzygy * cycle_to_six
    return {
        "faces-to-cycles": smith_profile(data.face_to_cycles),
        "cycles-to-occurrence": smith_profile(
            data.cycles_to_occurrence_syzygies),
        "occurrence-to-distinct": smith_profile(
            data.occurrence_to_distinct_syzygies),
        "distinct-to-minimal": smith_profile(
            data.distinct_to_minimal_syzygy),
        "cycles-to-distinct": smith_profile(cycle_to_six),
        "cycles-to-minimal": smith_profile(cycle_to_minimal),
    }


def _homogenize_matrix(source, target_ring, h) -> object:
    """Entrywise standard homogenisation, preserving zero and constants."""

    entries = []
    for entry in source.list():
        polynomial = target_ring(str(entry))
        entries.append(polynomial if polynomial == 0
                       else polynomial.homogenize(h))
    return matrix(target_ring, source.nrows(), source.ncols(), entries)


def homogeneous_resolutions(data: DefectResolutionData | None = None) \
        -> HomogeneousResolutionData:
    """Homogenise and freeze displayed ranks plus the minimal Betti data."""

    if data is None:
        data = hexagon_defect_resolution()
    ring = PolynomialRing(QQ, names=("a", "b", "h"), order="degrevlex")
    a, b, h = ring.gens()
    occurrence_d1 = _homogenize_matrix(data.occurrence_d1, ring, h)
    occurrence_d2 = _homogenize_matrix(data.occurrence_d2, ring, h)
    distinct_d1 = _homogenize_matrix(data.distinct_d1, ring, h)
    distinct_d2 = _homogenize_matrix(data.distinct_d2, ring, h)
    minimal_d1 = matrix(ring, 1, 2, [a - h, b - h])
    minimal_d2 = matrix(ring, 2, 1, [-(b - h), a - h])
    ideal = ring.ideal(a - h, b - h)
    singular_resolution = ideal.graded_free_resolution()
    singular_betti = tuple(
        (homological, degree, multiplicity)
        for homological in range(3)
        for degree, multiplicity in sorted(
            singular_resolution.betti(homological).items())
    )
    result = HomogeneousResolutionData(
        ring=ring,
        variables=(a, b, h),
        ideal=ideal,
        occurrence_d1=occurrence_d1,
        occurrence_d2=occurrence_d2,
        distinct_d1=distinct_d1,
        distinct_d2=distinct_d2,
        minimal_d1=minimal_d1,
        minimal_d2=minimal_d2,
        raw_graded_ranks=((0, 0, 1), (1, 1, 21),
                          (2, 1, 19), (2, 2, 1)),
        distinct_graded_ranks=((0, 0, 1), (1, 1, 6),
                               (2, 1, 4), (2, 2, 1)),
        minimal_betti=((0, 0, 1), (1, 1, 2), (2, 2, 1)),
        hilbert_numerator=ring.base_ring()["t"]("t^2 - 2*t + 1"),
        hilbert_series=ideal.hilbert_series(),
        singular_betti=singular_betti,
    )
    zero_raw = matrix(ring, 1, 20, 0)
    zero_six = matrix(ring, 1, 5, 0)
    zero_minimal = matrix(ring, 1, 1, 0)
    if occurrence_d1 * occurrence_d2 != zero_raw:
        raise ArithmeticError("homogeneous raw d^2 is nonzero")
    if distinct_d1 * distinct_d2 != zero_six:
        raise ArithmeticError("homogeneous six-generator d^2 is nonzero")
    if minimal_d1 * minimal_d2 != zero_minimal:
        raise ArithmeticError("homogeneous minimal d^2 is nonzero")
    return result


def _same_row_module(left, right) -> bool:
    """Mutual containment test for polynomial row modules."""

    left_module = left.row_module()
    right_module = right.row_module()
    base = left.base_ring()
    return (all(vector(base, row) in right_module for row in left.rows())
            and all(vector(base, row) in left_module for row in right.rows()))


def _homogeneous_syzygy_degrees(rows) -> tuple[int, ...]:
    """Internal degrees for syzygies on degree-one generators."""

    degrees = []
    for row in rows:
        row_degrees = {entry.degree() + 1 for entry in row if entry}
        if len(row_degrees) != 1:
            raise ArithmeticError(
                "Singular returned a nonhomogeneous syzygy generator")
        degrees.append(int(next(iter(row_degrees))))
    return tuple(sorted(degrees))


def homogeneous_singular_syzygy_checks(
    homogeneous: HomogeneousResolutionData | None = None,
) -> dict[str, object]:
    """Recompute both homogenised syzygy modules through Singular.

    This is independent of entrywise homogenising the displayed affine
    differentials.  It checks exact module equality and independently recovers
    the degree-one/degree-two free-rank split.
    """

    if homogeneous is None:
        homogeneous = homogeneous_resolutions()
    ring = homogeneous.ring
    raw_singular = ring.ideal(
        homogeneous.occurrence_d1.list()).syzygy_module()
    distinct_singular = ring.ideal(
        homogeneous.distinct_d1.list()).syzygy_module()
    return {
        "raw-module-equality": _same_row_module(
            homogeneous.occurrence_d2.transpose(), raw_singular),
        "distinct-module-equality": _same_row_module(
            homogeneous.distinct_d2.transpose(), distinct_singular),
        "raw-degrees": _homogeneous_syzygy_degrees(raw_singular.rows()),
        "distinct-degrees": _homogeneous_syzygy_degrees(
            distinct_singular.rows()),
    }


def singular_syzygy_checks(data: DefectResolutionData | None = None) \
        -> dict[str, bool]:
    """Independently compare the constructed kernels with Singular output."""

    if data is None:
        data = hexagon_defect_resolution()
    raw_singular = data.ring.ideal(data.occurrence_defects).syzygy_module()
    six_singular = data.ring.ideal(data.distinct_defects).syzygy_module()
    return {
        "raw-module-equality": _same_row_module(
            data.occurrence_d2.transpose(), raw_singular),
        "six-module-equality": _same_row_module(
            data.distinct_d2.transpose(), six_singular),
        "raw-singular-rank": raw_singular.nrows() == 20,
        "six-singular-rank": six_singular.nrows() == 5,
    }


def represented_u24_reciprocal_closure() -> ReciprocalClosureData:
    """Saturate the U(2,4) circuit ideal and compare with inverse elimination."""

    ring = PolynomialRing(QQ, names=("x0", "x1", "x2", "x3"),
                          order="degrevlex")
    variables = ring.gens()
    sym_variables = sp.symbols("x0:4")
    represented = sp.Matrix([[1, 0, 1, 1], [0, 1, 2, 3]])
    circuit_generators = tuple(
        ring(str(sp.expand(polynomial)))
        for _, polynomial in orlik_terao_polynomials(
            represented, sym_variables)
    )
    circuit_ideal = ring.ideal(circuit_generators)
    coordinate_product = ring.prod(variables)
    saturation, saturation_exponent = circuit_ideal.saturation(
        ring.ideal(coordinate_product))

    elimination_ring = PolynomialRing(
        QQ, names=("s", "t", "x0", "x1", "x2", "x3"), order="lex")
    s, t, ex0, ex1, ex2, ex3 = elimination_ring.gens()
    inverse_graph = elimination_ring.ideal(
        ex0 * s - 1,
        ex1 * t - 1,
        ex2 * (s + 2 * t) - 1,
        ex3 * (s + 3 * t) - 1,
    )
    eliminated = inverse_graph.elimination_ideal([s, t])
    elimination_closure = ring.ideal([
        ring(str(polynomial)) for polynomial in eliminated.groebner_basis()
    ])
    return ReciprocalClosureData(
        ring=ring,
        variables=variables,
        circuit_generators=circuit_generators,
        circuit_ideal=circuit_ideal,
        saturation=saturation,
        saturation_exponent=int(saturation_exponent),
        elimination_closure=elimination_closure,
        coordinate_product=coordinate_product,
    )


__all__ = [
    "SmithProfile",
    "DefectResolutionData",
    "HomogeneousResolutionData",
    "ReciprocalClosureData",
    "fundamental_cycle_basis",
    "associahedron_face_boundaries",
    "hexagon_defect_resolution",
    "smith_profile",
    "comparison_profiles",
    "homogeneous_resolutions",
    "homogeneous_singular_syzygy_checks",
    "singular_syzygy_checks",
    "represented_u24_reciprocal_closure",
]
