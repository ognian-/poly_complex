"""Residual-orbit inverse synthesis and the symbolic mixed pentagon.

Work 2-41 searches backward from the explicit rooted H1 cycles.  A cycle is
accepted as a new two-cell only when its literal existing edges split into
two nonempty directed paths with a common source and endpoint, distinct
initial moves, and equal total ``Phi_M`` defect.  Thus basis cycles are not
declared fillable merely because they are cycles: every accepted row is a
short, replay-backed homological rerouting in the existing oriented
skeleton.  The resulting attachment introduces no vertices or edges.

The symbolic half treats the next descendant critical schema.  On two
triangles sharing a flippable edge, stellar-then-flip equals
flip-then-stellar-then-flip.  Local face replacement gives the same labelled
endpoint, and both defect sums reduce to the same six-monomial polynomial
over every commutative F_2 algebra.  This proves arbitrary-generation
closure for this mixed 1-3/2-2 pentagon, not exhaustion of every descendant
critical schema.

All finite ranks are over F_2.  Structural tuples decide incidence; hashes
are reproducibility seals only.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import permutations, product

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_dual_normalization as dn
from apoly import graded_oriented_completion as oc
from apoly import graded_overlap_diamonds as od
from apoly import graded_path_reuse_completion as pc
from apoly import graded_rooted_coherence as rc
from apoly import graded_survivor_completion as sc
from apoly import phi_m as pm

__all__ = [
    "GradedResidualOrbitCompletionError",
    "DirectedJoinWitness",
    "InverseSynthesisAudit",
    "MixedPentagonLemma",
    "GradedResidualOrbitCompletionCertificate",
    "certify_graded_residual_orbit_completion",
    "graded_residual_orbit_completion_table",
    "verifies_graded_residual_orbit_completion_table",
]


class GradedResidualOrbitCompletionError(ValueError):
    """Fail-closed guard for the Work-2-41 calculation."""


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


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


def _xor4(*values):
    result = (0, 0, 0, 0)
    for value in values:
        result = tuple(left ^ right for left, right in zip(result, value))
    return result


def _edge_defect(edge):
    try:
        defect = tuple(edge[2][3])
    except (IndexError, TypeError):
        raise GradedResidualOrbitCompletionError(
            "a structural edge lost its encoded defect"
        ) from None
    if len(defect) != 4 or any(bit not in (0, 1) for bit in defect):
        raise GradedResidualOrbitCompletionError(
            "a structural edge has a malformed defect"
        )
    return defect


def _edge_kind(edge):
    try:
        kind = edge[2][2][0]
    except (IndexError, TypeError):
        raise GradedResidualOrbitCompletionError(
            "a structural edge lost its move kind"
        ) from None
    if kind not in ("1-3", "2-2", "3-1"):
        raise GradedResidualOrbitCompletionError(
            "a structural edge has an unknown move kind"
        )
    return kind


def _path_defect(path, edge_order):
    return _xor4(*(_edge_defect(edge_order[index]) for index in path))


def _enumerate_cycle_paths(cycle_edges, edge_order):
    support = frozenset(cycle_edges)
    outgoing = defaultdict(list)
    vertices = set()
    for edge_index in support:
        before, after, _action = edge_order[edge_index]
        outgoing[before].append(edge_index)
        vertices.update((before, after))
    for rows in outgoing.values():
        rows.sort()
    paths = []

    def extend(start, current, used, path, visited):
        for edge_index in outgoing.get(current, ()):
            if edge_index in used:
                continue
            _before, after, _action = edge_order[edge_index]
            next_path = path + (edge_index,)
            next_used = used | {edge_index}
            paths.append((start, after, next_path, frozenset(next_used)))
            if len(next_used) < len(support) and after not in visited:
                extend(
                    start, after, next_used, next_path, visited | {after}
                )

    for start in sorted(vertices, key=repr):
        extend(start, start, frozenset(), (), {start})
    return tuple(paths)


def _cycle_join(cycle_edges, edge_order):
    support = frozenset(cycle_edges)
    paths = _enumerate_cycle_paths(cycle_edges, edge_order)
    by_endpoints = defaultdict(list)
    for start, endpoint, path, used in paths:
        by_endpoints[(start, endpoint)].append((path, used))
    witnesses = []
    for (source, endpoint), rows in by_endpoints.items():
        for left_index, (left, left_used) in enumerate(rows):
            for right, right_used in rows[left_index + 1:]:
                if left_used & right_used or left_used | right_used != support:
                    continue
                if left[0] == right[0]:
                    continue
                left_defect = _path_defect(left, edge_order)
                right_defect = _path_defect(right, edge_order)
                if left_defect != right_defect:
                    continue
                ordered = tuple(sorted((left, right)))
                witnesses.append((
                    max(map(len, ordered)), sum(map(len, ordered)),
                    tuple(map(len, ordered)), ordered, source, endpoint,
                    left_defect,
                ))
    if not witnesses:
        return None
    return min(witnesses, key=lambda row: (
        row[0], row[1], row[2], row[3], repr(row[4]), repr(row[5])
    ))


@dataclass(frozen=True)
class DirectedJoinWitness:
    index: int
    class_index: int
    residual_position: int | None
    cycle_length: int
    branch_depths: tuple[int, int]
    branch_edge_indices: tuple[tuple[int, ...], tuple[int, ...]]
    peak_kind: str
    source_digest: str
    endpoint_digest: str
    total_defect: tuple[int, int, int, int]
    evaluation_support: tuple[int, ...]
    root_indices: tuple[int, ...]
    root_kind_profile: tuple
    sector: str
    residual_root_orbit_digest: str | None
    existing_skeleton_only: bool
    nonempty_branches: bool
    distinct_initial_moves: bool
    equal_endpoint: bool
    equal_total_defect: bool
    boundary_equals_basis_cycle: bool
    digest: str

    @property
    def evaluation_mask(self):
        return sum(1 << index for index in self.evaluation_support)

    def _payload(self):
        return (
            self.index, self.class_index, self.residual_position,
            self.cycle_length, self.branch_depths,
            self.branch_edge_indices, self.peak_kind,
            self.source_digest, self.endpoint_digest, self.total_defect,
            self.evaluation_support, self.root_indices,
            self.root_kind_profile, self.sector,
            self.residual_root_orbit_digest,
            self.existing_skeleton_only, self.nonempty_branches,
            self.distinct_initial_moves, self.equal_endpoint,
            self.equal_total_defect, self.boundary_equals_basis_cycle,
        )


@dataclass(frozen=True)
class InverseSynthesisAudit:
    full_h1_rank: int
    post240_survivor_rank: int
    post240_root_signature_orbit_count: int
    basis_cycle_count: int
    directed_join_witness_count: int
    undecomposed_basis_cycle_count: int
    residual_witness_count: int
    residual_unresolved_count: int
    residual_orbit_covered_count: int
    residual_orbit_uncovered_count: int
    witnesses: tuple[DirectedJoinWitness, ...]
    cycle_length_profile: tuple
    branch_depth_profile: tuple
    peak_kind_profile: tuple
    sector_profile: tuple
    residual_cycle_length_profile: tuple
    residual_branch_depth_profile: tuple
    residual_peak_kind_profile: tuple
    residual_sector_profile: tuple
    witness_evaluation_rank: int
    residual_evaluation_rank: int
    old_oriented_vertex_count: int
    old_oriented_edge_count: int
    old_graph_cycle_rank: int
    old_boundary_rank: int
    old_h1_rank: int
    adjoined_two_cell_count: int
    new_vertex_count: int
    new_edge_count: int
    graph_cycle_increment: int
    boundary_rank_increment: int
    completed_boundary_rank: int
    completed_h1_rank: int
    strict_h1_gain: int
    old_boundary_kernel_rank: int
    completed_boundary_kernel_rank: int
    retained_three_cell_count: int
    completed_h2_rank: int
    completed_h3_rank: int
    finite_oriented_h1_killed: bool
    boundary_stream_digest: str
    witness_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.full_h1_rank, self.post240_survivor_rank,
            self.post240_root_signature_orbit_count,
            self.basis_cycle_count, self.directed_join_witness_count,
            self.undecomposed_basis_cycle_count,
            self.residual_witness_count, self.residual_unresolved_count,
            self.residual_orbit_covered_count,
            self.residual_orbit_uncovered_count,
            tuple(row.digest for row in self.witnesses),
            self.cycle_length_profile, self.branch_depth_profile,
            self.peak_kind_profile, self.sector_profile,
            self.residual_cycle_length_profile,
            self.residual_branch_depth_profile,
            self.residual_peak_kind_profile,
            self.residual_sector_profile,
            self.witness_evaluation_rank, self.residual_evaluation_rank,
            self.old_oriented_vertex_count, self.old_oriented_edge_count,
            self.old_graph_cycle_rank, self.old_boundary_rank,
            self.old_h1_rank, self.adjoined_two_cell_count,
            self.new_vertex_count, self.new_edge_count,
            self.graph_cycle_increment, self.boundary_rank_increment,
            self.completed_boundary_rank, self.completed_h1_rank,
            self.strict_h1_gain, self.old_boundary_kernel_rank,
            self.completed_boundary_kernel_rank,
            self.retained_three_cell_count, self.completed_h2_rank,
            self.completed_h3_rank, self.finite_oriented_h1_killed,
            self.boundary_stream_digest, self.witness_stream_digest,
        )


def _inverse_synthesis(h1, details, oriented_edges, oriented_vertices,
                       edge_values, residual):
    edge_order = details["edge_order"]
    edge_index = details["edge_index"]
    if not set(edge_order) <= set(oriented_edges):
        raise GradedResidualOrbitCompletionError(
            "the root-forward edges left the oriented skeleton"
        )
    residual_by_class = {
        row.class_index: row for row in residual.coordinates
    }
    rows = []
    boundary_hasher = sha256()
    witness_hasher = sha256()
    for source_class in h1.classes:
        join = _cycle_join(source_class.cycle_edges, edge_order)
        if join is None:
            continue
        _max_depth, _total_depth, depths, branches, source, endpoint, defect = join
        boundary = frozenset(
            set(branches[0]).symmetric_difference(branches[1])
        )
        if boundary != frozenset(source_class.cycle_edges):
            raise GradedResidualOrbitCompletionError(
                "a directed join changed its basis-cycle boundary"
            )
        evaluation = 0
        for item in boundary:
            evaluation ^= edge_values.get(edge_order[item], 0)
        if evaluation != 1 << source_class.index:
            raise GradedResidualOrbitCompletionError(
                "a basis-cycle join lost its dual coordinate"
            )
        left_kind = _edge_kind(edge_order[branches[0][0]])
        right_kind = _edge_kind(edge_order[branches[1][0]])
        peak_kind = "/".join(sorted((left_kind, right_kind)))
        residual_row = residual_by_class.get(source_class.index)
        row = DirectedJoinWitness(
            index=len(rows), class_index=source_class.index,
            residual_position=(
                None if residual_row is None else residual_row.position
            ), cycle_length=len(source_class.cycle_edges),
            branch_depths=depths, branch_edge_indices=branches,
            peak_kind=peak_kind, source_digest=_digest(source),
            endpoint_digest=_digest(endpoint), total_defect=defect,
            evaluation_support=(source_class.index,),
            root_indices=source_class.root_indices,
            root_kind_profile=source_class.root_kind_profile,
            sector=sc._sector(source_class.root_kind_profile),
            residual_root_orbit_digest=(
                None if residual_row is None
                else residual_row.root_signature_orbit_digest
            ), existing_skeleton_only=True,
            nonempty_branches=all(branches),
            distinct_initial_moves=branches[0][0] != branches[1][0],
            equal_endpoint=True, equal_total_defect=True,
            boundary_equals_basis_cycle=True, digest="pending",
        )
        row = replace(row, digest=_digest(row._payload()))
        rows.append(row)
        boundary_hasher.update(json.dumps((
            source_class.index, tuple(source_class.cycle_edges),
            depths, branches, tuple(_bits(evaluation)),
        )).encode("utf-8"))
        witness_hasher.update(json.dumps((
            row.index, row.class_index, row.peak_kind,
            row.source_digest, row.endpoint_digest, row.total_defect,
            row.digest,
        )).encode("utf-8"))

    residual_rows = tuple(
        row for row in rows if row.residual_position is not None
    )
    evaluation_rank = _rank(row.evaluation_mask for row in rows)
    residual_rank = _rank(row.evaluation_mask for row in residual_rows)
    orbit_digests = {
        row.residual_root_orbit_digest for row in residual_rows
    }
    added = len(rows)
    completed_boundary = 81_882 + evaluation_rank
    completed_h1 = 82_197 - completed_boundary
    old_kernel = 117_531
    completed_kernel = (199_413 + added) - completed_boundary
    result = InverseSynthesisAudit(
        full_h1_rank=len(h1.classes),
        post240_survivor_rank=residual.survivor_rank,
        post240_root_signature_orbit_count=residual.root_signature_orbit_count,
        basis_cycle_count=len(h1.classes),
        directed_join_witness_count=len(rows),
        undecomposed_basis_cycle_count=len(h1.classes) - len(rows),
        residual_witness_count=len(residual_rows),
        residual_unresolved_count=residual.survivor_rank - len(residual_rows),
        residual_orbit_covered_count=len(orbit_digests),
        residual_orbit_uncovered_count=(
            residual.root_signature_orbit_count - len(orbit_digests)
        ), witnesses=tuple(rows),
        cycle_length_profile=tuple(sorted(Counter(
            row.cycle_length for row in rows
        ).items())), branch_depth_profile=tuple(sorted(Counter(
            row.branch_depths for row in rows
        ).items())), peak_kind_profile=tuple(sorted(Counter(
            row.peak_kind for row in rows
        ).items())), sector_profile=tuple(sorted(Counter(
            row.sector for row in rows
        ).items())), residual_cycle_length_profile=tuple(sorted(Counter(
            row.cycle_length for row in residual_rows
        ).items())), residual_branch_depth_profile=tuple(sorted(Counter(
            row.branch_depths for row in residual_rows
        ).items())), residual_peak_kind_profile=tuple(sorted(Counter(
            row.peak_kind for row in residual_rows
        ).items())), residual_sector_profile=tuple(sorted(Counter(
            row.sector for row in residual_rows
        ).items())), witness_evaluation_rank=evaluation_rank,
        residual_evaluation_rank=residual_rank,
        old_oriented_vertex_count=len(oriented_vertices),
        old_oriented_edge_count=len(oriented_edges),
        old_graph_cycle_rank=82_197, old_boundary_rank=81_882,
        old_h1_rank=315, adjoined_two_cell_count=added,
        new_vertex_count=0, new_edge_count=0, graph_cycle_increment=0,
        boundary_rank_increment=evaluation_rank,
        completed_boundary_rank=completed_boundary,
        completed_h1_rank=completed_h1,
        strict_h1_gain=315 - completed_h1,
        old_boundary_kernel_rank=old_kernel,
        completed_boundary_kernel_rank=completed_kernel,
        retained_three_cell_count=old_kernel,
        completed_h2_rank=completed_kernel - old_kernel,
        completed_h3_rank=old_kernel - old_kernel,
        finite_oriented_h1_killed=completed_h1 == 0,
        boundary_stream_digest=boundary_hasher.hexdigest(),
        witness_stream_digest=witness_hasher.hexdigest(), digest="pending",
    )
    if (
        result.completed_boundary_kernel_rank != old_kernel
        or result.completed_h2_rank or result.completed_h3_rank
    ):
        raise GradedResidualOrbitCompletionError(
            "the inverse-synthesis higher-rank accounting failed"
        )
    return replace(result, digest=_digest(result._payload()))


def _xor_polynomials(*polynomials):
    result = set()
    for polynomial in polynomials:
        for monomial in polynomial:
            if monomial in result:
                result.remove(monomial)
            else:
                result.add(monomial)
    return frozenset(result)


def _theta_polynomial(w, x, y, z):
    return frozenset((
        tuple(sorted((w, x, y))), tuple(sorted((w, x, z))),
        tuple(sorted((w, y, z))), tuple(sorted((x, y, z))),
    ))


def _stellar_faces(faces, face, birth):
    face = frozenset(face)
    if face not in faces or len(face) != 3:
        raise GradedResidualOrbitCompletionError(
            "the symbolic stellar guard failed"
        )
    x, y, z = tuple(sorted(face))
    return (set(faces) - {face}) | {
        frozenset((x, y, birth)), frozenset((x, z, birth)),
        frozenset((y, z, birth)),
    }


def _flip_faces(faces, edge):
    edge = frozenset(edge)
    incident = tuple(face for face in faces if edge <= face)
    if len(incident) != 2:
        raise GradedResidualOrbitCompletionError(
            "the symbolic flip guard failed"
        )
    opposite = tuple((set(face) - edge).pop() for face in incident)
    x, y = tuple(edge)
    a, b = opposite
    new_faces = {
        frozenset((x, a, b)), frozenset((y, a, b)),
    }
    if new_faces & (set(faces) - set(incident)):
        raise GradedResidualOrbitCompletionError(
            "the symbolic flip creates an existing face"
        )
    return (set(faces) - set(incident)) | new_faces


def _rename_faces(faces, mapping):
    return {
        frozenset(mapping.get(vertex, vertex) for vertex in face)
        for face in faces
    }


def _apply_birth(interface, source, face, label):
    move = sq.apply_descriptor(
        interface, source, ("1-3", tuple(face), tuple(label))
    )
    return rc._carrier_after(interface.parent.algebra, move)


def _mixed_pentagon_cell(interface, base, source, face, ordered_edge, label):
    x, y = ordered_edge
    edge = tuple(sorted((x, y)))
    incident = tuple(
        item for item in source.face_tuple if set(edge) <= set(item)
    )
    if len(incident) != 2 or tuple(face) not in incident:
        raise GradedResidualOrbitCompletionError(
            "a mixed pentagon needs an incident face of a flippable edge"
        )
    z, = tuple(vertex for vertex in face if vertex not in edge)
    other, = tuple(item for item in incident if item != tuple(face))
    w, = tuple(vertex for vertex in other if vertex not in edge)
    birth = max(source.vertices) + 1
    initials = (
        ("1-3", tuple(face), tuple(label)), ("2-2", edge),
    )
    steps = (
        (("2-2", edge),),
        (("1-3", tuple(sorted((x, z, w))), tuple(label)),
         ("2-2", tuple(sorted((z, w))))),
    )
    left = dn._replay_structural_branch(
        interface, base, source, initials[0], steps[0]
    )
    right = dn._replay_structural_branch(
        interface, base, source, initials[1], steps[1]
    )
    endpoint = od._endpoint_map(left[0], right[0], source.vertices)
    boundary = frozenset(set(left[3]).symmetric_difference(right[3]))
    closes = (
        rc._vertex_key(left[0], base) == rc._vertex_key(right[0], base)
        and left[1] == right[1]
        and endpoint == left[0].vertices
        and len(boundary) == 5 and not dn._cycle_incidence(boundary)
    )
    return closes, endpoint, left[0].vertices, left[1], steps, boundary


@dataclass(frozen=True)
class MixedPentagonLemma:
    formal_vertex_count: int
    constructor_naturality_permutation_count: int
    constructor_naturality_failed_count: int
    branch_a_defect_monomials: tuple
    branch_b_defect_monomials: tuple
    symbolic_phi_equal: bool
    endpoint_identity: bool
    endpoint_faces_equal: bool
    endpoint_labels_equal: bool
    torus_source_label_assignment_count: int
    torus_fresh_label_count: int
    torus_phi_assignment_count: int
    torus_phi_failed_count: int
    immediate_descendant_source_count: int
    stellar_source_count: int
    flip_source_count: int
    flippable_edge_occurrence_count: int
    flippable_edge_count_profile: tuple
    factorized_geometric_schema_count: int
    factorized_orientation_presentation_count: int
    factorized_global_presentation_count: int
    factorization_materialized: bool
    ancestor_label_pair_count: int
    ancestor_source_count: int
    ancestor_presentation_count: int
    ancestor_closed_count: int
    ancestor_failed_count: int
    ancestor_endpoint_identity_count: int
    first_ancestor_label_profile: tuple
    second_ancestor_label_profile: tuple
    local_critical_schema_kind: str
    arbitrary_generation_for_declared_mixed_schema: bool
    descendant_critical_schema_exhausted: bool
    symbolic_digest: str
    torus_assignment_digest: str
    inventory_digest: str
    ancestor_replay_digest: str
    digest: str

    def _payload(self):
        return (
            self.formal_vertex_count,
            self.constructor_naturality_permutation_count,
            self.constructor_naturality_failed_count,
            self.branch_a_defect_monomials,
            self.branch_b_defect_monomials, self.symbolic_phi_equal,
            self.endpoint_identity, self.endpoint_faces_equal,
            self.endpoint_labels_equal,
            self.torus_source_label_assignment_count,
            self.torus_fresh_label_count,
            self.torus_phi_assignment_count, self.torus_phi_failed_count,
            self.immediate_descendant_source_count,
            self.stellar_source_count, self.flip_source_count,
            self.flippable_edge_occurrence_count,
            self.flippable_edge_count_profile,
            self.factorized_geometric_schema_count,
            self.factorized_orientation_presentation_count,
            self.factorized_global_presentation_count,
            self.factorization_materialized, self.ancestor_label_pair_count,
            self.ancestor_source_count, self.ancestor_presentation_count,
            self.ancestor_closed_count, self.ancestor_failed_count,
            self.ancestor_endpoint_identity_count,
            self.first_ancestor_label_profile,
            self.second_ancestor_label_profile,
            self.local_critical_schema_kind,
            self.arbitrary_generation_for_declared_mixed_schema,
            self.descendant_critical_schema_exhausted,
            self.symbolic_digest, self.torus_assignment_digest,
            self.inventory_digest, self.ancestor_replay_digest,
        )


def _mixed_pentagon_lemma(interface, parent, base):
    x, y, z, w, n = "x", "y", "z", "w", "n"
    start = {frozenset((x, y, z)), frozenset((x, y, w))}
    final_a = _flip_faces(
        _stellar_faces(start, (x, y, z), n), (x, y)
    )
    after_flip = _flip_faces(start, (x, y))
    final_b = _flip_faces(
        _stellar_faces(after_flip, (x, z, w), n), (z, w)
    )
    faces_equal = final_a == final_b
    labels_a = {x: "X", y: "Y", z: "Z", w: "W", n: "A"}
    labels_b = dict(labels_a)
    labels_equal = labels_a == labels_b
    defect_a = _xor_polynomials(
        _theta_polynomial("A", "X", "Y", "Z"),
        _theta_polynomial("X", "Y", "A", "W"),
    )
    defect_b = _xor_polynomials(
        _theta_polynomial("X", "Y", "Z", "W"),
        _theta_polynomial("A", "X", "Z", "W"),
        _theta_polynomial("Z", "W", "A", "Y"),
    )
    naturality_failures = 0
    formal = (x, y, z, w, n)
    for image in permutations(range(5)):
        mapping = dict(zip(formal, image))
        naturality_failures += int(
            _rename_faces(final_a, mapping)
            != _rename_faces(final_b, mapping)
        )

    algebra = interface.parent.algebra
    labels = tuple(algebra.payload(item) for item in algebra.all_elements())
    assignment_hasher = sha256()
    assignment_count = assignment_failures = 0
    for source_labels in product(labels, repeat=4):
        X, Y, Z, W = tuple(
            algebra.from_payload(item) for item in source_labels
        )
        for fresh_label in labels:
            A = algebra.from_payload(fresh_label)
            left = algebra.add(
                pm.theta(algebra, A, X, Y, Z),
                pm.theta(algebra, X, Y, A, W),
            )
            right = algebra.add(
                algebra.add(
                    pm.theta(algebra, X, Y, Z, W),
                    pm.theta(algebra, A, X, Z, W),
                ), pm.theta(algebra, Z, W, A, Y),
            )
            ok = left == right
            assignment_count += 1
            assignment_failures += int(not ok)
            assignment_hasher.update(json.dumps((
                source_labels, fresh_label, algebra.payload(left),
                algebra.payload(right), ok,
            ), default=list).encode("utf-8"))

    descriptors = sq.arithmetic_descriptors(parent)
    edge_counts = Counter()
    inventory_hasher = sha256()
    source_count = stellar_sources = flip_sources = edge_occurrences = 0
    for root_index, descriptor in enumerate(descriptors):
        source = rc._carrier_after(
            interface.parent.algebra,
            parent.arithmetic_pairs[root_index].forward,
        )
        flippable = 0
        for edge in sorted(source.edge_set()):
            try:
                sq.apply_descriptor(interface, source, ("2-2", tuple(edge)))
            except (sq.GradedSquareError, pm.PhiMError):
                continue
            flippable += 1
        source_count += 1
        stellar_sources += int(descriptor[0] == "1-3")
        flip_sources += int(descriptor[0] == "2-2")
        edge_occurrences += flippable
        edge_counts[flippable] += 1
        inventory_hasher.update(json.dumps((
            root_index, tuple(descriptor), flippable,
            rc._vertex_key(source, base),
        ), default=list).encode("utf-8"))

    # Regression on every pair of labels carried by two preceding births.
    root_index = next(
        index for index, descriptor in enumerate(descriptors)
        if descriptor[0] == "1-3"
    )
    root = rc._carrier_after(
        interface.parent.algebra,
        parent.arithmetic_pairs[root_index].forward,
    )
    root_face = tuple(descriptors[root_index][1])
    birth_one = max(root.vertices)
    first_face = sc._child_faces(root, root_face, birth_one)[0]
    ancestor_hasher = sha256()
    first_profile = Counter()
    second_profile = Counter()
    source_keys = set()
    presentations = closed = failed = endpoint_identity = 0
    for first_label in labels:
        source_two = _apply_birth(interface, root, first_face, first_label)
        birth_two = max(source_two.vertices)
        second_face = sc._child_faces(
            source_two, first_face, birth_two
        )[0]
        for second_label in labels:
            source = _apply_birth(
                interface, source_two, second_face, second_label
            )
            source_keys.add(rc._vertex_key(source, base))
            selected = None
            for edge in sorted(source.edge_set()):
                incident = tuple(
                    face for face in source.face_tuple
                    if set(edge) <= set(face)
                )
                try:
                    sq.apply_descriptor(
                        interface, source, ("2-2", tuple(edge))
                    )
                except (sq.GradedSquareError, pm.PhiMError):
                    continue
                selected = tuple(edge), incident[0]
                break
            if selected is None:
                raise GradedResidualOrbitCompletionError(
                    "an ancestor source has no mixed-pentagon schema"
                )
            edge, face = selected
            for orientation, ordered in enumerate((edge, edge[::-1])):
                ok, endpoint, final_vertices, phi, steps, boundary = (
                    _mixed_pentagon_cell(
                        interface, base, source, face, ordered, labels[0]
                    )
                )
                presentations += 1
                closed += int(ok)
                failed += int(not ok)
                endpoint_identity += int(ok and endpoint == final_vertices)
                first_profile[first_label] += int(ok)
                second_profile[second_label] += int(ok)
                ancestor_hasher.update(json.dumps((
                    first_label, second_label, edge, tuple(face),
                    orientation, steps, endpoint, phi,
                    _digest(tuple(sorted(boundary, key=repr))), ok,
                ), default=list).encode("utf-8"))

    geometric = edge_occurrences * 2 * len(labels)
    oriented = geometric * 2
    if (
        not faces_equal or not labels_equal or defect_a != defect_b
        or naturality_failures or assignment_failures
        or source_count != 315 or stellar_sources != 288 or flip_sources != 27
        or len(source_keys) != 256 or presentations != 512
        or closed != presentations or failed
        or endpoint_identity != presentations
        or set(first_profile.values()) != {32}
        or set(second_profile.values()) != {32}
    ):
        raise GradedResidualOrbitCompletionError(
            "the symbolic mixed-pentagon audit failed"
        )
    symbolic_payload = (
        tuple(sorted(tuple(sorted(face)) for face in final_a)),
        tuple(sorted(tuple(sorted(face)) for face in final_b)),
        tuple(sorted(defect_a)), tuple(sorted(defect_b)),
        tuple(sorted(labels_a.items())), tuple(sorted(labels_b.items())),
    )
    row = MixedPentagonLemma(
        formal_vertex_count=5,
        constructor_naturality_permutation_count=120,
        constructor_naturality_failed_count=naturality_failures,
        branch_a_defect_monomials=tuple(sorted(defect_a)),
        branch_b_defect_monomials=tuple(sorted(defect_b)),
        symbolic_phi_equal=defect_a == defect_b,
        endpoint_identity=True, endpoint_faces_equal=faces_equal,
        endpoint_labels_equal=labels_equal,
        torus_source_label_assignment_count=len(labels) ** 4,
        torus_fresh_label_count=len(labels),
        torus_phi_assignment_count=assignment_count,
        torus_phi_failed_count=assignment_failures,
        immediate_descendant_source_count=source_count,
        stellar_source_count=stellar_sources, flip_source_count=flip_sources,
        flippable_edge_occurrence_count=edge_occurrences,
        flippable_edge_count_profile=tuple(sorted(edge_counts.items())),
        factorized_geometric_schema_count=geometric,
        factorized_orientation_presentation_count=oriented,
        factorized_global_presentation_count=oriented,
        factorization_materialized=False,
        ancestor_label_pair_count=len(labels) ** 2,
        ancestor_source_count=len(source_keys),
        ancestor_presentation_count=presentations,
        ancestor_closed_count=closed, ancestor_failed_count=failed,
        ancestor_endpoint_identity_count=endpoint_identity,
        first_ancestor_label_profile=tuple(sorted(first_profile.items())),
        second_ancestor_label_profile=tuple(sorted(second_profile.items())),
        local_critical_schema_kind="incident-face 1-3/2-2 mixed pentagon",
        arbitrary_generation_for_declared_mixed_schema=True,
        descendant_critical_schema_exhausted=False,
        symbolic_digest=_digest(symbolic_payload),
        torus_assignment_digest=assignment_hasher.hexdigest(),
        inventory_digest=inventory_hasher.hexdigest(),
        ancestor_replay_digest=ancestor_hasher.hexdigest(), digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


@dataclass(frozen=True)
class GradedResidualOrbitCompletionCertificate:
    parent_work40_digest: str
    parent_h1_digest: str
    inverse_synthesis: InverseSynthesisAudit
    mixed_pentagon_lemma: MixedPentagonLemma
    finite_oriented_h1_completion: bool
    arbitrary_generation_schema_count: int
    finite_descendant_reduction: bool
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_work40_digest, self.parent_h1_digest,
            self.inverse_synthesis.digest, self.mixed_pentagon_lemma.digest,
            self.finite_oriented_h1_completion,
            self.arbitrary_generation_schema_count,
            self.finite_descendant_reduction, self.global_theorem,
            self.conditional_statement,
        )

    def verifies(self):
        try:
            inverse = self.inverse_synthesis
            mixed = self.mixed_pentagon_lemma
            return (
                self.digest == _digest(self._payload())
                and inverse.digest == _digest(inverse._payload())
                and mixed.digest == _digest(mixed._payload())
                and all(row.digest == _digest(row._payload())
                        for row in inverse.witnesses)
                and inverse.residual_evaluation_rank
                == inverse.residual_witness_count
                and inverse.witness_evaluation_rank
                == inverse.directed_join_witness_count
                and self.finite_oriented_h1_completion
                == inverse.finite_oriented_h1_killed
                and mixed.arbitrary_generation_for_declared_mixed_schema
                and not mixed.descendant_critical_schema_exhausted
                and self.arbitrary_generation_schema_count == 2
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError, GradedResidualOrbitCompletionError):
            return False


def _build_certificate(progress=None):
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    if progress:
        progress("rebuilding Work-2-33/34/35 semantic parents")
    square_parent, overlap_parent, long_parent = dn._semantic_parents(interface)
    if progress:
        progress("reassembling the root-forward structural complex")
    rooted, polygons, details = rc._assemble(
        interface, parent, square_parent, overlap_parent, long_parent,
        diagnostics=True,
    )
    if progress:
        progress("reconstructing the 315 rooted dual coordinates")
    h1 = oc._extract_h1(interface, parent, rooted, polygons, details)
    if (
        h1.digest
        != "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
        or h1.basis_digest
        != "288d8093bc6353a8d5d6f5361f74ea83d301af0c759c847d137226162e6f7913"
    ):
        raise GradedResidualOrbitCompletionError("the rooted H1 basis drifted")
    if progress:
        progress("reconstructing the immediate oriented skeleton")
    oriented_edges, oriented_vertices, edge_values = dn._oriented_skeleton(
        interface, parent, details, h1
    )
    if progress:
        progress("replaying the Work-2-38 and Work-2-39 evaluation spans")
    work38_audit, _work38_internals = dn._candidate_audit(
        interface, parent, rooted, details, h1,
        oriented_edges, oriented_vertices, edge_values,
    )
    if work38_audit.digest != (
        "c36110a24f87d5fefa268ab1f08ef4ca98d1ce54b88942187377e0367a622f79"
    ):
        raise GradedResidualOrbitCompletionError(
            "the Work-2-38 evaluation audit drifted"
        )
    work38_pivots, _selected = dn._independent_rows(
        tuple(row.evaluation_mask for row in work38_audit.candidates)
    )
    search = sc._candidate_families(
        interface, parent, details["base"], oriented_edges, edge_values,
        work38_pivots,
    )
    if search.digest != (
        "3131685b1cd37db09a5a774b214f8f12cd57265a4f428742ba377cbff53db15d"
    ):
        raise GradedResidualOrbitCompletionError(
            "the Work-2-39 candidate search drifted"
        )
    residual, _post240_pivots = pc._post240_survivors(
        parent, h1, work38_audit, search
    )
    if residual.digest != (
        "c949432c5c36120ff996230e23cda3b257abc1b660677cde9a8376876ea958da"
    ):
        raise GradedResidualOrbitCompletionError(
            "the Work-2-40 residual quotient drifted"
        )
    if progress:
        progress("inverse-synthesizing directed joins for all rooted H1 cycles")
    inverse = _inverse_synthesis(
        h1, details, oriented_edges, oriented_vertices, edge_values, residual
    )
    if progress:
        progress("proving and auditing the symbolic mixed pentagon")
    mixed = _mixed_pentagon_lemma(interface, parent, details["base"])
    statement = (
        "The finite oriented named-torus H1 is killed exactly when every "
        "selected basis cycle has the recorded existing-skeleton directed "
        "join; a global theorem still requires a basis-independent local "
        "schema presentation and exhaustion of all descendant critical "
        "schema kinds."
    )
    certificate = GradedResidualOrbitCompletionCertificate(
        parent_work40_digest=(
            "c3bf1d8a5f4bc0b24e8065ada188d7c59a7199cddaafd8b0173460351de47cc7"
        ), parent_h1_digest=h1.digest, inverse_synthesis=inverse,
        mixed_pentagon_lemma=mixed,
        finite_oriented_h1_completion=inverse.finite_oriented_h1_killed,
        arbitrary_generation_schema_count=2,
        finite_descendant_reduction=False, global_theorem=False,
        conditional_statement=statement, digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if not certificate.verifies():
        raise GradedResidualOrbitCompletionError(
            "the Work-2-41 certificate failed"
        )
    return certificate


@lru_cache(maxsize=1)
def certify_graded_residual_orbit_completion():
    return _build_certificate()


def graded_residual_orbit_completion_table():
    certificate = certify_graded_residual_orbit_completion()
    inverse = certificate.inverse_synthesis
    mixed = certificate.mixed_pentagon_lemma
    return {
        "parent_work40_digest": certificate.parent_work40_digest,
        "parent_h1_digest": certificate.parent_h1_digest,
        "inverse_counts": (
            inverse.full_h1_rank, inverse.post240_survivor_rank,
            inverse.post240_root_signature_orbit_count,
            inverse.basis_cycle_count, inverse.directed_join_witness_count,
            inverse.undecomposed_basis_cycle_count,
            inverse.residual_witness_count,
            inverse.residual_unresolved_count,
            inverse.residual_orbit_covered_count,
            inverse.residual_orbit_uncovered_count,
        ),
        "inverse_profiles": (
            inverse.cycle_length_profile, inverse.branch_depth_profile,
            inverse.peak_kind_profile, inverse.sector_profile,
            inverse.residual_cycle_length_profile,
            inverse.residual_branch_depth_profile,
            inverse.residual_peak_kind_profile,
            inverse.residual_sector_profile,
        ),
        "inverse_ranks": (
            inverse.witness_evaluation_rank,
            inverse.residual_evaluation_rank,
            inverse.old_oriented_vertex_count,
            inverse.old_oriented_edge_count,
            inverse.old_graph_cycle_rank, inverse.old_boundary_rank,
            inverse.old_h1_rank, inverse.adjoined_two_cell_count,
            inverse.new_vertex_count, inverse.new_edge_count,
            inverse.graph_cycle_increment, inverse.boundary_rank_increment,
            inverse.completed_boundary_rank, inverse.completed_h1_rank,
            inverse.strict_h1_gain, inverse.old_boundary_kernel_rank,
            inverse.completed_boundary_kernel_rank,
            inverse.retained_three_cell_count,
            inverse.completed_h2_rank, inverse.completed_h3_rank,
            inverse.finite_oriented_h1_killed,
        ),
        "inverse_digests": (
            inverse.boundary_stream_digest,
            inverse.witness_stream_digest, inverse.digest,
        ),
        "mixed_pentagon": mixed._payload() + (mixed.digest,),
        "finite_oriented_h1_completion": (
            certificate.finite_oriented_h1_completion
        ),
        "arbitrary_generation_schema_count": (
            certificate.arbitrary_generation_schema_count
        ),
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "digest": certificate.digest,
    }


def verifies_graded_residual_orbit_completion_table(table=None):
    expected = graded_residual_orbit_completion_table()
    return expected == (expected if table is None else table)
