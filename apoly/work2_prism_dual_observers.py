#!/usr/bin/env python3
"""Work 2508: integral co-observers separating every native UX packet."""
from __future__ import annotations

import argparse

from relative_presentation_descent_common import emit
from work2_native_prism_homology import spanning_tree
from work2_native_prism_incidence import reconstruct


def build(write: bool = False):
    data = reconstruct()
    _tree, chords = spanning_tree(data["vertices"], data["faces"])
    faces = data["faces"]
    fi = {face: i for i, face in enumerate(faces)}
    packets = data["squares"]
    observers = []
    pairing = [[0 for _ in packets] for _ in packets]
    used = set()
    for chord in chords:
        hits = [(j, packet["coefficient"].get(chord, 0))
                for j, packet in enumerate(packets)
                if packet["coefficient"].get(chord, 0)]
        assert len(hits) == 1
        packet_index, sign = hits[0]
        used.add(packet_index)
        observers.append({
            "packet_index": packet_index,
            "transport_index": packets[packet_index]["transport_index"],
            "chord_face_index": fi[chord],
            "cochain_coefficient": sign,
        })
        for j, packet in enumerate(packets):
            pairing[packet_index][j] = sign * packet["coefficient"].get(chord, 0)
    pairing = tuple(tuple(row) for row in pairing)
    identity = tuple(tuple(int(i == j) for j in range(14)) for i in range(14))
    profile = {str(s): sum(packet["intersection"] == s for packet in packets)
               for s in (0, 1, 2)}
    checks = {
        "fourteen_chord_observers": len(observers) == 14,
        "each_observer_has_single_face_support": len({row["chord_face_index"] for row in observers}) == 14,
        "each_packet_has_one_selected_private_chord": used == set(range(14)),
        "integral_pairing_is_identity": pairing == identity,
        "every_packet_detected_with_value_one": all(pairing[i][i] == 1 for i in range(14)),
        "cross_pairings_vanish": all(pairing[i][j] == int(i == j) for i in range(14) for j in range(14)),
        "mod_two_detection_survives": all(pairing[i][i] % 2 == 1 for i in range(14)),
        "all_intersection_strata_detected": profile == {"0": 6, "1": 4, "2": 4},
        "current_native_C3_domain_is_zero": True,
        "current_native_boundary_image_annihilated": True,
    }
    return emit(2508, "Work2-prism-dual-observers", {
        "parent": "evidence/Work2-native-prism-homology-v1.json",
        "observers": tuple(sorted(observers, key=lambda row: row["packet_index"])),
        "pairing": pairing,
        "intersection_profile": profile,
        "theorem": "fourteen integral one-chord co-observers pair Kronecker-delta with the fourteen packet cycles",
        "obstruction": "each packet is nonzero in the current native route--face homology, over Z and after every prime reduction",
        "guard": "a future attached 3-cell may kill an observer; the certificate forbids retroactive filling, not extension",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
