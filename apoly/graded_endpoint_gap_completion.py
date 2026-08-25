"""Bounded endpoint-gap completion for relative stellar transport.

Work 2-49 found 436 relative transport frames whose two selected pair-cell
resolutions close separately but end at different exact sinks, together with
seven child moves not exposed by its selected side cells.  This module tests
the two immediate escape routes without weakening endpoint equality.

First, every selected slide miss is given a fresh local search.  The branch
through the newest stellar birth is forced to start with the missing child
move and may take one further residual step.  The other branch starts with
any kind-compatible legal parent move in the same exact support or closed
source one-ring and may take at most two residual steps.  Stellar generators
must also preserve their declared payload, as every productive Work-2-49
slide does.  The inverse of the newest birth is handled honestly as a unit
slide to the empty parent path.

Second, both exact sinks of every two-slide Work-2-49 frame are retained.
Guarded continuations of residual depth at most two are enumerated from both
sinks, first on the exact old support touched by the complete boundary and
then on its closed source one-ring.  A connector is accepted only after a
complete old-fixed oriented labelled endpoint map, equal final ``Phi_M`` and
equal total four-bit defect.  The Work-2-49 obstruction signatures are
retained as search buckets (sixteen occur in the productive open-frame
sector), while every concrete frame is freshly replayed.

The result is a finite named-torus/root--one-star--two-star audit.  A common
extension closes a 1-boundary gap; it does not by itself prove the resulting
critical 3-boundary coherent, contractible choice of cells, arbitrary-
descendant locality, or a global theorem.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from multiprocessing import get_context

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import graded_constructor_pair_registry as cp
from apoly import graded_long_resolutions as lr
from apoly import graded_overlap_diamonds as od
from apoly import graded_stellar_transport_coherence as st
from apoly import phi_m as pm

__all__ = [
    "GradedEndpointGapError",
    "AlternateSlideWitness",
    "EndpointConnectorWitness",
    "EndpointGapSchema",
    "GradedEndpointGapCertificate",
    "certify_graded_endpoint_gap_completion",
    "graded_endpoint_gap_completion_table",
    "verifies_graded_endpoint_gap_completion_table",
]


class GradedEndpointGapError(ValueError):
    """Fail-closed guard for the Work-2-50 bounded completion audit."""


WORK49_DIGEST = "a77c40421c6ed4c4dfe0374506beafabb4d429601847b2c2788842712ae25cd1"


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _xor4(*values):
    return od._xor4(*values)


def _old_support(carrier, base, descriptor):
    return set(od._candidate_support(carrier, descriptor)) & set(base.vertices)


def _path_old_support(base, path):
    current = base
    current_phi = od._payload(base)
    result = set()
    for descriptor in path:
        result.update(_old_support(current, base, descriptor))
        _move, current, current_phi = cp._apply(
            None, current, descriptor, current_phi
        )
    return result


def _one_ring(base, support):
    result = set(support)
    for face in base.face_tuple:
        if set(face) & set(support):
            result.update(face)
    return tuple(sorted(result))


def _support_tiers(base, support):
    exact = tuple(sorted(support))
    ring = _one_ring(base, support)
    rows = [("exact-support", exact)]
    if ring != exact:
        rows.append(("source-one-ring", ring))
    return tuple(rows)


def _path_key(row):
    return repr(row[0])


def _map_descriptor(descriptor, mapping):
    descriptor = tuple(descriptor)
    travel = lambda vertex: mapping.get(vertex, vertex)
    if descriptor[0] == "1-3":
        return (
            "1-3", tuple(sorted(travel(vertex)
                                for vertex in descriptor[1])),
            tuple(descriptor[2]),
        )
    if descriptor[0] == "2-2":
        return (
            "2-2", tuple(sorted(travel(vertex)
                                for vertex in descriptor[1]))
        )
    if descriptor[0] == "3-1":
        return "3-1", travel(descriptor[1])
    raise GradedEndpointGapError("another connector descriptor appeared")


def _transport_steps(base, left, right, left_phi, right_phi, steps):
    """Transport a continuation across an old-fixed endpoint isomorphism."""
    mapped_steps = []
    for descriptor in steps:
        endpoint_map = od._endpoint_map(left, right, base.vertices)
        mapping = dict(zip(left.vertices, endpoint_map))
        mapped = _map_descriptor(descriptor, mapping)
        _left_move, left, left_phi = cp._apply(
            None, left, descriptor, left_phi
        )
        _right_move, right, right_phi = cp._apply(
            None, right, mapped, right_phi
        )
        # Fail immediately if deterministic births or removals cease to
        # transport after this step.
        od._endpoint_map(left, right, base.vertices)
        mapped_steps.append(mapped)
    return tuple(mapped_steps)


def _continuation_levels(base, carrier, before_phi, before_total,
                         allowed_old, depth_bound):
    """Exact-endpoint BFS from an already resolved sink."""
    provenance_cache = {}
    base_structural = cr.carrier_key(base)
    initial_key = lr._provenance_key(carrier, base, provenance_cache)
    first = (
        (), carrier, tuple(before_phi), tuple(before_total),
        (initial_key,), (), (),
    )
    levels = [[first]]
    explored = [1]
    for _depth in range(1, depth_bound + 1):
        next_level = {}
        generated = 0
        for (steps, current, current_phi, current_total, nodes,
             defects, move_digests) in levels[-1]:
            for descriptor in lr._residual_descriptors(
                    current, base, allowed_old):
                try:
                    move, after, after_phi = cp._apply(
                        None, current, descriptor, current_phi
                    )
                except (od.GradedOverlapError, pm.PhiMError):
                    continue
                structural = cr.carrier_key(after)
                endpoint = lr._provenance_key(after, base, provenance_cache)
                if (structural == base_structural
                        or (len(nodes) >= 2 and endpoint == nodes[-2])):
                    continue
                generated += 1
                total = _xor4(current_total, tuple(move.defect))
                candidate = (
                    steps + (tuple(descriptor),), after, after_phi, total,
                    nodes + (endpoint,), defects + (tuple(move.defect),),
                    move_digests + (move.digest,),
                )
                exact_key = (endpoint, structural, tuple(after_phi), total)
                old = next_level.get(exact_key)
                if old is None or _path_key(candidate) < _path_key(old):
                    next_level[exact_key] = candidate
        levels.append(list(next_level.values()))
        explored.append(generated)
    return tuple(tuple(level) for level in levels), tuple(explored)


def _first_continuation_meeting(base, left_levels, right_levels):
    tables = []
    for levels in (left_levels, right_levels):
        depth_tables = []
        for level in levels:
            table = defaultdict(list)
            for row in level:
                table[row[4][-1]].append(row)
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
                            depth_left, depth_right, repr(endpoint),
                            path_left, path_right,
                        ))
    exact_compared = 0
    for selected in sorted(
            candidates,
            key=lambda row: row[:5] + (
                _path_key(row[5]), _path_key(row[6]))):
        (_total, _maximum, depth_left, depth_right, _endpoint,
         left, right) = selected
        exact_compared += 1
        endpoint_map = st._endpoint_match(
            base, left[1], left[2], left[3],
            right[1], right[2], right[3],
        )
        if endpoint_map is None:
            continue
        return {
            "depth_pair": (depth_left, depth_right),
            "steps": (left[0], right[0]),
            "endpoint_map": tuple(endpoint_map),
            "endpoint_identity": endpoint_map == left[1].vertices,
            "total_defect": left[3], "final_phi": left[2],
            "branch_defects": (left[5], right[5]),
            "move_digests": (left[6], right[6]),
            "candidate_count": len(candidates),
            "exact_compared": exact_compared,
        }
    return None


def _forced_child_levels(base, forward, child_descriptor, allowed_old,
                         tail_bound):
    """Continuation levels for ``forward ; child ; tail``."""
    _first, after_forward, phi_forward = cp._apply(None, base, forward)
    first, after_child, phi_child = cp._apply(
        None, after_forward, child_descriptor, phi_forward
    )
    total = _xor4(tuple(_first.defect), tuple(first.defect))
    levels, explored = _continuation_levels(
        base, after_child, phi_child, total, allowed_old, tail_bound
    )
    return levels, explored, (_first.digest, first.digest), (
        tuple(_first.defect), tuple(first.defect)
    )


def _parent_levels(base, descriptor, allowed_old, depth_bound):
    move, after, after_phi = cp._apply(None, base, descriptor)
    levels, explored = _continuation_levels(
        base, after, after_phi, tuple(move.defect),
        allowed_old, depth_bound,
    )
    return levels, explored, move.digest, tuple(move.defect)


def _alternate_slide_one(child_descriptor, tail_bound=1,
                         parent_depth_bound=2):
    interface = gr.graded_interface()
    sources = cp._sources(interface)
    parent, parent_menu = sources[1][:2]
    child = sources[2][0]
    forward = tuple(sources[2][3])
    inverse = tuple(cp._find_inverse(child, sources[2][1], parent))
    child_descriptor = tuple(child_descriptor)

    # The missing newest inverse is a genuine cancellation to the empty
    # parent word, not a slide to an invented parent generator.
    if child_descriptor == inverse:
        replay = st._replay_paths(parent, ((forward, inverse), ()))
        if not replay["closes"]:
            raise GradedEndpointGapError("the newest unit slide drifted")
        return {
            "child_descriptor": child_descriptor,
            "status": "unit-slide", "parent_descriptor": None,
            "stellar_tail": (), "parent_tail": (), "tier": "unit",
            "allowed_old": tuple(parent.vertices), "depth_pair": (1, 0),
            "candidate_parent_count": 0,
            "generated_profile": (("unit", (1, 1)),),
            "endpoint_map": replay["endpoint_map"],
            "endpoint_identity": replay["endpoint_identity"],
            "total_defect": replay["totals"][0],
            "final_phi": replay["phis"][0],
            "branch_defects": replay["defects"],
            "move_digests": replay["move_digests"], "closes": True,
        }

    initial_old = (
        _old_support(parent, parent, forward)
        | _old_support(child, parent, child_descriptor)
    )
    generated_profile = []
    for tier, allowed in _support_tiers(parent, initial_old):
        child_levels, child_explored, initial_digests, initial_defects = (
            _forced_child_levels(
                parent, forward, child_descriptor, allowed, tail_bound
            )
        )
        parent_descriptors = tuple(sorted((
            tuple(row[0]) for row in parent_menu
            if tuple(row[0]) != forward
            and tuple(row[0])[0] == child_descriptor[0]
            and (child_descriptor[0] != "1-3"
                 or tuple(row[0])[2] == child_descriptor[2])
            and _old_support(parent, parent, tuple(row[0])) <= set(allowed)
        ), key=repr))
        best = None
        for current_parent_bound in range(parent_depth_bound + 1):
            tier_generated = sum(child_explored)
            for parent_descriptor in parent_descriptors:
                (parent_levels, parent_explored, parent_digest,
                 parent_defect) = _parent_levels(
                    parent, parent_descriptor, allowed,
                    current_parent_bound,
                )
                tier_generated += sum(parent_explored)
                meeting = _first_continuation_meeting(
                    parent, child_levels, parent_levels
                )
                if meeting is None:
                    continue
                score = (
                    sum(meeting["depth_pair"]),
                    max(meeting["depth_pair"]), repr(parent_descriptor),
                    repr(meeting["steps"]),
                )
                if best is None or score < best[0]:
                    best = (
                        score, parent_descriptor, parent_digest,
                        parent_defect, meeting,
                    )
            generated_profile.append((
                tier, current_parent_bound, len(parent_descriptors),
                tuple(child_explored), tier_generated,
            ))
            if best is not None:
                break
        if best is None:
            continue
        _score, parent_descriptor, parent_digest, parent_defect, meeting = best
        stellar_tail, parent_tail = meeting["steps"]
        return {
            "child_descriptor": child_descriptor,
            "status": "alternate-slide",
            "parent_descriptor": parent_descriptor,
            "stellar_tail": stellar_tail, "parent_tail": parent_tail,
            "tier": tier, "allowed_old": allowed,
            "depth_pair": (1 + len(stellar_tail), len(parent_tail)),
            "candidate_parent_count": len(parent_descriptors),
            "generated_profile": tuple(generated_profile),
            "endpoint_map": meeting["endpoint_map"],
            "endpoint_identity": meeting["endpoint_identity"],
            "total_defect": meeting["total_defect"],
            "final_phi": meeting["final_phi"],
            "branch_defects": (
                initial_defects + meeting["branch_defects"][0],
                (parent_defect,) + meeting["branch_defects"][1],
            ),
            "move_digests": (
                initial_digests + meeting["move_digests"][0],
                (parent_digest,) + meeting["move_digests"][1],
            ), "closes": True,
        }
    return {
        "child_descriptor": child_descriptor,
        "status": "bounded-miss", "parent_descriptor": None,
        "stellar_tail": (), "parent_tail": (), "tier": "bounded-miss",
        "allowed_old": (), "depth_pair": (-1, -1),
        "candidate_parent_count": 0,
        "generated_profile": tuple(generated_profile),
        "endpoint_map": (), "endpoint_identity": False,
        "total_defect": (0, 0, 0, 0), "final_phi": (0, 0, 0, 0),
        "branch_defects": ((), ()), "move_digests": ((), ()),
        "closes": False,
    }


def _worker_alternate(task):
    index, descriptor, tail_bound, parent_depth_bound = task
    return index, _alternate_slide_one(
        descriptor, tail_bound, parent_depth_bound
    )


def _frame_paths(transport, forward):
    child_paths = tuple(
        (forward, tuple(initial)) + tuple(branch)
        for initial, branch in zip(
            transport.child_descriptors, transport.child_resolution_steps
        )
    )
    parent_paths = tuple(
        (tuple(initial),) + tuple(branch)
        for initial, branch in zip(
            transport.parent_descriptors, transport.parent_resolution_steps
        )
    )
    return child_paths, parent_paths


def _connector_one(task):
    index, history_index, schema_key, child_paths, parent_paths, depth_bound = task
    interface = gr.graded_interface()
    source = cp._sources(interface)[1][0]
    child_replay = st._replay_paths(source, child_paths)
    parent_replay = st._replay_paths(source, parent_paths)
    if not child_replay["closes"] or not parent_replay["closes"]:
        raise GradedEndpointGapError("an input pair resolution drifted")
    child_final = child_replay["finals"][0]
    parent_final = parent_replay["finals"][0]
    selected_carrier_equal = False
    if (lr._provenance_key(child_final, source)
            == lr._provenance_key(parent_final, source)):
        try:
            od._endpoint_map(child_final, parent_final, source.vertices)
            selected_carrier_equal = True
        except od.GradedOverlapError:
            pass
    support = set()
    for path in child_paths + parent_paths:
        support.update(_path_old_support(source, path))
    generated_profile = []
    family = schema_key[0]
    cube = st._pairwise_disjoint(
        source, (tuple(cp._sources(interface)[2][3]),)
        + tuple(path[0] for path in parent_paths)
    )
    if cube:
        critical_shape = "six-square-cube-boundary"
    else:
        critical_shape = {
            "disjoint-square": "square-stellar-prism-boundary",
            "inverse-unit": "inverse-unit-stellar-prism-boundary",
            "mixed-pentagon": "mixed-stellar-prism-boundary",
            "overlap-diamond-long": "long-stellar-prism-boundary",
            "same-face-birth": "same-face-stellar-prism-boundary",
        }[family]
    for tier, allowed in _support_tiers(source, support):
        meeting = None
        for current_bound in range(depth_bound + 1):
            child_levels, child_explored = _continuation_levels(
                source, child_final, child_replay["phis"][0],
                child_replay["totals"][0], allowed, current_bound,
            )
            parent_levels, parent_explored = _continuation_levels(
                source, parent_final, parent_replay["phis"][0],
                parent_replay["totals"][0], allowed, current_bound,
            )
            meeting = _first_continuation_meeting(
                source, child_levels, parent_levels
            )
            generated_profile.append((
                tier, current_bound, tuple(child_explored),
                tuple(parent_explored),
                0 if meeting is None else meeting["candidate_count"],
                0 if meeting is None else meeting["exact_compared"],
            ))
            if meeting is not None:
                break
        if meeting is None:
            continue
        # Replay complete extended paths rather than trusting the BFS row.
        child_mapped = _transport_steps(
            source, child_replay["finals"][0], child_replay["finals"][1],
            child_replay["phis"][0], child_replay["phis"][1],
            meeting["steps"][0],
        )
        parent_mapped = _transport_steps(
            source, parent_replay["finals"][0], parent_replay["finals"][1],
            parent_replay["phis"][0], parent_replay["phis"][1],
            meeting["steps"][1],
        )
        extended_child = (
            child_paths[0] + tuple(meeting["steps"][0]),
            child_paths[1] + child_mapped,
        )
        extended_parent = (
            parent_paths[0] + tuple(meeting["steps"][1]),
            parent_paths[1] + parent_mapped,
        )
        child_extended_replay = st._replay_paths(source, extended_child)
        parent_extended_replay = st._replay_paths(source, extended_parent)
        if (not child_extended_replay["closes"]
                or not parent_extended_replay["closes"]):
            raise GradedEndpointGapError(
                "a connector did not whisker both pair branches"
            )
        endpoint_map = st._endpoint_match(
            source, child_extended_replay["finals"][0],
            child_extended_replay["phis"][0],
            child_extended_replay["totals"][0],
            parent_extended_replay["finals"][0],
            parent_extended_replay["phis"][0],
            parent_extended_replay["totals"][0],
        )
        if endpoint_map is None:
            raise GradedEndpointGapError("a selected connector failed replay")
        return {
            "index": index, "history_witness_index": history_index,
            "schema_key": schema_key,
            "selected_carrier_equal": selected_carrier_equal,
            "selected_phi_equal": (
                child_replay["phis"][0] == parent_replay["phis"][0]
            ),
            "selected_defect_equal": (
                child_replay["totals"][0] == parent_replay["totals"][0]
            ),
            "tier": tier, "allowed_old": allowed,
            "depth_pair": meeting["depth_pair"],
            "connector_steps": meeting["steps"],
            "generated_profile": tuple(generated_profile),
            "endpoint_map": tuple(endpoint_map),
            "endpoint_identity": (
                endpoint_map == child_extended_replay["finals"][0].vertices
            ),
            "total_defect": child_extended_replay["totals"][0],
            "final_phi": child_extended_replay["phis"][0],
            "branch_defects": meeting["branch_defects"],
            "move_digests": meeting["move_digests"],
            "closes": True, "critical_shape": critical_shape,
            "coherent_cube": cube and st._cube_replay(
                source, (tuple(cp._sources(interface)[2][3]),)
                + tuple(path[0] for path in parent_paths)
            ),
        }
    return {
        "index": index, "history_witness_index": history_index,
        "schema_key": schema_key,
        "selected_carrier_equal": selected_carrier_equal,
        "selected_phi_equal": child_replay["phis"][0] == parent_replay["phis"][0],
        "selected_defect_equal": (
            child_replay["totals"][0] == parent_replay["totals"][0]
        ),
        "tier": "bounded-miss", "allowed_old": (),
        "depth_pair": (-1, -1), "connector_steps": ((), ()),
        "generated_profile": tuple(generated_profile),
        "endpoint_map": (), "endpoint_identity": False,
        "total_defect": (0, 0, 0, 0), "final_phi": (0, 0, 0, 0),
        "branch_defects": ((), ()), "move_digests": ((), ()),
        "closes": False, "critical_shape": "bounded-connector-miss",
        "coherent_cube": False,
    }


@dataclass(frozen=True)
class AlternateSlideWitness:
    index: int
    child_descriptor: tuple
    status: str
    parent_descriptor: tuple | None
    stellar_tail: tuple
    parent_tail: tuple
    tier: str
    allowed_old: tuple[int, ...]
    depth_pair: tuple[int, int]
    candidate_parent_count: int
    generated_profile: tuple
    endpoint_map: tuple[int, ...]
    endpoint_map_identity: bool
    total_defect: tuple[int, int, int, int]
    final_phi: tuple[int, int, int, int]
    branch_defects: tuple
    branch_move_digests: tuple
    closes: bool
    digest: str

    def _payload(self):
        return (
            self.index, self.child_descriptor, self.status,
            self.parent_descriptor, self.stellar_tail, self.parent_tail,
            self.tier, self.allowed_old, self.depth_pair,
            self.candidate_parent_count, self.generated_profile,
            self.endpoint_map, self.endpoint_map_identity,
            self.total_defect, self.final_phi, self.branch_defects,
            self.branch_move_digests, self.closes,
        )


@dataclass(frozen=True)
class EndpointConnectorWitness:
    index: int
    history_witness_index: int
    schema_key: tuple
    selected_carrier_equal: bool
    selected_phi_equal: bool
    selected_defect_equal: bool
    tier: str
    allowed_old: tuple[int, ...]
    depth_pair: tuple[int, int]
    connector_steps: tuple
    generated_profile: tuple
    endpoint_map: tuple[int, ...]
    endpoint_map_identity: bool
    total_defect: tuple[int, int, int, int]
    final_phi: tuple[int, int, int, int]
    branch_defects: tuple
    branch_move_digests: tuple
    closes: bool
    critical_shape: str
    coherent_cube: bool
    graph_edge_retained: bool
    digest: str

    def _payload(self):
        return (
            self.index, self.history_witness_index, self.schema_key,
            self.selected_carrier_equal, self.selected_phi_equal,
            self.selected_defect_equal, self.tier, self.allowed_old,
            self.depth_pair, self.connector_steps, self.generated_profile,
            self.endpoint_map, self.endpoint_map_identity,
            self.total_defect, self.final_phi, self.branch_defects,
            self.branch_move_digests, self.closes,
            self.critical_shape, self.coherent_cube,
            self.graph_edge_retained,
        )


@dataclass(frozen=True)
class EndpointGapSchema:
    index: int
    key: tuple
    multiplicity: int
    witness_indices: tuple[int, ...]
    connector_closed_count: int
    tier_profile: tuple
    depth_profile: tuple
    uniform_verdict: bool
    digest: str

    def _payload(self):
        return (
            self.index, self.key, self.multiplicity,
            self.witness_indices, self.connector_closed_count,
            self.tier_profile, self.depth_profile, self.uniform_verdict,
        )


@dataclass(frozen=True)
class GradedEndpointGapCertificate:
    fixture_name: str
    parent_work49_digest: str
    slide_miss_input_count: int
    alternate_slides: tuple[AlternateSlideWitness, ...]
    alternate_slide_count: int
    unit_slide_count: int
    bounded_slide_miss_count: int
    alternate_slide_tier_profile: tuple
    alternate_slide_depth_profile: tuple
    open_frame_input_count: int
    connectors: tuple[EndpointConnectorWitness, ...]
    selected_carrier_equal_count: int
    selected_phi_equal_count: int
    selected_defect_equal_count: int
    connector_closed_count: int
    connector_miss_count: int
    connector_tier_profile: tuple
    connector_depth_profile: tuple
    critical_shape_profile: tuple
    coherent_cube_count: int
    schemas: tuple[EndpointGapSchema, ...]
    schema_count: int
    uniform_schema_count: int
    new_three_cell_schema_count: int
    overlapping_transport_edge_count: int
    graph_component_count: int
    depth_two_vertices_reaching_lower_generation: int
    depth_two_vertices_not_reaching_lower_generation: int
    move_slide_saturation: bool
    selected_endpoint_gap_saturation: bool
    all_593_survivors_reduced: bool
    critical_boundaries_closed: bool
    critical_triple_coherence: bool
    compatible_choice_lemma: bool
    arbitrary_descendant_locality: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    alternate_slide_stream_digest: str
    connector_stream_digest: str
    schema_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.fixture_name, self.parent_work49_digest,
            self.slide_miss_input_count,
            tuple(row.digest for row in self.alternate_slides),
            self.alternate_slide_count, self.unit_slide_count,
            self.bounded_slide_miss_count,
            self.alternate_slide_tier_profile,
            self.alternate_slide_depth_profile,
            self.open_frame_input_count,
            tuple(row.digest for row in self.connectors),
            self.selected_carrier_equal_count,
            self.selected_phi_equal_count,
            self.selected_defect_equal_count,
            self.connector_closed_count, self.connector_miss_count,
            self.connector_tier_profile, self.connector_depth_profile,
            self.critical_shape_profile, self.coherent_cube_count,
            tuple(row.digest for row in self.schemas), self.schema_count,
            self.uniform_schema_count, self.new_three_cell_schema_count,
            self.overlapping_transport_edge_count, self.graph_component_count,
            self.depth_two_vertices_reaching_lower_generation,
            self.depth_two_vertices_not_reaching_lower_generation,
            self.move_slide_saturation,
            self.selected_endpoint_gap_saturation,
            self.all_593_survivors_reduced,
            self.critical_boundaries_closed,
            self.critical_triple_coherence, self.compatible_choice_lemma,
            self.arbitrary_descendant_locality,
            self.finite_descendant_reduction, self.global_theorem,
            self.alternate_slide_stream_digest,
            self.connector_stream_digest, self.schema_stream_digest,
        )

    def verifies(self):
        try:
            return (
                self.digest == _digest(self._payload())
                and self.parent_work49_digest == WORK49_DIGEST
                and self.slide_miss_input_count == len(self.alternate_slides)
                and self.open_frame_input_count == len(self.connectors)
                and self.alternate_slide_count + self.unit_slide_count
                + self.bounded_slide_miss_count == self.slide_miss_input_count
                and self.connector_closed_count + self.connector_miss_count
                == self.open_frame_input_count
                and all(row.digest == _digest(row._payload())
                        for row in self.alternate_slides)
                and all(row.digest == _digest(row._payload())
                        for row in self.connectors)
                and all(row.digest == _digest(row._payload())
                        for row in self.schemas)
                and not self.critical_triple_coherence
                and not self.arbitrary_descendant_locality
                and not self.finite_descendant_reduction
                and not self.global_theorem
            )
        except (TypeError, ValueError):
            return False


def _components(size, edges):
    parent = list(range(size))

    def find(item):
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[max(left, right)] = min(left, right)

    for left, right in edges:
        union(left, right)
    return tuple(find(index) for index in range(size))


def _build_certificate(progress=None, worker_count=8, parent_certificate=None,
                       connector_depth_bound=2, slide_tail_bound=1,
                       slide_parent_depth_bound=2,
                       alternate_raw_results=None,
                       connector_raw_results=None):
    parent = parent_certificate
    if parent is None:
        parent = st._build_certificate(
            progress=(None if progress is None else
                      lambda value: progress("Work49 " + value)),
            worker_count=worker_count,
        )
    if parent.digest != WORK49_DIGEST or not parent.verifies():
        raise GradedEndpointGapError("the Work-2-49 parent drifted")

    missing = tuple(row for row in parent.slides if not row.productive)
    alternate_tasks = tuple(
        (index, row.child_descriptor, slide_tail_bound,
         slide_parent_depth_bound)
        for index, row in enumerate(missing)
    )
    if alternate_raw_results is not None:
        alternate_raw = dict(alternate_raw_results)
    elif worker_count > 1:
        with ProcessPoolExecutor(
                max_workers=min(worker_count, len(alternate_tasks)),
                mp_context=get_context("fork")) as pool:
            alternate_raw = dict(pool.map(_worker_alternate, alternate_tasks))
    else:
        alternate_raw = dict(_worker_alternate(task)
                             for task in alternate_tasks)
    if set(alternate_raw) != set(range(len(alternate_tasks))):
        raise GradedEndpointGapError("the alternate-slide stream is incomplete")
    alternate_slides = []
    slide_hasher = sha256()
    for index in range(len(alternate_tasks)):
        raw = alternate_raw[index]
        row = AlternateSlideWitness(
            index=index, child_descriptor=raw["child_descriptor"],
            status=raw["status"],
            parent_descriptor=raw["parent_descriptor"],
            stellar_tail=raw["stellar_tail"],
            parent_tail=raw["parent_tail"], tier=raw["tier"],
            allowed_old=raw["allowed_old"], depth_pair=raw["depth_pair"],
            candidate_parent_count=raw["candidate_parent_count"],
            generated_profile=raw["generated_profile"],
            endpoint_map=raw["endpoint_map"],
            endpoint_map_identity=raw["endpoint_identity"],
            total_defect=raw["total_defect"], final_phi=raw["final_phi"],
            branch_defects=raw["branch_defects"],
            branch_move_digests=raw["move_digests"],
            closes=raw["closes"], digest="pending",
        )
        row = replace(row, digest=_digest(row._payload()))
        alternate_slides.append(row)
        slide_hasher.update(json.dumps(
            row._payload(), sort_keys=True, default=list
        ).encode("utf-8"))
        if progress is not None:
            progress(
                f"alternate slide {index + 1}/{len(alternate_tasks)} "
                f"{row.status} {row.tier} {row.depth_pair}"
            )

    interface = gr.graded_interface()
    sources = cp._sources(interface)
    forward = tuple(sources[2][3])
    open_frames = tuple(
        row for row in parent.transports
        if row.side_status == "productive" and not row.frame_closes
    )
    connector_tasks = []
    for index, transport in enumerate(open_frames):
        child_paths, parent_paths = _frame_paths(transport, forward)
        connector_tasks.append((
            index, transport.history_witness_index,
            transport.critical_schema_key,
            child_paths, parent_paths, connector_depth_bound,
        ))
    if connector_raw_results is not None:
        connector_raw = dict(connector_raw_results)
    elif worker_count > 1:
        with ProcessPoolExecutor(
                max_workers=worker_count,
                mp_context=get_context("fork")) as pool:
            connector_raw = dict(
                (row["index"], row) for row in pool.map(
                    _connector_one, connector_tasks, chunksize=1
                )
            )
    else:
        connector_raw = {
            task[0]: _connector_one(task) for task in connector_tasks
        }
    if set(connector_raw) != set(range(len(connector_tasks))):
        raise GradedEndpointGapError("the connector stream is incomplete")
    connectors = []
    connector_hasher = sha256()
    for index in range(len(connector_tasks)):
        raw = connector_raw[index]
        row = EndpointConnectorWitness(
            index=index,
            history_witness_index=raw["history_witness_index"],
            schema_key=raw["schema_key"],
            selected_carrier_equal=raw["selected_carrier_equal"],
            selected_phi_equal=raw["selected_phi_equal"],
            selected_defect_equal=raw["selected_defect_equal"],
            tier=raw["tier"], allowed_old=raw["allowed_old"],
            depth_pair=raw["depth_pair"],
            connector_steps=raw["connector_steps"],
            generated_profile=raw["generated_profile"],
            endpoint_map=raw["endpoint_map"],
            endpoint_map_identity=raw["endpoint_identity"],
            total_defect=raw["total_defect"], final_phi=raw["final_phi"],
            branch_defects=raw["branch_defects"],
            branch_move_digests=raw["move_digests"],
            closes=raw["closes"], critical_shape=raw["critical_shape"],
            coherent_cube=raw["coherent_cube"],
            graph_edge_retained=raw["closes"],
            digest="pending",
        )
        row = replace(row, digest=_digest(row._payload()))
        connectors.append(row)
        connector_hasher.update(json.dumps(
            row._payload(), sort_keys=True, default=list
        ).encode("utf-8"))
        if progress is not None and ((index + 1) % 10 == 0
                                     or index + 1 == len(connector_tasks)):
            progress(
                f"connector {index + 1}/{len(connector_tasks)} "
                f"closed={sum(item.closes for item in connectors)}"
            )

    schema_members = defaultdict(list)
    for row in connectors:
        schema_members[row.schema_key].append(row)
    schemas = []
    schema_hasher = sha256()
    for index, key in enumerate(sorted(schema_members, key=repr)):
        members = tuple(schema_members[key])
        verdicts = {row.closes for row in members}
        row = EndpointGapSchema(
            index=index, key=key, multiplicity=len(members),
            witness_indices=tuple(item.index for item in members),
            connector_closed_count=sum(item.closes for item in members),
            tier_profile=tuple(sorted(Counter(
                item.tier for item in members
            ).items())),
            depth_profile=tuple(sorted(Counter(
                item.depth_pair for item in members
            ).items())),
            uniform_verdict=len(verdicts) == 1, digest="pending",
        )
        row = replace(row, digest=_digest(row._payload()))
        schemas.append(row)
        schema_hasher.update(json.dumps(
            row._payload(), sort_keys=True, default=list
        ).encode("utf-8"))

    # Every retained connector is a direct edge from one of the 593 distinct
    # Work-2-49 survivors to its generation-one parent witness.  Those rows
    # have no old disjoint edge by construction, so each newly closed frame
    # increases the old reach count by exactly one.  Side-slide recovery alone
    # is not a law edge.
    reaching = (
        parent.depth_two_vertices_reaching_lower_generation
        + sum(row.graph_edge_retained for row in connectors)
    )
    depth_two_count = (
        parent.depth_two_vertices_reaching_lower_generation
        + parent.depth_two_vertices_not_reaching_lower_generation
    )

    alternate_count = sum(
        row.status == "alternate-slide" for row in alternate_slides
    )
    unit_count = sum(row.status == "unit-slide" for row in alternate_slides)
    connector_count = sum(row.closes for row in connectors)
    move_slide_saturation = (
        parent.slide_closed_count + alternate_count + unit_count
        == parent.child_descriptor_count
    )
    all_reduced = reaching == depth_two_count
    result = GradedEndpointGapCertificate(
        fixture_name=parent.fixture_name, parent_work49_digest=parent.digest,
        slide_miss_input_count=len(missing),
        alternate_slides=tuple(alternate_slides),
        alternate_slide_count=alternate_count, unit_slide_count=unit_count,
        bounded_slide_miss_count=sum(
            row.status == "bounded-miss" for row in alternate_slides
        ),
        alternate_slide_tier_profile=tuple(sorted(Counter(
            row.tier for row in alternate_slides
        ).items())),
        alternate_slide_depth_profile=tuple(sorted(Counter(
            row.depth_pair for row in alternate_slides
        ).items())),
        open_frame_input_count=len(open_frames), connectors=tuple(connectors),
        selected_carrier_equal_count=sum(
            row.selected_carrier_equal for row in connectors
        ),
        selected_phi_equal_count=sum(
            row.selected_phi_equal for row in connectors
        ),
        selected_defect_equal_count=sum(
            row.selected_defect_equal for row in connectors
        ),
        connector_closed_count=connector_count,
        connector_miss_count=len(connectors) - connector_count,
        connector_tier_profile=tuple(sorted(Counter(
            row.tier for row in connectors
        ).items())),
        connector_depth_profile=tuple(sorted(Counter(
            row.depth_pair for row in connectors
        ).items())),
        critical_shape_profile=tuple(sorted(Counter(
            row.critical_shape for row in connectors
        ).items())),
        coherent_cube_count=sum(row.coherent_cube for row in connectors),
        schemas=tuple(schemas), schema_count=len(schemas),
        uniform_schema_count=sum(row.uniform_verdict for row in schemas),
        new_three_cell_schema_count=sum(
            not all(connectors[index].coherent_cube
                    for index in schema.witness_indices)
            for schema in schemas
        ),
        overlapping_transport_edge_count=connector_count,
        graph_component_count=parent.graph_component_count - connector_count,
        depth_two_vertices_reaching_lower_generation=reaching,
        depth_two_vertices_not_reaching_lower_generation=(
            depth_two_count - reaching
        ),
        move_slide_saturation=move_slide_saturation,
        selected_endpoint_gap_saturation=connector_count == len(connectors),
        all_593_survivors_reduced=all_reduced,
        critical_boundaries_closed=connector_count == len(connectors),
        critical_triple_coherence=False,
        compatible_choice_lemma=False,
        arbitrary_descendant_locality=False,
        finite_descendant_reduction=False, global_theorem=False,
        alternate_slide_stream_digest=slide_hasher.hexdigest(),
        connector_stream_digest=connector_hasher.hexdigest(),
        schema_stream_digest=schema_hasher.hexdigest(), digest="pending",
    )
    result = replace(result, digest=_digest(result._payload()))
    if not result.verifies():
        raise GradedEndpointGapError(
            "the endpoint-gap certificate failed verification"
        )
    return result


@lru_cache(maxsize=1)
def certify_graded_endpoint_gap_completion():
    return _build_certificate()


def graded_endpoint_gap_completion_table():
    certificate = certify_graded_endpoint_gap_completion()
    return {
        "fixture": certificate.fixture_name,
        "alternate_slides": certificate.alternate_slide_count,
        "unit_slides": certificate.unit_slide_count,
        "closed_connectors": certificate.connector_closed_count,
        "depth_two_reaching_lower": (
            certificate.depth_two_vertices_reaching_lower_generation
        ),
        "all_survivors_reduced": certificate.all_593_survivors_reduced,
        "critical_triple_coherence": certificate.critical_triple_coherence,
        "global_theorem": certificate.global_theorem,
        "digest": certificate.digest,
    }


def verifies_graded_endpoint_gap_completion_table(table=None):
    try:
        expected = graded_endpoint_gap_completion_table()
        return expected == (expected if table is None else table)
    except (GradedEndpointGapError, TypeError, ValueError):
        return False
