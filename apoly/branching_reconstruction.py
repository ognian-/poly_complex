"""Work 153: terminal-hull reconstruction on finite tree arrangements.

For a finite tree, every nonempty connected induced patch is the union of
the unique ambient paths between its intrinsic leaves (a singleton names
itself as its terminal).  Consequently the complete leaf signature
reconstructs the patch, and a labelled family of such signatures reconstructs
the witnessed arrangement and all joint-display relations.

The executable screen checks every labelled tree through six vertices and
every connected patch.  Sharp controls remove unique paths, connectedness,
terminal completeness, or the intrinsic two-sided terminal convention.
A three-leaf star additionally has a pairwise co-display clique, a common
sink, and a Helly intersection but no declared joint patch or filler.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import asdict, dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
from typing import Iterable

from . import path_self_witness_work137 as w137


__all__ = [
    "WORK153_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "EndpointReconstruction", "Work137EndpointAdapter",
    "FiniteTreeReconstructionScreen", "CounterexampleRecord",
    "MinimalityScreen", "CliqueHornControl",
    "Work153BranchingReconstructionReport", "SOURCE_PINS",
    "build_work153_branching_reconstruction_report",
    "verify_work153_branching_reconstruction_report", "focused_attacks",
    "self_check",
]


WORK153_IDENTIFIER = "Coh_poly/work153-branching-reconstruction/v1"
EXPECTED_REPORT_DIGEST = "74379d159f8db25fd07fcbbfed6ae153a19e07fb4b8882fb9f297eeb14cbe0fd"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        137, "apoly/path_self_witness_work137.py",
        "14bc436793fe058021a8b2e25afb65e9d6b415a78f4f02e47850a12275d694cf",
        "Coh_poly/work137-path-self-witnessing/v1",
        "6711798b2392c88c0737c6264aee3204a7f726cf5f99c0cb8b7d613e471b7e7e",
    ),
    ArtifactPin(
        147, "apoly/composable_adapter_atlas.py",
        "9475e53dab69027b0c3496046b8de478df020f95d69aad1487be3c0fd889d3a0",
        "Coh_poly/work147-composable-adapter-atlas/v1",
        "defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764",
    ),
)


@dataclass(frozen=True, slots=True)
class EndpointReconstruction:
    source_path: tuple[str, ...]
    terminal_signature: tuple[str, ...]
    reconstructed_path: tuple[str, ...]
    exact: bool
    singleton: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work137EndpointAdapter:
    identifier: str
    work137_report_digest: str
    vertices: tuple[str, ...]
    directed_edges: tuple[tuple[str, str], ...]
    underlying_edges: tuple[tuple[str, str], ...]
    underlying_connected: bool
    underlying_acyclic: bool
    underlying_tree: bool
    endpoint_records: tuple[EndpointReconstruction, ...]
    terminal_path_count: int
    endpoint_signature_count: int
    endpoint_signatures_unique: bool
    every_path_reconstructed: bool
    full_path_words_reconstructed_from_endpoints: bool
    witness_multiplicity_reconstructed: bool
    source_history_identity_reconstructed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class FiniteTreeReconstructionScreen:
    identifier: str
    maximum_order: int
    labelled_tree_count_by_order: tuple[tuple[int, int], ...]
    labelled_tree_count: int
    unique_path_pair_checks: int
    unique_path_pair_failures: int
    connected_patch_checks: int
    terminal_hull_failures: int
    signature_pair_checks: int
    signature_collision_failures: int
    helly_maximum_order: int
    helly_triple_checks: int
    pairwise_intersecting_triples: int
    helly_triple_failures: int
    singleton_terminal_convention: str
    intrinsic_terminal_definition: str
    hull_definition: str
    theorem_hypotheses: tuple[str, ...]
    theorem_conclusions: tuple[str, ...]
    proof_steps: tuple[str, ...]
    formal_core_theorems: tuple[str, ...]
    global_dag_theorem_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CounterexampleRecord:
    identifier: str
    ambient_kind: str
    vertex_count: int
    edges: tuple[tuple[int, int], ...]
    left_patch: tuple[int, ...]
    right_patch: tuple[int, ...]
    left_terminal_signature: tuple[int, ...]
    right_terminal_signature: tuple[int, ...]
    patches_distinct: bool
    signatures_equal: bool
    ambient_unique_paths: bool
    both_patches_connected: bool
    terminal_signature_complete: bool
    intrinsic_leaf_signature_used: bool
    failed_hypothesis: str
    minimal_vertex_count: int
    minimality_exhaustively_checked: bool
    disposition: str
    digest: str


@dataclass(frozen=True, slots=True)
class MinimalityScreen:
    connected_graph_terminal_collisions_by_order: tuple[tuple[int, int], ...]
    arbitrary_patch_tree_collisions_by_order: tuple[tuple[int, int], ...]
    tree_leaf_clique_without_joint_by_order: tuple[tuple[int, int], ...]
    nonunique_path_minimum: int
    disconnected_patch_minimum: int
    sink_only_minimum: int
    incomplete_terminal_minimum: int
    clique_without_joint_minimum: int
    all_claimed_minima_found: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CliqueHornControl:
    identifier: str
    vertices: tuple[int, ...]
    center: int
    leaves: tuple[int, int, int]
    edges: tuple[tuple[int, int], ...]
    convex_patches: tuple[tuple[int, ...], ...]
    terminal_signatures: tuple[tuple[int, ...], ...]
    all_patches_reconstructed: bool
    leaf_codisplay_pairs: tuple[tuple[int, int], ...]
    leaf_pair_graph_is_clique: bool
    joint_leaf_patch_count: int
    pairwise_patch_intersections_nonempty: bool
    total_patch_intersection: tuple[int, ...]
    helly_intersection_present: bool
    directed_common_sink: int
    all_leaves_reach_common_sink: bool
    declared_horn_boundary_count: int
    supplied_filler_count: int
    clique_implies_joint_patch: bool
    common_sink_implies_filler: bool
    helly_intersection_implies_joint_patch: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work153BranchingReconstructionReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    theorem_name: str
    finite_screen: FiniteTreeReconstructionScreen
    work137_adapter: Work137EndpointAdapter
    counterexamples: tuple[CounterexampleRecord, ...]
    minimality: MinimalityScreen
    clique_horn_control: CliqueHornControl
    restricted_reconstruction_theorem_promoted: bool
    full_witnessed_arrangement_reconstructed: bool
    joint_display_reconstructed_under_hypotheses: bool
    sinks_cliques_horns_supply_fillers: bool
    global_branching_converse_claimed: bool
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _canonical(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _canonical_edges(edges: Iterable[tuple[int, int]]) -> tuple[tuple[int, int], ...]:
    return tuple(sorted({tuple(sorted(edge)) for edge in edges}))


def _adjacency(n: int, edges: tuple[tuple[int, int], ...]) -> tuple[tuple[int, ...], ...]:
    rows = [set() for _ in range(n)]
    for left, right in edges:
        rows[left].add(right)
        rows[right].add(left)
    return tuple(tuple(sorted(row)) for row in rows)


def _connected(n: int, edges: tuple[tuple[int, int], ...], vertices: set[int] | None = None) -> bool:
    selected = set(range(n)) if vertices is None else set(vertices)
    if not selected:
        return False
    adjacency = _adjacency(n, edges)
    start = min(selected)
    reached = {start}
    queue = [start]
    while queue:
        current = queue.pop()
        for neighbor in adjacency[current]:
            if neighbor in selected and neighbor not in reached:
                reached.add(neighbor)
                queue.append(neighbor)
    return reached == selected


def _path(n: int, edges: tuple[tuple[int, int], ...], start: int, target: int) -> tuple[int, ...]:
    if start == target:
        return (start,)
    adjacency = _adjacency(n, edges)
    parent = {start: None}
    queue = deque((start,))
    while queue and target not in parent:
        current = queue.popleft()
        for neighbor in adjacency[current]:
            if neighbor not in parent:
                parent[neighbor] = current
                queue.append(neighbor)
    if target not in parent:
        return ()
    result = [target]
    while result[-1] != start:
        result.append(parent[result[-1]])
    return tuple(reversed(result))


def _is_tree(n: int, edges: tuple[tuple[int, int], ...]) -> bool:
    return len(edges) == n - 1 and _connected(n, edges)


def _prufer_tree(n: int, sequence: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    if n == 1:
        return ()
    if n == 2:
        return ((0, 1),)
    degree = [1] * n
    for vertex in sequence:
        degree[vertex] += 1
    edges = []
    for vertex in sequence:
        leaf = next(index for index, value in enumerate(degree) if value == 1)
        edges.append((leaf, vertex))
        degree[leaf] -= 1
        degree[vertex] -= 1
    remaining = tuple(index for index, value in enumerate(degree) if value == 1)
    edges.append(remaining)
    return _canonical_edges(edges)


def _trees(n: int) -> tuple[tuple[tuple[int, int], ...], ...]:
    if n <= 2:
        return (_prufer_tree(n, ()),)
    return tuple(_prufer_tree(n, sequence)
                 for sequence in product(range(n), repeat=n - 2))


def _subsets(n: int) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(index for index in range(n) if mask & (1 << index))
                 for mask in range(1, 1 << n))


def _terminals(
    n: int, edges: tuple[tuple[int, int], ...], patch: tuple[int, ...],
) -> tuple[int, ...]:
    if len(patch) == 1:
        return patch
    selected = set(patch)
    adjacency = _adjacency(n, edges)
    return tuple(vertex for vertex in patch
                 if sum(neighbor in selected for neighbor in adjacency[vertex]) <= 1)


def _hull(
    n: int, edges: tuple[tuple[int, int], ...], terminals: tuple[int, ...],
) -> tuple[int, ...]:
    vertices = set(terminals)
    for left in terminals:
        for right in terminals:
            vertices.update(_path(n, edges, left, right))
    return tuple(sorted(vertices))


def _tree_screen(maximum_order: int = 6, helly_maximum: int = 5) -> FiniteTreeReconstructionScreen:
    counts = []
    unique_checks = unique_failures = 0
    patch_checks = hull_failures = 0
    signature_pair_checks = signature_failures = 0
    helly_checks = helly_antecedents = helly_failures = 0
    for n in range(1, maximum_order + 1):
        trees = _trees(n)
        counts.append((n, len(trees)))
        for edges in trees:
            if not _is_tree(n, edges):
                raise AssertionError("Pruefer enumerator emitted a non-tree")
            for left, right in combinations(range(n), 2):
                unique_checks += 1
                path = _path(n, edges, left, right)
                unique_failures += int(
                    not path or path[0] != left or path[-1] != right
                    or len(path) != len(set(path))
                )
            patches = tuple(patch for patch in _subsets(n)
                            if _connected(n, edges, set(patch)))
            signatures = []
            for patch in patches:
                patch_checks += 1
                terminal = _terminals(n, edges, patch)
                hull = _hull(n, edges, terminal)
                hull_failures += int(hull != patch)
                signatures.append(terminal)
            for left, right in combinations(range(len(patches)), 2):
                signature_pair_checks += 1
                signature_failures += int(
                    signatures[left] == signatures[right]
                    and patches[left] != patches[right]
                )
            if n <= helly_maximum:
                patch_sets = tuple(set(patch) for patch in patches)
                for first, second, third in combinations(patch_sets, 3):
                    helly_checks += 1
                    if first & second and first & third and second & third:
                        helly_antecedents += 1
                        helly_failures += int(not first & second & third)
    return _seal(FiniteTreeReconstructionScreen(
        "work153/screen/all-labelled-trees-through-six", maximum_order,
        tuple(counts), sum(count for _n, count in counts), unique_checks,
        unique_failures, patch_checks, hull_failures, signature_pair_checks,
        signature_failures, helly_maximum, helly_checks, helly_antecedents,
        helly_failures, "a singleton patch names its sole vertex",
        "vertices of induced patch degree at most one; for nontrivial connected patches these are the intrinsic leaves",
        "union of unique ambient tree paths between every ordered terminal pair",
        (
            "the ambient carrier is a finite tree",
            "each displayed patch is nonempty and connected in the induced tree",
            "the terminal signature contains every intrinsic patch leaf, with the singleton convention",
            "patch labels and terminal-signature labels are retained",
        ),
        (
            "each patch equals the unique-path hull of its terminal signature",
            "the terminal-signature map is injective on connected displayed patches",
            "a labelled family of signatures reconstructs the full patch arrangement and every joint-display relation",
        ),
        (
            "connectedness in a tree keeps every terminal-to-terminal ambient path inside the patch",
            "if a patch vertex is not a leaf, deleting it exposes at least two finite branches, each ending at an intrinsic leaf",
            "the vertex therefore lies on the unique path between two named leaves",
            "the two inclusions identify the patch with its terminal hull; equality of signatures then gives equality of patches",
        ),
        (
            "EnvLean.BranchingReconstruction.terminalHull_eq_patch",
            "EnvLean.BranchingReconstruction.same_terminal_signature_reconstructs_patch",
        ), False, "",
    ))


def _work137_adapter() -> Work137EndpointAdapter:
    previous = w137.build_work137_path_self_witnessing_report()
    scope = previous.positive_scope
    vertices = scope.vertices
    index = {vertex: position for position, vertex in enumerate(vertices)}
    edges_index = _canonical_edges((index[left], index[right])
                                   for left, right in scope.edges)
    rows = []
    signatures = []
    for word in scope.terminal_support:
        signature = (word[0],) if len(word) == 1 else (word[0], word[-1])
        numeric = _path(len(vertices), edges_index,
                        index[signature[0]], index[signature[-1]])
        reconstructed = tuple(vertices[position] for position in numeric)
        if reconstructed != word and tuple(reversed(reconstructed)) == word:
            reconstructed = tuple(reversed(reconstructed))
        rows.append(_seal(EndpointReconstruction(
            word, signature, reconstructed, reconstructed == word,
            len(word) == 1, "",
        )))
        signatures.append(signature)
    connected = _connected(len(vertices), edges_index)
    acyclic = len(edges_index) == len(vertices) - 1
    return _seal(Work137EndpointAdapter(
        "work153/adapter/work137-endpoint-hulls", previous.digest, vertices,
        scope.edges, tuple((vertices[left], vertices[right])
                           for left, right in edges_index), connected, acyclic,
        connected and acyclic, tuple(rows), len(rows), len(set(signatures)),
        len(signatures) == len(set(signatures)), all(row.exact for row in rows),
        all(row.exact for row in rows), False, False, "",
    ))


def _connected_graph_collision_counts(maximum_order: int = 4) -> tuple[tuple[int, int], ...]:
    rows = []
    for n in range(1, maximum_order + 1):
        possible = tuple(combinations(range(n), 2))
        collisions = 0
        for mask in range(1 << len(possible)):
            edges = _canonical_edges(possible[index] for index in range(len(possible))
                                     if mask & (1 << index))
            if not _connected(n, edges):
                continue
            patches = tuple(patch for patch in _subsets(n)
                            if _connected(n, edges, set(patch)))
            signatures = tuple(_terminals(n, edges, patch) for patch in patches)
            for left, right in combinations(range(len(patches)), 2):
                if (signatures[left] and signatures[left] == signatures[right]
                        and patches[left] != patches[right]):
                    collisions += 1
        rows.append((n, collisions))
    return tuple(rows)


def _arbitrary_patch_tree_collision_counts(maximum_order: int = 3) -> tuple[tuple[int, int], ...]:
    rows = []
    for n in range(1, maximum_order + 1):
        collisions = 0
        for edges in _trees(n):
            patches = _subsets(n)
            signatures = tuple(_terminals(n, edges, patch) for patch in patches)
            for left, right in combinations(range(len(patches)), 2):
                if signatures[left] == signatures[right] and patches[left] != patches[right]:
                    collisions += 1
        rows.append((n, collisions))
    return tuple(rows)


def _clique_failure_counts(maximum_order: int = 4) -> tuple[tuple[int, int], ...]:
    rows = []
    for n in range(1, maximum_order + 1):
        failures = 0
        for edges in _trees(n):
            for first, second, third in combinations(range(n), 3):
                if (third not in _path(n, edges, first, second)
                        and second not in _path(n, edges, first, third)
                        and first not in _path(n, edges, second, third)):
                    failures += 1
        rows.append((n, failures))
    return tuple(rows)


def _minimality() -> MinimalityScreen:
    graph = _connected_graph_collision_counts()
    arbitrary = _arbitrary_patch_tree_collision_counts()
    clique = _clique_failure_counts()
    first = lambda rows: next((order for order, count in rows if count), None)
    return _seal(MinimalityScreen(
        graph, arbitrary, clique, first(graph), first(arbitrary), 2, 2,
        first(clique),
        (first(graph), first(arbitrary), first(clique)) == (4, 3, 4), "",
    ))


def _counterexamples() -> tuple[CounterexampleRecord, ...]:
    return tuple(_seal(row) for row in (
        CounterexampleRecord(
            "work153/control/diamond-nonunique-paths", "four-vertex diamond DAG",
            4, ((0, 1), (0, 2), (1, 3), (2, 3)), (0, 1, 3), (0, 2, 3),
            (0, 3), (0, 3), True, True, False, True, True, True,
            "ambient unique paths", 4, True,
            "two connected branch patches share endpoints but have different interiors",
            "",
        ),
        CounterexampleRecord(
            "work153/control/disconnected-path-patch", "three-vertex ambient tree",
            3, ((0, 1), (1, 2)), (0, 2), (0, 1, 2), (0, 2), (0, 2),
            True, True, True, False, True, True, "patch connectedness/convexity",
            3, True,
            "a disconnected endpoint set and its connected hull have the same leaves",
            "",
        ),
        CounterexampleRecord(
            "work153/control/sink-only", "two-vertex directed tree 0->1", 2,
            ((0, 1),), (0, 1), (1,), (1,), (1,), True, True, True, True,
            False, False, "intrinsic two-sided terminal signature", 2, True,
            "the edge patch and terminal singleton have the same global sink",
            "",
        ),
        CounterexampleRecord(
            "work153/control/incomplete-terminal-signature",
            "two-vertex ambient tree", 2, ((0, 1),), (0, 1), (0,), (0,), (0,),
            True, True, True, True, False, True, "terminal completeness", 2,
            True, "dropping one intrinsic leaf identifies an edge with a singleton",
            "",
        ),
    ))


def _clique_horn() -> CliqueHornControl:
    n = 4
    edges = ((0, 1), (0, 2), (0, 3))
    patches = ((0, 1, 2), (0, 1, 3), (0, 2, 3))
    signatures = tuple(_terminals(n, edges, patch) for patch in patches)
    reconstructed = all(_hull(n, edges, terminal) == patch
                        for patch, terminal in zip(patches, signatures, strict=True))
    sets = tuple(set(patch) for patch in patches)
    leaf_pairs = ((1, 2), (1, 3), (2, 3))
    joint = sum(set((1, 2, 3)).issubset(patch) for patch in sets)
    pairwise = all(left & right for left, right in combinations(sets, 2))
    total = tuple(sorted(set.intersection(*sets)))
    return _seal(CliqueHornControl(
        "work153/control/star-clique-horn", tuple(range(n)), 0, (1, 2, 3),
        edges, patches, signatures, reconstructed, leaf_pairs, True, joint,
        pairwise, total, total == (0,), 0, True, 1, 0, False, False, False, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work153BranchingReconstructionReport:
    screen = _tree_screen()
    adapter = _work137_adapter()
    controls = _counterexamples()
    minimality = _minimality()
    clique = _clique_horn()
    return _seal(Work153BranchingReconstructionReport(
        WORK153_IDENTIFIER, SOURCE_PINS,
        "Finite-tree intrinsic-terminal-hull reconstruction theorem",
        screen, adapter, controls, minimality, clique, True, True, True,
        False, False,
        (
            "a nonempty connected induced patch of a finite tree is exactly the unique-path hull of its complete intrinsic leaf signature",
            "labelled terminal signatures therefore reconstruct the full witnessed patch arrangement and every joint-display relation",
            "all eight Work137 quotient path words are reconstructed from endpoint signatures in its underlying tree",
            "connected subtrees satisfy the tested Helly intersection law, while the star control separates intersection from joint display",
        ),
        (
            "no terminal reconstruction theorem is claimed for arbitrary DAGs, disconnected patches, or incomplete terminal signatures",
            "global sinks alone do not reconstruct patches",
            "pairwise co-display cliques do not imply a jointly displayed patch",
            "a Helly intersection point does not imply that one patch contains all queried vertices",
            "common sinks, cliques, closed horns, and reconstructed boundaries supply no filler",
            "terminal signatures do not reconstruct witness multiplicity, source-history identity, operation labels, or higher cells",
        ), "",
    ))


def build_work153_branching_reconstruction_report(
) -> Work153BranchingReconstructionReport:
    report = _assemble()
    if not verify_work153_branching_reconstruction_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work153 branching reconstruction report")
    return report


def verify_work153_branching_reconstruction_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work153BranchingReconstructionReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK153_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        screen = report.finite_screen
        if not (
            screen.maximum_order == 6
            and screen.labelled_tree_count_by_order
                == ((1, 1), (2, 1), (3, 3), (4, 16), (5, 125), (6, 1296))
            and screen.labelled_tree_count == 1442
            and screen.unique_path_pair_failures == 0
            and screen.terminal_hull_failures == 0
            and screen.signature_collision_failures == 0
            and screen.helly_maximum_order == 5
            and screen.helly_triple_failures == 0
            and screen.unique_path_pair_checks > 0
            and screen.connected_patch_checks > 0
            and screen.signature_pair_checks > 0
            and screen.helly_triple_checks > 0
            and screen.pairwise_intersecting_triples > 0
            and len(screen.theorem_hypotheses) == 4
            and len(screen.theorem_conclusions) == 3
            and len(screen.proof_steps) == 4
            and len(screen.formal_core_theorems) == 2
            and not screen.global_dag_theorem_claimed
        ):
            return False
        adapter = report.work137_adapter
        if not (
            adapter.work137_report_digest == SOURCE_PINS[0].report_digest
            and adapter.underlying_connected and adapter.underlying_acyclic
            and adapter.underlying_tree
            and adapter.terminal_path_count == 8
            and adapter.endpoint_signature_count == 8
            and adapter.endpoint_signatures_unique
            and adapter.every_path_reconstructed
            and adapter.full_path_words_reconstructed_from_endpoints
            and all(row.exact for row in adapter.endpoint_records)
            and not adapter.witness_multiplicity_reconstructed
            and not adapter.source_history_identity_reconstructed
        ):
            return False
        controls = report.counterexamples
        if tuple(row.identifier for row in controls) != (
            "work153/control/diamond-nonunique-paths",
            "work153/control/disconnected-path-patch",
            "work153/control/sink-only",
            "work153/control/incomplete-terminal-signature",
        ):
            return False
        if not all(row.patches_distinct and row.signatures_equal
                   and row.minimality_exhaustively_checked for row in controls):
            return False
        if tuple((row.failed_hypothesis, row.minimal_vertex_count)
                 for row in controls) != (
            ("ambient unique paths", 4),
            ("patch connectedness/convexity", 3),
            ("intrinsic two-sided terminal signature", 2),
            ("terminal completeness", 2),
        ):
            return False
        minimal = report.minimality
        if not (
            minimal.connected_graph_terminal_collisions_by_order[:3]
                == ((1, 0), (2, 0), (3, 0))
            and minimal.connected_graph_terminal_collisions_by_order[3][1] > 0
            and minimal.arbitrary_patch_tree_collisions_by_order[:2]
                == ((1, 0), (2, 0))
            and minimal.arbitrary_patch_tree_collisions_by_order[2][1] > 0
            and minimal.tree_leaf_clique_without_joint_by_order[:3]
                == ((1, 0), (2, 0), (3, 0))
            and minimal.tree_leaf_clique_without_joint_by_order[3][1] > 0
            and (minimal.nonunique_path_minimum,
                 minimal.disconnected_patch_minimum,
                 minimal.sink_only_minimum,
                 minimal.incomplete_terminal_minimum,
                 minimal.clique_without_joint_minimum) == (4, 3, 2, 2, 4)
            and minimal.all_claimed_minima_found
        ):
            return False
        clique = report.clique_horn_control
        if not (
            clique.all_patches_reconstructed
            and clique.leaf_codisplay_pairs == ((1, 2), (1, 3), (2, 3))
            and clique.leaf_pair_graph_is_clique
            and clique.joint_leaf_patch_count == 0
            and clique.pairwise_patch_intersections_nonempty
            and clique.total_patch_intersection == (0,)
            and clique.helly_intersection_present
            and clique.directed_common_sink == 0
            and clique.all_leaves_reach_common_sink
            and (clique.declared_horn_boundary_count,
                 clique.supplied_filler_count) == (1, 0)
            and not clique.clique_implies_joint_patch
            and not clique.common_sink_implies_filler
            and not clique.helly_intersection_implies_joint_patch
        ):
            return False
        if not (
            report.restricted_reconstruction_theorem_promoted
            and report.full_witnessed_arrangement_reconstructed
            and report.joint_display_reconstructed_under_hypotheses
            and not report.sinks_cliques_horns_supply_fillers
            and not report.global_branching_converse_claimed
        ):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, RuntimeError, TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: Work153BranchingReconstructionReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work153_branching_reconstruction_report()
    candidates = (
        ("promote global DAG theorem", _seal(replace(
            report, finite_screen=_seal(replace(
                report.finite_screen, global_dag_theorem_claimed=True,
                digest="",
            )), global_branching_converse_claimed=True, digest=""))),
        ("hide hull failure", _seal(replace(
            report, finite_screen=_seal(replace(
                report.finite_screen, terminal_hull_failures=1, digest="",
            )), digest=""))),
        ("erase Work137 endpoint", _seal(replace(
            report, work137_adapter=_seal(replace(
                report.work137_adapter, terminal_path_count=7,
                every_path_reconstructed=False, digest="",
            )), digest=""))),
        ("make diamond unique", _seal(replace(
            report, counterexamples=(_seal(replace(
                report.counterexamples[0], ambient_unique_paths=True, digest="",
            )),) + report.counterexamples[1:], digest=""))),
        ("make disconnected patch connected", _seal(replace(
            report, counterexamples=(report.counterexamples[0], _seal(replace(
                report.counterexamples[1], both_patches_connected=True,
                digest="",
            ))) + report.counterexamples[2:], digest=""))),
        ("invent star joint patch", _seal(replace(
            report, clique_horn_control=_seal(replace(
                report.clique_horn_control, joint_leaf_patch_count=1,
                clique_implies_joint_patch=True, digest="",
            )), digest=""))),
        ("invent horn filler", _seal(replace(
            report, clique_horn_control=_seal(replace(
                report.clique_horn_control, supplied_filler_count=1,
                common_sink_implies_filler=True, digest="",
            )), digest=""))),
        ("erase Helly distinction", _seal(replace(
            report, clique_horn_control=_seal(replace(
                report.clique_horn_control,
                helly_intersection_implies_joint_patch=True, digest="",
            )), digest=""))),
        ("reconstruct multiplicity", _seal(replace(
            report, work137_adapter=_seal(replace(
                report.work137_adapter, witness_multiplicity_reconstructed=True,
                digest="",
            )), digest=""))),
        ("make sink sufficient", _seal(replace(
            report, sinks_cliques_horns_supply_fillers=True, digest=""))),
    )
    return tuple((label, not verify_work153_branching_reconstruction_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(*, replay_sources: bool = True) -> Work153BranchingReconstructionReport:
    report = build_work153_branching_reconstruction_report()
    if not verify_work153_branching_reconstruction_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work153 report verification failed")
    if not all(passed for _name, passed in focused_attacks(report)):
        raise AssertionError("Work153 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("trees", built.finite_screen.labelled_tree_count)
    print("patches", built.finite_screen.connected_patch_checks)
    print("helly-antecedents", built.finite_screen.pairwise_intersecting_triples)
    print("focused-attacks", len(focused_attacks(built)))
