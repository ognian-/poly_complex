"""Two small geometric AC calibrations, not an embeddability algorithm."""
from __future__ import annotations

from dataclasses import asdict

if __package__:
    from . import theory264_ac_receiver as ac
else:
    import theory264_ac_receiver as ac


def permutation_cycles(mapping):
    if set(mapping) != set(mapping.values()):
        raise ac.GuardError("not a permutation")
    unseen = set(mapping)
    cycles = []
    while unseen:
        first = min(unseen)
        current = first
        orbit = []
        while current in unseen:
            unseen.remove(current)
            orbit.append(current)
            current = mapping[current]
        if current != first:
            raise ac.GuardError("bad orbit")
        cycles.append(tuple(orbit))
    return tuple(cycles)


def theta_rotation(reverse_second: bool):
    alpha = {0: 3, 3: 0, 1: 4, 4: 1, 2: 5, 5: 2}
    orders = ((0, 1, 2), (3, 5, 4) if reverse_second else (3, 4, 5))
    sigma = {cycle[i]: cycle[(i + 1) % len(cycle)] for cycle in orders for i in range(len(cycle))}
    faces = permutation_cycles({h: sigma[alpha[h]] for h in alpha})
    chi = 2 - 3 + len(faces)
    return {"half_edge_pairing": alpha, "vertex_rotations": orders, "face_cycles": faces,
            "vertices": 2, "edges": 3, "faces": len(faces), "closed_surface_chi": chi,
            "orientable_capped_ribbon_genus": (2 - chi) // 2}


def disk_wedge():
    coordinates = {0: (0, 0), 1: (1, 0), 2: (0, 1), 3: (-1, 0), 4: (0, -1)}
    triangles = ((0, 1, 2), (0, 3, 4))
    tree = ((0, 1), (1, 2), (0, 3), (3, 4))
    chords = ((0, 2), (0, 4))
    edges = {tuple(sorted((face[i], face[(i + 1) % 3]))) for face in triangles for i in range(3)}
    assert edges == set(tree) | set(chords)
    # Exact determinant proves each listed simplex is a nondegenerate oriented disk.
    determinants = []
    for a, b, c in triangles:
        A, B, C = coordinates[a], coordinates[b], coordinates[c]
        determinants.append((B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]))
    assert determinants == [1, 1]
    # Tree connectivity plus V-1 edges: a genuine spanning tree, not arbitrary erasure.
    reached = {0}
    while True:
        enlarged = reached | {b for a, b in tree if a in reached} | {a for a, b in tree if b in reached}
        if enlarged == reached:
            break
        reached = enlarged
    assert reached == set(coordinates) and len(tree) == len(coordinates) - 1
    words = []
    for face in triangles:
        word = []
        for i in range(3):
            edge = (face[i], face[(i + 1) % 3])
            if tuple(sorted(edge)) in tree:
                continue
            index = chords.index(tuple(sorted(edge))) + 1
            word.append(index if edge == tuple(sorted(edge)) else -index)
        words.append(tuple(word))
    source = tuple(words)
    cert = ac.replay(source, (0, 1), target=ac.TARGET)
    return {"coordinates": coordinates, "triangles": triangles, "oriented_double_areas": determinants,
            "spanning_tree": tree, "oriented_chords": chords, "triangle_boundary_words": source,
            "native_inversion_certificate": asdict(cert),
            "embedding_proof": "first triangle lies in the closed positive quadrant; second in the closed negative quadrant; their intersection is exactly vertex 0",
            "scope": "a directly exhibited planar PL 2-complex; no arbitrary presentation recognition"}


def packet():
    same = theta_rotation(False)
    opposite = theta_rotation(True)
    assert (same["faces"], same["closed_surface_chi"], same["orientable_capped_ribbon_genus"]) == (1, 0, 1)
    assert (opposite["faces"], opposite["closed_surface_chi"], opposite["orientable_capped_ribbon_genus"]) == (3, 2, 0)
    return {"theta_same_rotations": same, "theta_opposite_rotations": opposite,
            "guard": "the same planar abstract graph supports a torus or sphere rotation surface; graph planarity does not certify the supplied rotation system or arbitrary 2-complex thickenability",
            "disk_wedge": disk_wedge(), "authority": "exact finite geometric calibration, not a hard AC instance"}
