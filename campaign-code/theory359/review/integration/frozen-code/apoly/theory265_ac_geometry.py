"""Exact convex-polygon triangulation -> stable native AC producer.

Coordinates, complete triangle incidence, boundary tree, chord orientations,
and cyclic vertex rotations are checked. This recognizes this bounded class,
not arbitrary PL 2-complex embeddings or presentation thickenability.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import cmp_to_key

if __package__:
    from . import theory264_ac_receiver as ac
    from . import theory264_ac_geometry as old_geometry
    from . import theory265_ac_substitution as substitution
else:
    import theory264_ac_receiver as ac
    import theory264_ac_geometry as old_geometry
    import theory265_ac_substitution as substitution


@dataclass(frozen=True)
class Polygon:
    coordinates: tuple[tuple[int, int], ...]
    triangles: tuple[tuple[int, int, int], ...]
    tree: tuple[tuple[int, int], ...]
    chords: tuple[tuple[int, int], ...]


def edge(a, b):
    return tuple(sorted((a, b)))


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def validate(polygon):
    if type(polygon) is not Polygon:
        raise ac.GuardError("literal polygon certificate required")
    xy, faces = polygon.coordinates, polygon.triangles
    if type(xy) is not tuple:
        raise ac.GuardError("literal coordinate tuple required")
    n = len(xy)
    if (not 3 <= n <= 10
            or any(type(p) is not tuple or len(p) != 2 or any(type(x) is not int for x in p) for p in xy)):
        raise ac.GuardError("integer coordinate/rank guard")
    if len(set(xy)) != n:
        raise ac.GuardError("duplicate vertex coordinates")
    for i in range(n):
        for j in range(n):
            if j not in (i, (i + 1) % n) and cross(xy[i], xy[(i + 1) % n], xy[j]) <= 0:
                raise ac.GuardError("strict counterclockwise convex boundary required")
    boundary = {edge(i, (i + 1) % n) for i in range(n)}
    if type(faces) is not tuple or len(faces) != n - 2:
        raise ac.GuardError("triangulated disk face count")
    incidence = {}
    seen_faces = set()
    for face in faces:
        if (type(face) is not tuple or len(face) != 3
                or any(type(i) is not int or not 0 <= i < n for i in face)
                or len(set(face)) != 3
                or tuple(sorted(face)) in seen_faces):
            raise ac.GuardError("triangle address/duplicate guard")
        seen_faces.add(tuple(sorted(face)))
        for i in range(3):
            e = edge(face[i], face[(i + 1) % 3])
            incidence[e] = incidence.get(e, 0) + 1
    edges = set(incidence)
    if not boundary <= edges or any(v != (1 if e in boundary else 2) for e, v in incidence.items()):
        raise ac.GuardError("triangle incidence disk guard")
    for a, b in edges:
        for c, d in edges:
            if len({a, b, c, d}) == 4:
                if (cross(xy[a], xy[b], xy[c]) * cross(xy[a], xy[b], xy[d]) < 0
                        and cross(xy[c], xy[d], xy[a]) * cross(xy[c], xy[d], xy[b]) < 0):
                    raise ac.GuardError("crossing straight edges")
    polygon_area = sum(xy[i][0] * xy[(i + 1) % n][1] - xy[i][1] * xy[(i + 1) % n][0] for i in range(n))
    triangle_area = sum(abs(cross(xy[a], xy[b], xy[c])) for a, b, c in faces)
    if polygon_area != triangle_area:
        raise ac.GuardError("exact triangle-area coverage guard")
    for collection in (polygon.tree, polygon.chords):
        if type(collection) is not tuple or any(type(e) is not tuple or len(e) != 2
                or any(type(i) is not int or not 0 <= i < n for i in e) or e[0] == e[1]
                for e in collection):
            raise ac.GuardError("edge address guard")
        if len({edge(*e) for e in collection}) != len(collection):
            raise ac.GuardError("duplicate oriented edge")
    tree = {edge(*e) for e in polygon.tree}
    chords = {edge(*e) for e in polygon.chords}
    if len(tree) != n - 1 or not tree < boundary or tree & chords or tree | chords != edges:
        raise ac.GuardError("tree must be boundary with exactly one edge omitted")
    if len(chords) != len(faces) or len(chords) > 8:
        raise ac.GuardError("balanced/rank cap guard")
    return edges


def rotation_packet(polygon, edges):
    xy = polygon.coordinates
    rotations = []
    for vertex in range(len(xy)):
        neighbors = [b if a == vertex else a for a, b in edges if vertex in (a, b)]
        def compare(a, b):
            ax, ay = xy[a][0] - xy[vertex][0], xy[a][1] - xy[vertex][1]
            bx, by = xy[b][0] - xy[vertex][0], xy[b][1] - xy[vertex][1]
            ha = 0 if ay > 0 or (ay == 0 and ax > 0) else 1
            hb = 0 if by > 0 or (by == 0 and bx > 0) else 1
            if ha != hb:
                return -1 if ha < hb else 1
            det = ax * by - ay * bx
            if det == 0:
                raise ac.GuardError("collinear incident directions")
            return -1 if det > 0 else 1
        rotations.append(tuple((vertex, a) for a in sorted(neighbors, key=cmp_to_key(compare))))
    sigma = {cycle[i]: cycle[(i + 1) % len(cycle)] for cycle in rotations for i in range(len(cycle))}
    phi = {half: sigma[(half[1], half[0])] for half in sigma}
    faces = old_geometry.permutation_cycles(phi)
    chi = len(xy) - len(edges) + len(faces)
    if chi != 2 or len(faces) != len(polygon.triangles) + 1:
        raise ac.GuardError("coordinate rotation sphere guard")
    return {"vertex_rotations": tuple(rotations), "face_cycles": faces,
            "vertices": len(xy), "edges": len(edges), "faces": len(faces),
            "capped_euler_characteristic": chi, "orientable_capped_genus": 0,
            "oriented_triangle_double_areas": tuple(cross(xy[a], xy[b], xy[c]) for a, b, c in polygon.triangles),
            "polygon_double_area": sum(xy[i][0] * xy[(i + 1) % len(xy)][1] - xy[i][1] * xy[(i + 1) % len(xy)][0] for i in range(len(xy)))}


def presentation(polygon):
    edges = validate(polygon)
    tree = {edge(*e) for e in polygon.tree}
    chord_letters = {edge(*e): (i + 1, e) for i, e in enumerate(polygon.chords)}
    rows = []
    for face in polygon.triangles:
        word = []
        for i in range(3):
            oriented = (face[i], face[(i + 1) % 3])
            if edge(*oriented) not in tree:
                generator, positive = chord_letters[edge(*oriented)]
                word.append(generator if oriented == positive else -generator)
        rows.append(ac.free_reduce(word))
    source = tuple(rows)
    ac.validate_state(source, ac.STABLE)
    return source, rotation_packet(polygon, edges)


def realize(polygon, *, budget=10000, limits=ac.Limits()):
    source, rotation = presentation(polygon)
    return substitution.singleton_collapse(source, budget=budget, limits=limits), rotation


def triangulations(vertices):
    """Catalan recursion on a labeled convex polygon; no AC path input."""
    if len(vertices) < 3:
        return ((),)
    a, b = vertices[0], vertices[-1]
    result = []
    for k in range(1, len(vertices) - 1):
        for left in triangulations(vertices[:k + 1]):
            for right in triangulations(vertices[k:]):
                result.append(left + right + ((a, vertices[k], b),))
    return tuple(result)


def prospective_polygon(n, triangulation_index, twist):
    """Exact input family fixed independently of any search result."""
    xy = tuple((i, i * i) for i in range(n))
    faces = triangulations(tuple(range(n)))[triangulation_index]
    faces = faces[twist % len(faces):] + faces[:twist % len(faces)]
    faces = tuple(tuple(reversed(face)) if (i + twist) % 2 else face for i, face in enumerate(faces))
    missing = twist % n
    tree = tuple((i, (i + 1) % n) for i in range(n) if i != missing)
    edges = {edge(face[i], face[(i + 1) % 3]) for face in faces for i in range(3)}
    chords = tuple(sorted(edges - {edge(*e) for e in tree}))
    chords = chords[twist % len(chords):] + chords[:twist % len(chords)]
    chords = tuple(tuple(reversed(e)) if (i + twist) % 2 else e for i, e in enumerate(chords))
    return Polygon(xy, faces, tree, chords)
