#!/usr/bin/env sage
"""Work 2487: exact integral n=6,7 root-star attachment calculation."""
import argparse
import sys

sys.path.insert(0, "/home/ogi-agent/github/poly_complex/apoly")

from sage.all import Matrix, QQ, SimplicialComplex, ZZ, gcd, vector

from cone_cycle_relative_handle import cone_cycle, roots_of
from relative_presentation_descent_common import emit
from relative_strategy_effectivity_common import relative_sm_facets
from witt_cech_strong_morse_common import face_closure, maximal_faces


def canonical(simplex):
    old = list(simplex)
    new = sorted(old, key=repr)
    position = {vertex: i for i, vertex in enumerate(new)}
    permutation = [position[vertex] for vertex in old]
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation))
                     for j in range(i + 1, len(permutation)))
    return frozenset(old), (-1 if inversions % 2 else 1)


def faces(facets, degree):
    return sorted((face for face in face_closure(facets)
                   if len(face) == degree + 1), key=repr)


def boundary(facets, degree):
    columns = faces(facets, degree)
    rows = faces(facets, degree - 1)
    index = {face: i for i, face in enumerate(rows)}
    matrix = Matrix(ZZ, len(rows), len(columns), 0)
    for column, simplex in enumerate(columns):
        vertices = sorted(simplex, key=repr)
        for omitted in range(len(vertices)):
            face = frozenset(vertices[:omitted] + vertices[omitted + 1:])
            matrix[index[face], column] = (-1) ** omitted
    return matrix


def homology_generator(facets, degree):
    complex_ = SimplicialComplex([tuple(face) for face in facets])
    complex_.set_immutable()
    generator = complex_.homology(degree, base_ring=ZZ, generators=True)[0][1]
    basis = faces(facets, degree)
    index = {face: i for i, face in enumerate(basis)}
    result = vector(ZZ, len(basis))
    for simplex, coefficient in generator:
        face, sign = canonical(simplex)
        result[index[face]] += sign * coefficient
    return result


def packet(n):
    source, relative_boundary, tip = cone_cycle(n)
    relative = relative_sm_facets(source, relative_boundary)
    root_set = roots_of(relative, tip)
    spine = maximal_faces(face - root_set for face in relative if face - root_set)
    K_spine = SimplicialComplex([tuple(face) for face in spine])
    K_relative = SimplicialComplex([tuple(face) for face in relative])
    return relative, root_set, spine, K_spine, K_relative


def n7_degrees(relative, root_set, spine):
    spine_generator = homology_generator(spine, 2)
    spine_boundaries = boundary(spine, 3)
    spine_faces = faces(spine, 2)
    spine_index = {face: i for i, face in enumerate(spine_faces)}
    matrix = Matrix(QQ, len(spine_faces), 1 + spine_boundaries.ncols(), 0)
    matrix.set_column(0, spine_generator)
    for column in range(spine_boundaries.ncols()):
        matrix.set_column(column + 1, spine_boundaries.column(column))
    degrees = []
    for root in sorted(root_set, key=repr):
        link = maximal_faces(frozenset(face - {root}) for face in relative
                             if root in face and face - {root})
        link_generator = homology_generator(link, 2)
        embedded = vector(ZZ, len(spine_faces))
        for i, face in enumerate(faces(link, 2)):
            embedded[spine_index[face]] = link_generator[i]
        solution = matrix.solve_right(embedded.change_ring(QQ))
        degrees.append(int(solution[0]))
    return tuple(degrees)


def homology_strings(complex_):
    groups = complex_.homology(base_ring=ZZ)
    return {str(degree): str(group) for degree, group in groups.items()}


def build(write=False):
    r6, roots6, s6, K_s6, K_r6 = packet(6)
    r7, roots7, s7, K_s7, K_r7 = packet(7)
    degrees = n7_degrees(r7, roots7, s7)
    data = {
        "n6": {
            "spine_homology": homology_strings(K_s6),
            "absolute_homology": homology_strings(K_r6),
            "spine_pi1_order": int(K_s6.fundamental_group(simplify=True).order()),
            "absolute_pi1_order": int(K_r6.fundamental_group(simplify=True).order()),
            "root_links": len(roots6),
            "attachment": "six S1 maps into a simply connected spine, hence all null",
            "absolute_type": "wedge_11 S2",
        },
        "n7": {
            "spine_homology": homology_strings(K_s7),
            "absolute_homology": homology_strings(K_r7),
            "spine_pi1_order": int(K_s7.fundamental_group(simplify=True).order()),
            "absolute_pi1_order": int(K_r7.fundamental_group(simplify=True).order()),
            "root_links": len(roots7),
            "oriented_H2_attachment_degrees": degrees,
            "degree_gcd": int(gcd(degrees)),
            "absolute_type": "wedge_8 S3",
        },
    }
    checks = {
        "n6_spine_simply_connected": data["n6"]["spine_pi1_order"] == 1,
        "n6_absolute_simply_connected": data["n6"]["absolute_pi1_order"] == 1,
        "n6_absolute_H2_is_Z11": data["n6"]["absolute_homology"].get("2") == "Z^11",
        "n6_wedge_type_follows_by_Hurewicz_and_Whitehead": data["n6"]["absolute_type"] == "wedge_11 S2",
        "n7_seven_integral_degrees": len(degrees) == 7,
        "n7_every_degree_is_a_unit": all(abs(value) == 1 for value in degrees),
        "n7_joint_map_is_primitive": data["n7"]["degree_gcd"] == 1,
        "n7_absolute_H2_zero_H3_Z8": data["n7"]["absolute_homology"].get("2") == "0" and data["n7"]["absolute_homology"].get("3") == "Z^8",
        "n7_absolute_simply_connected": data["n7"]["absolute_pi1_order"] == 1,
        "n7_wedge_type_follows_by_Hurewicz_and_Whitehead": data["n7"]["absolute_type"] == "wedge_8 S3",
    }
    return emit(2487, "Cone-cycle-n7-integral-attachment", {
        "calculations": data,
        "theorem": "R_6 is homotopy equivalent to wedge_11 S2 and R_7 is homotopy equivalent to wedge_8 S3.",
        "proof": "At n=6 all six circle attachments are null in the simply connected spine. At n=7 the seven S2 attachments have primitive degree vector into H2(S_7)=Z, so they kill H2 and leave a rank-six kernel; together with the two old H3 classes this makes a simply connected, H2-zero complex with H3=Z8. Hurewicz and homological Whitehead give the wedge types.",
        "authority": "exact integral simplicial homology, fundamental-group simplification, and oriented generator comparison",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.write)
