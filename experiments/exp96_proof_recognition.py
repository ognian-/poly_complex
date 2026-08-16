"""Experiment 96 -- locally replayable carrier proof certificates.

This no-argument Work-81 gate is deterministic and fail-fast.  Its expected
sides are rebuilt from primitive immutable tetrahedron tuples: no production
certificate verifier is used to manufacture an expected local-link, boundary,
chain, fundamental-group-word, or permutation result.

The gate deliberately keeps three conclusions apart.  ``RecognizedBall`` is
an opaque pinned-Work-61 Boolean wrapper, ``CertifiedBall`` is supported by a
locally replayed finite certificate and a named external topology adapter,
and ``RejectedCarrier`` has a replayable obstruction.  Bounded certificate
search may also return unknown; none of these checks asserts extensional
certificate coverage or termination of an unbounded dovetail.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import FrozenInstanceError, replace
import hashlib
import itertools
import json
from pathlib import Path
import re
import sys
from typing import Iterable, Sequence
from unittest import mock

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import arithmetic_macroball as am  # noqa: E402
from apoly import proof_recognition as pr  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp96 accepts no arguments")


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def rejects_either(thunk, text: str = "") -> bool:
    try:
        thunk()
    except (TypeError, ValueError) as error:
        return not text or text in str(error)
    return False


# ---------------------------------------------------------------------------
# Independent abstract-simplicial reconstruction
# ---------------------------------------------------------------------------


RawTet = tuple[int, int, int, int]
RawTets = tuple[RawTet, ...]


def strict_raw_tets(value: Iterable[Sequence[int]]) -> RawTets:
    """Independent strict canonicalizer used only on expected-side data."""

    if isinstance(value, (str, bytes)):
        raise TypeError("tetrahedra cannot be text")
    try:
        outer = tuple(value)
    except TypeError as error:
        raise TypeError("tetrahedra must be finite") from error
    answer: list[RawTet] = []
    for tetrahedron in outer:
        if type(tetrahedron) is not tuple or len(tetrahedron) != 4:
            raise TypeError("each tetrahedron must be one exact tuple of length four")
        if any(type(vertex) is not int for vertex in tetrahedron):
            raise TypeError("vertex names must be exact integers")
        support = tuple(sorted(tetrahedron))
        if len(set(support)) != 4:
            raise ValueError("a tetrahedron cannot repeat a vertex")
        answer.append(support)
    result = tuple(sorted(answer))
    if not result:
        raise ValueError("a carrier cannot be empty")
    if len(result) != len(set(result)):
        raise ValueError("a carrier cannot repeat a tetrahedron")
    return result


def simplex_faces(simplex: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    return tuple(simplex[:index] + simplex[index + 1 :]
                 for index in range(len(simplex)))


def simplices(tets: RawTets, dimension: int) -> tuple[tuple[int, ...], ...]:
    width = dimension + 1
    return tuple(sorted({face for tet in tets
                         for face in itertools.combinations(tet, width)}))


def triangle_counts(tets: RawTets) -> Counter[tuple[int, int, int]]:
    return Counter(face for tet in tets for face in itertools.combinations(tet, 3))


def boundary_triangles(tets: RawTets) -> tuple[tuple[int, int, int], ...]:
    return tuple(sorted(face for face, count in triangle_counts(tets).items()
                        if count == 1))


def connected_components(
    objects: Iterable[tuple[int, ...]],
    adjacency,
) -> tuple[frozenset[tuple[int, ...]], ...]:
    unseen = set(objects)
    components = []
    while unseen:
        start = min(unseen)
        found = {start}
        queue = deque((start,))
        unseen.remove(start)
        while queue:
            current = queue.popleft()
            for neighbor in sorted(adjacency(current)):
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    found.add(neighbor)
                    queue.append(neighbor)
        components.append(frozenset(found))
    return tuple(components)


def pure_surface_report(
    triangles: Iterable[tuple[int, int, int]],
) -> dict[str, object]:
    faces = tuple(sorted(tuple(sorted(face)) for face in triangles))
    if not faces or len(faces) != len(set(faces)):
        return {"valid": False, "kind": "invalid"}
    edges = tuple(sorted({edge for face in faces
                          for edge in itertools.combinations(face, 2)}))
    vertices = tuple(sorted({vertex for face in faces for vertex in face}))
    incidence = Counter(edge for face in faces
                        for edge in itertools.combinations(face, 2))
    face_neighbors = {
        face: tuple(other for other in faces if other != face
                    and len(set(face).intersection(other)) == 2)
        for face in faces
    }
    components = connected_components(faces, face_neighbors.__getitem__)
    boundary_edges = tuple(sorted(edge for edge, count in incidence.items()
                                  if count == 1))
    incidence_ok = all(count in (1, 2) for count in incidence.values())
    link_kinds = {}
    link_ok = True
    for vertex in vertices:
        link_edges = tuple(sorted(tuple(v for v in face if v != vertex)
                                  for face in faces if vertex in face))
        degrees = Counter(endpoint for edge in link_edges for endpoint in edge)
        link_vertices = set(degrees)
        adjacency = defaultdict(set)
        for left, right in link_edges:
            adjacency[left].add(right)
            adjacency[right].add(left)
        if link_vertices:
            seen = set()
            pending = [min(link_vertices)]
            while pending:
                item = pending.pop()
                if item in seen:
                    continue
                seen.add(item)
                pending.extend(sorted(adjacency[item] - seen, reverse=True))
            link_connected = seen == link_vertices
        else:
            link_connected = False
        degree_multiset = sorted(degrees.values())
        if link_connected and degree_multiset and all(value == 2 for value in degree_multiset):
            kind = "circle"
        elif (link_connected and degree_multiset
              and degree_multiset.count(1) == 2
              and all(value in (1, 2) for value in degree_multiset)):
            kind = "interval"
        else:
            kind = "invalid"
        link_kinds[vertex] = kind
        link_ok &= kind != "invalid"
    euler = len(vertices) - len(edges) + len(faces)
    closed = not boundary_edges
    kind = (
        "S2" if incidence_ok and link_ok and len(components) == 1
        and closed and euler == 2
        else "disk" if incidence_ok and link_ok and len(components) == 1
        and not closed and euler == 1
        else "invalid"
    )
    return {
        "valid": kind != "invalid",
        "kind": kind,
        "vertices": vertices,
        "edges": edges,
        "triangles": faces,
        "euler": euler,
        "components": components,
        "boundary_edges": boundary_edges,
        "vertex_link_kinds": tuple(sorted(link_kinds.items())),
    }


def graph_link_kind(edges: Iterable[tuple[int, int]]) -> str:
    edge_tuple = tuple(sorted(tuple(sorted(edge)) for edge in edges))
    if not edge_tuple or len(edge_tuple) != len(set(edge_tuple)):
        return "invalid"
    degree = Counter(vertex for edge in edge_tuple for vertex in edge)
    adjacency = defaultdict(set)
    for left, right in edge_tuple:
        adjacency[left].add(right)
        adjacency[right].add(left)
    pending = [min(degree)]
    reached = set()
    while pending:
        vertex = pending.pop()
        if vertex in reached:
            continue
        reached.add(vertex)
        pending.extend(sorted(adjacency[vertex] - reached, reverse=True))
    if reached != set(degree):
        return "invalid"
    values = sorted(degree.values())
    if all(value == 2 for value in values):
        return "circle"
    if values.count(1) == 2 and all(value in (1, 2) for value in values):
        return "interval"
    return "invalid"


def vertex_link_kind(tets: RawTets, vertex: int) -> str:
    link_faces = tuple(sorted(tuple(v for v in tet if v != vertex)
                              for tet in tets if vertex in tet))
    return str(pure_surface_report(link_faces)["kind"])


def edge_link_kind(tets: RawTets, edge: tuple[int, int]) -> str:
    link_edges = tuple(sorted(tuple(v for v in tet if v not in edge)
                              for tet in tets if set(edge).issubset(tet)))
    return graph_link_kind(link_edges)


def independent_ball_local_report(tets: RawTets) -> dict[str, object]:
    tets = strict_raw_tets(tets)
    counts = triangle_counts(tets)
    incidence_ok = all(value in (1, 2) for value in counts.values())
    dual = {tet: tuple(other for other in tets if other != tet
                       and len(set(tet).intersection(other)) == 3)
            for tet in tets}
    dual_connected = len(connected_components(tets, dual.__getitem__)) == 1
    vertices = simplices(tets, 0)
    edges = simplices(tets, 1)
    vlinks = tuple((vertex[0], vertex_link_kind(tets, vertex[0]))
                   for vertex in vertices)
    elinks = tuple((edge, edge_link_kind(tets, edge)) for edge in edges)
    boundary = boundary_triangles(tets)
    surface = pure_surface_report(boundary)
    valid = (
        incidence_ok
        and dual_connected
        and all(kind in ("S2", "disk") for _, kind in vlinks)
        and all(kind in ("circle", "interval") for _, kind in elinks)
        and surface["kind"] == "S2"
    )
    return {
        "valid": valid,
        "incidence_ok": incidence_ok,
        "dual_connected": dual_connected,
        "vertex_links": vlinks,
        "edge_links": elinks,
        "boundary": boundary,
        "boundary_report": surface,
    }


def boundary_matrix(
    tets: RawTets, dimension: int,
) -> tuple[tuple[tuple[int, ...], ...], tuple[tuple[int, ...], ...], sp.Matrix]:
    columns = simplices(tets, dimension)
    rows = simplices(tets, dimension - 1) if dimension else ()
    row_index = {simplex: index for index, simplex in enumerate(rows)}
    matrix = sp.zeros(len(rows), len(columns))
    if dimension == 0:
        return rows, columns, matrix
    for column, simplex in enumerate(columns):
        for removed, face in enumerate(simplex_faces(simplex)):
            matrix[row_index[face], column] += -1 if removed % 2 else 1
    return rows, columns, matrix


def independent_chain_data(tets: RawTets) -> tuple[sp.Matrix, ...]:
    return tuple(boundary_matrix(tets, dimension)[2] for dimension in range(4))


def independent_betti(tets: RawTets) -> tuple[int, int, int, int]:
    boundaries = independent_chain_data(tets)
    simplex_counts = tuple(len(simplices(tets, dimension)) for dimension in range(4))
    ranks = tuple(int(matrix.rank()) for matrix in boundaries)
    return tuple(simplex_counts[k] - ranks[k] - (ranks[k + 1] if k < 3 else 0)
                 for k in range(4))


def matrix_tuple(matrix: sp.Matrix) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(int(matrix[row, column]) for column in range(matrix.cols))
                 for row in range(matrix.rows))


def as_matrix(entries: tuple[tuple[int, ...], ...], columns_if_empty: int = 0) -> sp.Matrix:
    if type(entries) is not tuple or any(type(row) is not tuple for row in entries):
        raise TypeError("matrix entries must be immutable row tuples")
    if not entries:
        return sp.zeros(0, columns_if_empty)
    if any(any(type(value) is not int for value in row) for row in entries):
        raise TypeError("matrix entries must be exact integers")
    widths = {len(row) for row in entries}
    if len(widths) != 1:
        raise ValueError("matrix rows have unequal widths")
    return sp.Matrix(entries)


def independent_snapshot_matrix(snapshot: pr.IntegerMatrixSnapshot) -> sp.Matrix:
    if (
        type(snapshot.rows) is not int
        or type(snapshot.columns) is not int
        or type(snapshot.entries) is not tuple
        or len(snapshot.entries) != snapshot.rows
        or any(type(row) is not tuple or len(row) != snapshot.columns
               or any(type(value) is not int for value in row)
               for row in snapshot.entries)
    ):
        raise TypeError("malformed integer matrix snapshot")
    result = sp.zeros(snapshot.rows, snapshot.columns)
    for row in range(snapshot.rows):
        for column in range(snapshot.columns):
            result[row, column] = snapshot.entries[row][column]
    return result


def independently_replay_smith(
    source: sp.Matrix,
    left_entries: tuple[tuple[int, ...], ...],
    diagonal_entries: tuple[tuple[int, ...], ...],
    right_entries: tuple[tuple[int, ...], ...],
) -> tuple[int, ...]:
    left = as_matrix(left_entries)
    diagonal = as_matrix(diagonal_entries, source.cols)
    right = as_matrix(right_entries)
    if left.shape != (source.rows, source.rows):
        raise ValueError("left Smith transform has the wrong shape")
    if right.shape != (source.cols, source.cols):
        raise ValueError("right Smith transform has the wrong shape")
    if diagonal.shape != source.shape or left * source * right != diagonal:
        raise ValueError("Smith transform equation fails")
    if (left.rows and abs(int(left.det())) != 1) or (
        right.rows and abs(int(right.det())) != 1
    ):
        raise ValueError("Smith transforms are not unimodular")
    if any(diagonal[row, column] != 0
           for row in range(diagonal.rows)
           for column in range(diagonal.cols) if row != column):
        raise ValueError("claimed Smith matrix is not diagonal")
    nonzero = tuple(abs(int(diagonal[index, index]))
                    for index in range(min(diagonal.shape))
                    if diagonal[index, index] != 0)
    if any(right_value % left_value for left_value, right_value
           in zip(nonzero, nonzero[1:])):
        raise ValueError("Smith diagonal violates the divisibility chain")
    return nonzero


def independently_replay_smith_witness(witness: pr.SmithWitness) -> tuple[int, ...]:
    source = independent_snapshot_matrix(witness.matrix)
    return independently_replay_smith(
        source,
        witness.left.entries,
        witness.diagonal.entries,
        witness.right.entries,
    )


def independently_check_chain(boundaries: tuple[sp.Matrix, ...]) -> bool:
    return all(boundaries[dimension - 1] * boundaries[dimension] == sp.zeros(
                   boundaries[dimension - 1].rows, boundaries[dimension].cols,
               )
               for dimension in range(1, len(boundaries)))


def rank_mod_prime(matrix: sp.Matrix, prime: int) -> int:
    if type(prime) is not int or prime < 2:
        raise ValueError("a prime modulus is required")
    rows = [[int(matrix[row, column]) % prime for column in range(matrix.cols)]
            for row in range(matrix.rows)]
    rank = 0
    for column in range(matrix.cols):
        pivot = next((row for row in range(rank, matrix.rows)
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][column], -1, prime)
        rows[rank] = [(value * inverse) % prime for value in rows[rank]]
        for row in range(matrix.rows):
            if row == rank or not rows[row][column]:
                continue
            multiple = rows[row][column]
            rows[row] = [(left - multiple * right) % prime
                         for left, right in zip(rows[row], rows[rank])]
        rank += 1
        if rank == matrix.rows:
            break
    return rank


def betti_mod_prime(tets: RawTets, prime: int) -> tuple[int, int, int, int]:
    boundaries = independent_chain_data(tets)
    simplex_counts = tuple(len(simplices(tets, dimension)) for dimension in range(4))
    ranks = tuple(rank_mod_prime(matrix, prime) for matrix in boundaries)
    return tuple(simplex_counts[k] - ranks[k] - (ranks[k + 1] if k < 3 else 0)
                 for k in range(4))


# ---------------------------------------------------------------------------
# Independent deterministic pi_1 grammar and certificate evaluation
# ---------------------------------------------------------------------------


Word = tuple[int, ...]
Permutation = tuple[int, ...]


def free_reduce(word: Iterable[int]) -> Word:
    stack: list[int] = []
    for letter in word:
        if type(letter) is not int or letter == 0:
            raise ValueError("free-group letters must be nonzero exact integers")
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inverse_word(word: Word) -> Word:
    return tuple(-letter for letter in reversed(word))


def lex_spanning_tree(tets: RawTets) -> tuple[tuple[int, int], ...]:
    vertices = tuple(vertex[0] for vertex in simplices(tets, 0))
    edges = simplices(tets, 1)
    adjacency = defaultdict(list)
    for left, right in edges:
        adjacency[left].append(right)
        adjacency[right].append(left)
    if not vertices:
        return ()
    reached = {vertices[0]}
    tree: list[tuple[int, int]] = []
    while len(reached) < len(vertices):
        choices = sorted(tuple(sorted((left, right)))
                         for left in reached for right in adjacency[left]
                         if right not in reached)
        if not choices:
            raise ValueError("one-skeleton is disconnected")
        edge = choices[0]
        new = edge[1] if edge[0] in reached else edge[0]
        tree.append(edge)
        reached.add(new)
    return tuple(tree)


def deterministic_presentation(
    tets: RawTets,
) -> tuple[tuple[tuple[int, int], ...], tuple[tuple[int, int], ...], tuple[Word, ...]]:
    tree = lex_spanning_tree(tets)
    tree_set = set(tree)
    generators = tuple(edge for edge in simplices(tets, 1) if edge not in tree_set)
    generator_index = {edge: index + 1 for index, edge in enumerate(generators)}

    def edge_letter(left: int, right: int) -> Word:
        edge = tuple(sorted((left, right)))
        if edge in tree_set:
            return ()
        letter = generator_index[edge]
        return (letter if (left, right) == edge else -letter,)

    relators = []
    for a, b, c in simplices(tets, 2):
        relators.append(free_reduce(
            edge_letter(a, b) + edge_letter(b, c) + edge_letter(c, a)
        ))
    return tree, generators, tuple(relators)


def compose(left: Permutation, right: Permutation) -> Permutation:
    """Declared left-to-right action: multiply(left,right)[i]=right[left[i]]."""

    if len(left) != len(right):
        raise ValueError("permutation degrees differ")
    return tuple(right[left[index]] for index in range(len(left)))


def inverse_permutation(permutation: Permutation) -> Permutation:
    if tuple(sorted(permutation)) != tuple(range(len(permutation))):
        raise ValueError("not a permutation")
    answer = [0] * len(permutation)
    for source, target in enumerate(permutation):
        answer[target] = source
    return tuple(answer)


def evaluate_permutation_word(word: Word, images: tuple[Permutation, ...]) -> Permutation:
    if not images:
        if word:
            raise ValueError("nonempty word has no generator images")
        return ()
    degree = len(images[0])
    identity = tuple(range(degree))
    result = identity
    inverses = tuple(inverse_permutation(permutation) for permutation in images)
    for letter in word:
        index = abs(letter) - 1
        if index >= len(images):
            raise ValueError("word names an absent generator")
        image = images[index] if letter > 0 else inverses[index]
        result = compose(result, image)
    return result


def expand_conjugates(
    factors: Iterable[tuple[Word, int, int]], relators: tuple[Word, ...],
) -> Word:
    result: Word = ()
    for conjugator, relator_index, sign in factors:
        if type(relator_index) is not int or not 0 <= relator_index < len(relators):
            raise ValueError("relator index is out of range")
        if type(sign) is not int or sign not in (-1, 1):
            raise ValueError("relator sign must be exact +/-1")
        relator = relators[relator_index]
        if sign < 0:
            relator = inverse_word(relator)
        result = free_reduce(result + conjugator + relator + inverse_word(conjugator))
    return result


# ---------------------------------------------------------------------------
# Independent Work-80 oriented cone extraction
# ---------------------------------------------------------------------------


def carrier_vertex_key(vertex) -> tuple[int, int]:
    if type(vertex) is am.SemanticBoundaryVertex:
        return (0, vertex.semantic_identifier)
    if type(vertex) is am.BoundaryMeshVertex:
        return (1, vertex.owner_face)
    if type(vertex) is am.InteriorVertex:
        return (2, vertex.identifier)
    raise TypeError("unknown Work-80 carrier vertex sort")


def work80_vertex_code(vertex) -> int:
    rank, identifier = carrier_vertex_key(vertex)
    # Cantor-style disjoint signed presentation; Work-80 identifiers are
    # nonnegative, but the rank multiplier remains explicit and injective.
    return 3 * identifier + rank


def raw_work80_tets(macroball: am.Macroball) -> RawTets:
    return strict_raw_tets(tuple(tuple(work80_vertex_code(vertex)
                                      for vertex in tetrahedron.vertices)
                                 for tetrahedron in macroball.carrier.tetrahedra))


def parity(values: tuple[int, ...]) -> int:
    inversions = sum(values[left] > values[right]
                     for left in range(len(values))
                     for right in range(left + 1, len(values)))
    return -1 if inversions % 2 else 1


def independent_oriented_boundary(macroball: am.Macroball) -> Counter[tuple[int, ...]]:
    answer: Counter[tuple[int, ...]] = Counter()
    for tetrahedron in macroball.carrier.tetrahedra:
        coded = tuple(work80_vertex_code(vertex) for vertex in tetrahedron.vertices)
        for removed, face in enumerate(simplex_faces(coded)):
            support = tuple(sorted(face))
            positions = tuple(support.index(vertex) for vertex in face)
            answer[support] += (-1 if removed % 2 else 1) * parity(positions)
    return Counter({support: coefficient for support, coefficient in answer.items()
                    if coefficient})


def independent_tau_boundary(macroball: am.Macroball) -> Counter[tuple[int, ...]]:
    answer: Counter[tuple[int, ...]] = Counter()
    for face in macroball.semantic.faces:
        centre = work80_vertex_code(am.BoundaryMeshVertex(face.identifier))
        for index, vertex in enumerate(face.cycle):
            following = face.cycle[(index + 1) % len(face.cycle)]
            oriented = (
                work80_vertex_code(am.SemanticBoundaryVertex(vertex)),
                work80_vertex_code(am.SemanticBoundaryVertex(following)),
                centre,
            )
            support = tuple(sorted(oriented))
            answer[support] += parity(tuple(support.index(item) for item in oriented))
    return Counter({support: coefficient for support, coefficient in answer.items()
                    if coefficient})


def digest_raw_tets(tets: RawTets) -> str:
    payload = repr(strict_raw_tets(tets)).encode("ascii")
    return hashlib.sha256(payload).hexdigest()


TETRA_BALL: RawTets = ((0, 1, 2, 3),)
SHELL_ADDED: RawTets = strict_raw_tets((
    (0, 1, 2, 3),
    (0, 1, 2, 4),
))
ONE_TO_FOUR: RawTets = strict_raw_tets((
    (1, 2, 3, 4),
    (0, 2, 3, 4),
    (0, 1, 3, 4),
    (0, 1, 2, 4),
))
TWO_SIDE: RawTets = SHELL_ADDED
THREE_SIDE: RawTets = strict_raw_tets((
    (0, 1, 3, 4),
    (0, 2, 3, 4),
    (1, 2, 3, 4),
))
SOLID_TORUS: RawTets = strict_raw_tets(tuple(
    tuple((index + offset) % 7 for offset in range(4))
    for index in range(7)
))
# Sage's canonical 11-vertex triangulation was used once to transcribe this
# fixture.  The acceptance gate below treats these literal facets as input and
# independently rebuilds every chain matrix; Sage is not a verification oracle.
REAL_PROJECTIVE_THREE: RawTets = strict_raw_tets((
    (1, 2, 3, 7), (1, 2, 3, 11), (1, 2, 6, 9), (1, 2, 6, 11),
    (1, 2, 7, 9), (1, 3, 5, 10), (1, 3, 5, 11), (1, 3, 7, 10),
    (1, 4, 7, 9), (1, 4, 7, 10), (1, 4, 8, 9), (1, 4, 8, 10),
    (1, 5, 6, 8), (1, 5, 6, 11), (1, 5, 8, 10), (1, 6, 8, 9),
    (2, 3, 4, 8), (2, 3, 4, 11), (2, 3, 7, 8), (2, 4, 6, 10),
    (2, 4, 6, 11), (2, 4, 8, 10), (2, 5, 7, 8), (2, 5, 7, 9),
    (2, 5, 8, 10), (2, 5, 9, 10), (2, 6, 9, 10), (3, 4, 5, 9),
    (3, 4, 5, 11), (3, 4, 8, 9), (3, 5, 9, 10), (3, 6, 7, 8),
    (3, 6, 7, 10), (3, 6, 8, 9), (3, 6, 9, 10), (4, 5, 6, 7),
    (4, 5, 6, 11), (4, 5, 7, 9), (4, 6, 7, 10), (5, 6, 7, 8),
))
SAGE_POINCARE_SPHERE_LITERAL_DIGEST = (
    "1396ad445436a85cc8a12b0e080a4086db472d0695a8938c59b1ccf403149ae7"
)
SAGE_PUNCTURED_POINCARE_LITERAL_DIGEST = (
    "130965519d7563150b9896ca325790322c68972b460ec79a33dfd88491c3620c"
)
PUNCTURED_POINCARE: RawTets = strict_raw_tets((
    (1, 2, 4, 15), (1, 2, 6, 14), (1, 2, 6, 15), (1, 2, 9, 14),
    (1, 3, 4, 12), (1, 3, 4, 15), (1, 3, 7, 10), (1, 3, 7, 12),
    (1, 3, 10, 15), (1, 4, 9, 12), (1, 5, 6, 13), (1, 5, 6, 14),
    (1, 5, 8, 11), (1, 5, 8, 13), (1, 5, 11, 14), (1, 6, 13, 15),
    (1, 7, 8, 10), (1, 7, 8, 11), (1, 7, 11, 12), (1, 8, 10, 13),
    (1, 9, 11, 12), (1, 9, 11, 14), (1, 10, 13, 15), (2, 3, 5, 10),
    (2, 3, 5, 11), (2, 3, 7, 10), (2, 3, 7, 13), (2, 3, 11, 13),
    (2, 4, 9, 13), (2, 4, 11, 13), (2, 4, 11, 15), (2, 5, 8, 11),
    (2, 5, 8, 12), (2, 5, 10, 12), (2, 6, 10, 12), (2, 6, 10, 14),
    (2, 6, 12, 15), (2, 7, 9, 13), (2, 7, 9, 14), (2, 7, 10, 14),
    (2, 8, 11, 15), (2, 8, 12, 15), (3, 4, 5, 14), (3, 4, 5, 15),
    (3, 4, 12, 14), (3, 5, 10, 15), (3, 5, 11, 14), (3, 7, 12, 13),
    (3, 11, 13, 14), (3, 12, 13, 14), (4, 5, 6, 7), (4, 5, 6, 14),
    (4, 5, 7, 15), (4, 6, 7, 11), (4, 6, 10, 11), (4, 6, 10, 14),
    (4, 7, 11, 15), (4, 8, 9, 12), (4, 8, 9, 13), (4, 8, 10, 13),
    (4, 8, 10, 14), (4, 8, 12, 14), (4, 10, 11, 13), (5, 6, 7, 13),
    (5, 7, 9, 13), (5, 7, 9, 15), (5, 8, 9, 12), (5, 8, 9, 13),
    (5, 9, 10, 12), (5, 9, 10, 15), (6, 7, 11, 12), (6, 7, 12, 13),
    (6, 10, 11, 12), (6, 12, 13, 15), (7, 8, 10, 14), (7, 8, 11, 15),
    (7, 8, 14, 15), (7, 9, 14, 15), (8, 12, 14, 15), (9, 10, 11, 12),
    (9, 10, 11, 16), (9, 10, 15, 16), (9, 11, 14, 16), (9, 14, 15, 16),
    (10, 11, 13, 16), (10, 13, 15, 16), (11, 13, 14, 16),
    (12, 13, 14, 15), (13, 14, 15, 16),
))
POINCARE_RAW_TO_TWO_WORDS: tuple[Word, ...] = (
    (1,), (), (1, 2, -1), (), (1,), (1, 2, -1), (), (1,),
    (1, 2, -1), (-2, 1), (2,), (), (), (), (2, -1), (), (), (2, -1),
    (), (-1, 2), (2, -1), (), (2, -1), (2, -1), (1, 2, -1), (2,),
    (), (2,), (1, 2, -1), (), (2,), (2, -1), (), (), (-2, 1), (),
    (-2,), (1, -2), (), (-2,), (), (), (1, -2), (-2, 1), (1,),
    (-2, 1), (-2, 1), (), (), (), (), (-1,), (), (), (), (-1, 2),
    (-1,), (1, -2, -1), (-2,), (), (), (-2,), (), (-1,), (1, -2, -1),
    (2, 1, -2), (), (), (2,), (), (2, 1, -2), (2, -1, -2),
    (2, -1, -2), (), (-1,), (), (2, -1, -2), (), (2, 1, -2), (),
    (1, -2, -1), (), (-1, 2), (2, -1), (-1, 2), (2, -1, -2), (),
    (2, -1, -2), (2, 1, -2), (), (2, -1, -2),
)
POINCARE_TWO_BASE_PERMUTATIONS: tuple[Permutation, Permutation] = (
    (1, 5, 0, 11, 14, 17, 20, 23, 2, 29, 32, 35, 3, 38, 41, 4, 44,
     47, 49, 51, 53, 6, 40, 56, 7, 42, 8, 24, 36, 19, 9, 67, 21, 10,
     69, 71, 12, 31, 74, 13, 77, 18, 79, 15, 82, 16, 34, 87, 89, 78,
     55, 93, 57, 95, 22, 97, 48, 99, 25, 26, 65, 27, 52, 28, 104, 30,
     62, 94, 33, 75, 64, 110, 37, 106, 111, 39, 73, 112, 113, 91, 83,
     43, 54, 108, 45, 46, 63, 59, 102, 98, 92, 50, 116, 88, 117, 107,
     76, 119, 103, 114, 80, 58, 60, 61, 72, 66, 118, 68, 115, 70, 86,
     85, 84, 81, 90, 96, 105, 109, 100, 101),
    (3, 6, 9, 13, 0, 18, 22, 1, 27, 31, 2, 20, 37, 40, 21, 24, 4,
     48, 50, 5, 49, 39, 55, 41, 29, 7, 43, 62, 8, 11, 66, 38, 12, 15,
     10, 17, 30, 73, 53, 76, 78, 54, 14, 58, 32, 25, 16, 88, 90, 89,
     92, 56, 19, 47, 96, 98, 91, 23, 52, 68, 26, 101, 67, 33, 28, 61,
     106, 35, 45, 36, 34, 93, 105, 77, 71, 72, 97, 95, 87, 82, 42, 84,
     75, 44, 100, 80, 46, 86, 70, 102, 64, 115, 60, 114, 51, 110, 116,
     113, 59, 79, 57, 118, 63, 81, 65, 119, 74, 85, 69, 83, 109, 117,
     111, 107, 108, 104, 103, 99, 94, 112),
)


def independent_changed_region(
    before: RawTets, after: RawTets,
) -> tuple[RawTets, RawTets, tuple[tuple[int, int, int], ...]]:
    removed = tuple(sorted(set(before) - set(after)))
    inserted = tuple(sorted(set(after) - set(before)))
    removed_boundary = Counter(face for tet in removed
                               for face in itertools.combinations(tet, 3))
    inserted_boundary = Counter(face for tet in inserted
                                for face in itertools.combinations(tet, 3))
    interface = tuple(sorted(
        face for face in set(removed_boundary) | set(inserted_boundary)
        if removed_boundary[face] == inserted_boundary[face] == 1
    ))
    return removed, inserted, interface


def inverse_pair_replays(before: RawTets, after: RawTets) -> bool:
    removed, inserted, _ = independent_changed_region(before, after)
    forward = strict_raw_tets(tuple(tet for tet in before if tet not in removed) + inserted)
    backward = strict_raw_tets(tuple(tet for tet in after if tet not in inserted) + removed)
    return forward == after and backward == before


def independent_step_shape(
    step: pr.ConstructionStep, before: RawTets, after: RawTets,
) -> bool:
    removed = set(before) - set(after)
    inserted = set(after) - set(before)
    expected_sizes = {
        "shell-add": (0, 1),
        "shell-remove": (1, 0),
        "1-4": (1, 4),
        "4-1": (4, 1),
        "2-3": (2, 3),
        "3-2": (3, 2),
    }
    if (len(removed), len(inserted)) != expected_sizes[step.kind]:
        return False
    if step.kind == "shell-add":
        return inserted == {step.site} and step.inverse_site == step.site
    if step.kind == "shell-remove":
        return removed == {step.site} and step.inverse_site == step.site
    if step.kind == "1-4":
        fresh = step.inverse_site[0]
        outer = tuple(sorted(step.site))
        return removed == {outer} and inserted == {
            tuple(sorted((fresh, *face)))
            for face in itertools.combinations(outer, 3)
        }
    if step.kind == "4-1":
        fresh = step.site[0]
        outer = tuple(sorted(step.inverse_site))
        return inserted == {outer} and removed == {
            tuple(sorted((fresh, *face)))
            for face in itertools.combinations(outer, 3)
        }
    if step.kind == "2-3":
        face = tuple(sorted(step.site))
        apices = tuple(sorted(step.inverse_site))
        return removed == {tuple(sorted((apex, *face))) for apex in apices} \
            and inserted == {
                tuple(sorted((*apices, *edge)))
                for edge in itertools.combinations(face, 2)
            }
    edge = tuple(sorted(step.site))
    equator = tuple(sorted(step.inverse_site))
    return removed == {
        tuple(sorted((*edge, *pair)))
        for pair in itertools.combinations(equator, 2)
    } and inserted == {tuple(sorted((apex, *equator))) for apex in edge}


def all_local_state_checks(states: tuple[RawTets, ...]) -> bool:
    for state in states:
        report = independent_ball_local_report(state)
        if not report["valid"]:
            return False
        if any(value not in (1, 2) for value in triangle_counts(state).values()):
            return False
        if report["boundary_report"]["kind"] != "S2":
            return False
    return True


def independent_integer_oriented_boundary(
    tetrahedra: tuple[tuple[int, int, int, int], ...],
) -> Counter[tuple[int, int, int]]:
    chain: Counter[tuple[int, int, int]] = Counter()
    for tetrahedron in tetrahedra:
        for removed, face in enumerate(simplex_faces(tetrahedron)):
            support = tuple(sorted(face))
            sign = parity(tuple(support.index(vertex) for vertex in face))
            chain[support] += (-1 if removed % 2 else 1) * sign
    return Counter({face: coefficient for face, coefficient in chain.items()
                    if coefficient})


def independent_certificate_tau_chain(
    certificate: pr.MacroballConeCertificate,
) -> Counter[tuple[int, int, int]]:
    codes = {(record.sort, record.source_identifier): record.code
             for record in certificate.vertex_codes}
    chain: Counter[tuple[int, int, int]] = Counter()
    for face_identifier, cycle in certificate.macroball.semantic_faces:
        centre = codes[("mesh", face_identifier)]
        for index, vertex in enumerate(cycle):
            following = cycle[(index + 1) % len(cycle)]
            oriented = (codes[("semantic", vertex)],
                        codes[("semantic", following)], centre)
            support = tuple(sorted(oriented))
            chain[support] += parity(tuple(support.index(item) for item in oriented))
    return Counter({face: coefficient for face, coefficient in chain.items()
                    if coefficient})


def sparse_reindex(macroball: am.Macroball) -> am.Macroball:
    sphere = macroball.semantic
    vertex_map = tuple((vertex.identifier, 1000 + 17 * index)
                       for index, vertex in enumerate(reversed(sphere.vertices)))
    face_map = tuple((face.identifier, 9000 + 31 * index)
                     for index, face in enumerate(reversed(sphere.faces)))
    reindexed = am.reindex_semantic_sphere(
        sphere, vertex_map, face_map, f"sparse-{sphere.name}",
    )
    return am.canonical_macroball(reindexed)


def cone_panel() -> None:
    section("B. Generic Work-80 canonical-cone certificates")
    degree_zero = am.degree_n_macroball(0)[0]
    degree_one = am.degree_n_macroball(1, (811,))[0]
    degree_nine = am.degree_n_macroball(
        9, (101, 303, 505, 707, 909, 1111, 1313, 1515, 1717), -1,
    )[0]
    multi = am.G((
        am.SignedOccurrence(1, (5, 5, 101)),
        am.SignedOccurrence(-1, ()),
        am.SignedOccurrence(1, (2, 7, 13, 29)),
    ))
    sparse = sparse_reindex(degree_one)
    macroballs = (degree_zero, degree_one, degree_nine, multi, sparse)
    certificates = tuple(pr.certify_canonical_cone(ball) for ball in macroballs)

    check("B1 canonical-cone certification is generic over five distinct shapes",
          len({certificate.macroball.digest for certificate in certificates}) == 5
          and all(certificate.verifies() for certificate in certificates))
    check("B2 the panel includes degree 0, degree 1, high degree, and multi-block G",
          len(am.U(degree_zero)) == len(am.U(degree_one)) == len(am.U(degree_nine)) == 1
          and len(am.U(multi)) == 3
          and len(degree_nine.carrier.tetrahedra) == 52)
    check("B3 a sparse independent reindexing survives complete snapshot replay",
          min(vertex.identifier for vertex in sparse.semantic.vertices) >= 1000
          and min(face.identifier for face in sparse.semantic.faces) >= 9000
          and certificates[-1].macroball.rebuild() == sparse)
    check("B4 every integer carrier is independently a locally valid ball",
          all(independent_ball_local_report(
              strict_raw_tets(certificate.abstract_carrier.tetrahedra),
          )["valid"] for certificate in certificates))
    check("B5 every explicit integer coding is total, injective, and sort aware",
          all(
              len(certificate.vertex_codes)
              == len({record.code for record in certificate.vertex_codes})
              == len({(record.sort, record.source_identifier)
                      for record in certificate.vertex_codes})
              and {record.sort for record in certificate.vertex_codes}
              == {"semantic", "mesh", "interior"}
              for certificate in certificates
          ))
    check("B6 independent signed tetrahedral boundaries reproduce stored chains",
          all(independent_integer_oriented_boundary(
                  certificate.oriented_integer_tetrahedra,
              ) == Counter(dict(certificate.oriented_integer_boundary))
              for certificate in certificates))
    check("B7 independent face-tag stars reproduce every oriented cone boundary",
          all(independent_certificate_tau_chain(certificate)
              == independent_integer_oriented_boundary(
                  certificate.oriented_integer_tetrahedra,
              ) for certificate in certificates))
    check("B8 the abstract carrier is exactly the support erasure of oriented data",
          all(certificate.abstract_carrier.tetrahedra == strict_raw_tets(
                  certificate.oriented_integer_tetrahedra,
              ) and certificate.abstract_digest == certificate.abstract_carrier.digest
              for certificate in certificates))
    check("B9 the mod-three independent tag coding gives isomorphic raw carriers",
          all(
              len(raw_work80_tets(ball)) == len(certificate.abstract_carrier.tetrahedra)
              and independent_ball_local_report(raw_work80_tets(ball))["valid"]
              and independent_oriented_boundary(ball) == independent_tau_boundary(ball)
              for ball, certificate in zip(macroballs, certificates)
          ))

    target = certificates[1]
    swapped_tet = target.oriented_integer_tetrahedra[0]
    reversed_tet = (swapped_tet[1], swapped_tet[0], *swapped_tet[2:])
    changed_oriented = (reversed_tet,) + target.oriented_integer_tetrahedra[1:]
    check("B10 an odd tetrahedron-orientation change invalidates the certificate",
          not replace(target, oriented_integer_tetrahedra=changed_oriented).verifies())
    changed_boundary = list(target.oriented_integer_boundary)
    face, coefficient = changed_boundary[0]
    changed_boundary[0] = (face, -coefficient)
    check("B11 one boundary coefficient cannot be forged",
          not replace(target, oriented_integer_boundary=tuple(changed_boundary)).verifies())
    changed_code = replace(target.vertex_codes[0], sort="semantic")
    check("B12 one sort tag cannot be relabelled or spliced",
          not replace(
              target, vertex_codes=(changed_code,) + target.vertex_codes[1:],
          ).verifies())
    changed_snapshot = replace(
        target.macroball,
        evidence_digest=certificates[0].macroball.evidence_digest,
    )
    check("B13 evidence from a different semantic sphere cannot be transplanted",
          not replace(target, macroball=changed_snapshot).verifies())
    check("B14 a same-family abstract carrier splice fails the complete binding",
          not replace(
              target,
              abstract_carrier=certificates[2].abstract_carrier,
              abstract_digest=certificates[2].abstract_digest,
          ).verifies())
    check("B15 mutable and exact-type forgeries fail at the snapshot boundary",
          rejects(lambda: replace(
              target.macroball,
              oriented_tetrahedra=list(target.macroball.oriented_tetrahedra),
          ), TypeError, "immutable")
          and rejects(lambda: pr.MacroballSnapshot.from_macroball(object()),
                      TypeError, "exact Work-80 Macroball"))
    check("B16 snapshots and certificates are frozen after issuance",
          rejects(lambda: setattr(target.macroball, "semantic_name", "changed"),
                  FrozenInstanceError)
          and rejects(lambda: setattr(target, "vertex_codes", ()),
                      FrozenInstanceError))


def independent_state_tets(state: pr.ConstructionState) -> RawTets:
    payload = json.loads(state.serialization)
    if (
        type(payload) is not dict
        or payload.get("format") != "apoly.abstract-simplicial-3"
        or payload.get("version") != 1
        or type(payload.get("tetrahedra")) is not list
    ):
        raise ValueError("unexpected construction-state serialization")
    return strict_raw_tets(tuple(tuple(tet) for tet in payload["tetrahedra"]))


def history_panel() -> None:
    section("C. Shelling and bistellar construction histories")
    shell_steps = (
        pr.ConstructionStep("shell-add", (0, 1, 2, 4), (0, 1, 2, 4)),
        pr.ConstructionStep("shell-remove", (0, 1, 2, 4), (0, 1, 2, 4)),
    )
    one_four_steps = (
        pr.ConstructionStep("1-4", (0, 1, 2, 3), (4,)),
        pr.ConstructionStep("4-1", (4,), (0, 1, 2, 3)),
    )
    two_three_steps = (
        pr.ConstructionStep("shell-add", (0, 1, 2, 4), (0, 1, 2, 4)),
        pr.ConstructionStep("2-3", (0, 1, 2), (3, 4)),
        pr.ConstructionStep("3-2", (3, 4), (0, 1, 2)),
        pr.ConstructionStep("shell-remove", (0, 1, 2, 4), (0, 1, 2, 4)),
    )
    two_face_shell_steps = (
        pr.ConstructionStep("shell-add", (0, 1, 2, 4), (0, 1, 2, 4)),
        pr.ConstructionStep("shell-add", (0, 1, 3, 4), (0, 1, 3, 4)),
        pr.ConstructionStep("shell-remove", (0, 1, 3, 4), (0, 1, 3, 4)),
        pr.ConstructionStep("shell-remove", (0, 1, 2, 4), (0, 1, 2, 4)),
    )
    three_face_shell_steps = (
        pr.ConstructionStep("shell-add", (0, 1, 2, 4), (0, 1, 2, 4)),
        pr.ConstructionStep("2-3", (0, 1, 2), (3, 4)),
        pr.ConstructionStep("shell-add", (0, 1, 2, 3), (0, 1, 2, 3)),
        pr.ConstructionStep("shell-remove", (0, 1, 2, 3), (0, 1, 2, 3)),
        pr.ConstructionStep("3-2", (3, 4), (0, 1, 2)),
        pr.ConstructionStep("shell-remove", (0, 1, 2, 4), (0, 1, 2, 4)),
    )
    histories = tuple(pr.certify_history(steps) for steps in (
        shell_steps,
        one_four_steps,
        two_three_steps,
        two_face_shell_steps,
        three_face_shell_steps,
    ))
    raw_states = tuple(tuple(independent_state_tets(state) for state in history.states)
                       for history in histories)

    check("C1 all six named move directions replay from the literal tetrahedron",
          all(history.verifies() for history in histories)
          and {step.kind for history in histories for step in history.steps}
          == {"shell-add", "shell-remove", "1-4", "4-1", "2-3", "3-2"})
    check("C2 independent tetrahedron counts recover every expected history",
          tuple(tuple(len(state) for state in states) for states in raw_states)
          == ((1, 2, 1), (1, 4, 1), (1, 2, 3, 2, 1),
              (1, 2, 3, 2, 1), (1, 2, 3, 4, 3, 2, 1)))
    check("C3 every stored state is independently a local manifold with S2 boundary",
          all(all_local_state_checks(states) for states in raw_states))
    check("C4 every triangle link has the independently required one/two incidence",
          all(all(count in (1, 2) for count in triangle_counts(state).values())
                  for states in raw_states for state in states))
    check("C5 stored boundary triangles equal independent incidence boundaries",
          all(state_record.boundary_triangles == boundary_triangles(raw)
                  for history, states in zip(histories, raw_states)
                  for state_record, raw in zip(history.states, states)))
    check("C6 stored vertex links agree with independent disk/sphere reconstruction",
          all(
              state_record.vertex_link_kinds
              == tuple((vertex, "D2" if kind == "disk" else kind)
                       for vertex, kind in independent_ball_local_report(raw)["vertex_links"])
              for history, states in zip(histories, raw_states)
              for state_record, raw in zip(history.states, states)
          ))
    check("C7 stored edge links agree with independent interval/circle reconstruction",
          all(
              state_record.edge_link_kinds
              == tuple((edge, "S1" if kind == "circle" else kind)
                       for edge, kind in independent_ball_local_report(raw)["edge_links"])
              for history, states in zip(histories, raw_states)
              for state_record, raw in zip(history.states, states)
          ))
    check("C8 every named changed star has the exact independent forward/inverse shape",
          all(inverse_pair_replays(states[index], states[index + 1])
                  and independent_step_shape(step, states[index], states[index + 1])
              for history, states in zip(histories, raw_states)
              for index, step in enumerate(history.steps)))
    check("C9 bistellar moves preserve the literal boundary at every occurrence",
          all(boundary_triangles(states[index]) == boundary_triangles(states[index + 1])
              for history, states in zip(histories, raw_states)
              for index, step in enumerate(history.steps)
              if step.kind in {"1-4", "4-1", "2-3", "3-2"}))
    check("C10 each positive shell add changes exactly its named tetrahedron",
          all(set(before) < set(after) and len(after) == len(before) + 1
              for before, after in (
                  (raw_states[0][0], raw_states[0][1]),
                  (raw_states[3][1], raw_states[3][2]),
                  (raw_states[4][2], raw_states[4][3]),
              )))
    check("C11 independent old/new face intersections have shell widths 1, 2, and 3",
          tuple(len(set(boundary_triangles(before))
                    & set(itertools.combinations(next(iter(set(after) - set(before))), 3)))
                for before, after in (
                    (raw_states[0][0], raw_states[0][1]),
                    (raw_states[3][1], raw_states[3][2]),
                    (raw_states[4][2], raw_states[4][3]),
                )) == (1, 2, 3))
    check("C12 exact before/after digests bind every sealed instruction",
          all(step.before_digest == history.states[index].rebuild_carrier().digest
                  and step.after_digest == history.states[index + 1].rebuild_carrier().digest
              for history in histories for index, step in enumerate(history.steps)))

    relabel = ((0, 41), (1, -7), (2, 900), (3, 2), (4, 66))
    endpoint = pr.CarrierSnapshot.from_tetrahedra(tuple(
        tuple(dict(relabel)[vertex] for vertex in tet) for tet in ONE_TO_FOUR
    ))
    relabelled = pr.certify_history((one_four_steps[0],), endpoint, relabel)
    check("C13 a complete nonmonotone terminal simplicial bijection is replayed",
          relabelled.verifies() and relabelled.endpoint == endpoint
          and dict(relabelled.endpoint_vertex_map) == dict(relabel))

    first = histories[0]
    stale_step = replace(first.steps[0], before_digest=first.steps[0].after_digest)
    check("C14 a stale before-state digest invalidates an otherwise legal step",
          not replace(first, steps=(stale_step,) + first.steps[1:]).verifies())
    wrong_inverse = replace(histories[2].steps[1], inverse_site=(0, 3))
    check("C15 a wrong inverse site cannot pass a 2-to-3 star guard",
          not replace(
              histories[2],
              steps=(histories[2].steps[0], wrong_inverse, *histories[2].steps[2:]),
          ).verifies())
    bad_state = replace(first.states[1], vertex_link_kinds=first.states[1].vertex_link_kinds[:-1])
    first_link = first.states[1].vertex_link_kinds[0]
    forged_sphere_state = replace(
        first.states[1],
        vertex_link_kinds=((first_link[0], "S2"), *first.states[1].vertex_link_kinds[1:]),
    )
    check("C16 deleted and forged-sphere local-link records invalidate the history",
          not replace(first, states=(first.states[0], bad_state, first.states[2])).verifies()
          and not replace(
              first,
              states=(first.states[0], forged_sphere_state, first.states[2]),
          ).verifies())
    check("C17 a same-size state splice from another history is detected",
          not replace(
              histories[3],
              states=(*histories[3].states[:2], histories[2].states[2],
                      *histories[3].states[3:]),
          ).verifies())
    stale_map = relabelled.endpoint_vertex_map[:-1] + ((4, 2),)
    check("C18 a nonbijective or stale terminal vertex map fails closed",
          not replace(relabelled, endpoint_vertex_map=stale_map).verifies())
    check("C19 a reversed 4-to-1 instruction without retained outer data is rejected",
          rejects(lambda: pr.certify_history((
              pr.ConstructionStep("4-1", (4,), ()),
          )), ValueError, "needs a vertex and inverse outer tetrahedron"))
    check("C20 an old apex cannot masquerade as the fresh 1-to-4 vertex",
          rejects(lambda: pr.certify_history((
              pr.ConstructionStep("1-4", (0, 1, 2, 3), (3,)),
          )), ValueError, "genuinely fresh"))
    check("C21 an attachment with a stray lower-dimensional intersection is rejected",
          rejects(lambda: pr.certify_history((
              pr.ConstructionStep("shell-add", (0, 1, 2, 4), (0, 1, 2, 4)),
              pr.ConstructionStep("shell-add", (0, 1, 3, 5), (0, 1, 3, 5)),
              pr.ConstructionStep("shell-add", (0, 2, 4, 5), (0, 2, 4, 5)),
          )), ValueError, "stray lower-dimensional"))
    check("C22 a whole-boundary four-face shell attachment is forbidden",
          rejects(lambda: pr.certify_history((
              pr.ConstructionStep("1-4", (0, 1, 2, 3), (4,)),
              pr.ConstructionStep("shell-add", (0, 1, 2, 3), (0, 1, 2, 3)),
          )), ValueError, "one, two, or three faces"))
    mutable_steps = list(shell_steps)
    frozen_history = pr.certify_history(mutable_steps)
    mutable_steps.clear()
    check("C23 later mutation of a source sequence cannot alter a sealed history",
          frozen_history.verifies() and len(frozen_history.steps) == 2)
    check("C24 mutable nested sites and Boolean vertices fail exact-type checks",
          rejects(lambda: pr.ConstructionStep("1-4", [0, 1, 2, 3], (4,)),
                  TypeError, "immutable tuples")
          and rejects(lambda: pr.ConstructionStep("1-4", (0, 1, 2, True), (4,)),
                      TypeError, "exact integers"))
    check("C25 the history conclusion remains tied to the named preservation theorem",
          histories[0].preservation_theorem
          == pr.PACHNER_SHELLING_BALL_PRESERVATION
          and "shelling" in histories[0].preservation_theorem
          and "bistellar" in histories[0].preservation_theorem
          and not replace(
              histories[0], preservation_theorem="unnamed preservation claim",
          ).verifies())


def changed_matrix_snapshot(
    snapshot: pr.IntegerMatrixSnapshot, row: int, column: int, delta: int = 1,
) -> pr.IntegerMatrixSnapshot:
    entries = [list(values) for values in snapshot.entries]
    entries[row][column] += delta
    return pr.IntegerMatrixSnapshot(
        snapshot.rows, snapshot.columns, tuple(tuple(values) for values in entries),
    )


def homology_panel() -> None:
    section("D. Integral chains, Smith transforms, and quotient homology")
    raw_panel = (TETRA_BALL, SHELL_ADDED, ONE_TO_FOUR, REAL_PROJECTIVE_THREE)
    carriers = tuple(pr.CarrierSnapshot.from_tetrahedra(tets) for tets in raw_panel)
    certificates = tuple(pr.integral_homology_certificate(carrier)
                         for carrier in carriers)

    check("D1 all four integral certificates replay exactly",
          all(certificate.verifies() for certificate in certificates))
    check("D2 primitive simplex bases and boundary matrices are independently rebuilt",
          all(
              certificate.chain.simplices
              == tuple(simplices(tets, dimension) for dimension in range(4))
              and tuple(independent_snapshot_matrix(matrix)
                        for matrix in certificate.chain.boundaries)
              == independent_chain_data(tets)
              for tets, certificate in zip(raw_panel, certificates)
          ))
    check("D3 every independently rebuilt chain satisfies d squared equals zero",
          all(independently_check_chain(independent_chain_data(tets))
              for tets in raw_panel))
    all_smith = tuple(
        witness
        for certificate in certificates
        for degree in certificate.degrees
        for witness in (degree.boundary_smith, degree.kernel_quotient_smith)
    )
    check("D4 all 32 Smith equalities are independently exact over the integers",
          len(all_smith) == 32
          and all(independently_replay_smith_witness(witness)
                  == tuple(witness.nonzero_diagonal)
                  for witness in all_smith))
    check("D5 every Smith change of basis is independently unimodular",
          all(
              (not witness.left.rows
               or abs(int(independent_snapshot_matrix(witness.left).det())) == 1)
              and (not witness.right.rows
                   or abs(int(independent_snapshot_matrix(witness.right).det())) == 1)
              for witness in all_smith
          ))
    check("D6 every nonzero Smith diagonal obeys positivity and divisibility",
          all(
              all(value > 0 for value in witness.nonzero_diagonal)
              and all(right % left == 0 for left, right
                      in zip(witness.nonzero_diagonal,
                             witness.nonzero_diagonal[1:]))
              for witness in all_smith
          ))

    quotient_replays = []
    for certificate in certificates:
        for degree, witness in enumerate(certificate.degrees):
            boundary = independent_snapshot_matrix(certificate.chain.boundaries[degree])
            right = independent_snapshot_matrix(witness.boundary_smith.right)
            if degree < 3:
                following = independent_snapshot_matrix(
                    certificate.chain.boundaries[degree + 1],
                )
            else:
                following = sp.zeros(len(certificate.chain.simplices[degree]), 0)
            coordinates = right.inv() * following
            rank = int(boundary.rank())
            stored_coordinates = independent_snapshot_matrix(
                witness.next_boundary_in_smith_domain,
            )
            quotient = coordinates[rank:, :]
            quotient_source = independent_snapshot_matrix(
                witness.kernel_quotient_smith.matrix,
            )
            quotient_rank = int(quotient.rank())
            free_rank = coordinates.rows - rank - quotient_rank
            torsion = tuple(value for value
                            in witness.kernel_quotient_smith.nonzero_diagonal
                            if value > 1)
            quotient_replays.append(
                boundary * following == sp.zeros(boundary.rows, following.cols)
                and all(coordinates[row, column] == 0
                        for row in range(rank)
                        for column in range(coordinates.cols))
                and coordinates == stored_coordinates
                and quotient == quotient_source
                and witness.free_rank == free_rank
                and witness.torsion_invariants == torsion
            )
    check("D7 every image lies in the exact integer kernel and quotient coordinates replay",
          len(quotient_replays) == 16 and all(quotient_replays))
    check("D8 the three constructed balls have exactly integral ball homology",
          all(certificate.is_integral_homology_ball
              and certificate.signature == (
                  (0, 1, ()), (1, 0, ()), (2, 0, ()), (3, 0, ()),
              ) for certificate in certificates[:3]))
    rp3 = certificates[-1]
    check("D9 the RP3 control has Z/2 in H1 rather than only a Betti signature",
          rp3.signature == (
              (0, 1, ()), (1, 0, (2,)), (2, 0, ()), (3, 1, ()),
          ) and not rp3.is_integral_homology_ball)
    check("D10 independent rational and modular ranks expose the RP3 torsion jump",
          independent_betti(REAL_PROJECTIVE_THREE) == (1, 0, 0, 1)
          and betti_mod_prime(REAL_PROJECTIVE_THREE, 2) == (1, 1, 1, 1)
          and betti_mod_prime(REAL_PROJECTIVE_THREE, 3) == (1, 0, 0, 1))

    valid = certificates[0]
    source_smith = valid.degrees[1].boundary_smith
    changed_diagonal = changed_matrix_snapshot(source_smith.diagonal, 0, 0)
    check("D11 changing one Smith diagonal entry breaks the transform equation",
          not replace(source_smith, diagonal=changed_diagonal).verifies())
    identity = pr.IntegerMatrixSnapshot(2, 2, ((1, 0), (0, 1)))
    doubled = pr.IntegerMatrixSnapshot(2, 2, ((2, 0), (0, 2)))
    check("D12 an exact equation with nonunimodular left transform is rejected",
          not pr.SmithWitness(identity, doubled, doubled, identity).verifies())
    indivisible = pr.IntegerMatrixSnapshot(2, 2, ((2, 0), (0, 3)))
    check("D13 a diagonal equality with 2 not dividing 3 is not Smith evidence",
          not pr.SmithWitness(
              indivisible, indivisible, identity, identity,
          ).verifies())
    bad_boundary = changed_matrix_snapshot(valid.chain.boundaries[1], 0, 0)
    bad_chain = replace(
        valid.chain,
        boundaries=(valid.chain.boundaries[0], bad_boundary,
                    *valid.chain.boundaries[2:]),
    )
    check("D14 an altered boundary matrix cannot survive carrier reconstruction",
          not replace(valid, chain=bad_chain).verifies())
    degree_zero = valid.degrees[0]
    bad_coordinates = changed_matrix_snapshot(
        degree_zero.next_boundary_in_smith_domain, 0, 0,
    )
    check("D15 one forged kernel-coordinate entry invalidates the degree witness",
          not replace(
              degree_zero, next_boundary_in_smith_domain=bad_coordinates,
          ).verifies(valid.chain))
    rp3_degree_one = rp3.degrees[1]
    check("D16 deleting the actual torsion invariant invalidates the RP3 witness",
          not replace(rp3_degree_one, torsion_invariants=()).verifies(rp3.chain))
    check("D17 Boolean dimensions and mutable matrix rows fail exact-type admission",
          rejects(lambda: pr.IntegerMatrixSnapshot(True, 1, ((0,),)),
                  TypeError, "exact integers")
          and rejects(lambda: pr.IntegerMatrixSnapshot(1, 1, ([0],)),
                      TypeError, "exact integer row tuples"))
    check("D18 homology records and their nested matrix payloads are immutable",
          rejects(lambda: setattr(valid, "degrees", ()), FrozenInstanceError)
          and rejects(lambda: setattr(source_smith.matrix, "rows", 99),
                      FrozenInstanceError))


def independent_signed_sorted_boundary(
    tets: RawTets, signs: tuple[int, ...],
) -> Counter[tuple[int, int, int]]:
    if len(tets) != len(signs):
        raise ValueError("one sign is required per tetrahedron")
    chain: Counter[tuple[int, int, int]] = Counter()
    for tetrahedron, sign in zip(tets, signs):
        if type(sign) is not int or sign not in (-1, 1):
            raise ValueError("orientation signs are exact +/-1")
        for removed, face in enumerate(simplex_faces(tetrahedron)):
            chain[face] += sign * (-1 if removed % 2 else 1)
    return Counter({face: coefficient for face, coefficient in chain.items()
                    if coefficient})


def trust_partition_panel() -> None:
    section("A. Nominal wrappers, immutable snapshots, and trust partition")
    source = [[0, 1, 2, 3]]
    carrier = pr.CarrierSnapshot.from_tetrahedra(source)
    digest = carrier.digest
    source[0][0] = 99
    source.clear()
    check("A1 carrier admission snapshots mutable source data immediately",
          carrier.tetrahedra == TETRA_BALL and carrier.digest == digest)
    check("A2 snapshot rebuilding is literal and its digest binds all tetrahedra",
          carrier.rebuild().tetrahedra == TETRA_BALL
          and pr.CarrierSnapshot.from_tetrahedra(SHELL_ADDED).digest != digest)
    check("A3 duplicate, Boolean, and mutable nested payloads fail strict snapshots",
          rejects_either(lambda: pr.CarrierSnapshot(((0, 1, 2, True),)))
          and rejects_either(lambda: pr.CarrierSnapshot(
              ((0, 1, 2, 3), (0, 1, 2, 3)),
          ))
          and rejects(lambda: pr.CarrierSnapshot(([0, 1, 2, 3],)),
                      TypeError, "exact immutable"))
    check("A4 issued carrier snapshots are frozen",
          rejects(lambda: setattr(carrier, "tetrahedra", SHELL_ADDED),
                  FrozenInstanceError))

    recognized = pr.recognize_trusted(carrier)
    cone = pr.certify_canonical_cone(am.degree_n_macroball(2, (19, 101))[0])
    certified_cone = pr.certify_ball(cone)
    invalid = pr.CarrierSnapshot.from_tetrahedra((
        (0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 2, 5),
    ))
    rejected = pr.reject_carrier(invalid)
    check("A5 the three outcomes are exact disjoint non-inheriting nominal types",
          type(recognized) is pr.RecognizedBall
          and type(certified_cone) is pr.CertifiedBall
          and type(rejected) is pr.RejectedCarrier
          and not issubclass(pr.RecognizedBall, pr.CertifiedBall)
          and not issubclass(pr.RejectedCarrier, pr.CertifiedBall))
    check("A6 only CertifiedBall advertises a locally replayable positive proof",
          recognized.locally_replayable is False
          and certified_cone.locally_replayable is True
          and not hasattr(rejected, "locally_replayable"))
    check("A7 the retained Work-61 wrapper replays only through its pinned backend",
          recognized.verifies_trusted_adapter()
          and recognized.trust_kind == "trusted-work61-opaque-regina-boolean"
          and recognized.backend_distribution == "regina")
    check("A8 an opaque Boolean or trusted wrapper cannot cross the proof constructor",
          rejects(lambda: pr.certify_ball(True), TypeError, "exact Work-81 proof")
          and rejects(lambda: pr.certify_ball(recognized), TypeError,
                      "exact Work-81 proof"))
    check("A9 cross-wrapper carrier and proof substitutions fail at construction",
          rejects(lambda: pr.CertifiedBall(
              carrier, recognized, "guarded-construction-history",
          ), ValueError, "matching replayable proof")
          and rejects(lambda: pr.RecognizedBall(
              certified_cone, "regina", "7.4.1", "7.4", "fake",
          ), ValueError, "malformed trusted"))
    with mock.patch.object(pr, "recognize_b3_decision", return_value=True):
        monkeypatch_closed = rejects(
            lambda: pr.recognize_trusted(carrier), AttributeError,
        )
    check("A10 a monkeypatched raw backend Boolean is not relabelled as recognition evidence",
          monkeypatch_closed)

    history = pr.certify_history((
        pr.ConstructionStep("1-4", (0, 1, 2, 3), (4,)),
    ))
    simple = pr.simply_connected_boundary_certificate(carrier)
    with mock.patch.object(
        pr, "recognize_b3_decision",
        side_effect=AssertionError("certificate replay touched trusted backend"),
    ) as backend_spy:
        replay_without_backend = (
            cone.verifies()
            and history.verifies()
            and simple.verifies()
            and pr.certify_ball(history).locally_replayable
        )
    check("A11 all three positive proof grammars replay with Work-61 disabled",
          replay_without_backend and backend_spy.call_count == 0)
    with mock.patch.object(pr, "recognize_b3_decision", side_effect=ImportError("disabled")):
        recognized_disabled = recognized.verifies_trusted_adapter()
    check("A12 the trusted wrapper, unlike local proofs, cannot replay while backend is disabled",
          recognized_disabled is False)
    check("A13 changing opaque backend metadata invalidates trusted replay",
          rejects(lambda: replace(recognized, backend_iso_sig="forged"),
                  ValueError, "does not replay"))
    check("A14 a local singularity produces a replayable rejection, not a false Boolean",
          rejected.reason is pr.RejectionReason.INVALID_LOCAL_MANIFOLD
          and rejected.verifies()
          and rejected.finite_quotient is None)
    check("A15 a false backend result is not itself a negative local certificate",
          rejects(lambda: pr.RejectedCarrier(
              carrier, pr.RejectionReason.INVALID_LOCAL_MANIFOLD,
              "opaque backend said false",
          ), ValueError, "replayable exact obstruction"))
    check("A16 outcome wrappers and proof payloads are frozen",
          rejects(lambda: setattr(recognized, "locally_replayable", True),
                  FrozenInstanceError)
          and rejects(lambda: setattr(certified_cone, "proof", None),
                      FrozenInstanceError)
          and rejects(lambda: setattr(rejected, "reason", None),
                      FrozenInstanceError))
    check("A17 exact Booleans prevent integer truthiness from forging local replay",
          rejects(lambda: pr.CertifiedBall(
              certified_cone.carrier, cone, "literal-simplicial-cone", 1,
          ), ValueError, "matching replayable proof")
          and rejects(lambda: pr.RecognizedBall(
              carrier, "regina", "7.4.1", "7.4", "fake", locally_replayable=0,
          ), ValueError, "malformed trusted"))
    disconnected = pr.CarrierSnapshot.from_tetrahedra((
        (0, 1, 2, 3), (10, 11, 12, 13),
    ))
    disconnected_rejection = pr.reject_carrier(disconnected)
    check("A18 two disjoint tetrahedra produce an exact local/disconnected rejection",
          disconnected_rejection.reason is pr.RejectionReason.INVALID_LOCAL_MANIFOLD
          and disconnected_rejection.verifies()
          and not disconnected.rebuild().local_certificate().valid)
    solid_torus = pr.CarrierSnapshot.from_tetrahedra(SOLID_TORUS)
    torus_boundary = pure_surface_report(boundary_triangles(SOLID_TORUS))
    torus_rejection = pr.reject_carrier(solid_torus)
    check("A19 a locally valid solid torus is rejected by its non-S2 boundary",
          solid_torus.rebuild().local_certificate().valid
          and torus_boundary["euler"] == 0
          and torus_boundary["kind"] == "invalid"
          and torus_rejection.reason is pr.RejectionReason.NOT_ONE_S2_BOUNDARY
          and torus_rejection.verifies())
    check("A20 the torus boundary cannot be forged into an oriented S2 cap",
          rejects(lambda: pr.oriented_capping_certificate(solid_torus),
                  ValueError, "exactly one connected S2 boundary"))


def positive_pi1_panel() -> None:
    section("E. Deterministic pi1 grammar and positive normal-closure proof")
    carrier = pr.CarrierSnapshot.from_tetrahedra(TETRA_BALL)
    presentation = pr.deterministic_presentation(carrier)
    tree, generators, relators = deterministic_presentation(TETRA_BALL)
    check("E1 the production root/tree/generator grammar is independently regenerated",
          presentation.root == 0
          and presentation.tree_edges == tree
          and presentation.generator_edges == generators
          and presentation.relator_words == relators
          and presentation.verifies())
    check("E2 the tetrahedron raw presentation has three generators and four relators",
          presentation.generator_count == 3
          and presentation.relator_words
          == ((1,), (2,), (3,), (1, 3, -2)))
    check("E3 each relator is bound in order to its independently sorted triangle",
          presentation.relator_triangles == simplices(TETRA_BALL, 2)
          and len(presentation.relator_triangles) == 4)
    check("E4 free reduction and inverse words use exact signed one-based letters",
          free_reduce((1, 2, -2, -1, 3)) == (3,)
          and inverse_word((1, -2, 3)) == (-3, 2, -1)
          and pr.free_reduce((1, 2, -2, -1, 3)) == (3,)
          and pr.inverse_word((1, -2, 3)) == (-3, 2, -1))

    triviality = pr.trivial_pi1_certificate(presentation)
    check("E5 a positive certificate supplies exactly one derivation per raw generator",
          triviality.verifies()
          and tuple(item.generator for item in triviality.derivations) == (1, 2, 3))
    expansions = tuple(
        expand_conjugates(tuple(
            (factor.conjugator, factor.relator_index, factor.exponent)
            for factor in derivation.factors
        ), presentation.relator_words)
        for derivation in triviality.derivations
    )
    check("E6 independent conjugate expansion reduces literally to every generator",
          expansions == ((1,), (2,), (3,)))
    check("E7 all direct tetrahedron witnesses cite the exact first three relators",
          tuple((item.factors[0].relator_index, item.factors[0].exponent)
                for item in triviality.derivations) == ((0, 1), (1, 1), (2, 1)))

    simply_connected = pr.simply_connected_boundary_certificate(carrier, triviality)
    capping = simply_connected.capping
    check("E8 exact local, homology, pi1, and oriented-cap premises replay together",
          simply_connected.verifies()
          and simply_connected.homology.is_integral_homology_ball
          and capping.verifies())
    check("E9 the imported conclusion names Poincare, Moise, and PL Schoenflies",
          simply_connected.imported_implication
          == pr.POINCARE_MOISE_SCHOENFLIES_BALL_IMPLICATION
          and all(name in simply_connected.imported_implication
                  for name in ("Poincare", "Moise", "PL Schoenflies")))
    original_boundary = independent_signed_sorted_boundary(
        carrier.tetrahedra, capping.tetrahedron_signs,
    )
    cone_boundary = independent_signed_sorted_boundary(
        capping.cone_tetrahedra, capping.cone_signs,
    )
    check("E10 the independently oriented cone cap cancels the boundary exactly",
          original_boundary == Counter(dict(capping.oriented_boundary))
          and original_boundary + cone_boundary == Counter())
    check("E11 the cap uses one fresh vertex and one tetrahedron per boundary face",
          capping.cone_vertex == 4
          and len(capping.cone_tetrahedra) == len(boundary_triangles(TETRA_BALL)) == 4
          and all(capping.cone_vertex in tet for tet in capping.cone_tetrahedra))
    certified = pr.certify_ball(simply_connected)
    check("E12 the checked premises inhabit CertifiedBall only through the named seam",
          type(certified) is pr.CertifiedBall
          and certified.proof_kind == "pi1-boundary-imported-implication"
          and certified.locally_replayable is True)

    bad_tree = ((0, 1), (0, 2), (1, 2))
    check("E13 a different spanning tree cannot be spliced into the presentation",
          not replace(presentation, tree_edges=bad_tree).verifies())
    bad_relators = ((-1,),) + presentation.relator_words[1:]
    check("E14 changing one raw relator orientation invalidates the presentation digest",
          not replace(presentation, relator_words=bad_relators).verifies())
    bad_index = pr.ConjugateFactor((), len(presentation.relator_words), 1)
    bad_derivation = replace(triviality.derivations[0], factors=(bad_index,))
    check("E15 an out-of-range relator index fails normal-closure replay",
          not replace(
              triviality,
              derivations=(bad_derivation, *triviality.derivations[1:]),
          ).verifies())
    check("E16 zero and Boolean exponents cannot masquerade as signed factors",
          rejects(lambda: pr.ConjugateFactor((), 0, 0), ValueError, "exactly +/-1")
          and rejects(lambda: pr.ConjugateFactor((), 0, True), ValueError,
                      "exactly +/-1"))
    check("E17 derivation order and a cross-generator splice are both detected",
          not replace(triviality, derivations=tuple(reversed(triviality.derivations))).verifies()
          and not replace(
              triviality,
              derivations=(replace(
                  triviality.derivations[0], generator=2,
              ), *triviality.derivations[1:]),
          ).verifies())
    bad_conjugator = pr.ConjugateFactor((99,), 0, 1)
    check("E18 an absent generator in a conjugator cannot cancel by metadata",
          not replace(
              triviality,
              derivations=(replace(
                  triviality.derivations[0], factors=(bad_conjugator,),
              ), *triviality.derivations[1:]),
          ).verifies())
    changed_signs = (-capping.tetrahedron_signs[0],) + capping.tetrahedron_signs[1:]
    check("E19 an orientation mismatch at capping invalidates the topological premises",
          not replace(capping, tetrahedron_signs=changed_signs).verifies()
          and not replace(
              simply_connected,
              capping=replace(capping, tetrahedron_signs=changed_signs),
          ).verifies())
    changed_cone_signs = (-capping.cone_signs[0],) + capping.cone_signs[1:]
    check("E20 changing one cone orientation prevents closed-chain cancellation",
          not replace(capping, cone_signs=changed_cone_signs).verifies())
    check("E21 changing or omitting the named imported implication fails closed",
          not replace(simply_connected, imported_implication="Poincare alone").verifies())
    check("E22 mutable factor collections and raw Boolean words fail exact admission",
          rejects(lambda: pr.GeneratorDerivation(1, [triviality.derivations[0].factors[0]]),
                  TypeError, "immutable records")
          and rejects(lambda: pr.ConjugateFactor((True,), 0, 1),
                      ValueError, "nonzero exact integers"))
    check("E23 the raw grammar is sealed to its named cellular van Kampen theorem",
          presentation.presentation_theorem == pr.EDGE_TREE_VAN_KAMPEN_PRESENTATION
          and "van Kampen" in presentation.presentation_theorem
          and "maximal tree" in presentation.presentation_theorem
          and not replace(
              presentation, presentation_theorem="unnamed presentation claim",
          ).verifies())


def frozen_poincare_images() -> tuple[Permutation, ...]:
    return tuple(evaluate_permutation_word(
        word, POINCARE_TWO_BASE_PERMUTATIONS,
    ) for word in POINCARE_RAW_TO_TWO_WORDS)


def poincare_panel() -> tuple[
    pr.CarrierSnapshot, pr.PermutationRepresentationCertificate, pr.RejectedCarrier
]:
    section("F. Punctured Poincare homology-ball and finite quotient")
    carrier = pr.CarrierSnapshot.from_tetrahedra(PUNCTURED_POINCARE)
    check("F1 the frozen 89-tetrahedron puncture has the independent Sage-fixture digest",
          len(PUNCTURED_POINCARE) == 89
          and digest_raw_tets(PUNCTURED_POINCARE)
          == SAGE_PUNCTURED_POINCARE_LITERAL_DIGEST)
    local = independent_ball_local_report(PUNCTURED_POINCARE)
    check("F2 independent links and incidence give one connected S2 boundary",
          local["valid"]
          and local["boundary_report"]["kind"] == "S2"
          and len(local["boundary"]) == 4)
    check("F3 the puncture has the exact independent f-vector 16,106,180,89",
          tuple(len(simplices(PUNCTURED_POINCARE, dimension))
                for dimension in range(4)) == (16, 106, 180, 89))

    presentation = pr.deterministic_presentation(carrier)
    tree, generators, relators = deterministic_presentation(PUNCTURED_POINCARE)
    check("F4 the raw presentation independently has 15 tree edges and 91 generators",
          presentation.root == 1
          and presentation.tree_edges == tree
          and presentation.generator_edges == generators
          and len(tree) == 15 and len(generators) == 91)
    check("F5 all 180 triangle relators are independently regenerated in order",
          presentation.relator_triangles == simplices(PUNCTURED_POINCARE, 2)
          and presentation.relator_words == relators
          and len(relators) == 180
          and presentation.verifies())

    identity = tuple(range(120))
    images = frozen_poincare_images()
    check("F6 the frozen translation uses two degree-120 bijections and 107 letters",
          len(POINCARE_TWO_BASE_PERMUTATIONS) == 2
          and all(tuple(sorted(permutation)) == identity
                  for permutation in POINCARE_TWO_BASE_PERMUTATIONS)
          and len(POINCARE_RAW_TO_TWO_WORDS) == 91
          and sum(map(len, POINCARE_RAW_TO_TWO_WORDS)) == 107
          and max(map(len, POINCARE_RAW_TO_TWO_WORDS)) == 3)
    check("F7 pure independent word expansion yields 91 images, 53 nonidentity",
          len(images) == 91
          and all(tuple(sorted(permutation)) == identity for permutation in images)
          and sum(permutation != identity for permutation in images) == 53)
    independent_relator_images = tuple(
        evaluate_permutation_word(relator, images)
        for relator in relators
    )
    check("F8 all 180 raw relators independently evaluate to identity",
          len(independent_relator_images) == 180
          and set(independent_relator_images) == {identity})

    from sage.all import SimplicialComplex, ZZ
    with mock.patch.object(
        SimplicialComplex, "fundamental_group",
        side_effect=AssertionError("Sage discovery is disabled during replay"),
    ) as discovery_spy:
        quotient = pr.finite_quotient_certificate(
            presentation, 120, images,
        )
        production_replay = quotient.verifies()
    check("F9 production verification succeeds with Sage pi1 discovery disabled",
          production_replay and discovery_spy.call_count == 0)
    check("F10 the degree-120 witness separates its first raw generator",
          quotient.degree == 120
          and quotient.separated_generator == 1
          and quotient.generator_images[0] != identity)
    check("F11 the production convention is explicit and matches independent evaluation",
          quotient.composition_convention == pr.PERMUTATION_CONVENTION
          and "left-to-right" in quotient.composition_convention
          and all(pr.evaluate_permutation_word(
              relator, quotient.generator_images, quotient.degree,
          ) == identity for relator in presentation.relator_words))

    homology = pr.integral_homology_certificate(carrier)
    check("F12 exact integral Smith evidence retains the old homology-ball false positive",
          homology.verifies()
          and homology.is_integral_homology_ball
          and homology.signature
          == ((0, 1, ()), (1, 0, ()), (2, 0, ()), (3, 0, ())))
    tetra_homology = pr.integral_homology_certificate(
        pr.CarrierSnapshot.from_tetrahedra(TETRA_BALL),
    )
    check("F13 the standard ball and Poincare puncture share local/homology screens",
          tetra_homology.signature == homology.signature
          and independent_ball_local_report(TETRA_BALL)["valid"]
          and local["valid"])
    rejected = pr.reject_carrier(carrier, quotient)
    check("F14 the separating quotient produces an exact replayable negative wrapper",
          type(rejected) is pr.RejectedCarrier
          and rejected.reason is pr.RejectionReason.NONTRIVIAL_FUNDAMENTAL_GROUP
          and rejected.finite_quotient == quotient
          and rejected.verifies())
    check("F15 homology and local links alone cannot produce this negative wrapper",
          rejects(lambda: pr.reject_carrier(carrier), ValueError,
                  "no replayable local rejection"))

    first_image = list(images[0])
    first_image[0] = first_image[1]
    nonbijection = (tuple(first_image),) + images[1:]
    check("F16 a nonbijective generator image fails closed",
          not replace(quotient, generator_images=nonbijection).verifies())
    out_of_range_image = list(images[0])
    out_of_range_image[0] = 120
    check("F17 an out-of-range permutation value fails closed",
          not replace(
              quotient,
              generator_images=(tuple(out_of_range_image),) + images[1:],
          ).verifies())
    violated_images = (identity,) + images[1:]
    violated_count = sum(
        evaluate_permutation_word(relator, violated_images) != identity
        for relator in relators
    )
    check("F18 changing one image to identity violates exactly five raw relators",
          violated_count == 5
          and not replace(quotient, generator_images=violated_images).verifies(),
          f"violated={violated_count}")
    check("F19 an opposite or unnamed composition convention invalidates the witness",
          not replace(
              quotient, composition_convention="right-to-left opposite convention",
          ).verifies())
    identity_index = next(index for index, image in enumerate(images) if image == identity)
    check("F20 a named identity image is not a separating generator",
          not replace(
              quotient, separated_generator=identity_index + 1,
          ).verifies())
    check("F21 even an all-identity representation proves no negative conclusion",
          not replace(
              quotient,
              generator_images=(identity,) * presentation.generator_count,
              separated_generator=1,
          ).verifies())
    wrong_presentation = pr.deterministic_presentation(
        pr.CarrierSnapshot.from_tetrahedra(TETRA_BALL),
    )
    check("F22 splicing the 91 images onto another raw presentation is detected",
          not replace(quotient, presentation=wrong_presentation).verifies())
    sage_degree = ZZ(120)
    check("F23 a Sage Integer degree is rejected until explicitly translated to int",
          type(sage_degree) is not int
          and not replace(quotient, degree=sage_degree).verifies()
          and rejects(lambda: pr.finite_quotient_certificate(
              presentation, sage_degree, images,
          ), ValueError, "failed raw-relator replay"))
    check("F24 mutable image collections cannot inhabit the certificate payload",
          not replace(quotient, generator_images=list(images)).verifies())

    return carrier, quotient, rejected


def search_panel(
    poincare_carrier: pr.CarrierSnapshot,
    poincare_quotient: pr.PermutationRepresentationCertificate,
) -> None:
    section("G. Bounded yes/no/unknown search without completeness")
    tetra = pr.CarrierSnapshot.from_tetrahedra(TETRA_BALL)
    invalid = pr.CarrierSnapshot.from_tetrahedra((
        (0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 2, 5),
    ))
    two_tets = pr.CarrierSnapshot.from_tetrahedra(SHELL_ADDED)
    zero_budget = pr.SearchBudget(
        max_history_steps=0,
        max_positive_candidates=0,
        max_negative_candidates=0,
        max_permutation_degree=2,
        max_permutation_assignments=0,
        attempt_simply_connected_route=False,
    )
    yes = pr.bounded_search(tetra, zero_budget)
    no = pr.bounded_search(invalid, zero_budget)
    unknown = pr.bounded_search(two_tets, zero_budget)
    check("G1 the bounded API returns exact YES, NO, and UNKNOWN dispositions",
          yes.decision is pr.SearchDecision.YES
          and no.decision is pr.SearchDecision.NO
          and unknown.decision is pr.SearchDecision.UNKNOWN)
    check("G2 yes carries CertifiedBall, no carries RejectedCarrier, unknown carries none",
          type(yes.evidence) is pr.CertifiedBall
          and type(no.evidence) is pr.RejectedCarrier
          and unknown.evidence is None)
    check("G3 all three finite effort transcripts replay deterministically",
          yes.verifies() and no.verifies() and unknown.verifies())
    check("G4 zero budget still knows only the frozen literal tetrahedron shortcut",
          yes.certified.proof_kind == "guarded-construction-history"
          and len(yes.certified.proof.steps) == 0
          and yes.candidates_replayed == yes.permutation_assignments_replayed == 0)
    check("G5 the local singularity is a NO without any bounded enumeration",
          no.rejected.reason is pr.RejectionReason.INVALID_LOCAL_MANIFOLD
          and no.candidates_replayed == no.permutation_assignments_replayed == 0)
    check("G6 finite exhaustion on an ordinary two-tetrahedron ball stays unknown",
          unknown.certified is None and unknown.rejected is None
          and "no coverage" in unknown.reason)

    shell_history = pr.certify_history((
        pr.ConstructionStep("shell-add", (0, 1, 2, 4), (0, 1, 2, 4)),
    ))
    shell_candidate = pr.certify_ball(shell_history)
    too_shallow = pr.SearchBudget(
        max_history_steps=0,
        max_positive_candidates=1,
        max_negative_candidates=0,
        max_permutation_degree=2,
        max_permutation_assignments=0,
        attempt_simply_connected_route=False,
    )
    enough = replace(too_shallow, max_history_steps=1)
    outside = pr.bounded_search(
        two_tets, too_shallow, positive_candidates=(shell_candidate,),
    )
    inside = pr.bounded_search(
        two_tets, enough, positive_candidates=(shell_candidate,),
    )
    check("G7 a valid supplied history outside the step bound yields UNKNOWN",
          outside.decision is pr.SearchDecision.UNKNOWN
          and outside.evidence is None
          and outside.candidates_replayed == 1)
    check("G8 the same replayable history inside the bound yields YES",
          inside.decision is pr.SearchDecision.YES
          and inside.evidence == shell_candidate
          and inside.candidates_replayed == 1)

    poincare_unknown = pr.bounded_search(poincare_carrier, zero_budget)
    negative_budget = replace(zero_budget, max_negative_candidates=1)
    poincare_no = pr.bounded_search(
        poincare_carrier,
        negative_budget,
        negative_candidates=(poincare_quotient,),
    )
    check("G9 a homology-ball screen without its finite quotient stays UNKNOWN",
          poincare_unknown.decision is pr.SearchDecision.UNKNOWN
          and poincare_unknown.evidence is None)
    check("G10 the supplied replayable quotient changes that exact run to NO",
          poincare_no.decision is pr.SearchDecision.NO
          and poincare_no.rejected.reason
          is pr.RejectionReason.NONTRIVIAL_FUNDAMENTAL_GROUP
          and poincare_no.candidates_replayed == 1)

    one_assignment_budget = replace(
        zero_budget, max_permutation_assignments=1,
    )
    one_assignment = pr.bounded_search(poincare_carrier, one_assignment_budget)
    check("G11 finite permutation enumeration stops at its exact assignment bound",
          one_assignment.decision is pr.SearchDecision.UNKNOWN
          and one_assignment.permutation_assignments_replayed == 1)
    coverage = pr.CERTIFICATE_SEARCH_SCOPE
    check("G12 only exact finite-budget termination is advertised",
          coverage.exact_finite_budget_termination is True
          and coverage.positive_coverage_proved is False
          and coverage.negative_coverage_proved is False
          and "no extensional coverage theorem" in coverage.declaration)
    check("G13 histories and conjugate-factor words are explicitly not enumerated",
          "histories are not enumerated" in pr.CERTIFICATE_SEARCH_COVERAGE
          and "conjugate-factor words" in pr.CERTIFICATE_SEARCH_COVERAGE)
    check("G14 the termination statement is restricted to exact finite budgets",
          pr.CERTIFICATE_SEARCH_TERMINATION
          == "terminates for every exact finite SearchBudget")

    check("G15 unknown cannot be relabelled as rejection without evidence",
          not replace(unknown, decision=pr.SearchDecision.NO).verifies())
    check("G16 changing effort counts invalidates deterministic replay",
          not replace(inside, candidates_replayed=inside.candidates_replayed + 1).verifies())
    false_coverage = replace(coverage, positive_coverage_proved=True)
    check("G17 a forged completeness flag invalidates the search transcript",
          not replace(unknown, coverage=false_coverage).verifies())
    mutable_candidates = [shell_candidate]
    snapshot_result = pr.bounded_search(
        two_tets, enough, positive_candidates=mutable_candidates,
    )
    mutable_candidates.clear()
    check("G18 later mutation of candidate input cannot alter a search transcript",
          snapshot_result.verifies()
          and len(snapshot_result.positive_candidates) == 1)
    check("G19 Boolean bounds and integer truthiness are rejected exactly",
          rejects(lambda: pr.SearchBudget(max_history_steps=True),
                  ValueError, "exact nonnegative")
          and rejects(lambda: pr.SearchBudget(attempt_simply_connected_route=1),
                      TypeError, "literal Boolean"))
    recognized = pr.recognize_trusted(tetra)
    check("G20 opaque recognized wrappers cannot enter a positive-candidate list",
          rejects(lambda: pr.bounded_search(
              two_tets, enough, positive_candidates=(recognized,),
          ), TypeError, "exact CertifiedBall"))
    with mock.patch.object(
        pr, "recognize_b3_decision",
        side_effect=AssertionError("bounded search touched trusted recognition"),
    ) as backend_spy:
        backend_free = pr.bounded_search(two_tets, zero_budget)
    check("G21 bounded local search never calls the retained trusted adapter",
          backend_free.decision is pr.SearchDecision.UNKNOWN
          and backend_spy.call_count == 0)


def lean_code_without_comments_or_strings(source: str) -> str:
    without_blocks = re.sub(r"/-.*?-/", "", source, flags=re.DOTALL)
    without_lines = re.sub(r"--[^\n]*", "", without_blocks)
    return re.sub(r'"(?:\\.|[^"\\])*"', '""', without_lines)


def repository_panel() -> None:
    section("H. Lean boundary, repository artifacts, and ledger phase")
    required_files = (
        "apoly/proof_recognition.py",
        "env-lean/EnvLean/CarrierProofCertificates.lean",
        "experiments/exp96_proof_recognition.py",
        "work-81.md",
        "audit-4.md",
        "audit-4-coverage.md",
        "theorem-ledger.json",
    )
    check("H1 every Work-81 implementation, log, and cumulative surface exists",
          all((ROOT / path).is_file() for path in required_files))
    audit_text = (ROOT / "audit-4.md").read_text(encoding="utf-8")
    check("H2 the reviewed audit plan names all three implementation artifacts",
          all(path in audit_text for path in required_files[:3])
          and "Work 81" in audit_text)
    work_text = (ROOT / "work-81.md").read_text(encoding="utf-8")
    check("H3 the Work log retains the exact certified-recognizer nonclaims",
          all(fragment in work_text for fragment in (
              "does not prove",
              "total locally certified recognizer",
              "termination of an unbounded certificate dovetail",
              "homology, local links, or a connected `S^2` boundary",
              "opaque Regina decision",
          )))
    check("H4 every public production export resolves with no duplicate names",
          len(pr.__all__) == len(set(pr.__all__))
          and all(hasattr(pr, name) for name in pr.__all__))

    lean_path = ROOT / "env-lean/EnvLean/CarrierProofCertificates.lean"
    lean_text = lean_path.read_text(encoding="utf-8")
    lean_code = lean_code_without_comments_or_strings(lean_text)
    check("H5 Lean declares three separate trust classes with no recognized-to-certified coercion",
          all(f"structure {name}" in lean_code for name in (
              "RecognizedBall", "CertifiedBall", "RejectedCarrier",
          ))
          and not re.search(
              r"instance\b[^\n]*(?:Coe|CoeTC)[^\n]*RecognizedBall[^\n]*CertifiedBall",
              lean_code,
          ))
    check("H6 Lean CertifiedBall and RejectedCarrier carry literal replay equalities",
          "replayed : replayPositiveCertificate environment carrier certificate = true"
          in lean_code
          and "replayFinitePermutationObstruction" in lean_code)
    check("H7 Lean ties the Work-80 cone certificate to constructionContract",
          "canonicalConeCertificateOfMacroball" in lean_code
          and "macroball.constructionContract" in lean_code
          and "replay_canonicalConeCertificateOfMacroball" in lean_code)
    check("H8 coverage, unbounded termination, and totality remain separate propositions",
          all(f"def {name}" in lean_code for name in (
              "PositiveCertificateCoverage",
              "NegativeCertificateCoverage",
              "CertificateCoverage",
              "DovetailEventuallyFindsReplay",
              "DovetailTerminates",
              "CertifiedRecognizerTotal",
          ))
          and lean_code.count("def CertifiedRecognizerTotal") == 1)
    check("H9 Lean constructs no inhabitant of the global totality conjunction",
          not re.search(r"(?:theorem|def)\s+\w+[^:]*:\s*CertifiedRecognizerTotal", lean_code)
          and "instance Inhabited CertifiedRecognizerTotal" not in lean_code)
    check("H10 Lean introduces no sorry, admit, custom axiom, or opaque proof declaration",
          not re.search(r"\b(?:sorry|admit)\b", lean_code)
          and not re.search(r"(?m)^\s*(?:axiom|opaque)\s+", lean_code))
    check("H11 Lean prints the axiom dependencies of all central replay theorems",
          lean_text.count("#print axioms EnvLean.CarrierProofCertificates.") >= 10)
    aggregate = (ROOT / "env-lean/EnvLean.lean").read_text(encoding="utf-8")
    check("H12 the aggregate Lean target imports CarrierProofCertificates",
          "import EnvLean.CarrierProofCertificates" in aggregate)

    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    record = next(item for item in ledger["records"]
                  if item["id"] == "carrier.local-proof-recognition")
    artifacts = ledger["artifact_index"]["carrier.local-proof-recognition"]
    implementation_evidence = {
        "apoly/proof_recognition.py",
        "env-lean/EnvLean/CarrierProofCertificates.lean",
        "experiments/exp96_proof_recognition.py",
        "work-81.md",
    }
    ledger_phase_consistent = (
        record["status"] == "open"
        and ledger["updated_after_work"] == 80
        and set(record["evidence"]) == {"audit-4.md", "audit-4-coverage.md"}
        and set(artifacts) == {"audit-4.md", "audit-4-coverage.md"}
    ) or (
        record["status"] in {"definition", "computed", "proved", "conditional"}
        and ledger["updated_after_work"] >= 81
        and implementation_evidence <= set(record["evidence"])
        and implementation_evidence <= set(artifacts)
    )
    check("H13 the ledger row exists without requiring premature self-promotion",
          "locally replayable" in record["object"]
          and ledger_phase_consistent
          and all((ROOT / path).is_file() for path in artifacts))
    coverage_text = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage_line = next(line for line in coverage_text.splitlines()
                      if line.startswith("| 81 | `exp96` |"))
    check("H14 cumulative coverage retains exactly one phase-aware Work-81 stage row",
          coverage_text.count("| 81 | `exp96` |") == 1
          and "locally replayable carrier certificates" in stage_line
          and ("planned" in stage_line or "live" in stage_line or "complete" in stage_line))
    check("H15 source and experiment digests are exact lowercase SHA-256 values",
          all(re.fullmatch(r"[0-9a-f]{64}", hashlib.sha256(
              (ROOT / path).read_bytes(),
          ).hexdigest()) for path in required_files[:3]))


print("Experiment 96 -- locally replayable carrier proof certificates", flush=True)
trust_partition_panel()
cone_panel()
history_panel()
homology_panel()
positive_pi1_panel()
_poincare_carrier, _poincare_quotient, _poincare_rejection = poincare_panel()
search_panel(_poincare_carrier, _poincare_quotient)
repository_panel()


EXPECTED_CHECKS = 162
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
print(f"\nExperiment 96 complete: {PASS} PASS, 0 FAIL", flush=True)
