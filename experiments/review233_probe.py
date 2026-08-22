"""Independent read-only review of Experiment 233.

The probe independently rebuilds the automorphism quotient, representative
residual menus, all transported semantic-label endpoints, residual-lift
digests, and the complete interaction digest.  It does not call the overlap
module's inventory, search, closure, lift, or interaction builders.
"""

import ast
from collections import defaultdict
from dataclasses import replace
from hashlib import sha256
from itertools import combinations, permutations, product
import json
import os
import struct
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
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
    out = [0, 0, 0, 0]
    for value in values:
        out = [left ^ right for left, right in zip(out, value)]
    return tuple(out)


def raw_descriptors(parent):
    return tuple(
        (("1-3", tuple(pair.forward.descriptor[1]),
          tuple(pair.forward.descriptor[3]))
         if pair.forward.kind == "1-3"
         else ("2-2", tuple(pair.forward.descriptor[1])))
        for pair in parent.arithmetic_pairs
    )


def raw_support(carrier, descriptor):
    if descriptor[0] == "1-3":
        return tuple(sorted(descriptor[1]))
    if descriptor[0] == "2-2":
        edge = set(descriptor[1])
        return tuple(sorted({
            vertex for face in carrier.face_tuple if edge <= set(face)
            for vertex in face
        }))
    vertex = descriptor[1]
    return tuple(sorted({
        item for face in carrier.face_tuple if vertex in face for item in face
    }))


def raw_automorphisms(faces):
    reference = set(faces)
    maps = []
    for a, b, c, d in product(range(3), repeat=4):
        if (a * d - b * c) % 3 == 0:
            continue
        for sx, sy in product(range(3), repeat=2):
            mapping = tuple(
                ((a * (v % 3) + b * (v // 3) + sx) % 3)
                + 3 * ((c * (v % 3) + d * (v // 3) + sy) % 3)
                for v in range(9)
            )
            image = {
                tuple(sorted(mapping[v] for v in face)) for face in reference
            }
            if image == reference:
                maps.append(mapping)
    return tuple(sorted(set(maps)))


def raw_transport(descriptor, mapping):
    def vertex(item):
        return item if item >= 9 else mapping[item]

    if descriptor[0] == "1-3":
        return ("1-3", tuple(sorted(vertex(v) for v in descriptor[1])),
                tuple(descriptor[2]))
    if descriptor[0] == "2-2":
        return ("2-2", tuple(sorted(vertex(v) for v in descriptor[1])))
    return ("3-1", vertex(descriptor[1]))


def descriptor_key(descriptor):
    return json.dumps(descriptor, sort_keys=True, default=list)


def raw_orbit_key(descriptors, pair, automorphisms):
    candidates = []
    for mapping in automorphisms:
        moved = (raw_transport(descriptors[pair[0]], mapping),
                 raw_transport(descriptors[pair[1]], mapping))
        candidates.append(tuple(sorted(moved, key=descriptor_key)))
    return min(candidates, key=descriptor_key)


def provenance_key(carrier, old_vertices):
    old = set(old_vertices)
    born = tuple(sorted(set(carrier.vertices) - old))
    values = []
    for ordering in permutations(born):
        rank = dict(zip(ordering, range(len(ordering))))

        def token(vertex):
            return ("old", vertex) if vertex in old else ("born", rank[vertex])

        faces = tuple(sorted(
            tuple(sorted(token(vertex) for vertex in face))
            for face in carrier.face_tuple
        ))
        labels = tuple(sorted(
            (token(vertex), tuple(label)) for vertex, label in carrier.labels
        ))
        values.append((faces, labels))
    return min(values, key=repr)


def public_apply(interface, carrier, descriptor):
    if descriptor[0] == "1-3":
        return pm.stellar_subdivide(
            carrier, descriptor[1],
            interface.parent.algebra.from_payload(descriptor[2]),
        )
    if descriptor[0] == "2-2":
        return pm.edge_flip(carrier, descriptor[1])
    return pm.vertex_remove(carrier, descriptor[1])


def raw_menu(interface, base, after, union_support):
    old = set(base.vertices)
    births = set(after.vertices) - old
    union = set(union_support)
    descriptors = []
    for face in after.face_tuple:
        if set(face) & old <= union and set(face) - old <= births:
            descriptors.extend(
                ("1-3", tuple(face), label) for label in gr.FULL_RESIDUALS
            )
    for edge in after.edge_set():
        descriptor = ("2-2", tuple(edge))
        support = set(raw_support(after, descriptor))
        if support & old <= union and support - old <= births:
            descriptors.append(descriptor)
    for vertex in after.vertices:
        descriptor = ("3-1", vertex)
        support = set(raw_support(after, descriptor))
        if support & old <= union and support - old <= births:
            descriptors.append(descriptor)
    root_key = provenance_key(base, base.vertices)
    result = []
    for descriptor in sorted(descriptors, key=descriptor_key):
        try:
            move = public_apply(interface, after, descriptor)
        except pm.PhiMError:
            continue
        endpoint = carrier_after(interface.parent.algebra, move)
        key = provenance_key(endpoint, base.vertices)
        if key != root_key:
            result.append((descriptor, key))
    return tuple(result)


def raw_endpoint_map(left, right, old_vertices):
    old = set(old_vertices)
    survivors = old & set(left.vertices)
    if survivors != old & set(right.vertices):
        raise AssertionError("different surviving old vertices")
    born_left = tuple(sorted(set(left.vertices) - old))
    born_right = tuple(sorted(set(right.vertices) - old))
    candidates = []
    for order in permutations(born_right):
        mapping = {vertex: vertex for vertex in survivors}
        mapping.update(zip(born_left, order))
        mapped_faces = tuple(sorted(
            pm.canonical_face(tuple(mapping[v] for v in face))
            for face in left.face_tuple
        ))
        labels_l, labels_r = dict(left.labels), dict(right.labels)
        if mapped_faces == right.face_tuple and all(
                labels_l[v] == labels_r[mapping[v]] for v in left.vertices):
            candidates.append(tuple(mapping[v] for v in left.vertices))
    if not candidates:
        raise AssertionError("no raw endpoint map")
    return min(candidates)


def raw_local_replay(carrier, descriptor, before_phi):
    algebra = carrier.algebra
    if descriptor[0] == "1-3":
        face = pm.canonical_face(descriptor[1])
        new = max(carrier.vertices) + 1
        added = tuple(
            pm.canonical_face((face[i], face[(i + 1) % 3], new))
            for i in range(3)
        )
        faces = tuple(sorted(
            [item for item in carrier.face_tuple if item != face] + list(added)
        ))
        after = pm.CupCarrier(
            algebra, carrier.name + "'", carrier.vertices + (new,), faces,
            tuple(sorted(carrier.labels + ((new, tuple(descriptor[2])),))),
            carrier.closed,
        )
        local_before, local_after = (face,), added
        move_descriptor = ("1-3", face, new, tuple(descriptor[2]))
    elif descriptor[0] == "2-2":
        edge = tuple(sorted(descriptor[1]))
        incident = tuple(
            face for face in carrier.face_tuple if set(edge) <= set(face)
        )
        a, b = edge
        c, d = tuple(
            next(vertex for vertex in face if vertex not in edge)
            for face in incident
        )
        added = (pm.canonical_face((a, c, d)),
                 pm.canonical_face((b, d, c)))
        faces = tuple(sorted(
            [face for face in carrier.face_tuple if face not in incident]
            + list(added)
        ))
        after = pm.CupCarrier(
            algebra, carrier.name + "'", carrier.vertices, faces,
            carrier.labels, carrier.closed,
        )
        local_before, local_after = incident, added
        move_descriptor = ("2-2", edge)
    else:
        vertex = descriptor[1]
        star = tuple(face for face in carrier.face_tuple if vertex in face)
        link = tuple(sorted({v for face in star for v in face if v != vertex}))
        replacement = pm.canonical_face(link)
        faces = tuple(sorted(
            [face for face in carrier.face_tuple if face not in star]
            + [replacement]
        ))
        after = pm.CupCarrier(
            algebra, carrier.name + "'",
            tuple(v for v in carrier.vertices if v != vertex), faces,
            tuple((v, label) for v, label in carrier.labels if v != vertex),
            carrier.closed,
        )
        local_before, local_after = star, (replacement,)
        move_descriptor = ("3-1", vertex)
    defect_element = algebra.zero()
    for face in local_before:
        defect_element = algebra.add(defect_element, carrier.face_value(face))
    for face in local_after:
        defect_element = algebra.add(defect_element, after.face_value(face))
    defect = tuple(algebra.payload(defect_element))
    after_phi = xor4(before_phi, defect)
    move = pm._finish(
        descriptor[0], carrier.name, move_descriptor, carrier, after,
        algebra.from_payload(defect),
    )
    return move, after, after_phi


def raw_pd(interface, value):
    c2 = interface.fundamental_mask if value[0] else 0
    c1 = 0
    if value[1]:
        c1 ^= sum(bit << i for i, bit in enumerate(
            interface.parent.duality.pd_beta
        ))
    if value[2]:
        c1 ^= sum(bit << i for i, bit in enumerate(
            interface.parent.duality.pd_alpha
        ))
    c0 = interface.point_mask if value[3] else 0
    return c2, c1, c0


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
        raise AssertionError("another raw two-cycle appeared")
    return (h2, (masks[1] & gammas[0]).bit_count() & 1,
            (masks[1] & gammas[1]).bit_count() & 1,
            masks[2].bit_count() & 1)


def main():
    interface = gr.graded_interface()
    parent = cr.certify_combined_rewrite()
    certificate = od.certify_graded_overlap_diamonds()
    base = cr.combined_base_carrier(interface.parent)
    descriptors = raw_descriptors(parent)
    supports = tuple(raw_support(base, descriptor) for descriptor in descriptors)

    automorphisms = raw_automorphisms(base.face_tuple)
    groups = defaultdict(list)
    for left, right in combinations(range(315), 2):
        if set(supports[left]) & set(supports[right]):
            groups[raw_orbit_key(
                descriptors, (left, right), automorphisms
            )].append((left, right))
    raw_groups = tuple(sorted(
        ((key, tuple(sorted(value))) for key, value in groups.items()),
        key=lambda item: repr(item[0]),
    ))
    finding("R1 raw automorphism quotient reproduces the overlap inventory",
            len(automorphisms) == 108 and len(raw_groups) == 615
            and sum(len(value) for _, value in raw_groups) == 37071
            and tuple((row.key, tuple(member.pair for member in row.members))
                      for row in certificate.orbit_rows) == raw_groups,
            "all geometric orbit members agree")

    branch = tuple(
        carrier_after(interface.parent.algebra, pair.forward)
        for pair in parent.arithmetic_pairs
    )
    menu_cache = {}
    raw_template_count = 0
    for stored in certificate.orbit_rows:
        left, right = stored.representative_pair
        union = tuple(sorted(set(supports[left]) | set(supports[right])))
        menus = []
        for first in (left, right):
            key = (first, union)
            if key not in menu_cache:
                menu_cache[key] = raw_menu(
                    interface, base, branch[first], union
                )
            menus.append(menu_cache[key])
        menus = tuple(menus)
        keyed = []
        for menu in menus:
            table = defaultdict(list)
            for descriptor, key in menu:
                table[key].append(descriptor)
            keyed.append(table)
        matches = []
        for key in sorted(set(keyed[0]) & set(keyed[1]), key=repr):
            matches.extend((a, b) for a in keyed[0][key] for b in keyed[1][key])
        matches.sort(key=lambda pair: (
            descriptor_key(pair[0]), descriptor_key(pair[1])
        ))
        expected = tuple((item.residual_a, item.residual_b)
                         for item in stored.templates)
        if (tuple(len(menu) for menu in menus) != stored.menu_counts
                or tuple(matches) != expected):
            raise AssertionError(f"representative menu {stored.index} drifted")
        raw_template_count += len(matches)
    finding("R2 every representative menu and join was rebuilt publicly",
            len(menu_cache) == 177 and raw_template_count == 493,
            "177 complete menus, with root returns removed")

    base_phi = payload(base)
    root_cache = {
        index: (branch[index], payload(branch[index])) for index in range(315)
    }
    member_data = []
    full_phi_checks = 0
    for index, stored in enumerate(certificate.member_rows):
        left, right = stored.pair
        after_a, phi_a = root_cache[left]
        after_b, phi_b = root_cache[right]
        move_a, final_a, phi_final_a = raw_local_replay(
            after_a, stored.residual_a, phi_a
        )
        move_b, final_b, phi_final_b = raw_local_replay(
            after_b, stored.residual_b, phi_b
        )
        endpoint_map = raw_endpoint_map(final_a, final_b, base.vertices)
        defects = (tuple(parent.arithmetic_pairs[left].forward.defect),
                   tuple(move_a.defect),
                   tuple(parent.arithmetic_pairs[right].forward.defect),
                   tuple(move_b.defect))
        total_a = xor4(defects[0], defects[1])
        total_b = xor4(defects[2], defects[3])
        if not (
            endpoint_map == stored.endpoint_map
            and phi_final_a == phi_final_b == stored.phi_nodes[3]
            and defects == stored.branch_defects
            and total_a == total_b == stored.total_defect
            and raw_pd(interface, total_a) == stored.total_transport
            and (parent.arithmetic_pairs[left].forward.digest, move_a.digest,
                 parent.arithmetic_pairs[right].forward.digest, move_b.digest)
            == stored.branch_move_digests
        ):
            raise AssertionError(f"semantic member {index} drifted")
        if index == 0 or stored.orbit_index != certificate.member_rows[
                index - 1].orbit_index:
            if payload(final_a) != phi_final_a or payload(final_b) != phi_final_b:
                raise AssertionError("full Phi spot replay drifted")
            full_phi_checks += 2
        member_data.append((stored, phi_a, phi_b, phi_final_a))
    finding("R3 every semantic-label orbit member was reconstructed",
            len(member_data) == 34398 and full_phi_checks >= 2 * 477,
            f"{full_phi_checks} independent full-Phi spot replays")

    gammas = gamma_masks(interface)
    starts = tuple(
        gr.canonical_cycle(interface, xor4(residual, base_phi))
        for residual in gr.FULL_RESIDUALS
    )
    lift_count = 0
    for stored, _, _, phi_final in member_data:
        transport = raw_pd(interface, stored.total_defect)
        witnesses = []
        for residual, start in zip(gr.FULL_RESIDUALS, starts):
            endpoint = tuple(a ^ b for a, b in zip(start.as_tuple(), transport))
            if xor4(raw_class(interface, endpoint, gammas), phi_final) != residual:
                raise AssertionError("raw member lift changed residual")
            witnesses.append((residual, start.as_tuple(), endpoint, endpoint,
                              (), (), True))
            lift_count += 1
        if digest(tuple(witnesses)) != stored.lift_digest:
            raise AssertionError("raw member lift digest drifted")
    finding("R4 every member lift digest was independently rebuilt",
            lift_count == 550368,
            "degree 0/1 identities and literal degree-2 equality")

    raw_rules = tuple(
        (0, index, (0, 0, mask))
        for index, mask in enumerate(interface.zero_boundary_masks)
    ) + tuple(
        (1, index, (0, mask, 0))
        for index, mask in enumerate(interface.one_boundary_masks)
    )
    rules = tuple(
        (degree, index, masks,
         raw_class(interface, masks, gammas) == (0, 0, 0, 0))
        for degree, index, masks in raw_rules
    )
    interaction_count = joined = 0
    hasher = sha256()
    for stored, phi_a, phi_b, phi_final in member_data:
        transports = tuple(raw_pd(interface, value)
                           for value in stored.branch_defects)
        t_a, t_ra, t_b, t_rb = transports
        for residual_index, (residual, start) in enumerate(
                zip(gr.FULL_RESIDUALS, starts)):
            start_masks = start.as_tuple()
            node_a = tuple(a ^ b for a, b in zip(start_masks, t_a))
            node_b = tuple(a ^ b for a, b in zip(start_masks, t_b))
            final_a = tuple(a ^ b for a, b in zip(node_a, t_ra))
            final_b = tuple(a ^ b for a, b in zip(node_b, t_rb))
            base_ok = (
                final_a == final_b
                and xor4(raw_class(interface, start_masks, gammas), base_phi)
                == residual
                and xor4(raw_class(interface, node_a, gammas), phi_a) == residual
                and xor4(raw_class(interface, node_b, gammas), phi_b) == residual
                and xor4(raw_class(interface, final_a, gammas), phi_final)
                == residual
            )
            for degree, rule_index, rule, rule_zero in rules:
                interaction_count += 1
                endpoint = tuple(a ^ b for a, b in zip(final_a, rule))
                ok = base_ok and rule_zero
                joined += int(ok)
                hasher.update(struct.pack(
                    ">HHHHBBBIII?", stored.orbit_index,
                    stored.template_index, stored.pair[0], stored.pair[1],
                    residual_index, degree, rule_index,
                    endpoint[0], endpoint[1], endpoint[2], ok,
                ))
    finding("R5 complete raw interaction digest agrees",
            interaction_count == joined == 24766560
            and hasher.hexdigest() == certificate.interaction_digest
            == "38965c9c1da114228be593eddf56f67a9f5b8659e4505d689f254a338b7b9b46",
            "all 24,766,560 interactions join")

    first = certificate.member_rows[0]
    forged_total = (first.total_defect[0] ^ 1,) + first.total_defect[1:]
    forged = replace(first, total_defect=forged_total, digest="pending")
    forged = replace(forged, digest=digest(forged._payload()))
    source_path = os.path.join(os.path.dirname(__file__), "..", "apoly",
                               "graded_overlap_diamonds.py")
    with open(source_path, encoding="utf-8") as handle:
        source = handle.read()
    imports = {
        alias.name for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.ImportFrom) and node.module == "apoly"
        for alias in node.names
    }
    orbit = certificate.orbit_rows[first.orbit_index]
    finding("R6 forgery, dependency, and nonclaim boundaries hold",
            not forged.verifies(interface, parent, orbit)
            and imports == {"combined_rewrite", "graded_arithmetic_squares",
                            "graded_combined_rewrite", "phi_m"}
            and "No nonconfluence" in source and "global theorem" in source,
            "re-sealed telescope forgery rejected")

    print("independent review complete: 6 findings")


if __name__ == "__main__":
    main()
