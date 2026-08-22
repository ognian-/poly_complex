"""Depth-two resolutions of the graded overlap misses.

This module takes exactly the 3,105 root pairs left bounded-unresolved by
Work 2-34.  Search is performed on their 138 already sealed geometric orbit
representatives.  Residual paths have depth at most two on each branch.  The
exact tier keeps old support inside the union of the two root supports; only
an exact-tier miss is escalated to the closed source one-ring.  Source returns
and adjacent provenance-key backtracks are excluded.

Every first-meeting labelled endpoint stratum is retained together with all
of its distinct branch presentations and their Cartesian multiplicity.  The
search is geometric, but every promoted path-pair witness is replayed on
every semantic-label orbit member.  Complete defects, graded lifts and
interactions with all 45 homological rules are recomputed after transport.

The retained representative paths also define a finite path graph and a
polygon-to-edge boundary matrix over F_2.  Its graph cycle rank, polygon rank,
H1 rank and kernel of the polygon boundary are measured.  Kernel rows are
candidate higher relations only; no 3-cells are adjoined;
no completeness of higher coherence is claimed.

All results are confined to the named torus, forward root pairs, the declared
depth/support tiers and non-backtracking convention.  A remaining miss would
not imply nonconfluence.  A zero miss census would not imply global confluence,
termination or completion.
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
from apoly import graded_overlap_diamonds as od
from apoly import phi_m as pm

__all__ = [
    "GradedLongResolutionError",
    "DepthPath",
    "MeetingStratum",
    "DepthOrbitRow",
    "MemberPolygonRow",
    "RepresentativePathComplex",
    "GradedLongResolutionCertificate",
    "certify_graded_long_resolutions",
    "graded_long_resolution_table",
    "verifies_graded_long_resolution_table",
]


class GradedLongResolutionError(ValueError):
    """Fail-closed guard for the bounded graded depth-two layer."""


# The representative search is the million-path exhaustive part.  A sealed
# parent digest makes its immutable result safe to reuse when the outer
# certificate immediately performs its independent semantic replay pass.
_SEARCH_CACHE = {}
_OVERLAP_CACHE = {}


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _descriptor_key(descriptor) -> str:
    return json.dumps(descriptor, sort_keys=True, default=list)


def _path_key(path) -> tuple:
    return (
        tuple(_descriptor_key(step) for step in path.steps),
        path.move_digests,
    )


def _xor4(*values) -> tuple[int, int, int, int]:
    return od._xor4(*values)


def _payload(carrier) -> tuple[int, int, int, int]:
    return od._payload(carrier)


def _cycle_tuple(cycle) -> tuple[int, int, int]:
    return od._cycle_tuple(cycle)


def _one_ring(source: pm.CupCarrier, support) -> tuple[int, ...]:
    result = set(support)
    for face in source.face_tuple:
        if set(face) & set(support):
            result.update(face)
    return tuple(sorted(result))


@dataclass(frozen=True)
class DepthPath:
    steps: tuple
    move_digests: tuple[str, ...]
    move_defects: tuple[tuple[int, int, int, int], ...]
    node_keys: tuple
    node_phis: tuple[tuple[int, int, int, int], ...]
    endpoint_key: tuple
    digest: str

    @property
    def depth(self) -> int:
        return len(self.steps)

    def _payload(self) -> tuple:
        return (
            self.steps, self.move_digests, self.move_defects,
            tuple(_digest(key) for key in self.node_keys), self.node_phis,
            _digest(self.endpoint_key),
        )


def _make_path(steps, move_digests, move_defects, node_keys, node_phis,
               seal=False):
    row = DepthPath(
        steps=tuple(steps), move_digests=tuple(move_digests),
        move_defects=tuple(tuple(value) for value in move_defects),
        node_keys=tuple(node_keys), node_phis=tuple(node_phis),
        endpoint_key=node_keys[-1], digest="unsealed",
    )
    return _seal_path(row) if seal else row


def _seal_path(path):
    return replace(path, digest=_digest(path._payload()))


@dataclass(frozen=True)
class MeetingStratum:
    index: int
    endpoint_index: int
    depth_pair: tuple[int, int]
    paths_a: tuple[DepthPath, ...]
    paths_b: tuple[DepthPath, ...]
    path_pair_count: int
    canonical_a: DepthPath
    canonical_b: DepthPath
    endpoint_map: tuple[int, ...]
    endpoint_map_identity: bool
    total_defect: tuple[int, int, int, int]
    total_transport: tuple[int, int, int]
    final_phi: tuple[int, int, int, int]
    digest: str

    def _payload(self) -> tuple:
        return (
            self.index, self.endpoint_index, self.depth_pair,
            tuple(path.digest for path in self.paths_a),
            tuple(path.digest for path in self.paths_b),
            self.path_pair_count, self.canonical_a.digest,
            self.canonical_b.digest, self.endpoint_map,
            self.endpoint_map_identity, self.total_defect,
            self.total_transport, self.final_phi,
        )


@dataclass(frozen=True)
class DepthOrbitRow:
    index: int
    parent_orbit_index: int
    kind: str
    representative_pair: tuple[int, int]
    members: tuple[od.OrbitMember, ...]
    tier: str
    union_support: tuple[int, ...]
    allowed_old: tuple[int, ...]
    one_ring_size: int
    minimal_total_depth: int | None
    minimal_max_depth: int | None
    branch_path_counts: tuple[tuple[int, int, int], tuple[int, int, int]]
    endpoint_orbit_count: int
    raw_path_pair_count: int
    strata: tuple[MeetingStratum, ...]
    digest: str

    def _payload(self) -> tuple:
        return (
            self.index, self.parent_orbit_index, self.kind,
            self.representative_pair,
            tuple(member.as_tuple() for member in self.members), self.tier,
            self.union_support, self.allowed_old, self.one_ring_size,
            self.minimal_total_depth, self.minimal_max_depth,
            self.branch_path_counts, self.endpoint_orbit_count,
            self.raw_path_pair_count,
            tuple(stratum.digest for stratum in self.strata),
        )


def _provenance_key(carrier, base, cache=None):
    """Compact canonical key under birth permutations, fixing old ids.

    Work 2-34's public key deliberately favours readability: it builds tagged
    string tokens and orders candidate keys by ``repr``.  At depth two that
    representation dominates the search (there are more than a million
    guarded paths).  Integer tokens 0..8 for old vertices and 9.. for birth
    ranks define exactly the same orbit equivalence relation.  The retained
    meeting is still checked by the public explicit endpoint-map constructor.
    """
    structural = cr.carrier_key(carrier)
    if cache is not None and structural in cache:
        return cache[structural]
    old = set(base.vertices)
    born = tuple(sorted(set(carrier.vertices) - old))
    values = []
    # At declared depth two there are at most three live births, so this
    # complete permutation loop has size at most six.
    for ordering in permutations(born):
        token = {vertex: vertex for vertex in set(carrier.vertices) & old}
        token.update({vertex: 9 + rank for rank, vertex in enumerate(ordering)})
        faces = tuple(sorted(
            tuple(sorted(token[vertex] for vertex in face))
            for face in carrier.face_tuple
        ))
        labels = tuple(sorted(
            (token[vertex], tuple(payload))
            for vertex, payload in carrier.labels
        ))
        values.append((faces, labels))
    if not values:
        raise GradedLongResolutionError("an endpoint has no provenance numbering")
    result = min(values)
    if cache is not None:
        cache[structural] = result
    return result


def _residual_descriptors(carrier, base, allowed_old):
    old = set(base.vertices)
    births = set(carrier.vertices) - old
    allowed = set(allowed_old)
    descriptors = []
    for face in carrier.face_tuple:
        support = set(face)
        if support & old <= allowed and support - old <= births:
            descriptors.extend(
                ("1-3", tuple(face), value) for value in gr.FULL_RESIDUALS
            )
    for edge in carrier.edge_set():
        descriptor = ("2-2", tuple(edge))
        support = set(od._candidate_support(carrier, descriptor))
        if support & old <= allowed and support - old <= births:
            descriptors.append(descriptor)
    for vertex in carrier.vertices:
        descriptor = ("3-1", vertex)
        support = set(od._candidate_support(carrier, descriptor))
        if support & old <= allowed and support - old <= births:
            descriptors.append(descriptor)
    return tuple(sorted(descriptors, key=_descriptor_key))


def _branch_paths(interface, base, parent, root_index, allowed_old,
                  provenance_cache=None):
    root = parent.arithmetic_pairs[root_index].forward
    after_root = od._move_after(interface.parent.algebra, root)
    root_phi = _xor4(_payload(base), tuple(root.defect))
    source_key = _provenance_key(base, base, provenance_cache)
    after_root_key = _provenance_key(after_root, base, provenance_cache)
    zero_paths = (_make_path(
        (), (), (), (after_root_key,), (root_phi,),
    ),)

    first_candidates = od._residual_menu(
        interface, base, after_root, allowed_old
    )
    first_internal = []
    first_paths = []
    for candidate in first_candidates:
        final_phi = _payload(candidate.endpoint)
        endpoint_key = _provenance_key(
            candidate.endpoint, base, provenance_cache
        )
        path = _make_path(
            (candidate.descriptor,), (candidate.move.digest,),
            (tuple(candidate.move.defect),),
            (after_root_key, endpoint_key),
            (root_phi, final_phi),
        )
        first_paths.append(path)
        first_internal.append((path, candidate.endpoint, final_phi))

    second_paths = []
    for first, carrier, carrier_phi in first_internal:
        for descriptor in _residual_descriptors(carrier, base, allowed_old):
            try:
                move, after, after_phi = od._replay_transported_residual(
                    carrier, descriptor, carrier_phi
                )
            except (od.GradedOverlapError, pm.PhiMError):
                continue
            endpoint_key = _provenance_key(after, base, provenance_cache)
            if endpoint_key in (source_key, after_root_key):
                continue
            second_paths.append(_make_path(
                first.steps + (tuple(descriptor),),
                first.move_digests + (move.digest,),
                first.move_defects + (tuple(move.defect),),
                first.node_keys + (endpoint_key,),
                first.node_phis + (after_phi,),
            ))
    return (
        zero_paths,
        tuple(sorted(first_paths, key=_path_key)),
        tuple(sorted(second_paths, key=_path_key)),
    )


def _path_tables(paths_by_depth):
    result = []
    for paths in paths_by_depth:
        table = defaultdict(list)
        for path in paths:
            table[path.endpoint_key].append(path)
        result.append({
            key: tuple(sorted(values, key=_path_key))
            for key, values in table.items()
        })
    return tuple(result)


def _replay_path(interface, base, parent, root_index, steps):
    root = parent.arithmetic_pairs[root_index].forward
    after_root = od._move_after(interface.parent.algebra, root)
    current = after_root
    current_phi = _xor4(_payload(base), tuple(root.defect))
    moves = []
    carriers = [after_root]
    phis = [current_phi]
    for descriptor in steps:
        move, current, current_phi = od._replay_transported_residual(
            current, descriptor, current_phi
        )
        moves.append(move)
        carriers.append(current)
        phis.append(current_phi)
    return root, tuple(moves), tuple(carriers), tuple(phis)


def _meeting_strata(interface, base, parent, pair, paths_a, paths_b):
    tables_a = _path_tables(paths_a)
    tables_b = _path_tables(paths_b)
    candidates = []
    for depth_a, by_a in enumerate(tables_a):
        for depth_b, by_b in enumerate(tables_b):
            for endpoint in set(by_a) & set(by_b):
                candidates.append((
                    depth_a + depth_b, max(depth_a, depth_b),
                    depth_a, depth_b, endpoint,
                    by_a[endpoint], by_b[endpoint],
                ))
    if not candidates:
        return ()
    score = min((row[0], row[1]) for row in candidates)
    selected = [row for row in candidates if row[:2] == score]
    endpoint_order = {
        endpoint: index for index, endpoint in enumerate(sorted(
            {row[4] for row in selected}, key=repr
        ))
    }
    rows = []
    for index, row in enumerate(sorted(
            selected, key=lambda value: (
                repr(value[4]), value[2], value[3]
            ))):
        _, _, depth_a, depth_b, endpoint, branch_a, branch_b = row
        branch_a = tuple(_seal_path(path) for path in branch_a)
        branch_b = tuple(_seal_path(path) for path in branch_b)
        canonical_a = branch_a[0]
        canonical_b = branch_b[0]
        root_a, moves_a, carriers_a, _ = _replay_path(
            interface, base, parent, pair[0], canonical_a.steps
        )
        root_b, moves_b, carriers_b, _ = _replay_path(
            interface, base, parent, pair[1], canonical_b.steps
        )
        final_a, final_b = carriers_a[-1], carriers_b[-1]
        endpoint_map = od._endpoint_map(final_a, final_b, base.vertices)
        defects_a = (tuple(root_a.defect),) + tuple(
            tuple(move.defect) for move in moves_a
        )
        defects_b = (tuple(root_b.defect),) + tuple(
            tuple(move.defect) for move in moves_b
        )
        total_a = _xor4(*defects_a)
        total_b = _xor4(*defects_b)
        final_phi = _payload(final_a)
        if (total_a != total_b or final_phi != _payload(final_b)
                or _provenance_key(final_a, base) != endpoint
                or _provenance_key(final_b, base) != endpoint):
            raise GradedLongResolutionError(
                "a first-meeting endpoint failed exact replay"
            )
        stratum = MeetingStratum(
            index=index, endpoint_index=endpoint_order[endpoint],
            depth_pair=(depth_a, depth_b), paths_a=branch_a,
            paths_b=branch_b,
            path_pair_count=len(branch_a) * len(branch_b),
            canonical_a=canonical_a, canonical_b=canonical_b,
            endpoint_map=endpoint_map,
            endpoint_map_identity=endpoint_map == final_a.vertices,
            total_defect=total_a,
            total_transport=_cycle_tuple(
                gr.pd_transport_cycle(interface, total_a)
            ), final_phi=final_phi, digest="pending",
        )
        rows.append(replace(stratum, digest=_digest(stratum._payload())))
    return tuple(rows)


def _search_rows(interface, parent, predecessor_rows, progress=None):
    base = cr.combined_base_carrier(interface.parent)
    unresolved = tuple(row for row in predecessor_rows if not row.templates)
    if len(unresolved) != 138 or sum(len(row.members) for row in unresolved) != 3105:
        raise GradedLongResolutionError("the Work-2-34 miss census drifted")
    rows = []
    for index, predecessor in enumerate(unresolved):
        provenance_cache = {}
        pair = predecessor.representative_pair
        allowed = predecessor.union_support
        paths_a = _branch_paths(
            interface, base, parent, pair[0], allowed, provenance_cache
        )
        paths_b = _branch_paths(
            interface, base, parent, pair[1], allowed, provenance_cache
        )
        strata = _meeting_strata(
            interface, base, parent, pair, paths_a, paths_b
        )
        tier = "exact"
        if not strata:
            allowed = _one_ring(base, predecessor.union_support)
            provenance_cache = {}
            paths_a = _branch_paths(
                interface, base, parent, pair[0], allowed, provenance_cache
            )
            paths_b = _branch_paths(
                interface, base, parent, pair[1], allowed, provenance_cache
            )
            strata = _meeting_strata(
                interface, base, parent, pair, paths_a, paths_b
            )
            tier = "one_ring" if strata else "bounded_unresolved"
        if strata:
            total_depth = sum(strata[0].depth_pair)
            max_depth = max(strata[0].depth_pair)
            if any((sum(row.depth_pair), max(row.depth_pair))
                   != (total_depth, max_depth) for row in strata):
                raise GradedLongResolutionError(
                    "the first-meeting depth stratum is inhomogeneous"
                )
        else:
            total_depth = max_depth = None
        row = DepthOrbitRow(
            index=index, parent_orbit_index=predecessor.index,
            kind=predecessor.kind, representative_pair=pair,
            members=predecessor.members, tier=tier,
            union_support=predecessor.union_support,
            allowed_old=tuple(allowed),
            one_ring_size=len(_one_ring(base, predecessor.union_support)),
            minimal_total_depth=total_depth, minimal_max_depth=max_depth,
            branch_path_counts=(
                tuple(len(paths) for paths in paths_a),
                tuple(len(paths) for paths in paths_b),
            ),
            endpoint_orbit_count=len({
                stratum.endpoint_index for stratum in strata
            }),
            raw_path_pair_count=sum(
                stratum.path_pair_count for stratum in strata
            ), strata=strata, digest="pending",
        )
        rows.append(replace(row, digest=_digest(row._payload())))
        if progress is not None:
            progress(rows[-1])
    return tuple(rows)


def _carrier_digest(carrier) -> str:
    return _digest(cr.carrier_key(carrier))


@dataclass(frozen=True)
class MemberPolygonRow:
    orbit_index: int
    stratum_index: int
    path_pair_index: int
    pair: tuple[int, int]
    tier: str
    depth_pair: tuple[int, int]
    steps: tuple[tuple, tuple]
    representative_path_digests: tuple[str, str]
    endpoint_map: tuple[int, ...]
    endpoint_map_identity: bool
    branch_move_digests: tuple[tuple[str, ...], tuple[str, ...]]
    branch_defects: tuple[tuple[tuple[int, int, int, int], ...], ...]
    total_defect: tuple[int, int, int, int]
    total_transport: tuple[int, int, int]
    endpoint_digests: tuple[str, str]
    phi_paths: tuple[tuple[tuple[int, int, int, int], ...], ...]
    lift_digest: str
    digest: str

    def _payload(self) -> tuple:
        return (
            self.orbit_index, self.stratum_index, self.path_pair_index,
            self.pair, self.tier, self.depth_pair, self.steps,
            self.representative_path_digests, self.endpoint_map,
            self.endpoint_map_identity, self.branch_move_digests,
            self.branch_defects, self.total_defect, self.total_transport,
            self.endpoint_digests, self.phi_paths, self.lift_digest,
        )

    def verifies(self, interface, parent, orbit) -> bool:
        try:
            if self.digest != _digest(self._payload()):
                return False
            member = next(item for item in orbit.members if item.pair == self.pair)
            stratum = orbit.strata[self.stratum_index]
            path_a, path_b = tuple(product(
                stratum.paths_a, stratum.paths_b
            ))[self.path_pair_index]
            rebuilt = _member_polygon(
                interface, parent, orbit, stratum, self.path_pair_index,
                path_a, path_b, member,
                cr.combined_base_carrier(interface.parent),
                od._gamma_masks(interface), {}, {},
            )
            return self._payload() == rebuilt._payload()
        except (GradedLongResolutionError, od.GradedOverlapError,
                StopIteration, IndexError, cr.CombinedRewriteError,
                pm.PhiMError, TypeError, ValueError):
            return False


def _transport_steps(steps, member):
    # All branches start from the same 0..8 carrier.  Public constructors
    # allocate births deterministically as 9, 10, ... on both the
    # representative and transported member, so only old ids move.
    births = {vertex: vertex for vertex in range(9, 16)}
    return tuple(
        od._transport_descriptor(step, member.vertex_map, birth_map=births)
        for step in steps
    )


def _member_branch(interface, parent, base, root_index, steps, cache):
    key = (root_index, tuple(steps))
    if key not in cache:
        root, moves, carriers, phis = _replay_path(
            interface, base, parent, root_index, steps
        )
        source_key = _provenance_key(base, base)
        keys = tuple(_provenance_key(carrier, base) for carrier in carriers)
        full_nodes = (source_key,) + keys
        for index in range(2, len(full_nodes)):
            if (full_nodes[index] == source_key
                    or full_nodes[index] == full_nodes[index - 2]):
                raise GradedLongResolutionError(
                    "a transported path introduced a source return or "
                    "adjacent backtrack"
                )
        cache[key] = root, moves, carriers, phis
    return cache[key]


def _member_polygon(interface, parent, orbit, stratum, path_pair_index,
                    path_a, path_b, member, base, gamma_masks,
                    branch_cache, lift_cache):
    representative_steps = (
        path_a.steps, path_b.steps
    )
    transported = tuple(
        _transport_steps(steps, member) for steps in representative_steps
    )
    if member.swapped:
        steps_a, steps_b = transported[1], transported[0]
    else:
        steps_a, steps_b = transported
    left, right = member.pair
    branch_a = _member_branch(
        interface, parent, base, left, steps_a, branch_cache
    )
    branch_b = _member_branch(
        interface, parent, base, right, steps_b, branch_cache
    )
    root_a, moves_a, carriers_a, phis_a = branch_a
    root_b, moves_b, carriers_b, phis_b = branch_b
    final_a, final_b = carriers_a[-1], carriers_b[-1]
    endpoint_map = od._endpoint_map(final_a, final_b, base.vertices)
    defects_a = (tuple(root_a.defect),) + tuple(
        tuple(move.defect) for move in moves_a
    )
    defects_b = (tuple(root_b.defect),) + tuple(
        tuple(move.defect) for move in moves_b
    )
    total_a = _xor4(*defects_a)
    total_b = _xor4(*defects_b)
    if total_a != total_b or phis_a[-1] != phis_b[-1]:
        raise GradedLongResolutionError(
            "a semantic member failed exact endpoint telescoping"
        )
    transport_a = gr.pd_transport_cycle(interface, total_a)
    transport_b = gr.pd_transport_cycle(interface, total_b)
    lift_key = (
        phis_a[-1], _cycle_tuple(transport_a), _cycle_tuple(transport_b)
    )
    if lift_key not in lift_cache:
        starts = od._canonical_starts(interface, base)
        witnesses = od._lift_witnesses(
            interface, starts, gamma_masks, lift_key[0],
            transport_a, transport_b,
        )
        lift_cache[lift_key] = _digest(
            tuple(witness.as_tuple() for witness in witnesses)
        )
    row = MemberPolygonRow(
        orbit_index=orbit.index, stratum_index=stratum.index,
        path_pair_index=path_pair_index,
        pair=member.pair, tier=orbit.tier,
        depth_pair=stratum.depth_pair, steps=(steps_a, steps_b),
        representative_path_digests=(path_a.digest, path_b.digest),
        endpoint_map=endpoint_map,
        endpoint_map_identity=endpoint_map == final_a.vertices,
        branch_move_digests=(
            (root_a.digest,) + tuple(move.digest for move in moves_a),
            (root_b.digest,) + tuple(move.digest for move in moves_b),
        ), branch_defects=(defects_a, defects_b),
        total_defect=total_a,
        total_transport=_cycle_tuple(transport_a),
        endpoint_digests=(
            _carrier_digest(final_a), _carrier_digest(final_b)
        ), phi_paths=((_payload(base),) + phis_a,
                     (_payload(base),) + phis_b),
        lift_digest=lift_cache[lift_key], digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


def _close_members(interface, parent, orbit_rows):
    base = cr.combined_base_carrier(interface.parent)
    gamma_masks = od._gamma_masks(interface)
    branch_cache = {}
    lift_cache = {}
    rows = []
    for orbit in orbit_rows:
        for stratum in orbit.strata:
            for path_pair_index, (path_a, path_b) in enumerate(product(
                    stratum.paths_a, stratum.paths_b)):
                for member in orbit.members:
                    rows.append(_member_polygon(
                        interface, parent, orbit, stratum, path_pair_index,
                        path_a, path_b, member, base, gamma_masks,
                        branch_cache, lift_cache,
                    ))
    return tuple(rows)


@dataclass(frozen=True)
class RepresentativePathComplex:
    vertex_count: int
    edge_count: int
    component_count: int
    graph_cycle_rank: int
    polygon_count: int
    distinct_boundary_count: int
    duplicate_polygon_count: int
    zero_boundary_polygon_count: int
    boundary_rank: int
    h1_rank: int
    higher_relation_rank: int
    boundary_multiplicity_profile: tuple
    edge_digest: str
    boundary_digest: str
    digest: str

    def _payload(self) -> tuple:
        return (
            self.vertex_count, self.edge_count, self.component_count,
            self.graph_cycle_rank, self.polygon_count,
            self.distinct_boundary_count, self.duplicate_polygon_count,
            self.zero_boundary_polygon_count, self.boundary_rank,
            self.h1_rank, self.higher_relation_rank,
            self.boundary_multiplicity_profile, self.edge_digest,
            self.boundary_digest,
        )


def _path_edges(source_key, root_digest, path):
    nodes = (source_key,) + path.node_keys
    moves = (root_digest,) + path.move_digests
    if len(nodes) != len(moves) + 1:
        raise GradedLongResolutionError("a retained path has malformed nodes")
    return tuple(
        (nodes[index], nodes[index + 1], moves[index])
        for index in range(len(moves))
    )


def _representative_path_complex(interface, parent, orbit_rows):
    base = cr.combined_base_carrier(interface.parent)
    source_key = _provenance_key(base, base)
    path_edges = {}
    all_edges = set()
    all_vertices = {source_key}
    for orbit in orbit_rows:
        roots = tuple(
            parent.arithmetic_pairs[index].forward.digest
            for index in orbit.representative_pair
        )
        for stratum in orbit.strata:
            for side, paths in enumerate((stratum.paths_a, stratum.paths_b)):
                for path in paths:
                    key = (orbit.index, side, path.digest)
                    edges = _path_edges(source_key, roots[side], path)
                    path_edges[key] = edges
                    all_edges.update(edges)
                    for before, after, _ in edges:
                        all_vertices.add(before)
                        all_vertices.add(after)
    edge_order = tuple(sorted(all_edges, key=repr))
    edge_index = {edge: index for index, edge in enumerate(edge_order)}
    vertex_order = tuple(sorted(all_vertices, key=repr))
    vertex_index = {vertex: index for index, vertex in enumerate(vertex_order)}

    parent_dsu = list(range(len(vertex_order)))

    def find(value):
        while parent_dsu[value] != value:
            parent_dsu[value] = parent_dsu[parent_dsu[value]]
            value = parent_dsu[value]
        return value

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent_dsu[right] = left

    for before, after, _ in edge_order:
        union(vertex_index[before], vertex_index[after])
    component_count = len({find(index) for index in range(len(vertex_order))})
    graph_cycle_rank = len(edge_order) - len(vertex_order) + component_count

    encoded_paths = {}
    for key, edges in path_edges.items():
        mask = 0
        for edge in edges:
            mask ^= 1 << edge_index[edge]
        encoded_paths[key] = mask
    edge_incidence = tuple(
        (1 << vertex_index[before]) ^ (1 << vertex_index[after])
        for before, after, _ in edge_order
    )
    pivots = {}
    boundary_counts = Counter()
    polygon_count = 0
    boundary_hasher = sha256()
    for orbit in orbit_rows:
        for stratum in orbit.strata:
            for path_a in stratum.paths_a:
                mask_a = encoded_paths[(orbit.index, 0, path_a.digest)]
                for path_b in stratum.paths_b:
                    mask = mask_a ^ encoded_paths[
                        (orbit.index, 1, path_b.digest)
                    ]
                    # A polygon boundary must itself have zero graph boundary.
                    incidence = 0
                    support = []
                    remaining = mask
                    while remaining:
                        bit = remaining & -remaining
                        edge_number = bit.bit_length() - 1
                        incidence ^= edge_incidence[edge_number]
                        support.append(edge_number)
                        remaining ^= bit
                    if incidence:
                        raise GradedLongResolutionError(
                            "a retained polygon is not a graph cycle"
                        )
                    polygon_count += 1
                    boundary_counts[mask] += 1
                    boundary_hasher.update(json.dumps(
                        (orbit.index, stratum.index, path_a.digest,
                         path_b.digest,
                         tuple(support)),
                        sort_keys=True, default=list,
                    ).encode("utf-8"))
                    reduced = mask
                    while reduced:
                        pivot = reduced.bit_length() - 1
                        if pivot in pivots:
                            reduced ^= pivots[pivot]
                        else:
                            pivots[pivot] = reduced
                            break
    boundary_rank = len(pivots)
    if boundary_rank > graph_cycle_rank:
        raise GradedLongResolutionError(
            "polygon boundaries exceed the graph cycle space"
        )
    row = RepresentativePathComplex(
        vertex_count=len(vertex_order), edge_count=len(edge_order),
        component_count=component_count, graph_cycle_rank=graph_cycle_rank,
        polygon_count=polygon_count,
        distinct_boundary_count=len(boundary_counts),
        duplicate_polygon_count=polygon_count - len(boundary_counts),
        zero_boundary_polygon_count=boundary_counts[0],
        boundary_rank=boundary_rank,
        h1_rank=graph_cycle_rank - boundary_rank,
        higher_relation_rank=polygon_count - boundary_rank,
        boundary_multiplicity_profile=tuple(sorted(
            Counter(boundary_counts.values()).items()
        )), edge_digest=_digest(edge_order),
        boundary_digest=boundary_hasher.hexdigest(), digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


def _rule_menu(interface):
    rules = tuple(
        (0, index, gr.GradedCycle(0, 0, mask))
        for index, mask in enumerate(interface.zero_boundary_masks)
    ) + tuple(
        (1, index, gr.GradedCycle(0, mask, 0))
        for index, mask in enumerate(interface.one_boundary_masks)
    )
    if len(rules) != 45:
        raise GradedLongResolutionError("the homological rule menu drifted")
    return rules


def _interaction_profile(interface, member_rows):
    rules = tuple(
        (degree, index, _cycle_tuple(rule))
        for degree, index, rule in _rule_menu(interface)
    )
    gamma_masks = od._gamma_masks(interface)
    base = cr.combined_base_carrier(interface.parent)
    starts = od._canonical_starts(interface, base)
    transport_cache = {
        defect: _cycle_tuple(gr.pd_transport_cycle(interface, defect))
        for defect in gr.FULL_RESIDUALS
    }
    rule_zero = {
        (degree, index): od._fast_class(interface, rule, gamma_masks)
        == (0, 0, 0, 0)
        for degree, index, masks in rules
        for rule in (gr.GradedCycle(*masks),)
    }
    count = joined = 0
    degree_counts = Counter()
    hasher = sha256()
    for row in member_rows:
        for residual_index, (residual, start) in enumerate(
                zip(gr.FULL_RESIDUALS, starts)):
            endpoints = []
            base_ok = True
            for defects, phis in zip(row.branch_defects, row.phi_paths):
                masks = _cycle_tuple(start)
                if _xor4(
                        od._fast_class(
                            interface, gr.GradedCycle(*masks), gamma_masks
                        ), phis[0]) != residual:
                    base_ok = False
                for defect, phi in zip(defects, phis[1:]):
                    masks = tuple(
                        left ^ right for left, right in zip(
                            masks, transport_cache[defect]
                        )
                    )
                    if _xor4(
                            od._fast_class(
                                interface, gr.GradedCycle(*masks), gamma_masks
                            ), phi) != residual:
                        base_ok = False
                endpoints.append(masks)
            base_ok = base_ok and endpoints[0] == endpoints[1]
            for degree, rule_index, rule_masks in rules:
                ok = base_ok and rule_zero[(degree, rule_index)]
                count += 1
                joined += int(ok)
                degree_counts[(degree,)] += 1
                final = tuple(
                    left ^ right
                    for left, right in zip(endpoints[0], rule_masks)
                )
                hasher.update(json.dumps((
                    row.orbit_index, row.stratum_index, row.path_pair_index,
                    row.pair,
                    residual_index, degree, rule_index, final, ok,
                ), sort_keys=True, default=list).encode("utf-8"))
    return count, joined, tuple(sorted(degree_counts.items())), hasher.hexdigest()


@dataclass(frozen=True)
class GradedLongResolutionCertificate:
    parent_overlap_digest: str
    parent_graded_digest: str
    input_orbit_count: int
    input_pair_count: int
    input_kind_profile: tuple
    orbit_rows: tuple[DepthOrbitRow, ...]
    tier_orbit_profile: tuple
    tier_pair_profile: tuple
    depth_profile: tuple
    resolution_guard_profile: tuple
    resolved_orbit_count: int
    resolved_pair_count: int
    unresolved_orbit_count: int
    unresolved_pair_count: int
    endpoint_orbit_count: int
    meeting_stratum_count: int
    representative_polygon_count: int
    member_rows: tuple[MemberPolygonRow, ...]
    member_polygon_count: int
    member_lift_count: int
    normalization_profile: tuple[int, int, int]
    total_defect_profile: tuple
    endpoint_identity_count: int
    endpoint_nonidentity_count: int
    interaction_count: int
    interaction_joined: int
    interaction_type_profile: tuple
    interaction_digest: str
    path_complex: RepresentativePathComplex
    orbit_digest: str
    member_digest: str
    digest: str

    def _payload(self) -> tuple:
        return (
            self.parent_overlap_digest, self.parent_graded_digest,
            self.input_orbit_count, self.input_pair_count,
            self.input_kind_profile,
            tuple(row.digest for row in self.orbit_rows),
            self.tier_orbit_profile, self.tier_pair_profile,
            self.depth_profile, self.resolution_guard_profile,
            self.resolved_orbit_count, self.resolved_pair_count,
            self.unresolved_orbit_count, self.unresolved_pair_count,
            self.endpoint_orbit_count, self.meeting_stratum_count,
            self.representative_polygon_count,
            tuple(row.digest for row in self.member_rows),
            self.member_polygon_count, self.member_lift_count,
            self.normalization_profile, self.total_defect_profile,
            self.endpoint_identity_count, self.endpoint_nonidentity_count,
            self.interaction_count, self.interaction_joined,
            self.interaction_type_profile, self.interaction_digest,
            self.path_complex.digest, self.orbit_digest,
            self.member_digest,
        )

    def verifies(self, interface) -> bool:
        try:
            if self.digest != _digest(self._payload()):
                return False
            if self.path_complex.digest != _digest(
                    self.path_complex._payload()):
                return False
            for orbit in self.orbit_rows:
                if orbit.digest != _digest(orbit._payload()):
                    return False
                for stratum in orbit.strata:
                    if stratum.digest != _digest(stratum._payload()):
                        return False
                    if any(path.digest != _digest(path._payload())
                           for path in stratum.paths_a + stratum.paths_b):
                        return False
            if any(row.digest != _digest(row._payload())
                   for row in self.member_rows):
                return False
            expected = _build_certificate(interface, seal=False)
            return self._payload() == expected._payload()
        except (GradedLongResolutionError, od.GradedOverlapError,
                gr.GradedCombinedError, cr.CombinedRewriteError,
                pm.PhiMError, TypeError, ValueError):
            return False


def _resolution_guard_profile(orbit_rows):
    counts = Counter()
    for orbit in orbit_rows:
        for stratum in orbit.strata:
            for path_a, path_b in product(
                    stratum.paths_a, stratum.paths_b):
                key = (
                    orbit.kind,
                    tuple(step[0] for step in path_a.steps),
                    tuple(step[0] for step in path_b.steps),
                )
                counts[key] += 1
    return tuple(sorted(counts.items(), key=repr))


def _summarize(overlap_parent, graded_parent, orbit_rows, member_rows,
               interactions, path_complex):
    resolved = tuple(row for row in orbit_rows if row.strata)
    unresolved = tuple(row for row in orbit_rows if not row.strata)
    tier_orbits = Counter(row.tier for row in orbit_rows)
    tier_pairs = Counter()
    for row in orbit_rows:
        tier_pairs[row.tier] += len(row.members)
    endpoint_identity = sum(row.endpoint_map_identity for row in member_rows)
    certificate = GradedLongResolutionCertificate(
        parent_overlap_digest=overlap_parent.digest,
        parent_graded_digest=graded_parent.digest,
        input_orbit_count=len(orbit_rows),
        input_pair_count=sum(len(row.members) for row in orbit_rows),
        input_kind_profile=tuple(sorted(
            Counter(row.kind for row in orbit_rows).items()
        )), orbit_rows=orbit_rows,
        tier_orbit_profile=tuple(sorted(tier_orbits.items())),
        tier_pair_profile=tuple(sorted(tier_pairs.items())),
        depth_profile=tuple(sorted(Counter(
            (row.minimal_total_depth, row.minimal_max_depth)
            for row in orbit_rows
        ).items())),
        resolution_guard_profile=_resolution_guard_profile(orbit_rows),
        resolved_orbit_count=len(resolved),
        resolved_pair_count=sum(len(row.members) for row in resolved),
        unresolved_orbit_count=len(unresolved),
        unresolved_pair_count=sum(len(row.members) for row in unresolved),
        endpoint_orbit_count=sum(row.endpoint_orbit_count for row in orbit_rows),
        meeting_stratum_count=sum(len(row.strata) for row in orbit_rows),
        representative_polygon_count=sum(
            row.raw_path_pair_count for row in orbit_rows
        ), member_rows=member_rows,
        member_polygon_count=len(member_rows),
        member_lift_count=len(member_rows) * len(gr.FULL_RESIDUALS),
        normalization_profile=(0, 0, 0),
        total_defect_profile=tuple(sorted(
            Counter(row.total_defect for row in member_rows).items()
        )), endpoint_identity_count=endpoint_identity,
        endpoint_nonidentity_count=len(member_rows) - endpoint_identity,
        interaction_count=interactions[0], interaction_joined=interactions[1],
        interaction_type_profile=interactions[2],
        interaction_digest=interactions[3], path_complex=path_complex,
        orbit_digest=_digest(tuple(row.digest for row in orbit_rows)),
        member_digest=_digest(tuple(row.digest for row in member_rows)),
        digest="pending",
    )
    return replace(certificate, digest=_digest(certificate._payload()))


def _build_certificate(interface, seal=True, overlap_parent=None,
                       interactions=None):
    overlap_parent = (
        _pinned_overlap_parent(interface)
        if overlap_parent is None else overlap_parent
    )
    graded_parent = gr.certify_graded_combined()
    parent = cr.certify_combined_rewrite()
    if (overlap_parent.digest
            != "423e62436821c5a8f5cbfdeca0c3a58cb8d8ff7f1d3e4ce6dd3642a28df10adf"
            or overlap_parent.parent_graded_digest != graded_parent.digest
            or overlap_parent.parent_square_digest
            != "a6548fc1f5274f057a9e650b35d9d40936860bd3c3b7ec4d5e2bb9742ac71784"):
        raise GradedLongResolutionError("the predecessor digests disagree")
    search_key = (overlap_parent.digest, parent.digest)
    if search_key not in _SEARCH_CACHE:
        _SEARCH_CACHE[search_key] = _search_rows(
            interface, parent, overlap_parent.orbit_rows
        )
    orbit_rows = _SEARCH_CACHE[search_key]
    member_rows = _close_members(interface, parent, orbit_rows)
    path_complex = _representative_path_complex(
        interface, parent, orbit_rows
    )
    interactions = (
        _interaction_profile(interface, member_rows)
        if interactions is None else interactions
    )
    certificate = _summarize(
        overlap_parent, graded_parent, orbit_rows, member_rows,
        interactions, path_complex,
    )
    if seal and not certificate.verifies(interface):
        raise GradedLongResolutionError(
            "the graded long-resolution certificate failed replay"
        )
    return certificate


def _pinned_overlap_parent(interface):
    key = "423e62436821c5a8f5cbfdeca0c3a58cb8d8ff7f1d3e4ce6dd3642a28df10adf"
    if key not in _OVERLAP_CACHE:
        parent = od._build_certificate(interface, seal=False)
        if parent.digest != key:
            raise GradedLongResolutionError(
                "the Work-2-34 predecessor digest drifted"
            )
        _OVERLAP_CACHE[key] = parent
    return _OVERLAP_CACHE[key]


@lru_cache(maxsize=1)
def certify_graded_long_resolutions() -> GradedLongResolutionCertificate:
    return _build_certificate(gr.graded_interface())


def graded_long_resolution_table() -> dict:
    certificate = certify_graded_long_resolutions()
    return {
        "parent_overlap_digest": certificate.parent_overlap_digest,
        "parent_graded_digest": certificate.parent_graded_digest,
        "input_orbit_count": certificate.input_orbit_count,
        "input_pair_count": certificate.input_pair_count,
        "input_kind_profile": certificate.input_kind_profile,
        "tier_orbit_profile": certificate.tier_orbit_profile,
        "tier_pair_profile": certificate.tier_pair_profile,
        "depth_profile": certificate.depth_profile,
        "resolution_guard_profile": certificate.resolution_guard_profile,
        "resolved_orbit_count": certificate.resolved_orbit_count,
        "resolved_pair_count": certificate.resolved_pair_count,
        "unresolved_orbit_count": certificate.unresolved_orbit_count,
        "unresolved_pair_count": certificate.unresolved_pair_count,
        "endpoint_orbit_count": certificate.endpoint_orbit_count,
        "meeting_stratum_count": certificate.meeting_stratum_count,
        "representative_polygon_count":
            certificate.representative_polygon_count,
        "member_polygon_count": certificate.member_polygon_count,
        "member_lift_count": certificate.member_lift_count,
        "normalization_profile": certificate.normalization_profile,
        "total_defect_profile": certificate.total_defect_profile,
        "endpoint_identity_count": certificate.endpoint_identity_count,
        "endpoint_nonidentity_count": certificate.endpoint_nonidentity_count,
        "interaction_count": certificate.interaction_count,
        "interaction_joined": certificate.interaction_joined,
        "interaction_type_profile": certificate.interaction_type_profile,
        "interaction_digest": certificate.interaction_digest,
        "path_complex": certificate.path_complex._payload(),
        "path_complex_digest": certificate.path_complex.digest,
        "orbit_digest": certificate.orbit_digest,
        "member_digest": certificate.member_digest,
        "digest": certificate.digest,
    }


def verifies_graded_long_resolution_table(table: dict) -> bool:
    try:
        return type(table) is dict and table == graded_long_resolution_table()
    except (GradedLongResolutionError, TypeError, ValueError):
        return False
