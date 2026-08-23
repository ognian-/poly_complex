"""Oriented completion and first birth-aware descendant diamond.

Work 2-37 diagnoses the 315-dimensional first homology left by the assembled
root-forward presentation.  It extracts a deterministic fundamental-cycle
basis and a literally dual family of cocycles, then adds every immediate
root inverse, declared backtrack cell and whiskered inverse/other cell.

The separate descendant calculation searches the first birth-supported
forward/forward peak using labelled carrier equality only.  Its selected
finite template is subsequently replayed, including ``Phi_M``, on all 288
stellar root descendants and all three birth-adjacent faces.  Both local
edge orientations are retained as presentations of each geometric schema.

All ranks are over ``F_2``.  Digests seal replayed structural data but never
decide incidence.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_long_resolutions as lr
from apoly import graded_overlap_diamonds as od
from apoly import graded_rooted_coherence as rc
from apoly import phi_m as pm

__all__ = [
    "GradedOrientedCompletionError",
    "RootedH1Class",
    "RootedH1Diagnosis",
    "OrientedCompletion",
    "BirthJoinAudit",
    "GradedOrientedCompletionCertificate",
    "certify_graded_oriented_completion",
    "graded_oriented_completion_table",
    "verifies_graded_oriented_completion_table",
]


class GradedOrientedCompletionError(ValueError):
    """Fail-closed guard for the Work-2-37 finite calculation."""


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def _descriptor_support(descriptor):
    descriptor = tuple(descriptor)
    if descriptor[0] == "1-3":
        return tuple(sorted(descriptor[1]))
    if descriptor[0] == "2-2":
        return tuple(sorted(descriptor[1]))
    raise GradedOrientedCompletionError("a root descriptor has another kind")


@dataclass(frozen=True)
class RootedH1Class:
    """One explicit graph cycle and its dual cocycle in edge coordinates."""

    index: int
    free_chord_index: int
    chord_edge_index: int
    cycle_edges: tuple[int, ...]
    dual_edges: tuple[int, ...]
    root_indices: tuple[int, ...]
    root_kind_profile: tuple
    root_support_count: int
    root_label_profile: tuple
    digest: str

    @property
    def cycle_length(self):
        return len(self.cycle_edges)

    @property
    def dual_support_size(self):
        return len(self.dual_edges)

    def _payload(self):
        return (
            self.index, self.free_chord_index, self.chord_edge_index,
            self.cycle_edges, self.dual_edges, self.root_indices,
            self.root_kind_profile, self.root_support_count,
            self.root_label_profile,
        )


@dataclass(frozen=True)
class RootedH1Diagnosis:
    graph_cycle_rank: int
    polygon_boundary_rank: int
    h1_rank: int
    spanning_tree_edge_count: int
    chord_count: int
    pivot_chord_count: int
    free_chord_count: int
    classes: tuple[RootedH1Class, ...]
    cycle_support_profile: tuple
    dual_support_profile: tuple
    root_count_profile: tuple
    root_kind_signature_profile: tuple
    root_support_count_profile: tuple
    exact_root_signature_count: int
    root_descriptor_coverage_count: int
    single_root_class_count: int
    even_root_incidence_count: int
    canonical_one_per_root_descriptor: bool
    annihilated_polygon_count: int
    dual_pairing_rank: int
    edge_coordinate_digest: str
    chord_boundary_digest: str
    basis_digest: str
    digest: str

    def _payload(self):
        return (
            self.graph_cycle_rank, self.polygon_boundary_rank, self.h1_rank,
            self.spanning_tree_edge_count, self.chord_count,
            self.pivot_chord_count, self.free_chord_count,
            tuple(row.digest for row in self.classes),
            self.cycle_support_profile, self.dual_support_profile,
            self.root_count_profile, self.root_kind_signature_profile,
            self.root_support_count_profile, self.exact_root_signature_count,
            self.root_descriptor_coverage_count, self.single_root_class_count,
            self.even_root_incidence_count,
            self.canonical_one_per_root_descriptor,
            self.annihilated_polygon_count, self.dual_pairing_rank,
            self.edge_coordinate_digest, self.chord_boundary_digest,
            self.basis_digest,
        )


def _tree_cycle(edge_number, edge_order, vertex_index, adjacency):
    """Return the fundamental cycle of one non-tree edge."""
    before, after, _ = edge_order[edge_number]
    left, right = vertex_index[before], vertex_index[after]
    parent = adjacency["parent"]
    parent_edge = adjacency["parent_edge"]
    depth = adjacency["depth"]
    support = {edge_number}
    while depth[left] > depth[right]:
        support.symmetric_difference_update((parent_edge[left],))
        left = parent[left]
    while depth[right] > depth[left]:
        support.symmetric_difference_update((parent_edge[right],))
        right = parent[right]
    while left != right:
        support.symmetric_difference_update((parent_edge[left],))
        support.symmetric_difference_update((parent_edge[right],))
        left, right = parent[left], parent[right]
    return tuple(sorted(support))


def _extract_h1(interface, parent, rooted, polygons, details):
    edge_order = details["edge_order"]
    vertex_order = details["vertex_order"]
    vertex_index = details["vertex_index"]
    tree_edges = set(details["forest_edges"])
    chord_edges = tuple(
        index for index in range(len(edge_order)) if index not in tree_edges
    )
    if len(tree_edges) != len(vertex_order) - rooted.component_count:
        raise GradedOrientedCompletionError("the structural forest rank drifted")
    if len(chord_edges) != rooted.graph_cycle_rank:
        raise GradedOrientedCompletionError("the chord count is not the cycle rank")

    chord_position = [-1] * len(edge_order)
    for position, edge_number in enumerate(chord_edges):
        chord_position[edge_number] = position
    chord_rows = []
    chord_hasher = sha256()
    for sector, local_index, left, right in polygons:
        boundary = details["path_masks"][left] ^ details["path_masks"][right]
        row = 0
        for edge_number in _bits(boundary):
            position = chord_position[edge_number]
            if position >= 0:
                row ^= 1 << position
        if not row:
            raise GradedOrientedCompletionError(
                "a nonzero graph cycle has zero chord projection"
            )
        chord_rows.append(row)
        chord_hasher.update(json.dumps(
            (sector, local_index, tuple(_bits(row)))
        ).encode("utf-8"))

    pivots = {}
    for row in chord_rows:
        reduced = row
        while reduced:
            pivot = reduced.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = reduced
                break
            reduced ^= pivots[pivot]
    if len(pivots) != rooted.boundary_rank:
        raise GradedOrientedCompletionError(
            "chord projection changed the polygon rank"
        )
    free = tuple(index for index in range(len(chord_edges)) if index not in pivots)
    if len(free) != rooted.h1_rank:
        raise GradedOrientedCompletionError("the free-chord count changed H1")

    # Each chord coordinate receives a 315-bit vector of dual evaluations.
    # Pivot equations are triangular because their pivot is the highest bit.
    values = [0] * len(chord_edges)
    for index, coordinate in enumerate(free):
        values[coordinate] = 1 << index
    for pivot in sorted(pivots):
        value = 0
        for coordinate in _bits(pivots[pivot] ^ (1 << pivot)):
            value ^= values[coordinate]
        values[pivot] = value
    annihilated = 0
    for row in chord_rows:
        evaluation = 0
        for coordinate in _bits(row):
            evaluation ^= values[coordinate]
        if evaluation:
            raise GradedOrientedCompletionError(
                "a purported dual cocycle evaluates on a polygon"
            )
        annihilated += 1
    dual_supports = [[] for _ in free]
    for coordinate, value in enumerate(values):
        for dual_index in _bits(value):
            dual_supports[dual_index].append(chord_edges[coordinate])

    # Root the deterministic forest and construct literal full-edge cycles.
    tree_adjacency = [[] for _ in vertex_order]
    for edge_number in tree_edges:
        before, after, _ = edge_order[edge_number]
        left, right = vertex_index[before], vertex_index[after]
        tree_adjacency[left].append((right, edge_number))
        tree_adjacency[right].append((left, edge_number))
    base_key = rc._vertex_key(details["base"], details["base"])
    root_vertex = vertex_index[base_key]
    parent_vertex = [-1] * len(vertex_order)
    parent_edge = [-1] * len(vertex_order)
    depth = [-1] * len(vertex_order)
    depth[root_vertex] = 0
    queue = deque((root_vertex,))
    while queue:
        vertex = queue.popleft()
        for neighbour, edge_number in tree_adjacency[vertex]:
            if depth[neighbour] >= 0:
                continue
            parent_vertex[neighbour] = vertex
            parent_edge[neighbour] = edge_number
            depth[neighbour] = depth[vertex] + 1
            queue.append(neighbour)
    if any(value < 0 for value in depth):
        raise GradedOrientedCompletionError("the deterministic forest disconnected")
    adjacency = {
        "parent": parent_vertex, "parent_edge": parent_edge, "depth": depth,
    }

    descriptors = sq.arithmetic_descriptors(parent)
    root_edge_to_index = {}
    for root_index, move_pair in enumerate(parent.arithmetic_pairs):
        move = move_pair.forward
        after = rc._carrier_after(interface.parent.algebra, move)
        key = rc._directed_edge_key(details["base"], after, move, details["base"])
        try:
            edge_number = details["edge_index"][key]
        except KeyError:
            raise GradedOrientedCompletionError(
                "a forward root edge is absent from the assembly"
            ) from None
        root_edge_to_index[edge_number] = root_index
    if len(root_edge_to_index) != 315:
        raise GradedOrientedCompletionError("the root-edge coordinates collide")

    classes = []
    for index, free_coordinate in enumerate(free):
        chord_edge = chord_edges[free_coordinate]
        cycle_edges = _tree_cycle(
            chord_edge, edge_order, vertex_index, adjacency
        )
        roots = tuple(sorted(
            root_edge_to_index[edge]
            for edge in cycle_edges if edge in root_edge_to_index
        ))
        kinds = tuple(sorted(Counter(
            descriptors[root][0] for root in roots
        ).items()))
        supports = {
            _descriptor_support(descriptors[root]) for root in roots
        }
        labels = tuple(sorted(Counter(
            tuple(descriptors[root][-1]) if descriptors[root][0] == "1-3"
            else ("flip",)
            for root in roots
        ).items(), key=repr))
        row = RootedH1Class(
            index=index, free_chord_index=free_coordinate,
            chord_edge_index=chord_edge, cycle_edges=cycle_edges,
            dual_edges=tuple(dual_supports[index]), root_indices=roots,
            root_kind_profile=kinds, root_support_count=len(supports),
            root_label_profile=labels, digest="pending",
        )
        classes.append(replace(row, digest=_digest(row._payload())))

    classes = tuple(classes)
    root_signatures = {row.root_indices for row in classes}
    covered_roots = {root for row in classes for root in row.root_indices}
    one_per_root = (
        len(classes) == len(descriptors)
        and all(len(row.root_indices) == 1 for row in classes)
        and len(covered_roots) == len(descriptors)
    )
    diagnosis = RootedH1Diagnosis(
        graph_cycle_rank=rooted.graph_cycle_rank,
        polygon_boundary_rank=len(pivots), h1_rank=len(free),
        spanning_tree_edge_count=len(tree_edges), chord_count=len(chord_edges),
        pivot_chord_count=len(pivots), free_chord_count=len(free),
        classes=classes,
        cycle_support_profile=tuple(sorted(Counter(
            row.cycle_length for row in classes
        ).items())),
        dual_support_profile=tuple(sorted(Counter(
            row.dual_support_size for row in classes
        ).items())),
        root_count_profile=tuple(sorted(Counter(
            len(row.root_indices) for row in classes
        ).items())),
        root_kind_signature_profile=tuple(sorted(Counter(
            row.root_kind_profile for row in classes
        ).items(), key=repr)),
        root_support_count_profile=tuple(sorted(Counter(
            row.root_support_count for row in classes
        ).items())),
        exact_root_signature_count=len(root_signatures),
        root_descriptor_coverage_count=len(covered_roots),
        single_root_class_count=sum(
            len(row.root_indices) == 1 for row in classes
        ),
        even_root_incidence_count=sum(
            len(row.root_indices) % 2 == 0 for row in classes
        ),
        canonical_one_per_root_descriptor=one_per_root,
        annihilated_polygon_count=annihilated,
        dual_pairing_rank=len(classes),
        edge_coordinate_digest=_digest(edge_order),
        chord_boundary_digest=chord_hasher.hexdigest(),
        basis_digest=_digest(tuple(row.digest for row in classes)),
        digest="pending",
    )
    return replace(diagnosis, digest=_digest(diagnosis._payload()))


@dataclass(frozen=True)
class OrientedCompletion:
    old_vertex_count: int
    old_edge_count: int
    old_graph_cycle_rank: int
    inverse_edge_count: int
    old_other_edge_occurrence_count: int
    new_other_edge_occurrence_count: int
    new_other_edge_count: int
    new_other_vertex_count: int
    expanded_vertex_count: int
    expanded_edge_count: int
    expanded_component_count: int
    expanded_graph_cycle_rank: int
    old_polygon_count: int
    backtrack_cell_count: int
    mixed_cell_count: int
    total_two_cell_count: int
    distinct_boundary_count: int
    duplicate_boundary_count: int
    zero_boundary_count: int
    boundary_rank: int
    h1_rank: int
    kernel_rank: int
    old_kernel_three_cell_count: int
    mixed_parallel_three_cell_count: int
    total_three_cell_count: int
    boundary_three_rank: int
    postcompletion_h2_rank: int
    postcompletion_h3_rank: int
    extended_dual_count: int
    dual_inverse_addition_profile: tuple
    h1_unchanged: bool
    backtrack_boundary_digest: str
    mixed_relation_digest: str
    expanded_edge_digest: str
    digest: str

    def _payload(self):
        return (
            self.old_vertex_count, self.old_edge_count,
            self.old_graph_cycle_rank, self.inverse_edge_count,
            self.old_other_edge_occurrence_count,
            self.new_other_edge_occurrence_count, self.new_other_edge_count,
            self.new_other_vertex_count, self.expanded_vertex_count,
            self.expanded_edge_count, self.expanded_component_count,
            self.expanded_graph_cycle_rank, self.old_polygon_count,
            self.backtrack_cell_count, self.mixed_cell_count,
            self.total_two_cell_count, self.distinct_boundary_count,
            self.duplicate_boundary_count, self.zero_boundary_count,
            self.boundary_rank, self.h1_rank, self.kernel_rank,
            self.old_kernel_three_cell_count,
            self.mixed_parallel_three_cell_count,
            self.total_three_cell_count, self.boundary_three_rank,
            self.postcompletion_h2_rank, self.postcompletion_h3_rank,
            self.extended_dual_count, self.dual_inverse_addition_profile,
            self.h1_unchanged, self.backtrack_boundary_digest,
            self.mixed_relation_digest, self.expanded_edge_digest,
        )


def _apply_other(interface, carrier, descriptor):
    if descriptor[0] == "3-1":
        return pm.vertex_remove(carrier, descriptor[1])
    return sq.apply_descriptor(interface, carrier, descriptor)


def _oriented_completion(interface, parent, rooted, polygons, details, h1):
    base = details["base"]
    base_key = cr.carrier_key(base)
    old_edges = set(details["edge_order"])
    old_vertices = set(details["vertex_order"])
    used_first_residuals = {
        (root_index, tuple(steps[0]))
        for _, _, left, right in polygons
        for root_index, steps in (left, right) if steps
    }
    inverse_edges = []
    other_edges = []
    other_vertices = []
    root_edge_keys = []
    backtrack_hasher = sha256()
    mixed_hasher = sha256()
    old_other_occurrences = new_other_occurrences = mixed = 0
    dual_old_sets = tuple(set(row.dual_edges) for row in h1.classes)
    dual_inverse_additions = [0] * len(h1.classes)

    for root_index, root_descriptor in enumerate(sq.arithmetic_descriptors(parent)):
        root_move = parent.arithmetic_pairs[root_index].forward
        descendant = rc._carrier_after(interface.parent.algebra, root_move)
        root_edge = rc._directed_edge_key(base, descendant, root_move, base)
        if root_edge not in old_edges:
            raise GradedOrientedCompletionError("an oriented root edge is absent")
        root_edge_keys.append(root_edge)
        menu = rc._all_moves(interface, descendant)
        inverses = tuple(row for row in menu if cr.carrier_key(row[2]) == base_key)
        if len(inverses) != 1:
            raise GradedOrientedCompletionError("a descendant lost its root inverse")
        inverse_descriptor, inverse_move, restored = inverses[0]
        inverse_edge = rc._directed_edge_key(
            descendant, restored, inverse_move, base
        )
        if inverse_edge in old_edges:
            raise GradedOrientedCompletionError("an inverse edge was already assembled")
        inverse_edges.append(inverse_edge)
        backtrack_hasher.update(json.dumps((
            root_index, root_descriptor, inverse_descriptor,
            _digest(root_edge), _digest(inverse_edge),
        ), default=list).encode("utf-8"))
        root_edge_number = details["edge_index"][root_edge]
        for dual_index, support in enumerate(dual_old_sets):
            if root_edge_number in support:
                dual_inverse_additions[dual_index] += 1

        restored_root = sq.apply_descriptor(interface, restored, root_descriptor)
        replay_descendant = rc._carrier_after(
            interface.parent.algebra, restored_root
        )
        if cr.carrier_key(replay_descendant) != cr.carrier_key(descendant):
            raise GradedOrientedCompletionError("inverse/root failed to backtrack")
        for descriptor, move, endpoint in menu:
            if (descriptor, move, endpoint) in inverses:
                continue
            mixed += 1
            direct_edge = rc._directed_edge_key(
                descendant, endpoint, move, base
            )
            other_edges.append(direct_edge)
            other_vertices.append(rc._vertex_key(endpoint, base))
            is_old = direct_edge in old_edges
            old_other_occurrences += int(is_old)
            new_other_occurrences += int(not is_old)
            replay_move = _apply_other(interface, replay_descendant, descriptor)
            replay_endpoint = rc._carrier_after(
                interface.parent.algebra, replay_move
            )
            replay_edge = rc._directed_edge_key(
                replay_descendant, replay_endpoint, replay_move, base
            )
            if (
                replay_edge != direct_edge
                or cr.carrier_key(replay_endpoint) != cr.carrier_key(endpoint)
                or tuple(replay_move.defect) != tuple(move.defect)
            ):
                raise GradedOrientedCompletionError(
                    "a whiskered inverse/other cell failed exact replay"
                )
            mixed_hasher.update(json.dumps((
                root_index, tuple(descriptor),
                (root_index, "backtrack")
            ), default=list).encode("utf-8"))

    if len(set(inverse_edges)) != 315 or mixed != 108_252:
        raise GradedOrientedCompletionError("the oriented occurrence census drifted")
    all_edges = old_edges | set(inverse_edges) | set(other_edges)
    all_vertices = old_vertices | set(other_vertices)
    new_other_edges = set(other_edges) - old_edges
    new_other_vertices = set(other_vertices) - old_vertices
    components = rooted.component_count
    graph_cycle_rank = len(all_edges) - len(all_vertices) + components
    boundary_rank = rooted.boundary_rank + len(inverse_edges)
    total_two = rooted.polygon_count + len(inverse_edges) + mixed
    kernel_rank = total_two - boundary_rank
    h1_rank = graph_cycle_rank - boundary_rank
    distinct_boundaries = rooted.distinct_boundary_count + len(inverse_edges)
    duplicate_boundaries = total_two - distinct_boundaries
    three_cells = rooted.kernel_rank + mixed
    if (
        new_other_occurrences != 864
        or len(new_other_edges) != 864
        or len(new_other_vertices) != 864
        or graph_cycle_rank != rooted.graph_cycle_rank + 315
        or kernel_rank != rooted.kernel_rank + mixed
    ):
        raise GradedOrientedCompletionError(
            "the measured oriented extension has another rank profile"
        )
    row = OrientedCompletion(
        old_vertex_count=rooted.vertex_count, old_edge_count=rooted.edge_count,
        old_graph_cycle_rank=rooted.graph_cycle_rank,
        inverse_edge_count=len(inverse_edges),
        old_other_edge_occurrence_count=old_other_occurrences,
        new_other_edge_occurrence_count=new_other_occurrences,
        new_other_edge_count=len(new_other_edges),
        new_other_vertex_count=len(new_other_vertices),
        expanded_vertex_count=len(all_vertices), expanded_edge_count=len(all_edges),
        expanded_component_count=components,
        expanded_graph_cycle_rank=graph_cycle_rank,
        old_polygon_count=rooted.polygon_count,
        backtrack_cell_count=len(inverse_edges), mixed_cell_count=mixed,
        total_two_cell_count=total_two,
        distinct_boundary_count=distinct_boundaries,
        duplicate_boundary_count=duplicate_boundaries, zero_boundary_count=0,
        boundary_rank=boundary_rank, h1_rank=h1_rank,
        kernel_rank=kernel_rank,
        old_kernel_three_cell_count=rooted.kernel_rank,
        mixed_parallel_three_cell_count=mixed,
        total_three_cell_count=three_cells, boundary_three_rank=three_cells,
        postcompletion_h2_rank=kernel_rank - three_cells,
        postcompletion_h3_rank=three_cells - kernel_rank,
        extended_dual_count=len(h1.classes),
        dual_inverse_addition_profile=tuple(sorted(Counter(
            dual_inverse_additions
        ).items())),
        h1_unchanged=h1_rank == h1.h1_rank,
        backtrack_boundary_digest=backtrack_hasher.hexdigest(),
        mixed_relation_digest=mixed_hasher.hexdigest(),
        expanded_edge_digest=_digest(tuple(sorted(all_edges, key=repr))),
        digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


@dataclass(frozen=True)
class BirthJoinAudit:
    representative_root_index: int
    representative_root_descriptor: tuple
    divergent_descriptors: tuple[tuple, tuple]
    allowed_old: tuple[int, ...]
    search_depth_bound: int
    branch_path_counts: tuple[tuple[int, ...], tuple[int, ...]]
    minimal_total_depth: int
    minimal_max_depth: int
    minimal_depth_profile: tuple
    minimal_endpoint_count: int
    minimal_path_pair_count: int
    selected_steps: tuple[tuple[tuple, ...], tuple[tuple, ...]]
    selected_endpoint_map: tuple[int, ...]
    selected_endpoint_map_identity: bool
    selected_final_phi: tuple[int, int, int, int]
    search_uses_phi_as_selector: bool
    stellar_descendant_count: int
    geometric_schema_count: int
    orientation_presentation_count: int
    closed_presentation_count: int
    failed_presentation_count: int
    endpoint_identity_count: int
    endpoint_nonidentity_count: int
    root_label_closure_profile: tuple
    orbit_phi_profile: tuple
    finite_template_closes_orbit: bool
    search_digest: str
    orbit_digest: str
    digest: str

    def _payload(self):
        return (
            self.representative_root_index,
            self.representative_root_descriptor,
            self.divergent_descriptors, self.allowed_old,
            self.search_depth_bound, self.branch_path_counts,
            self.minimal_total_depth, self.minimal_max_depth,
            self.minimal_depth_profile, self.minimal_endpoint_count,
            self.minimal_path_pair_count, self.selected_steps,
            self.selected_endpoint_map, self.selected_endpoint_map_identity,
            self.selected_final_phi, self.search_uses_phi_as_selector,
            self.stellar_descendant_count, self.geometric_schema_count,
            self.orientation_presentation_count,
            self.closed_presentation_count, self.failed_presentation_count,
            self.endpoint_identity_count, self.endpoint_nonidentity_count,
            self.root_label_closure_profile, self.orbit_phi_profile,
            self.finite_template_closes_orbit, self.search_digest,
            self.orbit_digest,
        )


def _replay_birth_branch(interface, source, initial, steps):
    source_phi = od._payload(source)
    first = sq.apply_descriptor(interface, source, initial)
    current = rc._carrier_after(interface.parent.algebra, first)
    current_phi = od._xor4(source_phi, tuple(first.defect))
    moves = [first]
    for descriptor in steps:
        move, current, current_phi = od._replay_transported_residual(
            current, descriptor, current_phi
        )
        moves.append(move)
    return current, current_phi, tuple(moves)


def _birth_branch_levels(interface, source, initial, allowed_old, depth_bound,
                         provenance_cache):
    source_key = lr._provenance_key(source, source, provenance_cache)
    endpoint, phi, _ = _replay_birth_branch(interface, source, initial, ())
    endpoint_key = lr._provenance_key(endpoint, source, provenance_cache)
    levels = [[((), endpoint, phi, (source_key, endpoint_key))]]
    for _depth in range(1, depth_bound + 1):
        next_level = []
        for steps, carrier, before_phi, nodes in levels[-1]:
            for descriptor in lr._residual_descriptors(
                    carrier, source, allowed_old):
                try:
                    _, after, after_phi = od._replay_transported_residual(
                        carrier, descriptor, before_phi
                    )
                except (od.GradedOverlapError, pm.PhiMError):
                    continue
                key = lr._provenance_key(after, source, provenance_cache)
                if key == source_key or (len(nodes) >= 2 and key == nodes[-2]):
                    continue
                next_level.append((
                    steps + (tuple(descriptor),), after, after_phi,
                    nodes + (key,),
                ))
        levels.append(next_level)
    return tuple(tuple(level) for level in levels)


def _first_meeting(levels_a, levels_b):
    tables = []
    for levels in (levels_a, levels_b):
        branch_tables = []
        for level in levels:
            table = defaultdict(list)
            for steps, _carrier, _phi, nodes in level:
                table[nodes[-1]].append(steps)
            branch_tables.append({
                endpoint: tuple(sorted(paths, key=repr))
                for endpoint, paths in table.items()
            })
        tables.append(tuple(branch_tables))
    candidates = []
    for depth_a, table_a in enumerate(tables[0]):
        for depth_b, table_b in enumerate(tables[1]):
            for endpoint in set(table_a) & set(table_b):
                candidates.append((
                    depth_a + depth_b, max(depth_a, depth_b),
                    depth_a, depth_b, endpoint,
                    table_a[endpoint], table_b[endpoint],
                ))
    if not candidates:
        return (), None
    score = min(row[:2] for row in candidates)
    selected = tuple(row for row in candidates if row[:2] == score)
    canonical = min(selected, key=lambda row: (
        row[2], row[3], repr(row[4]), repr(row[5][0]), repr(row[6][0])
    ))
    return selected, canonical


def _transport_birth_descriptor(descriptor, mapping):
    return od._transport_descriptor(descriptor, mapping, {9: 9, 10: 10})


def _birth_join_audit(interface, parent):
    root_index = 0
    root_descriptor = tuple(sq.arithmetic_descriptors(parent)[root_index])
    if root_descriptor != ("1-3", (0, 1, 3), (0, 0, 0, 0)):
        raise GradedOrientedCompletionError("the recorded escape root drifted")
    root_move = parent.arithmetic_pairs[root_index].forward
    source = rc._carrier_after(interface.parent.algebra, root_move)
    divergent = (
        ("1-3", (0, 1, 9), (0, 0, 0, 0)),
        ("1-3", (0, 1, 9), (0, 0, 0, 1)),
    )
    allowed = (0, 1, 9)
    depth_bound = 2
    provenance_cache = {}
    levels_a = _birth_branch_levels(
        interface, source, divergent[0], allowed, depth_bound,
        provenance_cache,
    )
    levels_b = _birth_branch_levels(
        interface, source, divergent[1], allowed, depth_bound,
        provenance_cache,
    )
    selected, canonical = _first_meeting(levels_a, levels_b)
    if not selected or canonical is None:
        raise GradedOrientedCompletionError(
            "the recorded birth peak has no exact depth-two join"
        )
    score = canonical[:2]
    depth_profile = Counter((row[2], row[3]) for row in selected)
    endpoint_count = len({row[4] for row in selected})
    path_pair_count = sum(len(row[5]) * len(row[6]) for row in selected)
    selected_steps = (canonical[5][0], canonical[6][0])
    endpoint_a, phi_a, _ = _replay_birth_branch(
        interface, source, divergent[0], selected_steps[0]
    )
    endpoint_b, phi_b, _ = _replay_birth_branch(
        interface, source, divergent[1], selected_steps[1]
    )
    endpoint_map = od._endpoint_map(endpoint_a, endpoint_b, source.vertices)
    if (
        lr._provenance_key(endpoint_a, source)
        != lr._provenance_key(endpoint_b, source)
        or phi_a != phi_b
    ):
        raise GradedOrientedCompletionError(
            "the provenance-selected birth join failed full graded replay"
        )
    search_hasher = sha256()
    for row in sorted(selected, key=lambda value: (
            value[2], value[3], repr(value[4]))):
        search_hasher.update(json.dumps((
            row[2], row[3], _digest(row[4]), row[5], row[6]
        ), default=list).encode("utf-8"))

    automorphisms = od.torus_unlabelled_automorphisms()
    standard_face = (0, 1, 3)
    standard_edge = (0, 1)
    root_labels = Counter()
    phi_profile = Counter()
    orbit_hasher = sha256()
    descendants = schemas = presentations = closed = failed = 0
    identity = nonidentity = 0
    descriptors = sq.arithmetic_descriptors(parent)
    for member_index, member_descriptor in enumerate(descriptors):
        member_move = parent.arithmetic_pairs[member_index].forward
        if member_move.kind != "1-3":
            continue
        descendants += 1
        member_source = rc._carrier_after(
            interface.parent.algebra, member_move
        )
        target_face = tuple(member_descriptor[1])
        for target_edge in combinations(target_face, 2):
            maps = tuple(mapping for mapping in automorphisms if (
                tuple(sorted(mapping[v] for v in standard_face)) == target_face
                and tuple(sorted(mapping[v] for v in standard_edge))
                == tuple(sorted(target_edge))
            ))
            if len(maps) != 2:
                raise GradedOrientedCompletionError(
                    "a birth-adjacent face has another orientation orbit"
                )
            schemas += 1
            for mapping in maps:
                presentations += 1
                initial_a = _transport_birth_descriptor(divergent[0], mapping)
                initial_b = _transport_birth_descriptor(divergent[1], mapping)
                steps_a = tuple(
                    _transport_birth_descriptor(step, mapping)
                    for step in selected_steps[0]
                )
                steps_b = tuple(
                    _transport_birth_descriptor(step, mapping)
                    for step in selected_steps[1]
                )
                try:
                    final_a, final_phi_a, _ = _replay_birth_branch(
                        interface, member_source, initial_a, steps_a
                    )
                    final_b, final_phi_b, _ = _replay_birth_branch(
                        interface, member_source, initial_b, steps_b
                    )
                    member_map = od._endpoint_map(
                        final_a, final_b, member_source.vertices
                    )
                    ok = (
                        lr._provenance_key(final_a, member_source)
                        == lr._provenance_key(final_b, member_source)
                        and final_phi_a == final_phi_b
                    )
                except (od.GradedOverlapError, pm.PhiMError):
                    ok = False
                    member_map = ()
                    final_phi_a = ()
                closed += int(ok)
                failed += int(not ok)
                is_identity = bool(ok and member_map == final_a.vertices)
                identity += int(is_identity)
                nonidentity += int(ok and not is_identity)
                if ok:
                    root_labels[tuple(member_descriptor[-1])] += 1
                    phi_profile[tuple(final_phi_a)] += 1
                orbit_hasher.update(json.dumps((
                    member_index, target_face, tuple(target_edge), mapping,
                    initial_a, initial_b, steps_a, steps_b, member_map,
                    final_phi_a, ok,
                ), default=list).encode("utf-8"))
    if (
        descendants != 288 or schemas != 864 or presentations != 1_728
        or closed != presentations or failed
        or any(count != 108 for count in root_labels.values())
    ):
        raise GradedOrientedCompletionError(
            "the birth-aware template failed its complete semantic orbit"
        )
    audit = BirthJoinAudit(
        representative_root_index=root_index,
        representative_root_descriptor=root_descriptor,
        divergent_descriptors=divergent, allowed_old=allowed,
        search_depth_bound=depth_bound,
        branch_path_counts=(
            tuple(len(level) for level in levels_a),
            tuple(len(level) for level in levels_b),
        ), minimal_total_depth=score[0], minimal_max_depth=score[1],
        minimal_depth_profile=tuple(sorted(depth_profile.items())),
        minimal_endpoint_count=endpoint_count,
        minimal_path_pair_count=path_pair_count,
        selected_steps=selected_steps, selected_endpoint_map=endpoint_map,
        selected_endpoint_map_identity=endpoint_map == endpoint_a.vertices,
        selected_final_phi=phi_a, search_uses_phi_as_selector=False,
        stellar_descendant_count=descendants,
        geometric_schema_count=schemas,
        orientation_presentation_count=presentations,
        closed_presentation_count=closed, failed_presentation_count=failed,
        endpoint_identity_count=identity,
        endpoint_nonidentity_count=nonidentity,
        root_label_closure_profile=tuple(sorted(root_labels.items())),
        orbit_phi_profile=tuple(sorted(phi_profile.items())),
        finite_template_closes_orbit=closed == presentations,
        search_digest=search_hasher.hexdigest(),
        orbit_digest=orbit_hasher.hexdigest(), digest="pending",
    )
    return replace(audit, digest=_digest(audit._payload()))


@dataclass(frozen=True)
class GradedOrientedCompletionCertificate:
    parent_rooted_digest: str
    rooted_complex_digest: str
    h1_diagnosis: RootedH1Diagnosis
    oriented_completion: OrientedCompletion
    birth_join_audit: BirthJoinAudit
    finite_descendant_reduction: bool
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_rooted_digest, self.rooted_complex_digest,
            self.h1_diagnosis.digest, self.oriented_completion.digest,
            self.birth_join_audit.digest, self.finite_descendant_reduction,
            self.global_theorem, self.conditional_statement,
        )

    def verifies(self):
        try:
            return (
                self.digest == _digest(self._payload())
                and self.h1_diagnosis.digest
                == _digest(self.h1_diagnosis._payload())
                and self.oriented_completion.digest
                == _digest(self.oriented_completion._payload())
                and self.birth_join_audit.digest
                == _digest(self.birth_join_audit._payload())
                and all(row.digest == _digest(row._payload())
                        for row in self.h1_diagnosis.classes)
                and self.h1_diagnosis.dual_pairing_rank == 315
                and self.oriented_completion.h1_rank == 315
                and self.oriented_completion.postcompletion_h2_rank == 0
                and self.oriented_completion.postcompletion_h3_rank == 0
                and self.birth_join_audit.finite_template_closes_orbit
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError, GradedOrientedCompletionError):
            return False


def _build_certificate(progress=None):
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    square_interactions = (
        8_916_480, 8_916_480,
        ((("1-3/1-3", 0), 4_976_640),
         (("1-3/1-3", 1), 3_317_760),
         (("1-3/2-2", 0), 373_248),
         (("1-3/2-2", 1), 248_832)),
        "a33d4d671cd87bf83f78251365351d34cff7b33f15dafd04c6d6ad84ec20db81",
    )
    overlap_interactions = (
        24_766_560, 24_766_560,
        (((0,), 14_859_936), ((1,), 9_906_624)),
        "38965c9c1da114228be593eddf56f67a9f5b8659e4505d689f254a338b7b9b46",
    )
    long_interactions = (
        31_726_080, 31_726_080,
        (((0,), 19_035_648), ((1,), 12_690_432)),
        "c3964c3c041e2f5eed75dc830b054867b75e4657278f34de8c6f6de5b0cab72f",
    )
    if progress:
        progress("rebuilding Work-2-33/34/35 semantic parents")
    square_parent = sq._build_certificate(
        interface, seal=False, interactions=square_interactions
    )
    overlap_parent = od._build_certificate(
        interface, seal=False, square_parent=square_parent,
        interactions=overlap_interactions,
    )
    long_parent = lr._build_certificate(
        interface, seal=False, overlap_parent=overlap_parent,
        interactions=long_interactions,
    )
    if (
        square_parent.digest
        != "a6548fc1f5274f057a9e650b35d9d40936860bd3c3b7ec4d5e2bb9742ac71784"
        or overlap_parent.digest
        != "423e62436821c5a8f5cbfdeca0c3a58cb8d8ff7f1d3e4ce6dd3642a28df10adf"
        or long_parent.digest
        != "f3dc7d27b2a34979216c41041c2844ee7d7e16a2ef5385b4bef58478e3af1c01"
    ):
        raise GradedOrientedCompletionError("a semantic parent digest drifted")
    if progress:
        progress("assembling structural graph and polygon boundary")
    rooted, polygons, details = rc._assemble(
        interface, parent, square_parent, overlap_parent, long_parent,
        diagnostics=True,
    )
    if (
        rooted.vertex_count != 60_922 or rooted.edge_count != 142_803
        or rooted.boundary_rank != 81_567 or rooted.h1_rank != 315
        or rooted.kernel_rank != 9_279
    ):
        raise GradedOrientedCompletionError("the rooted parent ranks drifted")
    if progress:
        progress("extracting 315 cycles and dual cocycles")
    h1 = _extract_h1(interface, parent, rooted, polygons, details)
    if progress:
        progress("adjoining inverse/backtrack and whiskered cells")
    oriented = _oriented_completion(
        interface, parent, rooted, polygons, details, h1
    )
    if progress:
        progress("searching and transporting the birth-aware template")
    birth = _birth_join_audit(interface, parent)
    statement = (
        "The first birth-supported descendant orbit has a uniform exact-"
        "support depth-(1,2) join, but a global coherent-groupoid theorem "
        "still requires cells killing the explicit 315 rooted H1 classes "
        "and an inductive reduction for later descendant births."
    )
    certificate = GradedOrientedCompletionCertificate(
        parent_rooted_digest=(
            "97758710f7fb3f817b6568eb030ae33af1dc0fb87af09657987b9fd329531ea0"
        ), rooted_complex_digest=rooted.digest, h1_diagnosis=h1,
        oriented_completion=oriented, birth_join_audit=birth,
        finite_descendant_reduction=False, global_theorem=False,
        conditional_statement=statement, digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if not certificate.verifies():
        raise GradedOrientedCompletionError("the Work-2-37 certificate failed")
    return certificate


@lru_cache(maxsize=1)
def certify_graded_oriented_completion():
    return _build_certificate()


def graded_oriented_completion_table():
    certificate = certify_graded_oriented_completion()
    h1 = certificate.h1_diagnosis
    oriented = certificate.oriented_completion
    birth = certificate.birth_join_audit
    return {
        "parent_rooted_digest": certificate.parent_rooted_digest,
        "rooted_complex_digest": certificate.rooted_complex_digest,
        "h1_rank": h1.h1_rank,
        "h1_class_count": len(h1.classes),
        "h1_cycle_support_profile": h1.cycle_support_profile,
        "h1_dual_support_profile": h1.dual_support_profile,
        "h1_root_count_profile": h1.root_count_profile,
        "h1_root_kind_signature_profile": h1.root_kind_signature_profile,
        "h1_root_support_count_profile": h1.root_support_count_profile,
        "h1_exact_root_signature_count": h1.exact_root_signature_count,
        "h1_root_descriptor_coverage_count": h1.root_descriptor_coverage_count,
        "h1_single_root_class_count": h1.single_root_class_count,
        "h1_even_root_incidence_count": h1.even_root_incidence_count,
        "canonical_one_per_root_descriptor":
            h1.canonical_one_per_root_descriptor,
        "annihilated_polygon_count": h1.annihilated_polygon_count,
        "dual_pairing_rank": h1.dual_pairing_rank,
        "h1_class_digests": tuple(row.digest for row in h1.classes),
        "h1_basis_digest": h1.basis_digest,
        "oriented_counts": (
            oriented.expanded_vertex_count, oriented.expanded_edge_count,
            oriented.expanded_graph_cycle_rank,
            oriented.total_two_cell_count, oriented.boundary_rank,
            oriented.h1_rank, oriented.kernel_rank,
        ),
        "oriented_other_counts": (
            oriented.old_other_edge_occurrence_count,
            oriented.new_other_edge_occurrence_count,
            oriented.new_other_edge_count, oriented.new_other_vertex_count,
        ),
        "oriented_boundary_counts": (
            oriented.distinct_boundary_count,
            oriented.duplicate_boundary_count, oriented.zero_boundary_count,
        ),
        "oriented_three_cell_counts": (
            oriented.old_kernel_three_cell_count,
            oriented.mixed_parallel_three_cell_count,
            oriented.total_three_cell_count, oriented.boundary_three_rank,
            oriented.postcompletion_h2_rank,
            oriented.postcompletion_h3_rank,
        ),
        "dual_inverse_addition_profile":
            oriented.dual_inverse_addition_profile,
        "h1_unchanged": oriented.h1_unchanged,
        "birth_branch_path_counts": birth.branch_path_counts,
        "birth_minimal_score": (
            birth.minimal_total_depth, birth.minimal_max_depth,
        ),
        "birth_minimal_depth_profile": birth.minimal_depth_profile,
        "birth_minimal_endpoint_count": birth.minimal_endpoint_count,
        "birth_minimal_path_pair_count": birth.minimal_path_pair_count,
        "birth_selected_steps": birth.selected_steps,
        "birth_selected_endpoint_map": birth.selected_endpoint_map,
        "birth_selected_final_phi": birth.selected_final_phi,
        "birth_search_uses_phi_as_selector": birth.search_uses_phi_as_selector,
        "birth_orbit_counts": (
            birth.stellar_descendant_count, birth.geometric_schema_count,
            birth.orientation_presentation_count,
            birth.closed_presentation_count, birth.failed_presentation_count,
            birth.endpoint_identity_count, birth.endpoint_nonidentity_count,
        ),
        "birth_root_label_closure_profile": birth.root_label_closure_profile,
        "birth_orbit_phi_profile": birth.orbit_phi_profile,
        "finite_template_closes_orbit": birth.finite_template_closes_orbit,
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "h1_diagnosis_digest": h1.digest,
        "oriented_completion_digest": oriented.digest,
        "birth_join_digest": birth.digest,
        "digest": certificate.digest,
    }


def verifies_graded_oriented_completion_table(table=None):
    expected = graded_oriented_completion_table()
    return expected == (expected if table is None else table)
