"""Universal tree--cotree Morse localization for Work 113.

This module joins four previously separate pieces of the project:

* Work 80's exact finite oriented regular ``SemanticSphere`` domain;
* Work 8/66's cellular Morse matching and arithmetic-transfer observations;
* Work 46's replayable integral chain maps and chain homotopies; and
* Work 86's canonical occurrence coefficient table.

For every exact Work-80 semantic sphere, a rooted primal spanning tree has a
complementary dual spanning tree.  The associated matching has critical vector
``(1, 0, 1)``.  More strongly, this file constructs integral matrices ``p``,
``i``, and ``h`` and checks

    p i = id,                 id - i p = d h + h d.

The arithmetic face cochain is complete (missing keys are never interpreted as
zero).  Its transfer to the single critical two-generator is exactly
``Phi``; the cochain discrepancy on the source is also recorded as an exact
coboundary.  The target is an algebraic polynomially weighted chain complex,
not a regular vertex-product semantic sphere.

The final component theorem concerns a choice-carrying generating multigraph
and its free typed zigzag syntax.  ``EqvGen`` is the proof-irrelevant
object-component truncation of those paths; it is not presented as a
constructed category or quotient groupoid.  The result does not assert a
literal ``v3.1`` geometric path, a reflection theorem, discrete hom-sets, or
coherent choice comparisons.
"""

from __future__ import annotations

import ast
from collections import defaultdict, deque
from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path
from typing import Iterable, Mapping, Sequence

import sympy as sp

from . import arithmetic_macroball as am
from . import geometric_normalization as gn
from . import morse
from .certification import (
    ChainMap,
    IntegralChainComplex,
    compose_chain_maps,
    identity_chain_map,
    verify_chain_homotopy,
)


__all__ = [
    "MORSE_LOCALIZATION_IDENTIFIER",
    "FROZEN_SOURCE_PINS",
    "SemanticCellularCertificate",
    "TreeCotreeChoiceCertificate",
    "PolynomialWeightedNormal",
    "IntegralMorseSDRCertificate",
    "LocalizedObjectKind",
    "LocalizedObject",
    "LocalizedEdgeDirection",
    "LocalizedMorseEdge",
    "LocalizedMorsePath",
    "LocalizedComponentDecision",
    "ChoiceComparisonRoof",
    "RootNaturalityObstruction",
    "MorseLocalizationReport",
    "semantic_cellular_certificate",
    "build_tree_cotree_choice",
    "build_integral_morse_sdr",
    "localized_original",
    "localized_normal",
    "classify_localized_components",
    "build_choice_comparison",
    "build_root_naturality_obstruction",
    "build_morse_localization_report",
]


MORSE_LOCALIZATION_IDENTIFIER = (
    "M_poly/generated-certified-tree-cotree-sdr/v1"
)

FROZEN_SOURCE_PINS = (
    ("apoly/arithmetic_macroball.py",
     "cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12"),
    ("apoly/morse.py",
     "2785da9ceb88e06ced705d50d3a6cfa1f814688a808738819e979f15f1f57e5d"),
    ("apoly/certification.py",
     "27d749f522506d3468491c8969aa0f5caa6f8594cbc18fe98233610517b67140"),
    ("apoly/geometric_normalization.py",
     "8e63d9cd1459ef9ceadb9905d14581a88c6b6e96d29d37df71f5ef1c447f1fb9"),
    ("apoly/literal_fibred_disposition.py",
     "ea5679c40307c7d8282fc9f41a56b33c617f814fdf67218446bdadab4c70aab5"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _exact_payload_equal(left: object, right: object) -> bool:
    """Recursively compare certificate data without numeric coercion.

    Ordinary Python equality identifies ``True`` with ``1``.  That is useful
    in general programs but unsound for replayed certificate syntax, where a
    Boolean in an integer slot is malformed even after the payload is
    re-sealed with a matching digest.
    """

    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact_payload_equal(
                getattr(left, field.name), getattr(right, field.name)
            )
            for field in fields(left)
        )
    if isinstance(left, (tuple, list)):
        return len(left) == len(right) and all(
            _exact_payload_equal(a, b) for a, b in zip(left, right)
        )
    if isinstance(left, dict):
        if len(left) != len(right):
            return False
        unmatched = list(right.items())
        for left_key, left_value in left.items():
            for index, (right_key, right_value) in enumerate(unmatched):
                if _exact_payload_equal(left_key, right_key):
                    if not _exact_payload_equal(left_value, right_value):
                        return False
                    unmatched.pop(index)
                    break
            else:
                return False
        return not unmatched
    return bool(left == right)


def _srepr(value: sp.Expr) -> str:
    return sp.srepr(sp.expand(value))


def _matrix_rows(value: sp.MatrixBase) -> tuple[tuple[int, ...], ...]:
    return tuple(
        tuple(int(value[row, column]) for column in range(value.cols))
        for row in range(value.rows)
    )


def _matrix(
    rows: tuple[tuple[int, ...], ...],
    row_count: int,
    column_count: int,
) -> sp.ImmutableMatrix:
    if type(rows) is not tuple or any(type(row) is not tuple for row in rows):
        raise TypeError("matrix rows must be exact immutable tuples")
    if len(rows) != row_count or any(len(row) != column_count for row in rows):
        raise ValueError("matrix row data has the wrong exact shape")
    if any(type(entry) is not int for row in rows for entry in row):
        raise TypeError("certificate matrices contain exact integers only")
    if row_count == 0 or column_count == 0:
        return sp.ImmutableMatrix.zeros(row_count, column_count)
    return sp.ImmutableMatrix(rows)


def _sphere_literal_payload(sphere: am.SemanticSphere) -> tuple[object, ...]:
    return (
        tuple((vertex.identifier, vertex.label.token()) for vertex in sphere.vertices),
        tuple((face.identifier, face.cycle) for face in sphere.faces),
        sphere.name,
    )


def _sphere_literal_digest(sphere: am.SemanticSphere) -> str:
    return _sha256(("work80-semantic-sphere-literal-v1", _sphere_literal_payload(sphere)))


def _cochain_rows(sphere: am.SemanticSphere) -> tuple[tuple[int, str], ...]:
    return tuple(
        (face.identifier, _srepr(am.semantic_face_product(sphere, face.identifier)))
        for face in sphere.faces
    )


def _expr_from_srepr(value: str) -> sp.Expr:
    if type(value) is not str or not value:
        raise TypeError("a polynomial commitment must be one nonempty srepr string")
    try:
        syntax = ast.parse(value, mode="eval")
    except SyntaxError as error:
        raise ValueError("a polynomial commitment must be valid srepr syntax") from error

    constructors = {
        "Integer": sp.Integer,
        "Rational": sp.Rational,
        "Symbol": sp.Symbol,
        "Pow": sp.Pow,
        "Mul": sp.Mul,
        "Add": sp.Add,
    }

    def decode(node: ast.AST) -> object:
        if isinstance(node, ast.Constant):
            if type(node.value) in (str, int, bool):
                return node.value
            raise ValueError("an srepr literal has a forbidden type")
        if (
            isinstance(node, ast.UnaryOp)
            and isinstance(node.op, ast.USub)
            and isinstance(node.operand, ast.Constant)
            and type(node.operand.value) is int
        ):
            return -node.operand.value
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            constructor = constructors.get(node.func.id)
            if constructor is None:
                raise ValueError("an srepr constructor is not whitelisted")
            if any(keyword.arg is None for keyword in node.keywords):
                raise ValueError("expanded srepr keywords are forbidden")
            arguments = [decode(argument) for argument in node.args]
            keywords = {
                keyword.arg: decode(keyword.value) for keyword in node.keywords
            }
            try:
                return constructor(*arguments, **keywords)
            except (TypeError, ValueError) as error:
                raise ValueError("the srepr constructor arguments are invalid") from error
        raise ValueError("a polynomial commitment contains forbidden syntax")

    result = decode(syntax.body)
    if not isinstance(result, sp.Expr) or _srepr(result) != value:
        raise ValueError("a polynomial commitment is not canonical srepr")
    return result


@dataclass(frozen=True)
class SemanticCellularCertificate:
    """Exact cellular chains and complete arithmetic cochain of one sphere."""

    sphere: am.SemanticSphere
    source_literal_digest: str
    source_oriented_digest: str
    vertex_ids: tuple[int, ...]
    edge_ids: tuple[tuple[int, int], ...]
    face_ids: tuple[int, ...]
    oriented_faces: tuple[tuple[int, ...], ...]
    d1_rows: tuple[tuple[int, ...], ...]
    d2_rows: tuple[tuple[int, ...], ...]
    fundamental_cycle: tuple[int, ...]
    arithmetic_cochain: tuple[tuple[int, str], ...]
    phi_srepr: str
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-semantic-cellular-v1",
            self.source_literal_digest,
            self.source_oriented_digest,
            self.vertex_ids,
            self.edge_ids,
            self.face_ids,
            self.oriented_faces,
            self.d1_rows,
            self.d2_rows,
            self.fundamental_cycle,
            self.arithmetic_cochain,
            self.phi_srepr,
        )

    @property
    def d1(self) -> sp.ImmutableMatrix:
        return _matrix(self.d1_rows, len(self.vertex_ids), len(self.edge_ids))

    @property
    def d2(self) -> sp.ImmutableMatrix:
        return _matrix(self.d2_rows, len(self.edge_ids), len(self.face_ids))

    @property
    def z(self) -> sp.ImmutableMatrix:
        return _matrix(
            tuple((coefficient,) for coefficient in self.fundamental_cycle),
            len(self.face_ids),
            1,
        )

    @property
    def mu(self) -> sp.ImmutableMatrix:
        return sp.ImmutableMatrix(1, len(self.face_ids), [
            _expr_from_srepr(value) for _, value in self.arithmetic_cochain
        ])

    def chain_complex(self) -> IntegralChainComplex:
        return IntegralChainComplex(
            {0: len(self.vertex_ids), 1: len(self.edge_ids), 2: len(self.face_ids)},
            {1: self.d1, 2: self.d2},
            {
                0: tuple(("vertex", value) for value in self.vertex_ids),
                1: tuple(("edge", value) for value in self.edge_ids),
                2: tuple(("face", value) for value in self.face_ids),
            },
        )

    def verifies(self) -> bool:
        if type(self.sphere) is not am.SemanticSphere:
            return False
        try:
            expected = _semantic_cellular_data(self.sphere)
        except (TypeError, ValueError, AssertionError):
            return False
        stored = (
            self.vertex_ids,
            self.edge_ids,
            self.face_ids,
            self.oriented_faces,
            self.d1_rows,
            self.d2_rows,
            self.fundamental_cycle,
            self.arithmetic_cochain,
            self.phi_srepr,
        )
        # Reject forged syntax, including numerically equal Boolean values,
        # before any stored polynomial string is parsed.
        if not _exact_payload_equal(stored, expected):
            return False
        try:
            d1 = self.d1
            d2 = self.d2
            z = self.z
            mu = self.mu
            phi = _expr_from_srepr(self.phi_srepr)
            chain = self.chain_complex()
        except (TypeError, ValueError, AssertionError, sp.SympifyError):
            return False
        return (
            _exact_payload_equal(
                self.source_literal_digest, _sphere_literal_digest(self.sphere)
            )
            and _exact_payload_equal(
                self.source_oriented_digest, self.sphere.canonical_digest()
            )
            and len(self.arithmetic_cochain) == len(self.face_ids)
            and _exact_payload_equal(
                tuple(face for face, _ in self.arithmetic_cochain), self.face_ids
            )
            and d1 * d2 == sp.zeros(len(self.vertex_ids), len(self.face_ids))
            and d2 * z == sp.zeros(len(self.edge_ids), 1)
            and mu * z == sp.ImmutableMatrix([[phi]])
            and len(self.vertex_ids) - len(self.edge_ids) + len(self.face_ids) == 2
            and chain.is_chain_complex()
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def _semantic_cellular_data(sphere: am.SemanticSphere) -> tuple[object, ...]:
    if type(sphere) is not am.SemanticSphere:
        raise TypeError("the Work-113 cellular adapter needs an exact SemanticSphere")
    face_ids = tuple(face.identifier for face in sphere.faces)
    oriented_faces = tuple(morse.orient_boundary(
        tuple(face.cycle for face in sphere.faces)
    ))
    vertex_ids = tuple(sorted(sphere.label_map))
    edge_ids = tuple(sorted({
        tuple(sorted((face[index], face[(index + 1) % len(face)])))
        for face in oriented_faces
        for index in range(len(face))
    }))
    vertex_index = {value: index for index, value in enumerate(vertex_ids)}
    edge_index = {value: index for index, value in enumerate(edge_ids)}
    d1 = sp.zeros(len(vertex_ids), len(edge_ids))
    for column, (left, right) in enumerate(edge_ids):
        d1[vertex_index[left], column] = -1
        d1[vertex_index[right], column] = 1
    d2 = sp.zeros(len(edge_ids), len(face_ids))
    for column, face in enumerate(oriented_faces):
        for index, left in enumerate(face):
            right = face[(index + 1) % len(face)]
            edge = tuple(sorted((left, right)))
            row = edge_index[edge]
            d2[row, column] += 1 if (left, right) == edge else -1
    cochain = _cochain_rows(sphere)
    phi = _srepr(am.phi_semantic(sphere))
    return (
        vertex_ids,
        edge_ids,
        face_ids,
        oriented_faces,
        _matrix_rows(d1),
        _matrix_rows(d2),
        (1,) * len(face_ids),
        cochain,
        phi,
    )


def semantic_cellular_certificate(
    sphere: am.SemanticSphere,
) -> SemanticCellularCertificate:
    data = _semantic_cellular_data(sphere)
    provisional = SemanticCellularCertificate(
        sphere,
        _sphere_literal_digest(sphere),
        sphere.canonical_digest(),
        *data,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the semantic cellular adapter failed exact replay")
    return result


CellToken = tuple[str, int]
MatchingPair = tuple[CellToken, CellToken]


class _MatrixView:
    """The tiny Sage-matrix protocol used by the frozen Morse checker."""

    def __init__(self, matrix: sp.MatrixBase):
        self.matrix = matrix

    def nrows(self) -> int:
        return self.matrix.rows

    def ncols(self) -> int:
        return self.matrix.cols

    def __getitem__(self, key):
        return self.matrix[key]


def _morse_boundary_view(chain: SemanticCellularCertificate) -> morse.CellularBoundary:
    return morse.CellularBoundary(
        _MatrixView(chain.d1),
        _MatrixView(chain.d2),
        list(chain.vertex_ids),
        list(chain.edge_ids),
        list(chain.face_ids),
        list(chain.oriented_faces),
        dict(chain.sphere.label_map),
    )


def _directed_hasse_edges(
    chain: SemanticCellularCertificate,
    matching: Sequence[MatchingPair],
) -> tuple[tuple[CellToken, CellToken], ...]:
    matched = set(matching)
    edges: list[tuple[CellToken, CellToken]] = []
    for vertex in range(len(chain.vertex_ids)):
        for edge in range(len(chain.edge_ids)):
            if int(chain.d1[vertex, edge]) == 0:
                continue
            low, high = ("V", vertex), ("E", edge)
            edges.append((low, high) if (low, high) in matched else (high, low))
    for edge in range(len(chain.edge_ids)):
        for face in range(len(chain.face_ids)):
            if int(chain.d2[edge, face]) == 0:
                continue
            low, high = ("E", edge), ("F", face)
            edges.append((low, high) if (low, high) in matched else (high, low))
    return tuple(sorted(edges))


def _topological_order(
    cells: tuple[CellToken, ...],
    directed_edges: Sequence[tuple[CellToken, CellToken]],
) -> tuple[CellToken, ...]:
    adjacency: dict[CellToken, list[CellToken]] = defaultdict(list)
    indegree = {cell: 0 for cell in cells}
    for source, target in directed_edges:
        adjacency[source].append(target)
        indegree[target] += 1
    ready = sorted(cell for cell, degree in indegree.items() if degree == 0)
    order: list[CellToken] = []
    while ready:
        cell = ready.pop(0)
        order.append(cell)
        for target in sorted(adjacency.get(cell, ())):
            indegree[target] -= 1
            if indegree[target] == 0:
                ready.append(target)
                ready.sort()
    if len(order) != len(cells):
        raise ValueError("the proposed tree-cotree matching has a directed Hasse cycle")
    return tuple(order)


@dataclass(frozen=True)
class TreeCotreeChoiceCertificate:
    """An explicit choice, matching, and independent Hasse acyclicity proof."""

    source_certificate_digest: str
    root_vertex_id: int
    root_face_id: int
    primal_parent: tuple[tuple[int, int, int], ...]
    primal_depths: tuple[tuple[int, int], ...]
    primal_edge_indices: tuple[int, ...]
    dual_parent: tuple[tuple[int, int, int], ...]
    dual_depths: tuple[tuple[int, int], ...]
    dual_edge_indices: tuple[int, ...]
    matching: tuple[MatchingPair, ...]
    hasse_topological_order: tuple[CellToken, ...]
    critical_vector: tuple[int, int, int]
    reduced_dual_determinant: int
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-tree-cotree-choice-v1",
            self.source_certificate_digest,
            self.root_vertex_id,
            self.root_face_id,
            self.primal_parent,
            self.primal_depths,
            self.primal_edge_indices,
            self.dual_parent,
            self.dual_depths,
            self.dual_edge_indices,
            self.matching,
            self.hasse_topological_order,
            self.critical_vector,
            self.reduced_dual_determinant,
        )

    def verifies(self, chain: SemanticCellularCertificate) -> bool:
        if type(chain) is not SemanticCellularCertificate or not chain.verifies():
            return False
        try:
            expected = _tree_cotree_data(
                chain,
                self.root_vertex_id,
                self.root_face_id,
                self.primal_edge_indices,
            )
        except (TypeError, ValueError, AssertionError):
            return False
        return (
            _exact_payload_equal(
                self.source_certificate_digest, chain.certificate_digest
            )
            and _exact_payload_equal((
                self.primal_parent,
                self.primal_depths,
                self.primal_edge_indices,
                self.dual_parent,
                self.dual_depths,
                self.dual_edge_indices,
                self.matching,
                self.hasse_topological_order,
                self.critical_vector,
                self.reduced_dual_determinant,
            ), expected)
            and morse.is_acyclic_matching(
                _morse_boundary_view(chain), self.matching
            )
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def _tree_parents(
    nodes: tuple[int, ...],
    edges: tuple[tuple[int, int], ...],
    edge_indices: tuple[int, ...],
    root: int,
) -> tuple[tuple[tuple[int, int, int], ...], tuple[tuple[int, int], ...]]:
    if root not in nodes:
        raise ValueError("a tree root must be an existing node")
    if len(edge_indices) != len(nodes) - 1 or len(set(edge_indices)) != len(edge_indices):
        raise ValueError("a spanning tree needs exactly |nodes|-1 distinct edges")
    if any(type(index) is not int or index < 0 or index >= len(edges)
           for index in edge_indices):
        raise TypeError("tree edges are exact in-range indices")
    adjacency: dict[int, list[tuple[int, int]]] = {node: [] for node in nodes}
    for edge_index in edge_indices:
        left, right = edges[edge_index]
        if left not in adjacency or right not in adjacency:
            raise ValueError("a tree edge has an endpoint outside its node set")
        adjacency[left].append((right, edge_index))
        adjacency[right].append((left, edge_index))
    queue = deque([root])
    depths = {root: 0}
    parents: list[tuple[int, int, int]] = []
    while queue:
        parent = queue.popleft()
        for child, edge_index in sorted(adjacency[parent]):
            if child in depths:
                continue
            depths[child] = depths[parent] + 1
            parents.append((child, parent, edge_index))
            queue.append(child)
    if set(depths) != set(nodes) or len(parents) != len(nodes) - 1:
        raise ValueError("the proposed edges are not one connected spanning tree")
    return tuple(sorted(parents)), tuple(sorted(depths.items()))


def _dual_edges(
    chain: SemanticCellularCertificate,
    edge_indices: Iterable[int],
) -> tuple[tuple[int, int], ...]:
    result = []
    for edge_index in edge_indices:
        incident = tuple(
            face_index for face_index in range(len(chain.face_ids))
            if int(chain.d2[edge_index, face_index]) != 0
        )
        if len(incident) != 2:
            raise ValueError("a Work-80 sphere edge must have two dual endpoints")
        result.append(tuple(sorted(incident)))
    return tuple(result)


def _tree_cotree_data(
    chain: SemanticCellularCertificate,
    root_vertex_id: int,
    root_face_id: int,
    primal_edge_indices: tuple[int, ...],
) -> tuple[object, ...]:
    if type(root_vertex_id) is not int or type(root_face_id) is not int:
        raise TypeError("tree-cotree roots are exact cell identifiers")
    if type(primal_edge_indices) is not tuple:
        raise TypeError("primal tree indices must be one immutable tuple")
    V, E, F = len(chain.vertex_ids), len(chain.edge_ids), len(chain.face_ids)
    primal_parent, primal_depths = _tree_parents(
        chain.vertex_ids, chain.edge_ids, primal_edge_indices, root_vertex_id
    )
    primal_edge_indices = tuple(sorted(primal_edge_indices))
    complement = tuple(index for index in range(E) if index not in primal_edge_indices)
    if E != V + F - 2 or len(complement) != F - 1:
        raise ValueError("Euler exhaustion did not leave exactly F-1 dual edges")
    face_index = {face_id: index for index, face_id in enumerate(chain.face_ids)}
    if root_face_id not in face_index:
        raise ValueError("the dual root must be an existing face identifier")
    dual_index_edges = _dual_edges(chain, complement)
    dual_parent_indices, dual_depth_indices = _tree_parents(
        tuple(range(F)), dual_index_edges, tuple(range(len(complement))),
        face_index[root_face_id],
    )
    dual_parent = tuple(sorted(
        (
            chain.face_ids[child],
            chain.face_ids[parent],
            complement[local_edge],
        )
        for child, parent, local_edge in dual_parent_indices
    ))
    dual_depths = tuple(sorted(
        (chain.face_ids[index], depth) for index, depth in dual_depth_indices
    ))
    vertex_index = {value: index for index, value in enumerate(chain.vertex_ids)}
    matching: tuple[MatchingPair, ...] = tuple(
        (("V", vertex_index[child]), ("E", edge_index))
        for child, _parent, edge_index in primal_parent
    ) + tuple(
        (("E", edge_index), ("F", face_index[child]))
        for child, _parent, edge_index in dual_parent
    )
    cells = tuple(
        [("V", index) for index in range(V)]
        + [("E", index) for index in range(E)]
        + [("F", index) for index in range(F)]
    )
    directed = _directed_hasse_edges(chain, matching)
    topological = _topological_order(cells, directed)
    positions = {cell: index for index, cell in enumerate(topological)}
    if any(positions[source] >= positions[target] for source, target in directed):
        raise AssertionError("the stored Hasse order is not topological")
    if not morse.is_acyclic_matching(_morse_boundary_view(chain), matching):
        raise AssertionError("the frozen Morse checker rejected the tree-cotree matching")
    used = [cell for pair in matching for cell in pair]
    critical = (
        V - sum(cell[0] == "V" for cell in used),
        E - sum(cell[0] == "E" for cell in used),
        F - sum(cell[0] == "F" for cell in used),
    )
    if len(used) != len(set(used)) or critical != (1, 0, 1):
        raise AssertionError("tree-cotree matching is not perfect in ranks 1 and 2")
    root_face_index = face_index[root_face_id]
    nonroot_faces = [index for index in range(F) if index != root_face_index]
    reduced_dual = chain.d2.extract(list(complement), nonroot_faces)
    determinant = int(reduced_dual.det())
    if determinant not in (-1, 1):
        raise AssertionError("the complementary dual reduced incidence is not unimodular")
    return (
        primal_parent,
        primal_depths,
        primal_edge_indices,
        dual_parent,
        dual_depths,
        complement,
        matching,
        topological,
        critical,
        determinant,
    )


def _lex_primal_tree(
    chain: SemanticCellularCertificate,
    root_vertex_id: int,
) -> tuple[int, ...]:
    adjacency: dict[int, list[tuple[int, int]]] = {
        vertex: [] for vertex in chain.vertex_ids
    }
    for edge_index, (left, right) in enumerate(chain.edge_ids):
        adjacency[left].append((right, edge_index))
        adjacency[right].append((left, edge_index))
    seen = {root_vertex_id}
    queue = deque([root_vertex_id])
    tree: list[int] = []
    while queue:
        parent = queue.popleft()
        for child, edge_index in sorted(adjacency[parent]):
            if child in seen:
                continue
            seen.add(child)
            queue.append(child)
            tree.append(edge_index)
    if set(seen) != set(chain.vertex_ids):
        raise ValueError("the semantic sphere's primal graph is disconnected")
    return tuple(sorted(tree))


def build_tree_cotree_choice(
    value: am.SemanticSphere | SemanticCellularCertificate,
    *,
    root_vertex_id: int | None = None,
    root_face_id: int | None = None,
    primal_edge_indices: tuple[int, ...] | None = None,
) -> TreeCotreeChoiceCertificate:
    chain = (
        value if type(value) is SemanticCellularCertificate
        else semantic_cellular_certificate(value)
    )
    if type(chain) is not SemanticCellularCertificate or not chain.verifies():
        raise TypeError("a tree-cotree choice needs an exact cellular certificate")
    if root_vertex_id is None:
        root_vertex_id = min(chain.vertex_ids)
    if root_face_id is None:
        root_face_id = min(chain.face_ids)
    if primal_edge_indices is None:
        primal_edge_indices = _lex_primal_tree(chain, root_vertex_id)
    data = _tree_cotree_data(
        chain, root_vertex_id, root_face_id, primal_edge_indices
    )
    provisional = TreeCotreeChoiceCertificate(
        chain.certificate_digest,
        root_vertex_id,
        root_face_id,
        *data,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies(chain):
        raise AssertionError("the universal tree-cotree choice failed replay")
    return result


def _word_token(word: gn.OccurrenceWord) -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((row.sign, row.atoms) for row in word.occurrences)


def _normalization_token(
    certificate: gn.OccurrenceNormalFormCertificate,
) -> tuple[object, ...]:
    return (
        _word_token(certificate.source),
        certificate.coefficient_table.entries,
        _word_token(certificate.normal_form),
        tuple(
            (
                step.kind.value,
                _word_token(step.source),
                _word_token(step.target),
                step.word_index,
                step.factor_index,
            )
            for step in certificate.path.steps
        ),
    )


@dataclass(frozen=True)
class PolynomialWeightedNormal:
    """The algebraic critical object ``Z[2] + Z[0]`` with polynomial weight."""

    coefficient_table: gn.OccurrenceCoefficientTable
    normal_word: gn.OccurrenceWord
    weight_srepr: str
    critical_vector: tuple[int, int, int]
    differential_is_zero: bool
    object_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-polynomial-critical-normal-v1",
            self.coefficient_table.entries,
            _word_token(self.normal_word),
            self.weight_srepr,
            self.critical_vector,
            self.differential_is_zero,
        )

    def chain_complex(self) -> IntegralChainComplex:
        return IntegralChainComplex(
            {0: 1, 2: 1},
            {},
            {0: (("critical-vertex",),), 2: (("critical-two-cell",),)},
        )

    def verifies(self) -> bool:
        try:
            table = gn.OccurrenceCoefficientTable(self.coefficient_table.entries)
            chain = self.chain_complex()
        except (TypeError, ValueError):
            return False
        return (
            _exact_payload_equal(table, self.coefficient_table)
            and _exact_payload_equal(self.normal_word, table.normal_word())
            and _exact_payload_equal(self.normal_word.coefficient_table, table)
            and _exact_payload_equal(
                self.weight_srepr, _srepr(table.polynomial())
            )
            and _exact_payload_equal(self.critical_vector, (1, 0, 1))
            and self.differential_is_zero is True
            and chain.rank(0) == chain.rank(2) == 1
            and chain.rank(1) == 0
            and chain.is_chain_complex()
            and self.object_digest == _sha256(self.canonical_payload)
        )


def _weighted_normal(
    table: gn.OccurrenceCoefficientTable,
) -> PolynomialWeightedNormal:
    provisional = PolynomialWeightedNormal(
        table,
        table.normal_word(),
        _srepr(table.polynomial()),
        (1, 0, 1),
        True,
        "",
    )
    result = replace(provisional, object_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the polynomially weighted normal failed replay")
    return result


def _sdr_matrices(
    chain: SemanticCellularCertificate,
    choice: TreeCotreeChoiceCertificate,
) -> tuple[sp.ImmutableMatrix, ...]:
    if not choice.verifies(chain):
        raise ValueError("an SDR needs a replayed tree-cotree choice")
    V, E, F = len(chain.vertex_ids), len(chain.edge_ids), len(chain.face_ids)
    vertex_index = {value: index for index, value in enumerate(chain.vertex_ids)}
    face_index = {value: index for index, value in enumerate(chain.face_ids)}
    p0 = sp.ones(1, V)
    i0 = sp.zeros(V, 1)
    i0[vertex_index[choice.root_vertex_id], 0] = 1
    p2 = sp.zeros(1, F)
    p2[0, face_index[choice.root_face_id]] = 1
    i2 = sp.ones(F, 1)

    parent = {
        child: (parent, edge_index)
        for child, parent, edge_index in choice.primal_parent
    }
    h0 = sp.zeros(E, V)
    for vertex in chain.vertex_ids:
        cursor = vertex
        while cursor != choice.root_vertex_id:
            parent_vertex, edge_index = parent[cursor]
            left, right = chain.edge_ids[edge_index]
            h0[edge_index, vertex_index[vertex]] += (
                1 if (parent_vertex, cursor) == (left, right) else -1
            )
            cursor = parent_vertex

    remainder = sp.eye(E) - h0 * chain.d1
    root_face_index = face_index[choice.root_face_id]
    nonroot_faces = [index for index in range(F) if index != root_face_index]
    complement = list(choice.dual_edge_indices)
    reduced_dual = chain.d2.extract(complement, nonroot_faces)
    if int(reduced_dual.det()) not in (-1, 1):
        raise AssertionError("the SDR inverse requires a unimodular dual tree")
    nonroot_h1 = reduced_dual.inv() * remainder.extract(complement, list(range(E)))
    if any(not entry.is_Integer for entry in nonroot_h1):
        raise AssertionError("the tree-cotree homotopy left the integers")
    h1 = sp.zeros(F, E)
    for row, face in enumerate(nonroot_faces):
        for edge in range(E):
            h1[face, edge] = nonroot_h1[row, edge]
    return tuple(sp.ImmutableMatrix(value) for value in (p0, p2, i0, i2, h0, h1))


@dataclass(frozen=True)
class IntegralMorseSDRCertificate:
    """Full integral strong deformation retract and decorated transfer."""

    source: SemanticCellularCertificate
    choice: TreeCotreeChoiceCertificate
    occurrence_normalization: gn.OccurrenceNormalFormCertificate
    target: PolynomialWeightedNormal
    p0_rows: tuple[tuple[int, ...], ...]
    p2_rows: tuple[tuple[int, ...], ...]
    i0_rows: tuple[tuple[int, ...], ...]
    i2_rows: tuple[tuple[int, ...], ...]
    h0_rows: tuple[tuple[int, ...], ...]
    h1_rows: tuple[tuple[int, ...], ...]
    cochain_homotopy_rows: tuple[tuple[str, ...], ...]
    transferred_cycle: tuple[int, ...]
    transferred_weight_srepr: str
    sdr_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-integral-morse-sdr-v1",
            self.source.certificate_digest,
            self.choice.certificate_digest,
            _normalization_token(self.occurrence_normalization),
            self.target.object_digest,
            self.p0_rows,
            self.p2_rows,
            self.i0_rows,
            self.i2_rows,
            self.h0_rows,
            self.h1_rows,
            self.cochain_homotopy_rows,
            self.transferred_cycle,
            self.transferred_weight_srepr,
        )

    def _maps(self) -> tuple[ChainMap, ChainMap, Mapping[int, sp.ImmutableMatrix]]:
        V = len(self.source.vertex_ids)
        E = len(self.source.edge_ids)
        F = len(self.source.face_ids)
        p0 = _matrix(self.p0_rows, 1, V)
        p2 = _matrix(self.p2_rows, 1, F)
        i0 = _matrix(self.i0_rows, V, 1)
        i2 = _matrix(self.i2_rows, F, 1)
        h0 = _matrix(self.h0_rows, E, V)
        h1 = _matrix(self.h1_rows, F, E)
        source_chain = self.source.chain_complex()
        target_chain = self.target.chain_complex()
        projection = ChainMap(source_chain, target_chain, {0: p0, 2: p2})
        inclusion = ChainMap(target_chain, source_chain, {0: i0, 2: i2})
        return projection, inclusion, {0: h0, 1: h1}

    def verifies(self) -> bool:
        if (
            type(self.source) is not SemanticCellularCertificate
            or type(self.choice) is not TreeCotreeChoiceCertificate
            or type(self.occurrence_normalization)
            is not gn.OccurrenceNormalFormCertificate
            or type(self.target) is not PolynomialWeightedNormal
            or not self.source.verifies()
            or not self.choice.verifies(self.source)
            or not self.occurrence_normalization.verifies()
            or not self.target.verifies()
        ):
            return False
        try:
            expected_matrices = _sdr_matrices(self.source, self.choice)
            source_word = gn.OccurrenceWord.from_signed(am.U(self.source.sphere))
            expected_normalization = gn.normalize_occurrences(am.U(self.source.sphere))
            p0, p2, i0, i2, h0, h1 = expected_matrices
            expected_matrix_rows = tuple(
                _matrix_rows(value) for value in expected_matrices
            )
            expected_cochain_homotopy = self.source.mu * h1
            expected_cochain_rows = tuple(
                tuple(_srepr(entry) for entry in row)
                for row in expected_cochain_homotopy.tolist()
            )
        except (TypeError, ValueError, AssertionError, sp.SympifyError):
            return False
        stored_matrix_rows = (
            self.p0_rows,
            self.p2_rows,
            self.i0_rows,
            self.i2_rows,
            self.h0_rows,
            self.h1_rows,
        )
        # All stored matrices and polynomial strings must first match freshly
        # generated canonical data under exact, type-sensitive equality.
        if not (
            _exact_payload_equal(
                self.occurrence_normalization, expected_normalization
            )
            and _exact_payload_equal(stored_matrix_rows, expected_matrix_rows)
            and _exact_payload_equal(
                self.cochain_homotopy_rows, expected_cochain_rows
            )
            and _exact_payload_equal(self.transferred_cycle, (1,))
            and _exact_payload_equal(
                self.transferred_weight_srepr, self.source.phi_srepr
            )
            and _exact_payload_equal(
                self.transferred_weight_srepr, self.target.weight_srepr
            )
        ):
            return False
        try:
            projection, inclusion, homotopy = self._maps()
            pi = compose_chain_maps(projection, inclusion)
            ip = compose_chain_maps(inclusion, projection)
            identity_source = identity_chain_map(self.source.chain_complex())
            cochain_homotopy = self.source.mu * h1
            stored_cochain_homotopy = sp.ImmutableMatrix([
                [_expr_from_srepr(value) for value in row]
                for row in self.cochain_homotopy_rows
            ])
            transferred_weight = self.source.mu * i2
            target_weight = _expr_from_srepr(self.target.weight_srepr)
            source_phi = _expr_from_srepr(self.source.phi_srepr)
        except (TypeError, ValueError, AssertionError, sp.SympifyError):
            return False
        normal_chain = self.target.chain_complex()
        return (
            _exact_payload_equal(self.occurrence_normalization.source, source_word)
            and _exact_payload_equal(
                self.occurrence_normalization.coefficient_table,
                self.target.coefficient_table,
            )
            and _exact_payload_equal(
                self.occurrence_normalization.normal_form, self.target.normal_word
            )
            and _exact_payload_equal(
                _srepr(source_word.polynomial()), self.source.phi_srepr
            )
            and projection.is_chain_map()
            and inclusion.is_chain_map()
            and all(
                pi.component(degree) == sp.eye(normal_chain.rank(degree))
                for degree in normal_chain.degrees
            )
            and verify_chain_homotopy(identity_source, ip, homotopy)
            and projection.component(2) * self.source.z == sp.ImmutableMatrix([[1]])
            and transferred_weight == sp.ImmutableMatrix([[source_phi]])
            and transferred_weight == sp.ImmutableMatrix([[target_weight]])
            and stored_cochain_homotopy == cochain_homotopy
            and self.source.mu - transferred_weight * p2
            == stored_cochain_homotopy * self.source.d2
            and self.sdr_digest == _sha256(self.canonical_payload)
        )


def build_integral_morse_sdr(
    value: am.SemanticSphere | SemanticCellularCertificate,
    choice: TreeCotreeChoiceCertificate | None = None,
    *,
    root_vertex_id: int | None = None,
    root_face_id: int | None = None,
    primal_edge_indices: tuple[int, ...] | None = None,
) -> IntegralMorseSDRCertificate:
    source = (
        value if type(value) is SemanticCellularCertificate
        else semantic_cellular_certificate(value)
    )
    if type(source) is not SemanticCellularCertificate or not source.verifies():
        raise TypeError("a Morse SDR needs an exact semantic cellular source")
    if choice is not None and any(
        item is not None for item in (root_vertex_id, root_face_id, primal_edge_indices)
    ):
        raise ValueError("supply either a complete choice or choice-building parameters")
    if choice is None:
        choice = build_tree_cotree_choice(
            source,
            root_vertex_id=root_vertex_id,
            root_face_id=root_face_id,
            primal_edge_indices=primal_edge_indices,
        )
    matrices = _sdr_matrices(source, choice)
    normalization = gn.normalize_occurrences(am.U(source.sphere))
    target = _weighted_normal(normalization.coefficient_table)
    h1 = matrices[-1]
    cochain_homotopy = source.mu * h1
    provisional = IntegralMorseSDRCertificate(
        source,
        choice,
        normalization,
        target,
        *tuple(_matrix_rows(value) for value in matrices),
        tuple(tuple(_srepr(entry) for entry in row) for row in cochain_homotopy.tolist()),
        (1,),
        source.phi_srepr,
        "",
    )
    result = replace(provisional, sdr_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the integral tree-cotree SDR failed exact replay")
    return result


class LocalizedObjectKind(str, Enum):
    ORIGINAL = "work80-semantic-original"
    CRITICAL_NORMAL = "polynomially-weighted-critical-normal"


@dataclass(frozen=True)
class LocalizedObject:
    kind: LocalizedObjectKind
    sphere: am.SemanticSphere | None
    normal: PolynomialWeightedNormal
    object_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-localized-object-v1",
            self.kind.value,
            None if self.sphere is None else _sphere_literal_digest(self.sphere),
            self.normal.object_digest,
        )

    @property
    def weight_key(self) -> tuple[tuple[tuple[int, ...], int], ...]:
        return self.normal.coefficient_table.entries

    def verifies(self) -> bool:
        if type(self.kind) is not LocalizedObjectKind or not self.normal.verifies():
            return False
        if self.kind is LocalizedObjectKind.ORIGINAL:
            if type(self.sphere) is not am.SemanticSphere:
                return False
            source_word = gn.OccurrenceWord.from_signed(am.U(self.sphere))
            if not _exact_payload_equal(
                source_word.coefficient_table, self.normal.coefficient_table
            ):
                return False
        elif self.sphere is not None:
            return False
        return self.object_digest == _sha256(self.canonical_payload)


def localized_original(sdr: IntegralMorseSDRCertificate) -> LocalizedObject:
    if type(sdr) is not IntegralMorseSDRCertificate or not sdr.verifies():
        raise TypeError("an original localized object needs one certified SDR")
    provisional = LocalizedObject(
        LocalizedObjectKind.ORIGINAL, sdr.source.sphere, sdr.target, ""
    )
    result = replace(provisional, object_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the original localized object failed replay")
    return result


def localized_normal(normal: PolynomialWeightedNormal) -> LocalizedObject:
    if type(normal) is not PolynomialWeightedNormal or not normal.verifies():
        raise TypeError("a localized normal needs an exact weighted critical object")
    provisional = LocalizedObject(
        LocalizedObjectKind.CRITICAL_NORMAL, None, normal, ""
    )
    result = replace(provisional, object_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the localized normal object failed replay")
    return result


class LocalizedEdgeDirection(str, Enum):
    CONTRACT = "certified-sdr-contraction"
    EXPAND = "formal-localization-inverse"


@dataclass(frozen=True)
class LocalizedMorseEdge:
    direction: LocalizedEdgeDirection
    contraction: IntegralMorseSDRCertificate
    source: LocalizedObject
    target: LocalizedObject
    edge_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-localized-edge-v1",
            self.direction.value,
            self.contraction.sdr_digest,
            self.source.object_digest,
            self.target.object_digest,
        )

    def verifies(self) -> bool:
        if (
            type(self.direction) is not LocalizedEdgeDirection
            or type(self.contraction) is not IntegralMorseSDRCertificate
            or not self.contraction.verifies()
            or not self.source.verifies()
            or not self.target.verifies()
        ):
            return False
        original = localized_original(self.contraction)
        normal = localized_normal(self.contraction.target)
        expected = (
            (original, normal)
            if self.direction is LocalizedEdgeDirection.CONTRACT
            else (normal, original)
        )
        return (
            _exact_payload_equal((self.source, self.target), expected)
            and _exact_payload_equal(
                self.source.weight_key, self.target.weight_key
            )
            and self.edge_digest == _sha256(self.canonical_payload)
        )


def _localized_edge(
    contraction: IntegralMorseSDRCertificate,
    direction: LocalizedEdgeDirection,
) -> LocalizedMorseEdge:
    original = localized_original(contraction)
    normal = localized_normal(contraction.target)
    source, target = (
        (original, normal)
        if direction is LocalizedEdgeDirection.CONTRACT
        else (normal, original)
    )
    provisional = LocalizedMorseEdge(direction, contraction, source, target, "")
    result = replace(provisional, edge_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("a localized Morse edge failed replay")
    return result


@dataclass(frozen=True)
class LocalizedMorsePath:
    source: LocalizedObject
    target: LocalizedObject
    edges: tuple[LocalizedMorseEdge, ...]
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-localized-path-v1",
            self.source.object_digest,
            self.target.object_digest,
            tuple(edge.edge_digest for edge in self.edges),
        )

    def verifies(self) -> bool:
        if (
            not self.source.verifies()
            or not self.target.verifies()
            or type(self.edges) is not tuple
            or any(type(edge) is not LocalizedMorseEdge for edge in self.edges)
        ):
            return False
        cursor = self.source
        for edge in self.edges:
            if not edge.verifies() or not _exact_payload_equal(edge.source, cursor):
                return False
            if not _exact_payload_equal(
                edge.source.weight_key, self.source.weight_key
            ):
                return False
            cursor = edge.target
        return (
            _exact_payload_equal(cursor, self.target)
            and _exact_payload_equal(
                self.target.weight_key, self.source.weight_key
            )
            and self.path_digest == _sha256(self.canonical_payload)
        )


def _localized_path(
    source: LocalizedObject,
    target: LocalizedObject,
    edges: tuple[LocalizedMorseEdge, ...],
) -> LocalizedMorsePath:
    provisional = LocalizedMorsePath(source, target, edges, "")
    result = replace(provisional, path_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("a generated Morse-localized path failed replay")
    return result


@dataclass(frozen=True)
class LocalizedComponentDecision:
    left: LocalizedObject
    right: LocalizedObject
    connected: bool
    connecting_path: LocalizedMorsePath | None
    separating_weight_keys: tuple[
        tuple[tuple[tuple[int, ...], int], ...],
        tuple[tuple[tuple[int, ...], int], ...],
    ] | None
    theorem_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-localized-component-decision-v1",
            self.left.object_digest,
            self.right.object_digest,
            self.connected,
            None if self.connecting_path is None else self.connecting_path.path_digest,
            self.separating_weight_keys,
        )

    def verifies(self) -> bool:
        if not self.left.verifies() or not self.right.verifies() or type(self.connected) is not bool:
            return False
        equal = _exact_payload_equal(self.left.weight_key, self.right.weight_key)
        if equal:
            payload_ok = (
                self.connected
                and type(self.connecting_path) is LocalizedMorsePath
                and _exact_payload_equal(self.connecting_path.source, self.left)
                and _exact_payload_equal(self.connecting_path.target, self.right)
                and self.connecting_path.verifies()
                and self.separating_weight_keys is None
            )
        else:
            payload_ok = (
                not self.connected
                and self.connecting_path is None
                and _exact_payload_equal(
                    self.separating_weight_keys,
                    (self.left.weight_key, self.right.weight_key),
                )
            )
        return payload_ok and self.theorem_digest == _sha256(self.canonical_payload)


def classify_localized_components(
    left: IntegralMorseSDRCertificate,
    right: IntegralMorseSDRCertificate,
) -> LocalizedComponentDecision:
    if not left.verifies() or not right.verifies():
        raise TypeError("component classification needs two certified contractions")
    left_object, right_object = localized_original(left), localized_original(right)
    if left_object.weight_key == right_object.weight_key:
        # Both target normals are literally the same canonical table object.
        left_contract = _localized_edge(left, LocalizedEdgeDirection.CONTRACT)
        right_expand = _localized_edge(right, LocalizedEdgeDirection.EXPAND)
        if left_contract.target != right_expand.source:
            raise AssertionError("equal coefficient tables did not give one normal object")
        path = _localized_path(
            left_object, right_object, (left_contract, right_expand)
        )
        provisional = LocalizedComponentDecision(
            left_object, right_object, True, path, None, ""
        )
    else:
        provisional = LocalizedComponentDecision(
            left_object,
            right_object,
            False,
            None,
            (left_object.weight_key, right_object.weight_key),
            "",
        )
    result = replace(
        provisional, theorem_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the localized component decision failed replay")
    return result


@dataclass(frozen=True)
class ChoiceComparisonRoof:
    left: IntegralMorseSDRCertificate
    right: IntegralMorseSDRCertificate
    normal_loop: LocalizedMorsePath
    comparison_is_declared_identity: bool
    coherence_is_claimed: bool
    roof_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-choice-comparison-roof-v1",
            self.left.sdr_digest,
            self.right.sdr_digest,
            self.normal_loop.path_digest,
            self.comparison_is_declared_identity,
            self.coherence_is_claimed,
        )

    def verifies(self) -> bool:
        if not self.left.verifies() or not self.right.verifies():
            return False
        expected_source = localized_normal(self.left.target)
        return (
            _exact_payload_equal(
                self.left.source.source_literal_digest,
                self.right.source.source_literal_digest,
            )
            and _exact_payload_equal(self.left.target, self.right.target)
            and self.left.choice.certificate_digest
            != self.right.choice.certificate_digest
            and _exact_payload_equal(self.normal_loop.source, expected_source)
            and _exact_payload_equal(self.normal_loop.target, expected_source)
            and self.normal_loop.verifies()
            and _exact_payload_equal(
                tuple(edge.direction for edge in self.normal_loop.edges),
                (LocalizedEdgeDirection.EXPAND, LocalizedEdgeDirection.CONTRACT),
            )
            and self.comparison_is_declared_identity is False
            and self.coherence_is_claimed is False
            and self.roof_digest == _sha256(self.canonical_payload)
        )


def build_choice_comparison(
    left: IntegralMorseSDRCertificate,
    right: IntegralMorseSDRCertificate,
) -> ChoiceComparisonRoof:
    if not left.verifies() or not right.verifies():
        raise TypeError("choice comparison needs two exact SDRs")
    source = localized_normal(left.target)
    loop = _localized_path(
        source,
        localized_normal(right.target),
        (
            _localized_edge(left, LocalizedEdgeDirection.EXPAND),
            _localized_edge(right, LocalizedEdgeDirection.CONTRACT),
        ),
    )
    provisional = ChoiceComparisonRoof(left, right, loop, False, False, "")
    result = replace(provisional, roof_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the choice-comparison roof failed replay")
    return result


def _tetrahedral_fixed_point_free_automorphism(
    sphere: am.SemanticSphere,
) -> am.OrientedCellularIsomorphism:
    vertex_map = {0: 1, 1: 0, 2: 3, 3: 2}
    face_pairs: list[tuple[int, int]] = []
    for source_face in sphere.faces:
        mapped = tuple(vertex_map[vertex] for vertex in source_face.cycle)
        matches = [
            target_face.identifier for target_face in sphere.faces
            if am._rotation_equal(mapped, target_face.cycle)
        ]
        if len(matches) != 1:
            raise AssertionError("the tetrahedral automorphism lost a unique face image")
        face_pairs.append((source_face.identifier, matches[0]))
    result = am.OrientedCellularIsomorphism(
        tuple(sorted(vertex_map.items())), tuple(sorted(face_pairs))
    )
    if not result.verifies(sphere, sphere):
        raise AssertionError("the fixed-point-free tetrahedral map is not an automorphism")
    return result


@dataclass(frozen=True)
class RootNaturalityObstruction:
    sphere: am.SemanticSphere
    automorphism: am.OrientedCellularIsomorphism
    vertex_fixed_points: tuple[int, ...]
    deterministic_root: int
    transported_root: int
    automorphism_natural_vertex_root_exists: bool
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-root-naturality-obstruction-v1",
            _sphere_literal_digest(self.sphere),
            self.automorphism.vertex_map,
            self.automorphism.face_map,
            self.vertex_fixed_points,
            self.deterministic_root,
            self.transported_root,
            self.automorphism_natural_vertex_root_exists,
        )

    def verifies(self) -> bool:
        if (
            type(self.sphere) is not am.SemanticSphere
            or type(self.vertex_fixed_points) is not tuple
            or any(type(vertex) is not int for vertex in self.vertex_fixed_points)
            or type(self.deterministic_root) is not int
            or type(self.transported_root) is not int
        ):
            return False
        mapping = dict(self.automorphism.vertex_map)
        fixed = tuple(sorted(vertex for vertex in mapping if mapping[vertex] == vertex))
        return (
            self.automorphism.verifies(self.sphere, self.sphere)
            and set(mapping) == set(self.sphere.label_map)
            and _exact_payload_equal(fixed, self.vertex_fixed_points)
            and _exact_payload_equal(self.vertex_fixed_points, ())
            and _exact_payload_equal(
                self.deterministic_root, min(self.sphere.label_map)
            )
            and _exact_payload_equal(
                self.transported_root, mapping[self.deterministic_root]
            )
            and self.transported_root != self.deterministic_root
            and self.automorphism_natural_vertex_root_exists is False
            and self.witness_digest == _sha256(self.canonical_payload)
        )


def build_root_naturality_obstruction() -> RootNaturalityObstruction:
    sphere = am.canonical_zero_macroball().semantic
    automorphism = _tetrahedral_fixed_point_free_automorphism(sphere)
    mapping = dict(automorphism.vertex_map)
    root = min(sphere.label_map)
    provisional = RootNaturalityObstruction(
        sphere, automorphism, (), root, mapping[root], False, ""
    )
    result = replace(provisional, witness_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the no-natural-root witness failed replay")
    return result


@dataclass(frozen=True)
class MorseLocalizationReport:
    identifier: str
    universal_domain: str
    generator_relation: str
    component_theorem: str
    normal_object_scope: str
    source_pins: tuple[tuple[str, str], ...]
    panel_sdrs: tuple[IntegralMorseSDRCertificate, ...]
    literal_collapse: LocalizedComponentDecision
    unequal_separation: LocalizedComponentDecision
    choice_comparison: ChoiceComparisonRoof
    root_obstruction: RootNaturalityObstruction
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work113-morse-localization-report-v1",
            self.identifier,
            self.universal_domain,
            self.generator_relation,
            self.component_theorem,
            self.normal_object_scope,
            self.source_pins,
            tuple(item.sdr_digest for item in self.panel_sdrs),
            self.literal_collapse.theorem_digest,
            self.unequal_separation.theorem_digest,
            self.choice_comparison.roof_digest,
            self.root_obstruction.witness_digest,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        pins_ok = all(
            (_root() / path).is_file()
            and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
            for path, digest in self.source_pins
        )
        return (
            self.identifier == MORSE_LOCALIZATION_IDENTIFIER
            and self.universal_domain
            == "every exact Work-80 finite oriented regular SemanticSphere"
            and self.generator_relation
            == "EqvGen component truncation of choice-carrying certified integral tree-cotree SDR generators"
            and self.component_theorem
            == "pi0(M_poly_generated) is equivalent to im(Phi) via the Work-86 coefficient table"
            and "algebraic" in self.normal_object_scope
            and _exact_payload_equal(self.source_pins, FROZEN_SOURCE_PINS)
            and pins_ok
            and type(self.panel_sdrs) is tuple
            and len(self.panel_sdrs) == 8
            and all(
                type(item) is IntegralMorseSDRCertificate
                for item in self.panel_sdrs
            )
            and all(item.verifies() for item in self.panel_sdrs)
            and self.literal_collapse.verifies()
            and self.literal_collapse.connected
            and self.literal_collapse.left.object_digest
            != self.literal_collapse.right.object_digest
            and _exact_payload_equal(
                self.literal_collapse.left.weight_key, ()
            )
            and _exact_payload_equal(
                self.literal_collapse.right.weight_key, ()
            )
            and self.unequal_separation.verifies()
            and not self.unequal_separation.connected
            and self.choice_comparison.verifies()
            and self.root_obstruction.verifies()
            and len(self.nonclaims) == 8
            and all(type(item) is str and item for item in self.nonclaims)
            and self.report_digest == _sha256(self.canonical_payload)
        )


def build_morse_localization_report() -> MorseLocalizationReport:
    # This panel attacks the adapter and construction.  Universality comes
    # from the total builders above and the formal theorem, never from panel
    # extrapolation.
    from . import literal_fibred_disposition as lf

    zero = am.canonical_zero_macroball().semantic
    degree_zero = am.degree_n_macroball(0)[0].semantic
    degree_one = am.degree_n_macroball(1, (0,))[0].semantic
    degree_eight = am.degree_n_macroball(8, (0,) * 8)[0].semantic
    cancellation = am.G((
        am.SignedOccurrence(1, (0, 0, 1)),
        am.SignedOccurrence(-1, (1, 0, 0)),
    )).semantic
    prism_four = lf.all_zero_prism_macroball(4).semantic
    prism_eight = lf.all_zero_prism_macroball(8).semantic
    multi = am.G((
        am.SignedOccurrence(1, (0, 1)),
        am.SignedOccurrence(1, (1, 0)),
        am.SignedOccurrence(-1, (2,)),
    )).semantic
    panel = tuple(build_integral_morse_sdr(value) for value in (
        zero,
        degree_zero,
        degree_one,
        degree_eight,
        cancellation,
        prism_four,
        prism_eight,
        multi,
    ))
    collapse = classify_localized_components(panel[0], panel[5])
    unequal = classify_localized_components(panel[2], panel[7])

    zero_chain = panel[0].source
    alternate_choice = build_tree_cotree_choice(
        zero_chain,
        root_vertex_id=1,
        root_face_id=1,
    )
    alternate_sdr = build_integral_morse_sdr(zero_chain, alternate_choice)
    comparison = build_choice_comparison(panel[0], alternate_sdr)
    root_obstruction = build_root_naturality_obstruction()
    provisional = MorseLocalizationReport(
        MORSE_LOCALIZATION_IDENTIFIER,
        "every exact Work-80 finite oriented regular SemanticSphere",
        "EqvGen component truncation of choice-carrying certified integral tree-cotree SDR generators",
        "pi0(M_poly_generated) is equivalent to im(Phi) via the Work-86 coefficient table",
        "one degree-zero and one degree-two generator, zero differential, and algebraic polynomial weight",
        FROZEN_SOURCE_PINS,
        panel,
        collapse,
        unequal,
        comparison,
        root_obstruction,
        (
            "no contraction or comparison path is a literal v3.1 geometric path",
            "no faithful, conservative, or component-injective reflection to literal geometry is claimed",
            "the critical normal is algebraic and not a regular vertex-product semantic sphere",
            "no root, tree, contraction arrow, or comparison is canonical on an unrooted symmetric sphere",
            "choice-comparison loops are retained; hom-sets are not proved discrete or contractible",
            "no comparison coherence, convergence, finite derivation type, or path bound is claimed",
            "no interior-carrier normalization or Work-82 external PL seam is discharged",
            "Work-86 occurrence normalization remains algebraic rather than a faithful geometric lift",
        ),
        "",
    )
    result = replace(provisional, report_digest=_sha256(provisional.canonical_payload))
    if not result.verifies():
        raise AssertionError("the Work-113 localization report failed exact replay")
    return result
