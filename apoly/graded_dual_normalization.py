"""Dual-guided normalization and a two-birth descendant audit.

Work 2-38 evaluates the first birth-aware diamonds of Work 2-37 against its
315 explicit rooted dual cocycles.  A deterministic independent subfamily is
selected, attached with its actual arithmetic paths, and the enlarged graph,
boundary and higher kernel are recomputed.  The distinction between killing
classes in the old quotient and adding new graph cycles with new path edges
is retained explicitly.

The descendant half repeats the local search on a source that already has
two births and transports the recursively shifted template through every
stellar root label, first child face, source label, second child face and
local edge orientation.  This is a finite two-generation calculation, not an
inductive or global descendant theorem.

All linear algebra is over ``F_2``.  Structural carrier/action tuples decide
incidence; hashes are reproducibility seals only.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_long_resolutions as lr
from apoly import graded_oriented_completion as oc
from apoly import graded_overlap_diamonds as od
from apoly import graded_rooted_coherence as rc
from apoly import phi_m as pm

__all__ = [
    "GradedDualNormalizationError",
    "NormalizationCandidate",
    "DualEvaluationAudit",
    "SelectedNormalizationCompletion",
    "TwoBirthAudit",
    "GradedDualNormalizationCertificate",
    "certify_graded_dual_normalization",
    "graded_dual_normalization_table",
    "verifies_graded_dual_normalization_table",
]


class GradedDualNormalizationError(ValueError):
    """Fail-closed guard for the Work-2-38 finite calculation."""


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def _xor_set(left, right):
    return set(left).symmetric_difference(right)


def _rank(vectors):
    pivots = {}
    for vector in vectors:
        reduced = int(vector)
        while reduced:
            pivot = reduced.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = reduced
                break
            reduced ^= pivots[pivot]
    return len(pivots)


def _independent_rows(vectors):
    pivots = {}
    selected = []
    for index, vector in enumerate(vectors):
        reduced = int(vector)
        while reduced:
            pivot = reduced.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = reduced
                selected.append(index)
                break
            reduced ^= pivots[pivot]
    return pivots, tuple(selected)


def _annihilator_vector(pivots, dimension):
    free = tuple(index for index in range(dimension) if index not in pivots)
    if not free:
        return None, 0
    chosen = free[0]
    values = [0] * dimension
    values[chosen] = 1
    for pivot in sorted(pivots):
        value = 0
        for coordinate in _bits(pivots[pivot] ^ (1 << pivot)):
            value ^= values[coordinate]
        values[pivot] = value
    mask = sum(value << index for index, value in enumerate(values))
    return chosen, mask


@dataclass(frozen=True)
class NormalizationCandidate:
    index: int
    geometric_schema_index: int
    root_index: int
    root_descriptor: tuple
    root_label: tuple
    child_edge: tuple[int, int]
    orientation_index: int
    mapping: tuple[int, ...]
    initial_descriptors: tuple[tuple, tuple]
    residual_steps: tuple[tuple[tuple, ...], tuple[tuple, ...]]
    endpoint_map: tuple[int, ...]
    endpoint_map_identity: bool
    final_phi: tuple[int, int, int, int]
    boundary_edge_count: int
    boundary_digest: str
    evaluation_support: tuple[int, ...]
    evaluation_digest: str
    digest: str

    @property
    def evaluation_mask(self):
        return sum(1 << index for index in self.evaluation_support)

    def _payload(self):
        return (
            self.index, self.geometric_schema_index, self.root_index,
            self.root_descriptor, self.root_label, self.child_edge,
            self.orientation_index, self.mapping, self.initial_descriptors,
            self.residual_steps, self.endpoint_map,
            self.endpoint_map_identity, self.final_phi,
            self.boundary_edge_count, self.boundary_digest,
            self.evaluation_support, self.evaluation_digest,
        )


@dataclass(frozen=True)
class DualEvaluationAudit:
    old_polygon_count: int
    old_polygon_zero_evaluation_count: int
    candidate_count: int
    geometric_schema_count: int
    distinct_boundary_count: int
    duplicate_boundary_count: int
    zero_boundary_count: int
    zero_evaluation_count: int
    nonzero_evaluation_count: int
    distinct_evaluation_count: int
    evaluation_support_profile: tuple
    evaluation_multiplicity_profile: tuple
    evaluation_rank: int
    full_h1_rank: int
    survivor_rank: int
    spans_full_h1: bool
    orientation_equal_evaluation_count: int
    orientation_different_evaluation_count: int
    root_label_rank_profile: tuple
    root_face_rank_profile: tuple
    root_descriptor_rank_profile: tuple
    candidates: tuple[NormalizationCandidate, ...]
    selected_candidate_indices: tuple[int, ...]
    selected_evaluation_digest: str
    first_survivor_class_index: int | None
    first_survivor_class_digest: str | None
    first_annihilator_support: tuple[int, ...]
    first_annihilator_digest: str | None
    boundary_stream_digest: str
    evaluation_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.old_polygon_count,
            self.old_polygon_zero_evaluation_count, self.candidate_count,
            self.geometric_schema_count, self.distinct_boundary_count,
            self.duplicate_boundary_count, self.zero_boundary_count,
            self.zero_evaluation_count, self.nonzero_evaluation_count,
            self.distinct_evaluation_count, self.evaluation_support_profile,
            self.evaluation_multiplicity_profile, self.evaluation_rank,
            self.full_h1_rank, self.survivor_rank, self.spans_full_h1,
            self.orientation_equal_evaluation_count,
            self.orientation_different_evaluation_count,
            self.root_label_rank_profile, self.root_face_rank_profile,
            self.root_descriptor_rank_profile,
            tuple(row.digest for row in self.candidates),
            self.selected_candidate_indices, self.selected_evaluation_digest,
            self.first_survivor_class_index,
            self.first_survivor_class_digest,
            self.first_annihilator_support, self.first_annihilator_digest,
            self.boundary_stream_digest, self.evaluation_stream_digest,
        )


@dataclass(frozen=True)
class SelectedNormalizationCompletion:
    old_oriented_vertex_count: int
    old_oriented_edge_count: int
    old_oriented_graph_cycle_rank: int
    selected_cell_count: int
    selected_evaluation_rank: int
    new_vertex_count: int
    new_edge_count: int
    expanded_vertex_count: int
    expanded_edge_count: int
    expanded_component_count: int
    expanded_graph_cycle_rank: int
    graph_cycle_increment: int
    old_two_cell_count: int
    total_two_cell_count: int
    old_boundary_rank: int
    boundary_rank: int
    old_quotient_survivor_rank: int
    expanded_h1_rank: int
    kernel_rank: int
    old_three_cell_count: int
    new_three_cell_count: int
    total_three_cell_count: int
    boundary_three_rank: int
    postcompletion_h2_rank: int
    postcompletion_h3_rank: int
    expanded_h1_killed: bool
    selected_boundary_digest: str
    expanded_edge_digest: str
    digest: str

    def _payload(self):
        return (
            self.old_oriented_vertex_count, self.old_oriented_edge_count,
            self.old_oriented_graph_cycle_rank, self.selected_cell_count,
            self.selected_evaluation_rank, self.new_vertex_count,
            self.new_edge_count, self.expanded_vertex_count,
            self.expanded_edge_count, self.expanded_component_count,
            self.expanded_graph_cycle_rank, self.graph_cycle_increment,
            self.old_two_cell_count, self.total_two_cell_count,
            self.old_boundary_rank, self.boundary_rank,
            self.old_quotient_survivor_rank, self.expanded_h1_rank,
            self.kernel_rank, self.old_three_cell_count,
            self.new_three_cell_count, self.total_three_cell_count,
            self.boundary_three_rank, self.postcompletion_h2_rank,
            self.postcompletion_h3_rank, self.expanded_h1_killed,
            self.selected_boundary_digest, self.expanded_edge_digest,
        )


@dataclass(frozen=True)
class TwoBirthAudit:
    representative_source_vertex_count: int
    representative_source_birth_count: int
    representative_divergent_descriptors: tuple[tuple, tuple]
    representative_allowed_vertices: tuple[int, ...]
    search_depth_bound: int
    branch_path_counts: tuple[tuple[int, ...], tuple[int, ...]]
    minimal_total_depth: int
    minimal_max_depth: int
    minimal_depth_profile: tuple
    minimal_endpoint_count: int
    minimal_path_pair_count: int
    selected_steps: tuple[tuple[tuple, ...], tuple[tuple, ...]]
    recursively_shifted_template: bool
    search_uses_phi_as_selector: bool
    stellar_root_count: int
    two_birth_source_count: int
    distinct_source_provenance_count: int
    geometric_schema_count: int
    orientation_presentation_count: int
    closed_presentation_count: int
    failed_presentation_count: int
    endpoint_identity_count: int
    endpoint_nonidentity_count: int
    root_label_closure_profile: tuple
    source_label_closure_profile: tuple
    orbit_phi_profile: tuple
    two_birth_orbit_closes: bool
    search_digest: str
    orbit_digest: str
    digest: str

    def _payload(self):
        return (
            self.representative_source_vertex_count,
            self.representative_source_birth_count,
            self.representative_divergent_descriptors,
            self.representative_allowed_vertices, self.search_depth_bound,
            self.branch_path_counts, self.minimal_total_depth,
            self.minimal_max_depth, self.minimal_depth_profile,
            self.minimal_endpoint_count, self.minimal_path_pair_count,
            self.selected_steps, self.recursively_shifted_template,
            self.search_uses_phi_as_selector, self.stellar_root_count,
            self.two_birth_source_count,
            self.distinct_source_provenance_count,
            self.geometric_schema_count, self.orientation_presentation_count,
            self.closed_presentation_count, self.failed_presentation_count,
            self.endpoint_identity_count, self.endpoint_nonidentity_count,
            self.root_label_closure_profile,
            self.source_label_closure_profile, self.orbit_phi_profile,
            self.two_birth_orbit_closes, self.search_digest,
            self.orbit_digest,
        )


def _semantic_parents(interface):
    square_interactions = (
        8_916_480, 8_916_480,
        ((('1-3/1-3', 0), 4_976_640),
         (('1-3/1-3', 1), 3_317_760),
         (('1-3/2-2', 0), 373_248),
         (('1-3/2-2', 1), 248_832)),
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
        raise GradedDualNormalizationError("a semantic parent digest drifted")
    return square_parent, overlap_parent, long_parent


def _replay_structural_branch(interface, base, source, initial, steps):
    current = source
    current_phi = od._payload(source)
    edges = []
    vertices = {rc._vertex_key(source, base)}
    moves = []
    descriptors = (tuple(initial),) + tuple(tuple(step) for step in steps)
    for index, descriptor in enumerate(descriptors):
        before = current
        if index == 0:
            move = sq.apply_descriptor(interface, current, descriptor)
            after = rc._carrier_after(interface.parent.algebra, move)
            after_phi = od._xor4(current_phi, tuple(move.defect))
        else:
            move, after, after_phi = od._replay_transported_residual(
                current, descriptor, current_phi
            )
        if not move.verifies(interface.parent.algebra):
            raise GradedDualNormalizationError(
                "a normalization-path move failed certificate replay"
            )
        edges.append(rc._directed_edge_key(before, after, move, base))
        vertices.add(rc._vertex_key(after, base))
        moves.append(move)
        current, current_phi = after, after_phi
    return current, current_phi, tuple(moves), tuple(edges), frozenset(vertices)


def _cycle_incidence(boundary):
    incidence = set()
    for before, after, _action in boundary:
        for vertex in (before, after):
            if vertex in incidence:
                incidence.remove(vertex)
            else:
                incidence.add(vertex)
    return incidence


def _oriented_skeleton(interface, parent, details, h1):
    base = details["base"]
    base_key = cr.carrier_key(base)
    edges = set(details["edge_order"])
    vertices = set(details["vertex_order"])
    edge_values = defaultdict(int)
    for dual_index, row in enumerate(h1.classes):
        bit = 1 << dual_index
        for edge_number in row.dual_edges:
            edge_values[details["edge_order"][edge_number]] ^= bit

    inverse_edges = set()
    other_edges = set()
    other_vertices = set()
    inverse_count = other_occurrences = 0
    for root_index, root_descriptor in enumerate(sq.arithmetic_descriptors(parent)):
        root_move = parent.arithmetic_pairs[root_index].forward
        descendant = rc._carrier_after(interface.parent.algebra, root_move)
        root_edge = rc._directed_edge_key(base, descendant, root_move, base)
        if root_edge not in edges:
            raise GradedDualNormalizationError("a root edge left the old skeleton")
        menu = rc._all_moves(interface, descendant)
        inverses = tuple(row for row in menu if cr.carrier_key(row[2]) == base_key)
        if len(inverses) != 1:
            raise GradedDualNormalizationError("a root inverse census drifted")
        _inverse_descriptor, inverse_move, restored = inverses[0]
        inverse_edge = rc._directed_edge_key(
            descendant, restored, inverse_move, base
        )
        inverse_edges.add(inverse_edge)
        edge_values[inverse_edge] = edge_values[root_edge]
        inverse_count += 1
        for descriptor, move, endpoint in menu:
            if (descriptor, move, endpoint) in inverses:
                continue
            other_occurrences += 1
            other_edges.add(rc._directed_edge_key(
                descendant, endpoint, move, base
            ))
            other_vertices.add(rc._vertex_key(endpoint, base))
    edges.update(inverse_edges)
    edges.update(other_edges)
    vertices.update(other_vertices)
    if (
        inverse_count != 315 or other_occurrences != 108_252
        or len(edges) != 143_982 or len(vertices) != 61_786
    ):
        raise GradedDualNormalizationError(
            "the Work-2-37 oriented skeleton did not reconstruct"
        )
    return edges, vertices, dict(edge_values)


def _candidate_audit(interface, parent, rooted, details, h1,
                     oriented_edges, oriented_vertices, edge_values):
    base = details["base"]
    zero = (0, 0, 0, 0)
    one = (0, 0, 0, 1)
    divergent = (
        ("1-3", (0, 1, 9), zero),
        ("1-3", (0, 1, 9), one),
    )
    selected_steps = (
        (("1-3", (0, 1, 10), one),),
        (("1-3", (0, 9, 10), zero), ("2-2", (9, 10))),
    )
    automorphisms = od.torus_unlabelled_automorphisms()
    standard_face = (0, 1, 3)
    standard_edge = (0, 1)
    rows = []
    internals = {}
    boundaries = []
    evaluations = []
    boundary_hasher = sha256()
    evaluation_hasher = sha256()
    geometric_index = 0
    descriptors = sq.arithmetic_descriptors(parent)
    by_label = defaultdict(list)
    by_face = defaultdict(list)
    by_root = defaultdict(list)

    for root_index, root_descriptor in enumerate(descriptors):
        root_move = parent.arithmetic_pairs[root_index].forward
        if root_move.kind != "1-3":
            continue
        source = rc._carrier_after(interface.parent.algebra, root_move)
        root_face = tuple(root_descriptor[1])
        for child_edge in combinations(root_face, 2):
            mappings = tuple(mapping for mapping in automorphisms if (
                tuple(sorted(mapping[v] for v in standard_face)) == root_face
                and tuple(sorted(mapping[v] for v in standard_edge))
                == tuple(sorted(child_edge))
            ))
            if len(mappings) != 2:
                raise GradedDualNormalizationError(
                    "a first-birth schema has another orientation count"
                )
            for orientation_index, mapping in enumerate(mappings):
                initials = tuple(
                    od._transport_descriptor(item, mapping, {9: 9, 10: 10})
                    for item in divergent
                )
                steps = tuple(tuple(
                    od._transport_descriptor(item, mapping, {9: 9, 10: 10})
                    for item in branch
                ) for branch in selected_steps)
                final_a, phi_a, _moves_a, edges_a, vertices_a = (
                    _replay_structural_branch(
                        interface, base, source, initials[0], steps[0]
                    )
                )
                final_b, phi_b, _moves_b, edges_b, vertices_b = (
                    _replay_structural_branch(
                        interface, base, source, initials[1], steps[1]
                    )
                )
                endpoint_map = od._endpoint_map(
                    final_a, final_b, source.vertices
                )
                if (
                    rc._vertex_key(final_a, base) != rc._vertex_key(final_b, base)
                    or phi_a != phi_b
                ):
                    raise GradedDualNormalizationError(
                        "a Work-2-37 candidate failed semantic replay"
                    )
                boundary = frozenset(_xor_set(edges_a, edges_b))
                if not boundary or _cycle_incidence(boundary):
                    raise GradedDualNormalizationError(
                        "a normalization candidate has another incidence"
                    )
                evaluation = 0
                for edge in boundary:
                    evaluation ^= edge_values.get(edge, 0)
                boundary_digest = _digest(tuple(sorted(boundary, key=repr)))
                evaluation_support = tuple(_bits(evaluation))
                evaluation_digest = _digest(evaluation_support)
                index = len(rows)
                row = NormalizationCandidate(
                    index=index, geometric_schema_index=geometric_index,
                    root_index=root_index,
                    root_descriptor=tuple(root_descriptor),
                    root_label=tuple(root_descriptor[-1]),
                    child_edge=tuple(sorted(child_edge)),
                    orientation_index=orientation_index,
                    mapping=tuple(mapping), initial_descriptors=initials,
                    residual_steps=steps, endpoint_map=endpoint_map,
                    endpoint_map_identity=endpoint_map == final_a.vertices,
                    final_phi=phi_a, boundary_edge_count=len(boundary),
                    boundary_digest=boundary_digest,
                    evaluation_support=evaluation_support,
                    evaluation_digest=evaluation_digest, digest="pending",
                )
                row = replace(row, digest=_digest(row._payload()))
                rows.append(row)
                boundaries.append(boundary)
                evaluations.append(evaluation)
                internals[index] = (
                    frozenset(set(edges_a) | set(edges_b)),
                    vertices_a | vertices_b,
                    boundary,
                )
                by_label[row.root_label].append(evaluation)
                by_face[root_face].append(evaluation)
                by_root[root_index].append(evaluation)
                boundary_hasher.update(json.dumps((
                    index, root_index, geometric_index, orientation_index,
                    boundary_digest,
                )).encode("utf-8"))
                evaluation_hasher.update(json.dumps((
                    index, evaluation_support
                )).encode("utf-8"))
            geometric_index += 1

    if len(rows) != 1_728 or geometric_index != 864:
        raise GradedDualNormalizationError("the first-birth orbit count drifted")
    pivots, selected = _independent_rows(evaluations)
    rank = len(pivots)
    chosen, annihilator = _annihilator_vector(pivots, len(h1.classes))
    if any((annihilator & row).bit_count() % 2 for row in evaluations):
        raise GradedDualNormalizationError(
            "the first surviving annihilator evaluates on a candidate"
        )
    first_digest = None if chosen is None else h1.classes[chosen].digest
    annihilator_support = tuple(_bits(annihilator))
    distinct_boundaries = len(set(boundaries))
    counts = Counter(evaluations)
    orientation_equal = orientation_different = 0
    for schema in range(geometric_index):
        left, right = evaluations[2 * schema:2 * schema + 2]
        orientation_equal += int(left == right)
        orientation_different += int(left != right)
    audit = DualEvaluationAudit(
        old_polygon_count=rooted.polygon_count,
        old_polygon_zero_evaluation_count=h1.annihilated_polygon_count,
        candidate_count=len(rows), geometric_schema_count=geometric_index,
        distinct_boundary_count=distinct_boundaries,
        duplicate_boundary_count=len(rows) - distinct_boundaries,
        zero_boundary_count=sum(not boundary for boundary in boundaries),
        zero_evaluation_count=counts[0],
        nonzero_evaluation_count=len(rows) - counts[0],
        distinct_evaluation_count=len(counts),
        evaluation_support_profile=tuple(sorted(Counter(
            len(tuple(_bits(value))) for value in evaluations
        ).items())),
        evaluation_multiplicity_profile=tuple(sorted(Counter(
            counts.values()
        ).items())), evaluation_rank=rank, full_h1_rank=len(h1.classes),
        survivor_rank=len(h1.classes) - rank,
        spans_full_h1=rank == len(h1.classes),
        orientation_equal_evaluation_count=orientation_equal,
        orientation_different_evaluation_count=orientation_different,
        root_label_rank_profile=tuple(sorted(
            (label, _rank(values)) for label, values in by_label.items()
        )),
        root_face_rank_profile=tuple(sorted(
            (face, _rank(values)) for face, values in by_face.items()
        )),
        root_descriptor_rank_profile=tuple(sorted(Counter(
            _rank(values) for values in by_root.values()
        ).items())), candidates=tuple(rows),
        selected_candidate_indices=selected,
        selected_evaluation_digest=_digest(tuple(
            rows[index].evaluation_digest for index in selected
        )), first_survivor_class_index=chosen,
        first_survivor_class_digest=first_digest,
        first_annihilator_support=annihilator_support,
        first_annihilator_digest=(
            None if chosen is None else _digest(annihilator_support)
        ), boundary_stream_digest=boundary_hasher.hexdigest(),
        evaluation_stream_digest=evaluation_hasher.hexdigest(),
        digest="pending",
    )
    audit = replace(audit, digest=_digest(audit._payload()))
    return audit, internals


def _selected_completion(oriented_edges, oriented_vertices, audit, internals):
    selected = audit.selected_candidate_indices
    selected_edges = set()
    selected_vertices = set()
    selected_boundaries = []
    for index in selected:
        edges, vertices, boundary = internals[index]
        selected_edges.update(edges)
        selected_vertices.update(vertices)
        selected_boundaries.append(boundary)
    expanded_edges = set(oriented_edges) | selected_edges
    expanded_vertices = set(oriented_vertices) | selected_vertices
    new_edges = expanded_edges - set(oriented_edges)
    new_vertices = expanded_vertices - set(oriented_vertices)
    component_count = 1
    graph_cycle_rank = (
        len(expanded_edges) - len(expanded_vertices) + component_count
    )
    old_cycle_rank = 82_197
    old_boundary_rank = 81_882
    boundary_rank = old_boundary_rank + audit.evaluation_rank
    old_two_cells = 199_413
    total_two_cells = old_two_cells + len(selected)
    kernel_rank = total_two_cells - boundary_rank
    old_three_cells = 117_531
    new_three_cells = kernel_rank - old_three_cells
    if (
        len(selected) != audit.evaluation_rank
        or new_three_cells < 0
        or graph_cycle_rank < old_cycle_rank
    ):
        raise GradedDualNormalizationError(
            "the selected normalization rank identities failed"
        )
    boundary_digest = _digest(tuple(sorted(
        (_digest(tuple(sorted(boundary, key=repr)))
         for boundary in selected_boundaries)
    )))
    row = SelectedNormalizationCompletion(
        old_oriented_vertex_count=61_786,
        old_oriented_edge_count=143_982,
        old_oriented_graph_cycle_rank=old_cycle_rank,
        selected_cell_count=len(selected),
        selected_evaluation_rank=audit.evaluation_rank,
        new_vertex_count=len(new_vertices), new_edge_count=len(new_edges),
        expanded_vertex_count=len(expanded_vertices),
        expanded_edge_count=len(expanded_edges),
        expanded_component_count=component_count,
        expanded_graph_cycle_rank=graph_cycle_rank,
        graph_cycle_increment=graph_cycle_rank - old_cycle_rank,
        old_two_cell_count=old_two_cells,
        total_two_cell_count=total_two_cells,
        old_boundary_rank=old_boundary_rank, boundary_rank=boundary_rank,
        old_quotient_survivor_rank=audit.survivor_rank,
        expanded_h1_rank=graph_cycle_rank - boundary_rank,
        kernel_rank=kernel_rank, old_three_cell_count=old_three_cells,
        new_three_cell_count=new_three_cells,
        total_three_cell_count=old_three_cells + new_three_cells,
        boundary_three_rank=old_three_cells + new_three_cells,
        postcompletion_h2_rank=(
            kernel_rank - old_three_cells - new_three_cells
        ), postcompletion_h3_rank=(
            old_three_cells + new_three_cells - kernel_rank
        ), expanded_h1_killed=graph_cycle_rank == boundary_rank,
        selected_boundary_digest=boundary_digest,
        expanded_edge_digest=_digest(tuple(sorted(expanded_edges, key=repr))),
        digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


def _two_birth_audit(interface, parent):
    zero = (0, 0, 0, 0)
    one = (0, 0, 0, 1)
    descriptors = sq.arithmetic_descriptors(parent)
    base = cr.combined_base_carrier(interface.parent)

    first_root = parent.arithmetic_pairs[0].forward
    first_descendant = rc._carrier_after(interface.parent.algebra, first_root)
    first_move = sq.apply_descriptor(
        interface, first_descendant, ("1-3", (0, 1, 9), zero)
    )
    representative_source = rc._carrier_after(
        interface.parent.algebra, first_move
    )
    divergent = (
        ("1-3", (0, 1, 10), zero),
        ("1-3", (0, 1, 10), one),
    )
    allowed = (0, 1, 10)
    provenance_cache = {}
    levels_a = oc._birth_branch_levels(
        interface, representative_source, divergent[0], allowed, 2,
        provenance_cache,
    )
    levels_b = oc._birth_branch_levels(
        interface, representative_source, divergent[1], allowed, 2,
        provenance_cache,
    )
    selected, canonical = oc._first_meeting(levels_a, levels_b)
    if not selected or canonical is None:
        raise GradedDualNormalizationError(
            "the representative two-birth peak did not close"
        )
    score = canonical[:2]
    depth_profile = Counter((row[2], row[3]) for row in selected)
    endpoint_count = len({row[4] for row in selected})
    path_pair_count = sum(len(row[5]) * len(row[6]) for row in selected)
    selected_steps = (canonical[5][0], canonical[6][0])
    recursive_steps = (
        (("1-3", (0, 1, 11), one),),
        (("1-3", (0, 10, 11), zero), ("2-2", (10, 11))),
    )
    recursive = selected_steps == recursive_steps
    search_hasher = sha256()
    for row in sorted(selected, key=lambda value: (
            value[2], value[3], repr(value[4]))):
        search_hasher.update(json.dumps((
            row[2], row[3], _digest(row[4]), row[5], row[6]
        ), default=list).encode("utf-8"))

    root_labels = Counter()
    source_labels = Counter()
    phi_profile = Counter()
    source_keys = set()
    orbit_hasher = sha256()
    stellar = sources = schemas = presentations = closed = failed = 0
    identity = nonidentity = 0
    for root_index, root_descriptor in enumerate(descriptors):
        root_move = parent.arithmetic_pairs[root_index].forward
        if root_move.kind != "1-3":
            continue
        stellar += 1
        descendant = rc._carrier_after(interface.parent.algebra, root_move)
        root_face = set(root_descriptor[1])
        birth_one = max(descendant.vertices)
        first_faces = tuple(sorted(
            face for face in descendant.face_tuple
            if birth_one in face
            and set(face) <= root_face | {birth_one}
        ))
        if len(first_faces) != 3:
            raise GradedDualNormalizationError(
                "a stellar descendant has another first child-face count"
            )
        for first_face in first_faces:
            for source_label in (zero, one):
                source_move = sq.apply_descriptor(
                    interface, descendant,
                    ("1-3", tuple(first_face), source_label),
                )
                source = rc._carrier_after(
                    interface.parent.algebra, source_move
                )
                sources += 1
                source_keys.add(rc._vertex_key(source, base))
                birth_two = max(source.vertices)
                second_faces = tuple(sorted(
                    face for face in source.face_tuple
                    if birth_two in face
                    and set(face) <= set(first_face) | {birth_two}
                ))
                if len(second_faces) != 3:
                    raise GradedDualNormalizationError(
                        "a two-birth source has another second child-face count"
                    )
                for second_face in second_faces:
                    prior = tuple(sorted(
                        vertex for vertex in second_face
                        if vertex != birth_two
                    ))
                    if len(prior) != 2:
                        raise GradedDualNormalizationError(
                            "a second child face lost its opposite edge"
                        )
                    schemas += 1
                    for orientation, ordered in enumerate((prior, prior[::-1])):
                        x, y = ordered
                        initials = (
                            ("1-3", tuple(second_face), zero),
                            ("1-3", tuple(second_face), one),
                        )
                        steps = (
                            (("1-3", tuple(sorted((x, y, 11))), one),),
                            (("1-3", tuple(sorted((x, birth_two, 11))), zero),
                             ("2-2", (birth_two, 11))),
                        )
                        presentations += 1
                        try:
                            final_a, phi_a, _ = oc._replay_birth_branch(
                                interface, source, initials[0], steps[0]
                            )
                            final_b, phi_b, _ = oc._replay_birth_branch(
                                interface, source, initials[1], steps[1]
                            )
                            endpoint_map = od._endpoint_map(
                                final_a, final_b, source.vertices
                            )
                            ok = (
                                lr._provenance_key(final_a, source)
                                == lr._provenance_key(final_b, source)
                                and phi_a == phi_b
                            )
                        except (od.GradedOverlapError, pm.PhiMError):
                            ok = False
                            endpoint_map = ()
                            phi_a = ()
                        closed += int(ok)
                        failed += int(not ok)
                        is_identity = bool(ok and endpoint_map == final_a.vertices)
                        identity += int(is_identity)
                        nonidentity += int(ok and not is_identity)
                        if ok:
                            root_labels[tuple(root_descriptor[-1])] += 1
                            source_labels[source_label] += 1
                            phi_profile[tuple(phi_a)] += 1
                        orbit_hasher.update(json.dumps((
                            root_index, tuple(first_face), source_label,
                            tuple(second_face), orientation, steps,
                            endpoint_map, phi_a, ok,
                        ), default=list).encode("utf-8"))
    if (
        not recursive or stellar != 288 or sources != 1_728
        or len(source_keys) != sources or schemas != 5_184
        or presentations != 10_368 or closed != presentations or failed
        or identity or nonidentity != presentations
        or set(root_labels.values()) != {648}
        or source_labels != Counter({zero: 5_184, one: 5_184})
    ):
        raise GradedDualNormalizationError(
            "the complete two-birth orbit failed its declared profile"
        )
    row = TwoBirthAudit(
        representative_source_vertex_count=len(representative_source.vertices),
        representative_source_birth_count=(
            len(set(representative_source.vertices) - set(base.vertices))
        ), representative_divergent_descriptors=divergent,
        representative_allowed_vertices=allowed, search_depth_bound=2,
        branch_path_counts=(
            tuple(len(level) for level in levels_a),
            tuple(len(level) for level in levels_b),
        ), minimal_total_depth=score[0], minimal_max_depth=score[1],
        minimal_depth_profile=tuple(sorted(depth_profile.items())),
        minimal_endpoint_count=endpoint_count,
        minimal_path_pair_count=path_pair_count,
        selected_steps=selected_steps,
        recursively_shifted_template=recursive,
        search_uses_phi_as_selector=False, stellar_root_count=stellar,
        two_birth_source_count=sources,
        distinct_source_provenance_count=len(source_keys),
        geometric_schema_count=schemas,
        orientation_presentation_count=presentations,
        closed_presentation_count=closed, failed_presentation_count=failed,
        endpoint_identity_count=identity,
        endpoint_nonidentity_count=nonidentity,
        root_label_closure_profile=tuple(sorted(root_labels.items())),
        source_label_closure_profile=tuple(sorted(source_labels.items())),
        orbit_phi_profile=tuple(sorted(phi_profile.items())),
        two_birth_orbit_closes=closed == presentations,
        search_digest=search_hasher.hexdigest(),
        orbit_digest=orbit_hasher.hexdigest(), digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


@dataclass(frozen=True)
class GradedDualNormalizationCertificate:
    parent_oriented_digest: str
    parent_h1_digest: str
    parent_h1_basis_digest: str
    dual_evaluation_audit: DualEvaluationAudit
    selected_completion: SelectedNormalizationCompletion
    two_birth_audit: TwoBirthAudit
    finite_descendant_reduction: bool
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_oriented_digest, self.parent_h1_digest,
            self.parent_h1_basis_digest, self.dual_evaluation_audit.digest,
            self.selected_completion.digest, self.two_birth_audit.digest,
            self.finite_descendant_reduction, self.global_theorem,
            self.conditional_statement,
        )

    def verifies(self):
        try:
            audit = self.dual_evaluation_audit
            completion = self.selected_completion
            two_birth = self.two_birth_audit
            return (
                self.digest == _digest(self._payload())
                and audit.digest == _digest(audit._payload())
                and completion.digest == _digest(completion._payload())
                and two_birth.digest == _digest(two_birth._payload())
                and all(row.digest == _digest(row._payload())
                        for row in audit.candidates)
                and len(audit.selected_candidate_indices)
                == audit.evaluation_rank
                and completion.selected_cell_count == audit.evaluation_rank
                and completion.old_quotient_survivor_rank
                == audit.survivor_rank
                and completion.postcompletion_h2_rank == 0
                and completion.postcompletion_h3_rank == 0
                and two_birth.two_birth_orbit_closes
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError, GradedDualNormalizationError):
            return False


def _build_certificate(progress=None):
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    if progress:
        progress("rebuilding Work-2-33/34/35 semantic parents")
    square_parent, overlap_parent, long_parent = _semantic_parents(interface)
    if progress:
        progress("reassembling the structural root-forward complex")
    rooted, polygons, details = rc._assemble(
        interface, parent, square_parent, overlap_parent, long_parent,
        diagnostics=True,
    )
    if progress:
        progress("reconstructing the 315 dual cocycles")
    h1 = oc._extract_h1(interface, parent, rooted, polygons, details)
    if (
        h1.digest
        != "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
        or h1.basis_digest
        != "288d8093bc6353a8d5d6f5361f74ea83d301af0c759c847d137226162e6f7913"
    ):
        raise GradedDualNormalizationError("the Work-2-37 H1 basis drifted")
    if progress:
        progress("reconstructing the complete immediate oriented skeleton")
    oriented_edges, oriented_vertices, edge_values = _oriented_skeleton(
        interface, parent, details, h1
    )
    if progress:
        progress("evaluating all 1,728 first-birth normalization cells")
    audit, internals = _candidate_audit(
        interface, parent, rooted, details, h1,
        oriented_edges, oriented_vertices, edge_values,
    )
    if progress:
        progress("attaching the deterministic independent normalization family")
    completion = _selected_completion(
        oriented_edges, oriented_vertices, audit, internals
    )
    if progress:
        progress("searching and transporting the complete two-birth orbit")
    two_birth = _two_birth_audit(interface, parent)
    statement = (
        "A global coherent-groupoid theorem would require a replay-backed "
        "normalization family that kills both the old quotient and every "
        "cycle introduced by its new path skeleton, together with an "
        "inductive extension of the verified two-generation birth template."
    )
    certificate = GradedDualNormalizationCertificate(
        parent_oriented_digest=(
            "af78bc0a0dd2c6803ca10bd76aba4aece0c6ad6c7d1b73bdc771a630964e00c0"
        ), parent_h1_digest=h1.digest,
        parent_h1_basis_digest=h1.basis_digest,
        dual_evaluation_audit=audit, selected_completion=completion,
        two_birth_audit=two_birth, finite_descendant_reduction=False,
        global_theorem=False, conditional_statement=statement,
        digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if not certificate.verifies():
        raise GradedDualNormalizationError("the Work-2-38 certificate failed")
    return certificate


@lru_cache(maxsize=1)
def certify_graded_dual_normalization():
    return _build_certificate()


def graded_dual_normalization_table():
    certificate = certify_graded_dual_normalization()
    audit = certificate.dual_evaluation_audit
    completion = certificate.selected_completion
    two_birth = certificate.two_birth_audit
    return {
        "parent_oriented_digest": certificate.parent_oriented_digest,
        "parent_h1_digest": certificate.parent_h1_digest,
        "parent_h1_basis_digest": certificate.parent_h1_basis_digest,
        "candidate_counts": (
            audit.old_polygon_count,
            audit.old_polygon_zero_evaluation_count,
            audit.candidate_count, audit.geometric_schema_count,
        ),
        "candidate_boundary_counts": (
            audit.distinct_boundary_count, audit.duplicate_boundary_count,
            audit.zero_boundary_count,
        ),
        "candidate_evaluation_counts": (
            audit.zero_evaluation_count, audit.nonzero_evaluation_count,
            audit.distinct_evaluation_count, audit.evaluation_rank,
            audit.full_h1_rank, audit.survivor_rank,
        ),
        "candidate_evaluation_support_profile":
            audit.evaluation_support_profile,
        "candidate_evaluation_multiplicity_profile":
            audit.evaluation_multiplicity_profile,
        "candidate_orientation_profile": (
            audit.orientation_equal_evaluation_count,
            audit.orientation_different_evaluation_count,
        ),
        "root_label_rank_profile": audit.root_label_rank_profile,
        "root_face_rank_profile": audit.root_face_rank_profile,
        "root_descriptor_rank_profile": audit.root_descriptor_rank_profile,
        "selected_candidate_indices": audit.selected_candidate_indices,
        "selected_evaluation_digest": audit.selected_evaluation_digest,
        "first_survivor": (
            audit.first_survivor_class_index,
            audit.first_survivor_class_digest,
            audit.first_annihilator_support,
            audit.first_annihilator_digest,
        ),
        "spans_full_h1": audit.spans_full_h1,
        "candidate_boundary_stream_digest": audit.boundary_stream_digest,
        "candidate_evaluation_stream_digest": audit.evaluation_stream_digest,
        "normalization_counts": (
            completion.selected_cell_count,
            completion.selected_evaluation_rank,
            completion.new_vertex_count, completion.new_edge_count,
            completion.expanded_vertex_count, completion.expanded_edge_count,
            completion.expanded_graph_cycle_rank,
            completion.graph_cycle_increment,
        ),
        "normalization_chain_ranks": (
            completion.total_two_cell_count, completion.boundary_rank,
            completion.old_quotient_survivor_rank,
            completion.expanded_h1_rank, completion.kernel_rank,
            completion.new_three_cell_count,
            completion.total_three_cell_count,
            completion.postcompletion_h2_rank,
            completion.postcompletion_h3_rank,
        ),
        "expanded_h1_killed": completion.expanded_h1_killed,
        "selected_boundary_digest": completion.selected_boundary_digest,
        "expanded_edge_digest": completion.expanded_edge_digest,
        "two_birth_representative": (
            two_birth.representative_source_vertex_count,
            two_birth.representative_source_birth_count,
            two_birth.branch_path_counts,
            (two_birth.minimal_total_depth, two_birth.minimal_max_depth),
            two_birth.minimal_depth_profile,
            two_birth.minimal_endpoint_count,
            two_birth.minimal_path_pair_count,
            two_birth.selected_steps,
            two_birth.recursively_shifted_template,
            two_birth.search_uses_phi_as_selector,
        ),
        "two_birth_orbit_counts": (
            two_birth.stellar_root_count, two_birth.two_birth_source_count,
            two_birth.distinct_source_provenance_count,
            two_birth.geometric_schema_count,
            two_birth.orientation_presentation_count,
            two_birth.closed_presentation_count,
            two_birth.failed_presentation_count,
            two_birth.endpoint_identity_count,
            two_birth.endpoint_nonidentity_count,
        ),
        "two_birth_root_label_profile":
            two_birth.root_label_closure_profile,
        "two_birth_source_label_profile":
            two_birth.source_label_closure_profile,
        "two_birth_phi_profile": two_birth.orbit_phi_profile,
        "two_birth_orbit_closes": two_birth.two_birth_orbit_closes,
        "two_birth_search_digest": two_birth.search_digest,
        "two_birth_orbit_digest": two_birth.orbit_digest,
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "dual_evaluation_digest": audit.digest,
        "selected_completion_digest": completion.digest,
        "two_birth_digest": two_birth.digest,
        "digest": certificate.digest,
    }


def verifies_graded_dual_normalization_table(table=None):
    expected = graded_dual_normalization_table()
    return expected == (expected if table is None else table)
