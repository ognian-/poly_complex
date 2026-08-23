"""Survivor-directed normalization and third-generation birth recursion.

Work 2-39 starts from the exact Work-2-38 dual calculation.  It constructs
all 299 dual combinations annihilating that first normalization family,
stratifies their paired quotient classes by root incidence and the complete
108-element torus automorphism group, and screens two new structural cell
families against those survivor coordinates:

* every alternative unordered fresh-label pair on the stellar child faces;
* every unordered fresh-label pair on the two new faces after a root flip.

Selected cells are replayed with their literal paths.  Relative boundary
rank is computed in old-H1 plus new-edge coordinates and compared with the
graph-cycle cost.  Opposite local orientations are also tested as the
smallest replay-backed companion bundle.  No family is accepted merely for
killing old quotient coordinates.

The descendant half searches generation three afresh, checks the generic
link template for all 120 unordered distinct label pairs at generations one,
two and three, and replays the fixed 0000/0001 template over the complete
declared third-generation orbit.  Its all-label statement is factorized from
the exhaustive local label check and complete fixed-pair geometric replay;
millions of their Cartesian products are not claimed to be materialized.

All ranks are over F_2.  Structural tuples decide incidence; hashes are
reproducibility seals only.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_dual_normalization as dn
from apoly import graded_long_resolutions as lr
from apoly import graded_oriented_completion as oc
from apoly import graded_overlap_diamonds as od
from apoly import graded_rooted_coherence as rc
from apoly import phi_m as pm

__all__ = [
    "GradedSurvivorCompletionError",
    "SurvivorCoordinate",
    "SurvivorStratification",
    "SelectedCandidate",
    "CandidateFamilyEvaluation",
    "SurvivorDirectedSearch",
    "AttachmentModeAudit",
    "CycleNeutralAudit",
    "ThirdBirthAudit",
    "GradedSurvivorCompletionCertificate",
    "certify_graded_survivor_completion",
    "graded_survivor_completion_table",
    "verifies_graded_survivor_completion_table",
]


class GradedSurvivorCompletionError(ValueError):
    """Fail-closed guard for the Work-2-39 finite calculation."""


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


def _insert(pivots, vector):
    reduced = int(vector)
    while reduced:
        pivot = reduced.bit_length() - 1
        if pivot not in pivots:
            pivots[pivot] = reduced
            return True
        reduced ^= pivots[pivot]
    return False


def _reduce(vector, pivots):
    reduced = int(vector)
    while reduced:
        pivot = reduced.bit_length() - 1
        if pivot not in pivots:
            break
        reduced ^= pivots[pivot]
    return reduced


def _nullspace_vector(pivots, dimension, chosen):
    if chosen in pivots:
        raise GradedSurvivorCompletionError(
            "a pivot coordinate was requested as a survivor"
        )
    values = [0] * dimension
    values[chosen] = 1
    for pivot in sorted(pivots):
        value = 0
        for coordinate in _bits(pivots[pivot] ^ (1 << pivot)):
            value ^= values[coordinate]
        values[pivot] = value
    mask = sum(value << index for index, value in enumerate(values))
    if any((mask & row).bit_count() % 2 for row in pivots.values()):
        raise GradedSurvivorCompletionError(
            "a constructed survivor dual does not annihilate the old span"
        )
    return mask


def _sector(root_kind_profile):
    kinds = {kind for kind, _count in root_kind_profile}
    if not kinds:
        return "rootless"
    if kinds == {"1-3"}:
        return "stellar/stellar"
    if kinds == {"2-2"}:
        return "flip/flip"
    return "stellar/flip"


@dataclass(frozen=True)
class SurvivorCoordinate:
    position: int
    class_index: int
    class_digest: str
    annihilator_support: tuple[int, ...]
    annihilator_digest: str
    root_indices: tuple[int, ...]
    root_kind_profile: tuple
    root_label_profile: tuple
    root_support_count: int
    sector: str
    root_signature_orbit_size: int
    root_signature_orbit_digest: str
    digest: str

    def _payload(self):
        return (
            self.position, self.class_index, self.class_digest,
            self.annihilator_support, self.annihilator_digest,
            self.root_indices, self.root_kind_profile, self.root_label_profile,
            self.root_support_count, self.sector,
            self.root_signature_orbit_size,
            self.root_signature_orbit_digest,
        )


@dataclass(frozen=True)
class SurvivorStratification:
    full_h1_rank: int
    work38_evaluation_rank: int
    survivor_rank: int
    work38_pivot_indices: tuple[int, ...]
    survivor_class_indices: tuple[int, ...]
    coordinates: tuple[SurvivorCoordinate, ...]
    annihilator_basis_rank: int
    annihilator_pairing_identity: bool
    annihilator_support_profile: tuple
    survivor_cycle_support_profile: tuple
    survivor_root_count_profile: tuple
    survivor_sector_profile: tuple
    automorphism_count: int
    distinct_root_signature_count: int
    root_signature_orbit_count: int
    root_signature_orbit_size_profile: tuple
    survivor_class_digest: str
    annihilator_basis_digest: str
    root_orbit_digest: str
    digest: str

    def _payload(self):
        return (
            self.full_h1_rank, self.work38_evaluation_rank,
            self.survivor_rank, self.work38_pivot_indices,
            self.survivor_class_indices,
            tuple(row.digest for row in self.coordinates),
            self.annihilator_basis_rank,
            self.annihilator_pairing_identity,
            self.annihilator_support_profile,
            self.survivor_cycle_support_profile,
            self.survivor_root_count_profile,
            self.survivor_sector_profile, self.automorphism_count,
            self.distinct_root_signature_count,
            self.root_signature_orbit_count,
            self.root_signature_orbit_size_profile,
            self.survivor_class_digest, self.annihilator_basis_digest,
            self.root_orbit_digest,
        )


@dataclass(frozen=True)
class SelectedCandidate:
    selection_index: int
    candidate_index: int
    family: str
    family_index: int
    root_index: int
    root_descriptor: tuple
    face: tuple[int, int, int]
    orientation_index: int
    ordered_edge: tuple[int, int]
    label_pair: tuple[tuple, tuple]
    evaluation_support: tuple[int, ...]
    reduced_evaluation_support: tuple[int, ...]
    digest: str

    def _payload(self):
        return (
            self.selection_index, self.candidate_index, self.family,
            self.family_index, self.root_index, self.root_descriptor,
            self.face, self.orientation_index, self.ordered_edge,
            self.label_pair, self.evaluation_support,
            self.reduced_evaluation_support,
        )


@dataclass(frozen=True)
class CandidateFamilyEvaluation:
    family: str
    root_kind: str
    candidate_count: int
    geometric_schema_count: int
    zero_reduced_evaluation_count: int
    nonzero_reduced_evaluation_count: int
    distinct_reduced_evaluation_count: int
    reduced_support_profile: tuple
    reduced_multiplicity_profile: tuple
    old_coordinate_rank: int
    survivor_gain_rank: int
    work38_combined_rank: int
    orientation_equal_schema_count: int
    orientation_different_schema_count: int
    evaluation_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.family, self.root_kind, self.candidate_count,
            self.geometric_schema_count,
            self.zero_reduced_evaluation_count,
            self.nonzero_reduced_evaluation_count,
            self.distinct_reduced_evaluation_count,
            self.reduced_support_profile,
            self.reduced_multiplicity_profile,
            self.old_coordinate_rank, self.survivor_gain_rank,
            self.work38_combined_rank,
            self.orientation_equal_schema_count,
            self.orientation_different_schema_count,
            self.evaluation_stream_digest,
        )


@dataclass(frozen=True)
class SurvivorDirectedSearch:
    label_count: int
    unordered_distinct_label_pair_count: int
    excluded_work38_label_pair: tuple[tuple, tuple]
    families: tuple[CandidateFamilyEvaluation, ...]
    total_candidate_count: int
    total_geometric_schema_count: int
    alternative_then_flip_gain_profile: tuple
    flip_then_alternative_gain_profile: tuple
    union_old_coordinate_rank: int
    union_survivor_gain_rank: int
    old_survivor_rank_after_union: int
    selected_candidates: tuple[SelectedCandidate, ...]
    selected_family_profile: tuple
    selected_evaluation_digest: str
    evaluation_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.label_count, self.unordered_distinct_label_pair_count,
            self.excluded_work38_label_pair,
            tuple(row.digest for row in self.families),
            self.total_candidate_count, self.total_geometric_schema_count,
            self.alternative_then_flip_gain_profile,
            self.flip_then_alternative_gain_profile,
            self.union_old_coordinate_rank, self.union_survivor_gain_rank,
            self.old_survivor_rank_after_union,
            tuple(row.digest for row in self.selected_candidates),
            self.selected_family_profile, self.selected_evaluation_digest,
            self.evaluation_stream_digest,
        )


@dataclass(frozen=True)
class AttachmentModeAudit:
    mode: str
    work38_cell_count: int
    new_selected_cell_count: int
    orientation_companion_cell_count: int
    total_cell_count: int
    distinct_boundary_count: int
    evaluation_rank: int
    new_vertex_count: int
    new_edge_count: int
    graph_cycle_increment: int
    relative_boundary_rank: int
    expanded_graph_cycle_rank: int
    expanded_boundary_rank: int
    expanded_h1_rank: int
    strict_h1_gain: int
    relative_kernel_rank: int
    necessary_new_three_cell_count: int
    boundary_stream_digest: str
    expanded_edge_digest: str
    digest: str

    def _payload(self):
        return (
            self.mode, self.work38_cell_count,
            self.new_selected_cell_count,
            self.orientation_companion_cell_count,
            self.total_cell_count, self.distinct_boundary_count,
            self.evaluation_rank, self.new_vertex_count,
            self.new_edge_count, self.graph_cycle_increment,
            self.relative_boundary_rank, self.expanded_graph_cycle_rank,
            self.expanded_boundary_rank, self.expanded_h1_rank,
            self.strict_h1_gain, self.relative_kernel_rank,
            self.necessary_new_three_cell_count,
            self.boundary_stream_digest, self.expanded_edge_digest,
        )


@dataclass(frozen=True)
class CycleNeutralAudit:
    modes: tuple[AttachmentModeAudit, ...]
    strict_gain_mode_count: int
    best_mode: str
    best_expanded_h1_rank: int
    accepted_mode: str | None
    accepted_additional_cell_count: int
    cycle_neutral_completion_found: bool
    digest: str

    def _payload(self):
        return (
            tuple(row.digest for row in self.modes),
            self.strict_gain_mode_count, self.best_mode,
            self.best_expanded_h1_rank, self.accepted_mode,
            self.accepted_additional_cell_count,
            self.cycle_neutral_completion_found,
        )


@dataclass(frozen=True)
class ThirdBirthAudit:
    representative_source_vertex_count: int
    representative_source_birth_count: int
    branch_path_counts: tuple[tuple[int, ...], tuple[int, ...]]
    first_score: tuple[int, int]
    minimal_depth_profile: tuple
    minimal_endpoint_count: int
    minimal_path_pair_count: int
    selected_steps: tuple[tuple[tuple, ...], tuple[tuple, ...]]
    recursively_shifted_template: bool
    unordered_label_pair_count: int
    local_generation_presentation_profile: tuple
    local_flip_presentation_count: int
    local_all_pair_closed_count: int
    local_all_pair_failed_count: int
    third_birth_source_count: int
    distinct_third_birth_source_count: int
    geometric_schema_count: int
    fixed_pair_presentation_count: int
    fixed_pair_closed_count: int
    fixed_pair_failed_count: int
    endpoint_identity_count: int
    endpoint_nonidentity_count: int
    root_label_closure_profile: tuple
    ancestor_label_closure_profile: tuple
    orbit_phi_profile: tuple
    factorized_all_pair_presentation_count: int
    factorization_materialized: bool
    link_relative_factorization: bool
    search_digest: str
    local_label_digest: str
    orbit_digest: str
    digest: str

    def _payload(self):
        return (
            self.representative_source_vertex_count,
            self.representative_source_birth_count,
            self.branch_path_counts, self.first_score,
            self.minimal_depth_profile, self.minimal_endpoint_count,
            self.minimal_path_pair_count, self.selected_steps,
            self.recursively_shifted_template,
            self.unordered_label_pair_count,
            self.local_generation_presentation_profile,
            self.local_flip_presentation_count,
            self.local_all_pair_closed_count,
            self.local_all_pair_failed_count,
            self.third_birth_source_count,
            self.distinct_third_birth_source_count,
            self.geometric_schema_count,
            self.fixed_pair_presentation_count,
            self.fixed_pair_closed_count, self.fixed_pair_failed_count,
            self.endpoint_identity_count, self.endpoint_nonidentity_count,
            self.root_label_closure_profile,
            self.ancestor_label_closure_profile, self.orbit_phi_profile,
            self.factorized_all_pair_presentation_count,
            self.factorization_materialized,
            self.link_relative_factorization, self.search_digest,
            self.local_label_digest, self.orbit_digest,
        )


def _descriptor_action(descriptors, automorphisms):
    descriptor_index = {tuple(row): index for index, row in enumerate(descriptors)}
    action = []
    for mapping in automorphisms:
        row = []
        for descriptor in descriptors:
            transported = od._transport_descriptor(descriptor, mapping)
            try:
                row.append(descriptor_index[transported])
            except KeyError:
                raise GradedSurvivorCompletionError(
                    "a torus automorphism left the root descriptor menu"
                ) from None
        action.append(tuple(row))
    return tuple(action)


def _survivor_stratification(parent, h1, work38_audit):
    evaluations = tuple(
        row.evaluation_mask for row in work38_audit.candidates
    )
    pivots, _selected = dn._independent_rows(evaluations)
    pivot_indices = tuple(sorted(pivots))
    free = tuple(
        index for index in range(len(h1.classes)) if index not in pivots
    )
    if len(pivots) != 16 or len(free) != 299:
        raise GradedSurvivorCompletionError(
            "the Work-2-38 survivor split drifted"
        )
    descriptors = sq.arithmetic_descriptors(parent)
    automorphisms = od.torus_unlabelled_automorphisms()
    action = _descriptor_action(descriptors, automorphisms)
    rows = []
    orbit_keys = []
    annihilators = []
    for position, class_index in enumerate(free):
        source = h1.classes[class_index]
        annihilator = _nullspace_vector(
            pivots, len(h1.classes), class_index
        )
        annihilator_support = tuple(_bits(annihilator))
        images = {
            tuple(sorted(mapping[index] for index in source.root_indices))
            for mapping in action
        }
        orbit_key = min(images)
        orbit_keys.append(orbit_key)
        annihilators.append(annihilator)
        row = SurvivorCoordinate(
            position=position, class_index=class_index,
            class_digest=source.digest,
            annihilator_support=annihilator_support,
            annihilator_digest=_digest(annihilator_support),
            root_indices=source.root_indices,
            root_kind_profile=source.root_kind_profile,
            root_label_profile=source.root_label_profile,
            root_support_count=source.root_support_count,
            sector=_sector(source.root_kind_profile),
            root_signature_orbit_size=len(images),
            root_signature_orbit_digest=_digest(orbit_key), digest="pending",
        )
        rows.append(replace(row, digest=_digest(row._payload())))
    pairing_identity = all(
        ((annihilators[left] >> right_class) & 1) == (left == right)
        for left in range(len(rows))
        for right, right_class in enumerate(free)
    )
    if _rank(annihilators) != 299 or not pairing_identity:
        raise GradedSurvivorCompletionError(
            "the 299 survivor duals failed their pairing"
        )
    unique_orbits = set(orbit_keys)
    result = SurvivorStratification(
        full_h1_rank=len(h1.classes),
        work38_evaluation_rank=len(pivots), survivor_rank=len(free),
        work38_pivot_indices=pivot_indices,
        survivor_class_indices=free, coordinates=tuple(rows),
        annihilator_basis_rank=_rank(annihilators),
        annihilator_pairing_identity=pairing_identity,
        annihilator_support_profile=tuple(sorted(Counter(
            len(tuple(_bits(row))) for row in annihilators
        ).items())),
        survivor_cycle_support_profile=tuple(sorted(Counter(
            h1.classes[index].cycle_length for index in free
        ).items())),
        survivor_root_count_profile=tuple(sorted(Counter(
            len(h1.classes[index].root_indices) for index in free
        ).items())),
        survivor_sector_profile=tuple(sorted(Counter(
            row.sector for row in rows
        ).items())), automorphism_count=len(automorphisms),
        distinct_root_signature_count=len({
            h1.classes[index].root_indices for index in free
        }), root_signature_orbit_count=len(unique_orbits),
        root_signature_orbit_size_profile=tuple(sorted(Counter(
            row.root_signature_orbit_size for row in rows
        ).items())), survivor_class_digest=_digest(tuple(
            h1.classes[index].digest for index in free
        )), annihilator_basis_digest=_digest(tuple(
            row.annihilator_digest for row in rows
        )), root_orbit_digest=_digest(tuple(sorted(unique_orbits))),
        digest="pending",
    )
    return replace(result, digest=_digest(result._payload())), pivots


def _child_faces(source, parent_face, birth):
    return tuple(sorted(
        face for face in source.face_tuple
        if birth in face and set(face) <= set(parent_face) | {birth}
    ))


def _initial_edge_value(interface, base, source, face, label,
                        oriented_edges, edge_values):
    move = sq.apply_descriptor(
        interface, source, ("1-3", tuple(face), tuple(label))
    )
    after = rc._carrier_after(interface.parent.algebra, move)
    edge = rc._directed_edge_key(source, after, move, base)
    if edge not in oriented_edges:
        raise GradedSurvivorCompletionError(
            "a screened initial edge is absent from the oriented skeleton"
        )
    return edge_values.get(edge, 0)


def _candidate_families(interface, parent, base, oriented_edges, edge_values,
                        work38_pivots):
    labels = tuple(product((0, 1), repeat=4))
    label_pairs = tuple(combinations(labels, 2))
    excluded = ((0, 0, 0, 0), (0, 0, 0, 1))
    descriptors = sq.arithmetic_descriptors(parent)
    base_faces = set(base.face_tuple)
    union_pivots = dict(work38_pivots)
    family_pivots = {
        "stellar-alternative-label": dict(work38_pivots),
        "flip-rooted-birth": dict(work38_pivots),
    }
    counters = {family: Counter() for family in family_pivots}
    raw_values = {family: set() for family in family_pivots}
    hashers = {family: sha256() for family in family_pivots}
    family_counts = Counter()
    selected = []
    global_hasher = sha256()
    candidate_index = 0
    family_index = Counter()
    rank_after_alternative = None

    def record(family, root_index, root_descriptor, face, orientation,
               ordered, label_pair, evaluation):
        nonlocal candidate_index
        reduced = _reduce(evaluation, work38_pivots)
        counters[family][reduced] += 1
        raw_values[family].add(evaluation)
        local_index = family_index[family]
        family_index[family] += 1
        family_counts[family] += 1
        payload = (
            local_index, root_index, tuple(face), orientation,
            tuple(ordered), label_pair, tuple(_bits(reduced)),
        )
        encoded = json.dumps(payload, default=list).encode("utf-8")
        hashers[family].update(encoded)
        global_hasher.update(json.dumps(
            (candidate_index, family, payload), default=list
        ).encode("utf-8"))
        if _insert(family_pivots[family], evaluation):
            pass
        if _insert(union_pivots, evaluation):
            row = SelectedCandidate(
                selection_index=len(selected), candidate_index=candidate_index,
                family=family, family_index=local_index,
                root_index=root_index,
                root_descriptor=tuple(root_descriptor), face=tuple(face),
                orientation_index=orientation, ordered_edge=tuple(ordered),
                label_pair=tuple(label_pair),
                evaluation_support=tuple(_bits(evaluation)),
                reduced_evaluation_support=tuple(_bits(reduced)),
                digest="pending",
            )
            selected.append(replace(row, digest=_digest(row._payload())))
        candidate_index += 1

    # Family 1: all label pairs except the one already sealed by Work 2-38.
    for root_index, root_descriptor in enumerate(descriptors):
        root_move = parent.arithmetic_pairs[root_index].forward
        if root_move.kind != "1-3":
            continue
        source = rc._carrier_after(interface.parent.algebra, root_move)
        root_face = tuple(root_descriptor[1])
        birth = max(source.vertices)
        faces = _child_faces(source, root_face, birth)
        if len(faces) != 3:
            raise GradedSurvivorCompletionError(
                "a stellar root has another child-face count"
            )
        for face in faces:
            prior = tuple(sorted(vertex for vertex in face if vertex != birth))
            values = {
                label: _initial_edge_value(
                    interface, base, source, face, label,
                    oriented_edges, edge_values,
                ) for label in labels
            }
            for label_pair in label_pairs:
                if label_pair == excluded:
                    continue
                evaluation = values[label_pair[0]] ^ values[label_pair[1]]
                for orientation, ordered in enumerate((prior, prior[::-1])):
                    record(
                        "stellar-alternative-label", root_index,
                        root_descriptor, face, orientation, ordered,
                        label_pair, evaluation,
                    )
    rank_after_alternative = len(union_pivots)

    # Family 2: after a flip, its two new faces share the new diagonal.  That
    # diagonal is the distinguished ordered edge of the generic birth cell.
    for root_index, root_descriptor in enumerate(descriptors):
        root_move = parent.arithmetic_pairs[root_index].forward
        if root_move.kind != "2-2":
            continue
        source = rc._carrier_after(interface.parent.algebra, root_move)
        new_faces = tuple(sorted(set(source.face_tuple) - base_faces))
        if len(new_faces) != 2:
            raise GradedSurvivorCompletionError(
                "a flip root has another new-face count"
            )
        diagonal = tuple(sorted(set(new_faces[0]) & set(new_faces[1])))
        if len(diagonal) != 2:
            raise GradedSurvivorCompletionError(
                "the two flip-rooted faces lost their new diagonal"
            )
        for face in new_faces:
            values = {
                label: _initial_edge_value(
                    interface, base, source, face, label,
                    oriented_edges, edge_values,
                ) for label in labels
            }
            for label_pair in label_pairs:
                evaluation = values[label_pair[0]] ^ values[label_pair[1]]
                for orientation, ordered in enumerate(
                        (diagonal, diagonal[::-1])):
                    record(
                        "flip-rooted-birth", root_index, root_descriptor,
                        face, orientation, ordered, label_pair, evaluation,
                    )

    families = []
    for family, root_kind in (
            ("stellar-alternative-label", "1-3"),
            ("flip-rooted-birth", "2-2")):
        counts = counters[family]
        count = family_counts[family]
        combined_rank = len(family_pivots[family])
        row = CandidateFamilyEvaluation(
            family=family, root_kind=root_kind, candidate_count=count,
            geometric_schema_count=count // 2,
            zero_reduced_evaluation_count=counts[0],
            nonzero_reduced_evaluation_count=count - counts[0],
            distinct_reduced_evaluation_count=len(counts),
            reduced_support_profile=tuple(sorted(Counter(
                len(tuple(_bits(value))) for value in (
                    value for value, multiplicity in counts.items()
                    for _ in range(multiplicity)
                )
            ).items())),
            reduced_multiplicity_profile=tuple(sorted(Counter(
                counts.values()
            ).items())), old_coordinate_rank=_rank(raw_values[family]),
            survivor_gain_rank=combined_rank - len(work38_pivots),
            work38_combined_rank=combined_rank,
            orientation_equal_schema_count=count // 2,
            orientation_different_schema_count=0,
            evaluation_stream_digest=hashers[family].hexdigest(),
            digest="pending",
        )
        families.append(replace(row, digest=_digest(row._payload())))

    # Recompute the reverse family-order marginal profile on distinct rows.
    reverse_pivots = dict(work38_pivots)
    reverse_profile = []
    for family in ("flip-rooted-birth", "stellar-alternative-label"):
        before = len(reverse_pivots)
        for value in counters[family]:
            _insert(reverse_pivots, value)
        reverse_profile.append((family, len(reverse_pivots) - before))
    forward_profile = (
        ("stellar-alternative-label",
         rank_after_alternative - len(work38_pivots)),
        ("flip-rooted-birth", len(union_pivots) - rank_after_alternative),
    )
    result = SurvivorDirectedSearch(
        label_count=len(labels),
        unordered_distinct_label_pair_count=len(label_pairs),
        excluded_work38_label_pair=excluded, families=tuple(families),
        total_candidate_count=sum(family_counts.values()),
        total_geometric_schema_count=sum(family_counts.values()) // 2,
        alternative_then_flip_gain_profile=forward_profile,
        flip_then_alternative_gain_profile=tuple(reverse_profile),
        union_old_coordinate_rank=len(union_pivots),
        union_survivor_gain_rank=(
            len(union_pivots) - len(work38_pivots)
        ), old_survivor_rank_after_union=315 - len(union_pivots),
        selected_candidates=tuple(selected),
        selected_family_profile=tuple(sorted(Counter(
            row.family for row in selected
        ).items())), selected_evaluation_digest=_digest(tuple(
            row.evaluation_support for row in selected
        )), evaluation_stream_digest=global_hasher.hexdigest(),
        digest="pending",
    )
    return replace(result, digest=_digest(result._payload()))


def _replay_selected_candidate(interface, parent, base, candidate):
    root_move = parent.arithmetic_pairs[candidate.root_index].forward
    source = rc._carrier_after(interface.parent.algebra, root_move)
    face = candidate.face
    x, y = candidate.ordered_edge
    try:
        z, = tuple(vertex for vertex in face if vertex not in (x, y))
    except ValueError:
        raise GradedSurvivorCompletionError(
            "a selected candidate has another opposite-vertex count"
        ) from None
    birth = max(source.vertices) + 1
    left_label, right_label = candidate.label_pair
    initials = (
        ("1-3", face, left_label), ("1-3", face, right_label),
    )
    steps = (
        (("1-3", tuple(sorted((x, y, birth))), right_label),),
        (("1-3", tuple(sorted((x, z, birth))), left_label),
         ("2-2", (z, birth))),
    )
    final_a, phi_a, _moves_a, edges_a, vertices_a = (
        dn._replay_structural_branch(
            interface, base, source, initials[0], steps[0]
        )
    )
    final_b, phi_b, _moves_b, edges_b, vertices_b = (
        dn._replay_structural_branch(
            interface, base, source, initials[1], steps[1]
        )
    )
    endpoint_map = od._endpoint_map(final_a, final_b, source.vertices)
    boundary = frozenset(set(edges_a).symmetric_difference(edges_b))
    if (
        rc._vertex_key(final_a, base) != rc._vertex_key(final_b, base)
        or phi_a != phi_b or endpoint_map == final_a.vertices
        or len(boundary) != 5 or dn._cycle_incidence(boundary)
    ):
        raise GradedSurvivorCompletionError(
            "a selected survivor-directed cell failed replay"
        )
    return (
        frozenset(set(edges_a) | set(edges_b)),
        frozenset(vertices_a | vertices_b), boundary,
    )


def _attachment_mode(name, oriented_edges, oriented_vertices, edge_values,
                     cells, work38_count, new_selected_count,
                     companion_count):
    all_edges = set(oriented_edges)
    all_vertices = set(oriented_vertices)
    boundaries = []
    evaluations = []
    boundary_hasher = sha256()
    for index, (_key, edges, vertices, boundary, expected_evaluation) in enumerate(cells):
        all_edges.update(edges)
        all_vertices.update(vertices)
        evaluation = 0
        for edge in boundary:
            evaluation ^= edge_values.get(edge, 0)
        if evaluation != expected_evaluation:
            raise GradedSurvivorCompletionError(
                "a replayed cell changed its screened dual evaluation"
            )
        boundaries.append(boundary)
        evaluations.append(evaluation)
        boundary_hasher.update(json.dumps((
            index, _digest(tuple(sorted(boundary, key=repr))),
            tuple(_bits(evaluation)),
        )).encode("utf-8"))
    new_edges = all_edges - set(oriented_edges)
    new_vertices = all_vertices - set(oriented_vertices)
    new_edge_index = {
        edge: index for index, edge in enumerate(sorted(new_edges, key=repr))
    }
    relative_rows = []
    for boundary, evaluation in zip(boundaries, evaluations):
        row = evaluation << len(new_edge_index)
        for edge in boundary:
            if edge in new_edge_index:
                row ^= 1 << new_edge_index[edge]
        relative_rows.append(row)
    relative_rank = _rank(relative_rows)
    cycle_increment = len(new_edges) - len(new_vertices)
    expanded_cycle = 82_197 + cycle_increment
    expanded_boundary = 81_882 + relative_rank
    expanded_h1 = expanded_cycle - expanded_boundary
    relative_kernel = len(cells) - relative_rank
    row = AttachmentModeAudit(
        mode=name, work38_cell_count=work38_count,
        new_selected_cell_count=new_selected_count,
        orientation_companion_cell_count=companion_count,
        total_cell_count=len(cells),
        distinct_boundary_count=len(set(boundaries)),
        evaluation_rank=_rank(evaluations),
        new_vertex_count=len(new_vertices), new_edge_count=len(new_edges),
        graph_cycle_increment=cycle_increment,
        relative_boundary_rank=relative_rank,
        expanded_graph_cycle_rank=expanded_cycle,
        expanded_boundary_rank=expanded_boundary,
        expanded_h1_rank=expanded_h1,
        strict_h1_gain=315 - expanded_h1,
        relative_kernel_rank=relative_kernel,
        necessary_new_three_cell_count=relative_kernel,
        boundary_stream_digest=boundary_hasher.hexdigest(),
        expanded_edge_digest=_digest(tuple(sorted(all_edges, key=repr))),
        digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


def _cycle_neutral_audit(interface, parent, base, oriented_edges,
                         oriented_vertices, edge_values, work38_audit,
                         work38_internals, search):
    work38_cells = []
    for index in work38_audit.selected_candidate_indices:
        edges, vertices, boundary = work38_internals[index]
        work38_cells.append((
            ("work38", index), edges, vertices, boundary,
            work38_audit.candidates[index].evaluation_mask,
        ))
    new_cells = []
    for row in search.selected_candidates:
        edges, vertices, boundary = _replay_selected_candidate(
            interface, parent, base, row
        )
        new_cells.append((
            (row.family, row.root_index, row.face, row.label_pair,
             row.orientation_index),
            edges, vertices, boundary,
            sum(1 << index for index in row.evaluation_support),
        ))
    independent_cells = work38_cells + new_cells

    companions = []
    # Add the unused local orientation for every Work-2-38 selected schema.
    for index in work38_audit.selected_candidate_indices:
        mate = index + 1 if index % 2 == 0 else index - 1
        edges, vertices, boundary = work38_internals[mate]
        companions.append((
            ("work38", mate), edges, vertices, boundary,
            work38_audit.candidates[mate].evaluation_mask,
        ))
    # Add the unused local orientation for every new selected schema.
    for row in search.selected_candidates:
        mate = replace(
            row, orientation_index=1 - row.orientation_index,
            ordered_edge=row.ordered_edge[::-1], digest="pending",
        )
        mate = replace(mate, digest=_digest(mate._payload()))
        edges, vertices, boundary = _replay_selected_candidate(
            interface, parent, base, mate
        )
        companions.append((
            (mate.family, mate.root_index, mate.face, mate.label_pair,
             mate.orientation_index),
            edges, vertices, boundary,
            sum(1 << index for index in mate.evaluation_support),
        ))
    keys = [row[0] for row in independent_cells + companions]
    if len(keys) != len(set(keys)):
        raise GradedSurvivorCompletionError(
            "an orientation-companion bundle contains duplicate cells"
        )
    independent = _attachment_mode(
        "independent-evaluation-basis", oriented_edges, oriented_vertices,
        edge_values, independent_cells, len(work38_cells), len(new_cells), 0,
    )
    companion = _attachment_mode(
        "opposite-orientation-companions", oriented_edges, oriented_vertices,
        edge_values, independent_cells + companions, len(work38_cells),
        len(new_cells), len(companions),
    )
    modes = (independent, companion)
    gains = tuple(row for row in modes if row.strict_h1_gain > 0)
    best = min(modes, key=lambda row: (
        row.expanded_h1_rank, row.total_cell_count, row.mode
    ))
    accepted = None if not gains else min(gains, key=lambda row: (
        row.expanded_h1_rank, row.total_cell_count, row.mode
    ))
    result = CycleNeutralAudit(
        modes=modes, strict_gain_mode_count=len(gains),
        best_mode=best.mode, best_expanded_h1_rank=best.expanded_h1_rank,
        accepted_mode=None if accepted is None else accepted.mode,
        accepted_additional_cell_count=(
            0 if accepted is None else accepted.total_cell_count - 16
        ), cycle_neutral_completion_found=accepted is not None,
        digest="pending",
    )
    return replace(result, digest=_digest(result._payload()))


def _apply_birth(interface, source, face, label):
    move = sq.apply_descriptor(
        interface, source, ("1-3", tuple(face), tuple(label))
    )
    return rc._carrier_after(interface.parent.algebra, move)


def _generic_birth_cell(interface, source, face, ordered, left_label,
                        right_label):
    x, y = ordered
    try:
        z, = tuple(vertex for vertex in face if vertex not in ordered)
    except ValueError:
        raise GradedSurvivorCompletionError(
            "a generic birth face has another opposite-vertex count"
        ) from None
    birth = max(source.vertices) + 1
    initials = (
        ("1-3", tuple(face), tuple(left_label)),
        ("1-3", tuple(face), tuple(right_label)),
    )
    steps = (
        (("1-3", tuple(sorted((x, y, birth))), tuple(right_label)),),
        (("1-3", tuple(sorted((x, z, birth))), tuple(left_label)),
         ("2-2", (z, birth))),
    )
    final_a, phi_a, _ = oc._replay_birth_branch(
        interface, source, initials[0], steps[0]
    )
    final_b, phi_b, _ = oc._replay_birth_branch(
        interface, source, initials[1], steps[1]
    )
    endpoint_map = od._endpoint_map(final_a, final_b, source.vertices)
    closes = (
        lr._provenance_key(final_a, source)
        == lr._provenance_key(final_b, source)
        and phi_a == phi_b
    )
    return closes, endpoint_map, final_a.vertices, phi_a, steps


def _third_birth_audit(interface, parent):
    labels = tuple(product((0, 1), repeat=4))
    label_pairs = tuple(combinations(labels, 2))
    zero, one = labels[0], labels[1]
    base = cr.combined_base_carrier(interface.parent)
    descriptors = sq.arithmetic_descriptors(parent)

    root = rc._carrier_after(
        interface.parent.algebra, parent.arithmetic_pairs[0].forward
    )
    source_two = _apply_birth(interface, root, (0, 1, 9), zero)
    representative = _apply_birth(
        interface, source_two, (0, 1, 10), zero
    )
    divergent = (
        ("1-3", (0, 1, 11), zero),
        ("1-3", (0, 1, 11), one),
    )
    levels_a = oc._birth_branch_levels(
        interface, representative, divergent[0], (0, 1, 11), 2, {}
    )
    levels_b = oc._birth_branch_levels(
        interface, representative, divergent[1], (0, 1, 11), 2, {}
    )
    minimal, canonical = oc._first_meeting(levels_a, levels_b)
    if not minimal or canonical is None:
        raise GradedSurvivorCompletionError(
            "the representative third-birth search did not close"
        )
    selected_steps = (canonical[5][0], canonical[6][0])
    recursive_steps = (
        (("1-3", (0, 1, 12), one),),
        (("1-3", (0, 11, 12), zero), ("2-2", (11, 12))),
    )
    search_hasher = sha256()
    for row in sorted(minimal, key=lambda value: (
            value[2], value[3], repr(value[4]))):
        search_hasher.update(json.dumps((
            row[2], row[3], _digest(row[4]), row[5], row[6]
        ), default=list).encode("utf-8"))

    # Exhaust every unordered distinct label pair on all three local child
    # faces at each of generations one, two and three.
    local_hasher = sha256()
    generation_rows = (
        (1, root, (0, 1, 3), 9),
        (2, source_two, (0, 1, 9), 10),
        (3, representative, (0, 1, 10), 11),
    )
    generation_profile = []
    local_closed = local_failed = 0
    for generation, source, parent_face, birth in generation_rows:
        faces = _child_faces(source, parent_face, birth)
        if len(faces) != 3:
            raise GradedSurvivorCompletionError(
                "a representative generation has another child-face count"
            )
        before = local_closed
        for face in faces:
            prior = tuple(sorted(vertex for vertex in face if vertex != birth))
            for label_pair in label_pairs:
                for orientation, ordered in enumerate((prior, prior[::-1])):
                    closes, endpoint_map, final_vertices, phi, steps = (
                        _generic_birth_cell(
                            interface, source, face, ordered,
                            label_pair[0], label_pair[1],
                        )
                    )
                    local_closed += int(closes)
                    local_failed += int(not closes)
                    if closes and endpoint_map == final_vertices:
                        raise GradedSurvivorCompletionError(
                            "a generic local birth cell has an identity map"
                        )
                    local_hasher.update(json.dumps((
                        generation, tuple(face), label_pair, orientation,
                        steps, endpoint_map, phi, closes,
                    ), default=list).encode("utf-8"))
        generation_profile.append((generation, local_closed - before))

    # The flip-rooted local geometry is checked separately on both new faces.
    flip_root = next(
        index for index, descriptor in enumerate(descriptors)
        if descriptor[0] == "2-2"
    )
    flip_source = rc._carrier_after(
        interface.parent.algebra,
        parent.arithmetic_pairs[flip_root].forward,
    )
    new_faces = tuple(sorted(set(flip_source.face_tuple) - set(base.face_tuple)))
    diagonal = tuple(sorted(set(new_faces[0]) & set(new_faces[1])))
    flip_closed = 0
    for face in new_faces:
        for label_pair in label_pairs:
            for orientation, ordered in enumerate((diagonal, diagonal[::-1])):
                closes, endpoint_map, final_vertices, phi, steps = (
                    _generic_birth_cell(
                        interface, flip_source, face, ordered,
                        label_pair[0], label_pair[1],
                    )
                )
                flip_closed += int(closes)
                local_failed += int(not closes)
                if closes and endpoint_map == final_vertices:
                    raise GradedSurvivorCompletionError(
                        "a flip-rooted generic birth cell has an identity map"
                    )
                local_hasher.update(json.dumps((
                    "flip", tuple(face), label_pair, orientation,
                    steps, endpoint_map, phi, closes,
                ), default=list).encode("utf-8"))
    local_closed += flip_closed

    root_labels = Counter()
    ancestor_labels = Counter()
    phi_profile = Counter()
    source_keys = set()
    orbit_hasher = sha256()
    sources = schemas = presentations = closed = failed = 0
    identity = nonidentity = 0
    stellar = 0
    for root_index, root_descriptor in enumerate(descriptors):
        root_move = parent.arithmetic_pairs[root_index].forward
        if root_move.kind != "1-3":
            continue
        stellar += 1
        descendant = rc._carrier_after(interface.parent.algebra, root_move)
        root_face = tuple(root_descriptor[1])
        birth_one = max(descendant.vertices)
        first_faces = _child_faces(descendant, root_face, birth_one)
        for first_face in first_faces:
            for first_label in (zero, one):
                source_two = _apply_birth(
                    interface, descendant, first_face, first_label
                )
                birth_two = max(source_two.vertices)
                second_faces = _child_faces(
                    source_two, first_face, birth_two
                )
                for second_face in second_faces:
                    for second_label in (zero, one):
                        source = _apply_birth(
                            interface, source_two, second_face, second_label
                        )
                        sources += 1
                        source_keys.add(rc._vertex_key(source, base))
                        birth_three = max(source.vertices)
                        third_faces = _child_faces(
                            source, second_face, birth_three
                        )
                        if len(third_faces) != 3:
                            raise GradedSurvivorCompletionError(
                                "a third-birth source has another child-face count"
                            )
                        for third_face in third_faces:
                            prior = tuple(sorted(
                                vertex for vertex in third_face
                                if vertex != birth_three
                            ))
                            schemas += 1
                            for orientation, ordered in enumerate(
                                    (prior, prior[::-1])):
                                presentations += 1
                                try:
                                    ok, endpoint_map, final_vertices, phi, steps = (
                                        _generic_birth_cell(
                                            interface, source, third_face,
                                            ordered, zero, one,
                                        )
                                    )
                                except (od.GradedOverlapError, pm.PhiMError):
                                    ok = False
                                    endpoint_map = final_vertices = ()
                                    phi = steps = ()
                                closed += int(ok)
                                failed += int(not ok)
                                is_identity = bool(
                                    ok and endpoint_map == final_vertices
                                )
                                identity += int(is_identity)
                                nonidentity += int(ok and not is_identity)
                                if ok:
                                    root_labels[tuple(root_descriptor[-1])] += 1
                                    ancestor_labels[(
                                        first_label, second_label
                                    )] += 1
                                    phi_profile[tuple(phi)] += 1
                                orbit_hasher.update(json.dumps((
                                    root_index, tuple(first_face), first_label,
                                    tuple(second_face), second_label,
                                    tuple(third_face), orientation, steps,
                                    endpoint_map, phi, ok,
                                ), default=list).encode("utf-8"))
    if (
        selected_steps != recursive_steps or stellar != 288
        or sources != 10_368 or len(source_keys) != sources
        or schemas != 31_104 or presentations != 62_208
        or closed != presentations or failed or identity
        or nonidentity != presentations
        or set(root_labels.values()) != {3_888}
        or set(ancestor_labels.values()) != {15_552}
        or tuple(generation_profile) != ((1, 720), (2, 720), (3, 720))
        or flip_closed != 480 or local_failed
    ):
        raise GradedSurvivorCompletionError(
            "the generic/third-birth audit failed its declared profile"
        )
    factorized = presentations * len(label_pairs)
    result = ThirdBirthAudit(
        representative_source_vertex_count=len(representative.vertices),
        representative_source_birth_count=(
            len(set(representative.vertices) - set(base.vertices))
        ), branch_path_counts=(
            tuple(len(level) for level in levels_a),
            tuple(len(level) for level in levels_b),
        ), first_score=canonical[:2],
        minimal_depth_profile=tuple(sorted(Counter(
            (row[2], row[3]) for row in minimal
        ).items())),
        minimal_endpoint_count=len({row[4] for row in minimal}),
        minimal_path_pair_count=sum(
            len(row[5]) * len(row[6]) for row in minimal
        ), selected_steps=selected_steps,
        recursively_shifted_template=selected_steps == recursive_steps,
        unordered_label_pair_count=len(label_pairs),
        local_generation_presentation_profile=tuple(generation_profile),
        local_flip_presentation_count=flip_closed,
        local_all_pair_closed_count=local_closed,
        local_all_pair_failed_count=local_failed,
        third_birth_source_count=sources,
        distinct_third_birth_source_count=len(source_keys),
        geometric_schema_count=schemas,
        fixed_pair_presentation_count=presentations,
        fixed_pair_closed_count=closed, fixed_pair_failed_count=failed,
        endpoint_identity_count=identity,
        endpoint_nonidentity_count=nonidentity,
        root_label_closure_profile=tuple(sorted(root_labels.items())),
        ancestor_label_closure_profile=tuple(sorted(ancestor_labels.items())),
        orbit_phi_profile=tuple(sorted(phi_profile.items())),
        factorized_all_pair_presentation_count=factorized,
        factorization_materialized=False,
        link_relative_factorization=(
            local_closed == 2_640 and closed == presentations
        ), search_digest=search_hasher.hexdigest(),
        local_label_digest=local_hasher.hexdigest(),
        orbit_digest=orbit_hasher.hexdigest(), digest="pending",
    )
    return replace(result, digest=_digest(result._payload()))


@dataclass(frozen=True)
class GradedSurvivorCompletionCertificate:
    parent_work38_digest: str
    parent_h1_digest: str
    survivor_stratification: SurvivorStratification
    survivor_search: SurvivorDirectedSearch
    cycle_neutral_audit: CycleNeutralAudit
    third_birth_audit: ThirdBirthAudit
    finite_descendant_reduction: bool
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_work38_digest, self.parent_h1_digest,
            self.survivor_stratification.digest,
            self.survivor_search.digest, self.cycle_neutral_audit.digest,
            self.third_birth_audit.digest,
            self.finite_descendant_reduction, self.global_theorem,
            self.conditional_statement,
        )

    def verifies(self):
        try:
            survivors = self.survivor_stratification
            search = self.survivor_search
            cycle = self.cycle_neutral_audit
            birth = self.third_birth_audit
            return (
                self.digest == _digest(self._payload())
                and survivors.digest == _digest(survivors._payload())
                and search.digest == _digest(search._payload())
                and cycle.digest == _digest(cycle._payload())
                and birth.digest == _digest(birth._payload())
                and all(row.digest == _digest(row._payload())
                        for row in survivors.coordinates)
                and all(row.digest == _digest(row._payload())
                        for row in search.selected_candidates)
                and all(row.digest == _digest(row._payload())
                        for row in search.families)
                and all(row.digest == _digest(row._payload())
                        for row in cycle.modes)
                and survivors.survivor_rank == 299
                and survivors.annihilator_pairing_identity
                and search.total_candidate_count == 218_592
                and search.total_geometric_schema_count == 109_296
                and birth.link_relative_factorization
                and birth.fixed_pair_failed_count == 0
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError, GradedSurvivorCompletionError):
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
        raise GradedSurvivorCompletionError("the rooted H1 basis drifted")
    if progress:
        progress("reconstructing the immediate oriented skeleton")
    oriented_edges, oriented_vertices, edge_values = dn._oriented_skeleton(
        interface, parent, details, h1
    )
    if progress:
        progress("replaying the Work-2-38 normalization family")
    work38_audit, work38_internals = dn._candidate_audit(
        interface, parent, rooted, details, h1,
        oriented_edges, oriented_vertices, edge_values,
    )
    if work38_audit.digest != (
        "c36110a24f87d5fefa268ab1f08ef4ca98d1ce54b88942187377e0367a622f79"
    ):
        raise GradedSurvivorCompletionError(
            "the Work-2-38 evaluation audit drifted"
        )
    if progress:
        progress("constructing and orbit-stratifying all 299 survivor duals")
    survivors, work38_pivots = _survivor_stratification(
        parent, h1, work38_audit
    )
    if progress:
        progress("screening 218,592 survivor-directed candidate cells")
    search = _candidate_families(
        interface, parent, details["base"], oriented_edges, edge_values,
        work38_pivots,
    )
    if progress:
        progress("measuring exact path-cycle cost and orientation companions")
    cycle = _cycle_neutral_audit(
        interface, parent, details["base"], oriented_edges,
        oriented_vertices, edge_values, work38_audit, work38_internals,
        search,
    )
    if progress:
        progress("searching and transporting the third-birth template")
    birth = _third_birth_audit(interface, parent)
    statement = (
        "A global theorem still requires replay-backed cells whose relative "
        "boundary rank exceeds their path-skeleton cycle cost, plus a true "
        "inductive proof that the factor-verified birth template exhausts "
        "all descendant critical schemas."
    )
    certificate = GradedSurvivorCompletionCertificate(
        parent_work38_digest=(
            "13972cc9328e3e36b8794b1e51607163e2781c86319d6e4364f13afbe6bdb3fc"
        ), parent_h1_digest=h1.digest,
        survivor_stratification=survivors, survivor_search=search,
        cycle_neutral_audit=cycle, third_birth_audit=birth,
        finite_descendant_reduction=False, global_theorem=False,
        conditional_statement=statement, digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if not certificate.verifies():
        raise GradedSurvivorCompletionError(
            "the Work-2-39 certificate failed"
        )
    return certificate


@lru_cache(maxsize=1)
def certify_graded_survivor_completion():
    return _build_certificate()


def graded_survivor_completion_table():
    certificate = certify_graded_survivor_completion()
    survivors = certificate.survivor_stratification
    search = certificate.survivor_search
    cycle = certificate.cycle_neutral_audit
    birth = certificate.third_birth_audit
    return {
        "parent_work38_digest": certificate.parent_work38_digest,
        "parent_h1_digest": certificate.parent_h1_digest,
        "survivor_counts": (
            survivors.full_h1_rank, survivors.work38_evaluation_rank,
            survivors.survivor_rank, survivors.annihilator_basis_rank,
        ),
        "survivor_pivots": survivors.work38_pivot_indices,
        "survivor_class_indices": survivors.survivor_class_indices,
        "survivor_profiles": (
            survivors.annihilator_support_profile,
            survivors.survivor_cycle_support_profile,
            survivors.survivor_root_count_profile,
            survivors.survivor_sector_profile,
        ),
        "survivor_orbits": (
            survivors.automorphism_count,
            survivors.distinct_root_signature_count,
            survivors.root_signature_orbit_count,
            survivors.root_signature_orbit_size_profile,
        ),
        "survivor_digests": (
            survivors.survivor_class_digest,
            survivors.annihilator_basis_digest,
            survivors.root_orbit_digest, survivors.digest,
        ),
        "candidate_family_rows": tuple(
            row._payload() + (row.digest,) for row in search.families
        ),
        "candidate_union": (
            search.total_candidate_count,
            search.total_geometric_schema_count,
            search.alternative_then_flip_gain_profile,
            search.flip_then_alternative_gain_profile,
            search.union_old_coordinate_rank,
            search.union_survivor_gain_rank,
            search.old_survivor_rank_after_union,
            len(search.selected_candidates),
            search.selected_family_profile,
        ),
        "candidate_digests": (
            search.selected_evaluation_digest,
            search.evaluation_stream_digest, search.digest,
        ),
        "attachment_modes": tuple(
            row._payload() + (row.digest,) for row in cycle.modes
        ),
        "cycle_neutral_verdict": (
            cycle.strict_gain_mode_count, cycle.best_mode,
            cycle.best_expanded_h1_rank, cycle.accepted_mode,
            cycle.accepted_additional_cell_count,
            cycle.cycle_neutral_completion_found,
        ),
        "third_birth_search": (
            birth.representative_source_vertex_count,
            birth.representative_source_birth_count,
            birth.branch_path_counts, birth.first_score,
            birth.minimal_depth_profile, birth.minimal_endpoint_count,
            birth.minimal_path_pair_count, birth.selected_steps,
            birth.recursively_shifted_template,
        ),
        "third_birth_local": (
            birth.unordered_label_pair_count,
            birth.local_generation_presentation_profile,
            birth.local_flip_presentation_count,
            birth.local_all_pair_closed_count,
            birth.local_all_pair_failed_count,
        ),
        "third_birth_orbit": (
            birth.third_birth_source_count,
            birth.distinct_third_birth_source_count,
            birth.geometric_schema_count,
            birth.fixed_pair_presentation_count,
            birth.fixed_pair_closed_count,
            birth.fixed_pair_failed_count,
            birth.endpoint_identity_count,
            birth.endpoint_nonidentity_count,
            birth.factorized_all_pair_presentation_count,
            birth.factorization_materialized,
            birth.link_relative_factorization,
        ),
        "third_birth_profiles": (
            birth.root_label_closure_profile,
            birth.ancestor_label_closure_profile,
            birth.orbit_phi_profile,
        ),
        "third_birth_digests": (
            birth.search_digest, birth.local_label_digest,
            birth.orbit_digest, birth.digest,
        ),
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "digest": certificate.digest,
    }


def verifies_graded_survivor_completion_table(table=None):
    expected = graded_survivor_completion_table()
    return expected == (expected if table is None else table)
