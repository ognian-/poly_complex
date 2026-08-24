"""Bounded contextual Z22 coherence on the labelled hexagon (Work 115).

This module realizes the complete one-skeleton and two-skeleton of the
hexagonal associahedron inside one fixed, literal, all-zero reverse collar.
The fourteen objects and forty-two directed edges are Work-109 certified Z22
occurrences.  The three square and six pentagon attachments are separately
typed cells; endpoint equality is never treated as a filler.

The resulting bounded path groupoid is thin.  The proof recorded here is
nonabelian: a primal spanning tree leaves eight free generators, the
complementary edges form a dual tree on the nine facets, and a leaf-to-root
Tietze replay eliminates every generator from an actual facet word.  The
abelian cellular calculation is kept separate.  It leaves one primitive,
unfilled two-shell, so the bounded complex has ``H2 = Z`` and supplies no
three-cell or globular coherence theorem.

The module also records the Work-113 inputs making tree--cotree choice
irrelevant after component truncation, and an exact global debt matrix for the
selected v3.1 presentation.  None of the bounded conclusions is promoted to
occurrence-complete, global, globular, convergent, or finite-derivation-type
coherence.

SageMath is required through :mod:`apoly.associahedral_gap`.  The module is
therefore intentionally not imported by :mod:`apoly.__init__`.
"""

from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
from math import gcd
import hashlib
import json
from pathlib import Path
from typing import Callable, Sequence

from . import arithmetic_macroball as am
from . import associahedral_gap as ag
from . import collared_zero_pachner as czp
from . import literal_fibred_disposition as lf
from . import morse_localization as ml


__all__ = [
    "CONTEXTUAL_COHERENCE_IDENTIFIER",
    "FROZEN_SOURCE_PINS",
    "ContextualTriangleColoring",
    "ContextualZ22Object",
    "ContextualZ22Arrow",
    "ContextualZ22Atlas",
    "ContextualFacetBoundary",
    "ContextualSquareFiller",
    "ContextualPentagonFiller",
    "AttachedContextualFiller",
    "TietzeEliminationStep",
    "PathGroupoidThinnessCertificate",
    "PrimitiveTwoShell",
    "Pi0ChoiceIndependenceInputs",
    "FormalContextualCoherenceSeam",
    "DebtFamily",
    "GlobalDebtRow",
    "GlobalDebtMatrix",
    "ContextualCoherenceReport",
    "build_contextual_z22_atlas",
    "build_contextual_fillers",
    "build_path_groupoid_thinness_certificate",
    "build_primitive_two_shell",
    "build_pi0_choice_independence_inputs",
    "build_global_debt_matrix",
    "build_contextual_coherence_report",
]


CONTEXTUAL_COHERENCE_IDENTIFIER = "Coh_poly/contextual-Z22-hexagon/v1"
_SPHERE_NAME = "work115-contextual-Z22-hexagon/reverse-collar"
_V31_PRESENTATION = "M_total/post-audit5/defect-wallet-pilot/v3.1"
_V31_PRESENTATION_DIGEST = (
    "9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de"
)
_WORK112_INVENTORY_DIGEST = (
    "700585696372cdab0413aa4fcd33e7f5ec53532cc14d114d294da861eeecf5ec"
)
_WORK114_LEAN_PATH = "env-lean/EnvLean/ComponentModuliComparison.lean"
_WORK114_LEAN_SHA256 = (
    "bdfce6d8cd239ef478bc9b8d5a71191e0a3d7cc752bc764c40e30d3198211dba"
)

_VERTICAL_SLOTS = (
    "Mv/v1/dim3/1->4/interior/literal-tau/inert",
    "Mv/v1/dim3/4->1/interior/literal-tau/inert",
    "Mv/v1/dim3/2->3/interior/literal-tau/inert",
    "Mv/v1/dim3/3->2/interior/literal-tau/inert",
)
_RETAINED_V2_HORIZONTAL_SLOTS = (
    "lift/Mh/v2/H0/v1/0000--0001/forward",
    "lift/Mh/v2/H0/v1/0000--0001/reverse",
    "lift/Mh/v2/H0/v1/0001--0011/forward",
    "lift/Mh/v2/H0/v1/0001--0011/reverse",
)
_ZERO_PACHNER_HORIZONTAL_SLOTS = (
    "Mh/v3/collared-zero/Z22/Z22/ac-to-bd",
    "Mh/v3/collared-zero/Z22/Z22/bd-to-ac",
    "Mh/v3/collared-zero/Z13-Z31/Z13/one-to-three",
    "Mh/v3/collared-zero/Z13-Z31/Z31/three-to-one",
)
_WALLET_HORIZONTAL_SLOTS = (
    "Mh/v3.1/defect-wallet/e01/work54/e01/forward",
    "Mh/v3.1/defect-wallet/e01/work54/e01/reverse",
    "Mh/v3.1/defect-wallet/e13/work54/e13/forward",
    "Mh/v3.1/defect-wallet/e13/work54/e13/reverse",
    "Mh/v3.1/defect-wallet/e39/work54/e39/forward",
    "Mh/v3.1/defect-wallet/e39/work54/e39/reverse",
)
_STRUCTURAL_SLOTS = (
    "struct.orientation-preserving-reindex.forward",
    "struct.orientation-preserving-reindex.reverse",
    czp.TETRAHEDRAL_REINDEX_FAMILY_IDENTIFIER,
)

FROZEN_SOURCE_PINS = (
    (
        "apoly/associahedral_gap.py",
        "68e63e98dbacbf6e4f1e77232ddfad95fa366fcd269f9c15b5577a7cd5d33a3b",
    ),
    (
        "apoly/collared_zero_pachner.py",
        "6d974e733d098ec38581544130e269a022e3ba67a2cfc1260ea2eb4350245a50",
    ),
    (
        "apoly/morse_localization.py",
        "8bfb97916d7d8481cfcf794f25cebbe5df8f427a8358efafe577bb78818a43a3",
    ),
    (
        "apoly/literal_fibred_disposition.py",
        "ea5679c40307c7d8282fc9f41a56b33c617f814fdf67218446bdadab4c70aab5",
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _exact_payload_equal(left: object, right: object) -> bool:
    """Compare certificate syntax without Python's ``True == 1`` coercion."""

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
    return left == right


def _fails_closed(check: Callable[[], object]) -> bool:
    """Evaluate a certificate predicate without leaking malformed-input errors."""

    try:
        return check() is True
    except (
        ArithmeticError, AttributeError, IndexError, KeyError, OSError,
        TypeError, ValueError, AssertionError,
    ):
        return False


def _pins_replay() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in FROZEN_SOURCE_PINS
    )


def _work112_inventory_replays() -> bool:
    """Bind the debt census to Work 112's exact recursive v3.1 manifest."""

    try:
        inventory = lf.build_generator_inventory()
        vertical = inventory.row(lf.V31StepKind.VERTICAL).entry_ids
        retained = inventory.row(lf.V31StepKind.V2_HORIZONTAL).entry_ids
        old_structural = inventory.row(
            lf.V31StepKind.WORK85_STRUCTURAL
        ).entry_ids
        zero_pachner = inventory.row(lf.V31StepKind.ZERO_PACHNER).entry_ids
        tetra_reindex = inventory.row(
            lf.V31StepKind.TETRA_REINDEX
        ).entry_ids
        wallet = inventory.row(lf.V31StepKind.WALLET_COMPOUND).entry_ids
    except (AttributeError, KeyError, TypeError, ValueError, AssertionError):
        return False
    return (
        type(inventory) is lf.V31GeneratorInventory
        and inventory.verifies()
        and inventory.inventory_digest == _WORK112_INVENTORY_DIGEST
        and inventory.presentation_identifier == _V31_PRESENTATION
        and inventory.presentation_digest == _V31_PRESENTATION_DIGEST
        and _exact_payload_equal(vertical, _VERTICAL_SLOTS)
        and _exact_payload_equal(retained, _RETAINED_V2_HORIZONTAL_SLOTS)
        and _exact_payload_equal(zero_pachner, _ZERO_PACHNER_HORIZONTAL_SLOTS)
        and _exact_payload_equal(wallet, _WALLET_HORIZONTAL_SLOTS)
        and _exact_payload_equal(
            old_structural + tetra_reindex, _STRUCTURAL_SLOTS
        )
        and inventory.total_registered_slots == 21
        and inventory.exact_horizontal_directed_count == 14
        and inventory.exact_vertical_schema_count == 4
        and inventory.exact_old_structural_count == 2
        and inventory.exact_new_structural_family_count == 1
    )


Triangle = tuple[int, int, int]
Diagonal = tuple[int, int]
SignedEdgeWord = tuple[tuple[int, int], ...]


def _cluster_triangles(cellular: ag.CellularData) -> tuple[tuple[Triangle, ...], ...]:
    return tuple(ag._triangles(cluster) for cluster in cellular.clusters)


def _triangle_coloring_assignments(
    cellular: ag.CellularData,
) -> tuple[tuple[Triangle, int], ...]:
    """Deterministically four-colour triangles that occur together.

    Every triangulation then uses face identifiers ``0,1,2,3`` exactly once.
    A triangle common to two triangulations keeps its literal face identifier,
    while either Work-109 Z22 name transport covers the changed pair.
    """

    clusters = _cluster_triangles(cellular)
    triangles = tuple(sorted({triangle for row in clusters for triangle in row}))
    cooccurs = {triangle: set() for triangle in triangles}
    for row in clusters:
        for triangle in row:
            cooccurs[triangle].update(set(row) - {triangle})
    coloring: dict[Triangle, int] = {}

    def solve() -> bool:
        if len(coloring) == len(triangles):
            return True
        triangle = min(
            (item for item in triangles if item not in coloring),
            key=lambda item: (
                -len({coloring[other] for other in cooccurs[item]
                      if other in coloring}),
                -len(cooccurs[item]),
                item,
            ),
        )
        forbidden = {
            coloring[other] for other in cooccurs[triangle] if other in coloring
        }
        for color in range(4):
            if color in forbidden:
                continue
            coloring[triangle] = color
            if solve():
                return True
            del coloring[triangle]
        return False

    if not solve():
        raise ArithmeticError("the hexagon triangle face-id colouring failed")
    return tuple((triangle, coloring[triangle]) for triangle in triangles)


@dataclass(frozen=True)
class ContextualTriangleColoring:
    assignments: tuple[tuple[Triangle, int], ...]
    colors: tuple[int, ...]
    cluster_color_rows: tuple[tuple[int, ...], ...]
    coloring_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-contextual-triangle-colouring-v1",
            self.assignments,
            self.colors,
            self.cluster_color_rows,
        )

    def verifies(self, cellular: ag.CellularData) -> bool:
        if type(cellular) is not ag.CellularData:
            return False
        try:
            expected = _triangle_coloring_assignments(cellular)
            color_map = dict(self.assignments)
            rows = tuple(
                tuple(color_map[triangle] for triangle in triangles)
                for triangles in _cluster_triangles(cellular)
            )
        except (
            ArithmeticError, AttributeError, KeyError, TypeError, ValueError,
            AssertionError,
        ):
            return False
        return (
            type(self.assignments) is tuple
            and all(
                type(row) is tuple
                and len(row) == 2
                and type(row[0]) is tuple
                and len(row[0]) == 3
                and all(type(vertex) is int for vertex in row[0])
                and type(row[1]) is int
                for row in self.assignments
            )
            and _exact_payload_equal(self.assignments, expected)
            and _exact_payload_equal(self.colors, (0, 1, 2, 3))
            and _exact_payload_equal(self.cluster_color_rows, rows)
            and all(tuple(sorted(row)) == self.colors for row in rows)
            and self.coloring_digest == _sha256(self.canonical_payload)
        )


def _build_coloring(cellular: ag.CellularData) -> ContextualTriangleColoring:
    assignments = _triangle_coloring_assignments(cellular)
    mapping = dict(assignments)
    rows = tuple(
        tuple(mapping[triangle] for triangle in triangles)
        for triangles in _cluster_triangles(cellular)
    )
    provisional = ContextualTriangleColoring(assignments, (0, 1, 2, 3), rows, "")
    result = replace(
        provisional, coloring_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(cellular):
        raise AssertionError("the contextual triangle colouring failed replay")
    return result


def _reverse_collar_records() -> tuple[tuple[int, tuple[int, ...]], ...]:
    return tuple((100 + index, (6, (index + 1) % 6, index)) for index in range(6))


def _contextual_sphere(
    triangles: Sequence[Triangle], coloring: ContextualTriangleColoring,
) -> am.SemanticSphere:
    mapping = dict(coloring.assignments)
    vertices = tuple(
        am.SemanticVertex(index, am.AtomicLabel.zero()) for index in range(7)
    )
    selected = tuple(
        am.SemanticFace(mapping[triangle], triangle) for triangle in triangles
    )
    collar = tuple(
        am.SemanticFace(identifier, cycle)
        for identifier, cycle in _reverse_collar_records()
    )
    return am.SemanticSphere(vertices, selected + collar, _SPHERE_NAME)


@dataclass(frozen=True)
class ContextualZ22Object:
    identifier: str
    vertex_index: int
    cluster: tuple[Diagonal, ...]
    selected_face_records: tuple[tuple[int, Triangle], ...]
    reverse_collar_records: tuple[tuple[int, tuple[int, ...]], ...]
    snapshot: czp.MacroballSnapshot
    all_zero: bool
    collar_is_literal: bool
    object_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-contextual-Z22-object-v1",
            self.identifier,
            self.vertex_index,
            self.cluster,
            self.selected_face_records,
            self.reverse_collar_records,
            self.snapshot.digest,
            self.all_zero,
            self.collar_is_literal,
        )

    def verifies(
        self, cellular: ag.CellularData, coloring: ContextualTriangleColoring,
    ) -> bool:
        if (
            type(cellular) is not ag.CellularData
            or type(coloring) is not ContextualTriangleColoring
            or not coloring.verifies(cellular)
            or type(self.vertex_index) is not int
            or not 0 <= self.vertex_index < 14
        ):
            return False
        try:
            triangles = ag._triangles(cellular.clusters[self.vertex_index])
            sphere = _contextual_sphere(triangles, coloring)
            expected_snapshot = czp.MacroballSnapshot.from_macroball(
                am.canonical_macroball(sphere)
            )
            mapping = dict(coloring.assignments)
            selected = tuple(sorted(
                (mapping[triangle], triangle) for triangle in triangles
            ))
        except (
            ArithmeticError, AttributeError, KeyError, TypeError, ValueError,
            AssertionError,
        ):
            return False
        return (
            type(self.snapshot) is czp.MacroballSnapshot
            and self.identifier == f"{CONTEXTUAL_COHERENCE_IDENTIFIER}/object-{self.vertex_index}"
            and _exact_payload_equal(
                self.cluster, cellular.clusters[self.vertex_index]
            )
            and _exact_payload_equal(self.selected_face_records, selected)
            and _exact_payload_equal(
                self.reverse_collar_records, _reverse_collar_records()
            )
            and _exact_payload_equal(self.snapshot, expected_snapshot)
            and all(
                vertex.label == am.AtomicLabel.zero()
                for vertex in self.snapshot.rebuild().semantic.vertices
            )
            and self.all_zero is True
            and self.collar_is_literal is True
            and self.object_digest == _sha256(self.canonical_payload)
        )


def _build_objects(
    cellular: ag.CellularData, coloring: ContextualTriangleColoring,
) -> tuple[ContextualZ22Object, ...]:
    mapping = dict(coloring.assignments)
    result: list[ContextualZ22Object] = []
    for index, cluster in enumerate(cellular.clusters):
        triangles = ag._triangles(cluster)
        sphere = _contextual_sphere(triangles, coloring)
        selected = tuple(sorted(
            (mapping[triangle], triangle) for triangle in triangles
        ))
        provisional = ContextualZ22Object(
            f"{CONTEXTUAL_COHERENCE_IDENTIFIER}/object-{index}",
            index,
            cluster,
            selected,
            _reverse_collar_records(),
            czp.MacroballSnapshot.from_macroball(am.canonical_macroball(sphere)),
            True,
            True,
            "",
        )
        row = replace(
            provisional, object_digest=_sha256(provisional.canonical_payload)
        )
        if not row.verifies(cellular, coloring):
            raise AssertionError("a contextual Z22 object failed replay")
        result.append(row)
    return tuple(result)


@dataclass(frozen=True)
class ContextualZ22Arrow:
    identifier: str
    edge_index: int
    direction: int
    source_vertex: int
    target_vertex: int
    source_diagonal: Diagonal
    reverse_schema: bool
    step: czp.CertifiedZeroPachnerStep
    inverse_identifier: str
    literal_target_match: bool
    endpoint_equality_used: bool
    filler_identifier: None
    arrow_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-contextual-Z22-arrow-v1",
            self.identifier,
            self.edge_index,
            self.direction,
            self.source_vertex,
            self.target_vertex,
            self.source_diagonal,
            self.reverse_schema,
            self.step.step_digest,
            self.inverse_identifier,
            self.literal_target_match,
            self.endpoint_equality_used,
            self.filler_identifier,
        )

    def verifies(
        self, cellular: ag.CellularData,
        objects: tuple[ContextualZ22Object, ...],
    ) -> bool:
        if (
            type(cellular) is not ag.CellularData
            or type(objects) is not tuple
            or len(objects) != 14
            or any(type(row) is not ContextualZ22Object for row in objects)
            or type(self.edge_index) is not int
            or not 0 <= self.edge_index < len(cellular.edges)
            or type(self.direction) is not int
            or self.direction not in (-1, 1)
            or type(self.source_vertex) is not int
            or type(self.target_vertex) is not int
            or type(self.reverse_schema) is not bool
            or type(self.step) is not czp.CertifiedZeroPachnerStep
        ):
            return False
        try:
            left, right = cellular.edges[self.edge_index]
            source, target = (
                (left, right) if self.direction == 1 else (right, left)
            )
            removed = tuple(sorted(
                set(cellular.clusters[source]) - set(cellular.clusters[target])
            ))
            if len(removed) != 1:
                return False
            expected_identifier = (
                f"{CONTEXTUAL_COHERENCE_IDENTIFIER}/edge-{self.edge_index}/"
                f"{'forward' if self.direction == 1 else 'reverse'}"
            )
            expected_inverse = (
                f"{CONTEXTUAL_COHERENCE_IDENTIFIER}/edge-{self.edge_index}/"
                f"{'reverse' if self.direction == 1 else 'forward'}"
            )
            expected_kind = (
                czp.ZeroPachnerKind.Z22_REVERSE
                if self.reverse_schema else czp.ZeroPachnerKind.Z22_FORWARD
            )
            common_face_ids = tuple(sorted(
                identifier for identifier, _ in (
                    set(objects[source].selected_face_records)
                    & set(objects[target].selected_face_records)
                )
            ))
            expected_unchanged = common_face_ids + tuple(range(100, 106))
            expected_step = czp.instantiate_z22(
                objects[source].snapshot.rebuild().semantic,
                removed[0],
                reverse_schema=self.reverse_schema,
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        return _fails_closed(lambda: (
            self.identifier == expected_identifier
            and self.inverse_identifier == expected_inverse
            and self.source_vertex == source
            and self.target_vertex == target
            and _exact_payload_equal(self.source_diagonal, removed[0])
            and self.step.verifies()
            and _exact_payload_equal(self.step, expected_step)
            and self.step.occurrence.kind is expected_kind
            and _exact_payload_equal(self.step.source, objects[source].snapshot)
            and _exact_payload_equal(self.step.target, objects[target].snapshot)
            and _exact_payload_equal(
                self.step.occurrence.unchanged_face_ids, expected_unchanged
            )
            and self.step.occurrence.exact_inverse_replay is True
            and self.literal_target_match is True
            and self.endpoint_equality_used is False
            and self.filler_identifier is None
            and self.arrow_digest == _sha256(self.canonical_payload)
        ))


def _directed_arrow(
    cellular: ag.CellularData,
    objects: tuple[ContextualZ22Object, ...],
    edge_index: int,
    direction: int,
) -> ContextualZ22Arrow:
    left, right = cellular.edges[edge_index]
    source, target = (left, right) if direction == 1 else (right, left)
    diagonal = tuple(sorted(
        set(cellular.clusters[source]) - set(cellular.clusters[target])
    ))[0]
    candidates: list[tuple[bool, czp.CertifiedZeroPachnerStep]] = []
    source_sphere = objects[source].snapshot.rebuild().semantic
    for reverse_schema in (False, True):
        step = czp.instantiate_z22(
            source_sphere, diagonal, reverse_schema=reverse_schema
        )
        if _exact_payload_equal(step.target, objects[target].snapshot):
            candidates.append((reverse_schema, step))
    if len(candidates) != 1:
        raise AssertionError(
            "a contextual flip did not select one literal Work-109 schema"
        )
    reverse_schema, step = candidates[0]
    direction_name = "forward" if direction == 1 else "reverse"
    inverse_name = "reverse" if direction == 1 else "forward"
    provisional = ContextualZ22Arrow(
        f"{CONTEXTUAL_COHERENCE_IDENTIFIER}/edge-{edge_index}/{direction_name}",
        edge_index,
        direction,
        source,
        target,
        diagonal,
        reverse_schema,
        step,
        f"{CONTEXTUAL_COHERENCE_IDENTIFIER}/edge-{edge_index}/{inverse_name}",
        True,
        False,
        None,
        "",
    )
    result = replace(
        provisional, arrow_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(cellular, objects):
        raise AssertionError("a contextual Z22 arrow failed replay")
    return result


def _declared_inverse_step_digest(
    step: czp.CertifiedZeroPachnerStep,
) -> str:
    if type(step) is not czp.CertifiedZeroPachnerStep or not step.verifies():
        raise TypeError("an inverse digest needs one exact Work-109 step")
    return czp.instantiate_inverse(step).step_digest


@dataclass(frozen=True)
class ContextualZ22Atlas:
    identifier: str
    work69_source_digest: str
    work109_source_digest: str
    coloring: ContextualTriangleColoring
    objects: tuple[ContextualZ22Object, ...]
    arrows: tuple[ContextualZ22Arrow, ...]
    object_count: int
    undirected_edge_count: int
    directed_arrow_count: int
    selected_face_count: int
    collar_face_count: int
    atlas_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-contextual-Z22-atlas-v1",
            self.identifier,
            self.work69_source_digest,
            self.work109_source_digest,
            self.coloring.coloring_digest,
            tuple(row.object_digest for row in self.objects),
            tuple(row.arrow_digest for row in self.arrows),
            self.object_count,
            self.undirected_edge_count,
            self.directed_arrow_count,
            self.selected_face_count,
            self.collar_face_count,
        )

    def arrow(self, edge_index: int, direction: int) -> ContextualZ22Arrow:
        matches = tuple(
            row for row in self.arrows
            if row.edge_index == edge_index and row.direction == direction
        )
        if len(matches) != 1:
            raise KeyError("the contextual atlas has no unique directed arrow")
        return matches[0]

    def verifies(self) -> bool:
        try:
            cellular = ag.build_cellular_data()
            if (
                type(self.coloring) is not ContextualTriangleColoring
                or type(self.objects) is not tuple
                or len(self.objects) != 14
                or any(type(row) is not ContextualZ22Object for row in self.objects)
                or type(self.arrows) is not tuple
                or len(self.arrows) != 42
                or any(type(row) is not ContextualZ22Arrow for row in self.arrows)
            ):
                return False
            inverse_pairs = tuple(
                (self.arrow(index, 1), self.arrow(index, -1))
                for index in range(len(cellular.edges))
            )
        except (
            ArithmeticError, AttributeError, KeyError, TypeError, ValueError,
            AssertionError,
        ):
            return False
        return _fails_closed(lambda: (
            self.identifier == CONTEXTUAL_COHERENCE_IDENTIFIER
            and self.work69_source_digest == FROZEN_SOURCE_PINS[0][1]
            and self.work109_source_digest == FROZEN_SOURCE_PINS[1][1]
            and self.coloring.verifies(cellular)
            and all(row.verifies(cellular, self.coloring) for row in self.objects)
            and tuple(row.vertex_index for row in self.objects) == tuple(range(14))
            and all(row.verifies(cellular, self.objects) for row in self.arrows)
            and tuple((row.edge_index, row.direction) for row in self.arrows)
            == tuple(
                (edge, direction)
                for edge in range(21) for direction in (1, -1)
            )
            and all(
                forward.inverse_identifier == reverse.identifier
                and reverse.inverse_identifier == forward.identifier
                and forward.source_vertex == reverse.target_vertex
                and forward.target_vertex == reverse.source_vertex
                and forward.step.occurrence.inverse_kind
                    is reverse.step.occurrence.kind
                and reverse.step.occurrence.inverse_kind
                    is forward.step.occurrence.kind
                and _declared_inverse_step_digest(forward.step)
                    == reverse.step.step_digest
                for forward, reverse in inverse_pairs
            )
            and all(
                type(value) is int for value in (
                    self.object_count,
                    self.undirected_edge_count,
                    self.directed_arrow_count,
                    self.selected_face_count,
                    self.collar_face_count,
                )
            )
            and self.object_count == 14
            and self.undirected_edge_count == 21
            and self.directed_arrow_count == 42
            and self.selected_face_count == 4
            and self.collar_face_count == 6
            and self.atlas_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_contextual_z22_atlas() -> ContextualZ22Atlas:
    cellular = ag.build_cellular_data()
    coloring = _build_coloring(cellular)
    objects = _build_objects(cellular, coloring)
    arrows = tuple(
        _directed_arrow(cellular, objects, edge, direction)
        for edge in range(len(cellular.edges)) for direction in (1, -1)
    )
    provisional = ContextualZ22Atlas(
        CONTEXTUAL_COHERENCE_IDENTIFIER,
        FROZEN_SOURCE_PINS[0][1],
        FROZEN_SOURCE_PINS[1][1],
        coloring,
        objects,
        arrows,
        len(objects),
        len(cellular.edges),
        len(arrows),
        4,
        6,
        "",
    )
    result = replace(
        provisional, atlas_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the contextual Z22 atlas failed exact replay")
    return result


def _edge_index(
    cellular: ag.CellularData, source: int, target: int,
) -> tuple[int, int]:
    support = tuple(sorted((source, target)))
    try:
        index = cellular.edges.index(support)
    except ValueError as exc:
        raise ArithmeticError("a facet boundary contains a non-flip") from exc
    return index, 1 if (source, target) == support else -1


@dataclass(frozen=True)
class ContextualFacetBoundary:
    identifier: str
    facet_index: int
    fixed_diagonal: Diagonal
    vertices: tuple[int, ...]
    directed_arrow_ids: tuple[str, ...]
    signed_edges: tuple[int, ...]
    length: int
    closed_by_literal_composition: bool
    endpoint_equality_used: bool
    boundary_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-contextual-facet-boundary-v1",
            self.identifier,
            self.facet_index,
            self.fixed_diagonal,
            self.vertices,
            self.directed_arrow_ids,
            self.signed_edges,
            self.length,
            self.closed_by_literal_composition,
            self.endpoint_equality_used,
        )

    def verifies(
        self, cellular: ag.CellularData, atlas: ContextualZ22Atlas,
    ) -> bool:
        if (
            type(cellular) is not ag.CellularData
            or type(atlas) is not ContextualZ22Atlas
            or type(self.facet_index) is not int
            or not 0 <= self.facet_index < len(cellular.facets)
        ):
            return False
        try:
            expected_atlas = build_contextual_z22_atlas()
            if (
                atlas is not expected_atlas
                and not _exact_payload_equal(atlas, expected_atlas)
            ):
                return False
            vertices = cellular.facets[self.facet_index]
            pairs = tuple(zip(vertices, vertices[1:] + vertices[:1]))
            expected_edges = tuple(
                _edge_index(cellular, left, right) for left, right in pairs
            )
            expected_arrows = tuple(
                atlas.arrow(edge, direction).identifier
                for edge, direction in expected_edges
            )
            expected_signed = tuple(
                direction * (edge + 1) for edge, direction in expected_edges
            )
            expected_column = tuple(
                int(cellular.facet_boundaries[edge, self.facet_index])
                for edge in range(len(cellular.edges))
            )
            replayed_column = tuple(
                sum(
                    (1 if signed > 0 else -1)
                    for signed in expected_signed if abs(signed) - 1 == edge
                )
                for edge in range(len(cellular.edges))
            )
            composed = tuple(
                atlas.arrow(edge, direction) for edge, direction in expected_edges
            )
        except (
            ArithmeticError, AttributeError, IndexError, KeyError, TypeError,
            ValueError, AssertionError,
        ):
            return False
        return _fails_closed(lambda: (
            self.identifier
            == f"{CONTEXTUAL_COHERENCE_IDENTIFIER}/facet-{self.facet_index}/"
               f"{cellular.facet_names[self.facet_index]}"
            and _exact_payload_equal(
                self.fixed_diagonal, cellular.diagonals[self.facet_index]
            )
            and _exact_payload_equal(self.vertices, vertices)
            and _exact_payload_equal(self.directed_arrow_ids, expected_arrows)
            and _exact_payload_equal(self.signed_edges, expected_signed)
            and _exact_payload_equal(replayed_column, expected_column)
            and self.length == len(vertices)
            and self.length in (4, 5)
            and all(
                row.source_vertex == vertices[index]
                and row.target_vertex == vertices[(index + 1) % len(vertices)]
                for index, row in enumerate(composed)
            )
            and composed[-1].target_vertex == composed[0].source_vertex
            and self.closed_by_literal_composition is True
            and self.endpoint_equality_used is False
            and self.boundary_digest == _sha256(self.canonical_payload)
        ))


def _build_boundaries(
    cellular: ag.CellularData, atlas: ContextualZ22Atlas,
) -> tuple[ContextualFacetBoundary, ...]:
    rows: list[ContextualFacetBoundary] = []
    for index, vertices in enumerate(cellular.facets):
        edge_rows = tuple(
            _edge_index(cellular, left, right)
            for left, right in zip(vertices, vertices[1:] + vertices[:1])
        )
        provisional = ContextualFacetBoundary(
            f"{CONTEXTUAL_COHERENCE_IDENTIFIER}/facet-{index}/"
            f"{cellular.facet_names[index]}",
            index,
            cellular.diagonals[index],
            vertices,
            tuple(
                atlas.arrow(edge, direction).identifier
                for edge, direction in edge_rows
            ),
            tuple(direction * (edge + 1) for edge, direction in edge_rows),
            len(vertices),
            True,
            False,
            "",
        )
        row = replace(
            provisional, boundary_digest=_sha256(provisional.canonical_payload)
        )
        if not row.verifies(cellular, atlas):
            raise AssertionError("a contextual facet boundary failed replay")
        rows.append(row)
    return tuple(rows)


def _boundaries_are_exact(
    cellular: ag.CellularData,
    atlas: ContextualZ22Atlas,
    boundaries: object,
) -> bool:
    """Recognize the canonical nine literal facet boundaries exactly."""

    if (
        type(atlas) is not ContextualZ22Atlas
        or not atlas.verifies()
        or type(boundaries) is not tuple
        or len(boundaries) != 9
        or any(type(row) is not ContextualFacetBoundary for row in boundaries)
    ):
        return False
    try:
        expected = _build_boundaries(cellular, atlas)
    except (ArithmeticError, KeyError, TypeError, ValueError, AssertionError):
        return False
    return (
        tuple(row.facet_index for row in boundaries) == tuple(range(9))
        and all(row.verifies(cellular, atlas) for row in boundaries)
        and _exact_payload_equal(boundaries, expected)
    )


@dataclass(frozen=True)
class ContextualSquareFiller:
    identifier: str
    facet_index: int
    boundary_digest: str
    boundary_arrow_ids: tuple[str, ...]
    right_boundary_vertex: int
    right_boundary_is_identity_path: bool
    local_cell_family: str
    separately_typed: bool
    attached_cell: bool
    inferred_from_endpoint_equality: bool
    filler_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-contextual-square-filler-v1",
            self.identifier,
            self.facet_index,
            self.boundary_digest,
            self.boundary_arrow_ids,
            self.right_boundary_vertex,
            self.right_boundary_is_identity_path,
            self.local_cell_family,
            self.separately_typed,
            self.attached_cell,
            self.inferred_from_endpoint_equality,
        )

    def verifies(self, boundary: ContextualFacetBoundary) -> bool:
        return _fails_closed(lambda: (
            type(boundary) is ContextualFacetBoundary
            and type(boundary.vertices) is tuple
            and len(boundary.vertices) == 4
            and type(boundary.directed_arrow_ids) is tuple
            and len(boundary.directed_arrow_ids) == 4
            and type(boundary.signed_edges) is tuple
            and len(boundary.signed_edges) == 4
            and boundary.closed_by_literal_composition is True
            and boundary.endpoint_equality_used is False
            and boundary.boundary_digest == _sha256(boundary.canonical_payload)
            and type(self.facet_index) is int
            and boundary.length == 4
            and self.identifier == f"{boundary.identifier}/square-filler"
            and self.facet_index == boundary.facet_index
            and self.boundary_digest == boundary.boundary_digest
            and _exact_payload_equal(
                self.boundary_arrow_ids, boundary.directed_arrow_ids
            )
            and type(self.right_boundary_vertex) is int
            and self.right_boundary_vertex == boundary.vertices[0]
            and self.right_boundary_is_identity_path is True
            and self.local_cell_family
            == "contextual-Z22/Z22-independent-flip-square"
            and self.separately_typed is True
            and self.attached_cell is True
            and self.inferred_from_endpoint_equality is False
            and self.filler_digest == _sha256(self.canonical_payload)
        ))


@dataclass(frozen=True)
class ContextualPentagonFiller:
    identifier: str
    facet_index: int
    boundary_digest: str
    boundary_arrow_ids: tuple[str, ...]
    right_boundary_vertex: int
    right_boundary_is_identity_path: bool
    local_cell_family: str
    separately_typed: bool
    attached_cell: bool
    inferred_from_endpoint_equality: bool
    filler_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-contextual-pentagon-filler-v1",
            self.identifier,
            self.facet_index,
            self.boundary_digest,
            self.boundary_arrow_ids,
            self.right_boundary_vertex,
            self.right_boundary_is_identity_path,
            self.local_cell_family,
            self.separately_typed,
            self.attached_cell,
            self.inferred_from_endpoint_equality,
        )

    def verifies(self, boundary: ContextualFacetBoundary) -> bool:
        return _fails_closed(lambda: (
            type(boundary) is ContextualFacetBoundary
            and type(boundary.vertices) is tuple
            and len(boundary.vertices) == 5
            and type(boundary.directed_arrow_ids) is tuple
            and len(boundary.directed_arrow_ids) == 5
            and type(boundary.signed_edges) is tuple
            and len(boundary.signed_edges) == 5
            and boundary.closed_by_literal_composition is True
            and boundary.endpoint_equality_used is False
            and boundary.boundary_digest == _sha256(boundary.canonical_payload)
            and type(self.facet_index) is int
            and boundary.length == 5
            and self.identifier == f"{boundary.identifier}/pentagon-filler"
            and self.facet_index == boundary.facet_index
            and self.boundary_digest == boundary.boundary_digest
            and _exact_payload_equal(
                self.boundary_arrow_ids, boundary.directed_arrow_ids
            )
            and type(self.right_boundary_vertex) is int
            and self.right_boundary_vertex == boundary.vertices[0]
            and self.right_boundary_is_identity_path is True
            and self.local_cell_family
            == "contextual-Z22/Z22-overlap-pentagon"
            and self.separately_typed is True
            and self.attached_cell is True
            and self.inferred_from_endpoint_equality is False
            and self.filler_digest == _sha256(self.canonical_payload)
        ))


AttachedContextualFiller = ContextualSquareFiller | ContextualPentagonFiller


def _square_filler(boundary: ContextualFacetBoundary) -> ContextualSquareFiller:
    provisional = ContextualSquareFiller(
        f"{boundary.identifier}/square-filler",
        boundary.facet_index,
        boundary.boundary_digest,
        boundary.directed_arrow_ids,
        boundary.vertices[0],
        True,
        "contextual-Z22/Z22-independent-flip-square",
        True,
        True,
        False,
        "",
    )
    result = replace(
        provisional, filler_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(boundary):
        raise AssertionError("a contextual square filler failed replay")
    return result


def _pentagon_filler(
    boundary: ContextualFacetBoundary,
) -> ContextualPentagonFiller:
    provisional = ContextualPentagonFiller(
        f"{boundary.identifier}/pentagon-filler",
        boundary.facet_index,
        boundary.boundary_digest,
        boundary.directed_arrow_ids,
        boundary.vertices[0],
        True,
        "contextual-Z22/Z22-overlap-pentagon",
        True,
        True,
        False,
        "",
    )
    result = replace(
        provisional, filler_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(boundary):
        raise AssertionError("a contextual pentagon filler failed replay")
    return result


def build_contextual_fillers(
    atlas: ContextualZ22Atlas | None = None,
) -> tuple[
    tuple[ContextualFacetBoundary, ...],
    tuple[ContextualSquareFiller, ...],
    tuple[ContextualPentagonFiller, ...],
]:
    if atlas is None:
        atlas = build_contextual_z22_atlas()
    if type(atlas) is not ContextualZ22Atlas or not atlas.verifies():
        raise TypeError("contextual fillers need the exact Work-115 atlas")
    cellular = ag.build_cellular_data()
    boundaries = _build_boundaries(cellular, atlas)
    squares = tuple(_square_filler(row) for row in boundaries if row.length == 4)
    pentagons = tuple(
        _pentagon_filler(row) for row in boundaries if row.length == 5
    )
    if (
        len(boundaries) != 9
        or len(squares) != 3
        or len(pentagons) != 6
        or {row.facet_index for row in squares + pentagons} != set(range(9))
    ):
        raise AssertionError("the contextual filler census is not 3+6")
    return boundaries, squares, pentagons


def _primal_tree_edges(cellular: ag.CellularData) -> tuple[int, ...]:
    adjacency: dict[int, list[tuple[int, int]]] = {
        vertex: [] for vertex in range(len(cellular.clusters))
    }
    for edge_index, (left, right) in enumerate(cellular.edges):
        adjacency[left].append((right, edge_index))
        adjacency[right].append((left, edge_index))
    seen = {0}
    queue = deque([0])
    tree: list[int] = []
    while queue:
        parent = queue.popleft()
        for child, edge_index in sorted(adjacency[parent]):
            if child in seen:
                continue
            seen.add(child)
            queue.append(child)
            tree.append(edge_index)
    if len(seen) != len(cellular.clusters):
        raise ArithmeticError("the contextual flip graph is disconnected")
    return tuple(sorted(tree))


def _boundary_word(boundary: ContextualFacetBoundary) -> SignedEdgeWord:
    return tuple(
        (abs(signed) - 1, 1 if signed > 0 else -1)
        for signed in boundary.signed_edges
    )


def _freely_reduce(word: Sequence[tuple[int, int]]) -> SignedEdgeWord:
    stack: list[tuple[int, int]] = []
    for edge, sign in word:
        letter = (edge, sign)
        inverse = (edge, -sign)
        if stack and stack[-1] == inverse:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def _dual_tree_data(
    cellular: ag.CellularData,
    boundaries: tuple[ContextualFacetBoundary, ...],
    primal_tree: tuple[int, ...],
) -> tuple[
    tuple[int, ...],
    tuple[tuple[int, int, int], ...],
    int,
    dict[int, tuple[int, int]],
    dict[int, int],
]:
    chords = tuple(
        edge for edge in range(len(cellular.edges)) if edge not in set(primal_tree)
    )
    incident: dict[int, list[int]] = {edge: [] for edge in chords}
    for boundary in boundaries:
        for edge, _ in _boundary_word(boundary):
            if edge in incident:
                incident[edge].append(boundary.facet_index)
    if any(len(facets) != 2 for facets in incident.values()):
        raise ArithmeticError("a chord is not incident with two associahedral facets")
    dual_edges = tuple(
        (edge, min(facets), max(facets))
        for edge, facets in sorted(incident.items())
    )
    adjacency: dict[int, list[tuple[int, int]]] = {
        facet: [] for facet in range(len(boundaries))
    }
    for edge, left, right in dual_edges:
        adjacency[left].append((right, edge))
        adjacency[right].append((left, edge))
    root = 0
    parent: dict[int, tuple[int, int]] = {}
    depths = {root: 0}
    queue = deque([root])
    while queue:
        facet = queue.popleft()
        for neighbor, edge in sorted(adjacency[facet]):
            if neighbor in depths:
                continue
            parent[neighbor] = (facet, edge)
            depths[neighbor] = depths[facet] + 1
            queue.append(neighbor)
    if len(dual_edges) != len(boundaries) - 1 or len(depths) != len(boundaries):
        raise ArithmeticError("the complementary-edge dual graph is not a tree")
    return chords, dual_edges, root, parent, depths


@dataclass(frozen=True)
class TietzeEliminationStep:
    order: int
    facet_index: int
    facet_identifier: str
    eliminated_edge_index: int
    eliminated_generator: str
    raw_nonabelian_relator: SignedEdgeWord
    previously_eliminated_edges: tuple[int, ...]
    remaining_word: SignedEdgeWord
    unit_exponent: int
    uses_exponent_vector_only: bool
    step_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-nonabelian-Tietze-elimination-step-v1",
            self.order,
            self.facet_index,
            self.facet_identifier,
            self.eliminated_edge_index,
            self.eliminated_generator,
            self.raw_nonabelian_relator,
            self.previously_eliminated_edges,
            self.remaining_word,
            self.unit_exponent,
            self.uses_exponent_vector_only,
        )

    def verifies(
        self,
        boundary: ContextualFacetBoundary,
        primal_tree_edges: tuple[int, ...],
        chord_edges: tuple[int, ...],
    ) -> bool:
        if (
            type(boundary) is not ContextualFacetBoundary
            or type(primal_tree_edges) is not tuple
            or type(chord_edges) is not tuple
            or any(type(edge) is not int for edge in primal_tree_edges)
            or any(type(edge) is not int for edge in chord_edges)
            or type(self.previously_eliminated_edges) is not tuple
            or any(
                type(edge) is not int
                for edge in self.previously_eliminated_edges
            )
            or type(self.order) is not int
            or type(self.facet_index) is not int
            or type(self.eliminated_edge_index) is not int
            or type(self.unit_exponent) is not int
        ):
            return False
        try:
            raw = _boundary_word(boundary)
            inactive = (
                set(primal_tree_edges) | set(self.previously_eliminated_edges)
            )
            remaining = _freely_reduce(
                tuple(letter for letter in raw if letter[0] not in inactive)
            )
        except (
            ArithmeticError, AttributeError, IndexError, KeyError, TypeError,
            ValueError, AssertionError,
        ):
            return False
        return (
            self.order == len(self.previously_eliminated_edges)
            and self.facet_index == boundary.facet_index
            and self.facet_identifier == boundary.identifier
            and self.eliminated_edge_index in chord_edges
            and self.eliminated_edge_index not in self.previously_eliminated_edges
            and self.eliminated_generator
            == f"g_edge_{self.eliminated_edge_index}"
            and _exact_payload_equal(self.raw_nonabelian_relator, raw)
            and len(set(self.previously_eliminated_edges))
                == len(self.previously_eliminated_edges)
            and _exact_payload_equal(self.remaining_word, remaining)
            and _exact_payload_equal(
                self.remaining_word,
                ((self.eliminated_edge_index, self.unit_exponent),),
            )
            and self.unit_exponent in (-1, 1)
            and self.uses_exponent_vector_only is False
            and self.step_digest == _sha256(self.canonical_payload)
        )


def _build_eliminations(
    cellular: ag.CellularData,
    boundaries: tuple[ContextualFacetBoundary, ...],
    primal_tree: tuple[int, ...],
    chords: tuple[int, ...],
    parent: dict[int, tuple[int, int]],
    depths: dict[int, int],
) -> tuple[TietzeEliminationStep, ...]:
    order = tuple(sorted(parent, key=lambda facet: (-depths[facet], facet)))
    eliminated: list[int] = []
    rows: list[TietzeEliminationStep] = []
    for position, facet in enumerate(order):
        _, parent_edge = parent[facet]
        boundary = boundaries[facet]
        raw = _boundary_word(boundary)
        remaining = _freely_reduce(tuple(
            letter for letter in raw
            if letter[0] not in set(primal_tree)
            and letter[0] not in set(eliminated)
        ))
        if len(remaining) != 1 or remaining[0][0] != parent_edge:
            raise ArithmeticError(
                "a dual leaf relator did not isolate its parent generator"
            )
        provisional = TietzeEliminationStep(
            position,
            facet,
            boundary.identifier,
            parent_edge,
            f"g_edge_{parent_edge}",
            raw,
            tuple(sorted(eliminated)),
            remaining,
            remaining[0][1],
            False,
            "",
        )
        row = replace(
            provisional, step_digest=_sha256(provisional.canonical_payload)
        )
        if not row.verifies(boundary, primal_tree, chords):
            raise AssertionError("a nonabelian Tietze step failed replay")
        rows.append(row)
        eliminated.append(parent_edge)
    if set(eliminated) != set(chords):
        raise ArithmeticError("the dual elimination did not kill every chord")
    return tuple(rows)


@dataclass(frozen=True)
class PathGroupoidThinnessCertificate:
    atlas_identifier: str
    primal_root_vertex: int
    primal_tree_edges: tuple[int, ...]
    chord_generator_edges: tuple[int, ...]
    dual_root_facet: int
    dual_tree_edges: tuple[tuple[int, int, int], ...]
    eliminations: tuple[TietzeEliminationStep, ...]
    root_relator_after_elimination: SignedEdgeWord
    inverse_arrow_pairs: tuple[tuple[int, str, str], ...]
    category_law_cells_declared: bool
    inverse_bigon_cells_declared: bool
    fundamental_group_presentation: str
    simplified_fundamental_group: str
    path_groupoid_conclusion: str
    nonabelian_replay: bool
    abelianization_used_to_infer_thinness: bool
    all_generators_eliminated: bool
    path_groupoid_thin: bool
    bounded_scope_only: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-contextual-path-groupoid-thinness-v1",
            self.atlas_identifier,
            self.primal_root_vertex,
            self.primal_tree_edges,
            self.chord_generator_edges,
            self.dual_root_facet,
            self.dual_tree_edges,
            tuple(row.step_digest for row in self.eliminations),
            self.root_relator_after_elimination,
            self.inverse_arrow_pairs,
            self.category_law_cells_declared,
            self.inverse_bigon_cells_declared,
            self.fundamental_group_presentation,
            self.simplified_fundamental_group,
            self.path_groupoid_conclusion,
            self.nonabelian_replay,
            self.abelianization_used_to_infer_thinness,
            self.all_generators_eliminated,
            self.path_groupoid_thin,
            self.bounded_scope_only,
        )

    def verifies(
        self,
        atlas: ContextualZ22Atlas,
        boundaries: tuple[ContextualFacetBoundary, ...],
    ) -> bool:
        try:
            cellular = ag.build_cellular_data()
            if not _boundaries_are_exact(cellular, atlas, boundaries):
                return False
            primal = _primal_tree_edges(cellular)
            chords, dual, root, parent, depths = _dual_tree_data(
                cellular, boundaries, primal
            )
            expected_eliminations = _build_eliminations(
                cellular, boundaries, primal, chords, parent, depths
            )
            eliminated = {row.eliminated_edge_index for row in expected_eliminations}
            root_word = _freely_reduce(tuple(
                letter for letter in _boundary_word(boundaries[root])
                if letter[0] not in set(primal) | eliminated
            ))
            inverse_pairs = tuple(
                (
                    edge,
                    atlas.arrow(edge, 1).arrow_digest,
                    atlas.arrow(edge, -1).arrow_digest,
                )
                for edge in range(len(cellular.edges))
            )
        except (
            ArithmeticError, AttributeError, IndexError, KeyError, TypeError,
            ValueError, AssertionError,
        ):
            return False
        return (
            self.atlas_identifier == atlas.identifier
            and type(self.primal_root_vertex) is int
            and type(self.dual_root_facet) is int
            and self.primal_root_vertex == 0
            and _exact_payload_equal(self.primal_tree_edges, primal)
            and len(self.primal_tree_edges) == 13
            and _exact_payload_equal(self.chord_generator_edges, chords)
            and len(self.chord_generator_edges) == 8
            and self.dual_root_facet == root
            and _exact_payload_equal(self.dual_tree_edges, dual)
            and len(self.dual_tree_edges) == 8
            and type(self.eliminations) is tuple
            and len(self.eliminations) == 8
            and all(type(row) is TietzeEliminationStep for row in self.eliminations)
            and _exact_payload_equal(self.eliminations, expected_eliminations)
            and _exact_payload_equal(self.root_relator_after_elimination, root_word)
            and self.root_relator_after_elimination == ()
            and _exact_payload_equal(self.inverse_arrow_pairs, inverse_pairs)
            and len(self.inverse_arrow_pairs) == 21
            and self.category_law_cells_declared is True
            and self.inverse_bigon_cells_declared is True
            and self.fundamental_group_presentation
            == "8 chord generators and 9 literal square/pentagon facet relators"
            and self.simplified_fundamental_group == "trivial group"
            and self.path_groupoid_conclusion
            == "one filled path class for every ordered pair of contextual objects"
            and self.nonabelian_replay is True
            and self.abelianization_used_to_infer_thinness is False
            and self.all_generators_eliminated is True
            and self.path_groupoid_thin is True
            and self.bounded_scope_only is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def build_path_groupoid_thinness_certificate(
    atlas: ContextualZ22Atlas | None = None,
    boundaries: tuple[ContextualFacetBoundary, ...] | None = None,
) -> PathGroupoidThinnessCertificate:
    if atlas is None:
        atlas = build_contextual_z22_atlas()
    if boundaries is None:
        boundaries = build_contextual_fillers(atlas)[0]
    if type(atlas) is not ContextualZ22Atlas or not atlas.verifies():
        raise TypeError("thinness needs the exact contextual atlas")
    cellular = ag.build_cellular_data()
    if not _boundaries_are_exact(cellular, atlas, boundaries):
        raise TypeError("thinness needs the nine exact contextual boundaries")
    primal = _primal_tree_edges(cellular)
    chords, dual, root, parent, depths = _dual_tree_data(
        cellular, boundaries, primal
    )
    eliminations = _build_eliminations(
        cellular, boundaries, primal, chords, parent, depths
    )
    eliminated = {row.eliminated_edge_index for row in eliminations}
    root_word = _freely_reduce(tuple(
        letter for letter in _boundary_word(boundaries[root])
        if letter[0] not in set(primal) | eliminated
    ))
    provisional = PathGroupoidThinnessCertificate(
        atlas.identifier,
        0,
        primal,
        chords,
        root,
        dual,
        eliminations,
        root_word,
        tuple(
            (
                edge,
                atlas.arrow(edge, 1).arrow_digest,
                atlas.arrow(edge, -1).arrow_digest,
            )
            for edge in range(len(cellular.edges))
        ),
        True,
        True,
        "8 chord generators and 9 literal square/pentagon facet relators",
        "trivial group",
        "one filled path class for every ordered pair of contextual objects",
        True,
        False,
        True,
        True,
        True,
        "",
    )
    result = replace(
        provisional,
        certificate_digest=_sha256(provisional.canonical_payload),
    )
    if not result.verifies(atlas, boundaries):
        raise AssertionError("contextual path-groupoid thinness failed replay")
    return result


@dataclass(frozen=True)
class PrimitiveTwoShell:
    facet_boundary_digests: tuple[str, ...]
    facet_coefficients: tuple[int, ...]
    coefficient_gcd: int
    cellular_boundary_zero: bool
    facet_boundary_rank: int
    two_cycle_kernel_rank: int
    h2_description: str
    primitive: bool
    filled_by_three_cell: bool
    three_cell_identifier: None
    globular_coherence_claimed: bool
    shell_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-primitive-unfilled-two-shell-v1",
            self.facet_boundary_digests,
            self.facet_coefficients,
            self.coefficient_gcd,
            self.cellular_boundary_zero,
            self.facet_boundary_rank,
            self.two_cycle_kernel_rank,
            self.h2_description,
            self.primitive,
            self.filled_by_three_cell,
            self.three_cell_identifier,
            self.globular_coherence_claimed,
        )

    def verifies(
        self,
        cellular: ag.CellularData,
        boundaries: tuple[ContextualFacetBoundary, ...],
    ) -> bool:
        if (
            type(cellular) is not ag.CellularData
            or type(boundaries) is not tuple
            or any(type(row) is not ContextualFacetBoundary for row in boundaries)
        ):
            return False
        try:
            expected_cellular = ag.build_cellular_data()
            atlas = build_contextual_z22_atlas()
        except (
            ArithmeticError, AttributeError, IndexError, KeyError, TypeError,
            ValueError, AssertionError,
        ):
            return False
        if (
            not _exact_payload_equal(cellular, expected_cellular)
            or not _boundaries_are_exact(cellular, atlas, boundaries)
        ):
            return False
        coefficients = tuple(
            int(cellular.top_boundary[index, 0])
            for index in range(cellular.top_boundary.nrows())
        )
        common = 0
        for value in coefficients:
            common = gcd(common, abs(value))
        boundary_zero = all(
            sum(
                int(cellular.facet_boundaries[edge, facet])
                * coefficients[facet]
                for facet in range(len(coefficients))
            ) == 0
            for edge in range(cellular.facet_boundaries.nrows())
        )
        rank = int(cellular.facet_boundaries.rank())
        return (
            _exact_payload_equal(
                self.facet_boundary_digests,
                tuple(row.boundary_digest for row in boundaries),
            )
            and _exact_payload_equal(self.facet_coefficients, coefficients)
            and all(type(value) is int for value in self.facet_coefficients)
            and any(value != 0 for value in self.facet_coefficients)
            and all(
                type(value) is int for value in (
                    self.coefficient_gcd,
                    self.facet_boundary_rank,
                    self.two_cycle_kernel_rank,
                )
            )
            and self.coefficient_gcd == common == 1
            and boundary_zero
            and self.cellular_boundary_zero is True
            and self.facet_boundary_rank == rank == 8
            and self.two_cycle_kernel_rank == len(coefficients) - rank == 1
            and cellular.smith_facets.profile.kernel_rank == 1
            and self.h2_description == "H2(contextual associahedral 2-complex; Z) = Z"
            and self.primitive is True
            and self.filled_by_three_cell is False
            and self.three_cell_identifier is None
            and self.globular_coherence_claimed is False
            and self.shell_digest == _sha256(self.canonical_payload)
        )


def build_primitive_two_shell(
    boundaries: tuple[ContextualFacetBoundary, ...] | None = None,
) -> PrimitiveTwoShell:
    if boundaries is None:
        boundaries = build_contextual_fillers()[0]
    cellular = ag.build_cellular_data()
    atlas = build_contextual_z22_atlas()
    if not _boundaries_are_exact(cellular, atlas, boundaries):
        raise TypeError("a primitive shell needs the nine exact boundaries")
    coefficients = tuple(
        int(cellular.top_boundary[index, 0])
        for index in range(cellular.top_boundary.nrows())
    )
    common = 0
    for value in coefficients:
        common = gcd(common, abs(value))
    provisional = PrimitiveTwoShell(
        tuple(row.boundary_digest for row in boundaries),
        coefficients,
        common,
        True,
        int(cellular.facet_boundaries.rank()),
        len(coefficients) - int(cellular.facet_boundaries.rank()),
        "H2(contextual associahedral 2-complex; Z) = Z",
        True,
        False,
        None,
        False,
        "",
    )
    result = replace(
        provisional, shell_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(cellular, boundaries):
        raise AssertionError("the primitive contextual two-shell failed replay")
    return result


@dataclass(frozen=True)
class Pi0ChoiceIndependenceInputs:
    work113_identifier: str
    work113_source_digest: str
    contextual_object_digest: str
    semantic_cellular_digest: str
    left_choice_digest: str
    right_choice_digest: str
    left_sdr_digest: str
    right_sdr_digest: str
    common_normal_digest: str
    comparison_roof: ml.ChoiceComparisonRoof
    component_quotient: str
    classification_target: str
    comparison_term: str
    identity_law_input: str
    cocycle_law_input: str
    comparison_triangle_commutes: bool
    identity_law: bool
    inverse_law: bool
    cocycle_law: bool
    choice_independent_on_pi0: bool
    literal_path_map_constructed: bool
    path_terms_identified: bool
    path_level_comparison_coherence: bool
    inputs_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-pi0-choice-independence-inputs-v1",
            self.work113_identifier,
            self.work113_source_digest,
            self.contextual_object_digest,
            self.semantic_cellular_digest,
            self.left_choice_digest,
            self.right_choice_digest,
            self.left_sdr_digest,
            self.right_sdr_digest,
            self.common_normal_digest,
            self.comparison_roof.roof_digest,
            self.component_quotient,
            self.classification_target,
            self.comparison_term,
            self.identity_law_input,
            self.cocycle_law_input,
            self.comparison_triangle_commutes,
            self.identity_law,
            self.inverse_law,
            self.cocycle_law,
            self.choice_independent_on_pi0,
            self.literal_path_map_constructed,
            self.path_terms_identified,
            self.path_level_comparison_coherence,
        )

    def verifies(self, atlas: ContextualZ22Atlas) -> bool:
        if (
            type(atlas) is not ContextualZ22Atlas
            or not atlas.verifies()
            or type(self.comparison_roof) is not ml.ChoiceComparisonRoof
        ):
            return False
        roof = self.comparison_roof
        try:
            chain = ml.semantic_cellular_certificate(
                atlas.objects[0].snapshot.rebuild().semantic
            )
        except (
            ArithmeticError, AttributeError, IndexError, KeyError, TypeError,
            ValueError, AssertionError,
        ):
            return False
        return _fails_closed(lambda: (
            self.work113_identifier == ml.MORSE_LOCALIZATION_IDENTIFIER
            and self.work113_source_digest == FROZEN_SOURCE_PINS[2][1]
            and self.contextual_object_digest == atlas.objects[0].object_digest
            and self.semantic_cellular_digest == chain.certificate_digest
            and roof.verifies()
            and self.left_choice_digest
                == roof.left.choice.certificate_digest
            and self.right_choice_digest
                == roof.right.choice.certificate_digest
            and self.left_choice_digest != self.right_choice_digest
            and self.left_sdr_digest == roof.left.sdr_digest
            and self.right_sdr_digest == roof.right.sdr_digest
            and self.common_normal_digest == roof.left.target.object_digest
            and self.common_normal_digest == roof.right.target.object_digest
            and _exact_payload_equal(roof.left.source, chain)
            and _exact_payload_equal(roof.right.source, chain)
            and self.component_quotient == "Relation.EqvGen object components"
            and self.classification_target == "im(Phi)"
            and self.comparison_term
            == "E_left.trans(E_right.symm)"
            and self.identity_law_input
            == "a choice compared with itself has identical component endpoints"
            and self.cocycle_law_input
            == "comparison roofs concatenate through their common exact normal"
            and self.comparison_triangle_commutes is True
            and self.identity_law is True
            and self.inverse_law is True
            and self.cocycle_law is True
            and self.choice_independent_on_pi0 is True
            and self.literal_path_map_constructed is False
            and self.path_terms_identified is False
            and self.path_level_comparison_coherence is False
            and self.inputs_digest == _sha256(self.canonical_payload)
        ))


def build_pi0_choice_independence_inputs(
    atlas: ContextualZ22Atlas | None = None,
) -> Pi0ChoiceIndependenceInputs:
    if atlas is None:
        atlas = build_contextual_z22_atlas()
    if type(atlas) is not ContextualZ22Atlas or not atlas.verifies():
        raise TypeError("pi0 choice inputs need the exact contextual atlas")
    sphere = atlas.objects[0].snapshot.rebuild().semantic
    chain = ml.semantic_cellular_certificate(sphere)
    left_choice = ml.build_tree_cotree_choice(chain)
    right_choice = ml.build_tree_cotree_choice(
        chain, root_vertex_id=1, root_face_id=1
    )
    left = ml.build_integral_morse_sdr(chain, left_choice)
    right = ml.build_integral_morse_sdr(chain, right_choice)
    roof = ml.build_choice_comparison(left, right)
    if not _exact_payload_equal(left.target, right.target):
        raise AssertionError("tree--cotree choices changed the Work-113 normal")
    provisional = Pi0ChoiceIndependenceInputs(
        ml.MORSE_LOCALIZATION_IDENTIFIER,
        FROZEN_SOURCE_PINS[2][1],
        atlas.objects[0].object_digest,
        chain.certificate_digest,
        left_choice.certificate_digest,
        right_choice.certificate_digest,
        left.sdr_digest,
        right.sdr_digest,
        left.target.object_digest,
        roof,
        "Relation.EqvGen object components",
        "im(Phi)",
        "E_left.trans(E_right.symm)",
        "a choice compared with itself has identical component endpoints",
        "comparison roofs concatenate through their common exact normal",
        True,
        True,
        True,
        True,
        True,
        False,
        False,
        False,
        "",
    )
    result = replace(
        provisional, inputs_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(atlas):
        raise AssertionError("the pi0 choice-independence inputs failed replay")
    return result


@dataclass(frozen=True)
class FormalContextualCoherenceSeam:
    """Hash-bound statement of the Python/Lean instantiation boundary."""

    work114_lean_path: str
    work114_lean_sha256: str
    lean_path: str
    lean_sha256: str
    theorem_names: tuple[str, ...]
    executable_certificate: str
    formal_certificate: str
    concrete_atlas_is_formal_graph: bool
    concrete_elimination_is_formal_certificate: bool
    primitive_shell_is_formal_term: bool
    seam_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-formal-contextual-coherence-seam-v2",
            self.work114_lean_path,
            self.work114_lean_sha256,
            self.lean_path,
            self.lean_sha256,
            self.theorem_names,
            self.executable_certificate,
            self.formal_certificate,
            self.concrete_atlas_is_formal_graph,
            self.concrete_elimination_is_formal_certificate,
            self.primitive_shell_is_formal_term,
        )

    def verifies(self) -> bool:
        expected_names = (
            "choiceFamilyComponentEquiv",
            "choiceFamilyComponentEquiv_toPhi",
            "choiceFamilyComponentEquiv_unique",
            "choiceFamilyComponentEquiv_self",
            "choiceFamilyComponentEquiv_symm",
            "choiceFamilyComponentEquiv_trans",
            "choiceFamilyComponentEquiv_original",
            "literalToMorseComponent_changeChoice_commutes",
            "FiniteReversibleGraph",
            "FiniteFacePresentation",
            "PathDerivation",
            "BoundedTietzeEliminationCertificate",
            "BoundedTietzeEliminationCertificate.normalize_cost_le",
            "BoundedTietzeEliminationCertificate.compare_cost_le",
            "filledPathClass_subsingleton",
            "PrimitiveTwoShellBoundary",
        )
        if (
            type(self.work114_lean_path) is not str
            or self.work114_lean_path != _WORK114_LEAN_PATH
            or type(self.work114_lean_sha256) is not str
            or type(self.lean_path) is not str
            or self.lean_path != "env-lean/EnvLean/ContextualCoherence.lean"
            or type(self.lean_sha256) is not str
            or type(self.theorem_names) is not tuple
            or any(type(name) is not str for name in self.theorem_names)
        ):
            return False
        try:
            work114_path = _root() / self.work114_lean_path
            path = _root() / self.lean_path
            work114_digest = hashlib.sha256(work114_path.read_bytes()).hexdigest()
            text = path.read_text()
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
        except (AttributeError, OSError, TypeError, ValueError):
            return False
        return (
            self.work114_lean_sha256 == _WORK114_LEAN_SHA256
            and self.work114_lean_sha256 == work114_digest
            and self.lean_path == "env-lean/EnvLean/ContextualCoherence.lean"
            and "import EnvLean.ComponentModuliComparison" in text
            and len(self.lean_sha256) == 64
            and self.lean_sha256 == digest
            and _exact_payload_equal(self.theorem_names, expected_names)
            and all(name in text for name in self.theorem_names)
            and not any(token in text for token in ("sorry", "admit", "axiom "))
            and self.executable_certificate
            == "exact 14-object atlas with eight nonabelian word eliminations and one primitive cellular shell"
            and self.formal_certificate
            == "generic supplied typed BoundedTietzeEliminationCertificate and PrimitiveTwoShellBoundary; no concrete Python instantiation"
            and self.concrete_atlas_is_formal_graph is False
            and self.concrete_elimination_is_formal_certificate is False
            and self.primitive_shell_is_formal_term is False
            and self.seam_digest == _sha256(self.canonical_payload)
        )


def _build_formal_seam() -> FormalContextualCoherenceSeam:
    path = _root() / "env-lean/EnvLean/ContextualCoherence.lean"
    provisional = FormalContextualCoherenceSeam(
        _WORK114_LEAN_PATH,
        _WORK114_LEAN_SHA256,
        "env-lean/EnvLean/ContextualCoherence.lean",
        hashlib.sha256(path.read_bytes()).hexdigest(),
        (
            "choiceFamilyComponentEquiv",
            "choiceFamilyComponentEquiv_toPhi",
            "choiceFamilyComponentEquiv_unique",
            "choiceFamilyComponentEquiv_self",
            "choiceFamilyComponentEquiv_symm",
            "choiceFamilyComponentEquiv_trans",
            "choiceFamilyComponentEquiv_original",
            "literalToMorseComponent_changeChoice_commutes",
            "FiniteReversibleGraph",
            "FiniteFacePresentation",
            "PathDerivation",
            "BoundedTietzeEliminationCertificate",
            "BoundedTietzeEliminationCertificate.normalize_cost_le",
            "BoundedTietzeEliminationCertificate.compare_cost_le",
            "filledPathClass_subsingleton",
            "PrimitiveTwoShellBoundary",
        ),
        "exact 14-object atlas with eight nonabelian word eliminations and one primitive cellular shell",
        "generic supplied typed BoundedTietzeEliminationCertificate and PrimitiveTwoShellBoundary; no concrete Python instantiation",
        False,
        False,
        False,
        "",
    )
    result = replace(
        provisional, seam_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work-115 formal seam failed replay")
    return result


class DebtFamily(str, Enum):
    VERTICAL_VERTICAL = "vertical/vertical"
    HORIZONTAL_HORIZONTAL = "horizontal/horizontal"
    VERTICAL_HORIZONTAL = "vertical/horizontal"
    STRUCTURAL_VERTICAL = "structural/vertical"
    STRUCTURAL_HORIZONTAL = "structural/horizontal"
    PEIFFER_INTERCHANGE = "Peiffer/interchange"
    EQUATION_COHERENCE = "equation coherence"


@dataclass(frozen=True)
class GlobalDebtRow:
    family: DebtFamily
    left_slot_count: int
    right_slot_count: int
    formal_pairs: int
    globally_admitted_fillers: int
    bounded_contextual_fillers: int
    occurrence_complete: bool
    disposition: str
    residual_scope: str
    row_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-global-coherence-debt-row-v1",
            self.family.value,
            self.left_slot_count,
            self.right_slot_count,
            self.formal_pairs,
            self.globally_admitted_fillers,
            self.bounded_contextual_fillers,
            self.occurrence_complete,
            self.disposition,
            self.residual_scope,
        )

    def verifies(self, expected: tuple[object, ...]) -> bool:
        return (
            type(expected) is tuple
            and len(expected) == 9
            and type(self.family) is DebtFamily
            and type(self.left_slot_count) is int
            and type(self.right_slot_count) is int
            and type(self.formal_pairs) is int
            and type(self.globally_admitted_fillers) is int
            and type(self.bounded_contextual_fillers) is int
            and self.left_slot_count >= 0
            and self.right_slot_count >= 0
            and self.formal_pairs >= 0
            and self.formal_pairs
                == self.left_slot_count * self.right_slot_count
            and self.globally_admitted_fillers >= 0
            and self.bounded_contextual_fillers >= 0
            and type(self.occurrence_complete) is bool
            and type(self.disposition) is str
            and type(self.residual_scope) is str
            and type(self.row_digest) is str
            and _exact_payload_equal(
                (
                    self.family,
                    self.left_slot_count,
                    self.right_slot_count,
                    self.formal_pairs,
                    self.globally_admitted_fillers,
                    self.bounded_contextual_fillers,
                    self.occurrence_complete,
                    self.disposition,
                    self.residual_scope,
                ),
                expected,
            )
            and self.row_digest == _sha256(self.canonical_payload)
        )


_DEBT_SPECS = (
    (
        DebtFamily.VERTICAL_VERTICAL, 4, 4, 16, 0, 0, False, "OPEN",
        "all arbitrary-carrier vertical overlaps remain occurrence-unclassified",
    ),
    (
        DebtFamily.HORIZONTAL_HORIZONTAL, 14, 14, 196, 0, 9, False, "OPEN",
        "the 3+6 contextual Z22 hexagon is bounded; Z13/Z31, zero/wallet, wallet/wallet, and retained-ground overlaps remain",
    ),
    (
        DebtFamily.VERTICAL_HORIZONTAL, 4, 14, 56, 0, 0, False, "OPEN",
        "vertical transport through contextual, retained-ground, zero, and wallet carriers is not classified",
    ),
    (
        DebtFamily.STRUCTURAL_VERTICAL, 3, 4, 12, 0, 0, False, "OPEN",
        "the three structural families have no occurrence-complete vertical action fillers",
    ),
    (
        DebtFamily.STRUCTURAL_HORIZONTAL, 3, 14, 42, 0, 0, False, "OPEN",
        "structural action on retained, zero-Pachner, contextual, and wallet cells is not coherent",
    ),
    (
        DebtFamily.PEIFFER_INTERCHANGE, 18, 18, 324, 0, 0, False, "OPEN",
        "all ordered move/move Peiffer and interchange contexts require a global classifier",
    ),
    (
        DebtFamily.EQUATION_COHERENCE, 3, 1, 3, 0, 0, False, "OPEN",
        "the two retained reindex equations and the tetrahedral reindex family have no global coherence cells",
    ),
)

_RESIDUAL_OBLIGATIONS = (
    "classify every Z13/Z31 and remaining all-zero contextual overlap",
    "construct zero/wallet and wallet/wallet overlap fillers",
    "prove vertical transport through arbitrary contextual carriers",
    "compare retained v2 ground cells with contextual cells",
    "construct the full structural action on all move families",
    "fill the three equation-coherence obligations",
    "upgrade Work-113 component choice independence to coherent path-level comparisons",
)


@dataclass(frozen=True)
class GlobalDebtMatrix:
    presentation_identifier: str
    presentation_digest: str
    work112_inventory_digest: str
    vertical_slots: tuple[str, ...]
    retained_v2_horizontal_slots: tuple[str, ...]
    zero_pachner_horizontal_slots: tuple[str, ...]
    wallet_horizontal_slots: tuple[str, ...]
    structural_slots: tuple[str, ...]
    rows: tuple[GlobalDebtRow, ...]
    total_registered_slots: int
    horizontal_slot_count: int
    move_slot_count: int
    total_formal_pairs: int
    total_globally_admitted_fillers: int
    bounded_contextual_filler_count: int
    pair_sum_is_disjoint_occurrence_count: bool
    realized_overlaps_classified: bool
    residual_obligations: tuple[str, ...]
    global_double_coherence: bool
    globular_coherence: bool
    finite_derivation_type: bool
    matrix_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-exact-global-debt-matrix-v1",
            self.presentation_identifier,
            self.presentation_digest,
            self.work112_inventory_digest,
            self.vertical_slots,
            self.retained_v2_horizontal_slots,
            self.zero_pachner_horizontal_slots,
            self.wallet_horizontal_slots,
            self.structural_slots,
            tuple(row.row_digest for row in self.rows),
            self.total_registered_slots,
            self.horizontal_slot_count,
            self.move_slot_count,
            self.total_formal_pairs,
            self.total_globally_admitted_fillers,
            self.bounded_contextual_filler_count,
            self.pair_sum_is_disjoint_occurrence_count,
            self.realized_overlaps_classified,
            self.residual_obligations,
            self.global_double_coherence,
            self.globular_coherence,
            self.finite_derivation_type,
        )

    def verifies(self) -> bool:
        if (
            type(self.vertical_slots) is not tuple
            or type(self.retained_v2_horizontal_slots) is not tuple
            or type(self.zero_pachner_horizontal_slots) is not tuple
            or type(self.wallet_horizontal_slots) is not tuple
            or type(self.structural_slots) is not tuple
            or type(self.rows) is not tuple
            or type(self.residual_obligations) is not tuple
            or any(type(identifier) is not str for identifier in self.vertical_slots)
            or any(
                type(identifier) is not str
                for identifier in self.retained_v2_horizontal_slots
            )
            or any(
                type(identifier) is not str
                for identifier in self.zero_pachner_horizontal_slots
            )
            or any(
                type(identifier) is not str
                for identifier in self.wallet_horizontal_slots
            )
            or any(type(identifier) is not str for identifier in self.structural_slots)
        ):
            return False
        horizontal = (
            self.retained_v2_horizontal_slots
            + self.zero_pachner_horizontal_slots
            + self.wallet_horizontal_slots
        )
        all_slots = self.vertical_slots + horizontal + self.structural_slots
        return (
            self.presentation_identifier == _V31_PRESENTATION
            and self.presentation_digest == _V31_PRESENTATION_DIGEST
            and self.work112_inventory_digest == _WORK112_INVENTORY_DIGEST
            and _work112_inventory_replays()
            and _exact_payload_equal(self.vertical_slots, _VERTICAL_SLOTS)
            and _exact_payload_equal(
                self.retained_v2_horizontal_slots,
                _RETAINED_V2_HORIZONTAL_SLOTS,
            )
            and _exact_payload_equal(
                self.zero_pachner_horizontal_slots,
                _ZERO_PACHNER_HORIZONTAL_SLOTS,
            )
            and _exact_payload_equal(
                self.wallet_horizontal_slots, _WALLET_HORIZONTAL_SLOTS
            )
            and _exact_payload_equal(self.structural_slots, _STRUCTURAL_SLOTS)
            and len(all_slots) == len(set(all_slots)) == 21
            and all(identifier for identifier in all_slots)
            and all(
                type(value) is int for value in (
                    self.total_registered_slots,
                    self.horizontal_slot_count,
                    self.move_slot_count,
                    self.total_formal_pairs,
                    self.total_globally_admitted_fillers,
                    self.bounded_contextual_filler_count,
                )
            )
            and len(self.rows) == 7
            and all(type(row) is GlobalDebtRow for row in self.rows)
            and tuple(row.family for row in self.rows) == tuple(DebtFamily)
            and all(
                row.verifies(expected)
                for row, expected in zip(self.rows, _DEBT_SPECS)
            )
            and self.total_registered_slots == len(all_slots) == 21
            and self.horizontal_slot_count == len(horizontal) == 14
            and self.move_slot_count == len(self.vertical_slots + horizontal) == 18
            and self.total_formal_pairs
                == sum(row.formal_pairs for row in self.rows) == 649
            and self.total_globally_admitted_fillers
                == sum(row.globally_admitted_fillers for row in self.rows) == 0
            and self.bounded_contextual_filler_count
                == sum(row.bounded_contextual_fillers for row in self.rows) == 9
            and self.pair_sum_is_disjoint_occurrence_count is False
            and self.realized_overlaps_classified is False
            and _exact_payload_equal(
                self.residual_obligations, _RESIDUAL_OBLIGATIONS
            )
            and self.global_double_coherence is False
            and self.globular_coherence is False
            and self.finite_derivation_type is False
            and self.matrix_digest == _sha256(self.canonical_payload)
        )


def _debt_row(spec: tuple[object, ...]) -> GlobalDebtRow:
    provisional = GlobalDebtRow(*spec, "")
    result = replace(
        provisional, row_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(spec):
        raise AssertionError("a global debt row failed replay")
    return result


def build_global_debt_matrix() -> GlobalDebtMatrix:
    rows = tuple(_debt_row(spec) for spec in _DEBT_SPECS)
    provisional = GlobalDebtMatrix(
        _V31_PRESENTATION,
        _V31_PRESENTATION_DIGEST,
        _WORK112_INVENTORY_DIGEST,
        _VERTICAL_SLOTS,
        _RETAINED_V2_HORIZONTAL_SLOTS,
        _ZERO_PACHNER_HORIZONTAL_SLOTS,
        _WALLET_HORIZONTAL_SLOTS,
        _STRUCTURAL_SLOTS,
        rows,
        21,
        14,
        18,
        649,
        0,
        9,
        False,
        False,
        _RESIDUAL_OBLIGATIONS,
        False,
        False,
        False,
        "",
    )
    result = replace(
        provisional, matrix_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the exact global debt matrix failed replay")
    return result


_CONTEXTUAL_NONCLAIMS = (
    "the nine attached fillers classify only this fixed contextual Z22 atlas",
    "literal closure is replayed from Work-109 snapshots, never inferred from equal endpoints",
    "path-groupoid thinness is bounded and does not classify arbitrary occurrences or whiskerings",
    "the primitive H2 generator is unfilled; no three-cell or globular coherence is supplied",
    "Work-113 choice independence is asserted only after object-component truncation",
    "no coherent path-level comparison between arbitrary Morse choices is constructed",
    "the seven-row matrix totals 649 tagged schema-pair obligations, not a disjoint union or realized-overlap census; it has zero occurrence-complete admitted fillers",
    "no global convergence, double coherence, finite derivation type, or global theory follows",
)


@dataclass(frozen=True)
class ContextualCoherenceReport:
    identifier: str
    scope: str
    source_pins: tuple[tuple[str, str], ...]
    atlas: ContextualZ22Atlas
    facet_boundaries: tuple[ContextualFacetBoundary, ...]
    square_fillers: tuple[ContextualSquareFiller, ...]
    pentagon_fillers: tuple[ContextualPentagonFiller, ...]
    thinness: PathGroupoidThinnessCertificate
    primitive_two_shell: PrimitiveTwoShell
    pi0_choice_inputs: Pi0ChoiceIndependenceInputs
    formal_seam: FormalContextualCoherenceSeam
    global_debt: GlobalDebtMatrix
    bounded_path_groupoid_thin: bool
    bounded_h2_is_z: bool
    bounded_globular_coherence: bool
    global_coherence_complete: bool
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def fillers(self) -> tuple[AttachedContextualFiller, ...]:
        return self.square_fillers + self.pentagon_fillers

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work115-contextual-coherence-report-v1",
            self.identifier,
            self.scope,
            self.source_pins,
            self.atlas.atlas_digest,
            tuple(row.boundary_digest for row in self.facet_boundaries),
            tuple(row.filler_digest for row in self.square_fillers),
            tuple(row.filler_digest for row in self.pentagon_fillers),
            self.thinness.certificate_digest,
            self.primitive_two_shell.shell_digest,
            self.pi0_choice_inputs.inputs_digest,
            self.formal_seam.seam_digest,
            self.global_debt.matrix_digest,
            self.bounded_path_groupoid_thin,
            self.bounded_h2_is_z,
            self.bounded_globular_coherence,
            self.global_coherence_complete,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        try:
            cellular = ag.build_cellular_data()
            if (
                type(self.atlas) is not ContextualZ22Atlas
                or type(self.facet_boundaries) is not tuple
                or len(self.facet_boundaries) != 9
                or any(
                    type(row) is not ContextualFacetBoundary
                    for row in self.facet_boundaries
                )
                or type(self.square_fillers) is not tuple
                or len(self.square_fillers) != 3
                or any(
                    type(row) is not ContextualSquareFiller
                    for row in self.square_fillers
                )
                or type(self.pentagon_fillers) is not tuple
                or len(self.pentagon_fillers) != 6
                or any(
                    type(row) is not ContextualPentagonFiller
                    for row in self.pentagon_fillers
                )
                or type(self.thinness) is not PathGroupoidThinnessCertificate
                or type(self.primitive_two_shell) is not PrimitiveTwoShell
                or type(self.pi0_choice_inputs) is not Pi0ChoiceIndependenceInputs
                or type(self.formal_seam) is not FormalContextualCoherenceSeam
                or type(self.global_debt) is not GlobalDebtMatrix
                or type(self.nonclaims) is not tuple
            ):
                return False
            boundary_by_index = {
                row.facet_index: row for row in self.facet_boundaries
            }
        except (
            ArithmeticError, AttributeError, KeyError, TypeError, ValueError,
            AssertionError,
        ):
            return False
        return _fails_closed(lambda: (
            self.identifier == CONTEXTUAL_COHERENCE_IDENTIFIER
            and self.scope
            == "the exact 14-object hexagonal Z22 atlas in one fixed all-zero reverse collar"
            and _exact_payload_equal(self.source_pins, FROZEN_SOURCE_PINS)
            and _pins_replay()
            and self.atlas.verifies()
            and len(boundary_by_index) == 9
            and all(
                type(row) is ContextualFacetBoundary
                and row.verifies(cellular, self.atlas)
                for row in self.facet_boundaries
            )
            and all(
                type(row.facet_index) is int
                and row.facet_index in boundary_by_index
                and row.verifies(boundary_by_index[row.facet_index])
                for row in self.square_fillers
            )
            and all(
                type(row.facet_index) is int
                and row.facet_index in boundary_by_index
                and row.verifies(boundary_by_index[row.facet_index])
                for row in self.pentagon_fillers
            )
            and {row.facet_index for row in self.fillers} == set(range(9))
            and all(
                row.inferred_from_endpoint_equality is False
                for row in self.fillers
            )
            and all(
                row.endpoint_equality_used is False for row in self.atlas.arrows
            )
            and self.thinness.verifies(self.atlas, self.facet_boundaries)
            and self.primitive_two_shell.verifies(
                cellular, self.facet_boundaries
            )
            and self.pi0_choice_inputs.verifies(self.atlas)
            and self.formal_seam.verifies()
            and self.global_debt.verifies()
            and self.bounded_path_groupoid_thin is True
            and self.bounded_h2_is_z is True
            and self.bounded_globular_coherence is False
            and self.global_coherence_complete is False
            and _exact_payload_equal(self.nonclaims, _CONTEXTUAL_NONCLAIMS)
            and self.report_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_contextual_coherence_report() -> ContextualCoherenceReport:
    atlas = build_contextual_z22_atlas()
    boundaries, squares, pentagons = build_contextual_fillers(atlas)
    thinness = build_path_groupoid_thinness_certificate(atlas, boundaries)
    shell = build_primitive_two_shell(boundaries)
    pi0_inputs = build_pi0_choice_independence_inputs(atlas)
    formal_seam = _build_formal_seam()
    debt = build_global_debt_matrix()
    provisional = ContextualCoherenceReport(
        CONTEXTUAL_COHERENCE_IDENTIFIER,
        "the exact 14-object hexagonal Z22 atlas in one fixed all-zero reverse collar",
        FROZEN_SOURCE_PINS,
        atlas,
        boundaries,
        squares,
        pentagons,
        thinness,
        shell,
        pi0_inputs,
        formal_seam,
        debt,
        True,
        True,
        False,
        False,
        _CONTEXTUAL_NONCLAIMS,
        "",
    )
    result = replace(
        provisional, report_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work-115 contextual coherence report failed replay")
    return result
