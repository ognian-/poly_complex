"""Relative stellar transport and critical-triple audit.

Work 2-48 closes every declared pair on the root/one-star/two-star chain,
but 593 generation-two law germs survive literal disjoint history erasure.
This module asks the next, genuinely relative question.  For a child move
``a`` after the newest stellar birth ``s``, it searches for a parent move
``a0`` and a residual word ``u`` such that the guarded paths

``s ; a`` and ``a0 ; u``

have the same complete oriented labelled endpoint, final ``Phi_M`` value and
four-bit defect.  The child branch is fixed; only the parent branch is
searched, to residual depth at most two, first on exact support and then on
its closed one-ring.  The tautological choice ``a0 = s`` is excluded.

Two successful move slides produce a candidate transport of a child pair
cell to a parent pair cell.  An edge is retained only when the selected child
and parent resolutions, replayed from the common parent, also have the same
exact sink and total defect.  Pairwise-disjoint triples receive a literal
six-square cube replay.  Other closed four-face frames are recorded as new
stellar-prism candidates, never silently promoted to coherent 3-cells.

The graph also includes Work 2-48's conservative disjoint history erasures.
Everything remains a finite audit on the named torus and its one canonical
two-step stellar history; no arbitrary-descendant pseudonaturality or global
coherence theorem is inferred.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import permutations
from multiprocessing import get_context

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import graded_constructor_pair_registry as cp
from apoly import graded_hard_overlap_history as hh
from apoly import graded_long_resolutions as lr
from apoly import graded_overlap_diamonds as od
from apoly import graded_residual_orbit_completion as ro
from apoly import graded_survivor_completion as sc
from apoly import phi_m as pm

__all__ = [
    "GradedStellarTransportError",
    "StellarMoveSlide",
    "RelativeTransportWitness",
    "CriticalTripleSchema",
    "GradedStellarTransportCertificate",
    "certify_graded_stellar_transport_coherence",
    "graded_stellar_transport_coherence_table",
    "verifies_graded_stellar_transport_coherence_table",
]


class GradedStellarTransportError(ValueError):
    """Fail-closed guard for the Work-2-49 finite transport audit."""


WORK48_DIGEST = "f5414dc2a53c4972c0ab276ec21aff2d5f5ff0c7d77085b614e21d0838171cdd"


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _xor4(*values):
    return od._xor4(*values)


def _support(source, descriptor):
    return set(od._candidate_support(source, descriptor))


def _one_ring(source, support):
    result = set(support)
    for face in source.face_tuple:
        if set(face) & set(support):
            result.update(face)
    return tuple(sorted(result))


def _endpoint_match(base, left, left_phi, left_defect,
                    right, right_phi, right_defect):
    if left_phi != right_phi or tuple(left_defect) != tuple(right_defect):
        return None
    if lr._provenance_key(left, base) != lr._provenance_key(right, base):
        return None
    try:
        mapping = od._endpoint_map(left, right, base.vertices)
    except od.GradedOverlapError:
        return None
    return mapping


def _replay_paths(source, paths):
    """Replay complete descriptor paths from one source, allowing unit loops."""
    finals = []
    phis = []
    defects = []
    digests = []
    node_digests = []
    for path in paths:
        current = source
        current_phi = od._payload(source)
        branch_defects = []
        branch_digests = []
        branch_nodes = [_digest(cr.carrier_key(source))]
        for descriptor in path:
            move, current, current_phi = cp._apply(
                None, current, descriptor, current_phi
            )
            branch_defects.append(tuple(move.defect))
            branch_digests.append(move.digest)
            branch_nodes.append(_digest(cr.carrier_key(current)))
        finals.append(current)
        phis.append(current_phi)
        defects.append(tuple(branch_defects))
        digests.append(tuple(branch_digests))
        node_digests.append(tuple(branch_nodes))
    endpoint_map = od._endpoint_map(finals[0], finals[1], source.vertices)
    totals = tuple(_xor4(*row) for row in defects)
    closes = (
        lr._provenance_key(finals[0], source)
        == lr._provenance_key(finals[1], source)
        and phis[0] == phis[1]
        and totals[0] == totals[1]
    )
    return {
        "paths": tuple(tuple(path) for path in paths),
        "finals": tuple(finals), "phis": tuple(phis),
        "defects": tuple(defects), "totals": totals,
        "move_digests": tuple(digests),
        "node_digests": tuple(node_digests),
        "endpoint_map": endpoint_map,
        "endpoint_identity": endpoint_map == finals[0].vertices,
        "closes": closes,
    }


def _parent_pair_steps(interface, parent, descriptors, inverse):
    """Reconstruct the selected Work-2-47/48 cell for one concrete pair."""
    descriptors = tuple(tuple(row) for row in descriptors)
    family = cp._family(parent, descriptors, inverse)
    if family == "disjoint-square":
        return ((descriptors[1],), (descriptors[0],)), family, "constructor"
    if family == "same-face-birth":
        left, right = descriptors
        closes, _endpoint, _vertices, _phi, steps = sc._generic_birth_cell(
            interface, parent, tuple(left[1]), tuple(left[1][:2]),
            tuple(left[2]), tuple(right[2]),
        )
        if not closes:
            raise GradedStellarTransportError("a parent birth cell drifted")
        return steps, family, "constructor"
    if family == "mixed-pentagon":
        stellar = next(row for row in descriptors if row[0] == "1-3")
        flip = next(row for row in descriptors if row[0] == "2-2")
        closes, _endpoint, _vertices, _phi, steps, _boundary = (
            ro._mixed_pentagon_cell(
                interface, parent, parent, tuple(stellar[1]),
                tuple(flip[1]), tuple(stellar[2])
            )
        )
        if not closes:
            raise GradedStellarTransportError("a parent mixed cell drifted")
        if descriptors[0][0] == "2-2":
            steps = steps[::-1]
        return steps, family, "constructor"
    if family == "inverse-unit":
        other = next(row for row in descriptors if row != inverse)
        # The generation-one history forward is recovered by undoing its
        # inverse.  This cell cannot normally expose a newest-child move, but
        # retaining the exact selected word keeps the audit exhaustive.
        source_rows = cp._sources(interface)
        forward_one = tuple(source_rows[1][3])
        steps = ((forward_one, other), ())
        if descriptors[1] == inverse:
            steps = steps[::-1]
        return steps, family, "constructor"
    steps, tier, _depths = _selected_overlap_steps(
        interface, parent, descriptors, 1
    )
    return steps, family, tier


@lru_cache(maxsize=1)
def _parent_pair_inventory():
    """Index every selected newest-birth/parent-move cell by its child move."""
    interface = gr.graded_interface()
    sources = cp._sources(interface)
    parent, parent_menu = sources[1][:2]
    forward = tuple(sources[2][3])
    inverse = tuple(cp._find_inverse(parent, parent_menu, sources[1][2]))
    descriptors = tuple(
        tuple(row[0]) for row in parent_menu if tuple(row[0]) != forward
    )
    explored = Counter({"parent-pair-cells": len(descriptors)})
    inventory = defaultdict(list)
    for parent_descriptor in descriptors:
        family = cp._family(parent, (forward, parent_descriptor), inverse)
        steps, rebuilt_family, tier = _parent_pair_steps(
            interface, parent, (forward, parent_descriptor), inverse
        )
        explored[rebuilt_family] += 1
        if rebuilt_family != family:
            raise GradedStellarTransportError("a parent pair changed family")
        if len(steps[0]) != 1:
            continue
        child_descriptor = tuple(steps[0][0])
        paths = (
            (forward,) + tuple(steps[0]),
            (parent_descriptor,) + tuple(steps[1]),
        )
        replay = _replay_paths(parent, paths)
        if not replay["closes"]:
            raise GradedStellarTransportError(
                "a selected stellar/move side cell failed replay"
            )
        inventory[child_descriptor].append((
            len(steps[1]), repr(parent_descriptor), repr(steps[1]),
            parent_descriptor, tuple(steps[1]),
            replay["endpoint_map"], replay["move_digests"],
            replay["defects"], tier, replay["totals"][0],
            replay["phis"][0], replay["endpoint_identity"],
        ))
    return (
        tuple((key, tuple(sorted(rows)))
              for key, rows in sorted(inventory.items(), key=lambda row: repr(row[0]))),
        tuple(sorted(explored.items(), key=repr)),
    )


def _side_search_one(child_descriptor, depth_bound=2):
    del depth_bound  # The selected pair cells already carry their exact depth.
    interface = gr.graded_interface()
    sources = cp._sources(interface)
    parent = sources[1][0]
    child = sources[2][0]
    forward = tuple(sources[2][3])
    child_descriptor = tuple(child_descriptor)
    _move_forward, replayed_child, _phi_forward = cp._apply(
        interface, parent, forward
    )
    if cr.carrier_key(replayed_child) != cr.carrier_key(child):
        raise GradedStellarTransportError("the newest stellar edge drifted")
    child_old_support = _support(child, child_descriptor) & set(parent.vertices)
    forward_support = _support(parent, forward)
    inventory, explored = _parent_pair_inventory()
    matches = dict(inventory).get(child_descriptor, ())
    if matches:
        selected = min(matches)
        union = (
            forward_support | child_old_support
            | _support(parent, selected[3])
        )
        allowed = (
            tuple(sorted(union)) if selected[8] != "source-one-ring"
            else _one_ring(parent, union)
        )
        return {
            "child_descriptor": child_descriptor,
            "parent_descriptor": selected[3],
            "parent_residual_steps": selected[4],
            "tier": selected[8], "allowed_old": allowed,
            "depth_pair": (1, selected[0]),
            "endpoint_map": selected[5],
            "endpoint_identity": selected[11],
            "move_digests": selected[6], "branch_defects": selected[7],
            "total_defect": selected[9], "final_phi": selected[10],
            "candidate_count": len(matches),
            "explored": explored,
            "closes": True,
        }
    return {
        "child_descriptor": child_descriptor,
        "parent_descriptor": None, "parent_residual_steps": (),
        "tier": "miss", "allowed_old": (), "depth_pair": (1, -1),
        "endpoint_map": (), "endpoint_identity": False,
        "move_digests": ((), ()), "branch_defects": ((), ()),
        "total_defect": (0, 0, 0, 0), "final_phi": (0, 0, 0, 0),
        "candidate_count": 0, "explored": explored,
        "closes": False,
    }


def _worker_side(task):
    index, descriptor, depth_bound = task
    return index, _side_search_one(descriptor, depth_bound)


def _selected_overlap_steps(interface, source, descriptors, depth_bound):
    support = set()
    for descriptor in descriptors:
        support.update(_support(source, descriptor))
    for tier, allowed in (
        ("exact-support", tuple(sorted(support))),
        ("source-one-ring", _one_ring(source, support)),
    ):
        left, _ = hh._branch_levels(
            interface, source, descriptors[0], allowed, depth_bound
        )
        right, _ = hh._branch_levels(
            interface, source, descriptors[1], allowed, depth_bound
        )
        meeting = hh._first_exact_meeting(source, left, right)
        if meeting is not None:
            return meeting["steps"], tier, meeting["depth_pair"]
    raise GradedStellarTransportError(
        "a declared overlap cell could not be reconstructed"
    )


def _selected_resolution(interface, sources, witness, hard_templates):
    source = sources[witness.generation][0]
    descriptors = tuple(tuple(row) for row in witness.descriptors)
    family = witness.family
    if witness.predecessor_witness_index in hard_templates:
        template = hard_templates[witness.predecessor_witness_index]
        return template.selected_steps, "hard-depth-two", template.minimal_depth_pair
    if family == "disjoint-square":
        steps = ((descriptors[1],), (descriptors[0],))
        return steps, "literal-square", (1, 1)
    if family == "same-face-birth":
        left, right = descriptors
        closes, _endpoint, _vertices, _phi, steps = sc._generic_birth_cell(
            interface, source, tuple(left[1]), tuple(left[1][:2]),
            tuple(left[2]), tuple(right[2]),
        )
        if not closes:
            raise GradedStellarTransportError("a same-face cell drifted")
        return steps, "generic-birth-cell", tuple(map(len, steps))
    if family == "mixed-pentagon":
        stellar = next(row for row in descriptors if row[0] == "1-3")
        flip = next(row for row in descriptors if row[0] == "2-2")
        closes, _endpoint, _vertices, _phi, steps, _boundary = (
            ro._mixed_pentagon_cell(
                interface, source, source, tuple(stellar[1]),
                tuple(flip[1]), tuple(stellar[2])
            )
        )
        if not closes:
            raise GradedStellarTransportError("a mixed cell drifted")
        if descriptors[0][0] == "2-2":
            steps = steps[::-1]
        return steps, "generic-mixed-pentagon", tuple(map(len, steps))
    if family == "inverse-unit":
        forward = tuple(sources[witness.generation][3])
        parent = sources[witness.generation][2]
        inverse = cp._find_inverse(
            source, sources[witness.generation][1], parent
        )
        inverse = tuple(inverse)
        other = next(row for row in descriptors if row != inverse)
        steps = ((forward, other), ())
        if descriptors[1] == inverse:
            steps = steps[::-1]
        return steps, "guarded-backtrack-whisker", tuple(map(len, steps))
    if family == "overlap-diamond-long":
        steps, tier, depths = _selected_overlap_steps(
            interface, source, descriptors, 1
        )
        return steps, tier + "-depth-one", depths
    raise GradedStellarTransportError("another resolution family appeared")


def _resolution(interface, sources, witness, hard_templates, cache):
    old = cache.get(witness.index)
    if old is not None:
        return old
    selected = _selected_resolution(
        interface, sources, witness, hard_templates
    )
    steps, kind, depths = selected
    source = sources[witness.generation][0]
    paths = tuple(
        (tuple(initial),) + tuple(branch)
        for initial, branch in zip(witness.descriptors, steps)
    )
    replay = _replay_paths(source, paths)
    if not replay["closes"]:
        raise GradedStellarTransportError(
            "a selected pair resolution failed exact replay"
        )
    result = {
        "steps": tuple(tuple(row) for row in steps), "kind": kind,
        "depths": tuple(depths), "replay": replay,
    }
    cache[witness.index] = result
    return result


def _pairwise_disjoint(source, descriptors):
    supports = tuple(_support(source, row) for row in descriptors)
    return all(not supports[left] & supports[right]
               for left in range(3) for right in range(left + 1, 3))


def _cube_replay(source, descriptors):
    paths = tuple(tuple(order) for order in permutations(descriptors))
    rows = []
    for path in paths:
        current = source
        current_phi = od._payload(source)
        defects = []
        for descriptor in path:
            move, current, current_phi = cp._apply(
                None, current, descriptor, current_phi
            )
            defects.append(tuple(move.defect))
        rows.append((current, current_phi, _xor4(*defects)))
    first = rows[0]
    for row in rows[1:]:
        if _endpoint_match(
                source, first[0], first[1], first[2],
                row[0], row[1], row[2]) is None:
            return False
    return True


@dataclass(frozen=True)
class StellarMoveSlide:
    index: int
    child_descriptor: tuple
    parent_descriptor: tuple | None
    parent_residual_steps: tuple
    tier: str
    allowed_old: tuple[int, ...]
    depth_pair: tuple[int, int]
    candidate_count: int
    explored_profile: tuple
    endpoint_map: tuple[int, ...]
    endpoint_map_identity: bool
    total_defect: tuple[int, int, int, int]
    final_phi: tuple[int, int, int, int]
    branch_move_digests: tuple
    branch_defects: tuple
    closes: bool
    productive: bool
    digest: str

    def _payload(self):
        return (
            self.index, self.child_descriptor, self.parent_descriptor,
            self.parent_residual_steps, self.tier, self.allowed_old,
            self.depth_pair, self.candidate_count, self.explored_profile,
            self.endpoint_map, self.endpoint_map_identity,
            self.total_defect, self.final_phi, self.branch_move_digests,
            self.branch_defects, self.closes, self.productive,
        )


@dataclass(frozen=True)
class RelativeTransportWitness:
    index: int
    history_witness_index: int
    family: str
    child_descriptors: tuple[tuple, tuple]
    child_resolution_kind: str
    child_resolution_depth_pair: tuple[int, int]
    child_resolution_steps: tuple
    side_slide_indices: tuple[int, int]
    side_status: str
    parent_descriptors: tuple
    parent_witness_index: int | None
    parent_resolution_kind: str | None
    parent_resolution_depth_pair: tuple[int, int] | None
    parent_resolution_steps: tuple
    frame_endpoint_map: tuple[int, ...]
    frame_endpoint_identity: bool
    frame_total_defect: tuple[int, int, int, int] | None
    frame_closes: bool
    critical_shape: str
    critical_schema_key: tuple
    coherent_cube: bool
    strict_history_decrease: bool
    graph_edge_retained: bool
    digest: str

    def _payload(self):
        return (
            self.index, self.history_witness_index, self.family,
            self.child_descriptors, self.child_resolution_kind,
            self.child_resolution_depth_pair, self.child_resolution_steps,
            self.side_slide_indices, self.side_status,
            self.parent_descriptors, self.parent_witness_index,
            self.parent_resolution_kind, self.parent_resolution_depth_pair,
            self.parent_resolution_steps, self.frame_endpoint_map,
            self.frame_endpoint_identity, self.frame_total_defect,
            self.frame_closes, self.critical_shape,
            self.critical_schema_key, self.coherent_cube,
            self.strict_history_decrease, self.graph_edge_retained,
        )


@dataclass(frozen=True)
class CriticalTripleSchema:
    index: int
    key: tuple
    multiplicity: int
    witness_indices: tuple[int, ...]
    shape: str
    coherent: bool
    requires_new_three_cell: bool
    digest: str

    def _payload(self):
        return (
            self.index, self.key, self.multiplicity,
            self.witness_indices, self.shape, self.coherent,
            self.requires_new_three_cell,
        )


@dataclass(frozen=True)
class GradedStellarTransportCertificate:
    fixture_name: str
    parent_work48_digest: str
    history_witness_count: int
    surviving_depth_two_law_count: int
    surviving_family_profile: tuple
    child_descriptor_count: int
    slides: tuple[StellarMoveSlide, ...]
    slide_closed_count: int
    slide_miss_count: int
    slide_tier_profile: tuple
    slide_depth_profile: tuple
    slide_kind_profile: tuple
    parent_pair_cell_count: int
    parent_pair_family_profile: tuple
    transports: tuple[RelativeTransportWitness, ...]
    transported_frame_count: int
    open_frame_count: int
    side_miss_transport_count: int
    repeated_parent_move_count: int
    transport_family_profile: tuple
    critical_shape_profile: tuple
    critical_schemas: tuple[CriticalTripleSchema, ...]
    critical_schema_count: int
    coherent_cube_count: int
    new_three_cell_schema_count: int
    graph_vertex_count: int
    disjoint_history_edge_count: int
    overlapping_transport_edge_count: int
    graph_component_count: int
    depth_two_vertex_count: int
    depth_two_vertices_reaching_lower_generation: int
    depth_two_vertices_not_reaching_lower_generation: int
    relative_transport_saturation: bool
    newest_history_depth_decreases: bool
    all_transport_frames_exact: bool
    critical_triple_coherence: bool
    stellar_pseudonaturality: bool
    finite_descendant_critical_taxonomy_exhausted: bool
    finite_descendant_reduction: bool
    global_theorem: bool
    slide_stream_digest: str
    transport_stream_digest: str
    graph_stream_digest: str
    digest: str

    def _payload(self):
        return (
            self.fixture_name, self.parent_work48_digest,
            self.history_witness_count, self.surviving_depth_two_law_count,
            self.surviving_family_profile, self.child_descriptor_count,
            tuple(row.digest for row in self.slides),
            self.slide_closed_count, self.slide_miss_count,
            self.slide_tier_profile, self.slide_depth_profile,
            self.slide_kind_profile, self.parent_pair_cell_count,
            self.parent_pair_family_profile,
            tuple(row.digest for row in self.transports),
            self.transported_frame_count, self.open_frame_count,
            self.side_miss_transport_count, self.repeated_parent_move_count,
            self.transport_family_profile, self.critical_shape_profile,
            tuple(row.digest for row in self.critical_schemas),
            self.critical_schema_count, self.coherent_cube_count,
            self.new_three_cell_schema_count, self.graph_vertex_count,
            self.disjoint_history_edge_count,
            self.overlapping_transport_edge_count,
            self.graph_component_count, self.depth_two_vertex_count,
            self.depth_two_vertices_reaching_lower_generation,
            self.depth_two_vertices_not_reaching_lower_generation,
            self.relative_transport_saturation,
            self.newest_history_depth_decreases,
            self.all_transport_frames_exact,
            self.critical_triple_coherence, self.stellar_pseudonaturality,
            self.finite_descendant_critical_taxonomy_exhausted,
            self.finite_descendant_reduction, self.global_theorem,
            self.slide_stream_digest, self.transport_stream_digest,
            self.graph_stream_digest,
        )

    def verifies(self):
        try:
            return (
                self.digest == _digest(self._payload())
                and self.parent_work48_digest == WORK48_DIGEST
                and self.history_witness_count == 900
                and self.surviving_depth_two_law_count == len(self.transports)
                and self.child_descriptor_count == len(self.slides)
                and self.slide_closed_count + self.slide_miss_count
                == len(self.slides)
                and self.depth_two_vertices_reaching_lower_generation
                + self.depth_two_vertices_not_reaching_lower_generation
                == self.depth_two_vertex_count
                and all(row.digest == _digest(row._payload())
                        for row in self.slides)
                and all(row.digest == _digest(row._payload())
                        for row in self.transports)
                and all(row.digest == _digest(row._payload())
                        for row in self.critical_schemas)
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

    for left, right, _kind in edges:
        union(left, right)
    return tuple(find(index) for index in range(size))


def _build_certificate(progress=None, worker_count=8, parent_certificate=None,
                       side_depth_bound=2):
    parent = parent_certificate
    if parent is None:
        parent = hh._build_certificate(
            progress=(None if progress is None else
                      lambda value: progress("Work48 " + value)),
            worker_count=worker_count,
        )
    if parent.digest != WORK48_DIGEST or not parent.verifies():
        raise GradedStellarTransportError("the Work-2-48 parent drifted")

    interface = gr.graded_interface()
    sources = cp._sources(interface)
    source_one = sources[1][0]
    source_two = sources[2][0]
    forward = tuple(sources[2][3])
    generation_one_germs = {
        cp._canonical_law_germ(source_one, row.descriptors)[0]
        for row in parent.history_witnesses if row.generation == 1
    }
    survivors = tuple(
        row for row in parent.history_witnesses
        if row.generation == 2 and row.reduced_generation == 2
        and cp._canonical_law_germ(source_two, row.descriptors)[0]
        not in generation_one_germs
    )
    if len(survivors) != 593:
        raise GradedStellarTransportError("the 593-law input drifted")

    child_descriptors = tuple(sorted({
        tuple(descriptor) for row in survivors for descriptor in row.descriptors
    }, key=repr))
    tasks = tuple(
        (index, descriptor, side_depth_bound)
        for index, descriptor in enumerate(child_descriptors)
    )
    # Materialize the 347 selected parent pair cells once.  Forked workers
    # inherit this immutable cache instead of rebuilding the inventory.
    _parent_pair_inventory()
    if worker_count > 1:
        with ProcessPoolExecutor(
                max_workers=worker_count,
                mp_context=get_context("fork")) as pool:
            raw_slides = dict(pool.map(_worker_side, tasks))
    else:
        raw_slides = dict(_worker_side(task) for task in tasks)

    slides = []
    slide_hasher = sha256()
    for index, descriptor in enumerate(child_descriptors):
        raw = raw_slides[index]
        productive = bool(
            raw["closes"] and raw["parent_descriptor"] is not None
            and raw["parent_descriptor"] != forward
        )
        row = StellarMoveSlide(
            index=index, child_descriptor=descriptor,
            parent_descriptor=raw["parent_descriptor"],
            parent_residual_steps=raw["parent_residual_steps"],
            tier=raw["tier"], allowed_old=raw["allowed_old"],
            depth_pair=raw["depth_pair"],
            candidate_count=raw["candidate_count"],
            explored_profile=raw["explored"],
            endpoint_map=raw["endpoint_map"],
            endpoint_map_identity=raw["endpoint_identity"],
            total_defect=raw["total_defect"], final_phi=raw["final_phi"],
            branch_move_digests=raw["move_digests"],
            branch_defects=raw["branch_defects"],
            closes=raw["closes"], productive=productive, digest="pending",
        )
        row = replace(row, digest=_digest(row._payload()))
        slides.append(row)
        slide_hasher.update(json.dumps(
            row._payload(), sort_keys=True, default=list
        ).encode("utf-8"))
        if progress is not None:
            progress(
                f"slide {index + 1}/{len(child_descriptors)} "
                f"{descriptor[0]} {row.tier} {row.depth_pair}"
            )

    slide_by_descriptor = {row.child_descriptor: row for row in slides}
    history_by_index = {row.index: row for row in parent.history_witnesses}
    witness_by_generation_germ = {}
    for row in parent.history_witnesses:
        source = sources[row.generation][0]
        germ = cp._canonical_law_germ(source, row.descriptors)[0]
        witness_by_generation_germ[(row.generation, germ)] = row
    hard_templates = {
        row.predecessor_witness_index: row for row in parent.templates
    }
    resolution_cache = {}
    transports = []
    transport_hasher = sha256()
    for index, witness in enumerate(survivors):
        child_resolution = _resolution(
            interface, sources, witness, hard_templates, resolution_cache
        )
        side_rows = tuple(
            slide_by_descriptor[tuple(row)] for row in witness.descriptors
        )
        parent_descriptors = tuple(
            row.parent_descriptor for row in side_rows
            if row.parent_descriptor is not None
        )
        side_status = "productive"
        target = None
        parent_resolution = None
        frame_map = ()
        frame_identity = False
        frame_defect = None
        frame_closes = False
        coherent_cube = False
        if not all(row.productive for row in side_rows):
            side_status = "side-miss"
        elif len(set(parent_descriptors)) != 2:
            side_status = "repeated-parent-move"
        else:
            parent_germ = cp._canonical_law_germ(
                source_one, parent_descriptors
            )[0]
            target = witness_by_generation_germ.get((1, parent_germ))
            if target is None:
                raise GradedStellarTransportError(
                    "a legal parent pair has no registry witness"
                )
            parent_resolution = _resolution(
                interface, sources, target, hard_templates, resolution_cache
            )
            (_mapped_parent_descriptors, mapped_parent_steps,
             _parent_vertex_map, _parent_branch_swap) = hh._template_transport(
                source_one, target.descriptors, parent_descriptors,
                parent_resolution["steps"],
            )
            child_paths = tuple(
                (forward, tuple(initial)) + tuple(branch)
                for initial, branch in zip(
                    witness.descriptors, child_resolution["steps"]
                )
            )
            child_from_parent = _replay_paths(source_one, child_paths)
            parent_paths = tuple(
                (tuple(initial),) + tuple(branch)
                for initial, branch in zip(
                    parent_descriptors, mapped_parent_steps
                )
            )
            parent_replay = _replay_paths(source_one, parent_paths)
            if not child_from_parent["closes"] or not parent_replay["closes"]:
                raise GradedStellarTransportError(
                    "a selected transport boundary lost pair closure"
                )
            frame_map = _endpoint_match(
                source_one,
                child_from_parent["finals"][0],
                child_from_parent["phis"][0],
                child_from_parent["totals"][0],
                parent_replay["finals"][0],
                parent_replay["phis"][0],
                parent_replay["totals"][0],
            ) or ()
            frame_closes = bool(frame_map)
            frame_identity = bool(
                frame_map
                and frame_map == child_from_parent["finals"][0].vertices
            )
            frame_defect = child_from_parent["totals"][0]
            if frame_closes and _pairwise_disjoint(
                    source_one, (forward,) + parent_descriptors):
                coherent_cube = _cube_replay(
                    source_one, (forward,) + parent_descriptors
                )

        if side_status != "productive":
            shape = side_status
        elif not frame_closes:
            shape = "open-four-face-frame"
        elif coherent_cube:
            shape = "six-square-cube"
        else:
            shape = "new-stellar-prism-candidate"
        schema_key = (
            witness.family,
            None if target is None else target.family,
            tuple(row[0] for row in witness.descriptors),
            tuple(row[0] for row in parent_descriptors),
            child_resolution["kind"], child_resolution["depths"],
            None if parent_resolution is None else parent_resolution["kind"],
            None if parent_resolution is None else parent_resolution["depths"],
            tuple(row.depth_pair for row in side_rows), shape,
        )
        graph_edge = bool(frame_closes and target is not None)
        row = RelativeTransportWitness(
            index=index, history_witness_index=witness.index,
            family=witness.family,
            child_descriptors=tuple(tuple(row) for row in witness.descriptors),
            child_resolution_kind=child_resolution["kind"],
            child_resolution_depth_pair=child_resolution["depths"],
            child_resolution_steps=child_resolution["steps"],
            side_slide_indices=tuple(row.index for row in side_rows),
            side_status=side_status, parent_descriptors=parent_descriptors,
            parent_witness_index=None if target is None else target.index,
            parent_resolution_kind=(
                None if parent_resolution is None else parent_resolution["kind"]
            ),
            parent_resolution_depth_pair=(
                None if parent_resolution is None else parent_resolution["depths"]
            ),
            parent_resolution_steps=(
                () if parent_resolution is None else mapped_parent_steps
            ),
            frame_endpoint_map=tuple(frame_map),
            frame_endpoint_identity=frame_identity,
            frame_total_defect=frame_defect, frame_closes=frame_closes,
            critical_shape=shape, critical_schema_key=schema_key,
            coherent_cube=coherent_cube,
            strict_history_decrease=graph_edge,
            graph_edge_retained=graph_edge, digest="pending",
        )
        row = replace(row, digest=_digest(row._payload()))
        transports.append(row)
        transport_hasher.update(json.dumps(
            row._payload(), sort_keys=True, default=list
        ).encode("utf-8"))
        if progress is not None and ((index + 1) % 25 == 0 or index == 592):
            progress(f"transport {index + 1}/593 {shape}")

    schema_members = defaultdict(list)
    for row in transports:
        schema_members[row.critical_schema_key].append(row.index)
    schemas = []
    for index, key in enumerate(sorted(schema_members, key=repr)):
        members = tuple(schema_members[key])
        sample = transports[members[0]]
        coherent = all(transports[item].coherent_cube for item in members)
        needs_new = (
            sample.critical_shape == "new-stellar-prism-candidate"
        )
        row = CriticalTripleSchema(
            index=index, key=key, multiplicity=len(members),
            witness_indices=members, shape=sample.critical_shape,
            coherent=coherent, requires_new_three_cell=needs_new,
            digest="pending",
        )
        schemas.append(replace(row, digest=_digest(row._payload())))

    graph_edges = []
    for row in parent.history_witnesses:
        if row.reduced_generation >= row.generation:
            continue
        target = witness_by_generation_germ.get(
            (row.reduced_generation, row.reduced_germ)
        )
        if target is None:
            raise GradedStellarTransportError(
                "a disjoint history edge lost its target"
            )
        graph_edges.append((row.index, target.index, "disjoint-erasure"))
    for row in transports:
        if row.graph_edge_retained:
            graph_edges.append((
                row.history_witness_index, row.parent_witness_index,
                "overlapping-transport",
            ))
    graph_edges = tuple(sorted(graph_edges, key=repr))
    components = _components(900, graph_edges)
    component_generations = defaultdict(set)
    for row in parent.history_witnesses:
        component_generations[components[row.index]].add(row.generation)
    depth_two = tuple(
        row for row in parent.history_witnesses if row.generation == 2
    )
    reaching = sum(
        bool(component_generations[components[row.index]] & {0, 1})
        for row in depth_two
    )
    graph_hasher = sha256()
    for edge in graph_edges:
        graph_hasher.update(json.dumps(edge).encode("utf-8"))

    slide_closed = sum(row.closes for row in slides)
    frames = sum(row.frame_closes for row in transports)
    cubes = sum(row.coherent_cube for row in transports)
    new_three_schemas = sum(row.requires_new_three_cell for row in schemas)
    saturation = reaching == len(depth_two)
    critical_coherence = bool(
        saturation and frames == len(transports)
        and all(row.coherent for row in schemas)
    )
    result = GradedStellarTransportCertificate(
        fixture_name=parent.fixture_name,
        parent_work48_digest=parent.digest,
        history_witness_count=len(parent.history_witnesses),
        surviving_depth_two_law_count=len(survivors),
        surviving_family_profile=tuple(sorted(Counter(
            row.family for row in survivors
        ).items())),
        child_descriptor_count=len(slides), slides=tuple(slides),
        slide_closed_count=slide_closed,
        slide_miss_count=len(slides) - slide_closed,
        slide_tier_profile=tuple(sorted(Counter(
            row.tier for row in slides
        ).items())),
        slide_depth_profile=tuple(sorted(Counter(
            row.depth_pair for row in slides
        ).items())),
        slide_kind_profile=tuple(sorted(Counter(
            (row.child_descriptor[0], None if row.parent_descriptor is None
             else row.parent_descriptor[0]) for row in slides
        ).items(), key=repr)),
        parent_pair_cell_count=dict(slides[0].explored_profile)[
            "parent-pair-cells"
        ],
        parent_pair_family_profile=tuple(
            (key, count) for key, count in slides[0].explored_profile
            if key != "parent-pair-cells"
        ),
        transports=tuple(transports), transported_frame_count=frames,
        open_frame_count=sum(
            row.side_status == "productive" and not row.frame_closes
            for row in transports
        ),
        side_miss_transport_count=sum(
            row.side_status == "side-miss" for row in transports
        ),
        repeated_parent_move_count=sum(
            row.side_status == "repeated-parent-move" for row in transports
        ),
        transport_family_profile=tuple(sorted(Counter(
            (row.family, row.graph_edge_retained) for row in transports
        ).items(), key=repr)),
        critical_shape_profile=tuple(sorted(Counter(
            row.critical_shape for row in transports
        ).items())),
        critical_schemas=tuple(schemas), critical_schema_count=len(schemas),
        coherent_cube_count=cubes,
        new_three_cell_schema_count=new_three_schemas,
        graph_vertex_count=900,
        disjoint_history_edge_count=sum(
            edge[2] == "disjoint-erasure" for edge in graph_edges
        ),
        overlapping_transport_edge_count=sum(
            edge[2] == "overlapping-transport" for edge in graph_edges
        ),
        graph_component_count=len(set(components)),
        depth_two_vertex_count=len(depth_two),
        depth_two_vertices_reaching_lower_generation=reaching,
        depth_two_vertices_not_reaching_lower_generation=len(depth_two) - reaching,
        relative_transport_saturation=saturation,
        newest_history_depth_decreases=(
            saturation and all(row.strict_history_decrease for row in transports)
        ),
        all_transport_frames_exact=frames == len(transports),
        critical_triple_coherence=critical_coherence,
        stellar_pseudonaturality=critical_coherence,
        finite_descendant_critical_taxonomy_exhausted=False,
        finite_descendant_reduction=False, global_theorem=False,
        slide_stream_digest=slide_hasher.hexdigest(),
        transport_stream_digest=transport_hasher.hexdigest(),
        graph_stream_digest=graph_hasher.hexdigest(), digest="pending",
    )
    result = replace(result, digest=_digest(result._payload()))
    if not result.verifies():
        raise GradedStellarTransportError(
            "the stellar-transport certificate failed replay"
        )
    return result


@lru_cache(maxsize=1)
def certify_graded_stellar_transport_coherence():
    return _build_certificate()


def graded_stellar_transport_coherence_table():
    certificate = certify_graded_stellar_transport_coherence()
    return {
        "fixture": certificate.fixture_name,
        "surviving_depth_two_laws": certificate.surviving_depth_two_law_count,
        "move_slides": certificate.child_descriptor_count,
        "closed_frames": certificate.transported_frame_count,
        "transport_edges": certificate.overlapping_transport_edge_count,
        "depth_two_reaching_lower": (
            certificate.depth_two_vertices_reaching_lower_generation
        ),
        "relative_transport_saturation": (
            certificate.relative_transport_saturation
        ),
        "critical_triple_coherence": certificate.critical_triple_coherence,
        "global_theorem": certificate.global_theorem,
        "digest": certificate.digest,
    }


def verifies_graded_stellar_transport_coherence_table(table=None):
    try:
        expected = graded_stellar_transport_coherence_table()
        return expected == (expected if table is None else table)
    except (GradedStellarTransportError, TypeError, ValueError):
        return False
