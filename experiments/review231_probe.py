"""Independent read-only probe for Work 2-32 / Experiment 231."""

import ast
from dataclasses import replace
from hashlib import sha256
import json
import os
import sys
from itertools import combinations, product

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import homology_rewrite as hr
from apoly import phi_m as pm


def finding(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"REVIEW FAILED: {label} {detail}")
    print(f"review ok - {label}{(' - ' + detail) if detail else ''}")


def digest(payload):
    return sha256(
        json.dumps(payload, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def mask(vector):
    out = 0
    for index, bit in enumerate(vector):
        if bit:
            out |= 1 << index
    return out


def xor4(left, right):
    return tuple(a ^ b for a, b in zip(left, right))


def raw_canonical(interface, coordinates):
    return (
        interface.fundamental_mask if coordinates[0] else 0,
        interface.parent.canonical_mask((coordinates[1], coordinates[2])),
        1 if coordinates[3] else 0,
    )


def raw_transport(interface, payload):
    c2 = interface.fundamental_mask if payload[0] else 0
    c1 = 0
    if payload[1]:
        c1 ^= mask(interface.parent.duality.pd_beta)
    if payload[2]:
        c1 ^= mask(interface.parent.duality.pd_alpha)
    c0 = interface.point_mask if payload[3] else 0
    return (c2, c1, c0)


def raw_class(interface, state, gamma_masks):
    c2, c1, c0 = state
    if c2 not in (0, interface.fundamental_mask):
        raise AssertionError("unexpected 2-cycle")
    return (
        int(bool(c2)),
        (c1 & gamma_masks[0]).bit_count() & 1,
        (c1 & gamma_masks[1]).bit_count() & 1,
        c0.bit_count() & 1,
    )


def move_carrier(algebra, move, after):
    if after:
        return pm.CupCarrier(
            algebra, "review-after", move.vertices_after, move.faces_after,
            move.labels_after, move.closed,
        )
    return pm.CupCarrier(
        algebra, "review-before", move.vertices_before, move.faces_before,
        move.labels_before, move.closed,
    )


def main():
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    certificate = gr.certify_graded_combined()
    fixture = interface.parent.fixture

    # R1: enumerate the entire 0-chain rewrite system without the new module
    # helpers, including transitions, all peaks and BFS components.
    vertex_index = {vertex: index for index, vertex in enumerate(fixture.vertices)}
    zero_masks = tuple(
        (1 << vertex_index[left]) | (1 << vertex_index[right])
        for left, right in fixture.edges
    )
    transitions = involutions = peaks = joined = 0
    for state in range(512):
        for boundary in zero_masks:
            transitions += 1
            involutions += int(state ^ boundary ^ boundary == state)
        for first, second in combinations(zero_masks, 2):
            peaks += 1
            joined += int(state ^ first ^ second == state ^ second ^ first)
    unseen = set(range(512))
    sizes = []
    minima = []
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        stack = [seed]
        members = []
        while stack:
            state = stack.pop()
            members.append(state)
            for boundary in zero_masks:
                neighbor = state ^ boundary
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        sizes.append(len(members))
        minima.append(min(members))
    finding(
        "R1 independent exhaustive zero-chain system",
        (transitions, involutions, peaks, joined)
        == (13824, 13824, 179712, 179712)
        and sorted(sizes) == [256, 256] and sorted(minima) == [0, 1],
        "512 states / 27 rules / two parity components",
    )

    # R2: reconstruct all sixteen PD chains from raw frozen cap data and
    # classify them by raw parity pairings.
    gamma_masks = tuple(mask(gamma)
                        for gamma in interface.parent.dual_cocycles.cocycles)
    pd_table = {
        payload: raw_class(interface, raw_transport(interface, payload), gamma_masks)
        for payload in product((0, 1), repeat=4)
    }
    finding(
        "R2 complete raw Poincare-dual table",
        all(payload == coordinates for payload, coordinates in pd_table.items()),
        "all 16 ring payloads map to their PD-aligned homology class",
    )

    # R3: derive the factor and product sizes from the frozen boundary ranks.
    h2_dimension = len(fixture.triangles) - interface.parent.homology.rank_d2
    h1_cycle_dimension = len(fixture.edges) - interface.parent.homology.rank_d1
    full_states = (1 << h2_dimension) * (1 << h1_cycle_dimension) * 512
    component_size = 1 * (1 << interface.parent.homology.rank_d2) * 256
    finding(
        "R3 independent factorized 2^29 accounting",
        (h2_dimension, h1_cycle_dimension) == (1, 19)
        and full_states == 536870912
        and 16 * component_size == full_states
        and component_size == 33554432,
    )

    # R4: replay every recorded normalization by raw edge/face XOR, bypassing
    # both witness verifiers.
    one_masks = hr.boundary_masks(fixture)
    zero_nonempty = one_nonempty = 0
    for witness in certificate.witnesses:
        running0 = witness.transported.c0_mask
        zero_nonempty += int(bool(witness.zero_witness.edges))
        for edge in witness.zero_witness.edges:
            running0 ^= zero_masks[edge]
        running1 = witness.transported.c1_mask
        one_nonempty += int(bool(witness.one_witness.faces))
        for face in witness.one_witness.faces:
            running1 ^= one_masks[face]
        if (running0 != witness.target.c0_mask
                or running1 != witness.target.c1_mask
                or witness.transported.c2_mask != witness.target.c2_mask):
            raise AssertionError("a raw graded normalization failed")
    finding(
        "R4 all 10,080 graded witnesses replayed independently",
        (zero_nonempty, one_nonempty) == (4928, 5120),
        "degree-2 equality on every row",
    )

    # R5: independently BFS the declared arithmetic quotient.
    adjacency = {
        (carrier, residual): set()
        for carrier in range(316) for residual in product((0, 1), repeat=4)
    }
    edge_count = 0
    for pair in parent.arithmetic_pairs:
        endpoint = pair.index + 1
        for residual in product((0, 1), repeat=4):
            left, right = (0, residual), (endpoint, residual)
            adjacency[left].add(right)
            adjacency[right].add(left)
            edge_count += 1
    unseen = set(adjacency)
    components = []
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        stack = [seed]
        members = []
        while stack:
            node = stack.pop()
            members.append(node)
            for neighbor in adjacency[node]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        components.append(members)
    finding(
        "R5 independent sixteen-component quotient",
        len(adjacency) == 5056 and edge_count == 5040
        and len(components) == 16
        and sorted(len(component) for component in components) == [316] * 16
        and all(len({node[1] for node in component}) == 1
                for component in components),
    )

    # R6: recompute every arithmetic/homological mixed peak from raw masks,
    # raw carriers, and raw class parity.  No graded peak helper is called.
    rules = (
        tuple((0, index, (0, 0, boundary))
              for index, boundary in enumerate(zero_masks))
        + tuple((1, index, (0, boundary, 0))
                for index, boundary in enumerate(one_masks))
    )
    mixed = joined = 0
    for pair in parent.arithmetic_pairs:
        for move in (pair.forward, pair.reverse):
            before = move_carrier(interface.parent.algebra, move, False)
            after = move_carrier(interface.parent.algebra, move, True)
            phi_before = tuple(before.algebra.payload(before.phi_m()))
            phi_after = tuple(after.algebra.payload(after.phi_m()))
            transport = raw_transport(interface, tuple(move.defect))
            for residual in product((0, 1), repeat=4):
                start = raw_canonical(interface, xor4(residual, phi_before))
                for _, _, rule in rules:
                    mixed += 1
                    left = tuple(a ^ b ^ c for a, b, c in zip(start, rule, transport))
                    right = tuple(a ^ b ^ c for a, b, c in zip(start, transport, rule))
                    endpoint_residual = xor4(
                        raw_class(interface, left, gamma_masks), phi_after
                    )
                    joined += int(left == right and endpoint_residual == residual)
    finding(
        "R6 all mixed peaks independently recomputed",
        mixed == joined == 453600,
        "raw masks and parity classes only",
    )

    # R7: independently explain the two nontrivial witness counts from full
    # defect data and raw PD-versus-canonical differences.
    zero_active = one_active = 0
    for pair in parent.arithmetic_pairs:
        for move in (pair.forward, pair.reverse):
            payload = tuple(move.defect)
            transport = raw_transport(interface, payload)
            canonical = raw_canonical(interface, payload)
            zero_active += int(transport[2] != canonical[2])
            one_active += int(transport[1] != canonical[1])
    finding(
        "R7 normalization counts derive from oriented defects",
        (zero_active * 16, one_active * 16) == (4928, 5120),
    )

    # R8: independent re-seal plus source/nonclaim audit.
    honest = next(w for w in certificate.witnesses if w.zero_witness.edges)
    bad_zero = replace(honest.zero_witness,
                       end_mask=honest.zero_witness.end_mask ^ 1)
    forged = replace(honest, zero_witness=bad_zero, digest="pending")
    forged = replace(forged, digest=digest(forged._payload()))
    source_path = os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "graded_combined_rewrite.py")
    with open(source_path, encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source)
    imports = {
        alias.name
        for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
        and node.module == "apoly" for alias in node.names
    }
    finding(
        "R8 re-sealed forgery and source boundary",
        forged != honest and not forged.verifies(interface, parent)
        and imports == {"combined_rewrite", "homology_labels",
                        "homology_rewrite", "phi_m"}
        and "Arithmetic/arithmetic peaks remain outside" in source,
    )

    print("PASS: independent review231, eight findings")


if __name__ == "__main__":
    main()
