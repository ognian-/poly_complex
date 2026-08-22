"""Independent read-only review of Experiment 232.

The probe rebuilds supports, two-step carriers, endpoint identifications,
graded lifts, and the complete 8,916,480-row interaction digest with local
raw helpers rather than the module's square or interaction constructors.
"""

import ast
from collections import Counter
from dataclasses import replace
from hashlib import sha256
from itertools import combinations
import os
import struct
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_arithmetic_squares as sq
from apoly import graded_combined_rewrite as gr
from apoly import phi_m as pm


def finding(label, condition, detail=""):
    if not condition:
        raise AssertionError(f"REVIEW FAILED: {label} {detail}")
    print(f"review ok - {label}{(' - ' + detail) if detail else ''}")


def carrier_after(algebra, move):
    return pm.CupCarrier(
        algebra, move.name + "'", move.vertices_after, move.faces_after,
        move.labels_after, move.closed,
    )


def raw_descriptors(parent):
    out = []
    for pair in parent.arithmetic_pairs:
        move = pair.forward
        if move.kind == "1-3":
            out.append(("1-3", tuple(move.descriptor[1]),
                        tuple(move.descriptor[3])))
        else:
            out.append(("2-2", tuple(move.descriptor[1])))
    return tuple(out)


def raw_apply(interface, carrier, descriptor):
    if descriptor[0] == "1-3":
        label = interface.parent.algebra.from_payload(descriptor[2])
        return pm.stellar_subdivide(carrier, descriptor[1], label)
    return pm.edge_flip(carrier, descriptor[1])


def raw_support(base, descriptor):
    if descriptor[0] == "1-3":
        return frozenset(descriptor[1])
    edge = set(descriptor[1])
    return frozenset(
        vertex for face in base.face_tuple if edge <= set(face)
        for vertex in face
    )


def xor4(*values):
    out = [0, 0, 0, 0]
    for value in values:
        out = [left ^ right for left, right in zip(out, value)]
    return tuple(out)


def raw_pd(interface, payload):
    c2 = interface.fundamental_mask if payload[0] else 0
    c1 = 0
    if payload[1]:
        c1 ^= sum(
            bit << index
            for index, bit in enumerate(interface.parent.duality.pd_beta)
        )
    if payload[2]:
        c1 ^= sum(
            bit << index
            for index, bit in enumerate(interface.parent.duality.pd_alpha)
        )
    c0 = interface.point_mask if payload[3] else 0
    return gr.GradedCycle(c2, c1, c0)


def raw_interchange(source, after_a, final_ab, after_b, final_ba):
    old = set(source.vertices)
    mapping = {vertex: vertex for vertex in old}
    born_a_ab = sorted(set(after_a.vertices) - old)
    born_b_ab = sorted(set(final_ab.vertices) - set(after_a.vertices))
    born_a_ba = sorted(set(final_ba.vertices) - set(after_b.vertices))
    born_b_ba = sorted(set(after_b.vertices) - old)
    mapping.update(zip(born_a_ab, born_a_ba))
    mapping.update(zip(born_b_ab, born_b_ba))
    return tuple(mapping[vertex] for vertex in final_ab.vertices)


def raw_isomorphism(source, target, mapping):
    table = dict(zip(source.vertices, mapping))
    if set(table.values()) != set(target.vertices):
        return False
    faces = tuple(sorted(
        pm.canonical_face(tuple(table[vertex] for vertex in face))
        for face in source.face_tuple
    ))
    labels_s, labels_t = dict(source.labels), dict(target.labels)
    return faces == target.face_tuple and all(
        tuple(labels_s[vertex]) == tuple(labels_t[table[vertex]])
        for vertex in source.vertices
    )


def gamma_masks(interface):
    return tuple(
        sum(bit << index for index, bit in enumerate(cocycle))
        for cocycle in interface.parent.dual_cocycles.cocycles
    )


def raw_class(interface, cycle, gammas):
    if cycle.c2_mask == 0:
        h2 = 0
    elif cycle.c2_mask == interface.fundamental_mask:
        h2 = 1
    else:
        raise AssertionError("noncanonical two-cycle in raw review")
    return (
        h2,
        (cycle.c1_mask & gammas[0]).bit_count() & 1,
        (cycle.c1_mask & gammas[1]).bit_count() & 1,
        cycle.c0_mask.bit_count() & 1,
    )


def raw_rules(interface):
    return tuple(
        (0, index, gr.GradedCycle(0, 0, mask))
        for index, mask in enumerate(interface.zero_boundary_masks)
    ) + tuple(
        (1, index, gr.GradedCycle(0, mask, 0))
        for index, mask in enumerate(interface.one_boundary_masks)
    )


def main():
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    certificate = sq.certify_graded_arithmetic_squares()
    base = cr.combined_base_carrier(interface.parent)
    descriptors = raw_descriptors(parent)
    supports = tuple(raw_support(base, descriptor) for descriptor in descriptors)
    independent = tuple(
        (left, right) for left, right in combinations(range(315), 2)
        if supports[left].isdisjoint(supports[right])
    )
    kinds = Counter(
        f"{descriptors[left][0]}/{descriptors[right][0]}"
        for left, right in independent
    )
    finding("R1 independent root-pair support census",
            len(independent) == 12384
            and kinds == {"1-3/1-3": 11520, "1-3/2-2": 864},
            "37,071 overlaps retained outside the cut")

    raw_rows = []
    for index, ((left, right), stored) in enumerate(
            zip(independent, certificate.rows)):
        move_a = parent.arithmetic_pairs[left].forward
        move_b = parent.arithmetic_pairs[right].forward
        after_a = carrier_after(interface.parent.algebra, move_a)
        after_b = carrier_after(interface.parent.algebra, move_b)
        b_after_a = raw_apply(interface, after_a, descriptors[right])
        a_after_b = raw_apply(interface, after_b, descriptors[left])
        final_ab = carrier_after(interface.parent.algebra, b_after_a)
        final_ba = carrier_after(interface.parent.algebra, a_after_b)
        interchange = raw_interchange(
            base, after_a, final_ab, after_b, final_ba
        )
        total_ab = xor4(tuple(move_a.defect), tuple(b_after_a.defect))
        total_ba = xor4(tuple(move_b.defect), tuple(a_after_b.defect))
        if not (
            stored.index == index
            and stored.move_indices == (left, right)
            and stored.supports
            == (tuple(sorted(supports[left])), tuple(sorted(supports[right])))
            and interchange == stored.endpoint_interchange
            and raw_isomorphism(final_ab, final_ba, interchange)
            and total_ab == total_ba == stored.total_defect_ab
            and tuple(final_ab.algebra.payload(final_ab.phi_m()))
            == tuple(final_ba.algebra.payload(final_ba.phi_m()))
            == stored.phi_nodes[3]
        ):
            raise AssertionError(f"raw square {index} disagreed")
        raw_rows.append((after_a, after_b, final_ab, total_ab))
    finding("R2 all arithmetic squares reconstructed independently",
            len(raw_rows) == 12384,
            "both guarded orders and creator maps replay")

    gammas = gamma_masks(interface)
    phi_base = tuple(base.algebra.payload(base.phi_m()))
    witness_count = 0
    for stored, (_, _, final, total) in zip(certificate.rows, raw_rows):
        transport = raw_pd(interface, total)
        phi_final = tuple(final.algebra.payload(final.phi_m()))
        for residual, witness in zip(gr.FULL_RESIDUALS,
                                     stored.residual_witnesses):
            coordinates = xor4(residual, phi_base)
            start = gr.GradedCycle(
                interface.fundamental_mask if coordinates[0] else 0,
                interface.parent.canonical_mask((coordinates[1], coordinates[2])),
                1 if coordinates[3] else 0,
            )
            endpoint = start.xor(transport)
            if not (
                witness.residual == residual and witness.start == start
                and witness.endpoint_ab == witness.endpoint_ba == endpoint
                and witness.zero_edges == witness.one_faces == ()
                and witness.two_equal
                and xor4(raw_class(interface, endpoint, gammas), phi_final)
                == residual
            ):
                raise AssertionError("a raw residual lift disagreed")
            witness_count += 1
    finding("R3 all residual lifts replayed with raw PD arithmetic",
            witness_count == 198144,
            "all three normalization degrees are literal identities")

    rules = raw_rules(interface)
    interaction_count = joined = 0
    type_counts = Counter()
    hasher = sha256()
    for stored in certificate.rows:
        transports = tuple(gr.GradedCycle(*payload)
                           for payload in stored.branch_transports)
        t_a, t_ba, t_b, t_ab = transports
        phi_source, phi_a, phi_b, phi_final = stored.phi_nodes
        for residual_index, witness in enumerate(stored.residual_witnesses):
            residual = witness.residual
            for degree, rule_index, rule in rules:
                interaction_count += 1
                type_counts[(stored.kind, degree)] += 1
                source_top = witness.start.xor(rule)
                a_left = source_top.xor(t_a)
                a_right = witness.start.xor(t_a).xor(rule)
                b_left = source_top.xor(t_b)
                b_right = witness.start.xor(t_b).xor(rule)
                final_ab = a_left.xor(t_ba)
                final_ba = b_left.xor(t_ab)
                final_right = witness.endpoint_ab.xor(rule)
                ok = (
                    a_left == a_right and b_left == b_right
                    and final_ab == final_ba == final_right
                    and xor4(raw_class(interface, source_top, gammas),
                             phi_source) == residual
                    and xor4(raw_class(interface, a_left, gammas), phi_a)
                    == residual
                    and xor4(raw_class(interface, b_left, gammas), phi_b)
                    == residual
                    and xor4(raw_class(interface, final_ab, gammas), phi_final)
                    == residual
                )
                joined += int(ok)
                hasher.update(struct.pack(
                    ">HBBBBIII?", stored.index, residual_index, degree,
                    rule_index, 0, final_ab.c2_mask, final_ab.c1_mask,
                    final_ab.c0_mask, ok,
                ))
    finding("R4 all square/homological interactions recomputed independently",
            interaction_count == joined == 8916480
            and tuple(sorted(type_counts.items()))
            == certificate.interaction_type_counts
            and hasher.hexdigest() == certificate.interaction_digest,
            hasher.hexdigest())

    defect_profile = tuple(sorted(Counter(
        total for _, _, _, total in raw_rows
    ).items()))
    finding("R5 full defect and endpoint-identification profiles reproduced",
            defect_profile == certificate.total_defect_profile
            and len(defect_profile) == 16
            and sum(row.endpoint_interchange_identity
                    for row in certificate.rows) == 864)

    honest = certificate.rows[0]
    forged_map = tuple(reversed(honest.endpoint_interchange))
    forged = replace(
        honest, endpoint_interchange=forged_map, digest="pending"
    )
    forged = replace(forged, digest=sq._digest(forged._payload()))
    source_path = os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "graded_arithmetic_squares.py")
    with open(source_path, encoding="utf-8") as handle:
        source = handle.read()
    imports = {
        alias.name for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.ImportFrom) and node.module == "apoly"
        for alias in node.names
    }
    finding("R6 re-sealed endpoint forgery and source boundary",
            not forged.verifies(interface, parent)
            and imports
            == {"combined_rewrite", "graded_combined_rewrite", "phi_m"}
            and "Overlapping pairs" in source
            and "global confluence" in source)

    print("PASS: independent review232, six findings")


if __name__ == "__main__":
    main()
