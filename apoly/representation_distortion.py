"""Work 143: exact finite distortion for two Work-132 representation families.

The module deliberately keeps two fixtures apart.

``shared-square``
    The source tree for ``(log(x) + y)^2``, its literal Work-135 fold
    quotient, and its explicit-copy DAG.  This is the family with an already
    existing occurrence quotient.

``named-pilot``
    The safe-real term ``exp(log(x) + y)`` and its source-operation,
    Exp-Minus-Log, hash-DAG, explicit-copy, and direct-five views.  Compiler
    provenance is reconstructed *during* the finite compilation, rather than
    inferred from equal values afterwards.

All graph metrics are unit undirected shortest-path metrics on the declared
0/1-dimensional operation carrier.  Dependency orientation and ordered input
ports remain in the edge records.  ``maximum_additive_distance_decrease`` is
``max(d_source-d_target)``; it is intentionally distinct from the number of
unordered source pairs identified by a map.

The macro comparison is a typed refinement span, not a point map.  The two
compiler targets remain a semantic/domain/directional-JVP cospan through
their common source.  No Exp-Minus-Log-to-direct-five arrow is constructed.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass, fields, is_dataclass, replace
from fractions import Fraction
from functools import lru_cache
import hashlib
from pathlib import Path
from typing import Callable, Iterable, Mapping

from . import alternative_binary_bases as direct
from . import eml_safe_compiler as exp_minus_log
from . import operation_fold as of
from . import operation_fold_work135 as w135
from . import scalar_jet_kernel as sj


__all__ = [
    "WORK143_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "CarrierVertex",
    "CarrierEdge", "FiniteCarrier", "EdgeImage", "FiberMetric",
    "MapMetric", "SharedSquareFamily", "RefinementSummary", "MacroSpan",
    "SemanticCospan", "NamedPilotFamily", "CellPolicy",
    "Work143RepresentationDistortionReport",
    "build_work143_representation_distortion_report",
    "verify_work143_representation_distortion_report", "focused_attacks",
    "self_check",
]


WORK143_IDENTIFIER = "Coh_poly/work143-representation-distortion/v1"
EXPECTED_REPORT_DIGEST = "da1ee22a86259432f57721f1b5d2a0ca44d3f7ce0f37aa303826efdd95425fd3"

# This is the direct changed cone only.  ``self_check`` hashes these bytes but
# never recursively runs an upstream release experiment or broad replay.
SOURCE_PINS: tuple[tuple[str, str], ...] = (
    ("work-132.md", "e1b44e873a799ba1fe2276d4d6c0e372b575005b26be844bddc338359499ccda"),
    ("work-135.md", "4eb7c2566905bd75817273fbc667a858e4bfdbac52e8c57257f2fb13fc95258e"),
    ("apoly/scalar_jet_kernel.py", "799898c20f7babf79ec49ad3405f07c9ad897231d797c9f6dab0add9ae32417f"),
    ("apoly/eml_safe_compiler.py", "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194"),
    ("apoly/alternative_binary_bases.py", "397ce2e404604ee97c19033732959c025eb2707acd522e8335f1d7521439032a"),
    ("apoly/operation_fold.py", "7763699ab64e1d21f143dfeb99d472288c97490949a31c70ef794ef3d8d348fd"),
    ("apoly/operation_fold_work135.py", "ff5e565b4a3999a0e4f4fe29adc89486df6b7fa5dfdea3341a0156d2d59a55e0"),
    ("env-lean/EnvLean/ScalarJetKernel.lean", "a77c7202903d4ba17f4b3009b3096d7028ce5e85a29267efb9c4a5344d1fb8cd"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RuntimeError, TypeError, ValueError, ZeroDivisionError,
    ):
        return False


def _pins_valid() -> bool:
    return all(
        hashlib.sha256((_root() / path).read_bytes()).hexdigest() == expected
        for path, expected in SOURCE_PINS
    )


def _sealed_tree(value: object) -> bool:
    if is_dataclass(value):
        return (
            hasattr(value, "digest") and of._seal_valid(value, type(value))
            and all(field.name == "digest" or _sealed_tree(getattr(value, field.name))
                    for field in fields(value))
        )
    if type(value) is tuple:
        return all(_sealed_tree(item) for item in value)
    return True


@dataclass(frozen=True, slots=True)
class CarrierVertex:
    identifier: str
    label: str
    role: str
    source_path: tuple[int, ...]
    semantic_owner: str | None
    digest: str


@dataclass(frozen=True, slots=True)
class CarrierEdge:
    identifier: str
    producer: str
    consumer: str
    producer_port: str
    consumer_port: str
    role: str
    digest: str


@dataclass(frozen=True, slots=True)
class FiniteCarrier:
    identifier: str
    fixture: str
    carrier_kind: str
    presentation: str
    boundary_policy: str
    vertices: tuple[CarrierVertex, ...]
    edges: tuple[CarrierEdge, ...]
    vertex_count: int
    edge_token_count: int
    simple_edge_count: int
    cell_counts: tuple[int, int, int, int]
    operation_census: tuple[tuple[str, int], ...]
    distance_census: tuple[tuple[int, int], ...]
    diameter: int
    critical_path_vertices: int
    connected: bool
    directed_acyclic: bool
    ordered_ports_retained: bool
    unit_undirected_metric: bool
    digest: str


@dataclass(frozen=True, slots=True)
class EdgeImage:
    source_edge: str
    target_path_edges: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class FiberMetric:
    target_vertex: str
    source_members: tuple[str, ...]
    diameter: int | None
    digest: str


@dataclass(frozen=True, slots=True)
class MapMetric:
    identifier: str
    map_kind: str
    source_carrier: str
    target_carrier: str
    vertex_map: tuple[tuple[str, str], ...]
    edge_images: tuple[EdgeImage, ...]
    total_function: bool
    injective: bool
    surjective: bool
    target_edge_image_exact: bool
    lipschitz_numerator: int
    lipschitz_denominator: int
    maximum_additive_distance_decrease: int
    identified_unordered_pair_count: int
    maximum_fiber_diameter: int
    fibers: tuple[FiberMetric, ...]
    edge_image_length_census: tuple[tuple[int, int], ...]
    contracted_edge_count: int
    unit_edge_image_count: int
    subdivided_edge_count: int
    maximum_edge_image_length: int
    maximum_collapse_witness: tuple[str, str, int, int]
    maximum_fiber_witness: tuple[str, str, int, int]
    inverse_claimed: bool
    bilipschitz_distortion_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SharedSquareFamily:
    expression: str
    domain: tuple[str, ...]
    tree: FiniteCarrier
    quotient: FiniteCarrier
    explicit_copy_dag: FiniteCarrier
    tree_to_quotient: MapMetric
    copy_collapse: MapMetric
    copy_section: MapMetric
    tree_to_copy: MapMetric
    collapse_after_section_is_identity: bool
    section_after_collapse_is_identity: bool
    existing_work135_fold_digest: str
    existing_fold_map_literal: bool
    copy_maps_new_in_work143: bool
    fixtures_not_named_pilot: bool
    digest: str


@dataclass(frozen=True, slots=True)
class RefinementSummary:
    target_carrier: str
    semantic_cell_count: int
    total_syntax_nodes: int | None
    unit_cost_critical_path: int
    relation_valued_region: bool
    point_map_supplied: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MacroSpan:
    identifier: str
    source_macro_cells: int
    source_interface: tuple[str, ...]
    refinements: tuple[RefinementSummary, ...]
    comparison_kind: str
    point_map: None
    lipschitz_constant: None
    avoids_large_materialization: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SemanticCospan:
    source_term: str
    chart: tuple[str, ...]
    source_value: str
    source_tangent: str
    exp_minus_log_value: str
    exp_minus_log_tangent: str
    direct_five_value: str
    direct_five_tangent: str
    source_domain: tuple[str, ...]
    exp_minus_log_domain: tuple[str, ...]
    direct_five_domain: tuple[str, ...]
    value_domain_jvp_agree: bool
    source_to_exp_minus_log_whole_term_compiler: bool
    source_to_direct_five_whole_term_compiler: bool
    exp_minus_log_to_direct_five_syntax_arrow: None
    exp_minus_log_to_direct_five_representation_arrow: None
    geometric_carrier_from_semantic_square: None
    safe_real_branch_crossing_admitted: bool
    global_complex_log_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class NamedPilotFamily:
    expression: str
    source_syntax: FiniteCarrier
    source_operation_spine: FiniteCarrier
    exp_minus_log_tree: FiniteCarrier
    exp_minus_log_hash_dag: FiniteCarrier
    exp_minus_log_copy_dag: FiniteCarrier
    direct_five_tree: FiniteCarrier
    exp_minus_log_hash_quotient: MapMetric
    exp_minus_log_copy_collapse: MapMetric
    exp_minus_log_copy_section: MapMetric
    exp_minus_log_tree_to_copy: MapMetric
    exp_minus_log_tree_provenance: MapMetric
    exp_minus_log_hash_provenance: MapMetric
    exp_minus_log_copy_provenance: MapMetric
    direct_five_tree_provenance: MapMetric
    hash_classes_provenance_homogeneous: bool
    hash_policy: str
    copied_computed_gate_outputs: int
    leaves_excluded_from_gate_hash_policy: bool
    macro_span: MacroSpan
    semantic_cospan: SemanticCospan
    digest: str


@dataclass(frozen=True, slots=True)
class CellPolicy:
    maximum_native_dimension: int
    square_count: int
    cube_count: int
    incidence_and_metric_layers_separate: bool
    semantic_operations_and_copy_separate: bool
    edge_image_exactness_not_higher_coherence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work143RepresentationDistortionReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    shared_square: SharedSquareFamily
    named_pilot: NamedPilotFamily
    cell_policy: CellPolicy
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    focused_attack_count: int
    digest: str


def _vertex(
    identifier: str, label: str, role: str, path: tuple[int, ...] = (),
    owner: str | None = None,
) -> CarrierVertex:
    return of._seal(CarrierVertex(identifier, label, role, path, owner, ""))


def _edge(
    identifier: str, producer: str, consumer: str,
    producer_port: str = "out", consumer_port: str = "in0",
    role: str = "typed-producer-consumer",
) -> CarrierEdge:
    return of._seal(CarrierEdge(
        identifier, producer, consumer, producer_port, consumer_port, role, "",
    ))


def _adjacency(carrier: FiniteCarrier) -> dict[str, set[str]]:
    adjacency = {vertex.identifier: set() for vertex in carrier.vertices}
    for edge in carrier.edges:
        adjacency[edge.producer].add(edge.consumer)
        adjacency[edge.consumer].add(edge.producer)
    return adjacency


def _distances(carrier: FiniteCarrier) -> dict[str, dict[str, int]]:
    adjacency = _adjacency(carrier)
    result: dict[str, dict[str, int]] = {}
    for source in adjacency:
        distance = {source: 0}
        queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target not in distance:
                    distance[target] = distance[current] + 1
                    queue.append(target)
        result[source] = distance
    return result


def _critical_path(vertices: tuple[CarrierVertex, ...], edges: tuple[CarrierEdge, ...]) -> tuple[int, bool]:
    identifiers = {vertex.identifier for vertex in vertices}
    consumers: dict[str, list[str]] = {identifier: [] for identifier in identifiers}
    indegree = {identifier: 0 for identifier in identifiers}
    for edge in edges:
        consumers[edge.producer].append(edge.consumer)
        indegree[edge.consumer] += 1
    queue = deque(sorted(identifier for identifier, degree in indegree.items() if degree == 0))
    longest = {identifier: 1 for identifier in identifiers}
    seen = 0
    while queue:
        current = queue.popleft()
        seen += 1
        for target in consumers[current]:
            longest[target] = max(longest[target], longest[current] + 1)
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)
    return (max(longest.values(), default=0), seen == len(identifiers))


def _carrier(
    identifier: str, fixture: str, kind: str, presentation: str,
    boundary_policy: str, vertices: Iterable[CarrierVertex],
    edges: Iterable[CarrierEdge],
) -> FiniteCarrier:
    vertex_rows = tuple(sorted(vertices, key=lambda row: row.identifier))
    edge_rows = tuple(sorted(edges, key=lambda row: row.identifier))
    vertex_ids = tuple(row.identifier for row in vertex_rows)
    if len(set(vertex_ids)) != len(vertex_ids):
        raise ValueError("duplicate carrier vertex")
    edge_ids = tuple(row.identifier for row in edge_rows)
    if len(set(edge_ids)) != len(edge_ids):
        raise ValueError("duplicate carrier edge")
    if any(edge.producer not in vertex_ids or edge.consumer not in vertex_ids
           for edge in edge_rows):
        raise ValueError("carrier edge has missing endpoint")
    provisional = FiniteCarrier(
        identifier, fixture, kind, presentation, boundary_policy,
        vertex_rows, edge_rows, len(vertex_rows), len(edge_rows), 0,
        (len(vertex_rows), len(edge_rows), 0, 0),
        tuple(sorted(Counter(vertex.label for vertex in vertex_rows).items())),
        (), 0, 0, False, False, True, True, "",
    )
    adjacency = _adjacency(provisional)
    distances = _distances(provisional)
    connected = not vertex_rows or all(len(row) == len(vertex_rows) for row in distances.values())
    if not connected:
        raise ValueError("finite metric carrier must be connected")
    pairs = Counter()
    for index, left in enumerate(vertex_ids):
        for right in vertex_ids[index + 1:]:
            pairs[distances[left][right]] += 1
    simple_edges = {
        tuple(sorted((edge.producer, edge.consumer))) for edge in edge_rows
        if edge.producer != edge.consumer
    }
    critical, acyclic = _critical_path(vertex_rows, edge_rows)
    return of._seal(replace(
        provisional, simple_edge_count=len(simple_edges),
        distance_census=tuple(sorted(pairs.items())),
        diameter=max(pairs, default=0), critical_path_vertices=critical,
        connected=connected, directed_acyclic=acyclic, digest="",
    ))


def _edge_lookup(carrier: FiniteCarrier) -> dict[str, CarrierEdge]:
    return {edge.identifier: edge for edge in carrier.edges}


def _edge_image(source_edge: str, path: tuple[str, ...]) -> EdgeImage:
    return of._seal(EdgeImage(source_edge, path, ""))


def _map_metric(
    identifier: str, kind: str, source: FiniteCarrier, target: FiniteCarrier,
    vertex_map: Mapping[str, str], edge_paths: Mapping[str, tuple[str, ...]],
) -> MapMetric:
    source_vertices = {row.identifier for row in source.vertices}
    target_vertices = {row.identifier for row in target.vertices}
    if set(vertex_map) != source_vertices or not set(vertex_map.values()) <= target_vertices:
        raise ValueError("vertex map is not total into target")
    if set(edge_paths) != {row.identifier for row in source.edges}:
        raise ValueError("edge map is not total")
    source_edges = _edge_lookup(source)
    target_edges = _edge_lookup(target)
    for source_id, path in edge_paths.items():
        source_edge = source_edges[source_id]
        mapped_start = vertex_map[source_edge.producer]
        mapped_end = vertex_map[source_edge.consumer]
        if not path:
            if mapped_start != mapped_end:
                raise ValueError("nontrivial edge contracted between distinct images")
            continue
        current = mapped_start
        for target_id in path:
            if target_id not in target_edges:
                raise ValueError("unknown target edge")
            target_edge = target_edges[target_id]
            if target_edge.producer != current:
                raise ValueError("directed target edge path is not composable")
            current = target_edge.consumer
        if current != mapped_end:
            raise ValueError("edge path has wrong endpoint")
    source_distance = _distances(source)
    target_distance = _distances(target)
    source_ids = tuple(sorted(source_vertices))
    ratios: list[tuple[Fraction, tuple[str, str, int, int]]] = []
    decreases: list[tuple[int, tuple[str, str, int, int]]] = []
    for index, left in enumerate(source_ids):
        for right in source_ids[index + 1:]:
            before = source_distance[left][right]
            after = target_distance[vertex_map[left]][vertex_map[right]]
            ratios.append((Fraction(after, before), (left, right, before, after)))
            decreases.append((before - after, (left, right, before, after)))
    lip, _lip_witness = max(ratios, default=(Fraction(0), ("", "", 0, 0)))
    maximum_decrease, decrease_witness = max(
        decreases, default=(0, ("", "", 0, 0)), key=lambda row: row[0],
    )
    fibers: list[FiberMetric] = []
    identified_pairs = 0
    fiber_candidates: list[tuple[int, tuple[str, str, int, int]]] = []
    for target_id in sorted(target_vertices):
        members = tuple(sorted(source_id for source_id in source_ids
                               if vertex_map[source_id] == target_id))
        if not members:
            diameter = None
        else:
            pair_rows = [
                (source_distance[left][right], (left, right,
                 source_distance[left][right], 0))
                for index, left in enumerate(members)
                for right in members[index + 1:]
            ]
            diameter, witness = max(
                pair_rows, default=(0, (members[0], members[0], 0, 0)),
                key=lambda row: row[0],
            )
            fiber_candidates.append((diameter, witness))
            identified_pairs += len(members) * (len(members) - 1) // 2
        fibers.append(of._seal(FiberMetric(target_id, members, diameter, "")))
    maximum_fiber, fiber_witness = max(
        fiber_candidates, default=(0, ("", "", 0, 0)), key=lambda row: row[0],
    )
    length_census = Counter(len(path) for path in edge_paths.values())
    covered = {edge for path in edge_paths.values() for edge in path}
    return of._seal(MapMetric(
        identifier, kind, source.identifier, target.identifier,
        tuple(sorted(vertex_map.items())),
        tuple(_edge_image(edge_id, edge_paths[edge_id])
              for edge_id in sorted(edge_paths)),
        True, len(set(vertex_map.values())) == len(vertex_map),
        set(vertex_map.values()) == target_vertices,
        covered == set(target_edges), lip.numerator, lip.denominator,
        maximum_decrease, identified_pairs, maximum_fiber, tuple(fibers),
        tuple(sorted(length_census.items())), length_census[0],
        length_census[1], sum(count for length, count in length_census.items()
                              if length > 1), max(length_census, default=0),
        decrease_witness, fiber_witness, False, False, "",
    ))


def _map_rows(mapping: MapMetric) -> dict[str, str]:
    return dict(mapping.vertex_map)


def _map_edge_rows(mapping: MapMetric) -> dict[str, tuple[str, ...]]:
    return {row.source_edge: row.target_path_edges for row in mapping.edge_images}


def _compose_map(
    identifier: str, kind: str, source: FiniteCarrier, middle: FiniteCarrier,
    target: FiniteCarrier, first: MapMetric, second: MapMetric,
) -> MapMetric:
    first_vertices = _map_rows(first)
    second_vertices = _map_rows(second)
    first_edges = _map_edge_rows(first)
    second_edges = _map_edge_rows(second)
    vertices = {source_id: second_vertices[middle_id]
                for source_id, middle_id in first_vertices.items()}
    paths = {
        source_edge: tuple(
            target_edge for middle_edge in middle_path
            for target_edge in second_edges[middle_edge]
        )
        for source_edge, middle_path in first_edges.items()
    }
    return _map_metric(identifier, kind, source, target, vertices, paths)


def _build_shared_square() -> SharedSquareFamily:
    fixture = w135.build_work132_fixture()
    projection = dict(fixture.neutral_projection)
    if (
        projection.get("unfold_occurrences"), projection.get("fold_classes"),
        projection.get("explicit_DAG_occurrences"),
        projection.get("source_incidences"), projection.get("quotient_incidences"),
        projection.get("explicit_copy_cells"),
    ) != (9, 5, 6, 13, 10, 1):
        raise AssertionError("Work135 shared-square import drift")

    tree = _carrier(
        "shared-square/tree", "shared-square", "rooted-term-tree",
        "work132-safe-real-source/v1", "interfaces-excluded; ordered internal ports retained",
        (
            _vertex("x-left", "variable-read:x", "structural-wiring"),
            _vertex("log-left", "log", "semantic-operation"),
            _vertex("y-left", "variable-read:y", "structural-wiring"),
            _vertex("add-left", "add", "semantic-operation"),
            _vertex("x-right", "variable-read:x", "structural-wiring"),
            _vertex("log-right", "log", "semantic-operation"),
            _vertex("y-right", "variable-read:y", "structural-wiring"),
            _vertex("add-right", "add", "semantic-operation"),
            _vertex("mul", "mul", "semantic-operation"),
        ),
        (
            _edge("t-xlog-left", "x-left", "log-left"),
            _edge("t-logadd-left", "log-left", "add-left", consumer_port="in0"),
            _edge("t-yadd-left", "y-left", "add-left", consumer_port="in1"),
            _edge("t-addmul-left", "add-left", "mul", consumer_port="in0"),
            _edge("t-xlog-right", "x-right", "log-right"),
            _edge("t-logadd-right", "log-right", "add-right", consumer_port="in0"),
            _edge("t-yadd-right", "y-right", "add-right", consumer_port="in1"),
            _edge("t-addmul-right", "add-right", "mul", consumer_port="in1"),
        ),
    )
    quotient = _carrier(
        "shared-square/quotient", "shared-square", "witnessed-operation-fold",
        "work135-scalar-sharing-fold/v1",
        "four source input seams retained outside this internal metric",
        (
            _vertex("x", "variable-read:x", "structural-wiring"),
            _vertex("log", "log", "semantic-operation"),
            _vertex("y", "variable-read:y", "structural-wiring"),
            _vertex("add", "add", "semantic-operation"),
            _vertex("mul", "mul", "semantic-operation"),
        ),
        (
            _edge("q-xlog", "x", "log"),
            _edge("q-logadd", "log", "add", consumer_port="in0"),
            _edge("q-yadd", "y", "add", consumer_port="in1"),
            _edge("q-addmul-0", "add", "mul", consumer_port="in0"),
            _edge("q-addmul-1", "add", "mul", consumer_port="in1"),
        ),
    )
    copy_dag = _carrier(
        "shared-square/explicit-copy-dag", "shared-square", "shared-operation-DAG",
        "work135-explicit-copy-DAG/v1", "consolidated x/y inputs; output excluded",
        (
            _vertex("x", "variable-read:x", "structural-wiring"),
            _vertex("log", "log", "semantic-operation"),
            _vertex("y", "variable-read:y", "structural-wiring"),
            _vertex("add", "add", "semantic-operation"),
            _vertex("copy", "copy", "structural-wiring"),
            _vertex("mul", "mul", "semantic-operation"),
        ),
        (
            _edge("d-xlog", "x", "log"),
            _edge("d-logadd", "log", "add", consumer_port="in0"),
            _edge("d-yadd", "y", "add", consumer_port="in1"),
            _edge("d-addcopy", "add", "copy"),
            _edge("d-copymul-0", "copy", "mul", producer_port="out0", consumer_port="in0"),
            _edge("d-copymul-1", "copy", "mul", producer_port="out1", consumer_port="in1"),
        ),
    )
    q_vertices = {
        "x-left": "x", "x-right": "x", "log-left": "log",
        "log-right": "log", "y-left": "y", "y-right": "y",
        "add-left": "add", "add-right": "add", "mul": "mul",
    }
    q_edges = {
        "t-xlog-left": ("q-xlog",), "t-xlog-right": ("q-xlog",),
        "t-logadd-left": ("q-logadd",), "t-logadd-right": ("q-logadd",),
        "t-yadd-left": ("q-yadd",), "t-yadd-right": ("q-yadd",),
        "t-addmul-left": ("q-addmul-0",),
        "t-addmul-right": ("q-addmul-1",),
    }
    quotient_map = _map_metric(
        "shared-square/tree-to-quotient", "literal-witnessed-fold",
        tree, quotient, q_vertices, q_edges,
    )
    collapse = _map_metric(
        "shared-square/copy-collapse", "copy-node-collapse", copy_dag, quotient,
        {"x": "x", "log": "log", "y": "y", "add": "add",
         "copy": "add", "mul": "mul"},
        {"d-xlog": ("q-xlog",), "d-logadd": ("q-logadd",),
         "d-yadd": ("q-yadd",), "d-addcopy": (),
         "d-copymul-0": ("q-addmul-0",),
         "d-copymul-1": ("q-addmul-1",)},
    )
    section = _map_metric(
        "shared-square/copy-section", "edge-to-path-copy-refinement",
        quotient, copy_dag,
        {name: name for name in ("x", "log", "y", "add", "mul")},
        {"q-xlog": ("d-xlog",), "q-logadd": ("d-logadd",),
         "q-yadd": ("d-yadd",),
         "q-addmul-0": ("d-addcopy", "d-copymul-0"),
         "q-addmul-1": ("d-addcopy", "d-copymul-1")},
    )
    tree_copy = _compose_map(
        "shared-square/tree-to-copy", "fold-then-copy-refinement",
        tree, quotient, copy_dag, quotient_map, section,
    )
    collapse_rows = _map_rows(collapse)
    section_rows = _map_rows(section)
    return of._seal(SharedSquareFamily(
        "(log(x)+y)^2", ("x>0",), tree, quotient, copy_dag,
        quotient_map, collapse, section, tree_copy,
        all(collapse_rows[section_rows[value]] == value for value in section_rows),
        all(section_rows[collapse_rows[value]] == value for value in collapse_rows),
        fixture.certificate.fold.digest, True, True, True, "",
    ))


@dataclass(frozen=True, slots=True)
class _ExpTrace:
    term: exp_minus_log.EmlTerm
    owner: str | None
    left: "_ExpTrace | None"
    right: "_ExpTrace | None"


def _exp_leaf(term: exp_minus_log.EmlTerm) -> _ExpTrace:
    return _ExpTrace(term, None, None, None)


_EXP_ONE_TRACE = _exp_leaf(exp_minus_log.eml_one())


def _exp_node(owner: str, left: _ExpTrace, right: _ExpTrace) -> _ExpTrace:
    return _ExpTrace(exp_minus_log.eml(left.term, right.term), owner, left, right)


def _exp_x(owner: str, value: _ExpTrace) -> _ExpTrace:
    return _exp_node(owner, value, _EXP_ONE_TRACE)


def _exp_l(owner: str, value: _ExpTrace) -> _ExpTrace:
    return _exp_node(owner, _EXP_ONE_TRACE,
                     _exp_x(owner, _exp_node(owner, _EXP_ONE_TRACE, value)))


def _exp_s(owner: str, left: _ExpTrace, right: _ExpTrace) -> _ExpTrace:
    return _exp_node(owner, _exp_l(owner, left), _exp_x(owner, right))


def _exp_g(owner: str, value: _ExpTrace) -> _ExpTrace:
    return _exp_s(owner, _exp_x(owner, value), value)


def _exp_a(owner: str, left: _ExpTrace, right: _ExpTrace) -> _ExpTrace:
    return _exp_s(owner, _exp_x(owner, left), _exp_s(owner, _exp_g(owner, left), right))


def _trace_named_exp_minus_log(term: sj.ScalarTerm, path: tuple[int, ...] = ()) -> _ExpTrace:
    if term.kind is sj.ScalarKind.VARIABLE:
        assert term.name is not None
        return _exp_leaf(exp_minus_log.eml_variable(term.name))
    owner = {(): "exp", (0,): "add", (0, 0): "log"}.get(path)
    if owner is None:
        raise ValueError("named Exp-Minus-Log trace left the pilot source")
    children = tuple(_trace_named_exp_minus_log(child, path + (index,))
                     for index, child in enumerate(term.arguments))
    if term.kind is sj.ScalarKind.EXP:
        return _exp_x(owner, children[0])
    if term.kind is sj.ScalarKind.LOG:
        return _exp_l(owner, children[0])
    if term.kind is sj.ScalarKind.ADD:
        return _exp_a(owner, children[0], children[1])
    raise ValueError("named pilot uses only exp/add/log")


@dataclass(frozen=True, slots=True)
class _DirectTrace:
    term: direct.TypedTerm
    owner: str | None
    left: "_DirectTrace | None"
    right: "_DirectTrace | None"


def _direct_leaf(term: direct.TypedTerm) -> _DirectTrace:
    return _DirectTrace(term, None, None, None)


def _direct_node(
    owner: str, primitive: direct.PrimitiveId,
    left: _DirectTrace, right: _DirectTrace,
) -> _DirectTrace:
    return _DirectTrace(direct.term_apply(primitive, left.term, right.term), owner, left, right)


def _direct_zero(owner: str) -> _DirectTrace:
    one_left = _direct_leaf(sj._direct_one())
    one_right = _direct_leaf(sj._direct_one())
    return _direct_node(owner, direct.PrimitiveId.DIRECT_SUB, one_left, one_right)


def _trace_named_direct(term: sj.ScalarTerm, path: tuple[int, ...] = ()) -> _DirectTrace:
    if term.kind is sj.ScalarKind.VARIABLE:
        assert term.name is not None
        return _direct_leaf(direct.term_variable(
            direct.BasisId.DIRECT5, direct.SortId.REAL, term.name,
        ))
    owner = {(): "exp", (0,): "add", (0, 0): "log"}.get(path)
    if owner is None:
        raise ValueError("named direct-five trace left the pilot source")
    children = tuple(_trace_named_direct(child, path + (index,))
                     for index, child in enumerate(term.arguments))
    if term.kind is sj.ScalarKind.EXP:
        return _direct_node(owner, direct.PrimitiveId.DIRECT_EXP_ACC,
                            _direct_zero(owner), children[0])
    if term.kind is sj.ScalarKind.LOG:
        return _direct_node(owner, direct.PrimitiveId.DIRECT_LOG_ACC,
                            _direct_zero(owner), children[0])
    if term.kind is sj.ScalarKind.ADD:
        negative_right = _direct_node(
            owner, direct.PrimitiveId.DIRECT_SUB, _direct_zero(owner), children[1],
        )
        return _direct_node(owner, direct.PrimitiveId.DIRECT_SUB,
                            children[0], negative_right)
    raise ValueError("named pilot uses only exp/add/log")


def _path_id(prefix: str, path: tuple[int, ...]) -> str:
    return prefix + ("root" if not path else ".".join(map(str, path)))


def _exp_tree_carrier(trace: _ExpTrace) -> tuple[FiniteCarrier, dict[str, str]]:
    vertices: list[CarrierVertex] = []
    edges: list[CarrierEdge] = []
    owners: dict[str, str] = {}

    def visit(node: _ExpTrace, path: tuple[int, ...]) -> None:
        if node.owner is None:
            return
        identifier = _path_id("et/", path)
        vertices.append(_vertex(
            identifier, "Exp-Minus-Log", "semantic-operation", path, node.owner,
        ))
        owners[identifier] = node.owner
        assert node.left is not None and node.right is not None
        for index, child in enumerate((node.left, node.right)):
            if child.owner is not None:
                child_id = _path_id("et/", path + (index,))
                edges.append(_edge(
                    f"et-edge/{child_id}/{identifier}/in{index}", child_id,
                    identifier, consumer_port=f"in{index}",
                ))
                visit(child, path + (index,))

    visit(trace, ())
    return _carrier(
        "named-pilot/exp-minus-log-tree", "named-pilot",
        "rooted-Exp-Minus-Log-gate-tree", "work127-R2-occurrence/v1",
        "gate-only; 28 leaf occurrences excluded and reported as syntax cost",
        vertices, edges,
    ), owners


def _direct_tree_carrier(trace: _DirectTrace) -> tuple[FiniteCarrier, dict[str, str]]:
    vertices: list[CarrierVertex] = []
    edges: list[CarrierEdge] = []
    owners: dict[str, str] = {}

    def visit(node: _DirectTrace, path: tuple[int, ...]) -> None:
        if node.owner is None:
            return
        identifier = _path_id("d5/", path)
        assert node.term.primitive is not None
        vertices.append(_vertex(
            identifier, node.term.primitive.value, "semantic-operation", path,
            node.owner,
        ))
        owners[identifier] = node.owner
        assert node.left is not None and node.right is not None
        for index, child in enumerate((node.left, node.right)):
            if child.owner is not None:
                child_id = _path_id("d5/", path + (index,))
                edges.append(_edge(
                    f"d5-edge/{child_id}/{identifier}/in{index}", child_id,
                    identifier, consumer_port=f"in{index}",
                ))
                visit(child, path + (index,))

    visit(trace, ())
    return _carrier(
        "named-pilot/direct-five-tree", "named-pilot", "rooted-direct-five-gate-tree",
        "work128-direct5-occurrence/v1",
        "gate-only; eight leaf occurrences excluded and reported as syntax cost",
        vertices, edges,
    ), owners


def _source_carriers() -> tuple[FiniteCarrier, FiniteCarrier]:
    syntax = _carrier(
        "named-pilot/source-syntax", "named-pilot", "rooted-source-term-tree",
        "work132-safe-real-source/v1", "input/output interfaces excluded",
        (_vertex("x", "variable-read:x", "structural-wiring"),
         _vertex("log", "log", "semantic-operation", owner="log"),
         _vertex("y", "variable-read:y", "structural-wiring"),
         _vertex("add", "add", "semantic-operation", owner="add"),
         _vertex("exp", "exp", "semantic-operation", owner="exp")),
        (_edge("s-xlog", "x", "log"),
         _edge("s-logadd", "log", "add", consumer_port="in0"),
         _edge("s-yadd", "y", "add", consumer_port="in1"),
         _edge("s-addexp", "add", "exp")),
    )
    spine = _carrier(
        "named-pilot/source-operation-spine", "named-pilot",
        "source-operation-subcarrier", "work132-safe-real-source/v1",
        "semantic operations only; variables are boundary data",
        (_vertex("log", "log", "semantic-operation", owner="log"),
         _vertex("add", "add", "semantic-operation", owner="add"),
         _vertex("exp", "exp", "semantic-operation", owner="exp")),
        (_edge("sp-logadd", "log", "add", consumer_port="in0"),
         _edge("sp-addexp", "add", "exp")),
    )
    return syntax, spine


def _hash_exp_carrier(
    tree: FiniteCarrier, trace: _ExpTrace, tree_owners: Mapping[str, str],
) -> tuple[FiniteCarrier, MapMetric, dict[str, str]]:
    term_by_path: dict[tuple[int, ...], exp_minus_log.EmlNode] = {}

    def collect(node: _ExpTrace, path: tuple[int, ...]) -> None:
        if node.owner is None:
            return
        assert type(node.term) is exp_minus_log.EmlNode
        term_by_path[path] = node.term
        assert node.left is not None and node.right is not None
        collect(node.left, path + (0,))
        collect(node.right, path + (1,))

    collect(trace, ())
    digest_by_path = {path: exp_minus_log.eml_term_digest(term)
                      for path, term in term_by_path.items()}
    owners_by_digest: dict[str, set[str]] = defaultdict(set)
    for path, digest in digest_by_path.items():
        owners_by_digest[digest].add(tree_owners[_path_id("et/", path)])
    if any(len(owners) != 1 for owners in owners_by_digest.values()):
        raise AssertionError("hash quotient mixes compiler provenance")
    hash_owners = {digest: next(iter(owners))
                   for digest, owners in owners_by_digest.items()}
    vertices = tuple(_vertex(
        "eh/" + digest, "Exp-Minus-Log", "semantic-operation", (), owner,
    ) for digest, owner in sorted(hash_owners.items()))
    edge_specs: set[tuple[str, str, int]] = set()
    for path in term_by_path:
        parent = digest_by_path[path]
        for index in (0, 1):
            child_path = path + (index,)
            if child_path in digest_by_path:
                edge_specs.add((digest_by_path[child_path], parent, index))
    edges = tuple(_edge(
        f"eh-edge/{child}/{parent}/in{index}", "eh/" + child,
        "eh/" + parent, consumer_port=f"in{index}",
    ) for child, parent, index in sorted(edge_specs))
    carrier = _carrier(
        "named-pilot/exp-minus-log-hash-dag", "named-pilot",
        "structural-gate-hash-DAG", "work143-full-E-root-digest/v1",
        "E-rooted gates only; leaves deliberately excluded from hash node count",
        vertices, edges,
    )
    vertex_map = {
        _path_id("et/", path): "eh/" + digest
        for path, digest in digest_by_path.items()
    }
    edge_paths = {}
    for edge in tree.edges:
        producer_path = next(row.source_path for row in tree.vertices
                             if row.identifier == edge.producer)
        consumer_path = next(row.source_path for row in tree.vertices
                             if row.identifier == edge.consumer)
        child = digest_by_path[producer_path]
        parent = digest_by_path[consumer_path]
        index = int(edge.consumer_port[-1])
        edge_paths[edge.identifier] = (f"eh-edge/{child}/{parent}/in{index}",)
    quotient = _map_metric(
        "named-pilot/exp-minus-log-tree-hash", "exact-structural-hash-quotient",
        tree, carrier, vertex_map, edge_paths,
    )
    return carrier, quotient, {"eh/" + key: value for key, value in hash_owners.items()}


def _copy_exp_carrier(
    hashed: FiniteCarrier,
) -> tuple[FiniteCarrier, MapMetric, MapMetric]:
    consumers: dict[str, list[CarrierEdge]] = defaultdict(list)
    for edge in hashed.edges:
        consumers[edge.producer].append(edge)
    shared = {producer for producer, rows in consumers.items() if len(rows) > 1}
    vertices = list(hashed.vertices) + [
        _vertex("ec/" + producer[3:], "copy", "structural-wiring")
        for producer in sorted(shared)
    ]
    edges: list[CarrierEdge] = []
    hash_to_copy_paths: dict[str, tuple[str, ...]] = {}
    for edge in hashed.edges:
        if edge.producer not in shared:
            copied_id = "ec-edge/direct/" + edge.identifier[8:]
            edges.append(_edge(copied_id, edge.producer, edge.consumer,
                               consumer_port=edge.consumer_port))
            hash_to_copy_paths[edge.identifier] = (copied_id,)
    for producer in sorted(shared):
        copy = "ec/" + producer[3:]
        input_edge = "ec-edge/input/" + producer[3:]
        edges.append(_edge(input_edge, producer, copy))
        for ordinal, old in enumerate(sorted(consumers[producer], key=lambda row: row.identifier)):
            output_edge = f"ec-edge/output/{producer[3:]}/{ordinal}"
            edges.append(_edge(output_edge, copy, old.consumer,
                               producer_port=f"out{ordinal}",
                               consumer_port=old.consumer_port))
            hash_to_copy_paths[old.identifier] = (input_edge, output_edge)
    carrier = _carrier(
        "named-pilot/exp-minus-log-copy-dag", "named-pilot",
        "explicit-binary-copy-DAG", "work143-computed-gate-copy/v1",
        "only shared computed E-gate outputs receive unit-cost copy nodes",
        vertices, edges,
    )
    section = _map_metric(
        "named-pilot/hash-to-copy", "edge-subdivision-copy-section",
        hashed, carrier, {row.identifier: row.identifier for row in hashed.vertices},
        hash_to_copy_paths,
    )
    collapse_vertices = {row.identifier: row.identifier for row in hashed.vertices}
    collapse_vertices.update({"ec/" + producer[3:]: producer for producer in shared})
    collapse_edges: dict[str, tuple[str, ...]] = {}
    for edge in carrier.edges:
        if edge.identifier.startswith("ec-edge/direct/"):
            collapse_edges[edge.identifier] = ("eh-edge/" + edge.identifier[15:],)
        elif edge.identifier.startswith("ec-edge/input/"):
            collapse_edges[edge.identifier] = ()
        else:
            producer_digest, ordinal_text = edge.identifier[15:].rsplit("/", 1)
            old = sorted(consumers["eh/" + producer_digest], key=lambda row: row.identifier)[int(ordinal_text)]
            collapse_edges[edge.identifier] = (old.identifier,)
    collapse = _map_metric(
        "named-pilot/copy-to-hash", "copy-node-collapse", carrier, hashed,
        collapse_vertices, collapse_edges,
    )
    return carrier, collapse, section


def _provenance_map(
    identifier: str, source: FiniteCarrier, target: FiniteCarrier,
    owners: Mapping[str, str], kind: str,
) -> MapMetric:
    vertex_map = dict(owners)
    target_edge = {("log", "add"): "sp-logadd", ("add", "exp"): "sp-addexp"}
    paths = {}
    for edge in source.edges:
        producer = vertex_map[edge.producer]
        consumer = vertex_map[edge.consumer]
        paths[edge.identifier] = () if producer == consumer else (target_edge[(producer, consumer)],)
    return _map_metric(identifier, kind, source, target, vertex_map, paths)


def _build_named_pilot() -> NamedPilotFamily:
    source_term = sj.build_named_pilot()
    source_syntax, source_spine = _source_carriers()
    exp_trace = _trace_named_exp_minus_log(source_term)
    direct_trace = _trace_named_direct(source_term)
    if not exp_minus_log.eml_syntactically_equal(exp_trace.term, sj.compile_eml(source_term)):
        raise AssertionError("instrumented Exp-Minus-Log compiler drift")
    if direct_trace.term != sj.compile_direct5(source_term):
        raise AssertionError("instrumented direct-five compiler drift")
    exp_tree, exp_tree_owners = _exp_tree_carrier(exp_trace)
    direct_tree, direct_owners = _direct_tree_carrier(direct_trace)
    exp_hash, hash_quotient, hash_owners = _hash_exp_carrier(
        exp_tree, exp_trace, exp_tree_owners,
    )
    exp_copy, copy_collapse, copy_section = _copy_exp_carrier(exp_hash)
    tree_copy = _compose_map(
        "named-pilot/tree-to-copy", "hash-quotient-then-copy-section",
        exp_tree, exp_hash, exp_copy, hash_quotient, copy_section,
    )
    tree_provenance = _provenance_map(
        "named-pilot/exp-tree-provenance", exp_tree, source_spine,
        exp_tree_owners, "instrumented-compiler-provenance",
    )
    hash_provenance = _provenance_map(
        "named-pilot/exp-hash-provenance", exp_hash, source_spine,
        hash_owners, "provenance-descended-through-hash-quotient",
    )
    copy_provenance = _compose_map(
        "named-pilot/exp-copy-provenance", "copy-collapse-then-provenance",
        exp_copy, exp_hash, source_spine, copy_collapse, hash_provenance,
    )
    direct_provenance = _provenance_map(
        "named-pilot/direct-five-provenance", direct_tree, source_spine,
        direct_owners, "instrumented-compiler-provenance",
    )
    square = sj.build_jet_square()
    upstream_cospan = sj.build_cospan_certificate()
    branch = sj.build_branch_control()
    guard = tuple(
        row.expression + (">0" if row.relation is sj.GuardRelation.POSITIVE else "!=0")
        for row in square.source_domain
    )
    cospan = of._seal(SemanticCospan(
        square.source_term, square.chart, square.source_value,
        square.source_tangent, square.eml_value, square.eml_tangent,
        square.direct5_value, square.direct5_tangent, guard, guard, guard,
        upstream_cospan.value_domain_jvp_agree, True, True, None, None, None,
        branch.safe_real_crossing_admitted, branch.global_log_claimed, "",
    ))
    summaries = (
        of._seal(RefinementSummary(source_spine.identifier, 3, 5, 3, True, False, "")),
        of._seal(RefinementSummary(exp_tree.identifier, 27, 55, 15, True, False, "")),
        of._seal(RefinementSummary(exp_hash.identifier, 16, None, 15, True, False, "")),
        of._seal(RefinementSummary(exp_copy.identifier, 18, None, 17, True, False, "")),
        of._seal(RefinementSummary(direct_tree.identifier, 7, 15, 4, True, False, "")),
    )
    macro = of._seal(MacroSpan(
        "named-pilot/opaque-macro-span", 1, ("x", "y", "result"),
        summaries, "relation-valued-lazy-refinement-span", None, None, True, "",
    ))
    return of._seal(NamedPilotFamily(
        "exp(log(x)+y)", source_syntax, source_spine, exp_tree, exp_hash,
        exp_copy, direct_tree, hash_quotient, copy_collapse, copy_section,
        tree_copy, tree_provenance, hash_provenance, copy_provenance,
        direct_provenance, True, "exact E-root digest; ordered ports; safe-real context/v1",
        2, True, macro, cospan, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work143RepresentationDistortionReport:
    return of._seal(Work143RepresentationDistortionReport(
        WORK143_IDENTIFIER, SOURCE_PINS, _build_shared_square(),
        _build_named_pilot(), of._seal(CellPolicy(
            1, 0, 0, True, True, True, "",
        )),
        (
            "the literal shared-square fold and the named analytic compiler pilot are distinct fixtures",
            "all displayed unit graph metrics, map stretches, additive decreases, identified-pair counts, fibers, and edge-image censuses are exact in the finite carriers",
            "instrumented compiler provenance gives target-to-source coarsenings and descends through the named structural E-root hash quotient",
            "the named source, Exp-Minus-Log, and direct-five values, maximal safe-real domain, and universal directional JVP agree",
        ),
        (
            "no Exp-Minus-Log-to-direct-five syntax, representation, or geometric arrow",
            "no point-map Lipschitz constant or inverse-dependent distortion for macro refinement",
            "no full-leaf hash DAG: the Work127 hash policy counts E-rooted gates and excludes leaves",
            "no merge by opcode, sampled value, or denotation without ordered ports, domain, branch, and provenance evidence",
            "copy is structural wiring, not multiplication, and unit copy weight is presentation-relative",
            "no square, cube, higher-coherence, global complex-log, branch-crossing, or geodesic-lifting theorem",
            "semantic/domain/JVP commutation is not a carrier-map or cell-preservation theorem",
        ),
        12, "",
    ))


def build_work143_representation_distortion_report() -> Work143RepresentationDistortionReport:
    report = _assemble()
    if not verify_work143_representation_distortion_report(report, replay_sources=False):
        raise AssertionError("invalid Work143 representation-distortion report")
    return report


def verify_work143_representation_distortion_report(
    report: object, *, replay_sources: bool = False,
) -> bool:
    def check() -> bool:
        if not (
            type(report) is Work143RepresentationDistortionReport
            and _sealed_tree(report) and report == _assemble()
            and report.identifier == WORK143_IDENTIFIER
            and report.source_pins == SOURCE_PINS
            and (not replay_sources or _pins_valid())
            and (not EXPECTED_REPORT_DIGEST or report.digest == EXPECTED_REPORT_DIGEST)
            and report.focused_attack_count == 12
            and report.cell_policy.maximum_native_dimension == 1
            and report.cell_policy.square_count == report.cell_policy.cube_count == 0
        ):
            return False
        shared = report.shared_square
        named = report.named_pilot
        q = shared.tree_to_quotient
        return (
            shared.expression == "(log(x)+y)^2" and named.expression == "exp(log(x)+y)"
            and shared.fixtures_not_named_pilot and shared.existing_fold_map_literal
            and (shared.tree.vertex_count, shared.tree.edge_token_count, shared.tree.diameter)
                == (9, 8, 6)
            and (shared.quotient.vertex_count, shared.quotient.edge_token_count,
                 shared.quotient.simple_edge_count, shared.quotient.diameter) == (5, 5, 4, 3)
            and (shared.explicit_copy_dag.vertex_count,
                 shared.explicit_copy_dag.edge_token_count,
                 shared.explicit_copy_dag.simple_edge_count,
                 shared.explicit_copy_dag.diameter) == (6, 6, 5, 4)
            and (q.lipschitz_numerator, q.lipschitz_denominator,
                 q.maximum_additive_distance_decrease,
                 q.identified_unordered_pair_count, q.maximum_fiber_diameter) == (1, 1, 6, 4, 6)
            and (shared.copy_collapse.maximum_additive_distance_decrease,
                 shared.copy_collapse.identified_unordered_pair_count,
                 shared.copy_collapse.maximum_fiber_diameter) == (1, 1, 1)
            and shared.copy_section.lipschitz_numerator == 2
            and shared.collapse_after_section_is_identity
            and not shared.section_after_collapse_is_identity
            and (named.source_syntax.vertex_count, named.source_syntax.diameter) == (5, 3)
            and (named.source_operation_spine.vertex_count,
                 named.source_operation_spine.diameter) == (3, 2)
            and (named.exp_minus_log_tree.vertex_count,
                 named.exp_minus_log_tree.edge_token_count,
                 named.exp_minus_log_tree.diameter,
                 named.exp_minus_log_tree.critical_path_vertices) == (27, 26, 20, 15)
            and (named.exp_minus_log_hash_dag.vertex_count,
                 named.exp_minus_log_hash_dag.edge_token_count,
                 named.exp_minus_log_hash_dag.diameter,
                 named.exp_minus_log_hash_dag.critical_path_vertices) == (16, 17, 9, 15)
            and (named.exp_minus_log_copy_dag.vertex_count,
                 named.exp_minus_log_copy_dag.edge_token_count,
                 named.exp_minus_log_copy_dag.diameter,
                 named.exp_minus_log_copy_dag.critical_path_vertices) == (18, 19, 10, 17)
            and (named.direct_five_tree.vertex_count,
                 named.direct_five_tree.edge_token_count,
                 named.direct_five_tree.diameter,
                 named.direct_five_tree.critical_path_vertices) == (7, 6, 4, 4)
            and (named.exp_minus_log_hash_quotient.maximum_additive_distance_decrease,
                 named.exp_minus_log_hash_quotient.identified_unordered_pair_count,
                 named.exp_minus_log_hash_quotient.maximum_fiber_diameter) == (20, 15, 20)
            and (named.exp_minus_log_copy_collapse.maximum_additive_distance_decrease,
                 named.exp_minus_log_copy_collapse.identified_unordered_pair_count,
                 named.exp_minus_log_copy_collapse.maximum_fiber_diameter) == (2, 2, 1)
            and named.exp_minus_log_copy_section.lipschitz_numerator == 2
            and (named.exp_minus_log_tree_provenance.maximum_additive_distance_decrease,
                 named.exp_minus_log_tree_provenance.identified_unordered_pair_count) == (20, 172)
            and (named.exp_minus_log_hash_provenance.maximum_additive_distance_decrease,
                 named.exp_minus_log_hash_provenance.identified_unordered_pair_count) == (8, 69)
            and (named.direct_five_tree_provenance.maximum_additive_distance_decrease,
                 named.direct_five_tree_provenance.identified_unordered_pair_count,
                 named.direct_five_tree_provenance.maximum_fiber_diameter) == (3, 5, 2)
            and named.hash_classes_provenance_homogeneous
            and named.copied_computed_gate_outputs == 2
            and named.macro_span.point_map is None
            and named.macro_span.lipschitz_constant is None
            and named.semantic_cospan.value_domain_jvp_agree
            and named.semantic_cospan.source_domain == ("x>0",)
            and named.semantic_cospan.exp_minus_log_to_direct_five_syntax_arrow is None
            and named.semantic_cospan.exp_minus_log_to_direct_five_representation_arrow is None
            and named.semantic_cospan.geometric_carrier_from_semantic_square is None
            and not named.semantic_cospan.safe_real_branch_crossing_admitted
            and not named.semantic_cospan.global_complex_log_claimed
        )
    return _fails_closed(check)


def _reject(report: Work143RepresentationDistortionReport, **changes: object) -> bool:
    return not verify_work143_representation_distortion_report(
        of._seal(replace(report, **changes, digest="")), replay_sources=False,
    )


def focused_attacks(
    report: Work143RepresentationDistortionReport,
) -> tuple[tuple[str, bool], ...]:
    shared = report.shared_square
    named = report.named_pilot
    bad_q = of._seal(replace(shared.tree_to_quotient,
                             maximum_additive_distance_decrease=4, digest=""))
    bad_shared = of._seal(replace(shared, tree_to_quotient=bad_q, digest=""))
    bad_hash = of._seal(replace(named.exp_minus_log_hash_quotient,
                                identified_unordered_pair_count=20, digest=""))
    bad_named_hash = of._seal(replace(named, exp_minus_log_hash_quotient=bad_hash, digest=""))
    bad_cospan = of._seal(replace(
        named.semantic_cospan,
        exp_minus_log_to_direct_five_representation_arrow="invented", digest="",
    ))
    bad_named_arrow = of._seal(replace(named, semantic_cospan=bad_cospan, digest=""))
    bad_macro = of._seal(replace(named.macro_span, point_map="invented", digest=""))
    bad_named_macro = of._seal(replace(named, macro_span=bad_macro, digest=""))
    bad_cell = of._seal(replace(report.cell_policy, square_count=1, digest=""))
    attacks = (
        ("forged identifier", {"identifier": "forged"}),
        ("dropped direct source pin", {"source_pins": report.source_pins[:-1]}),
        ("additive collapse confused with collapsed-pair count", {"shared_square": bad_shared}),
        ("hash quotient collapsed-pair forgery", {"named_pilot": bad_named_hash}),
        ("invented target-to-target arrow", {"named_pilot": bad_named_arrow}),
        ("macro span promoted to point map", {"named_pilot": bad_named_macro}),
        ("invented native square", {"cell_policy": bad_cell}),
        ("shared and named fixtures conflated", {"shared_square": of._seal(replace(shared, fixtures_not_named_pilot=False, digest=""))}),
        ("copy retyped as semantic operation", {"cell_policy": of._seal(replace(report.cell_policy, semantic_operations_and_copy_separate=False, digest=""))}),
        ("provenance homogeneity erased", {"named_pilot": of._seal(replace(named, hash_classes_provenance_homogeneous=False, digest=""))}),
        ("branch crossing invented", {"named_pilot": of._seal(replace(named, semantic_cospan=of._seal(replace(named.semantic_cospan, safe_real_branch_crossing_admitted=True, digest="")), digest=""))}),
        ("nonclaims removed", {"retained_nonclaims": ()}),
    )
    return tuple((label, _reject(report, **change)) for label, change in attacks)


def self_check(*, replay_sources: bool = True) -> Work143RepresentationDistortionReport:
    report = build_work143_representation_distortion_report()
    if not verify_work143_representation_distortion_report(report, replay_sources=replay_sources):
        raise AssertionError("Work143 representation-distortion self-check failed")
    attacks = focused_attacks(report)
    if len(attacks) != report.focused_attack_count or not all(ok for _label, ok in attacks):
        raise AssertionError("Work143 focused mutation attack was accepted")
    return report
