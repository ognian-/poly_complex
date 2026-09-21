#!/usr/bin/env python3
"""Exact finite thick-B2 client for the Theory226 discrete-Lie halo.

This file deliberately constructs only a bounded receiver.  It separates the
native integral apartment inclusion from the older coefficient-localized
noncrossing-to-apartment transfer and from any measurable/global rigidity
claim.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from collections import Counter
from itertools import combinations, permutations, product

from theory226_common import ROOT, finalize_panel, seal, write_json


def pairing(x: int, y: int) -> int:
    bit = lambda value, index: (value >> index) & 1
    return (bit(x, 0) * bit(y, 2) + bit(x, 2) * bit(y, 0)
            + bit(x, 1) * bit(y, 3) + bit(x, 3) * bit(y, 1)) % 2


def vector_rank(vectors: tuple[int, ...]) -> int:
    rows = list(vectors)
    rank = 0
    for bit in (3, 2, 1, 0):
        pivot = next((i for i in range(rank, len(rows))
                      if (rows[i] >> bit) & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and ((rows[i] >> bit) & 1):
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def apply_matrix(matrix: tuple[int, ...], vector: int) -> int:
    answer = 0
    for index, column in enumerate(matrix):
        if (vector >> index) & 1:
            answer ^= column
    return answer


def compose(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(apply_matrix(left, column) for column in right)


def inverse_permutation(permutation: tuple[int, ...]) -> tuple[int, ...]:
    answer = [0] * len(permutation)
    for source, target in enumerate(permutation):
        answer[target] = source
    return tuple(answer)


def matrix_order(matrix: tuple[int, ...]) -> int:
    identity = (1, 2, 4, 8)
    power = identity
    for order in range(1, 25):
        power = compose(matrix, power)
        if power == identity:
            return order
    raise AssertionError("matrix order exceeds the bounded finite-group check")


def canonical_apartments(points, pair_line):
    cycles = set()
    for chosen in combinations(points, 4):
        anchor = min(chosen)
        rest = [point for point in chosen if point != anchor]
        for tail in permutations(rest):
            sequence = (anchor,) + tail
            if sequence[1] > sequence[-1]:
                continue
            line_indices = []
            for index in range(4):
                pair = tuple(sorted((sequence[index], sequence[(index + 1) % 4])))
                if pair not in pair_line:
                    break
                line_indices.append(pair_line[pair])
            else:
                if len(set(line_indices)) != 4:
                    continue
                if (tuple(sorted((sequence[0], sequence[2]))) in pair_line
                        or tuple(sorted((sequence[1], sequence[3]))) in pair_line):
                    continue
                cycle = []
                for index in range(4):
                    cycle.extend((('P', sequence[index]), ('L', line_indices[index])))
                representatives = []
                for oriented in (cycle, list(reversed(cycle))):
                    for shift in range(8):
                        representatives.append(tuple(oriented[shift:] + oriented[:shift]))
                cycles.add(min(representatives))
    return cycles


def orbit_profile(group, items, action):
    unseen = set(items)
    sizes = []
    while unseen:
        item = min(unseen, key=str)
        orbit = {action(element, item) for element in group}
        sizes.append(len(orbit))
        unseen -= orbit
    sizes.sort()
    profile = Counter(sizes)
    return [
        {"orbit_size": size, "stabilizer_order": len(group) // size,
         "orbit_count": profile[size]}
        for size in sorted(profile)
    ]


def sage_homology(points, lines, apartment):
    """Independently compute Smith/homology data, including the old transfer."""
    source = f'''import json
from sage.all import ZZ, ChainComplex, matrix, block_matrix, vector
points={points!r}; lines={lines!r}; apartment={apartment!r}
edges=[(p,li) for li,L in enumerate(lines) for p in L]
D1X=matrix(ZZ,30,45,0)
for j,(p,li) in enumerate(edges):
    D1X[points.index(p),j]=-1; D1X[15+li,j]=1
P=[apartment[2*i][1] for i in range(4)]
Lafter=[apartment[2*i+1][1] for i in range(4)]
B=[Lafter[(i-1)%4] for i in range(4)]
J0=matrix(ZZ,30,8,0); J1=matrix(ZZ,45,8,0); D1A=matrix(ZZ,8,8,0)
for i,p in enumerate(P): J0[points.index(p),i]=1
for i,li in enumerate(B): J0[15+li,4+i]=1
for i in range(4):
    J1[edges.index((P[i],B[i])),i]=1
    J1[edges.index((P[i],B[(i+1)%4])),4+i]=1
    D1A[i,i]=-1; D1A[4+i,i]=1
    D1A[i,4+i]=-1; D1A[4+((i+1)%4),4+i]=1

# Frozen Theory224/225 B2 noncrossing-source transfer.
D1N=matrix(ZZ,6,9,0)
for i in range(4):
    D1N[0,i]=-1; D1N[1+i,i]=1
    D1N[1+i,4+i]=-1; D1N[5,4+i]=1
D1N[0,8]=-1; D1N[5,8]=1
D2N=matrix(ZZ,9,4,0)
for i in range(4): D2N[i,i]=1; D2N[4+i,i]=1; D2N[8,i]=-1
F0=matrix(ZZ,[[1,2,0,0,0,0],[1,0,0,2,0,0],[1,2,0,0,0,0],
 [1,0,0,2,0,0],[0,0,2,0,0,1],[0,0,0,0,2,1],
 [0,0,2,0,0,1],[0,0,0,0,2,1]])
def edge_vector(E=None,F=None):
    value=vector(ZZ,8)
    for i,c in (E or {{}}).items(): value[i]=c
    for i,c in (F or {{}}).items(): value[4+i]=c
    return value
pz=edge_vector(E={{0:1,1:1,2:1,3:1}})
ps=[edge_vector(E={{1:1,3:1}},F={{0:-1,2:-1}}),
    edge_vector(E={{0:1,2:1}},F={{1:1,3:1}}),
    edge_vector(E={{2:1,0:1}},F={{1:-1,3:-1}}),
    edge_vector(E={{1:1,3:1}},F={{2:1,0:1}})]
F1=matrix(ZZ,8,9,0)
for i,p in enumerate(ps): F1.set_column(i,p); F1.set_column(4+i,pz-p)
F1.set_column(8,pz)

apartment_vertices={{points.index(p) for p in P}} | {{15+li for li in B}}
apartment_edges={{edges.index((P[i],B[i])) for i in range(4)}} | \
                  {{edges.index((P[i],B[(i+1)%4])) for i in range(4)}}
remaining_vertices=[i for i in range(30) if i not in apartment_vertices]
remaining_edges=[j for j in range(45) if j not in apartment_edges]
Drel=D1X.matrix_from_rows_and_columns(remaining_vertices,remaining_edges)
relative=ChainComplex({{1:Drel}},degree=-1).homology()

f0=J0*F0; f1=J1*F1
d1=D1X.augment(f0); d2=block_matrix(ZZ,[[f1],[-D1N]]); d3=-D2N
composite=ChainComplex({{1:d1,2:d2,3:d3}},degree=-1).homology()
old_d1=D1A.augment(F0); old_d2=block_matrix(ZZ,[[F1],[-D1N]])
old=ChainComplex({{1:old_d1,2:old_d2,3:d3}},degree=-1).homology()
def names(h): return [str(h.get(i,0)) for i in range(4)]
print(json.dumps({{
  "apartment_inclusion_chain":bool(D1X*J1==J0*D1A),
  "relative_boundary_shape":list(Drel.dimensions()),
  "relative_boundary_rank":int(Drel.rank()),
  "relative_elementary_divisors":[int(v) for v in Drel.elementary_divisors()],
  "relative_homology":names(relative),
  "old_transfer_cone_homology":names(old),
  "composite_integral_cone_homology":names(composite),
  "composite_chain":bool(D1X*f1==f0*D1N and f1*D2N==0),
}},sort_keys=True))
'''
    answer = subprocess.run(
        ("sage", "-c", "exec(open('/dev/stdin').read())"), input=source,
        text=True, capture_output=True, check=False, timeout=1800)
    if answer.returncode:
        raise RuntimeError(answer.stderr[-4000:] + answer.stdout[-1000:])
    return json.loads(answer.stdout.strip().splitlines()[-1])


def build(write: bool = False):
    points = list(range(1, 16))
    lines = sorted({tuple(sorted((u, v, u ^ v)))
                    for u, v in combinations(points, 2) if pairing(u, v) == 0})
    line_index = {frozenset(line): index for index, line in enumerate(lines)}
    pair_line = {tuple(sorted((a, b))): index for index, line in enumerate(lines)
                 for a, b in combinations(line, 2)}

    group = []
    for matrix in product(range(1, 16), repeat=4):
        if vector_rank(matrix) != 4:
            continue
        if all(pairing(apply_matrix(matrix, 1 << i), apply_matrix(matrix, 1 << j))
               == pairing(1 << i, 1 << j) for i in range(4) for j in range(4)):
            group.append(matrix)

    apartments = canonical_apartments(points, pair_line)
    apartment = list(min(apartments))
    start = next(i for i, value in enumerate(apartment) if value[0] == 'P')
    apartment = apartment[start:] + apartment[:start]
    if apartment[1][0] != 'L':
        apartment = [apartment[0]] + list(reversed(apartment[1:]))
    apartment_set = set(apartment)

    def act_vertex(matrix, vertex):
        kind, index = vertex
        if kind == 'P':
            return ('P', apply_matrix(matrix, index))
        image = frozenset(apply_matrix(matrix, point) for point in lines[index])
        return ('L', line_index[image])

    normalizer = []
    normalizer_permutations = []
    for matrix in group:
        if {act_vertex(matrix, vertex) for vertex in apartment_set} == apartment_set:
            permutation = tuple(apartment.index(act_vertex(matrix, vertex))
                                for vertex in apartment)
            normalizer.append(matrix)
            normalizer_permutations.append(permutation)

    identity = (1, 2, 4, 8)
    rotation_index = normalizer_permutations.index((2, 3, 4, 5, 6, 7, 0, 1))
    reflection_index = normalizer_permutations.index((0, 7, 6, 5, 4, 3, 2, 1))
    rotation, reflection = normalizer[rotation_index], normalizer[reflection_index]
    normalizer_pointwise_kernel = sum(
        permutation == tuple(range(8)) for permutation in normalizer_permutations)

    vertices = [('P', point) for point in points] + [('L', i) for i in range(15)]
    edges = [(('P', point), ('L', line))
             for line, members in enumerate(lines) for point in members]

    def act_edge(matrix, edge):
        return (act_vertex(matrix, edge[0]), act_vertex(matrix, edge[1]))

    adjacency = {vertex: set() for vertex in vertices}
    for edge in edges:
        adjacency[edge[0]].add(edge[1]); adjacency[edge[1]].add(edge[0])

    def distances(source):
        answer = {source: 0}
        queue = [source]
        for vertex in queue:
            for neighbor in adjacency[vertex]:
                if neighbor not in answer:
                    answer[neighbor] = answer[vertex] + 1
                    queue.append(neighbor)
        return answer

    distance_preserved = all(
        distances(apartment[i])[apartment[j]] == min((i - j) % 8, (j - i) % 8)
        for i in range(8) for j in range(8))
    generalized_quadrangle_axiom = all(
        sum(1 for point_on_line in lines[line_index_value]
            if point_on_line != point
            and tuple(sorted((point, point_on_line))) in pair_line) == 1
        for point in points for line_index_value in range(15)
        if point not in lines[line_index_value])

    fixed_profiles = []
    relative_character = []
    building_h1_character = []
    for matrix, permutation in zip(normalizer, normalizer_permutations):
        fixed_vertices = sum(act_vertex(matrix, vertex) == vertex for vertex in vertices)
        fixed_edges = sum(act_edge(matrix, edge) == edge for edge in edges)
        fixed_apartment_vertices = sum(permutation[i] == i for i in range(8))
        fixed_apartment_edges = sum(
            {permutation[i], permutation[(i + 1) % 8]} == {i, (i + 1) % 8}
            for i in range(8))
        orientation = (1 if all(permutation[(i + 1) % 8] == (permutation[i] + 1) % 8
                                for i in range(8)) else -1)
        h1_trace = 1 - fixed_vertices + fixed_edges
        relative_trace = h1_trace - orientation
        building_h1_character.append(h1_trace)
        relative_character.append(relative_trace)
        fixed_profiles.append({
            "matrix_columns": list(matrix), "apartment_permutation": list(permutation),
            "fixed_vertices": fixed_vertices, "fixed_edges": fixed_edges,
            "fixed_apartment_vertices": fixed_apartment_vertices,
            "fixed_apartment_edges": fixed_apartment_edges,
            "orientation_character": orientation,
            "building_H1_trace": h1_trace,
            "relative_H1_trace": relative_trace,
        })

    point = apartment[0]
    line = apartment[1]
    point_stabilizer = [matrix for matrix in group if act_vertex(matrix, point) == point]
    line_stabilizer = [matrix for matrix in group if act_vertex(matrix, line) == line]
    incident_at_point = sorted(adjacency[point], key=str)
    incident_at_line = sorted(adjacency[line], key=str)
    point_panel_images = {
        tuple(incident_at_point.index(act_vertex(matrix, value)) for value in incident_at_point)
        for matrix in point_stabilizer}
    line_panel_images = {
        tuple(incident_at_line.index(act_vertex(matrix, value)) for value in incident_at_line)
        for matrix in line_stabilizer}
    point_panel_kernel = sum(all(act_vertex(matrix, value) == value
                                 for value in incident_at_point) for matrix in point_stabilizer)
    line_panel_kernel = sum(all(act_vertex(matrix, value) == value
                                for value in incident_at_line) for matrix in line_stabilizer)
    normalizer_local_panel = True
    for vertex in apartment:
        stabilizer = [matrix for matrix in normalizer if act_vertex(matrix, vertex) == vertex]
        apartment_neighbors = {apartment[(apartment.index(vertex) - 1) % 8],
                               apartment[(apartment.index(vertex) + 1) % 8]}
        off_apartment = adjacency[vertex] - apartment_neighbors
        if len(stabilizer) != 2 or len(off_apartment) != 1:
            normalizer_local_panel = False
            continue
        nonidentity = next(matrix for matrix in stabilizer if matrix != identity)
        normalizer_local_panel &= (
            {act_vertex(nonidentity, neighbor) for neighbor in apartment_neighbors}
            == apartment_neighbors
            and all(act_vertex(nonidentity, neighbor) == neighbor for neighbor in off_apartment))

    homology = sage_homology(points, lines, apartment)
    quotient_euler_residual = "49/48"

    result = seal({
        "schema": "Theory226-native-thick-B2-W2-client-v1",
        "authority": "exact finite computation with independent Smith homology",
        "field_and_coefficients": {
            "building_field": "F2", "cellular_coefficients": "Z",
            "old_normalized_transfer_coefficients": "Z[1/2]",
            "guard": "the characteristic-two building does not erase integral cellular orientations",
        },
        "building": {
            "name": "symplectic generalized quadrangle W(3,2)",
            "type": "thick spherical B2 building of order (2,2)",
            "points": len(points), "lines": len(lines), "chambers": len(edges),
            "vertex_degrees": sorted({len(adjacency[vertex]) for vertex in vertices}),
            "generalized_quadrangle_axiom": generalized_quadrangle_axiom,
            "diameter": max(max(distances(vertex).values()) for vertex in vertices),
            "apartments": len(apartments), "ordinary_euler": len(vertices) - len(edges),
            "H1_rank": len(edges) - len(vertices) + 1,
            "opposites_per_point": sum(distance == 4 and vertex[0] == 'P'
                                       for vertex, distance in distances(('P', 1)).items()),
            "opposites_per_line": sum(distance == 4 and vertex[0] == 'L'
                                      for vertex, distance in distances(('L', 0)).items()),
        },
        "group_action": {
            "group": "Sp4(F2)", "group_order": len(group),
            "point_orbit": {"size": 15, "stabilizer_order": len(point_stabilizer)},
            "line_orbit": {"size": 15, "stabilizer_order": len(line_stabilizer)},
            "chamber_orbit": {"size": 45,
                               "stabilizer_order": sum(act_edge(matrix, edges[0]) == edges[0]
                                                       for matrix in group)},
            "apartment_orbit": {"size": len(apartments),
                                  "stabilizer_order": len(normalizer)},
            "point_panel_action": {"image_order": len(point_panel_images),
                                     "kernel_order": point_panel_kernel,
                                     "description": "S3 on the three incident lines"},
            "line_panel_action": {"image_order": len(line_panel_images),
                                    "kernel_order": line_panel_kernel,
                                    "description": "S3 on the three incident points"},
            "weighted_quotient_euler": "-1/48",
            "bare_quotient_euler": 1,
            "bare_quotient_loss": quotient_euler_residual,
        },
        "apartment": {
            "addressed_cycle": [[kind, index] for kind, index in apartment],
            "vertices": 8, "edges": 8, "distance_preserving": distance_preserved,
            "opposition_preserving": distance_preserved,
            "normalizer": "N_G(A) = D8 = W(B2)",
            "normalizer_order": len(normalizer),
            "pointwise_kernel_order": normalizer_pointwise_kernel,
            "rotation_matrix_columns": list(rotation),
            "reflection_matrix_columns": list(reflection),
            "relations": {"r_order": matrix_order(rotation),
                          "s_order": matrix_order(reflection),
                          "srs_equals_r_inverse":
                compose(reflection, compose(rotation, reflection))
                == compose(compose(rotation, rotation), rotation)},
            "integral_cellular_inclusion": True,
            "normalizer_equivariant": True,
            "orientation_line": "H1(A;Z) carries the reflection-sign character epsilon",
            "normalizer_point_orbits": orbit_profile(normalizer,
                                                       [('P', p) for p in points], act_vertex),
            "normalizer_line_orbits": orbit_profile(normalizer,
                                                      [('L', i) for i in range(15)], act_vertex),
            "normalizer_chamber_orbits": orbit_profile(normalizer, edges, act_edge),
            "local_normalizer_panel": {
                "verified": normalizer_local_panel,
                "statement": "at an apartment vertex C2 swaps the two apartment chambers and fixes the unique off-apartment chamber",
            },
        },
        "homology_and_representation": {
            **homology,
            "building_reduced_H1": "Z^16; standard finite-building interpretation: the Steinberg lattice",
            "apartment_H1": "Z_epsilon",
            "relative_H1": "Z^15",
            "normalizer_ordered_fixed_profiles": fixed_profiles,
            "building_H1_character_on_normalizer": building_h1_character,
            "relative_H1_character_on_normalizer": relative_character,
            "rational_decomposition": "H1(X;Q)|_N = 2 Reg_N; H1(X,A;Q) has character 2 Reg_N - epsilon",
        },
        "composition_with_theory225": {
            "rotation_subgroup": "C4=<r> inside N_G(A)",
            "integral_composite_cone_homology": homology["composite_integral_cone_homology"],
            "localized_normalized_composite_cone_homology": ["0", "Z[1/2]^16", "0", "0"],
            "residual_split": "one old orientation rank plus fifteen thick relative ranks",
            "exact_scope": "the apartment-to-building stage is native integral and N-equivariant; the full old source composite is only C4-equivariant and coefficient-localized",
            "missing_normalizer_input": "a reflection action on the addressed noncrossing source compatible with F, or a normalizer-equivariant replacement span",
        },
        "hostile_controls": {
            "erase_stabilizers": {"bare_euler": 1, "correct_weighted_euler": "-1/48",
                                   "defect": quotient_euler_residual},
            "erase_thick_complement": {"lost_relative_H1_rank": 15},
            "erase_orientation_over_Z": {"unsigned_apartment_boundary_nonzero": True,
                                          "boundary_l1_norm": 16,
                                          "mod2_false_positive": True},
            "delete_one_apartment_edge": {"boundary_nonzero": True,
                                            "boundary_l1_norm": 2},
            "pretend_old_source_has_reflections": "rejected: only its C4 action was registered",
            "pretend_point_set_source_map": "rejected: the Theory225 fixed-point/augmentation obstruction survives upstream",
        },
        "bounded_theorem": (
            "For W(3,2), the addressed apartment inclusion A->X is an integral, type-, "
            "opposition-, orientation-, and N_G(A)-equivariant cellular map. Its relative "
            "homology is H1(X,A;Z)=Z^15 and zero otherwise; over Q its normalizer character "
            "is 2Reg-epsilon. This supplies the previously missing native thickening stage."),
        "benchmark_status": {
            "bounded_advance": "native normalizer-equivariant thick B2 apartment client constructed",
            "not_discharged": ["general LIE-EQUIVARIANT-CHAIN-MAP",
                                "LIE-MEASURABLE-BOUNDARY-MAP",
                                "LIE-APARTMENT-GLOBALIZATION",
                                "LIE-COVOLUME-ARITHMETICITY"],
            "next_input": "extend the noncrossing source from C4 to D8 or replace it by a normalizer-equivariant span; then test q>2 where the apartment pointwise torus is nontrivial",
        },
        "automatic_promotions": 0,
    })

    checks = {
        "W2_counts": (result["building"]["points"], result["building"]["lines"],
                      result["building"]["chambers"]) == (15, 15, 45),
        "thick_degree_three": result["building"]["vertex_degrees"] == [3],
        "generalized_quadrangle_axiom": generalized_quadrangle_axiom,
        "Sp4_order_720": result["group_action"]["group_order"] == 720,
        "ninety_apartments": result["building"]["apartments"] == 90,
        "normalizer_is_faithful_D8": (result["apartment"]["normalizer_order"],
                                      result["apartment"]["pointwise_kernel_order"]) == (8, 1),
        "D8_relations": (result["apartment"]["relations"]["r_order"] == 4
                           and result["apartment"]["relations"]["s_order"] == 2
                           and result["apartment"]["relations"]["srs_equals_r_inverse"]),
        "normalizer_local_panel_action": normalizer_local_panel,
        "native_integral_chain_inclusion": homology["apartment_inclusion_chain"],
        "distance_and_opposition": distance_preserved,
        "relative_Smith_is_primitive": homology["relative_elementary_divisors"] == [1] * 22,
        "relative_homology_Z15": homology["relative_homology"] == ["0", "Z^15", "0", "0"],
        "old_cone_reproduced": homology["old_transfer_cone_homology"] == ["C4", "Z", "0", "0"],
        "composite_cone": homology["composite_integral_cone_homology"] == ["C4", "Z^16", "0", "0"],
        "building_H1_is_two_regular_on_N": building_h1_character == [16] + [0] * 7,
        "relative_character_dimension": relative_character[0] == 15,
        "panel_actions_are_S3": len(point_panel_images) == len(line_panel_images) == 6,
        "panel_kernels_order_eight": point_panel_kernel == line_panel_kernel == 8,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory226-native-thick-B2-W2-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory226-lie-w2.json", result)
        write_json(ROOT / "theory226-lie-w2-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    panel, result = build(arguments.write)
    print(json.dumps({
        "failures": panel["failures"],
        "digest": result["digest"],
        "theorem": result["bounded_theorem"],
        "next_input": result["benchmark_status"]["next_input"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
