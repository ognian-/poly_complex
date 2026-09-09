#!/usr/bin/env python3
"""Work 2506: reconstruct the native route--face incidence of the UX packets.

The route graph is a one-degree shift of the globular Work2 fragment: its
vertices are complete 1-paths and its edges are native or natively composed
2-faces.  Thus graph 1-cycles are candidate globular 2-boundaries.  No
historical Work executable is replayed; both finite parents are frozen data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, deque
from pathlib import Path

from relative_presentation_descent_common import emit, matmul, rank

ROOT = Path(__file__).resolve().parents[1]
COMPLETION = "evidence/Work2-composite-tail-completion-v1.json"
PRISMS = "evidence/Work2-relative-unit-prism-boundaries-v1.json"


def route_key(route) -> str:
    return json.dumps(route, sort_keys=True, separators=(",", ":"))


def route_digest(route: str) -> str:
    return hashlib.sha256(route.encode()).hexdigest()


def edge_key(left: str, right: str) -> tuple[str, str]:
    return tuple(sorted((left, right)))


def edge_sign(left: str, right: str) -> int:
    return 1 if (left, right) == edge_key(left, right) else -1


def reconstruct():
    completion = json.loads((ROOT / COMPLETION).read_text())
    prisms = json.loads((ROOT / PRISMS).read_text())
    selected = {row["transport_index"]: row for row in prisms["derived_parent_faces"]}
    squares = []
    vertices, faces = set(), set()
    for row in completion["rows"]:
        if row["transport_index"] not in selected:
            continue
        pairs = row["extended_face_routes"]
        a = route_key(pairs[0][0])
        b = route_key(pairs[0][1])
        c = route_key(pairs[1][1])
        d = route_key(pairs[2][1])
        assert a == route_key(pairs[1][0])
        assert c == route_key(row["derived_parent_routes"][0])
        assert d == route_key(row["derived_parent_routes"][1])
        # The nonliteral second seam was supplied by the guarded inverse-unit
        # face in Work 2052.  Consequently B->D is one native composite face.
        directed = ((a, b, 1), (b, d, 1), (c, d, -1), (a, c, -1))
        coefficient = {}
        for left, right, outer_sign in directed:
            face = edge_key(left, right)
            coefficient[face] = coefficient.get(face, 0) + outer_sign * edge_sign(left, right)
            faces.add(face)
        vertices.update((a, b, c, d))
        squares.append({
            "transport_index": row["transport_index"],
            "intersection": selected[row["transport_index"]]["stellar_face_intersection"],
            "vertices": (a, b, c, d),
            "coefficient": coefficient,
        })

    vertices = tuple(sorted(vertices))
    faces = tuple(sorted(faces))
    squares = tuple(sorted(squares, key=lambda row: row["transport_index"]))
    vi = {vertex: i for i, vertex in enumerate(vertices)}
    fi = {face: i for i, face in enumerate(faces)}
    d_face = tuple(tuple(
        -int(face[0] == vertex) + int(face[1] == vertex) for face in faces
    ) for vertex in vertices)
    z_packet = tuple(tuple(
        square["coefficient"].get(face, 0) for square in squares
    ) for face in faces)

    adjacency = {vertex: set() for vertex in vertices}
    for left, right in faces:
        adjacency[left].add(right)
        adjacency[right].add(left)
    unseen, components = set(vertices), []
    while unseen:
        root = min(unseen)
        queue, component = deque((root,)), set((root,))
        unseen.remove(root)
        while queue:
            here = queue.popleft()
            for there in adjacency[here]:
                if there in unseen:
                    unseen.remove(there)
                    component.add(there)
                    queue.append(there)
        components.append(tuple(sorted(component)))

    face_use = Counter(face for square in squares for face in square["coefficient"])
    return {
        "completion": completion,
        "prisms": prisms,
        "vertices": vertices,
        "faces": faces,
        "squares": squares,
        "d_face": d_face,
        "z_packet": z_packet,
        "components": tuple(components),
        "face_use": face_use,
    }


def compact(data):
    vertices, faces = data["vertices"], data["faces"]
    vi = {vertex: i for i, vertex in enumerate(vertices)}
    fi = {face: i for i, face in enumerate(faces)}
    return {
        "route_digests": tuple(route_digest(route) for route in vertices),
        "face_endpoints": tuple((vi[left], vi[right]) for left, right in faces),
        "packet_columns": tuple({
            "transport_index": row["transport_index"],
            "intersection": row["intersection"],
            "terms": tuple(sorted((fi[face], coefficient)
                                  for face, coefficient in row["coefficient"].items())),
        } for row in data["squares"]),
    }


def build(write: bool = False):
    data = reconstruct()
    d_face, z_packet = data["d_face"], data["z_packet"]
    square = matmul(d_face, z_packet)
    compact_data = compact(data)
    checks = {
        "frozen_parents_pass": data["completion"]["failures"] == data["prisms"]["failures"] == 0,
        "fourteen_packets_reconstructed": len(data["squares"]) == 14,
        "transport_addresses_match": tuple(row["transport_index"] for row in data["squares"])
            == (47, 49, 50, 98, 99, 100, 101, 107, 519, 561, 562, 563, 564, 568),
        "forty_one_distinct_routes": len(data["vertices"]) == 41,
        "fifty_four_distinct_composite_faces": len(data["faces"]) == 54,
        "each_packet_has_four_oriented_faces": all(len(row["coefficient"]) == 4 for row in data["squares"]),
        "every_packet_is_an_integral_cycle": all(value == 0 for row in square for value in row),
        "face_boundary_rank_forty": rank(d_face) == 40,
        "route_graph_connected": len(data["components"]) == 1,
        "one_face_shared_thrice": Counter(data["face_use"].values()) == Counter({1: 53, 3: 1}),
        "packet_matrix_has_rank_fourteen": rank(z_packet) == 14,
        "route_digests_are_collision_free": len(set(compact_data["route_digests"])) == 41,
    }
    return emit(2506, "Work2-native-prism-incidence", {
        "parents": (COMPLETION, PRISMS),
        "degree_convention": "route graph degree 0/1 equals globular path/face degrees 1/2",
        "incidence": compact_data,
        "ranks": {"routes": 41, "faces": 54, "face_boundary": rank(d_face),
                  "packet_cycles": rank(z_packet)},
        "theorem": "the fourteen closed UX packets are literal integral cycles in the reconstructed native route--face incidence graph",
        "guard": "this reconstructs the native 2-skeleton; it does not invent or infer a source 3-cell",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
