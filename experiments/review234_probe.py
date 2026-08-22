"""Independent read-only review of Experiment 234.

The probe does not call the long-resolution search, closure, lift,
interaction, or path-complex builders.  It replays retained paths through
public guarded constructors, reconstructs every semantic polygon, recomputes
all lift and interaction streams, and rebuilds the representative boundary
matrix with local helpers.
"""

import ast
from collections import Counter
from dataclasses import replace
from hashlib import sha256
from itertools import permutations
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import graded_long_resolutions as lr
from apoly import graded_overlap_diamonds as od
from apoly import phi_m as pm


def finding(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"REVIEW FAILED: {label} {detail}")
    print(f"review ok - {label}{(' - ' + detail) if detail else ''}")


def digest(value):
    return sha256(
        json.dumps(value, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def carrier_after(algebra, move):
    return pm.CupCarrier(
        algebra, move.name + "'", move.vertices_after, move.faces_after,
        move.labels_after, move.closed,
    )


def payload(carrier):
    return tuple(carrier.algebra.payload(carrier.phi_m()))


def xor4(*values):
    result = [0, 0, 0, 0]
    for value in values:
        result = [left ^ right for left, right in zip(result, value)]
    return tuple(result)


def raw_provenance(carrier, old_vertices):
    old = set(old_vertices)
    born = tuple(sorted(set(carrier.vertices) - old))
    values = []
    for ordering in permutations(born):
        token = {vertex: vertex for vertex in set(carrier.vertices) & old}
        token.update({vertex: 9 + rank
                      for rank, vertex in enumerate(ordering)})
        faces = tuple(sorted(
            tuple(sorted(token[vertex] for vertex in face))
            for face in carrier.face_tuple
        ))
        labels = tuple(sorted(
            (token[vertex], tuple(label))
            for vertex, label in carrier.labels
        ))
        values.append((faces, labels))
    return min(values)


def raw_endpoint_map(left, right, old_vertices):
    old = set(old_vertices)
    surviving = old & set(left.vertices)
    if surviving != old & set(right.vertices):
        raise AssertionError("different surviving old vertices")
    born_left = tuple(sorted(set(left.vertices) - old))
    born_right = tuple(sorted(set(right.vertices) - old))
    candidates = []
    for order in permutations(born_right):
        mapping = {vertex: vertex for vertex in surviving}
        mapping.update(zip(born_left, order))
        if set(mapping) != set(left.vertices):
            continue
        faces = tuple(sorted(
            pm.canonical_face(tuple(mapping[vertex] for vertex in face))
            for face in left.face_tuple
        ))
        labels_l, labels_r = dict(left.labels), dict(right.labels)
        if faces == right.face_tuple and all(
                tuple(labels_l[vertex])
                == tuple(labels_r[mapping[vertex]])
                for vertex in left.vertices):
            candidates.append(tuple(mapping[vertex]
                                    for vertex in left.vertices))
    if not candidates:
        raise AssertionError("no raw labelled endpoint map")
    return min(candidates)


def raw_branch(interface, parent, base, root_index, steps):
    root = parent.arithmetic_pairs[root_index].forward
    current = carrier_after(interface.parent.algebra, root)
    moves = []
    carriers = [current]
    phis = [payload(current)]
    for descriptor in steps:
        move = od._apply_residual(interface, current, descriptor)
        current = carrier_after(interface.parent.algebra, move)
        moves.append(move)
        carriers.append(current)
        phis.append(payload(current))
    return root, tuple(moves), tuple(carriers), tuple(phis)


def raw_transport_steps(steps, member):
    births = {vertex: vertex for vertex in range(9, 16)}
    return tuple(
        od._transport_descriptor(step, member.vertex_map, birth_map=births)
        for step in steps
    )


def gamma_masks(interface):
    return tuple(
        sum(bit << index for index, bit in enumerate(cocycle))
        for cocycle in interface.parent.dual_cocycles.cocycles
    )


def raw_class(interface, masks, gammas):
    if masks[0] == 0:
        h2 = 0
    elif masks[0] == interface.fundamental_mask:
        h2 = 1
    else:
        raise AssertionError("a raw replay left the two-cycle factor")
    return (
        h2,
        (masks[1] & gammas[0]).bit_count() & 1,
        (masks[1] & gammas[1]).bit_count() & 1,
        masks[2].bit_count() & 1,
    )


def raw_rules(interface):
    return tuple(
        (0, index, (0, 0, mask))
        for index, mask in enumerate(interface.zero_boundary_masks)
    ) + tuple(
        (1, index, (0, mask, 0))
        for index, mask in enumerate(interface.one_boundary_masks)
    )


def raw_path_complex(interface, parent, rows):
    base = cr.combined_base_carrier(interface.parent)
    source = raw_provenance(base, base.vertices)
    paths = {}
    edges = set()
    vertices = {source}
    for orbit in rows:
        roots = tuple(parent.arithmetic_pairs[index].forward.digest
                      for index in orbit.representative_pair)
        for stratum in orbit.strata:
            for side, branch_paths in enumerate(
                    (stratum.paths_a, stratum.paths_b)):
                for path in branch_paths:
                    nodes = (source,) + path.node_keys
                    moves = (roots[side],) + path.move_digests
                    path_edges = tuple(
                        (nodes[index], nodes[index + 1], moves[index])
                        for index in range(len(moves))
                    )
                    paths[(orbit.index, side, path.digest)] = path_edges
                    edges.update(path_edges)
                    vertices.update(nodes)
    edge_order = tuple(sorted(edges, key=repr))
    vertex_order = tuple(sorted(vertices, key=repr))
    edge_index = {edge: index for index, edge in enumerate(edge_order)}
    vertex_index = {vertex: index for index, vertex in enumerate(vertex_order)}
    dsu = list(range(len(vertex_order)))

    def root(value):
        while dsu[value] != value:
            dsu[value] = dsu[dsu[value]]
            value = dsu[value]
        return value

    for before, after, _ in edge_order:
        left, right = root(vertex_index[before]), root(vertex_index[after])
        if left != right:
            dsu[right] = left
    components = len({root(index) for index in range(len(vertex_order))})
    graph_cycles = len(edge_order) - len(vertex_order) + components
    path_masks = {}
    for key, path_edges in paths.items():
        mask = 0
        for edge in path_edges:
            mask ^= 1 << edge_index[edge]
        path_masks[key] = mask
    boundary_counts = Counter()
    pivots = {}
    count = 0
    hasher = sha256()
    for orbit in rows:
        for stratum in orbit.strata:
            for path_a in stratum.paths_a:
                for path_b in stratum.paths_b:
                    mask = (path_masks[(orbit.index, 0, path_a.digest)]
                            ^ path_masks[(orbit.index, 1, path_b.digest)])
                    support = []
                    remaining = mask
                    while remaining:
                        bit = remaining & -remaining
                        support.append(bit.bit_length() - 1)
                        remaining ^= bit
                    count += 1
                    boundary_counts[mask] += 1
                    hasher.update(json.dumps((
                        orbit.index, stratum.index, path_a.digest,
                        path_b.digest, tuple(support),
                    ), sort_keys=True, default=list).encode("utf-8"))
                    reduced = mask
                    while reduced:
                        pivot = reduced.bit_length() - 1
                        if pivot in pivots:
                            reduced ^= pivots[pivot]
                        else:
                            pivots[pivot] = reduced
                            break
    rank = len(pivots)
    return (
        len(vertex_order), len(edge_order), components, graph_cycles,
        count, len(boundary_counts), count - len(boundary_counts),
        boundary_counts[0], rank, graph_cycles - rank, count - rank,
        tuple(sorted(Counter(boundary_counts.values()).items())),
        digest(edge_order), hasher.hexdigest(),
    )


def main():
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    certificate = lr.certify_graded_long_resolutions()
    overlap = lr._pinned_overlap_parent(interface)
    base = cr.combined_base_carrier(interface.parent)
    predecessor = tuple(row for row in overlap.orbit_rows if not row.templates)
    finding("R1 exact predecessor and two-tier scope reproduced",
            len(predecessor) == len(certificate.orbit_rows) == 138
            and sum(len(row.members) for row in predecessor) == 3105
            and all(row.allowed_old == row.union_support
                    for row in certificate.orbit_rows if row.tier == "exact")
            and all(row.allowed_old == lr._one_ring(base, row.union_support)
                    for row in certificate.orbit_rows
                    if row.tier == "one_ring"))

    representative_paths = 0
    for orbit in certificate.orbit_rows:
        for stratum in orbit.strata:
            finals = []
            for side, branch_paths in enumerate(
                    (stratum.paths_a, stratum.paths_b)):
                root_index = orbit.representative_pair[side]
                final_side = []
                for path in branch_paths:
                    root, moves, carriers, phis = raw_branch(
                        interface, parent, base, root_index, path.steps
                    )
                    if not (
                        path.move_digests
                        == tuple(move.digest for move in moves)
                        and path.move_defects
                        == tuple(tuple(move.defect) for move in moves)
                        and path.node_keys
                        == tuple(raw_provenance(carrier, base.vertices)
                                 for carrier in carriers)
                        and path.node_phis == phis
                        and path.digest == digest(path._payload())
                    ):
                        raise AssertionError("a representative path disagreed")
                    final_side.append(carriers[-1])
                    representative_paths += 1
                finals.append(final_side)
            left, right = finals[0][0], finals[1][0]
            defects_a = (tuple(parent.arithmetic_pairs[
                orbit.representative_pair[0]].forward.defect),)
            defects_a += stratum.canonical_a.move_defects
            defects_b = (tuple(parent.arithmetic_pairs[
                orbit.representative_pair[1]].forward.defect),)
            defects_b += stratum.canonical_b.move_defects
            if not (
                raw_endpoint_map(left, right, base.vertices)
                == stratum.endpoint_map
                and xor4(*defects_a) == xor4(*defects_b)
                == stratum.total_defect
            ):
                raise AssertionError("a representative meeting disagreed")
    finding("R2 every retained representative path replayed publicly",
            representative_paths > 0,
            f"{representative_paths} promoted branch presentations")

    member_by_key = {
        (row.orbit_index, row.stratum_index, row.path_pair_index,
         row.pair): row
        for row in certificate.member_rows
    }
    raw_member_rows = []
    for orbit in certificate.orbit_rows:
        for stratum in orbit.strata:
            path_pairs = tuple(
                (path_a, path_b) for path_a in stratum.paths_a
                for path_b in stratum.paths_b
            )
            for path_pair_index, (path_a, path_b) in enumerate(path_pairs):
                for member in orbit.members:
                    stored = member_by_key[
                        (orbit.index, stratum.index, path_pair_index,
                         member.pair)
                    ]
                    transported = tuple(
                        raw_transport_steps(steps, member)
                        for steps in (path_a.steps, path_b.steps)
                    )
                    steps = (transported[::-1]
                             if member.swapped else transported)
                    branches = tuple(
                        raw_branch(
                            interface, parent, base, root_index, side_steps
                        )
                        for root_index, side_steps in zip(member.pair, steps)
                    )
                    finals = tuple(branch[2][-1] for branch in branches)
                    defects = tuple(
                        (tuple(branch[0].defect),)
                        + tuple(tuple(move.defect) for move in branch[1])
                        for branch in branches
                    )
                    if not (
                        stored.steps == steps
                        and stored.representative_path_digests
                        == (path_a.digest, path_b.digest)
                        and stored.endpoint_map
                        == raw_endpoint_map(
                            finals[0], finals[1], base.vertices
                        )
                        and stored.branch_move_digests == tuple(
                            (branch[0].digest,)
                            + tuple(move.digest for move in branch[1])
                            for branch in branches
                        )
                        and stored.branch_defects == defects
                        and stored.total_defect
                        == xor4(*defects[0]) == xor4(*defects[1])
                        and stored.phi_paths == tuple(
                            (payload(base),) + branch[3]
                            for branch in branches
                        )
                    ):
                        raise AssertionError("a semantic polygon disagreed")
                    raw_member_rows.append(stored)
    finding("R3 every semantic-label polygon reconstructed independently",
            len(raw_member_rows) == certificate.member_polygon_count)

    gammas = gamma_masks(interface)
    starts = tuple(
        gr.canonical_cycle(interface, xor4(residual, payload(base)))
        for residual in gr.FULL_RESIDUALS
    )
    lift_count = 0
    for row in raw_member_rows:
        transport = gr.pd_transport_cycle(interface, row.total_defect)
        witnesses = []
        for residual, start in zip(gr.FULL_RESIDUALS, starts):
            endpoint = start.xor(transport)
            if xor4(raw_class(interface, endpoint.as_tuple(), gammas),
                    row.phi_paths[0][-1]) != residual:
                raise AssertionError("a raw lift changed residual")
            witnesses.append((
                residual, start.as_tuple(), endpoint.as_tuple(),
                endpoint.as_tuple(), (), (), True,
            ))
            lift_count += 1
        if digest(tuple(witnesses)) != row.lift_digest:
            raise AssertionError("a raw lift digest disagreed")
    finding("R4 every sixteen-residual lift digest rebuilt independently",
            lift_count == certificate.member_lift_count)

    rules = raw_rules(interface)
    transports = {
        defect: gr.pd_transport_cycle(interface, defect).as_tuple()
        for defect in gr.FULL_RESIDUALS
    }
    interaction_count = joined = 0
    type_counts = Counter()
    hasher = sha256()
    for row in raw_member_rows:
        for residual_index, (residual, start) in enumerate(
                zip(gr.FULL_RESIDUALS, starts)):
            endpoints = []
            ok = True
            for defects, phis in zip(row.branch_defects, row.phi_paths):
                masks = start.as_tuple()
                ok = ok and (
                    xor4(raw_class(interface, masks, gammas), phis[0])
                    == residual
                )
                for defect, phi in zip(defects, phis[1:]):
                    masks = tuple(left ^ right for left, right
                                  in zip(masks, transports[defect]))
                    ok = ok and (
                        xor4(raw_class(interface, masks, gammas), phi)
                        == residual
                    )
                endpoints.append(masks)
            ok = ok and endpoints[0] == endpoints[1]
            for degree, rule_index, rule in rules:
                interaction_count += 1
                type_counts[(degree,)] += 1
                final = tuple(left ^ right for left, right
                              in zip(endpoints[0], rule))
                rule_ok = raw_class(interface, rule, gammas) == (0, 0, 0, 0)
                joined += int(ok and rule_ok)
                hasher.update(json.dumps((
                    row.orbit_index, row.stratum_index, row.path_pair_index,
                    row.pair,
                    residual_index, degree, rule_index, final,
                    ok and rule_ok,
                ), sort_keys=True, default=list).encode("utf-8"))
    finding("R5 every homological interaction recomputed with raw masks",
            interaction_count == joined == certificate.interaction_count
            and tuple(sorted(type_counts.items()))
            == certificate.interaction_type_profile
            and hasher.hexdigest() == certificate.interaction_digest,
            hasher.hexdigest())

    complex_payload = raw_path_complex(
        interface, parent, certificate.orbit_rows
    )
    finding("R6 path graph, boundary rank, H1 and higher kernel reproduced",
            complex_payload == certificate.path_complex._payload())

    honest = certificate.member_rows[0]
    orbit = certificate.orbit_rows[honest.orbit_index]
    forged_total = (
        honest.total_defect[0] ^ 1,
        honest.total_defect[1], honest.total_defect[2],
        honest.total_defect[3],
    )
    forged = replace(honest, total_defect=forged_total, digest="pending")
    forged = replace(forged, digest=digest(forged._payload()))
    source_path = os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "graded_long_resolutions.py")
    with open(source_path, encoding="utf-8") as handle:
        source = handle.read()
    imports = {
        alias.name for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.ImportFrom) and node.module == "apoly"
        for alias in node.names
    }
    finding("R7 re-sealed telescope forgery and source boundary",
            not forged.verifies(interface, parent, orbit)
            and imports == {"combined_rewrite", "graded_combined_rewrite",
                            "graded_overlap_diamonds", "phi_m"}
            and "no completeness of higher coherence is claimed" in source
            and "global confluence" in source)

    print("PASS: independent review234, seven findings")


if __name__ == "__main__":
    main()
