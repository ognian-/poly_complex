"""Targeted hard-overlap completion and stellar-history contraction probe.

Work 2-47 left exactly 52 parameterized descendant law signatures, covering
146 raw peaks.  Every one is a 2-2/2-2 overlap.  This module runs a complete
residual-depth-at-most-two endpoint search on precisely those signatures,
then transports the chosen guarded path pair through every concrete member
of its law germ and replays the member endpoints and four-bit defects.

The second audit tests a conservative stellar-history quotient.  A newest
stellar step may be erased only when the complete closed support of both
moves is disjoint from the new vertex star and both descriptors replay on
the parent.  Such an erasure is a literal exterior identity whisker, not a
heuristic deletion.  Iterating this rule gives a history-reduced germ and a
new depth-one/depth-two saturation comparison.

The result remains a finite named-torus probe along one canonical stellar
chain.  Closing all 52 hard signatures would not by itself exhaust arbitrary
descendants; failure of the conservative history quotient would not rule out
a stronger relative stellar-collapse lemma.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from multiprocessing import get_context

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import graded_constructor_pair_registry as cp
from apoly import graded_long_resolutions as lr
from apoly import graded_overlap_diamonds as od
from apoly import phi_m as pm

__all__ = [
    "GradedHardOverlapHistoryError",
    "HardOverlapTemplate",
    "HardMemberReplay",
    "HistoryReductionWitness",
    "GradedHardOverlapHistoryCertificate",
    "certify_graded_hard_overlap_history",
    "graded_hard_overlap_history_table",
    "verifies_graded_hard_overlap_history_table",
]


class GradedHardOverlapHistoryError(ValueError):
    """Fail-closed guard for the targeted Work-2-48 layer."""


WORK47_DIGEST = "3c4f7b2019b85878931135d54ae5ccd1a3b021ce22b82642b3b2472bc2a8e9ed"


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _xor4(*values):
    return od._xor4(*values)


def _path_key(path):
    return repr(path[0])


def _one_ring(source, support):
    result = set(support)
    for face in source.face_tuple:
        if set(face) & set(support):
            result.update(face)
    return tuple(sorted(result))


def _branch_levels(interface, source, initial, allowed_old, depth_bound=2):
    """BFS modulo exact carriers, retaining counts before endpoint folding."""
    provenance_cache = {}
    source_key = lr._provenance_key(source, source, provenance_cache)
    source_structural = cr.carrier_key(source)
    first_move, endpoint, endpoint_phi = cp._apply(interface, source, initial)
    endpoint_key = lr._provenance_key(endpoint, source, provenance_cache)
    first = (
        (), endpoint, endpoint_phi, (source_key, endpoint_key),
        (tuple(first_move.defect),), (first_move.digest,),
    )
    levels = [[first]]
    explored = [1]
    for _depth in range(1, depth_bound + 1):
        next_level = {}
        generated = 0
        for steps, carrier, before_phi, nodes, defects, move_digests in levels[-1]:
            for descriptor in lr._residual_descriptors(
                    carrier, source, allowed_old):
                try:
                    move, after, after_phi = cp._apply(
                        interface, carrier, descriptor, before_phi
                    )
                except (od.GradedOverlapError, pm.PhiMError):
                    continue
                key = lr._provenance_key(after, source, provenance_cache)
                structural = cr.carrier_key(after)
                if (structural == source_structural
                        or (len(nodes) >= 2 and key == nodes[-2])):
                    continue
                generated += 1
                candidate = (
                    steps + (tuple(descriptor),), after, after_phi,
                    nodes + (key,), defects + (tuple(move.defect),),
                    move_digests + (move.digest,),
                )
                exact_key = (key, structural)
                old = next_level.get(exact_key)
                if old is None or _path_key(candidate) < _path_key(old):
                    next_level[exact_key] = candidate
        levels.append(list(next_level.values()))
        explored.append(generated)
    return tuple(tuple(level) for level in levels), tuple(explored)


def _first_exact_meeting(source, levels_left, levels_right):
    tables = []
    for levels in (levels_left, levels_right):
        depth_tables = []
        for level in levels:
            table = defaultdict(list)
            for row in level:
                table[row[3][-1]].append(row)
            depth_tables.append(table)
        tables.append(tuple(depth_tables))
    candidates = []
    for depth_left, left in enumerate(tables[0]):
        for depth_right, right in enumerate(tables[1]):
            for endpoint in set(left) & set(right):
                for path_left in left[endpoint]:
                    for path_right in right[endpoint]:
                        candidates.append((
                            depth_left + depth_right,
                            max(depth_left, depth_right),
                            depth_left, depth_right, endpoint,
                            path_left, path_right,
                        ))
    for selected in sorted(
            candidates,
            key=lambda row: (row[0], row[1], repr(row[4]),
                             _path_key(row[5]), _path_key(row[6]))):
        (_total, _maximum, depth_left, depth_right, endpoint,
         left, right) = selected
        if (left[2] != right[2]
                or _xor4(*left[4]) != _xor4(*right[4])):
            continue
        try:
            endpoint_map = od._endpoint_map(
                left[1], right[1], source.vertices
            )
        except od.GradedOverlapError:
            continue
        if (lr._provenance_key(left[1], source) != endpoint
                or lr._provenance_key(right[1], source) != endpoint):
            continue
        return {
            "depth_pair": (depth_left, depth_right),
            "steps": (left[0], right[0]),
            "endpoint_map": endpoint_map,
            "endpoint_identity": endpoint_map == left[1].vertices,
            "total_defect": _xor4(*left[4]),
            "final_phi": left[2],
            "branch_move_digests": (left[5], right[5]),
            "branch_defects": (left[4], right[4]),
            "endpoint_digests": (
                _digest(cr.carrier_key(left[1])),
                _digest(cr.carrier_key(right[1])),
            ),
        }
    return None


def _search_one(generation, descriptors, interface=None, sources=None):
    interface = gr.graded_interface() if interface is None else interface
    sources = cp._sources(interface) if sources is None else sources
    source = sources[generation][0]
    support = set()
    for descriptor in descriptors:
        support.update(od._candidate_support(source, descriptor))
    tiers = (
        ("exact-support", tuple(sorted(support))),
        ("source-one-ring", _one_ring(source, support)),
    )
    last = None
    for tier, allowed in tiers:
        left, explored_left = _branch_levels(
            interface, source, descriptors[0], allowed, 2
        )
        right, explored_right = _branch_levels(
            interface, source, descriptors[1], allowed, 2
        )
        meeting = _first_exact_meeting(source, left, right)
        last = {
            "tier": tier, "allowed_old": allowed,
            "retained_counts": (
                tuple(len(level) for level in left),
                tuple(len(level) for level in right),
            ),
            "explored_counts": (explored_left, explored_right),
            "meeting": meeting,
        }
        if meeting is not None:
            return last
    return last


_WORKER_INTERFACE = None
_WORKER_SOURCES = None


def _worker_search(task):
    global _WORKER_INTERFACE, _WORKER_SOURCES
    if _WORKER_INTERFACE is None:
        _WORKER_INTERFACE = gr.graded_interface()
        _WORKER_SOURCES = cp._sources(_WORKER_INTERFACE)
    index, generation, descriptors = task
    return index, _search_one(
        generation, descriptors, _WORKER_INTERFACE, _WORKER_SOURCES
    )


def _map_descriptor(descriptor, mapping):
    descriptor = tuple(descriptor)

    def travel(vertex):
        return mapping.get(vertex, vertex)

    if descriptor[0] == "1-3":
        return (
            "1-3", tuple(sorted(travel(vertex) for vertex in descriptor[1])),
            tuple(descriptor[2]),
        )
    if descriptor[0] == "2-2":
        return "2-2", tuple(sorted(travel(vertex) for vertex in descriptor[1]))
    if descriptor[0] == "3-1":
        return "3-1", travel(descriptor[1])
    raise GradedHardOverlapHistoryError("another transported descriptor appeared")


def _template_transport(source, representative, member, steps):
    germ_rep, _count_rep, map_rep, swap_rep = (
        cp._canonical_law_germ_with_witness(source, representative)
    )
    germ_member, _count_member, map_member, swap_member = (
        cp._canonical_law_germ_with_witness(source, member)
    )
    if germ_rep != germ_member:
        raise GradedHardOverlapHistoryError(
            "a hard member has another parameterized law germ"
        )
    inverse_member = {canonical: vertex for vertex, canonical in map_member.items()}
    if len(inverse_member) != len(map_member):
        raise GradedHardOverlapHistoryError("a canonical vertex map is not injective")
    mapping = {
        vertex: inverse_member[canonical]
        for vertex, canonical in map_rep.items()
    }
    branch_swap = bool(swap_rep) ^ bool(swap_member)
    target = member[::-1] if branch_swap else member
    mapped_initials = tuple(
        _map_descriptor(descriptor, mapping) for descriptor in representative
    )
    if mapped_initials != target:
        raise GradedHardOverlapHistoryError(
            "the canonical germ map did not transport the initial pair"
        )
    mapped_steps = tuple(
        tuple(_map_descriptor(step, mapping) for step in branch)
        for branch in steps
    )
    if branch_swap:
        mapped_steps = mapped_steps[::-1]
    return tuple(member), mapped_steps, tuple(sorted(mapping.items())), branch_swap


def _replay_member(interface, source, descriptors, steps):
    finals = []
    final_phis = []
    defects = []
    move_digests = []
    node_keys = []
    source_key = lr._provenance_key(source, source)
    for initial, branch in zip(descriptors, steps):
        move, current, current_phi = cp._apply(interface, source, initial)
        branch_defects = [tuple(move.defect)]
        branch_digests = [move.digest]
        nodes = [source_key, lr._provenance_key(current, source)]
        for descriptor in branch:
            move, current, current_phi = cp._apply(
                interface, current, descriptor, current_phi
            )
            key = lr._provenance_key(current, source)
            if key == source_key or (len(nodes) >= 2 and key == nodes[-2]):
                raise GradedHardOverlapHistoryError(
                    "a transported hard branch introduced a backtrack"
                )
            nodes.append(key)
            branch_defects.append(tuple(move.defect))
            branch_digests.append(move.digest)
        finals.append(current)
        final_phis.append(current_phi)
        defects.append(tuple(branch_defects))
        move_digests.append(tuple(branch_digests))
        node_keys.append(tuple(nodes))
    endpoint_map = od._endpoint_map(finals[0], finals[1], source.vertices)
    total_left = _xor4(*defects[0])
    total_right = _xor4(*defects[1])
    closes = (
        lr._provenance_key(finals[0], source)
        == lr._provenance_key(finals[1], source)
        and final_phis[0] == final_phis[1]
        and total_left == total_right
    )
    return {
        "closes": closes,
        "endpoint_map": endpoint_map,
        "endpoint_identity": endpoint_map == finals[0].vertices,
        "total_defect": total_left,
        "final_phi": final_phis[0],
        "branch_defects": tuple(defects),
        "branch_move_digests": tuple(move_digests),
        "node_key_digests": tuple(
            tuple(_digest(key) for key in nodes) for nodes in node_keys
        ),
        "endpoint_digests": tuple(
            _digest(cr.carrier_key(carrier)) for carrier in finals
        ),
    }


def _newest_star(source):
    born = tuple(vertex for vertex in source.vertices if vertex >= 9)
    if not born:
        return None, (), ()
    newest = max(born)
    faces = tuple(face for face in source.face_tuple if newest in face)
    vertices = tuple(sorted({vertex for face in faces for vertex in face}))
    return newest, faces, vertices


def _history_reduce(interface, sources, generation, descriptors):
    current_generation = generation
    current_source = sources[generation][0]
    contracted = []
    star_profiles = []
    while current_generation > 0:
        parent = sources[current_generation][2]
        newest, star_faces, star_vertices = _newest_star(current_source)
        support = set()
        for descriptor in descriptors:
            support.update(od._candidate_support(current_source, descriptor))
        disjoint = not support & set(star_vertices)
        replayable = False
        if disjoint and newest not in support:
            try:
                for descriptor in descriptors:
                    cp._apply(interface, parent, descriptor)
                replayable = True
            except (od.GradedOverlapError, pm.PhiMError):
                replayable = False
        star_profiles.append((
            current_generation, newest, tuple(star_faces), tuple(star_vertices),
            tuple(sorted(support)), disjoint, replayable,
        ))
        if not (disjoint and replayable):
            break
        contracted.append(newest)
        current_generation -= 1
        current_source = parent
    germ, _permutations = cp._canonical_law_germ(
        current_source, descriptors
    )
    return current_generation, tuple(contracted), tuple(star_profiles), germ


@dataclass(frozen=True)
class HardOverlapTemplate:
    index: int
    predecessor_witness_index: int
    generation: int
    descriptors: tuple[tuple, tuple]
    raw_member_count: int
    active_support_size: int
    active_birth_count: int
    tier: str
    allowed_old: tuple[int, ...]
    retained_branch_counts: tuple[tuple[int, ...], tuple[int, ...]]
    explored_branch_counts: tuple[tuple[int, ...], tuple[int, ...]]
    minimal_depth_pair: tuple[int, int] | None
    selected_steps: tuple[tuple, tuple]
    endpoint_map: tuple[int, ...]
    endpoint_map_identity: bool
    total_defect: tuple[int, int, int, int]
    final_phi: tuple[int, int, int, int]
    branch_move_digests: tuple[tuple[str, ...], tuple[str, ...]]
    branch_defects: tuple
    endpoint_digests: tuple[str, str]
    closes: bool
    source_birth_dependency: tuple[int, ...]
    history_reduced_generation: int
    history_contracted_births: tuple[int, ...]
    digest: str

    def _payload(self):
        return (
            self.index, self.predecessor_witness_index, self.generation,
            self.descriptors, self.raw_member_count, self.active_support_size,
            self.active_birth_count, self.tier, self.allowed_old,
            self.retained_branch_counts, self.explored_branch_counts,
            self.minimal_depth_pair, self.selected_steps, self.endpoint_map,
            self.endpoint_map_identity, self.total_defect, self.final_phi,
            self.branch_move_digests, self.branch_defects,
            self.endpoint_digests, self.closes, self.source_birth_dependency,
            self.history_reduced_generation, self.history_contracted_births,
        )


@dataclass(frozen=True)
class HardMemberReplay:
    index: int
    template_index: int
    generation: int
    descriptors: tuple[tuple, tuple]
    transported_steps: tuple[tuple, tuple]
    local_vertex_map: tuple[tuple[int, int], ...]
    branch_swapped: bool
    endpoint_map: tuple[int, ...]
    endpoint_map_identity: bool
    total_defect: tuple[int, int, int, int]
    final_phi: tuple[int, int, int, int]
    branch_move_digests: tuple[tuple[str, ...], tuple[str, ...]]
    branch_defects: tuple
    node_key_digests: tuple
    endpoint_digests: tuple[str, str]
    closes: bool
    digest: str

    def _payload(self):
        return (
            self.index, self.template_index, self.generation,
            self.descriptors, self.transported_steps, self.local_vertex_map,
            self.branch_swapped, self.endpoint_map,
            self.endpoint_map_identity, self.total_defect, self.final_phi,
            self.branch_move_digests, self.branch_defects,
            self.node_key_digests, self.endpoint_digests, self.closes,
        )


@dataclass(frozen=True)
class HistoryReductionWitness:
    index: int
    predecessor_witness_index: int
    generation: int
    family: str
    raw_pair_multiplicity: int
    descriptors: tuple[tuple, tuple]
    initial_germ_digest: str
    reduced_generation: int
    contracted_births: tuple[int, ...]
    star_checks: tuple
    reduced_germ: tuple
    reduced_germ_digest: str
    strict_history_decrease: bool
    digest: str

    def _payload(self):
        return (
            self.index, self.predecessor_witness_index, self.generation,
            self.family, self.raw_pair_multiplicity, self.descriptors,
            self.initial_germ_digest, self.reduced_generation,
            self.contracted_births, self.star_checks, self.reduced_germ,
            self.reduced_germ_digest, self.strict_history_decrease,
        )


@dataclass(frozen=True)
class GradedHardOverlapHistoryCertificate:
    fixture_name: str
    parent_work47_digest: str
    hard_signature_count: int
    hard_raw_pair_count: int
    hard_generation_profile: tuple
    hard_support_size_profile: tuple
    hard_active_birth_profile: tuple
    hard_raw_multiplicity_profile: tuple
    hard_move_kind_profile: tuple
    templates: tuple[HardOverlapTemplate, ...]
    resolved_template_count: int
    unresolved_template_count: int
    resolved_raw_pair_count: int
    unresolved_raw_pair_count: int
    tier_profile: tuple
    minimal_depth_profile: tuple
    retained_depth_two_endpoint_profile: tuple
    explored_depth_two_path_count: int
    residual_kind_word_profile: tuple
    template_endpoint_identity_profile: tuple
    template_source_birth_dependency_profile: tuple
    member_replays: tuple[HardMemberReplay, ...]
    member_replay_count: int
    member_closed_count: int
    member_failed_count: int
    member_endpoint_identity_profile: tuple
    member_branch_swap_profile: tuple
    member_defect_profile: tuple
    history_witnesses: tuple[HistoryReductionWitness, ...]
    history_witness_count: int
    history_contraction_profile: tuple
    history_reduced_generation_profile: tuple
    depth_one_original_law_type_count: int
    depth_two_original_law_type_count: int
    depth_one_reduced_law_type_count: int
    depth_two_reduced_law_type_count: int
    depth_one_two_reduced_intersection_count: int
    new_depth_two_reduced_law_type_count: int
    history_reduced_saturation: bool
    hard_overlap_completion: bool
    complete_bounded_pair_resolution: bool
    conservative_history_contraction_natural: bool
    exterior_context_resolution_factorization: bool
    lexicographic_history_measure_decreases: bool
    finite_descendant_critical_taxonomy_exhausted: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    search_stream_digest: str
    member_stream_digest: str
    history_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.fixture_name, self.parent_work47_digest,
            self.hard_signature_count, self.hard_raw_pair_count,
            self.hard_generation_profile, self.hard_support_size_profile,
            self.hard_active_birth_profile,
            self.hard_raw_multiplicity_profile, self.hard_move_kind_profile,
            tuple(row.digest for row in self.templates),
            self.resolved_template_count, self.unresolved_template_count,
            self.resolved_raw_pair_count, self.unresolved_raw_pair_count,
            self.tier_profile, self.minimal_depth_profile,
            self.retained_depth_two_endpoint_profile,
            self.explored_depth_two_path_count,
            self.residual_kind_word_profile,
            self.template_endpoint_identity_profile,
            self.template_source_birth_dependency_profile,
            tuple(row.digest for row in self.member_replays),
            self.member_replay_count, self.member_closed_count,
            self.member_failed_count, self.member_endpoint_identity_profile,
            self.member_branch_swap_profile, self.member_defect_profile,
            tuple(row.digest for row in self.history_witnesses),
            self.history_witness_count, self.history_contraction_profile,
            self.history_reduced_generation_profile,
            self.depth_one_original_law_type_count,
            self.depth_two_original_law_type_count,
            self.depth_one_reduced_law_type_count,
            self.depth_two_reduced_law_type_count,
            self.depth_one_two_reduced_intersection_count,
            self.new_depth_two_reduced_law_type_count,
            self.history_reduced_saturation, self.hard_overlap_completion,
            self.complete_bounded_pair_resolution,
            self.conservative_history_contraction_natural,
            self.exterior_context_resolution_factorization,
            self.lexicographic_history_measure_decreases,
            self.finite_descendant_critical_taxonomy_exhausted,
            self.finite_descendant_reduction, self.global_theorem,
            self.search_stream_digest, self.member_stream_digest,
            self.history_stream_digest,
        )

    def verifies(self):
        try:
            if (self.digest != _digest(self._payload())
                    or self.parent_work47_digest != WORK47_DIGEST):
                return False
            if any(row.digest != _digest(row._payload())
                   for row in self.templates):
                return False
            if any(row.digest != _digest(row._payload())
                   for row in self.member_replays):
                return False
            if any(row.digest != _digest(row._payload())
                   for row in self.history_witnesses):
                return False
            if self.hard_signature_count != len(self.templates):
                return False
            if self.member_replay_count != len(self.member_replays):
                return False
            if self.history_witness_count != len(self.history_witnesses):
                return False
            if self.resolved_template_count + self.unresolved_template_count != self.hard_signature_count:
                return False
            if self.member_closed_count + self.member_failed_count != self.member_replay_count:
                return False
            if self.finite_descendant_reduction or self.global_theorem:
                return False
            return True
        except (TypeError, ValueError):
            return False


def _raw_hard_members(interface, sources, misses):
    by_key = {
        (row.generation, row.canonical_germ): row for row in misses
    }
    members = defaultdict(list)
    for generation in (1, 2):
        source, menu = sources[generation][:2]
        flips = tuple(tuple(row[0]) for row in menu if row[0][0] == "2-2")
        for pair in combinations(flips, 2):
            germ, _count = cp._canonical_law_germ(source, pair)
            witness = by_key.get((generation, germ))
            if witness is not None:
                members[witness.index].append(tuple(pair))
    result = {
        index: tuple(sorted(rows, key=repr)) for index, rows in members.items()
    }
    for witness in misses:
        if len(result.get(witness.index, ())) != witness.raw_pair_multiplicity:
            raise GradedHardOverlapHistoryError(
                "a hard law germ raw multiplicity drifted"
            )
    if sum(map(len, result.values())) != 146:
        raise GradedHardOverlapHistoryError("the raw hard census drifted")
    return result


def _build_certificate(progress=None, worker_count=8):
    parent = cp._build_certificate(
        progress=(None if progress is None else
                  lambda value: progress("Work47 " + value))
    )
    if parent.digest != WORK47_DIGEST:
        raise GradedHardOverlapHistoryError("the Work-2-47 parent drifted")
    interface = gr.graded_interface()
    sources = cp._sources(interface)
    misses = tuple(
        row for row in parent.resolution_witnesses
        if not row.resolution_closes
    )
    if (len(misses) != 52
            or sum(row.raw_pair_multiplicity for row in misses) != 146
            or any(row.move_kind_pair != ("2-2", "2-2") for row in misses)):
        raise GradedHardOverlapHistoryError("the Work-2-47 hard input drifted")
    raw_members = _raw_hard_members(interface, sources, misses)

    tasks = tuple(
        (index, row.generation, row.descriptors)
        for index, row in enumerate(misses)
    )
    if worker_count > 1:
        with ProcessPoolExecutor(
                max_workers=worker_count, mp_context=get_context("fork")) as pool:
            searched = dict(pool.map(_worker_search, tasks))
    else:
        searched = dict(_worker_search(task) for task in tasks)

    templates = []
    search_hasher = sha256()
    for index, witness in enumerate(misses):
        search = searched[index]
        meeting = search["meeting"]
        closes = meeting is not None
        if meeting is None:
            depth_pair = None
            steps = ((), ())
            endpoint_map = ()
            endpoint_identity = False
            total_defect = final_phi = (0, 0, 0, 0)
            move_digests = ((), ())
            branch_defects = ((), ())
            endpoint_digests = ("", "")
        else:
            depth_pair = meeting["depth_pair"]
            steps = meeting["steps"]
            endpoint_map = meeting["endpoint_map"]
            endpoint_identity = meeting["endpoint_identity"]
            total_defect = meeting["total_defect"]
            final_phi = meeting["final_phi"]
            move_digests = meeting["branch_move_digests"]
            branch_defects = meeting["branch_defects"]
            endpoint_digests = meeting["endpoint_digests"]
        source_births = set(
            vertex for vertex in sources[witness.generation][0].vertices
            if vertex >= 9
        )
        dependency = tuple(sorted(
            source_births & {
                vertex for branch in steps for descriptor in branch
                for vertex in (
                    tuple(descriptor[1]) if descriptor[0] in ("1-3", "2-2")
                    else (descriptor[1],)
                )
            }
        ))
        reduced_generation, contracted, _checks, _germ = _history_reduce(
            interface, sources, witness.generation, witness.descriptors
        )
        template = HardOverlapTemplate(
            index=index, predecessor_witness_index=witness.index,
            generation=witness.generation, descriptors=witness.descriptors,
            raw_member_count=witness.raw_pair_multiplicity,
            active_support_size=witness.active_support_size,
            active_birth_count=witness.active_birth_count,
            tier=search["tier"], allowed_old=search["allowed_old"],
            retained_branch_counts=search["retained_counts"],
            explored_branch_counts=search["explored_counts"],
            minimal_depth_pair=depth_pair, selected_steps=steps,
            endpoint_map=endpoint_map,
            endpoint_map_identity=endpoint_identity,
            total_defect=total_defect, final_phi=final_phi,
            branch_move_digests=move_digests,
            branch_defects=branch_defects,
            endpoint_digests=endpoint_digests, closes=closes,
            source_birth_dependency=dependency,
            history_reduced_generation=reduced_generation,
            history_contracted_births=contracted, digest="pending",
        )
        template = replace(template, digest=_digest(template._payload()))
        templates.append(template)
        search_hasher.update(json.dumps(
            template._payload(), sort_keys=True, default=list
        ).encode("utf-8"))
        if progress is not None:
            progress(
                f"hard {index + 1}/52 generation {witness.generation} "
                f"tier {template.tier} depth {template.minimal_depth_pair}"
            )

    member_rows = []
    member_hasher = sha256()
    for template, witness in zip(templates, misses):
        if not template.closes:
            continue
        source = sources[template.generation][0]
        for member in raw_members[witness.index]:
            descriptors, steps, mapping, swapped = _template_transport(
                source, witness.descriptors, member, template.selected_steps
            )
            replay = _replay_member(interface, source, descriptors, steps)
            row = HardMemberReplay(
                index=len(member_rows), template_index=template.index,
                generation=template.generation, descriptors=descriptors,
                transported_steps=steps, local_vertex_map=mapping,
                branch_swapped=swapped,
                endpoint_map=replay["endpoint_map"],
                endpoint_map_identity=replay["endpoint_identity"],
                total_defect=replay["total_defect"],
                final_phi=replay["final_phi"],
                branch_move_digests=replay["branch_move_digests"],
                branch_defects=replay["branch_defects"],
                node_key_digests=replay["node_key_digests"],
                endpoint_digests=replay["endpoint_digests"],
                closes=replay["closes"], digest="pending",
            )
            row = replace(row, digest=_digest(row._payload()))
            member_rows.append(row)
            member_hasher.update(json.dumps(
                row._payload(), sort_keys=True, default=list
            ).encode("utf-8"))

    history_rows = []
    history_hasher = sha256()
    reduced_sets = {1: set(), 2: set()}
    for witness in parent.resolution_witnesses:
        reduced_generation, contracted, checks, germ = _history_reduce(
            interface, sources, witness.generation, witness.descriptors
        )
        row = HistoryReductionWitness(
            index=len(history_rows), predecessor_witness_index=witness.index,
            generation=witness.generation, family=witness.family,
            raw_pair_multiplicity=witness.raw_pair_multiplicity,
            descriptors=witness.descriptors,
            initial_germ_digest=witness.canonical_germ_digest,
            reduced_generation=reduced_generation,
            contracted_births=contracted, star_checks=checks,
            reduced_germ=germ, reduced_germ_digest=_digest(germ),
            strict_history_decrease=reduced_generation < witness.generation,
            digest="pending",
        )
        row = replace(row, digest=_digest(row._payload()))
        history_rows.append(row)
        history_hasher.update(json.dumps(
            row._payload(), sort_keys=True, default=list
        ).encode("utf-8"))
        if witness.generation in reduced_sets:
            reduced_sets[witness.generation].add(germ)

    resolved_templates = sum(row.closes for row in templates)
    resolved_raw = sum(row.raw_member_count for row in templates if row.closes)
    unresolved_raw = 146 - resolved_raw
    member_failed = sum(not row.closes for row in member_rows)
    tier_profile = Counter(row.tier for row in templates)
    depth_profile = Counter(row.minimal_depth_pair for row in templates)
    retained_depth_two = Counter(
        (row.retained_branch_counts[0][2], row.retained_branch_counts[1][2])
        for row in templates
    )
    explored_depth_two = sum(
        row.explored_branch_counts[0][2] + row.explored_branch_counts[1][2]
        for row in templates
    )
    kind_words = Counter(
        tuple(tuple(step[0] for step in branch) for branch in row.selected_steps)
        for row in templates if row.closes
    )
    template_identity = Counter(row.endpoint_map_identity for row in templates)
    template_dependency = Counter(len(row.source_birth_dependency) for row in templates)
    member_identity = Counter(row.endpoint_map_identity for row in member_rows)
    member_swaps = Counter(row.branch_swapped for row in member_rows)
    member_defects = Counter(row.total_defect for row in member_rows)
    contraction_profile = Counter(
        (row.generation, row.reduced_generation) for row in history_rows
    )
    reduced_generation_profile = Counter(
        row.reduced_generation for row in history_rows
    )
    depth_one_reduced = reduced_sets[1]
    depth_two_reduced = reduced_sets[2]
    new_depth_two = depth_two_reduced - depth_one_reduced
    hard_complete = resolved_templates == 52 and not member_failed
    history_natural = all(
        all(check[-1] for check in row.star_checks[:len(row.contracted_births)])
        for row in history_rows
    )
    history_saturation = not new_depth_two
    result = GradedHardOverlapHistoryCertificate(
        fixture_name=interface.parent.fixture.name,
        parent_work47_digest=parent.digest,
        hard_signature_count=52, hard_raw_pair_count=146,
        hard_generation_profile=tuple(sorted(Counter(
            row.generation for row in templates
        ).items())),
        hard_support_size_profile=tuple(sorted(Counter(
            row.active_support_size for row in templates
        ).items())),
        hard_active_birth_profile=tuple(sorted(Counter(
            row.active_birth_count for row in templates
        ).items())),
        hard_raw_multiplicity_profile=tuple(sorted(Counter(
            row.raw_member_count for row in templates
        ).items())),
        hard_move_kind_profile=((('2-2', '2-2'), 52),),
        templates=tuple(templates),
        resolved_template_count=resolved_templates,
        unresolved_template_count=52 - resolved_templates,
        resolved_raw_pair_count=resolved_raw,
        unresolved_raw_pair_count=unresolved_raw,
        tier_profile=tuple(sorted(tier_profile.items())),
        minimal_depth_profile=tuple(sorted(depth_profile.items(), key=repr)),
        retained_depth_two_endpoint_profile=tuple(sorted(
            retained_depth_two.items()
        )),
        explored_depth_two_path_count=explored_depth_two,
        residual_kind_word_profile=tuple(sorted(kind_words.items(), key=repr)),
        template_endpoint_identity_profile=tuple(sorted(template_identity.items())),
        template_source_birth_dependency_profile=tuple(sorted(
            template_dependency.items()
        )),
        member_replays=tuple(member_rows),
        member_replay_count=len(member_rows),
        member_closed_count=len(member_rows) - member_failed,
        member_failed_count=member_failed,
        member_endpoint_identity_profile=tuple(sorted(member_identity.items())),
        member_branch_swap_profile=tuple(sorted(member_swaps.items())),
        member_defect_profile=tuple(sorted(member_defects.items())),
        history_witnesses=tuple(history_rows),
        history_witness_count=len(history_rows),
        history_contraction_profile=tuple(sorted(contraction_profile.items())),
        history_reduced_generation_profile=tuple(sorted(
            reduced_generation_profile.items()
        )),
        depth_one_original_law_type_count=parent.depth_one_law_type_count,
        depth_two_original_law_type_count=parent.depth_two_law_type_count,
        depth_one_reduced_law_type_count=len(depth_one_reduced),
        depth_two_reduced_law_type_count=len(depth_two_reduced),
        depth_one_two_reduced_intersection_count=len(
            depth_one_reduced & depth_two_reduced
        ),
        new_depth_two_reduced_law_type_count=len(new_depth_two),
        history_reduced_saturation=history_saturation,
        hard_overlap_completion=hard_complete,
        complete_bounded_pair_resolution=(
            hard_complete and parent.resolved_raw_pair_count + 146 == 182_604
        ),
        conservative_history_contraction_natural=history_natural,
        exterior_context_resolution_factorization=(
            hard_complete and history_saturation and history_natural
        ),
        lexicographic_history_measure_decreases=(
            hard_complete and history_saturation and history_natural
            and all(row.strict_history_decrease or row.generation == 0
                    for row in history_rows)
        ),
        finite_descendant_critical_taxonomy_exhausted=False,
        finite_descendant_reduction=False, global_theorem=False,
        search_stream_digest=search_hasher.hexdigest(),
        member_stream_digest=member_hasher.hexdigest(),
        history_stream_digest=history_hasher.hexdigest(),
        digest="pending",
    )
    result = replace(result, digest=_digest(result._payload()))
    if not result.verifies():
        raise GradedHardOverlapHistoryError(
            "the hard-overlap/history certificate failed replay"
        )
    return result


@lru_cache(maxsize=1)
def certify_graded_hard_overlap_history():
    return _build_certificate()


def graded_hard_overlap_history_table():
    certificate = certify_graded_hard_overlap_history()
    return {
        "fixture": certificate.fixture_name,
        "hard_signatures": certificate.hard_signature_count,
        "hard_raw_pairs": certificate.hard_raw_pair_count,
        "resolved_signatures": certificate.resolved_template_count,
        "resolved_raw_pairs": certificate.resolved_raw_pair_count,
        "history_reduced_types": (
            certificate.depth_one_reduced_law_type_count,
            certificate.depth_two_reduced_law_type_count,
        ),
        "new_depth_two_reduced_types": (
            certificate.new_depth_two_reduced_law_type_count
        ),
        "history_reduced_saturation": certificate.history_reduced_saturation,
        "finite_descendant_reduction": certificate.finite_descendant_reduction,
        "global_theorem": certificate.global_theorem,
        "digest": certificate.digest,
    }


def verifies_graded_hard_overlap_history_table(table=None):
    try:
        expected = graded_hard_overlap_history_table()
        return expected == (expected if table is None else table)
    except (GradedHardOverlapHistoryError, TypeError, ValueError):
        return False
