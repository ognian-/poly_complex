#!/usr/bin/env python3
"""Exact recursive, occurrence, and rank-four helpers for Theory211."""
from __future__ import annotations

import itertools
from collections import Counter, defaultdict, deque
from fractions import Fraction

from theory204_k7_two_lift import operations_commute
from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory205_k7_threefaces import orient_three_boundary
from theory209_factorization import diagram_coordinates, tuple_family
from theory210_math import (
    add_scaled, cap_face_map, chain_rank, combine, full_reduce,
)


def signed_equal(left, right):
    """Return the unit sign relating two nonzero sparse columns, or None."""
    left = {key: Fraction(value) for key, value in left.items() if value}
    right = {key: Fraction(value) for key, value in right.items() if value}
    if not left or set(left) != set(right):
        return None
    pivot = min(left)
    ratio = left[pivot] / right[pivot]
    if ratio not in (Fraction(1), Fraction(-1)):
        return None
    return ratio if left == {key: ratio * value for key, value in right.items()} else None


def cap_tuple(value, n):
    """East-coordinate effect of tensoring a TL_n factor with the TL_2 cap."""
    return (n + 1,) + tuple(value)


def cap_forest_parent(value, target_n):
    """Parent in T_(target_n,k); roots have largest coordinate target_n-1."""
    value = tuple(value)
    if not value or value[0] == target_n - 1:
        return None
    return (value[0] + 1,) + value[1:]


def cap_forest_depth(value, target_n):
    return 0 if not value else target_n - 1 - value[0]


def cap_forest_symbolic_contract():
    """The finite arithmetic obligations used in the all-size tuple proof."""
    return {
        "ambient": "T_(n+2,k+1): y_i <= n+3-2i for one-based i",
        "root_criterion": "y_1=n+1",
        "root_tail_bound": "y_(j+1)<=n+1-2j, hence tail(y) in T_(n,k)",
        "parent": "(y_1,y_2,...)->(y_1+1,y_2,...) when y_1<n+1",
        "parent_strictness": "y_1+1>y_2 follows from y_1>y_2",
        "parent_bound": "y_1+1<=n+1",
        "rank_function": "n+1-y_1 decreases by one",
        "root_tail_bijection": "x <-> (n+1,x)",
        "authority": "symbolic integer inequalities for every n,k",
    }


def cap_forest_client(source_n, k):
    target_n = source_n + 2
    source = tuple_family(source_n, k)
    target = tuple_family(target_n, k + 1)
    target_set = set(target)
    roots = tuple(value for value in target if value[0] == target_n - 1)
    root_images = tuple(cap_tuple(value, source_n) for value in source)
    parent = {value: cap_forest_parent(value, target_n) for value in target}
    paths = {}
    for value in target:
        path, cursor = [value], value
        while parent[cursor] is not None:
            cursor = parent[cursor]
            path.append(cursor)
        paths[value] = tuple(path)
    return {
        "source_n": source_n, "target_n": target_n, "source_k": k,
        "source": source, "target": target, "roots": roots,
        "root_images": root_images, "parent": parent, "paths": paths,
        "root_bijection": set(roots) == set(root_images),
        "all_parents_valid": all(value is None or value in target_set for value in parent.values()),
        "depth_exact": all(len(path) - 1 == cap_forest_depth(value, target_n)
                           for value, path in paths.items()),
        "all_paths_end_at_roots": all(path[-1] in roots for path in paths.values()),
        "maximum_depth": max(map(len, paths.values()), default=1) - 1,
    }


def native_parent_audit(client):
    """Audit that the tuple parent is the indicated native TL action."""
    action = client["action"]
    n, k = client["n"], client["threshold"]
    coordinates = [diagram_coordinates(n, diagram) for diagram in action["diagrams"]]
    rows, failures = [], []
    for coordinate_position, side in ((0, "L"), (1, "R")):
        for source, pair in enumerate(coordinates):
            value = pair[coordinate_position]
            if len(value) != k or not value or value[0] >= n - 1:
                continue
            expected = cap_forest_parent(value, n)
            operation = (side, value[0])
            target = action["active"].get((source, operation))
            passed = (target is not None and
                      coordinates[target][coordinate_position] == expected and
                      coordinates[target][1 - coordinate_position] == pair[1 - coordinate_position])
            row = {
                "source": source, "target": target, "side": side,
                "generator": value[0], "tuple": value, "parent": expected,
                "other_factor": pair[1 - coordinate_position], "passed": passed,
            }
            rows.append(row)
            if not passed:
                failures.append(row)
    return {
        "n": n, "audited_occurrences": len(rows), "failures": failures,
        "all_native": not failures,
        "generator_rule": "the zero-based generator index equals the old largest East coordinate",
        "authority": "exact finite Jones-diagram multiplication",
    }


def recursive_fixed_factor(n):
    core = 3 if n % 2 else 4
    return tuple(range(n - 1, core, -2))


def one_sided_fixed_complex(client, side="L", fixed=None):
    """Theory210's one-sided receiver with an explicit, cap-compatible factor."""
    if side not in ("L", "R"):
        raise ValueError(side)
    n, k = client["n"], client["threshold"]
    fixed = recursive_fixed_factor(n) if fixed is None else tuple(fixed)
    if fixed not in tuple_family(n, k):
        raise ValueError(f"{fixed} is not in T_({n},{k})")
    coordinates = [diagram_coordinates(n, diagram) for diagram in client["action"]["diagrams"]]
    fixed_position = 1 if side == "L" else 0
    variable_position = 0 if side == "L" else 1
    high = {index for index, pair in enumerate(coordinates)
            if len(pair[variable_position]) == k and pair[fixed_position] == fixed}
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
    vertices = sorted(high)
    vertex_index = {address: index for index, address in enumerate(vertices)}
    d1 = []
    for address in edges:
        left, right = client["action"]["edges"][address]
        column = {}
        if left in vertex_index:
            column[vertex_index[left]] = Fraction(-1)
        if right in vertex_index:
            column[vertex_index[right]] = Fraction(1)
        d1.append(column)
    d2 = [{edge_index[edge]: coefficient
           for edge, coefficient in client["diamonds"]["boundaries"][address].items()
           if edge in edge_index} for address in faces]
    d3 = [{face_index[face]: coefficient
           for face, coefficient in client["higher"][address].items()
           if face in face_index} for address in higher]
    ranks = [chain_rank(columns) for columns in (d1, d2, d3)]
    dimensions = [len(vertices), len(edges), len(faces), len(higher)]
    betti = [dimensions[0] - ranks[0], dimensions[1] - ranks[0] - ranks[1],
             dimensions[2] - ranks[1] - ranks[2], dimensions[3] - ranks[2]]
    return {
        "n": n, "side": side, "fixed_factor": fixed, "vertices": vertices,
        "edges": edges, "faces": faces, "higher": higher,
        "d1": d1, "d2": d2, "d3": d3,
        "dimensions": dimensions, "ranks": ranks, "betti": betti,
        "chain_complex": (not any(combine(d1, column) for column in d2) and
                          not any(combine(d2, column) for column in d3)),
    }


def solve_integral_span(columns, vector):
    basis = IntegralEchelon()
    for address, column in enumerate(columns):
        basis.add(column, address)
    remainder, provenance = basis.reduce(vector, {"candidate": Fraction(1)})
    if remainder:
        return None
    solution = {address: -coefficient for address, coefficient in provenance.items()
                if address != "candidate" and coefficient}
    if any(value.denominator != 1 for value in solution.values()):
        return None
    if combine(columns, solution) != vector:
        raise ValueError("span provenance did not reconstruct the requested vector")
    return solution


def cap_chain_map(small, big):
    """Cap maps through degree three, with an explicit integral d3 lift."""
    vertex_global, edge_global, face_global = cap_face_map(small, big)
    maps = []
    for small_index, big_index, global_map in (
        (small["vertex_index"], big["vertex_index"], vertex_global),
        (small["edge_index"], big["edge_index"], edge_global),
        (small["face_index"], big["face_index"], face_global),
    ):
        maps.append([
            {big_index[global_map[address]]: Fraction(1)}
            for address in sorted(small_index, key=small_index.get)
        ])
    f0, f1, f2 = maps
    native_basis = IntegralEchelon()
    for address, column in enumerate(big["d3"]):
        native_basis.add(column, address)
    f3, lifts = [], []
    for address, column in enumerate(small["d3"]):
        mapped = combine(f2, column)
        remainder, provenance = native_basis.reduce(mapped, {"candidate": Fraction(1)})
        solution = {target: -coefficient for target, coefficient in provenance.items()
                    if target != "candidate" and coefficient}
        if remainder or any(value.denominator != 1 for value in solution.values()):
            raise ValueError(f"no integral degree-three cap lift at TL{small['n']}:{address}")
        if combine(big["d3"], solution) != mapped:
            raise ValueError("degree-three cap lift failed reconstruction")
        f3.append(solution)
        lifts.append({"source": address, "support": len(solution),
                      "coefficients": sorted({str(value) for value in solution.values()}),
                      "lift": serial_chain(solution)})
    chain_checks = [
        all(combine(big["d1"], f1[index]) == combine(f0, column)
            for index, column in enumerate(small["d1"])),
        all(combine(big["d2"], f2[index]) == combine(f1, column)
            for index, column in enumerate(small["d2"])),
        all(combine(big["d3"], f3[index]) == combine(f2, column)
            for index, column in enumerate(small["d3"])),
    ]
    return {"small_n": small["n"], "big_n": big["n"],
            "maps": [f0, f1, f2, f3], "lifts": lifts,
            "all_integral": all(all(value.denominator == 1 for value in column.values())
                                for mapping in (f0, f1, f2, f3) for column in mapping),
            "chain_checks": chain_checks, "is_chain_map": all(chain_checks)}


def mapping_cone_homology(small, big, chain_map):
    """Rational rank profile of Cone(small -> big), retaining integral columns."""
    a_dims, b_dims = small["dimensions"], big["dimensions"]
    da = [None, small["d1"], small["d2"], small["d3"]]
    db = [None, big["d1"], big["d2"], big["d3"]]
    maps = chain_map["maps"]
    cone_dims = [(b_dims[degree] if degree < len(b_dims) else 0) +
                 (a_dims[degree - 1] if degree else 0)
                 for degree in range(5)]
    boundaries = [None]
    for degree in range(1, 5):
        target_b = b_dims[degree - 1]
        columns = []
        if degree <= 3:
            columns.extend(dict(column) for column in db[degree])
        for address in range(a_dims[degree - 1]):
            column = dict(maps[degree - 1][address])
            if degree > 1:
                for target, coefficient in da[degree - 1][address].items():
                    column[target_b + target] = -coefficient
            columns.append(column)
        boundaries.append(columns)
    ranks = [chain_rank(boundaries[degree]) for degree in range(1, 5)]
    betti = []
    for degree, dimension in enumerate(cone_dims):
        incoming = ranks[degree] if degree < 4 else ranks[3]
        # ranks[j] is d_(j+1); outgoing at degree q is d_q.
        outgoing = ranks[degree - 1] if degree > 0 else 0
        incoming_next = ranks[degree] if degree < len(ranks) else 0
        betti.append(dimension - outgoing - incoming_next)
    chain_zero = all(not combine(boundaries[degree - 1], column)
                     for degree in range(2, 5) for column in boundaries[degree])
    return {"dimensions_C0_to_C4": cone_dims,
            "boundary_ranks_d1_to_d4": ranks,
            "betti_H0_to_H4": betti, "chain_complex": chain_zero,
            "integral_columns": all(value.denominator == 1
                                    for cols in boundaries[1:]
                                    for column in cols for value in column.values())}


def _cube_vertices(action, source, operations):
    vertices = {0: source}
    for mask in range(1, 1 << len(operations)):
        candidates = set()
        for coordinate in range(len(operations)):
            if not (mask >> coordinate) & 1:
                continue
            prior = mask ^ (1 << coordinate)
            if prior not in vertices:
                continue
            target = action["active"].get((vertices[prior], operations[coordinate]))
            candidates.add(target)
        if None in candidates or len(candidates) != 1:
            return None
        vertices[mask] = candidates.pop()
    return vertices if len(set(vertices.values())) == (1 << len(operations)) else None


def occurrence_complex(client):
    """Fine occurrence complex and signed fold to the relative incidence complex."""
    action, diamonds = client["action"], client["diamonds"]
    global_edge_index = {edge: index for index, edge in enumerate(action["edges"])}

    # Construct in the filtered "all" subcomplex first.  Deep cells are needed
    # to orient a higher boundary even though they vanish in the relative quotient.
    all_edge_records, all_edge_key = [], {}
    for (source, operation), target in sorted(action["active"].items()):
        global_edge = global_edge_index[tuple(sorted((source, target)))]
        if global_edge not in client["edge_all"]:
            continue
        sign = Fraction(1 if source < target else -1)
        address = len(all_edge_records)
        all_edge_key[source, operation, target] = address
        all_edge_records.append({
            "source": source, "operation": operation, "target": target,
            "global_coarse": global_edge, "sign": sign,
            "deep": global_edge in client["edge_deep"],
        })
    edge_records, relative_edge_from_all = [], {}
    for all_address, row in enumerate(all_edge_records):
        if row["deep"]:
            continue
        relative_edge_from_all[all_address] = len(edge_records)
        edge_records.append({**row, "coarse": client["edge_index"][row["global_coarse"]]})
    fine_d1 = []
    for row in edge_records:
        column = {}
        if row["source"] in client["vertex_index"]:
            column[client["vertex_index"][row["source"]]] = Fraction(-1)
        if row["target"] in client["vertex_index"]:
            column[client["vertex_index"][row["target"]]] = Fraction(1)
        fine_d1.append(column)
    p1 = [(row["coarse"], row["sign"]) for row in edge_records]

    all_witness_records, all_witness_key, all_d2 = [], {}, []
    witness_records, relative_witness_from_all, fine_d2, p2 = [], {}, [], []
    for global_face in sorted(client["face_all"]):
        cycle = diamonds["cycles"][global_face]
        for witness in diamonds["families"][cycle]:
            source, sink = witness["source"], witness["sink"]
            first, second = witness["operations"]
            a = action["active"][source, first]
            b = action["active"][source, second]
            terms = ((source, first, a, 1), (a, second, sink, 1),
                     (source, second, b, -1), (b, first, sink, -1))
            full_column = {
                all_edge_key[left, operation, right]: Fraction(coefficient)
                for left, operation, right, coefficient in terms
                if (left, operation, right) in all_edge_key
            }
            all_address = len(all_witness_records)
            key = (source, sink, tuple(first), tuple(second))
            all_witness_key[key] = all_address
            all_witness_records.append({
                "source": source, "sink": sink, "operations": (first, second),
                "intermediates": (a, b), "global_coarse": global_face,
                "deep": global_face in client["face_deep"],
            })
            all_d2.append(full_column)
            if global_face in client["face_deep"]:
                continue
            local_face = client["face_index"][global_face]
            column = {relative_edge_from_all[edge]: coefficient
                      for edge, coefficient in full_column.items()
                      if edge in relative_edge_from_all}
            pushed = _push_column(column, p1)
            sign = signed_equal(pushed, client["d2"][local_face])
            if sign is None:
                raise ValueError("occurrence square does not project to its incidence face")
            relative_witness_from_all[all_address] = len(witness_records)
            witness_records.append({**all_witness_records[-1],
                                    "coarse": local_face, "sign": sign})
            fine_d2.append(column)
            p2.append((local_face, sign))

    # Coarse higher-column lookup includes both orientations.
    higher_lookup = defaultdict(list)
    for address, column in enumerate(client["d3"]):
        higher_lookup[tuple(sorted(column.items()))].append((address, Fraction(1)))
        higher_lookup[tuple(sorted((key, -value) for key, value in column.items()))].append(
            (address, Fraction(-1)))

    fine_d3, higher_records, p3 = [], [], []

    def add_higher(kind, full_incident, metadata):
        full_incident = tuple(full_incident)
        try:
            signs = orient_three_boundary(full_incident, all_d2)
        except ValueError:
            return False
        global_faces = {all_witness_records[face]["global_coarse"]
                        for face in full_incident}
        if not global_faces <= client["face_all"] or global_faces <= client["face_deep"]:
            return False
        column = {
            relative_witness_from_all[face]: Fraction(signs[face])
            for face in full_incident if face in relative_witness_from_all
        }
        pushed = {}
        for face, coefficient in column.items():
            coarse, sign = p2[face]
            add_scaled(pushed, {coarse: sign}, coefficient)
        matches = higher_lookup.get(tuple(sorted(pushed.items())), ())
        if not matches:
            return False
        coarse, sign = matches[0]
        fine_d3.append(column)
        p3.append((coarse, sign))
        higher_records.append({"kind": kind, "fine_faces": tuple(sorted(column)),
                               "all_fine_faces": full_incident,
                               "coarse": coarse, "sign": sign, **metadata})
        return True

    operations = action["operations"]
    for source in range(len(action["diagrams"])):
        for triple in itertools.combinations(operations, 3):
            if not all(operations_commute(left, right)
                       for left, right in itertools.combinations(triple, 2)):
                continue
            vertices = _cube_vertices(action, source, triple)
            if vertices is None:
                continue
            incident = []
            valid = True
            for coordinate in range(3):
                other = [index for index in range(3) if index != coordinate]
                for bit in (0, 1):
                    base_mask = bit << coordinate
                    start = vertices[base_mask]
                    sink = vertices[base_mask | (1 << other[0]) | (1 << other[1])]
                    ops = tuple(sorted((triple[other[0]], triple[other[1]])))
                    key = (start, sink, tuple(ops[0]), tuple(ops[1]))
                    if key not in all_witness_key:
                        valid = False
                        break
                    incident.append(all_witness_key[key])
                if not valid:
                    break
            if valid:
                add_higher("cube-occurrence", incident,
                           {"source": source, "operations": triple,
                            "vertices": tuple(vertices[index] for index in sorted(vertices))})

    endpoint_graphs = defaultdict(lambda: defaultdict(list))
    for address, row in enumerate(all_witness_records):
        pair = tuple(sorted(row["intermediates"]))
        endpoint_graphs[row["source"], row["sink"]][pair].append(address)
    for endpoints, graph in sorted(endpoint_graphs.items()):
        intermediates = sorted({vertex for pair in graph for vertex in pair})
        for triple in itertools.combinations(intermediates, 3):
            pairs = list(itertools.combinations(triple, 2))
            if not all(tuple(sorted(pair)) in graph for pair in pairs):
                continue
            for incident in itertools.product(*(graph[tuple(sorted(pair))] for pair in pairs)):
                if len(set(incident)) != 3:
                    continue
                add_higher("theta-occurrence", incident,
                           {"endpoints": endpoints, "intermediates": triple})

    p0 = [(address, Fraction(1)) for address in range(len(client["vertices"]))]
    fine_dims = [len(p0), len(p1), len(p2), len(p3)]
    fine_ranks = [chain_rank(fine_d1), chain_rank(fine_d2), chain_rank(fine_d3)]
    fine_betti = [fine_dims[0] - fine_ranks[0],
                  fine_dims[1] - fine_ranks[0] - fine_ranks[1],
                  fine_dims[2] - fine_ranks[1] - fine_ranks[2],
                  fine_dims[3] - fine_ranks[2]]
    maps = [p0, p1, p2, p3]
    coarse_dims = client["dimensions"]
    surjective = [set(target for target, _sign in mapping) == set(range(coarse_dims[degree]))
                  for degree, mapping in enumerate(maps)]
    chain_checks = [
        all(_push_column(fine_d1[index], p0) == _unit_column(*p1[index], client["d1"])
            for index in range(len(p1))),
        all(_push_column(fine_d2[index], p1) == _unit_column(*p2[index], client["d2"])
            for index in range(len(p2))),
        all(_push_column(fine_d3[index], p2) == _unit_column(*p3[index], client["d3"])
            for index in range(len(p3))),
    ]
    return {
        "n": client["n"], "edge_records": edge_records,
        "witness_records": witness_records, "higher_records": higher_records,
        "d1": fine_d1, "d2": fine_d2, "d3": fine_d3, "maps": maps,
        "dimensions": fine_dims, "ranks": fine_ranks, "betti": fine_betti,
        "surjective_by_degree": surjective, "chain_checks": chain_checks,
        "is_chain_map": all(chain_checks),
    }


def _push_column(column, mapping):
    result = {}
    for address, coefficient in column.items():
        target, sign = mapping[address]
        add_scaled(result, {target: sign}, coefficient)
    return result


def _unit_column(target, sign, columns):
    return {address: sign * value for address, value in columns[target].items()}


def fibre_kernel_basis(mapping, target_size):
    fibres = [[] for _ in range(target_size)]
    for address, (target, sign) in enumerate(mapping):
        fibres[target].append((address, Fraction(sign)))
    basis, metadata = [], []
    for target, fibre in enumerate(fibres):
        if not fibre:
            continue
        base, base_sign = fibre[0]
        for address, sign in fibre[1:]:
            basis.append({address: Fraction(1), base: -sign / base_sign})
            metadata.append({"target": target, "base": base, "address": address,
                             "base_sign": base_sign, "sign": sign})
    return basis, metadata, fibres


def kernel_coordinates(vector, metadata, fibres, context=None):
    vector = {key: Fraction(value) for key, value in vector.items() if value}
    result = {}
    if context is None:
        context = {
            "by_address": {row["address"]: index for index, row in enumerate(metadata)},
            "address_info": {address: (target, sign, offset)
                             for target, fibre in enumerate(fibres)
                             for offset, (address, sign) in enumerate(fibre)},
            "basis": [{row["address"]: Fraction(1),
                       row["base"]: -row["sign"] / row["base_sign"]}
                      for row in metadata],
        }
    by_address, address_info = context["by_address"], context["address_info"]
    totals = defaultdict(Fraction)
    for address, coefficient in vector.items():
        target, sign, offset = address_info[address]
        totals[target] += coefficient * sign
        if offset:
            result[by_address[address]] = coefficient
    if any(totals.values()):
        raise ValueError(f"column is not in signed fibre kernel: {dict(totals)}")
    reconstructed = {}
    for address, coefficient in result.items():
        add_scaled(reconstructed, context["basis"][address], coefficient)
    if reconstructed != vector:
        raise ValueError("fibre-kernel coordinates failed reconstruction")
    return result


def collision_kernel(client, occurrence):
    coarse_dims = client["dimensions"]
    bases, metadata, fibres = [], [], []
    for degree, mapping in enumerate(occurrence["maps"]):
        rows = fibre_kernel_basis(mapping, coarse_dims[degree])
        bases.append(rows[0]); metadata.append(rows[1]); fibres.append(rows[2])
    contexts = [{
        "by_address": {row["address"]: index for index, row in enumerate(metadata[degree])},
        "address_info": {address: (target, sign, offset)
                         for target, fibre in enumerate(fibres[degree])
                         for offset, (address, sign) in enumerate(fibre)},
        "basis": bases[degree],
    } for degree in range(4)]
    kd1 = []  # K0 is zero because p0 is the identity.
    kd2 = [kernel_coordinates(combine(occurrence["d2"], column), metadata[1], fibres[1], contexts[1])
           for column in bases[2]]
    kd3 = [kernel_coordinates(combine(occurrence["d3"], column), metadata[2], fibres[2], contexts[2])
           for column in bases[3]]
    dims = [len(rows) for rows in bases]
    ranks = [0, chain_rank(kd2), chain_rank(kd3)]
    betti = [0, dims[1] - ranks[1], dims[2] - ranks[1] - ranks[2], dims[3] - ranks[2]]
    return {
        "n": client["n"], "dimensions_K0_to_K3": dims,
        "boundary_ranks": ranks, "betti_H0_to_H3": betti,
        "d2": kd2, "d3": kd3,
        "chain_complex": not any(combine(kd2, column) for column in kd3),
        "fibre_profiles": [sorted(len(fibre) for fibre in degree_fibres)
                           for degree_fibres in fibres],
        "all_basis_coefficients_units": all(
            value in (Fraction(1), Fraction(-1))
            for degree in bases for column in degree for value in column.values()),
    }


def coarse_higher_metadata(client):
    """Reconstruct the metadata discarded by Theory207's boundary-only API."""
    action, diamonds = client["action"], client["diamonds"]
    operations, active = action["operations"], action["active"]
    cycles, families = diamonds["cycles"], diamonds["families"]
    face_address = {frozenset(cycle): index for index, cycle in enumerate(cycles)}
    cube_families = {}
    for source in range(len(action["diagrams"])):
        for triple in itertools.combinations(operations, 3):
            if not all(operations_commute(left, right)
                       for left, right in itertools.combinations(triple, 2)):
                continue
            vertices = _cube_vertices(action, source, triple)
            if vertices is None:
                continue
            faces, valid = [], True
            for coordinate in range(3):
                for bit in (0, 1):
                    key = frozenset(value for mask, value in vertices.items()
                                    if (mask >> coordinate) & 1 == bit)
                    if key not in face_address:
                        valid = False
                        break
                    faces.append(face_address[key])
                if not valid:
                    break
            if valid:
                cube_families.setdefault(tuple(sorted(faces)), {
                    "source": source, "operations": triple,
                    "vertices": tuple(sorted(vertices.values())),
                })
    cubes = []
    for address, faces in enumerate(sorted(cube_families)):
        row = cube_families[faces]
        cubes.append({"kind": "cube", "address": address, "faces": faces, **row})

    endpoint_graphs = defaultdict(lambda: defaultdict(set))
    for face, cycle in enumerate(cycles):
        for witness in families[cycle]:
            endpoint_graphs[witness["source"], witness["sink"]][
                witness["intermediates"]].add(face)
    theta_families = {}
    for endpoints, path_graph in endpoint_graphs.items():
        intermediate = sorted({vertex for edge in path_graph for vertex in edge})
        for triple in itertools.combinations(intermediate, 3):
            pairs = list(itertools.combinations(triple, 2))
            if not all(tuple(sorted(pair)) in path_graph for pair in pairs):
                continue
            for faces in itertools.product(*(path_graph[tuple(sorted(pair))] for pair in pairs)):
                if len(set(faces)) == 3:
                    theta_families.setdefault(tuple(sorted(faces)), {
                        "endpoints": endpoints, "intermediates": triple,
                    })
    offset = len(cubes)
    thetas = []
    for theta_address, faces in enumerate(sorted(theta_families)):
        thetas.append({"kind": "theta", "address": offset + theta_address,
                       "faces": faces, **theta_families[faces]})
    if len(cubes) != len(client["cubes"]) or len(thetas) != len(client["thetas"]):
        raise ValueError("higher metadata reconstruction changed Theory207 addresses")
    for row in cubes + thetas:
        expected = client["higher"][row["address"]]
        signs = orient_three_boundary(row["faces"], diamonds["boundaries"])
        actual = {face: Fraction(signs[face]) for face in row["faces"]}
        if signed_equal(actual, expected) is None:
            raise ValueError("higher metadata orientation mismatch")
    return cubes, thetas


def native_four_completion(client, include_theta_prisms=True):
    """Enumerate honest four-cubes and incidence-complete theta prisms."""
    action, diamonds = client["action"], client["diamonds"]
    cubes, thetas = coarse_higher_metadata(client)
    cube_by_vertices = {frozenset(row["vertices"]): row["address"] for row in cubes}
    theta_by_shape = {
        (tuple(row["endpoints"]), tuple(row["intermediates"])): row["address"]
        for row in thetas
    }
    local_higher = {global_address: local
                    for local, global_address in enumerate(client["higher_addresses"])}
    records, d4, seen = [], [], set()

    def register(kind, facets, metadata):
        facets = tuple(sorted(facets))
        if facets in seen or not set(facets) <= client["higher_all"] or set(facets) <= client["higher_deep"]:
            return False
        try:
            signs = orient_three_boundary(facets, client["higher"])
        except ValueError:
            return False
        column = {local_higher[facet]: Fraction(signs[facet])
                  for facet in facets if facet in local_higher}
        if combine(client["d3"], column):
            raise ValueError("registered rank-four boundary is not a relative cycle")
        seen.add(facets)
        d4.append(column)
        records.append({"kind": kind, "global_facets": facets,
                        "relative_facets": tuple(sorted(column)), **metadata})
        return True

    operations = action["operations"]
    for source in range(len(action["diagrams"])):
        for quadruple in itertools.combinations(operations, 4):
            if not all(operations_commute(left, right)
                       for left, right in itertools.combinations(quadruple, 2)):
                continue
            vertices = _cube_vertices(action, source, quadruple)
            if vertices is None:
                continue
            facets, valid = [], True
            for coordinate in range(4):
                for bit in (0, 1):
                    key = frozenset(value for mask, value in vertices.items()
                                    if (mask >> coordinate) & 1 == bit)
                    if key not in cube_by_vertices:
                        valid = False
                        break
                    facets.append(cube_by_vertices[key])
                if not valid:
                    break
            if valid:
                register("four-cube", facets, {
                    "source": source, "operations": quadruple,
                    "vertices": tuple(sorted(vertices.values())),
                })

    if include_theta_prisms:
        for theta in thetas:
            old_vertices = set(theta["endpoints"]) | set(theta["intermediates"])
            for operation in operations:
                image = {vertex: action["active"].get((vertex, operation))
                         for vertex in old_vertices}
                if None in image.values() or len(set(image.values())) != len(image):
                    continue
                new_endpoints = tuple(image[vertex] for vertex in theta["endpoints"])
                new_intermediates = tuple(sorted(image[vertex]
                                                 for vertex in theta["intermediates"]))
                new_theta = theta_by_shape.get((new_endpoints, new_intermediates))
                if new_theta is None:
                    continue
                side_cubes, valid = [], True
                for face in theta["faces"]:
                    old_face_vertices = set(diamonds["cycles"][face])
                    prism_vertices = frozenset(old_face_vertices |
                                               {image[vertex] for vertex in old_face_vertices})
                    if prism_vertices not in cube_by_vertices:
                        valid = False
                        break
                    side_cubes.append(cube_by_vertices[prism_vertices])
                if valid:
                    register("theta-prism", [theta["address"], new_theta, *side_cubes], {
                        "source_theta": theta["address"], "target_theta": new_theta,
                        "operation": operation,
                    })

    rank = chain_rank(d4)
    dimensions = client["dimensions"] + [len(d4)]
    ranks = client["ranks"] + [rank]
    betti = client["betti"][:3] + [client["betti"][3] - rank, len(d4) - rank]
    return {
        "n": client["n"], "records": records, "d4": d4,
        "four_cubes": sum(row["kind"] == "four-cube" for row in records),
        "theta_prisms": sum(row["kind"] == "theta-prism" for row in records),
        "dimensions_C0_to_C4": dimensions,
        "boundary_ranks_d1_to_d4": ranks,
        "betti_H0_to_H4": betti,
        "d4_rank": rank,
        "all_boundaries_are_cycles": not any(combine(client["d3"], column) for column in d4),
    }


def homology_three_representatives(client, four_completion):
    """Integral dependency representatives for H3 after the registered d4 image."""
    cycle_echelon = IntegralEchelon()
    cycles = []
    for address, column in enumerate(client["d3"]):
        independent, relation = cycle_echelon.add(column, address)
        if not independent:
            relation = {key: value for key, value in relation.items() if value}
            if combine(client["d3"], relation):
                raise ValueError("d3 dependency is not a cycle")
            cycles.append(relation)
    quotient = IntegralEchelon()
    for address, column in enumerate(four_completion["d4"]):
        quotient.add(column, ("d4", address))
    boundary_rank = len(quotient.rows)
    representatives = []
    cube_count = len(client["cubes"])
    for cycle_address, cycle in enumerate(cycles):
        independent, _relation = quotient.add(cycle, ("cycle", cycle_address))
        if independent:
            kinds = Counter(
                "cube" if client["higher_addresses"][address] < cube_count else "theta"
                for address in cycle
            )
            representatives.append({
                "cycle_address": cycle_address, "support": len(cycle),
                "cube_support": kinds["cube"], "theta_support": kinds["theta"],
                "coefficient_set": sorted({str(value) for value in cycle.values()}),
                "integral": all(value.denominator == 1 for value in cycle.values()),
                "cycle": serial_chain(cycle),
            })
    if len(representatives) != four_completion["betti_H0_to_H4"][3]:
        raise ValueError("residual H3 representatives do not match rank arithmetic")
    return {
        "cycle_kernel_rank": len(cycles), "d4_image_rank": boundary_rank,
        "residual_rank": len(representatives), "representatives": representatives,
        "all_integral": all(row["integral"] for row in representatives),
        "all_mixed_cube_theta": all(row["cube_support"] and row["theta_support"]
                                    for row in representatives),
    }
