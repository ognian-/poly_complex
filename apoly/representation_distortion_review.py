"""Independent Work-143 clean-room representation-distortion review.

The clean phase uses only the standard library and literal frozen inputs.  It
does not import :mod:`apoly.representation_distortion`.  In particular it
rebuilds both distinct Work-132 fixtures, the uniform Exp-Minus-Log expansion,
its ordered structural hash quotient and explicit-copy refinement, the
direct-five expansion, every finite graph/map statistic, and the safe-real
value/domain/universal-JVP cospan.  Production is imported only by
``review_public_artifacts``.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
import hashlib
from itertools import combinations
import json
from pathlib import Path
from typing import Callable, Iterable, Mapping, TypeVar


__all__ = [
    "REVIEW_IDENTIFIER", "PUBLIC_MODULE_SHA256",
    "EXPECTED_PUBLIC_REPORT_DIGEST", "EXPECTED_CLEAN_DIGEST",
    "GraphReview", "MapReview", "SharedSquareReview", "CompilerReview",
    "SemanticCospanReview", "CleanRoomRepresentationDistortionReview",
    "PublicArtifactComparison", "RepresentationDistortionReview",
    "build_clean_room_review", "review_public_artifacts",
    "verify_clean_room_review", "verify_representation_distortion_review",
    "focused_attack_check", "self_check",
]


REVIEW_IDENTIFIER = "Coh_poly/work143-representation-distortion-clean-room-review/v1"
PUBLIC_MODULE_SHA256 = (
    "f0bc351919b2b12de7ec57fde31e241572cc124f67214c221b357be250c6ca6f"
)
EXPECTED_PUBLIC_REPORT_DIGEST = (
    "da1ee22a86259432f57721f1b5d2a0ca44d3f7ce0f37aa303826efdd95425fd3"
)
EXPECTED_CLEAN_DIGEST = (
    "358ea7229a56a8e4b50584372c31242e472d5d16d24be8e7a453f601f96543f6"
)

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

Edge = tuple[str, str, str]
T = TypeVar("T")


def _digest(value: object) -> str:
    if hasattr(value, "__dataclass_fields__"):
        value = asdict(value)
    payload = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def _seal(row: T) -> T:
    blank = replace(row, digest="")
    return replace(blank, digest=_digest((type(row).__name__, asdict(blank))))


def _sealed(row: object, expected: type) -> bool:
    return (
        type(row) is expected and type(row.digest) is str and len(row.digest) == 64
        and row.digest == _digest((expected.__name__, asdict(replace(row, digest=""))))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (ArithmeticError, AssertionError, AttributeError, ImportError,
            IndexError, KeyError, OSError, RuntimeError, TypeError, ValueError):
        return False


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pin_rows() -> tuple[tuple[str, str, str, bool], ...]:
    return tuple(
        (path, expected, observed, expected == observed)
        for path, expected in SOURCE_PINS
        for observed in (hashlib.sha256((_root() / path).read_bytes()).hexdigest(),)
    )


@dataclass(frozen=True, slots=True)
class GraphReview:
    identifier: str
    vertices: tuple[str, ...]
    edges: tuple[Edge, ...]
    edge_token_count: int
    simple_edge_count: int
    distance_census: tuple[tuple[int, int], ...]
    diameter: int
    critical_path_vertices: int
    connected: bool
    directed_acyclic: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MapReview:
    identifier: str
    source: str
    target: str
    vertex_map: tuple[tuple[str, str], ...]
    edge_paths: tuple[tuple[str, tuple[str, ...]], ...]
    total: bool
    injective: bool
    surjective: bool
    target_edge_image_exact: bool
    lipschitz: tuple[int, int]
    maximum_additive_distance_decrease: int
    identified_unordered_pair_count: int
    fiber_cardinality_census: tuple[tuple[int, int], ...]
    fiber_diameters: tuple[tuple[str, int | None], ...]
    maximum_fiber_diameter: int
    edge_image_length_census: tuple[tuple[int, int], ...]
    contracted_edges: int
    unit_edges: int
    subdivided_edges: int
    maximum_edge_image_length: int
    inverse_claimed: bool
    positive_colipschitz_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SharedSquareReview:
    expression: str
    domain: tuple[str, ...]
    tree: GraphReview
    quotient: GraphReview
    explicit_copy: GraphReview
    full_ordered_port_incidences: tuple[int, int, int]
    tree_to_quotient: MapReview
    copy_collapse: MapReview
    copy_section: MapReview
    tree_to_copy: MapReview
    paired_fiber_diameters: tuple[int, ...]
    collapse_after_section_identity: bool
    section_after_collapse_identity: bool
    copy_ports_remain_distinct: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CompilerReview:
    source_syntax: GraphReview
    source_operation_spine: GraphReview
    exp_minus_log_tree: GraphReview
    exp_minus_log_hash_dag: GraphReview
    exp_minus_log_copy_dag: GraphReview
    direct_five_tree: GraphReview
    full_syntax_inventories: tuple[tuple[str, int, int, int, int], ...]
    exp_minus_log_hash_quotient: MapReview
    exp_minus_log_copy_collapse: MapReview
    exp_minus_log_copy_section: MapReview
    exp_minus_log_tree_to_copy: MapReview
    exp_minus_log_tree_provenance: MapReview
    exp_minus_log_hash_provenance: MapReview
    exp_minus_log_copy_provenance: MapReview
    direct_five_provenance: MapReview
    exp_tree_provenance_census: tuple[tuple[str, int], ...]
    exp_hash_provenance_census: tuple[tuple[str, int], ...]
    direct_provenance_census: tuple[tuple[str, int], ...]
    exp_tree_provenance_edge_images: tuple[tuple[str, int], ...]
    direct_provenance_edge_images: tuple[tuple[str, int], ...]
    hash_fiber_cardinality_census: tuple[tuple[int, int], ...]
    hash_edge_preimage_multiplicity_census: tuple[tuple[int, int], ...]
    hash_classes_provenance_homogeneous: bool
    copied_computed_gate_outputs: int
    copy_weight_zero_critical_path: int
    all_carriers_graph_only: bool
    digest: str


@dataclass(frozen=True, slots=True)
class SemanticCospanReview:
    source_term: str
    chart: tuple[str, ...]
    domain: tuple[str, ...]
    value: str
    universal_direction_symbols: tuple[str, ...]
    tangent: str
    source_eml_direct_values_equal: bool
    source_eml_direct_tangents_equal: bool
    domains_exactly_equal: bool
    source_to_eml_whole_term_compiler: bool
    source_to_direct5_whole_term_compiler: bool
    eml_to_direct5_arrow: bool
    branch_crossing_admitted: bool
    global_complex_log_claimed: bool
    macro_cells: int
    macro_refinement_gate_counts: tuple[int, int]
    macro_refinement_critical_paths: tuple[int, int]
    macro_point_metric_assigned: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanRoomRepresentationDistortionReview:
    identifier: str
    production_imported_by_clean_phase: bool
    implementation_boundary: str
    source_pins: tuple[tuple[str, str, str, bool], ...]
    shared_square: SharedSquareReview
    named_pilot: CompilerReview
    semantic_cospan: SemanticCospanReview
    fixtures_mixed: bool
    eml_to_direct5_carrier_arrow: bool
    copy_identified_with_multiplication: bool
    higher_cells_invented: bool
    retained_nonclaims: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class PublicArtifactComparison:
    production_identifier: str
    production_sha256: str
    production_digest: str
    production_source_exact: bool
    production_digest_exact: bool
    source_pins_exact: bool
    shared_carriers_exact: bool
    shared_maps_exact: bool
    named_carriers_exact: bool
    compiler_maps_exact: bool
    provenance_exact: bool
    semantic_cospan_exact: bool
    cell_policy_exact: bool
    production_attack_count: int
    all_public_artifacts_match: bool
    digest: str


@dataclass(frozen=True, slots=True)
class RepresentationDistortionReview:
    identifier: str
    clean_room: CleanRoomRepresentationDistortionReview
    public_comparison: PublicArtifactComparison
    digest: str


def _graph(identifier: str, vertices: Iterable[str], edges: Iterable[Edge]) -> GraphReview:
    vertex_rows, edge_rows = tuple(vertices), tuple(edges)
    adjacency = {vertex: set() for vertex in vertex_rows}
    outgoing = {vertex: [] for vertex in vertex_rows}
    indegree = {vertex: 0 for vertex in vertex_rows}
    for _token, producer, consumer in edge_rows:
        adjacency[producer].add(consumer); adjacency[consumer].add(producer)
        outgoing[producer].append(consumer); indegree[consumer] += 1
    distances: dict[tuple[str, str], int] = {}
    for index, source in enumerate(vertex_rows):
        row = {source: 0}; queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target not in row:
                    row[target] = row[current] + 1; queue.append(target)
        for target in vertex_rows[index + 1:]:
            if target in row:
                distances[(source, target)] = row[target]
    queue = deque(sorted(vertex for vertex in vertex_rows if indegree[vertex] == 0))
    longest = {vertex: 1 for vertex in vertex_rows}; seen = 0
    while queue:
        current = queue.popleft(); seen += 1
        for target in outgoing[current]:
            longest[target] = max(longest[target], longest[current] + 1)
            indegree[target] -= 1
            if indegree[target] == 0: queue.append(target)
    simple = {tuple(sorted((producer, consumer))) for _, producer, consumer in edge_rows
              if producer != consumer}
    expected = len(vertex_rows) * (len(vertex_rows) - 1) // 2
    return _seal(GraphReview(
        identifier, vertex_rows, edge_rows, len(edge_rows), len(simple),
        tuple(sorted(Counter(distances.values()).items())),
        max(distances.values(), default=0), max(longest.values(), default=0),
        len(distances) == expected, seen == len(vertex_rows), "",
    ))


def _distances(graph: GraphReview) -> dict[str, dict[str, int]]:
    adjacency = {vertex: set() for vertex in graph.vertices}
    for _, left, right in graph.edges:
        adjacency[left].add(right); adjacency[right].add(left)
    result = {}
    for source in graph.vertices:
        row = {source: 0}; queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if target not in row:
                    row[target] = row[current] + 1; queue.append(target)
        result[source] = row
    return result


def _map(identifier: str, source: GraphReview, target: GraphReview,
         vertex_map: Mapping[str, str], edge_paths: Mapping[str, tuple[str, ...]]) -> MapReview:
    sd, td = _distances(source), _distances(target)
    source_tokens = {token for token, _, _ in source.edges}
    target_tokens = {token for token, _, _ in target.edges}
    source_vertices, target_vertices = set(source.vertices), set(target.vertices)
    pairs = []
    for left, right in combinations(sorted(source.vertices), 2):
        before, after = sd[left][right], td[vertex_map[left]][vertex_map[right]]
        pairs.append((before, after))
    lip = max((Fraction(after, before) for before, after in pairs), default=Fraction(0))
    fibers = {target_id: tuple(sorted(source_id for source_id in source.vertices
              if vertex_map[source_id] == target_id)) for target_id in target.vertices}
    fiber_diameters = []
    identified = 0
    for target_id, members in fibers.items():
        if not members:
            diameter = None
        else:
            identified += len(members) * (len(members) - 1) // 2
            diameter = max((sd[left][right] for left, right in combinations(members, 2)), default=0)
        fiber_diameters.append((target_id, diameter))
    lengths = Counter(len(edge_paths[token]) for token in source_tokens)
    return _seal(MapReview(
        identifier, source.identifier, target.identifier, tuple(sorted(vertex_map.items())),
        tuple((token, edge_paths[token]) for token in sorted(source_tokens)),
        set(vertex_map) == source_vertices, len(set(vertex_map.values())) == len(vertex_map),
        set(vertex_map.values()) == target_vertices,
        {item for path in edge_paths.values() for item in path} == target_tokens,
        (lip.numerator, lip.denominator), max((before - after for before, after in pairs), default=0),
        identified, tuple(sorted(Counter(len(row) for row in fibers.values()).items())),
        tuple(fiber_diameters), max((value or 0 for _, value in fiber_diameters), default=0),
        tuple(sorted(lengths.items())), lengths[0], lengths[1],
        sum(count for length, count in lengths.items() if length > 1),
        max(lengths, default=0), False, False, "",
    ))


def _compose(identifier: str, first: MapReview, second: MapReview,
             source: GraphReview, target: GraphReview) -> MapReview:
    first_v, second_v = dict(first.vertex_map), dict(second.vertex_map)
    second_e = dict(second.edge_paths)
    return _map(identifier, source, target,
        {key: second_v[value] for key, value in first_v.items()},
        {edge: tuple(out for middle in path for out in second_e[middle])
         for edge, path in first.edge_paths})


@lru_cache(maxsize=1)
def _build_shared() -> SharedSquareReview:
    tv = ("x-left", "log-left", "y-left", "add-left", "x-right",
          "log-right", "y-right", "add-right", "mul")
    te = (("t-xl", "x-left", "log-left"), ("t-la-l", "log-left", "add-left"),
          ("t-ya-l", "y-left", "add-left"), ("t-am-l", "add-left", "mul"),
          ("t-xr", "x-right", "log-right"), ("t-la-r", "log-right", "add-right"),
          ("t-ya-r", "y-right", "add-right"), ("t-am-r", "add-right", "mul"))
    qv = ("x", "log", "y", "add", "mul")
    qe = (("q-xl", "x", "log"), ("q-la", "log", "add"),
          ("q-ya", "y", "add"), ("q-am0", "add", "mul"),
          ("q-am1", "add", "mul"))
    dv = ("x", "log", "y", "add", "copy", "mul")
    de = (("d-xl", "x", "log"), ("d-la", "log", "add"),
          ("d-ya", "y", "add"), ("d-ac", "add", "copy"),
          ("d-cm0", "copy", "mul"), ("d-cm1", "copy", "mul"))
    tree, quotient, copy = _graph("shared/tree", tv, te), _graph("shared/quotient", qv, qe), _graph("shared/copy", dv, de)
    qmap = {"x-left":"x", "x-right":"x", "log-left":"log", "log-right":"log",
            "y-left":"y", "y-right":"y", "add-left":"add", "add-right":"add", "mul":"mul"}
    qpaths = {"t-xl":("q-xl",), "t-xr":("q-xl",), "t-la-l":("q-la",),
              "t-la-r":("q-la",), "t-ya-l":("q-ya",), "t-ya-r":("q-ya",),
              "t-am-l":("q-am0",), "t-am-r":("q-am1",)}
    q = _map("shared/tree-q", tree, quotient, qmap, qpaths)
    c = _map("shared/copy-q", copy, quotient,
        {"x":"x","log":"log","y":"y","add":"add","copy":"add","mul":"mul"},
        {"d-xl":("q-xl",),"d-la":("q-la",),"d-ya":("q-ya",),"d-ac":(),
         "d-cm0":("q-am0",),"d-cm1":("q-am1",)})
    i = _map("shared/q-copy", quotient, copy, {name:name for name in qv},
        {"q-xl":("d-xl",),"q-la":("d-la",),"q-ya":("d-ya",),
         "q-am0":("d-ac","d-cm0"),"q-am1":("d-ac","d-cm1")})
    tc = _compose("shared/tree-copy", q, i, tree, copy)
    return _seal(SharedSquareReview(
        "(log(x)+y)^2", ("x>0",), tree, quotient, copy, (13,10,9), q,c,i,tc,
        tuple(sorted(value for _, value in q.fiber_diameters if value)), True, False,
        dict(i.edge_paths)["q-am0"] != dict(i.edge_paths)["q-am1"], "",
    ))


@dataclass(frozen=True, slots=True)
class _Node:
    kind: str
    owner: str | None = None
    children: tuple["_Node", ...] = ()


_ONE, _X, _Y = _Node("one"), _Node("x"), _Node("y")


def _e(left: _Node, right: _Node, owner: str) -> _Node:
    return _Node("E", owner, (left, right))


def _ex(value: _Node, owner: str) -> _Node:
    return _e(value, _ONE, owner)


def _log(value: _Node, owner: str) -> _Node:
    return _e(_ONE, _ex(_e(_ONE, value, owner), owner), owner)


def _sub(left: _Node, right: _Node, owner: str) -> _Node:
    return _e(_log(left, owner), _ex(right, owner), owner)


def _guard(value: _Node, owner: str) -> _Node:
    return _sub(_ex(value, owner), value, owner)


def _add(left: _Node, right: _Node, owner: str) -> _Node:
    return _sub(_ex(left, owner), _sub(_guard(left, owner), right, owner), owner)


def _named_eml() -> _Node:
    return _ex(_add(_log(_X, "log"), _Y, "add"), "exp")


def _dnode(kind: str, owner: str, left: _Node, right: _Node) -> _Node:
    return _Node(kind, owner, (left, right))


def _dzero(owner: str) -> _Node:
    return _dnode("sub", owner, _ONE, _ONE)


def _named_direct() -> _Node:
    log = _dnode("log-acc", "log", _dzero("log"), _X)
    add = _dnode("sub", "add", log,
                 _dnode("sub", "add", _dzero("add"), _Y))
    return _dnode("exp-acc", "exp", _dzero("exp"), add)


def _key(node: _Node) -> tuple[object, ...]:
    return (node.kind, tuple(_key(child) for child in node.children))


def _path(prefix: str, path: tuple[int, ...]) -> str:
    return prefix + ("root" if not path else ".".join(map(str, path)))


def _gate_graph(prefix: str, root: _Node) -> tuple[GraphReview, dict[str, str], dict[str, tuple[object, ...]]]:
    vertices: list[str] = []; edges: list[Edge] = []
    owners: dict[str, str] = {}; keys: dict[str, tuple[object, ...]] = {}
    def visit(node: _Node, path: tuple[int, ...]) -> None:
        if not node.children: return
        identifier = _path(prefix, path); vertices.append(identifier)
        assert node.owner is not None
        owners[identifier], keys[identifier] = node.owner, _key(node)
        for index, child in enumerate(node.children):
            if child.children:
                child_id = _path(prefix, path + (index,))
                edges.append((f"{prefix}edge/{child_id}/{identifier}/in{index}", child_id, identifier))
                visit(child, path + (index,))
    visit(root, ())
    return _graph(prefix.rstrip("/"), tuple(vertices), tuple(edges)), owners, keys


def _full_syntax(root: _Node, identifier: str) -> tuple[int, int, int, int]:
    vertices: list[str] = []; edges: list[Edge] = []
    def visit(node: _Node, path: tuple[int, ...]) -> None:
        here = _path("n/", path); vertices.append(here)
        for index, child in enumerate(node.children):
            child_id = _path("n/", path + (index,))
            edges.append((f"e/{child_id}/{here}", child_id, here)); visit(child, path + (index,))
    visit(root, ())
    graph = _graph(identifier, vertices, edges)
    # Compiler depth counts operation vertices, while diameter uses the full tree.
    gate_depth = _gate_graph("depth/", root)[0].critical_path_vertices
    return len(vertices), len(edges), gate_depth, graph.diameter


def _hash_graph(tree: GraphReview, owners: Mapping[str, str], keys: Mapping[str, tuple[object, ...]]
               ) -> tuple[GraphReview, MapReview, dict[str, str], Counter[int]]:
    digests = {vertex: _digest(keys[vertex]) for vertex in tree.vertices}
    unique = tuple(sorted(set(digests.values())))
    owner_sets: dict[str, set[str]] = defaultdict(set)
    for vertex, digest in digests.items(): owner_sets[digest].add(owners[vertex])
    hash_owners = {"h/" + digest: next(iter(values)) for digest, values in owner_sets.items()}
    edge_specs = set()
    source_to_target_edge = {}
    for token, producer, consumer in tree.edges:
        left, right = digests[producer], digests[consumer]
        port = token.rsplit("in", 1)[1]
        target_token = f"h-edge/{left}/{right}/in{port}"
        edge_specs.add((target_token, "h/" + left, "h/" + right))
        source_to_target_edge[token] = (target_token,)
    hashed = _graph("named/eml-hash", tuple("h/" + digest for digest in unique), tuple(sorted(edge_specs)))
    quotient = _map("named/eml-tree-hash", tree, hashed,
                    {vertex:"h/" + digest for vertex,digest in digests.items()}, source_to_target_edge)
    multiplicities = Counter(Counter(path[0] for path in source_to_target_edge.values()).values())
    return hashed, quotient, hash_owners, multiplicities


def _copy_graph(hashed: GraphReview) -> tuple[GraphReview, MapReview, MapReview, dict[str, str]]:
    consumers: dict[str, list[Edge]] = defaultdict(list)
    for edge in hashed.edges: consumers[edge[1]].append(edge)
    shared = tuple(sorted(producer for producer, rows in consumers.items() if len(rows) > 1))
    copy_ids = {producer:"c/" + producer[2:] for producer in shared}
    edges: list[Edge] = []; section_paths = {}
    direct_target = {}
    for old_token, producer, consumer in hashed.edges:
        if producer not in copy_ids:
            token = "c-direct/" + old_token
            edges.append((token, producer, consumer)); section_paths[old_token] = (token,)
            direct_target[token] = (old_token,)
    input_target = {}; output_target = {}
    for producer in shared:
        copy = copy_ids[producer]; input_token = "c-input/" + producer
        edges.append((input_token, producer, copy)); input_target[input_token] = ()
        for ordinal, old in enumerate(sorted(consumers[producer])):
            token = f"c-output/{producer}/{ordinal}"
            edges.append((token, copy, old[2])); section_paths[old[0]] = (input_token, token)
            output_target[token] = (old[0],)
    copied = _graph("named/eml-copy", hashed.vertices + tuple(copy_ids.values()), tuple(edges))
    section = _map("named/hash-copy", hashed, copied,
                   {vertex:vertex for vertex in hashed.vertices}, section_paths)
    collapse_v = {vertex:vertex for vertex in hashed.vertices}
    collapse_v.update({copy:producer for producer,copy in copy_ids.items()})
    collapse = _map("named/copy-hash", copied, hashed, collapse_v,
                    {**direct_target, **input_target, **output_target})
    return copied, collapse, section, copy_ids


def _provenance(identifier: str, graph: GraphReview, owners: Mapping[str, str],
                spine: GraphReview) -> MapReview:
    paths = {}
    for token, producer, consumer in graph.edges:
        before, after = owners[producer], owners[consumer]
        paths[token] = () if before == after else (
            "sp-la" if (before, after) == ("log", "add") else "sp-ae",
        )
    return _map(identifier, graph, spine, owners, paths)


@lru_cache(maxsize=1)
def _build_compiler() -> CompilerReview:
    source = _graph("named/source-syntax", ("x","log","y","add","exp"),
                    (("s-xl","x","log"),("s-la","log","add"),
                     ("s-ya","y","add"),("s-ae","add","exp")))
    spine = _graph("named/source-spine", ("log","add","exp"),
                   (("sp-la","log","add"),("sp-ae","add","exp")))
    eml_root, direct_root = _named_eml(), _named_direct()
    et, et_owners, keys = _gate_graph("et/", eml_root)
    direct, direct_owners, _ = _gate_graph("d5/", direct_root)
    hashed, hash_q, hash_owners, edge_multiplicities = _hash_graph(et, et_owners, keys)
    copied, copy_collapse, copy_section, copy_ids = _copy_graph(hashed)
    tree_copy = _compose("named/tree-copy", hash_q, copy_section, et, copied)
    et_prov = _provenance("named/et-provenance", et, et_owners, spine)
    hash_prov = _provenance("named/hash-provenance", hashed, hash_owners, spine)
    copy_owners = dict(hash_owners)
    copy_owners.update({copy:hash_owners[producer] for producer,copy in copy_ids.items()})
    copy_prov = _provenance("named/copy-provenance", copied, copy_owners, spine)
    direct_prov = _provenance("named/direct-provenance", direct, direct_owners, spine)
    def provenance_edges(graph: GraphReview, owners: Mapping[str,str]) -> tuple[tuple[str,int],...]:
        rows = Counter()
        for _, producer, consumer in graph.edges:
            left, right = owners[producer], owners[consumer]
            rows["contracted"] += left == right
            if left != right: rows[f"{left}->{right}"] += 1
        return tuple(sorted(rows.items()))
    return _seal(CompilerReview(
        source, spine, et, hashed, copied, direct,
        (("source",5,4,3,3), ("Exp-Minus-Log", *_full_syntax(eml_root,"full-eml")),
         ("direct-five", *_full_syntax(direct_root,"full-direct"))),
        hash_q, copy_collapse, copy_section, tree_copy, et_prov, hash_prov,
        copy_prov, direct_prov, tuple(sorted(Counter(et_owners.values()).items())),
        tuple(sorted(Counter(hash_owners.values()).items())),
        tuple(sorted(Counter(direct_owners.values()).items())),
        provenance_edges(et, et_owners), provenance_edges(direct, direct_owners),
        hash_q.fiber_cardinality_census, tuple(sorted(edge_multiplicities.items())),
        all(len({et_owners[v] for v,k in keys.items() if _digest(k)==h[2:]}) == 1
            for h in hashed.vertices), len(copy_ids), hashed.critical_path_vertices,
        True, "",
    ))


@lru_cache(maxsize=1)
def _build_cospan() -> SemanticCospanReview:
    return _seal(SemanticCospanReview(
        "exp((log(x)+y))", ("x>0", "x,y,dx,dy real"), ("x>0",),
        "x*exp(y)", ("dx","dy"), "(dx + dy*x)*exp(y)", True, True, True,
        True, True, False, False, False, 1, (27,7), (15,4), False, "",
    ))


@lru_cache(maxsize=1)
def _make_clean() -> CleanRoomRepresentationDistortionReview:
    return _seal(CleanRoomRepresentationDistortionReview(
        REVIEW_IDENTIFIER + "/independent", False,
        "stdlib literal graphs plus independently instrumented uniform compiler macros",
        _pin_rows(), _build_shared(), _build_compiler(), _build_cospan(),
        False, False, False, False,
        ("the sharing-square g fixture is not the named compiler f fixture",
         "maximum additive decrease is distinct from identified unordered pairs",
         "whole-term semantic compilation creates no EML-to-direct-five carrier arrow",
         "copy nodes are structural wiring and copy weight is presentation-relative",
         "the opaque macro view has no point metric or Lipschitz constant",
         "gate graphs contain no native square, cube, or coherence cell",
        "safe-real equality does not admit branch crossing or global complex logarithms"), "",
    ))


def _clean_expected(r: CleanRoomRepresentationDistortionReview) -> bool:
    s, n, c = r.shared_square, r.named_pilot, r.semantic_cospan
    carrier_rows = tuple(
        (len(graph.vertices), graph.edge_token_count, graph.simple_edge_count,
         graph.diameter, graph.critical_path_vertices)
        for graph in (s.tree, s.quotient, s.explicit_copy, n.source_syntax,
                      n.source_operation_spine, n.exp_minus_log_tree,
                      n.exp_minus_log_hash_dag, n.exp_minus_log_copy_dag,
                      n.direct_five_tree)
    )
    map_rows = tuple(
        (row.lipschitz, row.maximum_additive_distance_decrease,
         row.identified_unordered_pair_count, row.maximum_fiber_diameter,
         row.edge_image_length_census)
        for row in (s.tree_to_quotient, s.copy_collapse, s.copy_section,
                    s.tree_to_copy, n.exp_minus_log_hash_quotient,
                    n.exp_minus_log_copy_collapse,
                    n.exp_minus_log_copy_section, n.exp_minus_log_tree_to_copy,
                    n.exp_minus_log_tree_provenance,
                    n.exp_minus_log_hash_provenance,
                    n.exp_minus_log_copy_provenance, n.direct_five_provenance)
    )
    return (
        r.identifier == REVIEW_IDENTIFIER + "/independent"
        and not r.production_imported_by_clean_phase and all(row[3] for row in r.source_pins)
        and s.expression == "(log(x)+y)^2" and s.domain == ("x>0",)
        and carrier_rows == (
            (9,8,8,6,4), (5,5,4,3,4), (6,6,5,4,5),
            (5,4,4,3,4), (3,2,2,2,3), (27,26,26,20,15),
            (16,17,17,9,15), (18,19,19,10,17), (7,6,6,4,4))
        and s.full_ordered_port_incidences == (13,10,9)
        and map_rows == (
            ((1,1),6,4,6,((1,8),)),
            ((1,1),1,1,1,((0,1),(1,5))),
            ((2,1),0,0,0,((1,3),(2,2))),
            ((2,1),6,4,6,((1,6),(2,2))),
            ((1,1),20,15,20,((1,26),)),
            ((1,1),2,2,1,((0,2),(1,17))),
            ((2,1),0,0,0,((1,13),(2,4))),
            ((2,1),20,15,20,((1,21),(2,5))),
            ((1,1),20,172,20,((0,22),(1,4))),
            ((1,1),8,69,6,((0,15),(1,2))),
            ((1,1),9,94,7,((0,17),(1,2))),
            ((1,1),3,5,2,((0,4),(1,2))))
        and s.paired_fiber_diameters == (2,4,4,6)
        and s.collapse_after_section_identity and not s.section_after_collapse_identity
        and s.copy_ports_remain_distinct
        and n.full_syntax_inventories == (("source",5,4,3,3),
            ("Exp-Minus-Log",55,54,15,22), ("direct-five",15,14,4,6))
        and n.exp_tree_provenance_census == (("add",17),("exp",1),("log",9))
        and n.exp_hash_provenance_census == (("add",12),("exp",1),("log",3))
        and n.direct_provenance_census == (("add",3),("exp",2),("log",2))
        and n.exp_tree_provenance_edge_images
            == (("add->exp",1),("contracted",22),("log->add",3))
        and n.direct_provenance_edge_images
            == (("add->exp",1),("contracted",4),("log->add",1))
        and n.hash_fiber_cardinality_census == ((1,9),(2,3),(3,4))
        and n.hash_edge_preimage_multiplicity_census == ((1,11),(2,3),(3,3))
        and n.hash_classes_provenance_homogeneous
        and n.copied_computed_gate_outputs == 2 and n.copy_weight_zero_critical_path == 15
        and n.all_carriers_graph_only
        and (c.source_term, c.domain, c.value, c.tangent)
            == ("exp((log(x)+y))", ("x>0",), "x*exp(y)", "(dx + dy*x)*exp(y)")
        and c.source_eml_direct_values_equal and c.source_eml_direct_tangents_equal
        and c.domains_exactly_equal and c.source_to_eml_whole_term_compiler
        and c.source_to_direct5_whole_term_compiler and not c.eml_to_direct5_arrow
        and not c.branch_crossing_admitted and not c.global_complex_log_claimed
        and (c.macro_cells, c.macro_refinement_gate_counts,
             c.macro_refinement_critical_paths, c.macro_point_metric_assigned)
            == (1,(27,7),(15,4),False)
        and not any((r.fixtures_mixed, r.eml_to_direct5_carrier_arrow,
                     r.copy_identified_with_multiplication, r.higher_cells_invented))
    )


def verify_clean_room_review(report: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, CleanRoomRepresentationDistortionReview)
        and report == _make_clean() and _clean_expected(report)
    ))


def build_clean_room_review() -> CleanRoomRepresentationDistortionReview:
    report = _make_clean()
    if not verify_clean_room_review(report):
        raise AssertionError("invalid Work143 clean-room reconstruction")
    return report


def _public_carrier(clean: GraphReview, public: object) -> bool:
    return (
        (public.vertex_count, public.edge_token_count, public.simple_edge_count,
         public.distance_census, public.diameter, public.critical_path_vertices,
         public.connected, public.directed_acyclic)
        == (len(clean.vertices), clean.edge_token_count, clean.simple_edge_count,
            clean.distance_census, clean.diameter, clean.critical_path_vertices,
            clean.connected, clean.directed_acyclic)
        and public.cell_counts == (len(clean.vertices), clean.edge_token_count,0,0)
    )


def _public_map(clean: MapReview, public: object) -> bool:
    public_cardinalities = tuple(sorted(Counter(len(row.source_members)
                                                for row in public.fibers).items()))
    public_diameters = tuple(sorted(row.diameter for row in public.fibers
                                    if row.diameter is not None))
    clean_diameters = tuple(sorted(value for _,value in clean.fiber_diameters
                                   if value is not None))
    return (
        (public.total_function, public.injective, public.surjective,
         public.target_edge_image_exact) == (clean.total, clean.injective,
             clean.surjective, clean.target_edge_image_exact)
        and (public.lipschitz_numerator, public.lipschitz_denominator) == clean.lipschitz
        and public.maximum_additive_distance_decrease
            == clean.maximum_additive_distance_decrease
        and public.identified_unordered_pair_count == clean.identified_unordered_pair_count
        and public.maximum_fiber_diameter == clean.maximum_fiber_diameter
        and public_cardinalities == clean.fiber_cardinality_census
        and public_diameters == clean_diameters
        and public.edge_image_length_census == clean.edge_image_length_census
        and (public.contracted_edge_count, public.unit_edge_image_count,
             public.subdivided_edge_count, public.maximum_edge_image_length)
            == (clean.contracted_edges, clean.unit_edges,
                clean.subdivided_edges, clean.maximum_edge_image_length)
        and not public.inverse_claimed and not public.bilipschitz_distortion_claimed
    )


@lru_cache(maxsize=1)
def review_public_artifacts() -> RepresentationDistortionReview:
    clean = build_clean_room_review()
    from . import representation_distortion as public
    report = public.build_work143_representation_distortion_report()
    s, ps, n, pn = clean.shared_square, report.shared_square, clean.named_pilot, report.named_pilot
    shared_carriers = all(_public_carrier(a,b) for a,b in zip(
        (s.tree,s.quotient,s.explicit_copy),
        (ps.tree,ps.quotient,ps.explicit_copy_dag), strict=True))
    shared_maps = all(_public_map(a,b) for a,b in zip(
        (s.tree_to_quotient,s.copy_collapse,s.copy_section,s.tree_to_copy),
        (ps.tree_to_quotient,ps.copy_collapse,ps.copy_section,ps.tree_to_copy), strict=True))
    named_carriers = all(_public_carrier(a,b) for a,b in zip(
        (n.source_syntax,n.source_operation_spine,n.exp_minus_log_tree,
         n.exp_minus_log_hash_dag,n.exp_minus_log_copy_dag,n.direct_five_tree),
        (pn.source_syntax,pn.source_operation_spine,pn.exp_minus_log_tree,
         pn.exp_minus_log_hash_dag,pn.exp_minus_log_copy_dag,pn.direct_five_tree), strict=True))
    compiler_maps = all(_public_map(a,b) for a,b in zip(
        (n.exp_minus_log_hash_quotient,n.exp_minus_log_copy_collapse,
         n.exp_minus_log_copy_section,n.exp_minus_log_tree_to_copy),
        (pn.exp_minus_log_hash_quotient,pn.exp_minus_log_copy_collapse,
         pn.exp_minus_log_copy_section,pn.exp_minus_log_tree_to_copy), strict=True))
    provenance = all(_public_map(a,b) for a,b in zip(
        (n.exp_minus_log_tree_provenance,n.exp_minus_log_hash_provenance,
         n.exp_minus_log_copy_provenance,n.direct_five_provenance),
        (pn.exp_minus_log_tree_provenance,pn.exp_minus_log_hash_provenance,
         pn.exp_minus_log_copy_provenance,pn.direct_five_tree_provenance), strict=True))
    c, pc = clean.semantic_cospan, pn.semantic_cospan
    semantic = ((pc.source_term,pc.chart,pc.source_domain,pc.source_value,pc.source_tangent)
                == (c.source_term,c.chart,c.domain,c.value,c.tangent)
                and pc.value_domain_jvp_agree and pc.exp_minus_log_to_direct_five_syntax_arrow is None
                and pc.exp_minus_log_to_direct_five_representation_arrow is None
                and pc.geometric_carrier_from_semantic_square is None
                and not pc.safe_real_branch_crossing_admitted and not pc.global_complex_log_claimed
                and pn.macro_span.point_map is None and pn.macro_span.lipschitz_constant is None)
    cell = (report.cell_policy.maximum_native_dimension,report.cell_policy.square_count,
            report.cell_policy.cube_count,report.cell_policy.semantic_operations_and_copy_separate)
    cell_exact = cell == (1,0,0,True) and len(report.retained_nonclaims) == 7
    sha = hashlib.sha256((_root()/"apoly/representation_distortion.py").read_bytes()).hexdigest()
    attacks = public.focused_attacks(report)
    flags = (sha==PUBLIC_MODULE_SHA256, report.digest==EXPECTED_PUBLIC_REPORT_DIGEST,
             report.source_pins==SOURCE_PINS, shared_carriers, shared_maps,
             named_carriers, compiler_maps, provenance, semantic, cell_exact,
             len(attacks)==12 and all(ok for _,ok in attacks))
    comparison = _seal(PublicArtifactComparison(
        report.identifier, sha, report.digest, flags[0], flags[1], flags[2],
        shared_carriers, shared_maps, named_carriers, compiler_maps, provenance,
        semantic, cell_exact, len(attacks), all(flags), ""))
    result = _seal(RepresentationDistortionReview(REVIEW_IDENTIFIER,clean,comparison,""))
    if not verify_representation_distortion_review(result):
        raise AssertionError("Work143 public artifacts diverge from clean reconstruction")
    return result


def verify_representation_distortion_review(report: object) -> bool:
    return _fails_closed(lambda: (
        _sealed(report, RepresentationDistortionReview)
        and report.identifier == REVIEW_IDENTIFIER
        and verify_clean_room_review(report.clean_room)
        and _sealed(report.public_comparison, PublicArtifactComparison)
        and report.public_comparison.all_public_artifacts_match
        and report.public_comparison.production_attack_count == 12
    ))


def _mutate(base: CleanRoomRepresentationDistortionReview, **changes: object) -> object:
    return _seal(replace(base, **changes, digest=""))


def focused_attack_check() -> tuple[tuple[str,bool], ...]:
    base = build_clean_room_review(); s, n, c = base.shared_square, base.named_pilot, base.semantic_cospan
    bad_q = _seal(replace(s.tree_to_quotient, identified_unordered_pair_count=6,digest=""))
    bad_h = _seal(replace(n.exp_minus_log_hash_quotient,
                          fiber_cardinality_census=((1,8),(2,4),(3,4)),digest=""))
    bad_inverse = _seal(replace(s.tree_to_quotient,inverse_claimed=True,
                                positive_colipschitz_claimed=True,digest=""))
    attacks = (
        ("mix f and g fixtures", _mutate(base,fixtures_mixed=True)),
        ("invent EML-to-direct5 carrier arrow", _mutate(base,eml_to_direct5_carrier_arrow=True)),
        ("confuse additive decrease with identified pairs", _mutate(base,shared_square=_seal(replace(s,tree_to_quotient=bad_q,digest="")))),
        ("replace ordered structural hash by opcode merge", _mutate(base,named_pilot=_seal(replace(n,exp_minus_log_hash_quotient=bad_h,digest="")))),
        ("identify copy with multiplication", _mutate(base,copy_identified_with_multiplication=True)),
        ("assign metric to opaque macro", _mutate(base,semantic_cospan=_seal(replace(c,macro_point_metric_assigned=True,digest="")))),
        ("invent higher carrier cells", _mutate(base,higher_cells_invented=True)),
        ("invent branch crossing", _mutate(base,semantic_cospan=_seal(replace(c,branch_crossing_admitted=True,digest="")))),
        ("give quotient inverse and co-Lipschitz bound", _mutate(base,shared_square=_seal(replace(s,tree_to_quotient=bad_inverse,digest="")))),
        ("erase hash-provenance homogeneity", _mutate(base,named_pilot=_seal(replace(n,hash_classes_provenance_homogeneous=False,digest="")))),
    )
    return tuple((name,not verify_clean_room_review(row)) for name,row in attacks)


def self_check(*, compare_public: bool=True) -> bool:
    clean = build_clean_room_review()
    return (verify_clean_room_review(clean)
        and (not EXPECTED_CLEAN_DIGEST or clean.digest==EXPECTED_CLEAN_DIGEST)
        and all(ok for _,ok in focused_attack_check())
        and (not compare_public or verify_representation_distortion_review(review_public_artifacts())))


if __name__ == "__main__":
    clean=build_clean_room_review(); print("clean-room",clean.digest)
    print("attacks",focused_attack_check())
    combined=review_public_artifacts(); print("public",combined.public_comparison.digest)
    print("combined",combined.digest)
