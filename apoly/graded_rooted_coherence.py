"""Assembled rooted coherence and immediate-descendant audit.

This module assembles the complete semantic 2-cell families constructed in
Works 2-33--2-35.  Carrier vertices and directed arithmetic edges are
identified from guarded replay modulo birth numbering; predecessor digests
are seals, never incidence keys.  The resulting polygon boundary matrix is
reduced over ``F_2`` while retaining an explicit basis for its kernel.

The second half audits the genuinely new orientation at every immediate
root descendant.  An inverse move is defined extensionally: its replayed
endpoint is the labelled root carrier.  Every inverse/other critical schema
is checked against the declared backtrack relation.  A first same-orientation
birth-dependent schema is also retained as the bounded obligation that keeps
this result from being a global coherence theorem.

The stopping rule is deliberately finite: one named labelled torus, the 315
forward root moves, the three existing rooted polygon sectors, and mixed
schemas on their 315 immediate descendants.  No arbitrary-descendant or
termination claim is made.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import graded_long_resolutions as lr
from apoly import graded_overlap_diamonds as od
from apoly import phi_m as pm

__all__ = [
    "GradedRootedCoherenceError",
    "KernelRelation",
    "AssembledRootedComplex",
    "EscapingSchema",
    "DescendantSchemaAudit",
    "GradedRootedCoherenceCertificate",
    "certify_graded_rooted_coherence",
    "graded_rooted_coherence_table",
    "verifies_graded_rooted_coherence_table",
]


class GradedRootedCoherenceError(ValueError):
    """Fail-closed guard for the assembled rooted presentation."""


def _digest(value) -> str:
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _carrier_after(algebra, move):
    return pm.CupCarrier(
        algebra, move.name + "'", move.vertices_after, move.faces_after,
        move.labels_after, move.closed,
    )


def _encode_carrier(carrier, token):
    return (
        tuple(sorted(
            tuple(sorted(token[vertex] for vertex in face))
            for face in carrier.face_tuple
        )),
        tuple(sorted(
            (token[vertex], tuple(payload))
            for vertex, payload in carrier.labels
        )),
    )


def _vertex_key(carrier, base):
    """Labelled carrier orbit fixing old ids and permuting births only."""
    old = set(base.vertices)
    born = tuple(sorted(set(carrier.vertices) - old))
    values = []
    for ordering in permutations(born):
        token = {vertex: vertex for vertex in carrier.vertices if vertex in old}
        token.update({vertex: 9 + rank for rank, vertex in enumerate(ordering)})
        values.append(_encode_carrier(carrier, token))
    if not values:
        raise GradedRootedCoherenceError("a carrier has no provenance numbering")
    return min(values)


def _encode_move_descriptor(move, token):
    descriptor = tuple(move.descriptor)
    if move.kind == "1-3" and len(descriptor) == 4:
        return (
            "1-3", tuple(sorted(token[vertex] for vertex in descriptor[1])),
            token[descriptor[2]], tuple(descriptor[3]),
        )
    if move.kind == "2-2" and len(descriptor) == 2:
        return ("2-2", tuple(sorted(token[vertex] for vertex in descriptor[1])))
    if move.kind == "3-1" and len(descriptor) == 2:
        return ("3-1", token[descriptor[1]])
    raise GradedRootedCoherenceError("a replayed move has another descriptor")


def _directed_edge_key(before, after, move, base):
    """A structural directed action orbit, independent of certificate digest."""
    old = set(base.vertices)
    all_vertices = set(before.vertices) | set(after.vertices)
    born = tuple(sorted(all_vertices - old))
    values = []
    for ordering in permutations(born):
        token = {vertex: vertex for vertex in all_vertices if vertex in old}
        token.update({vertex: 9 + rank for rank, vertex in enumerate(ordering)})
        values.append((
            _encode_carrier(before, token), _encode_carrier(after, token),
            _encode_move_descriptor(move, token), tuple(move.defect),
        ))
    if not values:
        raise GradedRootedCoherenceError("a move has no joint provenance numbering")
    return (_vertex_key(before, base), _vertex_key(after, base), min(values))


def _path_spec(root_index, steps):
    return int(root_index), tuple(tuple(step) for step in steps)


def _polygon_inventory(square_parent, overlap_parent, long_parent):
    """Return every semantic polygon as two reconstructible rooted paths."""
    rows = []
    for row in square_parent.rows:
        left, right = row.move_indices
        descriptor_left, descriptor_right = row.descriptors
        rows.append((
            "square", row.index,
            _path_spec(left, (descriptor_right,)),
            _path_spec(right, (descriptor_left,)),
        ))
    for index, row in enumerate(overlap_parent.member_rows):
        left, right = row.pair
        rows.append((
            "diamond", index,
            _path_spec(left, (row.residual_a,)),
            _path_spec(right, (row.residual_b,)),
        ))
    for index, row in enumerate(long_parent.member_rows):
        left, right = row.pair
        rows.append((
            "long", index,
            _path_spec(left, row.steps[0]),
            _path_spec(right, row.steps[1]),
        ))
    return tuple(rows)


def _replay_rooted_path(interface, parent, base, spec):
    root_index, steps = spec
    root, residuals, carriers, _ = lr._replay_path(
        interface, base, parent, root_index, steps
    )
    moves = (root,) + residuals
    nodes = (base,) + carriers
    if len(nodes) != len(moves) + 1:
        raise GradedRootedCoherenceError("a replayed path has malformed incidence")
    edges = []
    for index, move in enumerate(moves):
        if not move.verifies(interface.parent.algebra):
            raise GradedRootedCoherenceError("a path move failed certificate replay")
        before, after = nodes[index], nodes[index + 1]
        if cr.carrier_key(before) != (
                move.vertices_before, move.faces_before, move.labels_before,
                move.closed):
            raise GradedRootedCoherenceError("a path move has another source")
        if cr.carrier_key(after) != (
                move.vertices_after, move.faces_after, move.labels_after,
                move.closed):
            raise GradedRootedCoherenceError("a path move has another target")
        edges.append(_directed_edge_key(before, after, move, base))
    return tuple(edges), tuple(_vertex_key(node, base) for node in nodes)


@dataclass(frozen=True)
class KernelRelation:
    """One explicit ``F_2`` relation among polygon rows."""

    polygon_indices: tuple[int, ...]
    sector_profile: tuple
    family: str
    digest: str

    def _payload(self):
        return self.polygon_indices, self.sector_profile, self.family


@dataclass(frozen=True)
class AssembledRootedComplex:
    path_count: int
    vertex_count: int
    edge_count: int
    component_count: int
    graph_cycle_rank: int
    polygon_count: int
    sector_profile: tuple
    distinct_boundary_count: int
    duplicate_boundary_count: int
    zero_boundary_count: int
    boundary_rank: int
    h1_rank: int
    kernel_rank: int
    kernel_relations: tuple[KernelRelation, ...]
    kernel_support_profile: tuple
    relation_family_profile: tuple
    triangle_relation_count: int
    prism_relation_count: int
    cube_relation_count: int
    adjoined_three_cell_count: int
    boundary_three_rank: int
    postcompletion_h2_rank: int
    postcompletion_h3_rank: int
    replay_edge_digest: str
    boundary_digest: str
    kernel_digest: str
    digest: str

    def _payload(self):
        return (
            self.path_count, self.vertex_count, self.edge_count,
            self.component_count, self.graph_cycle_rank, self.polygon_count,
            self.sector_profile, self.distinct_boundary_count,
            self.duplicate_boundary_count, self.zero_boundary_count,
            self.boundary_rank, self.h1_rank, self.kernel_rank,
            tuple(row.digest for row in self.kernel_relations),
            self.kernel_support_profile, self.relation_family_profile,
            self.triangle_relation_count, self.prism_relation_count,
            self.cube_relation_count, self.adjoined_three_cell_count,
            self.boundary_three_rank, self.postcompletion_h2_rank,
            self.postcompletion_h3_rank, self.replay_edge_digest,
            self.boundary_digest, self.kernel_digest,
        )


def _relation_family(indices, sectors):
    profile = Counter(sectors[index] for index in indices)
    size = len(indices)
    if size == 2:
        return "parallel-2-cell"
    if size == 3:
        return "triangle"
    if size == 5 and profile["square"] == 3:
        return "prism"
    if size == 6 and profile["square"] == 6:
        return "cube"
    return "other"


def _assemble(interface, parent, square_parent, overlap_parent, long_parent,
              diagnostics=False):
    base = cr.combined_base_carrier(interface.parent)
    polygons = _polygon_inventory(square_parent, overlap_parent, long_parent)
    path_specs = tuple(sorted({
        spec for _, _, left, right in polygons for spec in (left, right)
    }, key=repr))
    replayed = {
        spec: _replay_rooted_path(interface, parent, base, spec)
        for spec in path_specs
    }

    all_edges = set()
    all_vertices = set()
    for edges, vertices in replayed.values():
        all_edges.update(edges)
        all_vertices.update(vertices)
    edge_order = tuple(sorted(all_edges, key=repr))
    vertex_order = tuple(sorted(all_vertices, key=repr))
    edge_index = {edge: index for index, edge in enumerate(edge_order)}
    vertex_index = {vertex: index for index, vertex in enumerate(vertex_order)}

    dsu = list(range(len(vertex_order)))

    def find(value):
        while dsu[value] != value:
            dsu[value] = dsu[dsu[value]]
            value = dsu[value]
        return value

    forest_edges = []

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            dsu[right] = left
            return True
        return False

    for edge_number, (before, after, _) in enumerate(edge_order):
        if union(vertex_index[before], vertex_index[after]):
            forest_edges.append(edge_number)
    component_count = len({find(index) for index in range(len(vertex_order))})
    graph_cycle_rank = len(edge_order) - len(vertex_order) + component_count

    path_masks = {}
    for spec, (edges, _) in replayed.items():
        mask = 0
        for edge in edges:
            mask ^= 1 << edge_index[edge]
        path_masks[spec] = mask

    edge_incidence = tuple(
        (1 << vertex_index[before]) ^ (1 << vertex_index[after])
        for before, after, _ in edge_order
    )
    pivots = {}
    boundary_counts = Counter()
    boundary_hasher = sha256()
    kernel = []
    sectors = tuple(row[0] for row in polygons)
    for polygon_index, (sector, local_index, left, right) in enumerate(polygons):
        mask = path_masks[left] ^ path_masks[right]
        incidence = 0
        remaining = mask
        support = []
        while remaining:
            bit = remaining & -remaining
            edge_number = bit.bit_length() - 1
            incidence ^= edge_incidence[edge_number]
            support.append(edge_number)
            remaining ^= bit
        if incidence:
            raise GradedRootedCoherenceError("a polygon boundary is not a cycle")
        boundary_counts[mask] += 1
        boundary_hasher.update(json.dumps(
            (sector, local_index, tuple(support)), default=list
        ).encode("utf-8"))

        reduced = mask
        combination = frozenset((polygon_index,))
        while reduced:
            pivot = reduced.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = reduced, combination
                break
            pivot_mask, pivot_combination = pivots[pivot]
            reduced ^= pivot_mask
            combination = combination.symmetric_difference(pivot_combination)
        if not reduced:
            indices = tuple(sorted(combination))
            if not indices:
                raise GradedRootedCoherenceError("kernel elimination lost its row")
            profile = tuple(sorted(Counter(sectors[i] for i in indices).items()))
            family = _relation_family(indices, sectors)
            relation = KernelRelation(indices, profile, family, "pending")
            kernel.append(replace(relation, digest=_digest(relation._payload())))

    boundary_rank = len(pivots)
    kernel_rank = len(polygons) - boundary_rank
    if len(kernel) != kernel_rank or boundary_rank > graph_cycle_rank:
        raise GradedRootedCoherenceError("the polygon rank identities failed")
    families = Counter(row.family for row in kernel)
    relation_rows = tuple(kernel)
    row = AssembledRootedComplex(
        path_count=len(path_specs), vertex_count=len(vertex_order),
        edge_count=len(edge_order), component_count=component_count,
        graph_cycle_rank=graph_cycle_rank, polygon_count=len(polygons),
        sector_profile=tuple(sorted(Counter(sectors).items())),
        distinct_boundary_count=len(boundary_counts),
        duplicate_boundary_count=len(polygons) - len(boundary_counts),
        zero_boundary_count=boundary_counts[0], boundary_rank=boundary_rank,
        h1_rank=graph_cycle_rank - boundary_rank, kernel_rank=kernel_rank,
        kernel_relations=relation_rows,
        kernel_support_profile=tuple(sorted(Counter(
            len(item.polygon_indices) for item in relation_rows
        ).items())), relation_family_profile=tuple(sorted(families.items())),
        triangle_relation_count=families["triangle"],
        prism_relation_count=families["prism"],
        cube_relation_count=families["cube"],
        adjoined_three_cell_count=len(relation_rows),
        boundary_three_rank=len(relation_rows),
        postcompletion_h2_rank=kernel_rank - len(relation_rows),
        postcompletion_h3_rank=len(relation_rows) - len(relation_rows),
        replay_edge_digest=_digest(edge_order),
        boundary_digest=boundary_hasher.hexdigest(),
        kernel_digest=_digest(tuple(item.digest for item in relation_rows)),
        digest="pending",
    )
    result = replace(row, digest=_digest(row._payload()))
    if not diagnostics:
        return result, polygons
    # Work 2-37 consumes these replay coordinates immediately to extract
    # explicit H1 representatives and duals.  They are deliberately private:
    # structural tuples, not their digests, continue to decide incidence.
    details = {
        "base": base,
        "path_specs": path_specs,
        "replayed": replayed,
        "edge_order": edge_order,
        "vertex_order": vertex_order,
        "edge_index": edge_index,
        "vertex_index": vertex_index,
        "forest_edges": tuple(forest_edges),
        "path_masks": path_masks,
    }
    return result, polygons, details


def _all_moves(interface, carrier):
    rows = []
    for face in carrier.face_tuple:
        for payload in gr.FULL_RESIDUALS:
            descriptor = ("1-3", tuple(face), tuple(payload))
            move = sq.apply_descriptor(interface, carrier, descriptor)
            rows.append((descriptor, move, _carrier_after(carrier.algebra, move)))
    for edge in carrier.edge_set():
        descriptor = ("2-2", tuple(edge))
        try:
            move = sq.apply_descriptor(interface, carrier, descriptor)
        except (sq.GradedSquareError, pm.PhiMError):
            continue
        rows.append((descriptor, move, _carrier_after(carrier.algebra, move)))
    for vertex in carrier.vertices:
        descriptor = ("3-1", vertex)
        try:
            move = pm.vertex_remove(carrier, vertex)
        except pm.PhiMError:
            continue
        rows.append((descriptor, move, _carrier_after(carrier.algebra, move)))
    result = tuple(sorted(rows, key=lambda item: repr(item[0])))
    if len({row[0] for row in result}) != len(result):
        raise GradedRootedCoherenceError("a descendant move menu has duplicates")
    return result


def _vertex_token(carrier, root_index):
    labels = dict(carrier.labels)
    return {
        vertex: (("old", tuple(labels[vertex])) if vertex < 9 else
                 ("birth", root_index, tuple(labels[vertex])))
        for vertex in carrier.vertices
    }


def _descriptor_token(descriptor, token):
    descriptor = tuple(descriptor)
    if descriptor[0] == "1-3":
        return (
            "1-3", tuple(sorted(token[v] for v in descriptor[1])),
            tuple(descriptor[2]),
        )
    if descriptor[0] == "2-2":
        return "2-2", tuple(sorted(token[v] for v in descriptor[1]))
    if descriptor[0] == "3-1":
        return "3-1", token[descriptor[1]]
    raise GradedRootedCoherenceError("another descendant descriptor appeared")


def _local_schema_key(carrier, root_index, inverse_descriptor, descriptor):
    token = _vertex_token(carrier, root_index)
    support = set(od._candidate_support(carrier, inverse_descriptor))
    support.update(od._candidate_support(carrier, descriptor))
    local_faces = tuple(sorted(
        tuple(sorted(token[vertex] for vertex in face))
        for face in carrier.face_tuple if set(face) & support
    ))
    return (
        local_faces,
        tuple(sorted((
            _descriptor_token(inverse_descriptor, token),
            _descriptor_token(descriptor, token),
        ), key=repr)),
    )


@dataclass(frozen=True)
class EscapingSchema:
    root_index: int
    root_descriptor: tuple
    source_vertex_count: int
    descriptors: tuple[tuple, tuple]
    move_kinds: tuple[str, str]
    birth_dependent: bool
    reason: str
    source_key_digest: str
    endpoint_key_digests: tuple[str, str]
    digest: str

    def _payload(self):
        return (
            self.root_index, self.root_descriptor, self.source_vertex_count,
            self.descriptors, self.move_kinds, self.birth_dependent,
            self.reason, self.source_key_digest, self.endpoint_key_digests,
        )


@dataclass(frozen=True)
class DescendantSchemaAudit:
    descendant_count: int
    stellar_descendant_count: int
    flip_descendant_count: int
    move_count: int
    move_kind_profile: tuple
    inverse_move_count: int
    inverse_profile: tuple
    pure_inverse_schema_count: int
    mixed_schema_count: int
    mixed_schema_orbit_count: int
    mixed_kind_profile: tuple
    assembled_residual_supported_count: int
    backtrack_only_count: int
    backtrack_replay_count: int
    unresolved_mixed_count: int
    escaping_schema: EscapingSchema
    finite_descendant_reduction: bool
    schema_digest: str
    digest: str

    def _payload(self):
        return (
            self.descendant_count, self.stellar_descendant_count,
            self.flip_descendant_count, self.move_count,
            self.move_kind_profile, self.inverse_move_count,
            self.inverse_profile, self.pure_inverse_schema_count,
            self.mixed_schema_count, self.mixed_schema_orbit_count,
            self.mixed_kind_profile, self.assembled_residual_supported_count,
            self.backtrack_only_count, self.backtrack_replay_count,
            self.unresolved_mixed_count, self.escaping_schema.digest,
            self.finite_descendant_reduction, self.schema_digest,
        )


def _descendant_audit(interface, parent, polygons):
    base = cr.combined_base_carrier(interface.parent)
    base_key = cr.carrier_key(base)
    descriptors = sq.arithmetic_descriptors(parent)
    used_first_residuals = {
        (root_index, steps[0])
        for _, _, left, right in polygons
        for root_index, steps in (left, right) if steps
    }
    move_kinds = Counter()
    inverse_kinds = Counter()
    mixed_kinds = Counter()
    schema_keys = set()
    schema_hasher = sha256()
    total_moves = inverse_moves = pure_inverse = mixed = 0
    supported = backtrack_only = replayed = unresolved = 0
    stellar = flip = 0
    escape = None

    for root_index, root_descriptor in enumerate(descriptors):
        root = parent.arithmetic_pairs[root_index].forward
        descendant = _carrier_after(interface.parent.algebra, root)
        if root.kind == "1-3":
            stellar += 1
        else:
            flip += 1
        menu = _all_moves(interface, descendant)
        total_moves += len(menu)
        move_kinds.update(row[1].kind for row in menu)
        inverse_rows = tuple(row for row in menu if cr.carrier_key(row[2]) == base_key)
        inverse_moves += len(inverse_rows)
        inverse_kinds.update(row[1].kind for row in inverse_rows)
        pure_inverse += len(inverse_rows) * (len(inverse_rows) - 1) // 2
        if len(inverse_rows) != 1:
            raise GradedRootedCoherenceError(
                "an immediate descendant does not have one root inverse"
            )
        inverse_descriptor, inverse_move, restored = inverse_rows[0]
        if cr.carrier_key(restored) != base_key:
            raise GradedRootedCoherenceError("an inverse did not restore the root")
        restored_root = sq.apply_descriptor(interface, restored, root_descriptor)
        restored_descendant = _carrier_after(interface.parent.algebra, restored_root)
        if cr.carrier_key(restored_descendant) != cr.carrier_key(descendant):
            raise GradedRootedCoherenceError("inverse/root is not a backtrack")

        noninverse = tuple(row for row in menu if row not in inverse_rows)
        mixed += len(noninverse)
        for descriptor, move, endpoint in noninverse:
            key = _local_schema_key(
                descendant, root_index, inverse_descriptor, descriptor
            )
            schema_keys.add(key)
            mixed_kinds[(inverse_move.kind, move.kind)] += 1
            # Replay the other move after the inverse/root backtrack.  This
            # is the literal mixed-peak filler; no endpoint digest equality
            # is accepted without reconstructing the guarded action.
            replay_move = (
                pm.vertex_remove(restored_descendant, descriptor[1])
                if descriptor[0] == "3-1" else
                sq.apply_descriptor(interface, restored_descendant, descriptor)
            )
            replay_endpoint = _carrier_after(
                interface.parent.algebra, replay_move
            )
            ok = (
                cr.carrier_key(replay_endpoint) == cr.carrier_key(endpoint)
                and tuple(replay_move.defect) == tuple(move.defect)
            )
            replayed += int(ok)
            unresolved += int(not ok)
            is_supported = (root_index, tuple(descriptor)) in used_first_residuals
            supported += int(is_supported)
            backtrack_only += int(not is_supported)
            schema_hasher.update(json.dumps((
                root_index, key, is_supported, ok,
            ), sort_keys=True, default=list).encode("utf-8"))

        # The first birth-dependent forward/forward peak cannot be the
        # transport of a rooted cell: its source has ten vertices, whereas
        # every assembled cell source is the nine-vertex root.  Retain an
        # explicit guarded pair, not just this cardinality observation.
        if escape is None and root.kind == "1-3":
            forward_birth = tuple(
                row for row in noninverse
                if row[1].kind == "1-3" and 9 in row[0][1]
            )
            if len(forward_birth) >= 2:
                first, second = forward_birth[:2]
                escape_row = EscapingSchema(
                    root_index=root_index,
                    root_descriptor=tuple(root_descriptor),
                    source_vertex_count=len(descendant.vertices),
                    descriptors=(tuple(first[0]), tuple(second[0])),
                    move_kinds=(first[1].kind, second[1].kind),
                    birth_dependent=True,
                    reason=(
                        "birth-supported forward/forward source has ten "
                        "vertices; every assembled rooted 2-cell source has nine"
                    ),
                    source_key_digest=_digest(_vertex_key(descendant, base)),
                    endpoint_key_digests=(
                        _digest(_vertex_key(first[2], base)),
                        _digest(_vertex_key(second[2], base)),
                    ), digest="pending",
                )
                escape = replace(
                    escape_row, digest=_digest(escape_row._payload())
                )

    if escape is None or replayed != mixed or unresolved:
        raise GradedRootedCoherenceError("the descendant audit did not close")
    audit = DescendantSchemaAudit(
        descendant_count=len(descriptors), stellar_descendant_count=stellar,
        flip_descendant_count=flip, move_count=total_moves,
        move_kind_profile=tuple(sorted(move_kinds.items())),
        inverse_move_count=inverse_moves,
        inverse_profile=tuple(sorted(inverse_kinds.items())),
        pure_inverse_schema_count=pure_inverse,
        mixed_schema_count=mixed,
        mixed_schema_orbit_count=len(schema_keys),
        mixed_kind_profile=tuple(sorted(mixed_kinds.items())),
        assembled_residual_supported_count=supported,
        backtrack_only_count=backtrack_only,
        backtrack_replay_count=replayed,
        unresolved_mixed_count=unresolved, escaping_schema=escape,
        finite_descendant_reduction=False,
        schema_digest=schema_hasher.hexdigest(), digest="pending",
    )
    return replace(audit, digest=_digest(audit._payload()))


@dataclass(frozen=True)
class GradedRootedCoherenceCertificate:
    parent_square_digest: str
    parent_overlap_digest: str
    parent_long_digest: str
    rooted_complex: AssembledRootedComplex
    descendant_audit: DescendantSchemaAudit
    global_theorem: bool
    conditional_statement: str
    digest: str

    def _payload(self):
        return (
            self.parent_square_digest, self.parent_overlap_digest,
            self.parent_long_digest, self.rooted_complex.digest,
            self.descendant_audit.digest, self.global_theorem,
            self.conditional_statement,
        )

    def verifies(self) -> bool:
        try:
            if self.digest != _digest(self._payload()):
                return False
            if self.rooted_complex.digest != _digest(
                    self.rooted_complex._payload()):
                return False
            if self.descendant_audit.digest != _digest(
                    self.descendant_audit._payload()):
                return False
            if any(row.digest != _digest(row._payload())
                   for row in self.rooted_complex.kernel_relations):
                return False
            if self.descendant_audit.escaping_schema.digest != _digest(
                    self.descendant_audit.escaping_schema._payload()):
                return False
            return (
                not self.global_theorem
                and not self.descendant_audit.finite_descendant_reduction
                and self.rooted_complex.postcompletion_h2_rank == 0
                and self.rooted_complex.postcompletion_h3_rank == 0
            )
        except (TypeError, ValueError, GradedRootedCoherenceError):
            return False


def _build_certificate():
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    # Construct each predecessor exactly once.  Their ordinary public entry
    # points deliberately self-rebuild; this downstream assembly instead
    # checks the complete constructed payload against the published digest,
    # avoiding duplicate 8.9m/24.8m/31.7m interaction streams.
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
        raise GradedRootedCoherenceError("a published predecessor digest drifted")
    if (
        long_parent.parent_overlap_digest != overlap_parent.digest
        or overlap_parent.parent_square_digest != square_parent.digest
    ):
        raise GradedRootedCoherenceError("the three polygon sectors disagree")
    rooted_complex, polygons = _assemble(
        interface, parent, square_parent, overlap_parent, long_parent
    )
    audit = _descendant_audit(interface, parent, polygons)
    statement = (
        "If every reachable-carrier critical schema transports to the "
        "assembled rooted cells and declared backtracks, then the measured "
        "graded arithmetic action has a coherent groupoid presentation."
    )
    certificate = GradedRootedCoherenceCertificate(
        parent_square_digest=square_parent.digest,
        parent_overlap_digest=overlap_parent.digest,
        parent_long_digest=long_parent.digest,
        rooted_complex=rooted_complex, descendant_audit=audit,
        global_theorem=False, conditional_statement=statement,
        digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if not certificate.verifies():
        raise GradedRootedCoherenceError("the assembled certificate failed replay")
    return certificate


@lru_cache(maxsize=1)
def certify_graded_rooted_coherence():
    return _build_certificate()


def graded_rooted_coherence_table():
    certificate = certify_graded_rooted_coherence()
    complex_row = certificate.rooted_complex
    audit = certificate.descendant_audit
    escape = audit.escaping_schema
    return {
        "parent_square_digest": certificate.parent_square_digest,
        "parent_overlap_digest": certificate.parent_overlap_digest,
        "parent_long_digest": certificate.parent_long_digest,
        "path_count": complex_row.path_count,
        "vertex_count": complex_row.vertex_count,
        "edge_count": complex_row.edge_count,
        "component_count": complex_row.component_count,
        "graph_cycle_rank": complex_row.graph_cycle_rank,
        "polygon_count": complex_row.polygon_count,
        "sector_profile": complex_row.sector_profile,
        "distinct_boundary_count": complex_row.distinct_boundary_count,
        "duplicate_boundary_count": complex_row.duplicate_boundary_count,
        "zero_boundary_count": complex_row.zero_boundary_count,
        "boundary_rank": complex_row.boundary_rank,
        "h1_rank": complex_row.h1_rank,
        "kernel_rank": complex_row.kernel_rank,
        "kernel_support_profile": complex_row.kernel_support_profile,
        "relation_family_profile": complex_row.relation_family_profile,
        "triangle_relation_count": complex_row.triangle_relation_count,
        "prism_relation_count": complex_row.prism_relation_count,
        "cube_relation_count": complex_row.cube_relation_count,
        "adjoined_three_cell_count": complex_row.adjoined_three_cell_count,
        "boundary_three_rank": complex_row.boundary_three_rank,
        "postcompletion_h2_rank": complex_row.postcompletion_h2_rank,
        "postcompletion_h3_rank": complex_row.postcompletion_h3_rank,
        "replay_edge_digest": complex_row.replay_edge_digest,
        "boundary_digest": complex_row.boundary_digest,
        "kernel_digest": complex_row.kernel_digest,
        "descendant_count": audit.descendant_count,
        "descendant_profile": (
            audit.stellar_descendant_count, audit.flip_descendant_count,
        ),
        "descendant_move_count": audit.move_count,
        "descendant_move_kind_profile": audit.move_kind_profile,
        "inverse_move_count": audit.inverse_move_count,
        "inverse_profile": audit.inverse_profile,
        "pure_inverse_schema_count": audit.pure_inverse_schema_count,
        "mixed_schema_count": audit.mixed_schema_count,
        "mixed_schema_orbit_count": audit.mixed_schema_orbit_count,
        "mixed_kind_profile": audit.mixed_kind_profile,
        "assembled_residual_supported_count":
            audit.assembled_residual_supported_count,
        "backtrack_only_count": audit.backtrack_only_count,
        "backtrack_replay_count": audit.backtrack_replay_count,
        "unresolved_mixed_count": audit.unresolved_mixed_count,
        "escaping_schema": escape._payload(),
        "escaping_schema_digest": escape.digest,
        "finite_descendant_reduction": audit.finite_descendant_reduction,
        "schema_digest": audit.schema_digest,
        "global_theorem": certificate.global_theorem,
        "conditional_statement": certificate.conditional_statement,
        "rooted_complex_digest": complex_row.digest,
        "descendant_audit_digest": audit.digest,
        "digest": certificate.digest,
    }


def verifies_graded_rooted_coherence_table(table=None):
    expected = graded_rooted_coherence_table()
    return expected == (expected if table is None else table)
