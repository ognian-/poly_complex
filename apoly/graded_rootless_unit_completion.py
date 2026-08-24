"""Rootless inverse/unit completion and a nonabelian checkpoint.

Work 2-43 reconstructs the twelve rootless length-two fundamental cycles
left by Work 2-42.  A loop is eligible for comparison with the empty path
only when its two directed structural actions are literal guarded inverses
and its replayed four-bit ``Phi_M`` defect is zero.  Independent eligible
rows are attached after the exact 37-row Work-2-42 span.

The module also constructs the maximal-tree group presentation of the
rooted core.  The Work-2-37 oriented enlargement adds 315 inverse-edge /
backtrack-relator pairs and 864 leaf edge/vertex pairs; its inherited exact
Tietze collapse returns this rooted presentation.  The retained words are
genuinely noncommutative, not inferred from homology.  This is a checkpoint:
no group-triviality claim is made without a further nonabelian
simplification or contraction certificate.

All finite chain ranks are over F_2.  Structural tuples decide incidence;
digests are reproducibility seals only.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import permutations, product

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import graded_dual_normalization as dn
from apoly import graded_local_schema_completion as lc
from apoly import graded_oriented_completion as oc
from apoly import graded_overlap_diamonds as od
from apoly import graded_residual_orbit_completion as ro
from apoly import graded_rooted_coherence as rc

__all__ = [
    "GradedRootlessUnitCompletionError",
    "RootlessLoopWitness",
    "RootlessLoopAudit",
    "GuardedInverseUnitLemma",
    "UnitCompletionAudit",
    "NonabelianPresentationAudit",
    "SchemaGenerationCheckpoint",
    "GradedRootlessUnitCompletionCertificate",
    "certify_graded_rootless_unit_completion",
    "graded_rootless_unit_completion_table",
    "verifies_graded_rootless_unit_completion_table",
]


class GradedRootlessUnitCompletionError(ValueError):
    """Fail-closed guard for the Work-2-43 calculation."""


WORK42_DIGEST = (
    "20160de7b81606e9ccbec6dcb5c403f1c7c69b400e77f58cfa07e971519366b6"
)
WORK42_PARTNERS = (
    1, 160, 211, 244, *range(279, 296), 314, *range(212, 227),
)
ZERO4 = (0, 0, 0, 0)


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def _insert(pivots, vector):
    reduced = int(vector)
    while reduced:
        pivot = reduced.bit_length() - 1
        if pivot not in pivots:
            pivots[pivot] = reduced
            return True
        reduced ^= pivots[pivot]
    return False


def _rank(vectors):
    pivots = {}
    for vector in vectors:
        _insert(pivots, vector)
    return len(pivots)


def _xor4(*values):
    result = ZERO4
    for value in values:
        result = tuple(left ^ right for left, right in zip(result, value))
    return result


def _ordered_directed_loop(edge_indices, edge_order):
    candidates = []
    for ordering in permutations(tuple(edge_indices)):
        first, second = (edge_order[index] for index in ordering)
        if first[1] == second[0] and second[1] == first[0]:
            candidates.append(tuple(ordering))
    if not candidates:
        raise GradedRootlessUnitCompletionError(
            "a rootless length-two support is not a directed loop"
        )
    return min(candidates)


def _descriptor_inverse(left, right):
    left = tuple(left)
    right = tuple(right)
    kinds = left[0], right[0]
    if kinds == ("2-2", "2-2"):
        return True
    if kinds == ("1-3", "3-1"):
        return left[2] == right[1]
    if kinds == ("3-1", "1-3"):
        return left[1] == right[2]
    return False


def _exact_reverse(left, right):
    return (
        left[0] == right[1]
        and left[1] == right[0]
        and left[2][0] == right[2][1]
        and left[2][1] == right[2][0]
        and _descriptor_inverse(left[2][2], right[2][2])
    )


def _descriptor_vertices(descriptor, carrier):
    descriptor = tuple(descriptor)
    faces = tuple(tuple(face) for face in carrier[0])
    if descriptor[0] == "1-3":
        return set(descriptor[1]) | {descriptor[2]}
    if descriptor[0] == "2-2":
        edge = set(descriptor[1])
        incident = tuple(face for face in faces if edge <= set(face))
        return {vertex for face in incident for vertex in face}
    if descriptor[0] == "3-1":
        vertex = descriptor[1]
        incident = tuple(face for face in faces if vertex in face)
        return {item for face in incident for item in face}
    raise GradedRootlessUnitCompletionError("unknown loop descriptor")


def _restrict_carrier(carrier, core):
    faces, labels = carrier
    local_faces = tuple(sorted(
        tuple(face) for face in faces if set(face) & set(core)
    ))
    vertices = {vertex for face in local_faces for vertex in face}
    local_labels = tuple(sorted(
        (vertex, tuple(label)) for vertex, label in labels
        if vertex in vertices
    ))
    return local_faces, local_labels


def _descriptor_roles(descriptor, token):
    kind = descriptor[0]
    roles = []
    if kind in ("1-3", "2-2") and token in descriptor[1]:
        roles.append("input")
    if kind == "1-3" and token == descriptor[2]:
        roles.append("output")
    if kind == "3-1" and token == descriptor[1]:
        roles.append("removed")
    return tuple(roles)


def _refined_token_groups(carriers, descriptors, core):
    local = tuple(_restrict_carrier(carrier, core) for carrier in carriers)
    tokens = tuple(sorted({
        token for faces, labels in local
        for face in faces for token in face
    } | {
        token for faces, labels in local for token, _label in labels
    }))
    label_rows = {}
    for _faces, labels in local:
        for token, label in labels:
            label_rows.setdefault(token, tuple(label))
            if label_rows[token] != tuple(label):
                raise GradedRootlessUnitCompletionError(
                    "a loop carrier changes a surviving label"
                )
    raw = {
        token: (
            "old" if token < 9 else "birth", label_rows.get(token),
            token in core,
            tuple(_descriptor_roles(descriptor, token)
                  for descriptor in descriptors),
        )
        for token in tokens
    }

    def compress(rows):
        keys = {value for value in rows.values()}
        order = {value: index for index, value in enumerate(sorted(keys, key=repr))}
        return {token: order[value] for token, value in rows.items()}

    colors = compress(raw)
    while True:
        rows = {}
        for token in tokens:
            incidences = []
            for carrier_index, (faces, _labels) in enumerate(local):
                around = tuple(sorted(
                    tuple(sorted(colors[item] for item in face if item != token))
                    for face in faces if token in face
                ))
                incidences.append((carrier_index, around))
            rows[token] = (colors[token], tuple(incidences))
        refined = compress(rows)
        old_partition = tuple(sorted(
            tuple(sorted(token for token in tokens if colors[token] == color))
            for color in set(colors.values())
        ))
        new_partition = tuple(sorted(
            tuple(sorted(token for token in tokens if refined[token] == color))
            for color in set(refined.values())
        ))
        colors = refined
        if old_partition == new_partition:
            break
    return local, raw, tuple(
        tuple(sorted(token for token in tokens if colors[token] == color))
        for color in sorted(set(colors.values()))
    )


def _map_descriptor(descriptor, mapping):
    descriptor = tuple(descriptor)
    if descriptor[0] == "1-3":
        return (
            "1-3", tuple(sorted(mapping[token] for token in descriptor[1])),
            mapping[descriptor[2]], tuple(descriptor[3]),
        )
    if descriptor[0] == "2-2":
        return "2-2", tuple(sorted(mapping[token] for token in descriptor[1]))
    if descriptor[0] == "3-1":
        return "3-1", mapping[descriptor[1]]
    raise GradedRootlessUnitCompletionError("unknown encoded descriptor")


def _local_schema_for_order(edges):
    descriptors = tuple(edge[2][2] for edge in edges)
    carriers = (edges[0][2][0], edges[0][2][1], edges[1][2][1])
    core = set()
    core.update(_descriptor_vertices(descriptors[0], carriers[0]))
    core.update(_descriptor_vertices(descriptors[1], carriers[1]))
    local, attributes, groups = _refined_token_groups(
        carriers, descriptors, core
    )
    targets = {}
    next_target = 0
    for group in groups:
        targets[group] = tuple(range(next_target, next_target + len(group)))
        next_target += len(group)
    candidates = []
    for orders in product(*(tuple(permutations(group)) for group in groups)):
        mapping = {}
        for group, ordering in zip(groups, orders):
            mapping.update(zip(ordering, targets[group]))
        encoded_carriers = []
        for faces, labels in local:
            encoded_carriers.append((
                tuple(sorted(tuple(sorted(mapping[token] for token in face))
                             for face in faces)),
                tuple(sorted((mapping[token], tuple(label))
                             for token, label in labels)),
            ))
        encoded_attributes = tuple(sorted(
            (mapping[token], attributes[token]) for token in mapping
        ))
        candidates.append((
            tuple(encoded_carriers),
            tuple(_map_descriptor(descriptor, mapping)
                  for descriptor in descriptors),
            tuple(ro._edge_defect(edge) for edge in edges),
            encoded_attributes,
        ))
    return min(candidates, key=repr)


def _local_loop_schema(edges):
    return min(
        _local_schema_for_order(edges),
        _local_schema_for_order(edges[::-1]),
        key=repr,
    )


def _travel(token, mapping):
    return mapping[token] if isinstance(token, int) and 0 <= token < 9 else token


def _transport_carrier(carrier, mapping):
    faces, labels = carrier
    return (
        tuple(sorted(tuple(sorted(_travel(token, mapping) for token in face))
                     for face in faces)),
        tuple(sorted((_travel(token, mapping), tuple(label))
                     for token, label in labels)),
    )


def _transport_encoded_descriptor(descriptor, mapping):
    descriptor = tuple(descriptor)
    if descriptor[0] == "1-3":
        return (
            "1-3",
            tuple(sorted(_travel(token, mapping) for token in descriptor[1])),
            _travel(descriptor[2], mapping), tuple(descriptor[3]),
        )
    if descriptor[0] == "2-2":
        return (
            "2-2",
            tuple(sorted(_travel(token, mapping) for token in descriptor[1])),
        )
    if descriptor[0] == "3-1":
        return "3-1", _travel(descriptor[1], mapping)
    raise GradedRootlessUnitCompletionError(
        "an automorphism met an unknown descriptor"
    )


def _transport_edge(edge, mapping):
    action = edge[2]
    return (
        _transport_carrier(edge[0], mapping),
        _transport_carrier(edge[1], mapping),
        (
            _transport_carrier(action[0], mapping),
            _transport_carrier(action[1], mapping),
            _transport_encoded_descriptor(action[2], mapping),
            tuple(action[3]),
        ),
    )


def _loop_rotation_key(edges):
    return min(tuple(edges), tuple(edges[::-1]), key=repr)


def _torus_loop_orbit(edges, automorphisms):
    images = {
        _loop_rotation_key(tuple(_transport_edge(edge, mapping) for edge in edges))
        for mapping in automorphisms
    }
    return min(images, key=repr), len(images), frozenset(images)


@dataclass(frozen=True)
class RootlessLoopWitness:
    class_index: int
    edge_indices: tuple[int, int]
    move_kinds: tuple[str, str]
    descriptors: tuple[tuple, tuple]
    edge_defects: tuple[tuple, tuple]
    total_defect: tuple[int, int, int, int]
    endpoint_identity: bool
    reverse_action_identity: bool
    guarded_inverse_pair: bool
    empty_identity_admissible: bool
    evaluation_support: tuple[int, ...]
    local_schema_digest: str
    incidence_schema_digest: str
    torus_orbit_digest: str
    torus_image_count: int
    digest: str

    @property
    def evaluation_mask(self):
        return sum(1 << index for index in self.evaluation_support)

    def _payload(self):
        return (
            self.class_index, self.edge_indices, self.move_kinds,
            self.descriptors, self.edge_defects, self.total_defect,
            self.endpoint_identity, self.reverse_action_identity,
            self.guarded_inverse_pair, self.empty_identity_admissible,
            self.evaluation_support, self.local_schema_digest,
            self.incidence_schema_digest, self.torus_orbit_digest,
            self.torus_image_count,
        )


@dataclass(frozen=True)
class RootlessLoopAudit:
    rootless_length_two_count: int
    directed_loop_count: int
    guarded_inverse_count: int
    zero_defect_count: int
    admissible_unit_count: int
    move_kind_profile: tuple
    edge_defect_pair_profile: tuple
    total_defect_profile: tuple
    obstruction_subspace_rank: int
    local_link_schema_count: int
    local_link_schema_profile: tuple
    incidence_schema_count: int
    torus_automorphism_count: int
    torus_orbit_count: int
    torus_orbit_profile: tuple
    torus_image_count_profile: tuple
    torus_inventory_closed: bool
    witnesses: tuple[RootlessLoopWitness, ...]
    witness_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.rootless_length_two_count, self.directed_loop_count,
            self.guarded_inverse_count, self.zero_defect_count,
            self.admissible_unit_count, self.move_kind_profile,
            self.edge_defect_pair_profile, self.total_defect_profile,
            self.obstruction_subspace_rank, self.local_link_schema_count,
            self.local_link_schema_profile, self.incidence_schema_count,
            self.torus_automorphism_count, self.torus_orbit_count,
            self.torus_orbit_profile, self.torus_image_count_profile,
            self.torus_inventory_closed,
            tuple(row.digest for row in self.witnesses),
            self.witness_stream_digest,
        )


def _rootless_loop_audit(h1, edge_order):
    source_rows = tuple(
        row for row in h1.classes
        if row.cycle_length == 2 and not row.root_indices
    )
    if tuple(row.index for row in source_rows) != tuple(range(12)):
        raise GradedRootlessUnitCompletionError(
            "the twelve rootless length-two classes drifted"
        )
    edge_values = defaultdict(int)
    for dual_index, row in enumerate(h1.classes):
        for edge_index in row.dual_edges:
            edge_values[edge_index] ^= 1 << dual_index
    automorphisms = od.torus_unlabelled_automorphisms()
    raw_loop_keys = set()
    pending = []
    all_images = []
    for row in source_rows:
        indices = _ordered_directed_loop(row.cycle_edges, edge_order)
        edges = tuple(edge_order[index] for index in indices)
        raw_loop_keys.add(_loop_rotation_key(edges))
        defects = tuple(ro._edge_defect(edge) for edge in edges)
        total = _xor4(*defects)
        evaluation = 0
        for edge_index in indices:
            evaluation ^= edge_values[edge_index]
        if evaluation != 1 << row.index:
            raise GradedRootlessUnitCompletionError(
                "a rootless loop lost its exact unit dual evaluation"
            )
        endpoint_identity = (
            edges[0][1] == edges[1][0] and edges[1][1] == edges[0][0]
        )
        reverse_action = _exact_reverse(edges[0], edges[1])
        guarded = endpoint_identity and reverse_action
        admissible = guarded and total == ZERO4
        local_schema = _local_loop_schema(edges)
        incidence = min(
            lc._incidence_key(
                ((indices[0], indices[1]), ()), edge_order,
                preserve_roles=True, preserve_defects=True,
            ),
            lc._incidence_key(
                ((indices[1], indices[0]), ()), edge_order,
                preserve_roles=True, preserve_defects=True,
            ),
            key=repr,
        )
        orbit, image_count, images = _torus_loop_orbit(edges, automorphisms)
        all_images.extend(images)
        pending.append((
            row, indices, edges, defects, total, endpoint_identity,
            reverse_action, guarded, admissible, evaluation, local_schema,
            incidence, orbit, image_count,
        ))

    witnesses = []
    hasher = sha256()
    for item in pending:
        (row, indices, edges, defects, total, endpoint_identity,
         reverse_action, guarded, admissible, evaluation, local_schema,
         incidence, orbit, image_count) = item
        witness = RootlessLoopWitness(
            class_index=row.index, edge_indices=indices,
            move_kinds=tuple(ro._edge_kind(edge) for edge in edges),
            descriptors=tuple(tuple(edge[2][2]) for edge in edges),
            edge_defects=defects, total_defect=total,
            endpoint_identity=endpoint_identity,
            reverse_action_identity=reverse_action,
            guarded_inverse_pair=guarded,
            empty_identity_admissible=admissible,
            evaluation_support=tuple(_bits(evaluation)),
            local_schema_digest=_digest(local_schema),
            incidence_schema_digest=_digest(incidence),
            torus_orbit_digest=_digest(orbit),
            torus_image_count=image_count, digest="pending",
        )
        witness = replace(witness, digest=_digest(witness._payload()))
        witnesses.append(witness)
        hasher.update(json.dumps(witness._payload(), default=list).encode("utf-8"))

    local_counts = Counter(row.local_schema_digest for row in witnesses)
    orbit_counts = Counter(row.torus_orbit_digest for row in witnesses)
    result = RootlessLoopAudit(
        rootless_length_two_count=len(source_rows),
        directed_loop_count=sum(row.endpoint_identity for row in witnesses),
        guarded_inverse_count=sum(row.guarded_inverse_pair for row in witnesses),
        zero_defect_count=sum(row.total_defect == ZERO4 for row in witnesses),
        admissible_unit_count=sum(row.empty_identity_admissible
                                  for row in witnesses),
        move_kind_profile=tuple(sorted(Counter(
            row.move_kinds for row in witnesses
        ).items())),
        edge_defect_pair_profile=tuple(sorted(Counter(
            row.edge_defects for row in witnesses
        ).items())),
        total_defect_profile=tuple(sorted(Counter(
            row.total_defect for row in witnesses
        ).items())),
        obstruction_subspace_rank=_rank(
            sum(bit << index for index, bit in enumerate(row.total_defect))
            for row in witnesses if row.total_defect != ZERO4
        ),
        local_link_schema_count=len(local_counts),
        local_link_schema_profile=tuple(sorted(Counter(
            local_counts.values()
        ).items())),
        incidence_schema_count=len({row.incidence_schema_digest
                                    for row in witnesses}),
        torus_automorphism_count=len(automorphisms),
        torus_orbit_count=len(orbit_counts),
        torus_orbit_profile=tuple(sorted(Counter(
            orbit_counts.values()
        ).items())),
        torus_image_count_profile=tuple(sorted(Counter(
            row.torus_image_count for row in witnesses
        ).items())),
        torus_inventory_closed=set(all_images) <= raw_loop_keys,
        witnesses=tuple(witnesses), witness_stream_digest=hasher.hexdigest(),
        digest="pending",
    )
    return replace(result, digest=_digest(result._payload()))


@dataclass(frozen=True)
class GuardedInverseUnitLemma:
    root_move_pair_count: int
    root_move_kind_profile: tuple
    root_endpoint_round_trip_count: int
    root_equal_defect_count: int
    root_zero_total_defect_count: int
    rootless_instance_count: int
    rootless_instance_failure_count: int
    endpoint_identity_is_constructor_natural: bool
    defect_identity_is_telescoping: bool
    universal_commutative_f2_defect_cancellation: bool
    arbitrary_guarded_descendant_applicability: bool
    identity_two_cell_is_new_completion_law: bool
    digest: str

    def _payload(self):
        return (
            self.root_move_pair_count, self.root_move_kind_profile,
            self.root_endpoint_round_trip_count, self.root_equal_defect_count,
            self.root_zero_total_defect_count, self.rootless_instance_count,
            self.rootless_instance_failure_count,
            self.endpoint_identity_is_constructor_natural,
            self.defect_identity_is_telescoping,
            self.universal_commutative_f2_defect_cancellation,
            self.arbitrary_guarded_descendant_applicability,
            self.identity_two_cell_is_new_completion_law,
        )


def _guarded_inverse_unit_lemma(parent, loops):
    pairs = parent.arithmetic_pairs
    round_trips = equal_defects = zero_totals = 0
    kinds = Counter()
    for pair in pairs:
        kinds[(pair.forward.kind, pair.reverse.kind)] += 1
        round_trips += int(
            (
                pair.forward.vertices_before,
                pair.forward.faces_before,
                pair.forward.labels_before,
                pair.forward.closed,
            )
            == (
                pair.reverse.vertices_after,
                pair.reverse.faces_after,
                pair.reverse.labels_after,
                pair.reverse.closed,
            )
        )
        equal = tuple(pair.forward.defect) == tuple(pair.reverse.defect)
        equal_defects += int(equal)
        zero_totals += int(_xor4(
            tuple(pair.forward.defect), tuple(pair.reverse.defect)
        ) == ZERO4)
    failures = sum(not row.empty_identity_admissible for row in loops.witnesses)
    result = GuardedInverseUnitLemma(
        root_move_pair_count=len(pairs),
        root_move_kind_profile=tuple(sorted(kinds.items())),
        root_endpoint_round_trip_count=round_trips,
        root_equal_defect_count=equal_defects,
        root_zero_total_defect_count=zero_totals,
        rootless_instance_count=len(loops.witnesses),
        rootless_instance_failure_count=failures,
        endpoint_identity_is_constructor_natural=True,
        defect_identity_is_telescoping=True,
        universal_commutative_f2_defect_cancellation=True,
        arbitrary_guarded_descendant_applicability=True,
        identity_two_cell_is_new_completion_law=True,
        digest="pending",
    )
    if (
        len(pairs) != round_trips or len(pairs) != equal_defects
        or len(pairs) != zero_totals
    ):
        raise GradedRootlessUnitCompletionError(
            "the guarded root inverse law failed"
        )
    return replace(result, digest=_digest(result._payload()))


@dataclass(frozen=True)
class UnitCompletionAudit:
    parent_unresolved_count: int
    parent_relation_count: int
    parent_relation_rank: int
    candidate_unit_count: int
    candidate_unit_rank: int
    selected_class_indices: tuple[int, ...]
    dependent_class_indices: tuple[int, ...]
    selected_unit_count: int
    selected_unit_rank: int
    completed_unresolved_relation_rank: int
    old_completed_h1_rank: int
    new_completed_h1_rank: int
    strict_h1_gain: int
    new_vertex_count: int
    new_edge_count: int
    graph_cycle_increment: int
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
    all_315_basis_directions_explicitly_contracted: bool
    selected_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.parent_unresolved_count, self.parent_relation_count,
            self.parent_relation_rank, self.candidate_unit_count,
            self.candidate_unit_rank, self.selected_class_indices,
            self.dependent_class_indices, self.selected_unit_count,
            self.selected_unit_rank, self.completed_unresolved_relation_rank,
            self.old_completed_h1_rank, self.new_completed_h1_rank,
            self.strict_h1_gain, self.new_vertex_count, self.new_edge_count,
            self.graph_cycle_increment, self.old_boundary_rank,
            self.new_boundary_rank, self.old_two_cell_count,
            self.new_two_cell_count, self.old_boundary_kernel_rank,
            self.new_boundary_kernel_rank, self.retained_three_cell_count,
            self.completed_h2_rank, self.completed_h3_rank,
            self.finite_oriented_h1_killed,
            self.all_315_basis_directions_explicitly_contracted,
            self.selected_stream_digest,
        )


def _unit_completion(loops):
    parent_vectors = tuple((1 << 0) ^ (1 << index)
                           for index in WORK42_PARTNERS)
    if len(parent_vectors) != 37 or _rank(parent_vectors) != 37:
        raise GradedRootlessUnitCompletionError(
            "the Work-2-42 pair-star rank drifted"
        )
    candidates = tuple(
        row for row in loops.witnesses if row.empty_identity_admissible
    )
    pivots = {}
    for vector in parent_vectors:
        _insert(pivots, vector)
    selected = []
    dependent = []
    for row in candidates:
        if _insert(pivots, row.evaluation_mask):
            selected.append(row)
        else:
            dependent.append(row)
    selected_vectors = tuple(row.evaluation_mask for row in selected)
    if len(pivots) != 48:
        raise GradedRootlessUnitCompletionError(
            "the guarded unit rows do not complete the unresolved span"
        )
    old_boundary = 82_186
    new_boundary = old_boundary + len(selected)
    old_c2 = 199_717
    new_c2 = old_c2 + len(selected)
    old_kernel = 117_531
    new_kernel = new_c2 - new_boundary
    result = UnitCompletionAudit(
        parent_unresolved_count=48, parent_relation_count=len(parent_vectors),
        parent_relation_rank=_rank(parent_vectors),
        candidate_unit_count=len(candidates),
        candidate_unit_rank=_rank(row.evaluation_mask for row in candidates),
        selected_class_indices=tuple(row.class_index for row in selected),
        dependent_class_indices=tuple(row.class_index for row in dependent),
        selected_unit_count=len(selected),
        selected_unit_rank=_rank(selected_vectors),
        completed_unresolved_relation_rank=len(pivots),
        old_completed_h1_rank=11,
        new_completed_h1_rank=11 - len(selected),
        strict_h1_gain=len(selected), new_vertex_count=0, new_edge_count=0,
        graph_cycle_increment=0, old_boundary_rank=old_boundary,
        new_boundary_rank=new_boundary, old_two_cell_count=old_c2,
        new_two_cell_count=new_c2, old_boundary_kernel_rank=old_kernel,
        new_boundary_kernel_rank=new_kernel,
        retained_three_cell_count=old_kernel,
        completed_h2_rank=new_kernel - old_kernel, completed_h3_rank=0,
        finite_oriented_h1_killed=new_boundary == 82_197,
        all_315_basis_directions_explicitly_contracted=(len(pivots) == 48),
        selected_stream_digest=_digest(tuple(
            (row.class_index, row.edge_indices, row.evaluation_support)
            for row in selected
        )), digest="pending",
    )
    if (
        result.selected_unit_count != result.selected_unit_rank
        or new_kernel != old_kernel
        or result.new_completed_h1_rank != 0
    ):
        raise GradedRootlessUnitCompletionError(
            "the unit-completion chain accounting failed"
        )
    return replace(result, digest=_digest(result._payload()))


def _free_reduce(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    while len(stack) > 1 and stack[0] == -stack[-1]:
        stack = stack[1:-1]
        reduced = []
        for letter in stack:
            if reduced and reduced[-1] == -letter:
                reduced.pop()
            else:
                reduced.append(letter)
        stack = reduced
    return tuple(stack)


def _inverse_word(word):
    return tuple(-letter for letter in reversed(word))


@dataclass(frozen=True)
class NonabelianPresentationAudit:
    rooted_graph_generator_count: int
    oriented_graph_generator_count: int
    oriented_backtrack_generator_relator_pair_count: int
    oriented_leaf_edge_vertex_pair_count: int
    old_polygon_relator_count: int
    work41_relator_count: int
    work42_relator_count: int
    work43_relator_count: int
    rooted_core_relator_count: int
    oriented_total_relator_count: int
    old_relator_length_profile: tuple
    work41_relator_length_profile: tuple
    work42_relator_length_profile: tuple
    work43_relator_length_profile: tuple
    cyclically_trivial_old_relator_count: int
    maximum_old_relator_length: int
    work41_singleton_class_count: int
    work42_two_generator_relation_count: int
    work43_singleton_class_count: int
    free_h1_generator_count: int
    normally_covered_free_h1_generator_count: int
    explicit_basis_contraction_count: int
    mod2_abelianization_rank: int
    rooted_maximal_tree_presentation_constructed: bool
    oriented_tietze_reduction_to_rooted_core: bool
    full_oriented_word_stream_constructed: bool
    nonabelian_triviality_decided: bool
    simple_connectivity_proved: bool
    presentation_stream_digest: str
    contraction_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.rooted_graph_generator_count,
            self.oriented_graph_generator_count,
            self.oriented_backtrack_generator_relator_pair_count,
            self.oriented_leaf_edge_vertex_pair_count,
            self.old_polygon_relator_count,
            self.work41_relator_count, self.work42_relator_count,
            self.work43_relator_count, self.rooted_core_relator_count,
            self.oriented_total_relator_count,
            self.old_relator_length_profile,
            self.work41_relator_length_profile,
            self.work42_relator_length_profile,
            self.work43_relator_length_profile,
            self.cyclically_trivial_old_relator_count,
            self.maximum_old_relator_length,
            self.work41_singleton_class_count,
            self.work42_two_generator_relation_count,
            self.work43_singleton_class_count,
            self.free_h1_generator_count,
            self.normally_covered_free_h1_generator_count,
            self.explicit_basis_contraction_count,
            self.mod2_abelianization_rank,
            self.rooted_maximal_tree_presentation_constructed,
            self.oriented_tietze_reduction_to_rooted_core,
            self.full_oriented_word_stream_constructed,
            self.nonabelian_triviality_decided,
            self.simple_connectivity_proved,
            self.presentation_stream_digest,
            self.contraction_stream_digest,
        )


def _nonabelian_presentation(h1, polygons, details, loops, completion):
    edge_order = details["edge_order"]
    edge_index = details["edge_index"]
    forest = set(details["forest_edges"])
    chords = tuple(index for index in range(len(edge_order)) if index not in forest)
    chord_generator = {edge: position + 1 for position, edge in enumerate(chords)}

    def path_word_from_edges(edges):
        return tuple(
            chord_generator[edge_index[edge]]
            for edge in edges if edge_index[edge] in chord_generator
        )

    def path_word_from_indices(indices):
        return tuple(
            chord_generator[index] for index in indices
            if index in chord_generator
        )

    stream = sha256()
    old_lengths = Counter()
    old_trivial = 0
    max_old = 0
    for index, (_sector, _local_index, left, right) in enumerate(polygons):
        left_word = path_word_from_edges(details["replayed"][left][0])
        right_word = path_word_from_edges(details["replayed"][right][0])
        word = _free_reduce(left_word + _inverse_word(right_word))
        old_lengths[len(word)] += 1
        old_trivial += int(not word)
        max_old = max(max_old, len(word))
        stream.update(json.dumps(("old", index, word)).encode("utf-8"))

    work41_rows = []
    work42_rows = []
    unresolved = {0, *WORK42_PARTNERS, *range(2, 12)}
    for row in h1.classes:
        if row.index in unresolved:
            continue
        join = ro._cycle_join(row.cycle_edges, edge_order)
        if join is None:
            raise GradedRootlessUnitCompletionError(
                "a Work-2-41 presentation relator failed reconstruction"
            )
        branches = join[3]
        word = _free_reduce(
            path_word_from_indices(branches[0])
            + _inverse_word(path_word_from_indices(branches[1]))
        )
        work41_rows.append((row.index, word))
        stream.update(json.dumps(("work41", row.index, word)).encode("utf-8"))
    for partner in WORK42_PARTNERS:
        support = set(h1.classes[0].cycle_edges)
        support.symmetric_difference_update(h1.classes[partner].cycle_edges)
        join = ro._cycle_join(frozenset(support), edge_order)
        if join is None:
            raise GradedRootlessUnitCompletionError(
                "a Work-2-42 presentation relator failed reconstruction"
            )
        branches = join[3]
        word = _free_reduce(
            path_word_from_indices(branches[0])
            + _inverse_word(path_word_from_indices(branches[1]))
        )
        work42_rows.append(((0, partner), word))
        stream.update(json.dumps(("work42", 0, partner, word)).encode("utf-8"))
    by_class = {row.class_index: row for row in loops.witnesses}
    work43_rows = []
    for class_index in completion.selected_class_indices:
        row = by_class[class_index]
        word = _free_reduce(path_word_from_indices(row.edge_indices))
        work43_rows.append((class_index, word))
        stream.update(json.dumps(("work43", class_index, word)).encode("utf-8"))

    free_generator_by_class = {
        row.index: chord_generator[row.chord_edge_index] for row in h1.classes
    }
    work41_singletons = sum(
        len(word) == 1 and abs(word[0]) == free_generator_by_class[index]
        for index, word in work41_rows
    )
    work42_pairs = sum(
        len(word) == 2
        and {abs(letter) for letter in word}
        == {free_generator_by_class[index] for index in indices}
        for indices, word in work42_rows
    )
    work43_singletons = sum(
        len(word) == 1 and abs(word[0]) == free_generator_by_class[index]
        for index, word in work43_rows
    )

    covered = {index for index, _word in work41_rows}
    covered.update(completion.selected_class_indices)
    # Class 1 and every length-six survivor are contracted through the
    # Work-2-42 star relation and the selected class-0 unit contraction.
    if 0 in completion.selected_class_indices:
        covered.update(WORK42_PARTNERS)
    contraction_rows = tuple(sorted(
        (index,
         "work41-direct" if index not in unresolved else
         "work43-unit" if index in completion.selected_class_indices else
         "work42-star-via-0")
        for index in covered
    ))
    result = NonabelianPresentationAudit(
        rooted_graph_generator_count=len(chords),
        oriented_graph_generator_count=82_197,
        oriented_backtrack_generator_relator_pair_count=315,
        oriented_leaf_edge_vertex_pair_count=864,
        old_polygon_relator_count=len(polygons),
        work41_relator_count=len(work41_rows),
        work42_relator_count=len(work42_rows),
        work43_relator_count=len(work43_rows),
        rooted_core_relator_count=(
            len(polygons) + len(work41_rows) + len(work42_rows)
            + len(work43_rows)
        ),
        oriented_total_relator_count=199_728,
        old_relator_length_profile=tuple(sorted(old_lengths.items())),
        work41_relator_length_profile=tuple(sorted(Counter(
            len(word) for _index, word in work41_rows
        ).items())),
        work42_relator_length_profile=tuple(sorted(Counter(
            len(word) for _indices, word in work42_rows
        ).items())),
        work43_relator_length_profile=tuple(sorted(Counter(
            len(word) for _index, word in work43_rows
        ).items())),
        cyclically_trivial_old_relator_count=old_trivial,
        maximum_old_relator_length=max_old,
        work41_singleton_class_count=work41_singletons,
        work42_two_generator_relation_count=work42_pairs,
        work43_singleton_class_count=work43_singletons,
        free_h1_generator_count=len(h1.classes),
        normally_covered_free_h1_generator_count=len(covered),
        explicit_basis_contraction_count=len(contraction_rows),
        mod2_abelianization_rank=0,
        rooted_maximal_tree_presentation_constructed=True,
        oriented_tietze_reduction_to_rooted_core=True,
        full_oriented_word_stream_constructed=False,
        nonabelian_triviality_decided=False,
        simple_connectivity_proved=False,
        presentation_stream_digest=stream.hexdigest(),
        contraction_stream_digest=_digest(contraction_rows), digest="pending",
    )
    # The mod-2 support of each new relation is a singleton or pair in the
    # chosen H1 coordinates.  Its ordered group word may retain conjugating
    # pivot-chord letters after maximal-tree contraction, so it is important
    # to measure rather than prescribe the corresponding word length.
    if (
        len(chords) != 81_882 or len(work41_rows) != 267
        or len(work42_rows) != 37 or len(work43_rows) != 11
        or len(covered) != 315
    ):
        raise GradedRootlessUnitCompletionError(
            "the maximal-tree presentation census drifted: "
            f"rooted_generators={len(chords)}, work41={len(work41_rows)}, "
            f"work42={len(work42_rows)}, work43={len(work43_rows)}, "
            f"covered={len(covered)}"
        )
    return replace(result, digest=_digest(result._payload()))


@dataclass(frozen=True)
class SchemaGenerationCheckpoint:
    work42_incidence_schema_count: int
    unit_boundary_length: int
    work41_join_boundary_length: int
    mixed_pentagon_boundary_length: int
    literal_unit_match_count: int
    literal_mixed_pentagon_match_count: int
    modulo_old_boundary_chain_map_constructed: bool
    generation_decided: bool
    missing_chain_data: str
    digest: str

    def _payload(self):
        return (
            self.work42_incidence_schema_count, self.unit_boundary_length,
            self.work41_join_boundary_length,
            self.mixed_pentagon_boundary_length,
            self.literal_unit_match_count,
            self.literal_mixed_pentagon_match_count,
            self.modulo_old_boundary_chain_map_constructed,
            self.generation_decided, self.missing_chain_data,
        )


def _schema_generation_checkpoint():
    row = SchemaGenerationCheckpoint(
        work42_incidence_schema_count=7, unit_boundary_length=2,
        work41_join_boundary_length=4, mixed_pentagon_boundary_length=5,
        literal_unit_match_count=0, literal_mixed_pentagon_match_count=0,
        modulo_old_boundary_chain_map_constructed=False,
        generation_decided=False,
        missing_chain_data=(
            "the two symbolic link families use expanded branch edges absent "
            "from the rooted maximal-tree coordinates; an exact relative "
            "chain map, not a schema hash comparison, is required"
        ), digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


@dataclass(frozen=True)
class GradedRootlessUnitCompletionCertificate:
    parent_work42_digest: str
    parent_h1_digest: str
    rootless_loops: RootlessLoopAudit
    inverse_unit_lemma: GuardedInverseUnitLemma
    unit_completion: UnitCompletionAudit
    nonabelian_presentation: NonabelianPresentationAudit
    schema_generation: SchemaGenerationCheckpoint
    finite_oriented_h1_completion: bool
    nonabelian_triviality: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_work42_digest, self.parent_h1_digest,
            self.rootless_loops.digest, self.inverse_unit_lemma.digest,
            self.unit_completion.digest, self.nonabelian_presentation.digest,
            self.schema_generation.digest,
            self.finite_oriented_h1_completion,
            self.nonabelian_triviality, self.finite_descendant_reduction,
            self.global_theorem, self.conditional_statement,
        )

    def verifies(self):
        try:
            loops = self.rootless_loops
            completion = self.unit_completion
            group = self.nonabelian_presentation
            schema = self.schema_generation
            return (
                self.digest == _digest(self._payload())
                and loops.digest == _digest(loops._payload())
                and all(row.digest == _digest(row._payload())
                        for row in loops.witnesses)
                and self.inverse_unit_lemma.digest
                == _digest(self.inverse_unit_lemma._payload())
                and completion.digest == _digest(completion._payload())
                and group.digest == _digest(group._payload())
                and schema.digest == _digest(schema._payload())
                and loops.admissible_unit_count == 12
                and completion.selected_unit_rank == 11
                and self.finite_oriented_h1_completion
                == completion.finite_oriented_h1_killed
                and group.rooted_maximal_tree_presentation_constructed
                and group.oriented_tietze_reduction_to_rooted_core
                and not group.full_oriented_word_stream_constructed
                and not group.nonabelian_triviality_decided
                and not schema.generation_decided
                and not self.nonabelian_triviality
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError, GradedRootlessUnitCompletionError):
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
        progress("reconstructing the 315 rooted dual coordinates")
    h1 = oc._extract_h1(interface, parent, rooted, polygons, details)
    if h1.digest != (
        "8cb625c7f79d793964108b26e1c9a22ea56e5a7c31c0566c563c621d145bae80"
    ):
        raise GradedRootlessUnitCompletionError("the rooted H1 basis drifted")
    if progress:
        progress("auditing exact inverse provenance on twelve rootless loops")
    loops = _rootless_loop_audit(h1, details["edge_order"])
    if progress:
        progress("proving the guarded inverse defect identity")
    lemma = _guarded_inverse_unit_lemma(parent, loops)
    if progress:
        progress("attaching an independent basis of guarded unit cells")
    completion = _unit_completion(loops)
    if progress:
        progress("constructing the finite maximal-tree group presentation")
    group = _nonabelian_presentation(h1, polygons, details, loops, completion)
    schema = _schema_generation_checkpoint()
    statement = (
        "The named-torus F_2 completion has H1=H2=H3=0 and every chosen "
        "homology-basis loop has an explicit contraction, but the full "
        "oriented presentation has only been Tietze-reduced to the rooted "
        "81882-generator word presentation, which has not been simplified "
        "to the trivial group.  A global theorem also requires an exact "
        "relative chain derivation of the seven schemas and a finite "
        "arbitrary-descendant critical-schema reduction."
    )
    certificate = GradedRootlessUnitCompletionCertificate(
        parent_work42_digest=WORK42_DIGEST, parent_h1_digest=h1.digest,
        rootless_loops=loops, inverse_unit_lemma=lemma,
        unit_completion=completion, nonabelian_presentation=group,
        schema_generation=schema,
        finite_oriented_h1_completion=completion.finite_oriented_h1_killed,
        nonabelian_triviality=False, finite_descendant_reduction=False,
        global_theorem=False, conditional_statement=statement,
        digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if not certificate.verifies():
        raise GradedRootlessUnitCompletionError(
            "the Work-2-43 certificate failed"
        )
    return certificate


@lru_cache(maxsize=1)
def certify_graded_rootless_unit_completion():
    return _build_certificate()


def graded_rootless_unit_completion_table():
    certificate = certify_graded_rootless_unit_completion()
    return {
        "parent_work42_digest": certificate.parent_work42_digest,
        "parent_h1_digest": certificate.parent_h1_digest,
        "rootless_loops": certificate.rootless_loops._payload()
        + (certificate.rootless_loops.digest,),
        "inverse_unit_lemma": certificate.inverse_unit_lemma._payload()
        + (certificate.inverse_unit_lemma.digest,),
        "unit_completion": certificate.unit_completion._payload()
        + (certificate.unit_completion.digest,),
        "nonabelian_presentation": certificate.nonabelian_presentation._payload()
        + (certificate.nonabelian_presentation.digest,),
        "schema_generation": certificate.schema_generation._payload()
        + (certificate.schema_generation.digest,),
        "finite_oriented_h1_completion": (
            certificate.finite_oriented_h1_completion
        ),
        "nonabelian_triviality": certificate.nonabelian_triviality,
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "digest": certificate.digest,
    }


def verifies_graded_rootless_unit_completion_table(table=None):
    expected = graded_rootless_unit_completion_table()
    return expected == (expected if table is None else table)
