#!/usr/bin/env python3
"""Exact relative Green-layer constructors shared by Theory210 clients."""
from __future__ import annotations

from collections import Counter, deque
from fractions import Fraction

from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory207_parabolic import action_data, diamond_data
from theory207_stabilization import higher_boundaries, parse_chain
from theory209_factorization import diagram_coordinates, tuple_family
from theory209_localization import rank_parameter
from theory210_common import digest


def add_scaled(target, source, scalar=Fraction(1)):
    for key, value in source.items():
        candidate = target.get(key, Fraction(0)) + scalar * value
        if candidate:
            target[key] = candidate
        else:
            target.pop(key, None)


def combine(columns, chain):
    result = {}
    for address, coefficient in chain.items():
        add_scaled(result, columns[address], coefficient)
    return result


def chain_rank(columns):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, index)
    return len(basis.rows)


def integral_echelon(columns):
    basis = IntegralEchelon()
    for index, column in enumerate(columns):
        basis.add(column, index)
    values = [value for row, provenance in basis.rows.values()
              for value in list(row.values()) + list(provenance.values())]
    pivots = list(basis.raw_pivots)
    return basis, {
        "rank": len(basis.rows),
        "raw_pivot_values": sorted({str(value) for value in pivots}),
        "all_raw_pivots_units": all(value in (1, -1) for value in pivots),
        "normalized_rows_integral": all(value.denominator == 1 for value in values),
        "maximum_denominator": max((value.denominator for value in values), default=1),
        "pivot_digest": digest([str(value) for value in pivots]),
    }


def full_reduce(basis, vector):
    vector = dict(vector)
    for pivot in sorted(basis.rows):
        if pivot not in vector:
            continue
        row, _provenance = basis.rows[pivot]
        add_scaled(vector, row, -vector[pivot])
    return vector


def cap_tensor(diagram, n):
    """Tensor a TL_n diagram on the right with the rank-zero TL_2 cap-cup."""
    shifted = [tuple(sorted((left if left < n else left + 4,
                             right if right < n else right + 4)))
               for left, right in diagram]
    return tuple(sorted(shifted + [(n, n + 1), (n + 2, n + 3)]))


def relative_green_complex(n, residue_client):
    action = action_data(n)
    diamonds = diamond_data(action)
    cubes, thetas = higher_boundaries(action, diamonds)
    higher = cubes + thetas
    threshold = (n - 3) // 2
    levels = [rank_parameter(n, diagram) for diagram in action["diagrams"]]

    vertex_all = {index for index, level in enumerate(levels) if level >= threshold}
    vertex_deep = {index for index, level in enumerate(levels) if level >= threshold + 1}
    vertices = sorted(vertex_all - vertex_deep)
    vertex_index = {address: index for index, address in enumerate(vertices)}

    edge_all = {index for index, edge in enumerate(action["edges"])
                if set(edge) <= vertex_all}
    edge_deep = {index for index, edge in enumerate(action["edges"])
                 if set(edge) <= vertex_deep}
    edges = sorted(edge_all - edge_deep)
    edge_index = {address: index for index, address in enumerate(edges)}

    face_all = {index for index, cycle in enumerate(diamonds["cycles"])
                if set(cycle) <= vertex_all}
    face_deep = {index for index, cycle in enumerate(diamonds["cycles"])
                 if set(cycle) <= vertex_deep}
    faces = sorted(face_all - face_deep)
    face_index = {address: index for index, address in enumerate(faces)}

    higher_all = {index for index, column in enumerate(higher)
                  if set(column) <= face_all}
    higher_deep = {index for index, column in enumerate(higher)
                   if set(column) <= face_deep}
    higher_addresses = sorted(higher_all - higher_deep)

    d1 = []
    for address in edges:
        left, right = action["edges"][address]
        column = {}
        if left in vertex_index:
            column[vertex_index[left]] = Fraction(-1)
        if right in vertex_index:
            column[vertex_index[right]] = Fraction(1)
        d1.append(column)
    d2 = [
        {edge_index[edge]: coefficient
         for edge, coefficient in diamonds["boundaries"][address].items()
         if edge in edge_index}
        for address in faces
    ]
    d3 = [
        {face_index[face]: coefficient
         for face, coefficient in higher[address].items()
         if face in face_index}
        for address in higher_addresses
    ]

    admitted = []
    for residue_address, residue in enumerate(residue_client["residues"]):
        global_chain = parse_chain(residue["fundamental_cycle"])
        if not set(global_chain) <= face_all or set(global_chain) <= face_deep:
            continue
        chain = {face_index[face]: coefficient
                 for face, coefficient in global_chain.items() if face in face_index}
        if combine(d2, chain):
            raise ValueError(f"TL{n} projected residue is not a relative cycle")
        admitted.append({
            "address": residue_address, "slot": residue["slot"],
            "chain": chain, "global_chain": global_chain,
        })
    if not admitted:
        raise ValueError(f"TL{n} has no admitted penultimate residue")

    d1_basis, d1_audit = integral_echelon(d1)
    d2_basis, d2_audit = integral_echelon(d2)
    d3_basis, d3_audit = integral_echelon(d3)
    base = admitted[0]["chain"]
    completed_basis, completed_audit = integral_echelon(d3 + [base])
    ranks = [len(d1_basis.rows), len(d2_basis.rows), len(d3_basis.rows)]
    dimensions = [len(vertices), len(edges), len(faces), len(higher_addresses)]
    betti = [
        dimensions[0] - ranks[0],
        dimensions[1] - ranks[0] - ranks[1],
        dimensions[2] - ranks[1] - ranks[2],
        dimensions[3] - ranks[2],
    ]
    residue_scalars = []
    for residue in admitted:
        remainder, provenance = completed_basis.reduce(
            residue["chain"], {"candidate": Fraction(1)})
        if remainder:
            raise ValueError(f"TL{n} admitted residue did not reduce to the base")
        residue_scalars.append(-provenance.get(len(d3), Fraction(0)))

    if any(combine(d1, column) for column in d2):
        raise ValueError(f"TL{n} relative d1*d2 is nonzero")
    if any(combine(d2, column) for column in d3):
        raise ValueError(f"TL{n} relative d2*d3 is nonzero")

    return {
        "n": n, "threshold": threshold, "through_rank": n - 2 * threshold,
        "action": action, "diamonds": diamonds, "cubes": cubes, "thetas": thetas,
        "higher": higher, "levels": levels,
        "vertex_all": vertex_all, "vertex_deep": vertex_deep,
        "edge_all": edge_all, "edge_deep": edge_deep,
        "face_all": face_all, "face_deep": face_deep,
        "higher_all": higher_all, "higher_deep": higher_deep,
        "vertices": vertices, "vertex_index": vertex_index,
        "edges": edges, "edge_index": edge_index,
        "faces": faces, "face_index": face_index,
        "higher_addresses": higher_addresses,
        "d1": d1, "d2": d2, "d3": d3,
        "dimensions": dimensions, "ranks": ranks, "betti": betti,
        "d1_audit": d1_audit, "d2_audit": d2_audit,
        "d3_audit": d3_audit, "completed_audit": completed_audit,
        "kernel_rank": dimensions[2] - ranks[1],
        "admitted": admitted, "base_residue": base,
        "residue_scalars": residue_scalars,
    }


def relative_summary(client):
    return {
        "n": client["n"], "threshold": client["threshold"],
        "through_rank": client["through_rank"],
        "ballot_factor_size": len(tuple_family(client["n"], client["threshold"])),
        "dimensions_C0_to_C3": client["dimensions"],
        "boundary_ranks_d1_to_d3": client["ranks"],
        "betti_H0_to_H3": client["betti"],
        "kernel_d2_rank": client["kernel_rank"],
        "admitted_residues": len(client["admitted"]),
        "admitted_residue_addresses": [row["address"] for row in client["admitted"]],
        "residue_scalar_set": sorted({str(value) for value in client["residue_scalars"]}),
        "d1_lattice": client["d1_audit"],
        "d2_lattice": client["d2_audit"],
        "d3_lattice": client["d3_audit"],
        "native_plus_residue_lattice": client["completed_audit"],
        "native_plus_residue_equals_kernel_rank":
            client["completed_audit"]["rank"] == client["kernel_rank"],
        "base_residue": serial_chain(client["base_residue"]),
        "base_residue_digest": digest(serial_chain(client["base_residue"])),
        "authority": "exact integral sparse incidence with unit-minor saturation certificate",
    }


def normalized_relative_cocycle(client):
    basis = IntegralEchelon()
    for index, column in enumerate(client["d3"]):
        basis.add(column, index)
    remainder = full_reduce(basis, client["base_residue"])
    if not remainder:
        raise ValueError("relative base residue unexpectedly native")
    free_pivot = min(remainder)
    functional = {free_pivot: Fraction(1) / remainder[free_pivot]}
    for pivot in sorted(basis.rows, reverse=True):
        row, _provenance = basis.rows[pivot]
        value = -sum(coefficient * functional.get(face, Fraction(0))
                     for face, coefficient in row.items() if face != pivot)
        if value:
            functional[pivot] = value

    def evaluate(chain):
        return sum(functional.get(face, Fraction(0)) * coefficient
                   for face, coefficient in chain.items())

    native_values = [evaluate(column) for column in client["d3"]]
    residue_values = [evaluate(row["chain"]) for row in client["admitted"]]
    return {
        "functional": functional, "free_pivot": free_pivot,
        "support": len(functional),
        "coefficient_histogram": {
            str(key): value for key, value in sorted(Counter(functional.values()).items(),
                                                      key=lambda row: str(row[0]))
        },
        "integral": all(value.denominator == 1 for value in functional.values()),
        "native_values": native_values, "residue_values": residue_values,
        "all_native_zero": not any(native_values),
        "all_admitted_residues_one": set(residue_values) == {Fraction(1)},
    }


def cap_face_map(small, big):
    diagram_index = {diagram: index for index, diagram in enumerate(big["action"]["diagrams"])}
    vertex_map = {
        address: diagram_index[cap_tensor(diagram, small["n"])]
        for address, diagram in enumerate(small["action"]["diagrams"])
    }
    edge_address = {edge: index for index, edge in enumerate(big["action"]["edges"])}
    edge_map = {
        address: edge_address[tuple(sorted(vertex_map[vertex] for vertex in edge))]
        for address, edge in enumerate(small["action"]["edges"])
    }
    face_address = {frozenset(cycle): index
                    for index, cycle in enumerate(big["diamonds"]["cycles"])}
    face_map = {
        address: face_address[frozenset(vertex_map[vertex] for vertex in cycle)]
        for address, cycle in enumerate(small["diamonds"]["cycles"])
    }
    return vertex_map, edge_map, face_map


def graph_components(vertices, edges):
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    seen, count = set(), 0
    for root in sorted(vertices):
        if root in seen:
            continue
        count += 1
        seen.add(root)
        queue = deque([root])
        while queue:
            vertex = queue.popleft()
            for target in adjacency[vertex]:
                if target not in seen:
                    seen.add(target)
                    queue.append(target)
    return count


def one_sided_complex(client, side="L"):
    if side not in ("L", "R"):
        raise ValueError(side)
    n, k = client["n"], client["threshold"]
    coordinates = [diagram_coordinates(n, diagram) for diagram in client["action"]["diagrams"]]
    fixed = tuple_family(n, k)[0]
    if side == "L":
        high = {index for index, (left, right) in enumerate(coordinates)
                if len(left) == k and right == fixed}
        coordinate = lambda pair: pair[1]
    else:
        high = {index for index, (left, right) in enumerate(coordinates)
                if len(right) == k and left == fixed}
        coordinate = lambda pair: pair[0]
    lower = client["vertex_deep"]
    allowed = high | lower
    active_edges = {
        tuple(sorted((source, target)))
        for (source, (operation_side, _generator)), target in client["action"]["active"].items()
        if operation_side == side
    }
    edges = [address for address, edge in enumerate(client["action"]["edges"])
             if edge in active_edges and set(edge) <= allowed and not set(edge) <= lower]
    edge_index = {address: index for index, address in enumerate(edges)}
    faces_all, faces_deep = set(), set()
    for address, cycle in enumerate(client["diamonds"]["cycles"]):
        same_side = any(all(operation[0] == side for operation in witness["operations"])
                        for witness in client["diamonds"]["families"][cycle])
        if not same_side:
            continue
        if set(cycle) <= allowed:
            faces_all.add(address)
        if set(cycle) <= lower:
            faces_deep.add(address)
    faces = sorted(faces_all - faces_deep)
    face_index = {address: index for index, address in enumerate(faces)}
    higher_all = {index for index, column in enumerate(client["higher"])
                  if set(column) <= faces_all}
    higher_deep = {index for index, column in enumerate(client["higher"])
                   if set(column) <= faces_deep}
    higher = sorted(higher_all - higher_deep)
    vertex_index = {address: index for index, address in enumerate(sorted(high))}
    d1 = []
    for address in edges:
        left, right = client["action"]["edges"][address]
        column = {}
        if left in vertex_index:
            column[vertex_index[left]] = Fraction(-1)
        if right in vertex_index:
            column[vertex_index[right]] = Fraction(1)
        d1.append(column)
    d2 = [
        {edge_index[edge]: coefficient
         for edge, coefficient in client["diamonds"]["boundaries"][address].items()
         if edge in edge_index}
        for address in faces
    ]
    d3 = [
        {face_index[face]: coefficient
         for face, coefficient in client["higher"][address].items()
         if face in face_index}
        for address in higher
    ]
    ranks = [chain_rank(d1), chain_rank(d2), chain_rank(d3)]
    dimensions = [len(high), len(edges), len(faces), len(higher)]
    betti = [dimensions[0] - ranks[0],
             dimensions[1] - ranks[0] - ranks[1],
             dimensions[2] - ranks[1] - ranks[2],
             dimensions[3] - ranks[2]]
    drop_components = sorted({
        coordinate(coordinates[target])
        for (source, (operation_side, _generator)), target in client["action"]["active"].items()
        if operation_side == side and source in high and target in lower
    })
    return {
        "side": side, "fixed_factor": fixed, "high_vertices": sorted(high),
        "edges": edges, "faces": faces, "higher": higher,
        "dimensions": dimensions, "ranks": ranks, "betti": betti,
        "drop_component_coordinates": drop_components,
        "drop_component_count": len(drop_components),
    }
