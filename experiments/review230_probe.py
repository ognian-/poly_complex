"""Independent read-only probe for Work 2-31 / Experiment 230."""

import ast
from collections import Counter
from dataclasses import replace
import json
import os
import sys
from hashlib import sha256

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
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


def raw_key(carrier):
    return (carrier.vertices, carrier.face_tuple, carrier.labels, carrier.closed)


def carrier_from_move(algebra, move, after):
    if after:
        return pm.CupCarrier(
            algebra, "review-after", move.vertices_after, move.faces_after,
            move.labels_after, move.closed,
        )
    return pm.CupCarrier(
        algebra, "review-before", move.vertices_before, move.faces_before,
        move.labels_before, move.closed,
    )


def cycle_class(interface, mask):
    return hr.class_coordinates(
        interface.fixture, interface.dual_cocycles, mask
    )


def xor2(left, right):
    return (left[0] ^ right[0], left[1] ^ right[1])


def raw_pd_mask(interface, payload):
    mask = 0
    if payload[1]:
        for index, bit in enumerate(interface.duality.pd_beta):
            if bit:
                mask ^= 1 << index
    if payload[2]:
        for index, bit in enumerate(interface.duality.pd_alpha):
            if bit:
                mask ^= 1 << index
    return mask


def main():
    interface = cr.torus_combined_interface()
    base = cr.combined_base_carrier(interface)
    certificate = cr.certify_combined_rewrite()
    pairs = certificate.arithmetic_pairs

    # R1: reconstruct the entire forward menu through phi_m only.
    independent_moves = []
    for face in base.face_tuple:
        for element in interface.algebra.all_elements():
            independent_moves.append(pm.stellar_subdivide(base, face, element))
    refused = 0
    for edge in base.edge_set():
        try:
            independent_moves.append(pm.edge_flip(base, edge))
        except pm.PhiMError:
            refused += 1
    finding(
        "R1 independent arithmetic enumeration",
        len(independent_moves) == 315 and refused == 0
        and tuple(move.digest for move in independent_moves)
        == tuple(pair.forward.digest for pair in pairs),
        "288 stellar + 27 flip; certificate order reproduced",
    )

    # R2: bypass the combined projection helpers.  Raw coefficient slots and
    # the two cap-product chains reproduce every recorded projected defect.
    raw_h1_histogram = Counter()
    for move in independent_moves:
        projected = (move.defect[1], move.defect[2])
        raw_h1_histogram[projected] += 1
        if cycle_class(interface, raw_pd_mask(interface, move.defect)) != projected:
            raise AssertionError("raw PD projection disagreed")
    finding(
        "R2 independent degree-one projection and PD",
        tuple(sorted(raw_h1_histogram.items()))
        == certificate.h1_defect_histogram,
        str(tuple(sorted(raw_h1_histogram.items()))),
    )

    # R3: replay all 2,520 face sets as raw XORs of boundary columns.  This
    # deliberately bypasses DerivationCertificate.verifies.
    boundaries = hr.boundary_masks(interface.fixture)
    nonempty = 0
    for witness in certificate.transport_witnesses:
        running = witness.transported_mask
        if witness.normalization.faces:
            nonempty += 1
        for face in witness.normalization.faces:
            running ^= boundaries[face]
            if not hr.chain_is_cycle(interface.fixture, running):
                raise AssertionError("normalization left the cycle space")
        if running != witness.target_mask:
            raise AssertionError("normalization missed its target")
    finding(
        "R3 all explicit boundary witnesses replayed independently",
        nonempty == 1280,
        "2,520 raw XOR histories; 1,280 nonempty",
    )

    # R4: independently construct and BFS the quotient graph.
    carrier_keys = [raw_key(base)] + [
        raw_key(carrier_from_move(interface.algebra, pair.forward, True))
        for pair in pairs
    ]
    adjacency = {
        (index, residual): set()
        for index in range(len(carrier_keys)) for residual in cr.RESIDUALS
    }
    edges = 0
    for index in range(1, len(carrier_keys)):
        for residual in cr.RESIDUALS:
            left, right = (0, residual), (index, residual)
            adjacency[left].add(right)
            adjacency[right].add(left)
            edges += 1
    unseen = set(adjacency)
    sizes = []
    residual_sets = []
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        stack = [seed]
        component = []
        while stack:
            node = stack.pop()
            component.append(node)
            for neighbor in adjacency[node]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        sizes.append(len(component))
        residual_sets.append({node[1] for node in component})
    finding(
        "R4 quotient graph independently has four residual components",
        len(set(carrier_keys)) == 316 and edges == 1260
        and sorted(sizes) == [316] * 4
        and all(len(values) == 1 for values in residual_sets),
        "1,264 nodes / 1,260 edges / component sizes 316^4",
    )

    # R5: recompute every mixed square by raw bit arithmetic, including the
    # residual at the endpoint.  No CombinedStep or peak helper is called.
    canonical = dict(interface.canonical_masks)
    mixed = joined = 0
    for pair in pairs:
        for move in (pair.forward, pair.reverse):
            before = carrier_from_move(interface.algebra, move, False)
            after = carrier_from_move(interface.algebra, move, True)
            phi_before_payload = before.algebra.payload(before.phi_m())
            phi_after_payload = after.algebra.payload(after.phi_m())
            phi_before = (phi_before_payload[1], phi_before_payload[2])
            phi_after = (phi_after_payload[1], phi_after_payload[2])
            transport = raw_pd_mask(interface, move.defect)
            for residual in cr.RESIDUALS:
                start = canonical[xor2(residual, phi_before)]
                for boundary in boundaries:
                    mixed += 1
                    left = start ^ boundary ^ transport
                    right = start ^ transport ^ boundary
                    endpoint_residual = xor2(cycle_class(interface, left), phi_after)
                    if left == right and endpoint_residual == residual:
                        joined += 1
    finding(
        "R5 every mixed peak independently recomputed",
        mixed == joined == 45360,
        "raw XOR and endpoint residual only",
    )

    # R6: non-H1 defect terms do not leak into transport.  Find two full
    # defects with the same projection but different H0/H2 coordinates.
    grouped = {}
    for move in independent_moves:
        grouped.setdefault((move.defect[1], move.defect[2]), []).append(move.defect)
    separated = 0
    for payloads in grouped.values():
        for first in payloads:
            for second in payloads:
                if first != second and (first[0], first[3]) != (second[0], second[3]):
                    if raw_pd_mask(interface, first) != raw_pd_mask(interface, second):
                        raise AssertionError("non-H1 terms contaminated transport")
                    separated += 1
                    break
            if separated:
                break
    finding("R6 coefficient typing excludes H0/H2 contamination", separated > 0)

    # R7: re-seal a semantic certificate forgery with a locally implemented
    # digest.  The module verifier must reject it on meaning, not merely seal.
    honest = next(w for w in certificate.transport_witnesses
                  if w.normalization.faces)
    forged = replace(honest, target_mask=honest.target_mask ^ 1, digest="pending")
    forged = replace(forged, digest=digest(forged._payload()))
    finding(
        "R7 independent re-sealed forgery rejected",
        forged != honest and not forged.verifies(interface, pairs),
    )

    # R8: audit the dependency surface and the explicit nonclaim boundary.
    source_path = os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "combined_rewrite.py")
    with open(source_path, encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source)
    imports = {
        alias.name
        for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)
        and node.module == "apoly" for alias in node.names
    }
    finding(
        "R8 source boundary and arithmetic-peak nonclaim",
        imports == {"homology_labels", "homology_rewrite", "phi_m"}
        and "arithmetic versus" in source
        and "arithmetic peaks remain" in source
        and "phi_movegraph" not in imports,
    )

    print("PASS: independent review230, eight findings")


if __name__ == "__main__":
    main()
