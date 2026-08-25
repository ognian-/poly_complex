"""Constructor-pair germs and a depth-two saturation probe.

This module performs the bounded completeness experiment proposed after
Work 2-46.  It enumerates every unordered pair in the guarded arithmetic
menu of three sources: the named torus root, one canonical stellar
descendant, and a second stellar descendant born in the first new star.

The classification is deliberately parameterized.  A carrier germ retains
every face meeting the union of the two closed move supports, old/birth
provenance, the two guarded descriptors, and the equality pattern of all
source and requested stellar labels.  It quotients concrete vertex names,
birth names, exterior faces, and concrete values of the labels.  Exact
canonical tuples decide equality; hashes only seal them.

Five constructor laws are recognized: disjoint interchange, same-face
stellar birth, incident stellar/flip pentagon, guarded inverse/unit whisker,
and the residual overlap diamond/long family.  Representative instances of
the first four are replayed literally.  Root overlaps inherit the complete
Work-2-33--35 census; descendant overlap representatives receive an exact-
support then one-ring shallow residual probe.  Shallow misses are retained
as explicit depth-two obligations rather than launching the million-path
Work-2-35 search independently for hundreds of already non-saturating
descendant signatures.

This is a finite probe on one named labelled torus and one canonical stellar
chain.  In particular, failure of exact germ saturation is not a no-go
theorem, while success would still require a symbolic arbitrary-depth
induction.  The module never promotes finite descendant reduction merely
from the bounded census.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations, product

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import graded_long_resolutions as lr
from apoly import graded_overlap_diamonds as od
from apoly import graded_residual_orbit_completion as ro
from apoly import graded_rooted_coherence as rc
from apoly import graded_survivor_completion as sc
from apoly import phi_m as pm

__all__ = [
    "GradedConstructorPairRegistryError",
    "GenerationInteractionAudit",
    "GermResolutionWitness",
    "GradedConstructorPairRegistryCertificate",
    "certify_graded_constructor_pair_registry",
    "graded_constructor_pair_registry_table",
    "verifies_graded_constructor_pair_registry_table",
]


class GradedConstructorPairRegistryError(ValueError):
    """Fail-closed guard for the bounded constructor-pair registry."""


WORK35_DIGEST = "f3dc7d27b2a34979216c41041c2844ee7d7e16a2ef5385b4bef58478e3af1c01"


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _kind_pair(descriptors) -> tuple[str, str]:
    return tuple(sorted((descriptors[0][0], descriptors[1][0])))


def _xor4(*values) -> tuple[int, int, int, int]:
    return od._xor4(*values)


def _apply(interface, carrier, descriptor, before_phi=None):
    before_phi = od._payload(carrier) if before_phi is None else before_phi
    return od._replay_transported_residual(carrier, descriptor, before_phi)


def _descriptor_roles(descriptor, vertex) -> tuple[str, ...]:
    descriptor = tuple(descriptor)
    if descriptor[0] == "1-3":
        return ("stellar-face",) if vertex in descriptor[1] else ()
    if descriptor[0] == "2-2":
        return ("flip-edge",) if vertex in descriptor[1] else ()
    if descriptor[0] == "3-1":
        return ("removed",) if vertex == descriptor[1] else ()
    raise GradedConstructorPairRegistryError("another descriptor kind appeared")


def _label_signature(label, local_labels, descriptors) -> tuple:
    requested = tuple(
        tuple(descriptor[2]) if descriptor[0] == "1-3" else None
        for descriptor in descriptors
    )
    return (
        sum(tuple(value) == tuple(label) for value in local_labels.values()),
        tuple(value is not None and tuple(value) == tuple(label)
              for value in requested),
        sum(value is not None and tuple(value) == tuple(label)
            for value in requested),
    )


def _compress(rows):
    keys = sorted(set(rows.values()), key=repr)
    order = {value: index for index, value in enumerate(keys)}
    return {token: order[value] for token, value in rows.items()}


def _normalize_label_ids(mapped_labels, mapped_descriptors):
    order = {}

    def label_id(value):
        value = tuple(value)
        if value not in order:
            order[value] = len(order)
        return order[value]

    labels = tuple(
        (vertex, label_id(label)) for vertex, label in sorted(mapped_labels)
    )
    descriptors = []
    for descriptor in mapped_descriptors:
        if descriptor[0] == "1-3":
            descriptors.append((descriptor[0], descriptor[1],
                                label_id(descriptor[2])))
        else:
            descriptors.append(descriptor)
    return labels, tuple(descriptors)


def _map_descriptor(descriptor, mapping):
    descriptor = tuple(descriptor)
    if descriptor[0] == "1-3":
        return (
            "1-3", tuple(sorted(mapping[vertex] for vertex in descriptor[1])),
            tuple(descriptor[2]),
        )
    if descriptor[0] == "2-2":
        return "2-2", tuple(sorted(mapping[vertex] for vertex in descriptor[1]))
    if descriptor[0] == "3-1":
        return "3-1", mapping[descriptor[1]]
    raise GradedConstructorPairRegistryError("another descriptor kind appeared")


def _canonical_germ_for_order(source, descriptors, retain_label_equalities=True,
                              return_mapping=False):
    """Return the exact local tuple for one ordering of a move pair."""
    descriptors = tuple(tuple(descriptor) for descriptor in descriptors)
    core = set()
    for descriptor in descriptors:
        core.update(od._candidate_support(source, descriptor))
    local_faces = tuple(
        face for face in source.face_tuple if set(face) & core
    )
    vertices = tuple(sorted({vertex for face in local_faces for vertex in face}))
    source_labels = dict(source.labels)
    local_labels = {vertex: tuple(source_labels[vertex]) for vertex in vertices}

    raw = {
        vertex: (
            "old" if vertex < 9 else "birth",
            vertex in core,
            tuple(_descriptor_roles(descriptor, vertex)
                  for descriptor in descriptors),
            (_label_signature(local_labels[vertex], local_labels, descriptors)
             if retain_label_equalities else ("symbolic-label-parameter",)),
        )
        for vertex in vertices
    }
    colors = _compress(raw)
    while True:
        rows = {}
        for vertex in vertices:
            around = tuple(sorted(
                tuple(sorted(colors[item] for item in face if item != vertex))
                for face in local_faces if vertex in face
            ))
            rows[vertex] = colors[vertex], around
        refined = _compress(rows)
        old_partition = frozenset(
            frozenset(token for token in vertices if colors[token] == color)
            for color in set(colors.values())
        )
        new_partition = frozenset(
            frozenset(token for token in vertices if refined[token] == color)
            for color in set(refined.values())
        )
        colors = refined
        if old_partition == new_partition:
            break

    groups = tuple(
        tuple(sorted(vertex for vertex in vertices if colors[vertex] == color))
        for color in sorted(set(colors.values()))
    )
    targets = {}
    offset = 0
    for group in groups:
        targets[group] = tuple(range(offset, offset + len(group)))
        offset += len(group)
    permutation_count = 1
    for group in groups:
        value = 1
        for number in range(2, len(group) + 1):
            value *= number
        permutation_count *= value
    if permutation_count > 50_000:
        raise GradedConstructorPairRegistryError(
            "a carrier-germ color class exceeded the exact canonical budget"
        )

    candidates = []
    for orders in product(*(tuple(permutations(group)) for group in groups)):
        mapping = {}
        for group, ordering in zip(groups, orders):
            mapping.update(zip(ordering, targets[group]))
        mapped_faces = tuple(sorted(
            tuple(sorted(mapping[vertex] for vertex in face))
            for face in local_faces
        ))
        mapped_labels = tuple(
            (mapping[vertex], local_labels[vertex]) for vertex in vertices
        )
        mapped_descriptors = tuple(
            _map_descriptor(descriptor, mapping) for descriptor in descriptors
        )
        if retain_label_equalities:
            normalized_labels, normalized_descriptors = _normalize_label_ids(
                mapped_labels, mapped_descriptors
            )
        else:
            normalized_labels = ()
            normalized_descriptors = tuple(
                ((descriptor[0], descriptor[1],
                  ("label-parameter", index))
                 if descriptor[0] == "1-3" else descriptor)
                for index, descriptor in enumerate(mapped_descriptors)
            )
        attributes = tuple(sorted(
            (mapping[vertex], raw[vertex][0], raw[vertex][1], raw[vertex][2])
            for vertex in vertices
        ))
        encoded = (
            mapped_faces, normalized_labels, normalized_descriptors,
            attributes,
        )
        candidates.append((encoded, tuple(sorted(mapping.items()))))
    encoded, mapping = min(
        candidates, key=lambda row: (repr(row[0]), row[1])
    )
    if return_mapping:
        return encoded, permutation_count, dict(mapping)
    return encoded, permutation_count


def _canonical_germ(source, descriptors):
    forward, count_forward = _canonical_germ_for_order(source, descriptors)
    reverse, count_reverse = _canonical_germ_for_order(
        source, descriptors[::-1]
    )
    return min(forward, reverse, key=repr), max(count_forward, count_reverse)


def _canonical_law_germ(source, descriptors):
    """Forget inert concrete label equalities but retain symbolic slots."""
    forward, count_forward = _canonical_germ_for_order(
        source, descriptors, retain_label_equalities=False
    )
    reverse, count_reverse = _canonical_germ_for_order(
        source, descriptors[::-1], retain_label_equalities=False
    )
    return min(forward, reverse, key=repr), max(count_forward, count_reverse)


def _canonical_law_germ_with_witness(source, descriptors):
    """Return a canonical law germ, vertex map and pair-swap witness."""
    forward, count_forward, mapping_forward = _canonical_germ_for_order(
        source, descriptors, retain_label_equalities=False,
        return_mapping=True,
    )
    reverse, count_reverse, mapping_reverse = _canonical_germ_for_order(
        source, descriptors[::-1], retain_label_equalities=False,
        return_mapping=True,
    )
    if (repr(forward), tuple(sorted(mapping_forward.items()))) <= (
            repr(reverse), tuple(sorted(mapping_reverse.items()))):
        return forward, max(count_forward, count_reverse), mapping_forward, False
    return reverse, max(count_forward, count_reverse), mapping_reverse, True


def _guard_locality(source, descriptors) -> tuple[int, int, bool]:
    support = set()
    for descriptor in descriptors:
        support.update(od._candidate_support(source, descriptor))
    local_faces = tuple(
        face for face in source.face_tuple if set(face) & support
    )
    local_vertices = {vertex for face in local_faces for vertex in face}
    guards_retained = support <= local_vertices
    for descriptor in descriptors:
        if descriptor[0] == "1-3":
            guards_retained &= tuple(descriptor[1]) in local_faces
        elif descriptor[0] == "2-2":
            incident = tuple(
                face for face in source.face_tuple
                if set(descriptor[1]) <= set(face)
            )
            guards_retained &= len(incident) == 2
            guards_retained &= set(incident) <= set(local_faces)
        elif descriptor[0] == "3-1":
            incident = tuple(
                face for face in source.face_tuple
                if descriptor[1] in face
            )
            guards_retained &= bool(incident)
            guards_retained &= set(incident) <= set(local_faces)
    return len(support), sum(vertex >= 9 for vertex in support), bool(guards_retained)


def _family(source, descriptors, inverse_descriptor):
    left, right = descriptors
    if inverse_descriptor is not None and inverse_descriptor in descriptors:
        return "inverse-unit"
    left_support = set(od._candidate_support(source, left))
    right_support = set(od._candidate_support(source, right))
    if not left_support & right_support:
        return "disjoint-square"
    if (left[0] == right[0] == "1-3"
            and tuple(left[1]) == tuple(right[1])):
        return "same-face-birth"
    if {left[0], right[0]} == {"1-3", "2-2"}:
        stellar = left if left[0] == "1-3" else right
        flip = right if right[0] == "2-2" else left
        if set(flip[1]) <= set(stellar[1]):
            return "mixed-pentagon"
    return "overlap-diamond-long"


def _resolution_square(interface, source, descriptors):
    left, right = descriptors
    move_left, after_left, phi_left = _apply(interface, source, left)
    move_right, after_right, phi_right = _apply(interface, source, right)
    residual_right, final_left, final_phi_left = _apply(
        interface, after_left, right, phi_left
    )
    residual_left, final_right, final_phi_right = _apply(
        interface, after_right, left, phi_right
    )
    closes = (
        lr._provenance_key(final_left, source)
        == lr._provenance_key(final_right, source)
        and final_phi_left == final_phi_right
        and _xor4(tuple(move_left.defect), tuple(residual_right.defect))
        == _xor4(tuple(move_right.defect), tuple(residual_left.defect))
    )
    endpoint = od._endpoint_map(final_left, final_right, source.vertices)
    return closes, endpoint == final_left.vertices, (1, 1), "literal-square"


def _resolution_same_face(interface, source, descriptors):
    left, right = descriptors
    face = tuple(left[1])
    closes, endpoint, vertices, _phi, _steps = sc._generic_birth_cell(
        interface, source, face, tuple(face[:2]), tuple(left[2]), tuple(right[2])
    )
    return closes, endpoint == vertices, (1, 2), "generic-birth-cell"


def _resolution_mixed(interface, source, descriptors):
    stellar = next(row for row in descriptors if row[0] == "1-3")
    flip = next(row for row in descriptors if row[0] == "2-2")
    edge = tuple(flip[1])
    closes, endpoint, vertices, _phi, _steps, _boundary = ro._mixed_pentagon_cell(
        interface, source, source, tuple(stellar[1]), edge, tuple(stellar[2])
    )
    return closes, endpoint == vertices, (1, 2), "generic-mixed-pentagon"


def _resolution_inverse(interface, source, descriptors, parent_source,
                        forward_descriptor, inverse_descriptor):
    other = next(row for row in descriptors if row != inverse_descriptor)
    inverse_move, restored, restored_phi = _apply(
        interface, source, inverse_descriptor
    )
    forward_move, replayed_source, replayed_phi = _apply(
        interface, restored, forward_descriptor, restored_phi
    )
    other_move, final_long, final_long_phi = _apply(
        interface, replayed_source, other, replayed_phi
    )
    direct_move, final_direct, final_direct_phi = _apply(
        interface, source, other
    )
    closes = (
        cr.carrier_key(restored) == cr.carrier_key(parent_source)
        and cr.carrier_key(replayed_source) == cr.carrier_key(source)
        and cr.carrier_key(final_long) == cr.carrier_key(final_direct)
        and final_long_phi == final_direct_phi
        and _xor4(tuple(inverse_move.defect), tuple(forward_move.defect),
                  tuple(other_move.defect)) == tuple(direct_move.defect)
    )
    return closes, True, (3, 1), "guarded-backtrack-whisker"


def _one_ring(source, support):
    result = set(support)
    for face in source.face_tuple:
        if set(face) & set(support):
            result.update(face)
    return tuple(sorted(result))


def _branch_levels(interface, source, initial, allowed_old, depth_bound=2):
    source_key = lr._provenance_key(source, source)
    first_move, endpoint, endpoint_phi = _apply(interface, source, initial)
    endpoint_key = lr._provenance_key(endpoint, source)
    levels = [[(
        (), endpoint, endpoint_phi, (source_key, endpoint_key),
        (tuple(first_move.defect),),
    )]]
    for _depth in range(1, depth_bound + 1):
        next_level = {}
        for steps, carrier, before_phi, nodes, defects in levels[-1]:
            for descriptor in lr._residual_descriptors(
                    carrier, source, allowed_old):
                try:
                    move, after, after_phi = _apply(
                        interface, carrier, descriptor, before_phi
                    )
                except (od.GradedOverlapError, pm.PhiMError):
                    continue
                key = lr._provenance_key(after, source)
                if key == source_key or (len(nodes) >= 2 and key == nodes[-2]):
                    continue
                candidate = (
                    steps + (tuple(descriptor),), after, after_phi,
                    nodes + (key,), defects + (tuple(move.defect),),
                )
                old = next_level.get(key)
                if old is None or repr(candidate[0]) < repr(old[0]):
                    next_level[key] = candidate
        levels.append(list(next_level.values()))
    return tuple(tuple(level) for level in levels)


def _first_meeting(source, levels_left, levels_right):
    tables = []
    for levels in (levels_left, levels_right):
        tables.append(tuple({row[3][-1]: row for row in level} for level in levels))
    candidates = []
    for depth_left, left in enumerate(tables[0]):
        for depth_right, right in enumerate(tables[1]):
            for endpoint in set(left) & set(right):
                candidates.append((
                    depth_left + depth_right, max(depth_left, depth_right),
                    depth_left, depth_right, endpoint,
                    left[endpoint], right[endpoint],
                ))
    if not candidates:
        return None
    for selected in sorted(
            candidates, key=lambda row: (row[0], row[1], repr(row[4]))):
        (_score, _maximum, depth_left, depth_right, endpoint,
         left, right) = selected
        closes = (
            lr._provenance_key(left[1], source) == endpoint
            and lr._provenance_key(right[1], source) == endpoint
            and left[2] == right[2]
            and _xor4(*left[4]) == _xor4(*right[4])
        )
        try:
            endpoint_map = od._endpoint_map(
                left[1], right[1], source.vertices
            )
        except od.GradedOverlapError:
            # The compact Work-2-35 key forgets face orientation.  It is a
            # search bucket only; exact oriented endpoint replay decides.
            continue
        return closes, endpoint_map == left[1].vertices, (
            depth_left, depth_right
        ), (left[0], right[0])
    return None


def _resolution_overlap(interface, source, descriptors):
    support = set()
    for descriptor in descriptors:
        support.update(od._candidate_support(source, descriptor))
    tiers = (
        ("exact-support", tuple(sorted(support))),
        ("source-one-ring", _one_ring(source, support)),
    )
    for tier, allowed in tiers:
        levels_left = _branch_levels(
            interface, source, descriptors[0], allowed, 1
        )
        levels_right = _branch_levels(
            interface, source, descriptors[1], allowed, 1
        )
        meeting = _first_meeting(source, levels_left, levels_right)
        if meeting is not None:
            closes, identity, depths, _steps = meeting
            return closes, identity, depths, tier + "-depth-one"
    return False, False, (-1, -1), "depth-two-obligation"


def _transport_descriptor(descriptor, vertex_mapping, label_mapping):
    descriptor = tuple(descriptor)
    if descriptor[0] == "1-3":
        return (
            "1-3",
            tuple(sorted(vertex_mapping[vertex] for vertex in descriptor[1])),
            tuple(label_mapping[tuple(descriptor[2])]),
        )
    if descriptor[0] == "2-2":
        return (
            "2-2",
            tuple(sorted(vertex_mapping[vertex] for vertex in descriptor[1])),
        )
    if descriptor[0] == "3-1":
        return "3-1", vertex_mapping[descriptor[1]]
    raise GradedConstructorPairRegistryError("another descriptor kind appeared")


def _transport_source(source, vertex_mapping, label_mapping):
    return pm.CupCarrier(
        source.algebra, source.name + " transported",
        tuple(sorted(vertex_mapping[vertex] for vertex in source.vertices)),
        tuple(sorted(tuple(sorted(vertex_mapping[vertex] for vertex in face))
                     for face in source.face_tuple)),
        tuple(sorted((vertex_mapping[vertex], label_mapping[tuple(label)])
                     for vertex, label in source.labels)),
        source.closed,
    )


@dataclass(frozen=True)
class GenerationInteractionAudit:
    generation: int
    source_vertex_count: int
    source_face_count: int
    source_birth_count: int
    menu_count: int
    menu_kind_profile: tuple
    inverse_move_count: int
    unordered_pair_count: int
    move_kind_pair_profile: tuple
    family_profile: tuple
    interaction_matrix: tuple
    exact_germ_type_count: int
    new_exact_germ_type_count: int
    inherited_exact_germ_type_count: int
    parameterized_law_type_count: int
    new_parameterized_law_type_count: int
    inherited_parameterized_law_type_count: int
    guard_local_pair_count: int
    maximum_canonical_permutation_count: int
    digest: str

    def _payload(self):
        return (
            self.generation, self.source_vertex_count, self.source_face_count,
            self.source_birth_count, self.menu_count, self.menu_kind_profile,
            self.inverse_move_count, self.unordered_pair_count,
            self.move_kind_pair_profile, self.family_profile,
            self.interaction_matrix, self.exact_germ_type_count,
            self.new_exact_germ_type_count,
            self.inherited_exact_germ_type_count,
            self.parameterized_law_type_count,
            self.new_parameterized_law_type_count,
            self.inherited_parameterized_law_type_count,
            self.guard_local_pair_count,
            self.maximum_canonical_permutation_count,
        )


@dataclass(frozen=True)
class GermResolutionWitness:
    index: int
    generation: int
    family: str
    move_kind_pair: tuple[str, str]
    raw_pair_multiplicity: int
    source_birth_count: int
    active_support_size: int
    active_birth_count: int
    descriptors: tuple[tuple, tuple]
    canonical_germ: tuple
    canonical_germ_digest: str
    resolution_kind: str
    resolution_depth_pair: tuple[int, int]
    resolution_closes: bool
    endpoint_map_identity: bool
    inherited_root_exhaustion: bool
    direct_constructor_law: bool
    bounded_search_law: bool
    candidate_measure_decreases: bool
    digest: str

    def _payload(self):
        return (
            self.index, self.generation, self.family, self.move_kind_pair,
            self.raw_pair_multiplicity, self.source_birth_count,
            self.active_support_size, self.active_birth_count,
            self.descriptors, self.canonical_germ,
            self.canonical_germ_digest, self.resolution_kind,
            self.resolution_depth_pair, self.resolution_closes,
            self.endpoint_map_identity, self.inherited_root_exhaustion,
            self.direct_constructor_law, self.bounded_search_law,
            self.candidate_measure_decreases,
        )


@dataclass(frozen=True)
class GradedConstructorPairRegistryCertificate:
    fixture_name: str
    root_overlap_parent_digest: str
    generation_audits: tuple[GenerationInteractionAudit, ...]
    total_menu_count: int
    total_unordered_pair_count: int
    total_guard_local_pair_count: int
    global_family_profile: tuple
    exact_germ_type_count: int
    exact_germ_generation_profile: tuple
    depth_one_type_count: int
    depth_two_type_count: int
    depth_one_two_intersection_count: int
    new_depth_two_type_count: int
    new_depth_two_family_profile: tuple
    new_depth_two_active_birth_profile: tuple
    depth_one_to_two_exact_germ_saturation: bool
    parameterized_law_type_count: int
    parameterized_law_generation_profile: tuple
    depth_one_law_type_count: int
    depth_two_law_type_count: int
    depth_one_two_law_intersection_count: int
    new_depth_two_law_type_count: int
    new_depth_two_law_family_profile: tuple
    depth_one_to_two_parameterized_law_saturation: bool
    label_parameter_replay_count: int
    label_parameter_failed_count: int
    provenance_renaming_replay_count: int
    provenance_renaming_failed_count: int
    resolution_witnesses: tuple[GermResolutionWitness, ...]
    resolution_type_count: int
    resolved_type_count: int
    resolved_raw_pair_count: int
    unresolved_type_count: int
    unresolved_raw_pair_count: int
    resolution_family_profile: tuple
    resolution_depth_profile: tuple
    bounded_search_type_count: int
    bounded_search_raw_pair_count: int
    candidate_measure_decrease_type_count: int
    complete_guard_neighborhood_retained: bool
    concrete_labels_quotiented_to_equality_parameters: bool
    old_and_birth_names_quotiented: bool
    exterior_context_identity_factorization: bool
    finite_descendant_critical_taxonomy_exhausted: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    germ_stream_digest: str
    resolution_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.fixture_name, self.root_overlap_parent_digest,
            tuple(row.digest for row in self.generation_audits),
            self.total_menu_count, self.total_unordered_pair_count,
            self.total_guard_local_pair_count, self.global_family_profile,
            self.exact_germ_type_count, self.exact_germ_generation_profile,
            self.depth_one_type_count, self.depth_two_type_count,
            self.depth_one_two_intersection_count,
            self.new_depth_two_type_count, self.new_depth_two_family_profile,
            self.new_depth_two_active_birth_profile,
            self.depth_one_to_two_exact_germ_saturation,
            self.parameterized_law_type_count,
            self.parameterized_law_generation_profile,
            self.depth_one_law_type_count, self.depth_two_law_type_count,
            self.depth_one_two_law_intersection_count,
            self.new_depth_two_law_type_count,
            self.new_depth_two_law_family_profile,
            self.depth_one_to_two_parameterized_law_saturation,
            self.label_parameter_replay_count,
            self.label_parameter_failed_count,
            self.provenance_renaming_replay_count,
            self.provenance_renaming_failed_count,
            tuple(row.digest for row in self.resolution_witnesses),
            self.resolution_type_count, self.resolved_type_count,
            self.resolved_raw_pair_count, self.unresolved_type_count,
            self.unresolved_raw_pair_count, self.resolution_family_profile,
            self.resolution_depth_profile, self.bounded_search_type_count,
            self.bounded_search_raw_pair_count,
            self.candidate_measure_decrease_type_count,
            self.complete_guard_neighborhood_retained,
            self.concrete_labels_quotiented_to_equality_parameters,
            self.old_and_birth_names_quotiented,
            self.exterior_context_identity_factorization,
            self.finite_descendant_critical_taxonomy_exhausted,
            self.finite_descendant_reduction, self.global_theorem,
            self.germ_stream_digest, self.resolution_stream_digest,
        )

    def verifies(self):
        try:
            if self.digest != _digest(self._payload()):
                return False
            if self.root_overlap_parent_digest != WORK35_DIGEST:
                return False
            if len(self.generation_audits) != 3:
                return False
            if any(row.digest != _digest(row._payload())
                   for row in self.generation_audits):
                return False
            if any(row.digest != _digest(row._payload())
                   for row in self.resolution_witnesses):
                return False
            if self.total_unordered_pair_count != sum(
                    row.unordered_pair_count for row in self.generation_audits):
                return False
            if self.resolution_type_count != len(self.resolution_witnesses):
                return False
            if self.resolved_type_count + self.unresolved_type_count != self.resolution_type_count:
                return False
            if self.resolved_raw_pair_count + self.unresolved_raw_pair_count != self.total_unordered_pair_count:
                return False
            if self.finite_descendant_reduction or self.global_theorem:
                return False
            return True
        except (TypeError, ValueError):
            return False


def _sources(interface):
    root = cr.combined_base_carrier(interface.parent)
    menu_root = rc._all_moves(interface, root)
    first = next(row for row in menu_root if row[0][0] == "1-3")
    source_one = first[2]
    menu_one = rc._all_moves(interface, source_one)
    birth = max(source_one.vertices)
    second = next(
        row for row in menu_one
        if row[0][0] == "1-3" and birth in row[0][1]
    )
    source_two = second[2]
    return (
        (root, menu_root, None, None, None),
        (source_one, menu_one, root, tuple(first[0]), None),
        (source_two, rc._all_moves(interface, source_two), source_one,
         tuple(second[0]), None),
    )


def _find_inverse(source, menu, parent_source):
    if parent_source is None:
        return None
    parent_key = cr.carrier_key(parent_source)
    rows = tuple(row for row in menu if cr.carrier_key(row[2]) == parent_key)
    if len(rows) != 1:
        raise GradedConstructorPairRegistryError(
            "a stellar-chain source does not have one last-step inverse"
        )
    return tuple(rows[0][0])


def _build_certificate(progress=None):
    interface = gr.graded_interface()
    sources = _sources(interface)
    all_records = []
    generation_raw = []
    global_family = Counter()
    germ_hasher = sha256()

    prior_types = set()
    prior_law_types = set()
    for generation, source_row in enumerate(sources):
        source, menu, parent_source, forward_descriptor, _ = source_row
        inverse_descriptor = _find_inverse(source, menu, parent_source)
        menu_kinds = Counter(row[0][0] for row in menu)
        kind_pairs = Counter()
        families = Counter()
        matrix = Counter()
        records = defaultdict(lambda: {"count": 0, "representative": None,
                                       "support": None, "permutations": 0,
                                       "family": None, "kind": None})
        law_records = defaultdict(lambda: {
            "count": 0, "representative": None, "support": None,
            "permutations": 0, "family": None, "kind": None,
            "exact_germ": None,
        })
        guard_local = 0
        maximum_permutations = 0
        pair_count = 0
        for left_row, right_row in combinations(menu, 2):
            pair_count += 1
            descriptors = (tuple(left_row[0]), tuple(right_row[0]))
            family = _family(source, descriptors, inverse_descriptor)
            kind = _kind_pair(descriptors)
            support_size, active_births, local = _guard_locality(
                source, descriptors
            )
            guard_local += int(local)
            germ, permutation_count = _canonical_germ(source, descriptors)
            law_germ, law_permutation_count = _canonical_law_germ(
                source, descriptors
            )
            maximum_permutations = max(
                maximum_permutations, permutation_count, law_permutation_count
            )
            row = records[germ]
            row["count"] += 1
            row["family"] = family
            row["kind"] = kind
            row["permutations"] = max(row["permutations"], permutation_count)
            if row["representative"] is None:
                row["representative"] = descriptors
                row["support"] = (support_size, active_births)
            elif row["family"] != family or row["kind"] != kind:
                raise GradedConstructorPairRegistryError(
                    "one exact germ received inconsistent interaction data"
                )
            law_row = law_records[law_germ]
            law_row["count"] += 1
            law_row["family"] = family
            law_row["kind"] = kind
            law_row["permutations"] = max(
                law_row["permutations"], law_permutation_count
            )
            if law_row["representative"] is None:
                law_row["representative"] = descriptors
                law_row["support"] = (support_size, active_births)
                law_row["exact_germ"] = germ
            elif law_row["family"] != family or law_row["kind"] != kind:
                raise GradedConstructorPairRegistryError(
                    "one parameterized law germ received inconsistent data"
                )
            kind_pairs[kind] += 1
            families[family] += 1
            matrix[(kind, family)] += 1
            global_family[family] += 1
            germ_hasher.update(json.dumps((
                generation, pair_count - 1, family, kind, germ
            ), sort_keys=True, default=list).encode("utf-8"))

        type_set = set(records)
        new_types = type_set - prior_types
        law_type_set = set(law_records)
        new_law_types = law_type_set - prior_law_types
        audit = GenerationInteractionAudit(
            generation=generation,
            source_vertex_count=len(source.vertices),
            source_face_count=len(source.face_tuple),
            source_birth_count=sum(vertex >= 9 for vertex in source.vertices),
            menu_count=len(menu),
            menu_kind_profile=tuple(sorted(menu_kinds.items())),
            inverse_move_count=int(inverse_descriptor is not None),
            unordered_pair_count=pair_count,
            move_kind_pair_profile=tuple(sorted(kind_pairs.items(), key=repr)),
            family_profile=tuple(sorted(families.items())),
            interaction_matrix=tuple(sorted(matrix.items(), key=repr)),
            exact_germ_type_count=len(type_set),
            new_exact_germ_type_count=len(new_types),
            inherited_exact_germ_type_count=len(type_set & prior_types),
            parameterized_law_type_count=len(law_type_set),
            new_parameterized_law_type_count=len(new_law_types),
            inherited_parameterized_law_type_count=len(
                law_type_set & prior_law_types
            ),
            guard_local_pair_count=guard_local,
            maximum_canonical_permutation_count=maximum_permutations,
            digest="pending",
        )
        audit = replace(audit, digest=_digest(audit._payload()))
        generation_raw.append((
            audit, records, type_set, law_records, law_type_set, source,
            parent_source, forward_descriptor, inverse_descriptor,
        ))
        prior_types.update(type_set)
        prior_law_types.update(law_type_set)
        if progress is not None:
            progress(
                f"generation {generation}: {len(menu)} moves, {pair_count} "
                f"pairs, {len(type_set)} exact germs, "
                f"{len(law_type_set)} parameterized laws"
            )

    # Resolve one literal representative of every exact germ in every source.
    witnesses = []
    resolution_family = Counter()
    resolution_depths = Counter()
    resolved_raw = unresolved_raw = 0
    bounded_types = bounded_raw = 0
    measure_decreases = 0
    resolution_hasher = sha256()
    for generation, row in enumerate(generation_raw):
        (audit, _records, _types, law_records, _law_types, source,
         parent_source, forward, inverse) = row
        for germ in sorted(law_records, key=repr):
            data = law_records[germ]
            descriptors = data["representative"]
            family = data["family"]
            inherited = generation == 0 and family == "overlap-diamond-long"
            direct = family in {
                "disjoint-square", "same-face-birth", "mixed-pentagon",
                "inverse-unit",
            }
            bounded = generation > 0 and family == "overlap-diamond-long"
            if inherited:
                closes, identity, depths, resolution_kind = (
                    True, False, (-2, -2),
                    "inherited-Work2-33--35-root-exhaustion"
                )
            elif family == "disjoint-square":
                closes, identity, depths, resolution_kind = _resolution_square(
                    interface, source, descriptors
                )
            elif family == "same-face-birth":
                closes, identity, depths, resolution_kind = _resolution_same_face(
                    interface, source, descriptors
                )
            elif family == "mixed-pentagon":
                closes, identity, depths, resolution_kind = _resolution_mixed(
                    interface, source, descriptors
                )
            elif family == "inverse-unit":
                closes, identity, depths, resolution_kind = _resolution_inverse(
                    interface, source, descriptors, parent_source, forward,
                    inverse,
                )
            else:
                closes, identity, depths, resolution_kind = _resolution_overlap(
                    interface, source, descriptors
                )
            support_size, active_births = data["support"]
            candidate_decrease = bool(closes and (
                direct or inherited or (bounded and max(depths) <= 2)
            ))
            witness = GermResolutionWitness(
                index=len(witnesses), generation=generation, family=family,
                move_kind_pair=data["kind"],
                raw_pair_multiplicity=data["count"],
                source_birth_count=audit.source_birth_count,
                active_support_size=support_size,
                active_birth_count=active_births,
                descriptors=descriptors, canonical_germ=germ,
                canonical_germ_digest=_digest(germ),
                resolution_kind=resolution_kind,
                resolution_depth_pair=depths,
                resolution_closes=bool(closes),
                endpoint_map_identity=bool(identity),
                inherited_root_exhaustion=inherited,
                direct_constructor_law=direct,
                bounded_search_law=bounded,
                candidate_measure_decreases=candidate_decrease,
                digest="pending",
            )
            witness = replace(witness, digest=_digest(witness._payload()))
            witnesses.append(witness)
            resolution_family[(family, resolution_kind, bool(closes))] += data["count"]
            resolution_depths[(family, depths)] += data["count"]
            resolved_raw += data["count"] if closes else 0
            unresolved_raw += 0 if closes else data["count"]
            bounded_types += int(bounded)
            bounded_raw += data["count"] if bounded else 0
            measure_decreases += int(candidate_decrease)
            resolution_hasher.update(json.dumps(
                witness._payload(), sort_keys=True, default=list
            ).encode("utf-8"))
        if progress is not None:
            generation_witnesses = tuple(
                witness for witness in witnesses
                if witness.generation == generation
            )
            progress(
                f"generation {generation}: resolved "
                f"{sum(w.resolution_closes for w in generation_witnesses)}/"
                f"{len(generation_witnesses)} germ representatives"
            )

    # The canonical tuple must be invariant under concrete payload renaming
    # and under provenance-preserving renaming of all old and birth ids.
    label_checks = label_failures = provenance_checks = provenance_failures = 0
    payloads = tuple(gr.FULL_RESIDUALS)
    label_mapping = {
        tuple(payload): tuple(payloads[(index + 5) % len(payloads)])
        for index, payload in enumerate(payloads)
    }
    for generation, row in enumerate(generation_raw):
        (_audit, _records, _types, law_records, _law_types, source, _parent,
         _forward, _inverse) = row
        old = tuple(vertex for vertex in source.vertices if vertex < 9)
        born = tuple(vertex for vertex in source.vertices if vertex >= 9)
        vertex_mapping = dict(zip(old, old[::-1]))
        vertex_mapping.update(zip(born, born[::-1]))
        renamed_source = _transport_source(source, vertex_mapping, label_mapping)
        for law_germ, data in law_records.items():
            descriptors = data["representative"]
            germ = data["exact_germ"]
            relabelled_source = _transport_source(
                source, {vertex: vertex for vertex in source.vertices},
                label_mapping,
            )
            relabelled_descriptors = tuple(
                _transport_descriptor(
                    descriptor,
                    {vertex: vertex for vertex in source.vertices},
                    label_mapping,
                ) for descriptor in descriptors
            )
            label_checks += 1
            label_failures += int(
                _canonical_germ(relabelled_source, relabelled_descriptors)[0]
                != germ
            )
            renamed_descriptors = tuple(
                _transport_descriptor(descriptor, vertex_mapping, label_mapping)
                for descriptor in descriptors
            )
            provenance_checks += 1
            provenance_failures += int(
                _canonical_germ(renamed_source, renamed_descriptors)[0] != germ
            )

    generation_audits = tuple(row[0] for row in generation_raw)
    generation_sets = tuple(row[2] for row in generation_raw)
    law_generation_sets = tuple(row[4] for row in generation_raw)
    all_types = set().union(*generation_sets)
    all_law_types = set().union(*law_generation_sets)
    depth_one, depth_two = generation_sets[1], generation_sets[2]
    law_depth_one, law_depth_two = law_generation_sets[1], law_generation_sets[2]
    new_depth_two = depth_two - depth_one
    new_depth_two_laws = law_depth_two - law_depth_one
    new_family = Counter()
    new_active_births = Counter()
    new_law_family = Counter()
    for germ, data in generation_raw[2][1].items():
        if germ in new_depth_two:
            new_family[data["family"]] += 1
            new_active_births[data["support"][1]] += 1
    for witness in witnesses:
        if (witness.generation == 2
                and witness.canonical_germ in new_depth_two_laws):
            new_law_family[witness.family] += 1
    unresolved = tuple(witness for witness in witnesses
                       if not witness.resolution_closes)
    exact_generation_profile = Counter(
        sum(germ in types for types in generation_sets) for germ in all_types
    )
    law_generation_profile = Counter(
        sum(germ in types for types in law_generation_sets)
        for germ in all_law_types
    )
    result = GradedConstructorPairRegistryCertificate(
        fixture_name=interface.parent.fixture.name,
        root_overlap_parent_digest=WORK35_DIGEST,
        generation_audits=generation_audits,
        total_menu_count=sum(row.menu_count for row in generation_audits),
        total_unordered_pair_count=sum(
            row.unordered_pair_count for row in generation_audits
        ),
        total_guard_local_pair_count=sum(
            row.guard_local_pair_count for row in generation_audits
        ),
        global_family_profile=tuple(sorted(global_family.items())),
        exact_germ_type_count=len(all_types),
        exact_germ_generation_profile=tuple(sorted(exact_generation_profile.items())),
        depth_one_type_count=len(depth_one),
        depth_two_type_count=len(depth_two),
        depth_one_two_intersection_count=len(depth_one & depth_two),
        new_depth_two_type_count=len(new_depth_two),
        new_depth_two_family_profile=tuple(sorted(new_family.items())),
        new_depth_two_active_birth_profile=tuple(sorted(new_active_births.items())),
        depth_one_to_two_exact_germ_saturation=not new_depth_two,
        parameterized_law_type_count=len(all_law_types),
        parameterized_law_generation_profile=tuple(
            sorted(law_generation_profile.items())
        ),
        depth_one_law_type_count=len(law_depth_one),
        depth_two_law_type_count=len(law_depth_two),
        depth_one_two_law_intersection_count=len(
            law_depth_one & law_depth_two
        ),
        new_depth_two_law_type_count=len(new_depth_two_laws),
        new_depth_two_law_family_profile=tuple(sorted(new_law_family.items())),
        depth_one_to_two_parameterized_law_saturation=not new_depth_two_laws,
        label_parameter_replay_count=label_checks,
        label_parameter_failed_count=label_failures,
        provenance_renaming_replay_count=provenance_checks,
        provenance_renaming_failed_count=provenance_failures,
        resolution_witnesses=tuple(witnesses),
        resolution_type_count=len(witnesses),
        resolved_type_count=len(witnesses) - len(unresolved),
        resolved_raw_pair_count=resolved_raw,
        unresolved_type_count=len(unresolved),
        unresolved_raw_pair_count=unresolved_raw,
        resolution_family_profile=tuple(sorted(resolution_family.items(), key=repr)),
        resolution_depth_profile=tuple(sorted(resolution_depths.items(), key=repr)),
        bounded_search_type_count=bounded_types,
        bounded_search_raw_pair_count=bounded_raw,
        candidate_measure_decrease_type_count=measure_decreases,
        complete_guard_neighborhood_retained=(
            sum(row.guard_local_pair_count for row in generation_audits)
            == sum(row.unordered_pair_count for row in generation_audits)
        ),
        concrete_labels_quotiented_to_equality_parameters=(
            label_checks > 0 and not label_failures
        ),
        old_and_birth_names_quotiented=(
            provenance_checks > 0 and not provenance_failures
        ),
        exterior_context_identity_factorization=(
            sum(row.guard_local_pair_count for row in generation_audits)
            == sum(row.unordered_pair_count for row in generation_audits)
            and not unresolved
        ),
        finite_descendant_critical_taxonomy_exhausted=False,
        finite_descendant_reduction=False,
        global_theorem=False,
        germ_stream_digest=germ_hasher.hexdigest(),
        resolution_stream_digest=resolution_hasher.hexdigest(),
        digest="pending",
    )
    result = replace(result, digest=_digest(result._payload()))
    if not result.verifies():
        raise GradedConstructorPairRegistryError(
            "the constructor-pair registry failed replay"
        )
    return result


@lru_cache(maxsize=1)
def certify_graded_constructor_pair_registry():
    return _build_certificate()


def graded_constructor_pair_registry_table():
    certificate = certify_graded_constructor_pair_registry()
    return {
        "fixture": certificate.fixture_name,
        "generation_menus": tuple(
            row.menu_count for row in certificate.generation_audits
        ),
        "generation_pairs": tuple(
            row.unordered_pair_count for row in certificate.generation_audits
        ),
        "generation_types": tuple(
            row.exact_germ_type_count for row in certificate.generation_audits
        ),
        "generation_law_types": tuple(
            row.parameterized_law_type_count
            for row in certificate.generation_audits
        ),
        "families": certificate.global_family_profile,
        "depth_one_two_intersection": certificate.depth_one_two_intersection_count,
        "new_depth_two_types": certificate.new_depth_two_type_count,
        "new_depth_two_law_types": certificate.new_depth_two_law_type_count,
        "resolved_types": certificate.resolved_type_count,
        "unresolved_types": certificate.unresolved_type_count,
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "digest": certificate.digest,
    }


def verifies_graded_constructor_pair_registry_table(table=None):
    try:
        expected = graded_constructor_pair_registry_table()
        return expected == (expected if table is None else table)
    except (GradedConstructorPairRegistryError, TypeError, ValueError):
        return False
