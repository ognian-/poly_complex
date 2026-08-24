"""Move-schema compression and low-weight zero-cost completion.

Work 2-42 compresses the 267 Work-2-41 directed joins by complete move-kind
words and by a deterministic descriptor-incidence abstraction.  The latter
forgets global vertex names and concrete labels while retaining branch
order, descriptor support incidences, stellar output slots, old/birth roles
and label-equality patterns.  It is a search quotient, not a proof of local
link isomorphism.

The completion half searches symmetric differences of two and three of the
48 unresolved fundamental cycles.  A combination is admitted only when its
literal old edges again split into two nonempty directed simple paths with
common endpoints, distinct initial edges and equal total ``Phi_M`` defect.
An independent basis of accepted rows is attached with no new vertices or
edges.  All finite ranks are over F_2.

Structural tuples decide incidence.  Digests are reproducibility seals only.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import graded_dual_normalization as dn
from apoly import graded_oriented_completion as oc
from apoly import graded_path_reuse_completion as pc
from apoly import graded_residual_orbit_completion as ro
from apoly import graded_rooted_coherence as rc
from apoly import graded_survivor_completion as sc

__all__ = [
    "GradedLocalSchemaCompletionError",
    "SchemaCompressionAudit",
    "UnresolvedTopologyAudit",
    "CombinationJoinWitness",
    "LowWeightCompletionAudit",
    "GradedLocalSchemaCompletionCertificate",
    "certify_graded_local_schema_completion",
    "graded_local_schema_completion_table",
    "verifies_graded_local_schema_completion_table",
]


class GradedLocalSchemaCompletionError(ValueError):
    """Fail-closed guard for the Work-2-42 calculation."""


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


def _xor_support(rows):
    result = set()
    for row in rows:
        result.symmetric_difference_update(row.cycle_edges)
    return frozenset(result)


def _edge_descriptor(edge):
    try:
        return tuple(edge[2][2])
    except (IndexError, TypeError):
        raise GradedLocalSchemaCompletionError(
            "a structural edge lost its encoded descriptor"
        ) from None


def _descriptor_kind(descriptor):
    kind = descriptor[0]
    if kind not in ("1-3", "2-2", "3-1"):
        raise GradedLocalSchemaCompletionError(
            "an encoded descriptor has an unknown kind"
        )
    return kind


def _descriptor_inputs(descriptor):
    kind = _descriptor_kind(descriptor)
    if kind in ("1-3", "2-2"):
        return tuple(descriptor[1])
    return (descriptor[1],)


def _descriptor_output(descriptor):
    return descriptor[2] if _descriptor_kind(descriptor) == "1-3" else None


def _descriptor_label(descriptor):
    return tuple(descriptor[3]) if _descriptor_kind(descriptor) == "1-3" else None


def _kind_word(branch, edge_order):
    return tuple(
        _descriptor_kind(_edge_descriptor(edge_order[index]))
        for index in branch
    )


def _incidence_key(branches, edge_order, preserve_roles=False,
                   preserve_defects=False):
    """Canonicalize descriptor support incidence under local renaming.

    Input faces and edges are unordered.  Enumerating their local orders and
    both branch orders makes the result independent of raw support ordering
    and branch exchange.  First-appearance ids forget global vertex names.
    """
    raw_branches = tuple(tuple(
        (_edge_descriptor(edge_order[index]), ro._edge_defect(edge_order[index]))
        for index in branch
    ) for branch in branches)
    candidates = []

    for branch_order in (raw_branches, raw_branches[::-1]):
        flat = tuple(item for branch in branch_order for item in branch)
        separators = (len(branch_order[0]), len(flat))

        def extend(position, vertex_map, label_map, encoded):
            if position == len(flat):
                left = tuple(encoded[:separators[0]])
                right = tuple(encoded[separators[0]:separators[1]])
                roles = ()
                if preserve_roles:
                    inverse = sorted(vertex_map.items(), key=lambda row: row[1])
                    roles = tuple(
                        "old" if isinstance(token, int) and token < 9 else "birth"
                        for token, _index in inverse
                    )
                candidates.append((left, right, roles))
                return
            descriptor, defect = flat[position]
            kind = _descriptor_kind(descriptor)
            inputs = _descriptor_inputs(descriptor)
            orders = tuple(permutations(inputs))
            for ordering in orders:
                next_vertices = dict(vertex_map)
                next_labels = dict(label_map)
                for token in ordering:
                    if token not in next_vertices:
                        next_vertices[token] = len(next_vertices)
                output = _descriptor_output(descriptor)
                if output is not None and output not in next_vertices:
                    next_vertices[output] = len(next_vertices)
                label = _descriptor_label(descriptor)
                label_id = None
                if label is not None:
                    if label not in next_labels:
                        next_labels[label] = len(next_labels)
                    label_id = next_labels[label]
                row = (
                    kind,
                    tuple(sorted(next_vertices[token] for token in inputs)),
                    None if output is None else next_vertices[output],
                    label_id,
                    tuple(defect) if preserve_defects else (),
                )
                extend(
                    position + 1, next_vertices, next_labels,
                    encoded + (row,),
                )

        extend(0, {}, {}, ())
    return min(candidates, key=repr)


@dataclass(frozen=True)
class SchemaCompressionAudit:
    witness_count: int
    mixed_witness_count: int
    flip_witness_count: int
    kind_word_schema_count: int
    kind_word_profile: tuple
    incidence_schema_count: int
    incidence_schema_profile: tuple
    provenance_schema_count: int
    provenance_schema_profile: tuple
    defect_refined_schema_count: int
    defect_refined_schema_profile: tuple
    mixed_incidence_schema_count: int
    flip_incidence_schema_count: int
    literal_mixed_pentagon_match_count: int
    mixed_pentagon_length_obstruction_count: int
    modulo_old_boundary_generation_tested: bool
    abstraction_is_complete_local_link_quotient: bool
    kind_word_digest: str
    incidence_digest: str
    provenance_digest: str
    defect_refined_digest: str
    digest: str

    def _payload(self):
        return (
            self.witness_count, self.mixed_witness_count,
            self.flip_witness_count, self.kind_word_schema_count,
            self.kind_word_profile, self.incidence_schema_count,
            self.incidence_schema_profile, self.provenance_schema_count,
            self.provenance_schema_profile,
            self.defect_refined_schema_count,
            self.defect_refined_schema_profile,
            self.mixed_incidence_schema_count,
            self.flip_incidence_schema_count,
            self.literal_mixed_pentagon_match_count,
            self.mixed_pentagon_length_obstruction_count,
            self.modulo_old_boundary_generation_tested,
            self.abstraction_is_complete_local_link_quotient,
            self.kind_word_digest, self.incidence_digest,
            self.provenance_digest, self.defect_refined_digest,
        )


def _profile(keys):
    counts = Counter(keys)
    return tuple(sorted(Counter(counts.values()).items()))


def _compress_schemas(inverse, edge_order):
    kind_rows = []
    incidence_rows = []
    provenance_rows = []
    defect_rows = []
    mixed_incidence = set()
    flip_incidence = set()
    for row in inverse.witnesses:
        branches = row.branch_edge_indices
        kind_key = tuple(sorted((
            _kind_word(branches[0], edge_order),
            _kind_word(branches[1], edge_order),
        ), key=lambda word: (len(word), word)))
        incidence_key = _incidence_key(branches, edge_order)
        provenance_key = _incidence_key(
            branches, edge_order, preserve_roles=True
        )
        defect_key = _incidence_key(
            branches, edge_order, preserve_roles=True,
            preserve_defects=True,
        )
        kind_rows.append((row.class_index, kind_key))
        incidence_rows.append((row.class_index, incidence_key))
        provenance_rows.append((row.class_index, provenance_key))
        defect_rows.append((row.class_index, defect_key))
        target = mixed_incidence if row.peak_kind == "1-3/2-2" else flip_incidence
        target.add(incidence_key)

    kind_keys = tuple(key for _index, key in kind_rows)
    incidence_keys = tuple(key for _index, key in incidence_rows)
    provenance_keys = tuple(key for _index, key in provenance_rows)
    defect_keys = tuple(key for _index, key in defect_rows)
    result = SchemaCompressionAudit(
        witness_count=len(inverse.witnesses),
        mixed_witness_count=sum(
            row.peak_kind == "1-3/2-2" for row in inverse.witnesses
        ),
        flip_witness_count=sum(
            row.peak_kind == "2-2/2-2" for row in inverse.witnesses
        ),
        kind_word_schema_count=len(set(kind_keys)),
        kind_word_profile=_profile(kind_keys),
        incidence_schema_count=len(set(incidence_keys)),
        incidence_schema_profile=_profile(incidence_keys),
        provenance_schema_count=len(set(provenance_keys)),
        provenance_schema_profile=_profile(provenance_keys),
        defect_refined_schema_count=len(set(defect_keys)),
        defect_refined_schema_profile=_profile(defect_keys),
        mixed_incidence_schema_count=len(mixed_incidence),
        flip_incidence_schema_count=len(flip_incidence),
        # Work 2-41 joins have 3+1 edges; its symbolic pentagon has 3+2.
        literal_mixed_pentagon_match_count=0,
        mixed_pentagon_length_obstruction_count=sum(
            row.peak_kind == "1-3/2-2" for row in inverse.witnesses
        ),
        modulo_old_boundary_generation_tested=False,
        abstraction_is_complete_local_link_quotient=False,
        kind_word_digest=_digest(kind_rows),
        incidence_digest=_digest(incidence_rows),
        provenance_digest=_digest(provenance_rows),
        defect_refined_digest=_digest(defect_rows), digest="pending",
    )
    return replace(result, digest=_digest(result._payload()))


def _directed_split_candidates(cycle_edges, edge_order):
    support = frozenset(cycle_edges)
    paths = ro._enumerate_cycle_paths(support, edge_order)
    by_endpoints = defaultdict(list)
    for source, endpoint, path, used in paths:
        by_endpoints[(source, endpoint)].append((path, used))
    rows = []
    for (source, endpoint), options in by_endpoints.items():
        for left_index, (left, left_used) in enumerate(options):
            for right, right_used in options[left_index + 1:]:
                if left_used & right_used or left_used | right_used != support:
                    continue
                if left[0] == right[0]:
                    continue
                ordered = tuple(sorted((left, right)))
                left_defect = ro._path_defect(ordered[0], edge_order)
                right_defect = ro._path_defect(ordered[1], edge_order)
                rows.append((
                    tuple(map(len, ordered)), ordered,
                    tuple(a ^ b for a, b in zip(left_defect, right_defect)),
                    _digest(source), _digest(endpoint),
                ))
    return tuple(sorted(set(rows), key=repr))


@dataclass(frozen=True)
class UnresolvedTopologyAudit:
    unresolved_count: int
    residual_unresolved_count: int
    length_profile: tuple
    residual_length_profile: tuple
    sector_profile: tuple
    residual_sector_profile: tuple
    directed_split_count_profile: tuple
    residual_directed_split_count_profile: tuple
    defect_obstructed_count: int
    topology_obstructed_count: int
    residual_defect_obstructed_count: int
    residual_topology_obstructed_count: int
    defect_difference_profile: tuple
    residual_defect_difference_profile: tuple
    diagnosis_digest: str
    digest: str

    def _payload(self):
        return (
            self.unresolved_count, self.residual_unresolved_count,
            self.length_profile, self.residual_length_profile,
            self.sector_profile, self.residual_sector_profile,
            self.directed_split_count_profile,
            self.residual_directed_split_count_profile,
            self.defect_obstructed_count, self.topology_obstructed_count,
            self.residual_defect_obstructed_count,
            self.residual_topology_obstructed_count,
            self.defect_difference_profile,
            self.residual_defect_difference_profile,
            self.diagnosis_digest,
        )


def _diagnose_unresolved(h1, inverse, edge_order, residual):
    accepted = {row.class_index for row in inverse.witnesses}
    residual_indices = {row.class_index for row in residual.coordinates}
    rows = []
    for source_class in h1.classes:
        if source_class.index in accepted:
            continue
        splits = _directed_split_candidates(source_class.cycle_edges, edge_order)
        differences = tuple(sorted({row[2] for row in splits}))
        rows.append((
            source_class.index, len(source_class.cycle_edges),
            sc._sector(source_class.root_kind_profile),
            source_class.index in residual_indices, len(splits), differences,
        ))
    residual_rows = tuple(row for row in rows if row[3])
    result = UnresolvedTopologyAudit(
        unresolved_count=len(rows), residual_unresolved_count=len(residual_rows),
        length_profile=tuple(sorted(Counter(row[1] for row in rows).items())),
        residual_length_profile=tuple(sorted(Counter(
            row[1] for row in residual_rows
        ).items())),
        sector_profile=tuple(sorted(Counter(row[2] for row in rows).items())),
        residual_sector_profile=tuple(sorted(Counter(
            row[2] for row in residual_rows
        ).items())),
        directed_split_count_profile=tuple(sorted(Counter(
            row[4] for row in rows
        ).items())),
        residual_directed_split_count_profile=tuple(sorted(Counter(
            row[4] for row in residual_rows
        ).items())),
        defect_obstructed_count=sum(row[4] > 0 for row in rows),
        topology_obstructed_count=sum(row[4] == 0 for row in rows),
        residual_defect_obstructed_count=sum(row[4] > 0 for row in residual_rows),
        residual_topology_obstructed_count=sum(row[4] == 0 for row in residual_rows),
        defect_difference_profile=tuple(sorted(Counter(
            difference for row in rows for difference in row[5]
        ).items())),
        residual_defect_difference_profile=tuple(sorted(Counter(
            difference for row in residual_rows for difference in row[5]
        ).items())),
        diagnosis_digest=_digest(rows), digest="pending",
    )
    return replace(result, digest=_digest(result._payload()))


@dataclass(frozen=True)
class CombinationJoinWitness:
    index: int
    source_class_indices: tuple[int, ...]
    source_residual_positions: tuple[int, ...]
    combination_weight: int
    boundary_edge_count: int
    branch_depths: tuple[int, int]
    branch_edge_indices: tuple[tuple[int, ...], tuple[int, ...]]
    peak_kind: str
    total_defect: tuple[int, int, int, int]
    evaluation_support: tuple[int, ...]
    residual_only: bool
    source_digest: str
    endpoint_digest: str
    digest: str

    @property
    def evaluation_mask(self):
        return sum(1 << index for index in self.evaluation_support)

    def _payload(self):
        return (
            self.index, self.source_class_indices,
            self.source_residual_positions, self.combination_weight,
            self.boundary_edge_count, self.branch_depths,
            self.branch_edge_indices, self.peak_kind, self.total_defect,
            self.evaluation_support, self.residual_only,
            self.source_digest, self.endpoint_digest,
        )


@dataclass(frozen=True)
class LowWeightCompletionAudit:
    unresolved_basis_count: int
    unresolved_residual_count: int
    pair_combination_count: int
    triple_combination_count: int
    accepted_pair_count: int
    accepted_triple_count: int
    unique_evaluation_count: int
    candidate_rank: int
    residual_only_candidate_count: int
    residual_only_candidate_rank: int
    selected_witnesses: tuple[CombinationJoinWitness, ...]
    selected_witness_count: int
    selected_rank: int
    selected_residual_intersection_rank: int
    combination_weight_profile: tuple
    boundary_edge_count_profile: tuple
    branch_depth_profile: tuple
    peak_kind_profile: tuple
    old_completed_h1_rank: int
    new_completed_h1_rank: int
    strict_h1_gain: int
    old_residual_rank: int
    new_residual_rank: int
    new_vertex_count: int
    new_edge_count: int
    graph_cycle_increment: int
    boundary_rank_increment: int
    old_boundary_rank: int
    new_boundary_rank: int
    old_two_cell_count: int
    new_two_cell_count: int
    old_boundary_kernel_rank: int
    new_boundary_kernel_rank: int
    retained_three_cell_count: int
    completed_h2_rank: int
    completed_h3_rank: int
    finite_oriented_h1_killed: bool
    candidate_stream_digest: str
    selected_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.unresolved_basis_count, self.unresolved_residual_count,
            self.pair_combination_count, self.triple_combination_count,
            self.accepted_pair_count, self.accepted_triple_count,
            self.unique_evaluation_count, self.candidate_rank,
            self.residual_only_candidate_count,
            self.residual_only_candidate_rank,
            tuple(row.digest for row in self.selected_witnesses),
            self.selected_witness_count, self.selected_rank,
            self.selected_residual_intersection_rank,
            self.combination_weight_profile,
            self.boundary_edge_count_profile, self.branch_depth_profile,
            self.peak_kind_profile, self.old_completed_h1_rank,
            self.new_completed_h1_rank, self.strict_h1_gain,
            self.old_residual_rank, self.new_residual_rank,
            self.new_vertex_count, self.new_edge_count,
            self.graph_cycle_increment, self.boundary_rank_increment,
            self.old_boundary_rank, self.new_boundary_rank,
            self.old_two_cell_count, self.new_two_cell_count,
            self.old_boundary_kernel_rank, self.new_boundary_kernel_rank,
            self.retained_three_cell_count, self.completed_h2_rank,
            self.completed_h3_rank, self.finite_oriented_h1_killed,
            self.candidate_stream_digest, self.selected_stream_digest,
        )


def _low_weight_completion(h1, inverse, edge_order, edge_values, residual):
    accepted_indices = {row.class_index for row in inverse.witnesses}
    unresolved = tuple(
        row for row in h1.classes if row.index not in accepted_indices
    )
    residual_by_class = {
        row.class_index: row.position for row in residual.coordinates
        if row.class_index not in accepted_indices
    }
    candidate_hasher = sha256()
    candidates = []
    counts = Counter()
    for weight in (2, 3):
        for combination in combinations(unresolved, weight):
            counts[weight] += 1
            support = _xor_support(combination)
            join = ro._cycle_join(support, edge_order)
            if join is None:
                continue
            _maximum, _total, depths, branches, source, endpoint, defect = join
            evaluation = 0
            for edge_index in support:
                evaluation ^= edge_values.get(edge_order[edge_index], 0)
            expected = sum(1 << row.index for row in combination)
            if evaluation != expected:
                raise GradedLocalSchemaCompletionError(
                    "a combined boundary lost its exact dual evaluation"
                )
            left_kind = ro._edge_kind(edge_order[branches[0][0]])
            right_kind = ro._edge_kind(edge_order[branches[1][0]])
            peak_kind = "/".join(sorted((left_kind, right_kind)))
            indices = tuple(row.index for row in combination)
            positions = tuple(
                residual_by_class[index] for index in indices
                if index in residual_by_class
            )
            candidates.append((
                indices, positions, weight, len(support), depths, branches,
                peak_kind, defect, tuple(_bits(expected)),
                len(positions) == weight, _digest(source), _digest(endpoint),
            ))
            candidate_hasher.update(json.dumps(candidates[-1]).encode("utf-8"))

    # Residual-only rows are considered first.  This preserves their maximum
    # rank before extending to a basis of the full accepted combination span.
    ordered = sorted(candidates, key=lambda row: (
        not row[9], row[2], row[0], row[3], row[5]
    ))
    pivots = {}
    selected_raw = []
    for row in ordered:
        vector = sum(1 << index for index in row[8])
        reduced = vector
        while reduced:
            pivot = reduced.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = reduced
                selected_raw.append(row)
                break
            reduced ^= pivots[pivot]

    selected = []
    selected_hasher = sha256()
    for index, row in enumerate(selected_raw):
        witness = CombinationJoinWitness(
            index=index, source_class_indices=row[0],
            source_residual_positions=row[1], combination_weight=row[2],
            boundary_edge_count=row[3], branch_depths=row[4],
            branch_edge_indices=row[5], peak_kind=row[6],
            total_defect=row[7], evaluation_support=row[8],
            residual_only=row[9], source_digest=row[10],
            endpoint_digest=row[11], digest="pending",
        )
        witness = replace(witness, digest=_digest(witness._payload()))
        selected.append(witness)
        selected_hasher.update(json.dumps(witness._payload()).encode("utf-8"))

    candidate_vectors = {
        sum(1 << index for index in row[8]) for row in candidates
    }
    residual_vectors = {
        sum(1 << index for index in row[8]) for row in candidates if row[9]
    }
    selected_vectors = tuple(row.evaluation_mask for row in selected)
    residual_basis = tuple(1 << index for index in sorted(residual_by_class))
    selected_rank = _rank(selected_vectors)
    residual_intersection = (
        len(residual_basis) + selected_rank
        - _rank(residual_basis + selected_vectors)
    )
    added = len(selected)
    old_boundary = 82_149
    new_boundary = old_boundary + selected_rank
    old_c2 = 199_680
    new_c2 = old_c2 + added
    old_kernel = 117_531
    new_kernel = new_c2 - new_boundary
    result = LowWeightCompletionAudit(
        unresolved_basis_count=len(unresolved),
        unresolved_residual_count=len(residual_by_class),
        pair_combination_count=counts[2],
        triple_combination_count=counts[3],
        accepted_pair_count=sum(row[2] == 2 for row in candidates),
        accepted_triple_count=sum(row[2] == 3 for row in candidates),
        unique_evaluation_count=len(candidate_vectors),
        candidate_rank=_rank(candidate_vectors),
        residual_only_candidate_count=sum(row[9] for row in candidates),
        residual_only_candidate_rank=_rank(residual_vectors),
        selected_witnesses=tuple(selected), selected_witness_count=added,
        selected_rank=selected_rank,
        selected_residual_intersection_rank=residual_intersection,
        combination_weight_profile=tuple(sorted(Counter(
            row.combination_weight for row in selected
        ).items())),
        boundary_edge_count_profile=tuple(sorted(Counter(
            row.boundary_edge_count for row in selected
        ).items())),
        branch_depth_profile=tuple(sorted(Counter(
            row.branch_depths for row in selected
        ).items())),
        peak_kind_profile=tuple(sorted(Counter(
            row.peak_kind for row in selected
        ).items())),
        old_completed_h1_rank=48,
        new_completed_h1_rank=48 - selected_rank,
        strict_h1_gain=selected_rank, old_residual_rank=33,
        new_residual_rank=33 - residual_intersection,
        new_vertex_count=0, new_edge_count=0, graph_cycle_increment=0,
        boundary_rank_increment=selected_rank,
        old_boundary_rank=old_boundary, new_boundary_rank=new_boundary,
        old_two_cell_count=old_c2, new_two_cell_count=new_c2,
        old_boundary_kernel_rank=old_kernel,
        new_boundary_kernel_rank=new_kernel,
        retained_three_cell_count=old_kernel,
        completed_h2_rank=new_kernel - old_kernel,
        completed_h3_rank=0,
        finite_oriented_h1_killed=48 - selected_rank == 0,
        candidate_stream_digest=candidate_hasher.hexdigest(),
        selected_stream_digest=selected_hasher.hexdigest(), digest="pending",
    )
    if added != selected_rank or new_kernel != old_kernel:
        raise GradedLocalSchemaCompletionError(
            "the low-weight higher-chain accounting failed"
        )
    return replace(result, digest=_digest(result._payload()))


@dataclass(frozen=True)
class GradedLocalSchemaCompletionCertificate:
    parent_work41_digest: str
    parent_inverse_digest: str
    schema_compression: SchemaCompressionAudit
    unresolved_topology: UnresolvedTopologyAudit
    low_weight_completion: LowWeightCompletionAudit
    finite_oriented_h1_completion: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_work41_digest, self.parent_inverse_digest,
            self.schema_compression.digest, self.unresolved_topology.digest,
            self.low_weight_completion.digest,
            self.finite_oriented_h1_completion,
            self.finite_descendant_reduction, self.global_theorem,
            self.conditional_statement,
        )

    def verifies(self):
        try:
            compression = self.schema_compression
            topology = self.unresolved_topology
            completion = self.low_weight_completion
            return (
                self.digest == _digest(self._payload())
                and compression.digest == _digest(compression._payload())
                and topology.digest == _digest(topology._payload())
                and completion.digest == _digest(completion._payload())
                and all(row.digest == _digest(row._payload())
                        for row in completion.selected_witnesses)
                and completion.selected_rank
                == completion.selected_witness_count
                and self.finite_oriented_h1_completion
                == completion.finite_oriented_h1_killed
                and not compression.modulo_old_boundary_generation_tested
                and not compression.abstraction_is_complete_local_link_quotient
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError, GradedLocalSchemaCompletionError):
            return False


def _build_certificate(progress=None):
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    if progress:
        progress("rebuilding Work-2-33/34/35 semantic parents")
    square_parent, overlap_parent, long_parent = dn._semantic_parents(interface)
    if progress:
        progress("reassembling the rooted structural complex")
    rooted, polygons, details = rc._assemble(
        interface, parent, square_parent, overlap_parent, long_parent,
        diagnostics=True,
    )
    if progress:
        progress("reconstructing rooted H1 and the oriented skeleton")
    h1 = oc._extract_h1(interface, parent, rooted, polygons, details)
    if h1.digest != (
        "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
    ):
        raise GradedLocalSchemaCompletionError("the rooted H1 basis drifted")
    oriented_edges, oriented_vertices, edge_values = dn._oriented_skeleton(
        interface, parent, details, h1
    )
    if progress:
        progress("replaying the Work-2-38/39 spans and Work-2-40 quotient")
    work38, _internals = dn._candidate_audit(
        interface, parent, rooted, details, h1,
        oriented_edges, oriented_vertices, edge_values,
    )
    if work38.digest != (
        "c36110a24f87d5fefa268ab1f08ef4ca98d1ce54b88942187377e0367a622f79"
    ):
        raise GradedLocalSchemaCompletionError("the Work-2-38 audit drifted")
    pivots, _selected = dn._independent_rows(
        tuple(row.evaluation_mask for row in work38.candidates)
    )
    search = sc._candidate_families(
        interface, parent, details["base"], oriented_edges, edge_values,
        pivots,
    )
    if search.digest != (
        "3131685b1cd37db09a5a774b214f8f12cd57265a4f428742ba377cbff53db15d"
    ):
        raise GradedLocalSchemaCompletionError("the Work-2-39 search drifted")
    residual, _post240 = pc._post240_survivors(parent, h1, work38, search)
    if residual.digest != (
        "c949432c5c36120ff996230e23cda3b257abc1b660677cde9a8376876ea958da"
    ):
        raise GradedLocalSchemaCompletionError("the Work-2-40 quotient drifted")
    inverse = ro._inverse_synthesis(
        h1, details, oriented_edges, oriented_vertices, edge_values, residual
    )
    if inverse.digest != (
        "9411ef95b7e70ae5eb6c6a259a647051331e0c834f7acfa4d9afeefad111268e"
    ):
        raise GradedLocalSchemaCompletionError("the Work-2-41 inverse drifted")
    if progress:
        progress("compressing the 267 joins by move-support schema")
    compression = _compress_schemas(inverse, details["edge_order"])
    if progress:
        progress("diagnosing the 48 unresolved cycle topologies")
    topology = _diagnose_unresolved(
        h1, inverse, details["edge_order"], residual
    )
    if progress:
        progress("searching pairwise and triple zero-cost combinations")
    completion = _low_weight_completion(
        h1, inverse, details["edge_order"], edge_values, residual
    )
    statement = (
        "A global theorem remains conditional on replacing deterministic "
        "basis-derived attachments by a complete local schema presentation, "
        "killing every remaining finite class, and proving nonabelian and "
        "arbitrary-descendant coherence."
    )
    certificate = GradedLocalSchemaCompletionCertificate(
        parent_work41_digest=(
            "fcf260812231846f8db54fb402e2ea71e4492e2c2cf4ced33b65f792322b2003"
        ), parent_inverse_digest=inverse.digest,
        schema_compression=compression, unresolved_topology=topology,
        low_weight_completion=completion,
        finite_oriented_h1_completion=completion.finite_oriented_h1_killed,
        finite_descendant_reduction=False, global_theorem=False,
        conditional_statement=statement, digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if not certificate.verifies():
        raise GradedLocalSchemaCompletionError(
            "the Work-2-42 certificate failed"
        )
    return certificate


@lru_cache(maxsize=1)
def certify_graded_local_schema_completion():
    return _build_certificate()


def graded_local_schema_completion_table():
    certificate = certify_graded_local_schema_completion()
    return {
        "parent_work41_digest": certificate.parent_work41_digest,
        "parent_inverse_digest": certificate.parent_inverse_digest,
        "schema_compression": certificate.schema_compression._payload()
        + (certificate.schema_compression.digest,),
        "unresolved_topology": certificate.unresolved_topology._payload()
        + (certificate.unresolved_topology.digest,),
        "low_weight_completion": certificate.low_weight_completion._payload()
        + (certificate.low_weight_completion.digest,),
        "finite_oriented_h1_completion": (
            certificate.finite_oriented_h1_completion
        ),
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "digest": certificate.digest,
    }


def verifies_graded_local_schema_completion_table(table=None):
    expected = graded_local_schema_completion_table()
    return expected == (expected if table is None else table)
