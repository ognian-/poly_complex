"""Work 481: independent atlas of the frozen Work2 incidence graph.

Only the canonical JSON archive is read.  The component and orientation
structure is reconstructed from source/target rows; no stored component count,
old certificate class, or Work2 builder participates.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work481-work2-incidence-atlas/v1"
EXPECTED_REPORT_DIGEST = "abb06cae6a2ee880384116cceb5d7e8e0a3a6cb6fa6fa77fd5976fa6e031e683"
ARCHIVE_FILE_SHA256 = "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"
SOURCE_PINS = (
    ("work-480.md", "8aebcdd9f6c9c1ca736a6985c44a84a3ca9bc0031201adc73e8c46f5cc7c8970"),
    ("apoly/frozen_work2_incidence_emission.py", "4518b087e250500bb32e2399498bf7f07cfeb8a9c06c0cda76df8a2a2d3f0816"),
    ("evidence/work2-history-incidence-v1.json", ARCHIVE_FILE_SHA256),
)


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def load_archive():
    path = Path(__file__).resolve().parents[1] / "evidence/work2-history-incidence-v1.json"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != ARCHIVE_FILE_SHA256:
        raise ValueError("Work2 archive byte pin changed")
    return json.loads(raw)


@dataclass(frozen=True, slots=True)
class Component:
    index: int
    center: int
    vertices: tuple[int, ...]
    edge_indices: tuple[int, ...]
    sources: tuple[int, ...]
    family: str
    generation_profile: tuple[tuple[int, int], ...]
    edge_profile: tuple[tuple[str, int], ...]
    shape: str


def _shape(generations, kinds):
    key = (tuple(sorted(generations.items())), tuple(sorted(kinds.items())))
    names = {
        (((0, 1),), ()): "isolated-g0",
        (((1, 1),), ()): "isolated-g1",
        (((2, 1),), ()): "isolated-g2-residual",
        (((1, 1), (2, 1)), (("compatible-choice", 1),)): "choice-1",
        (((1, 1), (2, 2)), (("compatible-choice", 2),)): "choice-2",
        (((1, 1), (2, 2)), (("compatible-choice", 1),
                             ("disjoint-erasure", 1))): "choice-erasure-vee",
        (((1, 1), (2, 3)), (("compatible-choice", 3),)): "choice-3",
        (((0, 1), (1, 1), (2, 1)), (("disjoint-erasure", 2),)):
            "erasure-vee",
    }
    return names.get(key, "unclassified")


def build_atlas(archive):
    vertices = {row["index"]: row for row in archive["vertices"]}
    edges = tuple(archive["edges"])
    adjacency = defaultdict(list)
    incoming = defaultdict(list)
    outgoing = defaultdict(list)
    for edge in edges:
        adjacency[edge["source"]].append(edge)
        adjacency[edge["target"]].append(edge)
        outgoing[edge["source"]].append(edge)
        incoming[edge["target"]].append(edge)
    unseen = set(vertices)
    rows = []
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        stack = [seed]
        nodes = []
        while stack:
            node = stack.pop()
            nodes.append(node)
            for edge in adjacency[node]:
                neighbor = edge["target"] if edge["source"] == node else edge["source"]
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        nodes = tuple(sorted(nodes))
        node_set = set(nodes)
        component_edges = tuple(edge for edge in edges if edge["source"] in node_set)
        targets = {edge["target"] for edge in component_edges}
        center = min(targets) if targets else nodes[0]
        generations = Counter(vertices[node]["generation"] for node in nodes)
        kinds = Counter(edge["kind"] for edge in component_edges)
        families = {vertices[node]["family"] for node in nodes}
        rows.append(Component(
            -1, center, nodes, tuple(edge["index"] for edge in component_edges),
            tuple(sorted(edge["source"] for edge in component_edges)),
            next(iter(families)) if len(families) == 1 else "<mixed>",
            tuple(sorted(generations.items())), tuple(sorted(kinds.items())),
            _shape(generations, kinds),
        ))
    rows.sort(key=lambda row: (row.center, row.vertices))
    return tuple(replace(row, index=index) for index, row in enumerate(rows))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    vertex_count: int
    edge_count: int
    component_count: int
    nontrivial_components: int
    isolated_vertices: int
    cycle_rank: int
    component_size_profile: tuple[tuple[int, int], ...]
    component_shape_profile: tuple[tuple[str, int], ...]
    degree_profile: tuple[tuple[int, int], ...]
    indegree_profile: tuple[tuple[int, int], ...]
    outdegree_profile: tuple[tuple[int, int], ...]
    component_family_size_profile: tuple[tuple[tuple[str, int], int], ...]
    raw_pair_totals_by_generation: tuple[tuple[int, int], ...]
    raw_pair_total: int
    compatible_schema_count: int
    residual_sources: int
    source_target_disjoint: bool
    every_source_has_one_edge: bool
    every_nontrivial_component_is_star: bool
    every_edge_preserves_family: bool
    every_component_family_homogeneous: bool
    residual_is_exact_isolated_generation_two: bool
    no_parallel_edges: bool
    stored_component_count_ignored: bool
    path_counterfixture_rejected: bool
    parallel_counterfixture_rejected: bool
    failures: int
    conclusion: str
    digest: str


def _graph_properties(vertices, edges):
    incoming = Counter(edge["target"] for edge in edges)
    outgoing = Counter(edge["source"] for edge in edges)
    source_set, target_set = set(outgoing), set(incoming)
    pairs = Counter(tuple(sorted((edge["source"], edge["target"]))) for edge in edges)
    return incoming, outgoing, source_set, target_set, pairs


def build_report():
    archive = load_archive()
    vertices = {row["index"]: row for row in archive["vertices"]}
    edges = tuple(archive["edges"])
    atlas = build_atlas(archive)
    incoming, outgoing, source_set, target_set, pairs = _graph_properties(vertices, edges)
    residual_sources = {row["source"] for row in archive["residual_rows"]}
    isolated_generation_two = {
        index for index, row in vertices.items()
        if row["generation"] == 2 and index not in source_set and index not in target_set
    }
    component_sizes = tuple(sorted(Counter(len(row.vertices) for row in atlas).items()))
    shapes = tuple(sorted(Counter(row.shape for row in atlas).items()))
    family_sizes = tuple(sorted(Counter(
        (row.family, len(row.vertices)) for row in atlas).items()))
    degree = Counter(incoming[index] + outgoing[index] for index in vertices)
    raw_by_generation = tuple(sorted(Counter({
        generation: sum(row["raw_pair_multiplicity"] for row in vertices.values()
                        if row["generation"] == generation)
        for generation in (0, 1, 2)
    }).items()))
    star = all(
        not row.edge_indices
        or (
            len({edges[index]["target"] for index in row.edge_indices}) == 1
            and row.center == edges[row.edge_indices[0]]["target"]
            and all(edges[index]["source"] != row.center for index in row.edge_indices)
        )
        for row in atlas
    )
    family_homogeneous = all(row.family != "<mixed>" for row in atlas)
    family_preserved = all(
        vertices[edge["source"]]["family"] == vertices[edge["target"]]["family"]
        for edge in edges
    )
    cycle_rank = len(edges) - len(vertices) + len(atlas)
    schema_count = len({json.dumps(edge["schema_key"], sort_keys=True)
                        for edge in edges if edge["kind"] == "compatible-choice"})

    # Two tiny negative fixtures ensure the atlas claims are discovered rather
    # than tautologically hard-coded: a directed path violates one-step stars,
    # and two parallel edges have cycle rank one in the multigraph.
    path_vertices = {index: {"index": index} for index in range(3)}
    path_edges = ({"source": 2, "target": 1}, {"source": 1, "target": 0})
    _, _, path_sources, path_targets, _ = _graph_properties(path_vertices, path_edges)
    parallel_edges = ({"source": 1, "target": 0}, {"source": 1, "target": 0})
    _, _, _, _, parallel_pairs = _graph_properties(path_vertices, parallel_edges)
    path_rejected = bool(path_sources & path_targets)
    parallel_rejected = max(parallel_pairs.values()) > 1

    checks = (
        len(vertices) == 900, len(edges) == 508, len(atlas) == 392,
        sum(bool(row.edge_indices) for row in atlas) == 212,
        sum(not row.edge_indices for row in atlas) == 180,
        cycle_rank == 0,
        component_sizes == ((1, 180), (2, 10), (3, 108), (4, 94)),
        shapes == (("choice-1", 10), ("choice-2", 45),
                   ("choice-3", 94), ("choice-erasure-vee", 54),
                   ("erasure-vee", 9), ("isolated-g0", 10),
                   ("isolated-g1", 13), ("isolated-g2-residual", 157)),
        tuple(sorted(degree.items())) == ((0, 180), (1, 518), (2, 108), (3, 94)),
        tuple(sorted(Counter(incoming.values()).items())) == ((1, 10), (2, 108), (3, 94)),
        tuple(sorted(Counter(outgoing.values()).items())) == ((1, 508),),
        raw_by_generation == ((0, 49455), (1, 60378), (2, 72771)),
        sum(value for _, value in raw_by_generation) == 182604,
        schema_count == 16, len(residual_sources) == 157,
        not source_set & target_set, set(outgoing.values()) == {1}, star,
        family_preserved, family_homogeneous,
        residual_sources == isolated_generation_two,
        max(pairs.values()) == 1, path_rejected, parallel_rejected,
        all(row.shape != "unclassified" for row in atlas),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, len(vertices), len(edges), len(atlas),
        sum(bool(row.edge_indices) for row in atlas),
        sum(not row.edge_indices for row in atlas), cycle_rank,
        component_sizes, shapes, tuple(sorted(degree.items())),
        tuple(sorted(Counter(incoming.values()).items())),
        tuple(sorted(Counter(outgoing.values()).items())), family_sizes,
        raw_by_generation, sum(value for _, value in raw_by_generation),
        schema_count, len(residual_sources), not source_set & target_set,
        set(outgoing.values()) == {1}, star, family_preserved,
        family_homogeneous, residual_sources == isolated_generation_two,
        max(pairs.values()) == 1, True, path_rejected, parallel_rejected,
        sum(not check for check in checks),
        "the-actual-work2-incidence-is-not-merely-a-forest-but-a-height-one-family-preserving-star-forest-with-212-nontrivial-choice-or-erasure-fibers-180-isolates-six-nontrivial-or-isolation-shapes-no-parallel-edges-and-the-157-side-misses-exactly-equal-the-isolated-generation-two-residue-while-raw-multiplicity-recovers-all-182604-source-pairs",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.vertex_count == 900 and report.edge_count == 508
        and report.component_count == 392 and report.cycle_rank == 0
        and report.source_target_disjoint and report.every_source_has_one_edge
        and report.every_nontrivial_component_is_star
        and report.every_edge_preserves_family
        and report.every_component_family_homogeneous
        and report.residual_is_exact_isolated_generation_two
        and report.no_parallel_edges and report.stored_component_count_ignored
        and report.path_counterfixture_rejected
        and report.parallel_counterfixture_rejected
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 481 Work2 incidence atlas")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
