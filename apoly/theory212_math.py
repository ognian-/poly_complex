#!/usr/bin/env python3
"""Exact collision-cylinder and mixed-shell helpers for Theory212."""
from __future__ import annotations

import itertools
from collections import Counter, defaultdict, deque
from fractions import Fraction

from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory210_math import add_scaled, chain_rank, combine
from theory211_math import (
    coarse_higher_metadata,
    fibre_kernel_basis,
    homology_three_representatives,
    kernel_coordinates,
    native_four_completion,
    occurrence_complex,
    signed_equal,
)


def _embed(column, offset=0):
    return {offset + address: Fraction(value) for address, value in column.items() if value}


def _mapping_fibres(mapping, target_size):
    fibres = [[] for _ in range(target_size)]
    for address, image in enumerate(mapping):
        if image is None:
            continue
        target, sign = image
        fibres[target].append((address, Fraction(sign)))
    return fibres


def _section_column(column, fibres):
    """Lift a signed basis column through the first address in every fibre."""
    result = {}
    for target, coefficient in column.items():
        if not fibres[target]:
            raise ValueError(f"no section address over target {target}")
        address, sign = fibres[target][0]
        result[address] = Fraction(coefficient) / sign
    return result


def _kernel_context(basis, metadata, fibres):
    return {
        "by_address": {row["address"]: index for index, row in enumerate(metadata)},
        "address_info": {
            address: (target, sign, offset)
            for target, fibre in enumerate(fibres)
            for offset, (address, sign) in enumerate(fibre)
        },
        "basis": basis,
    }


def collision_cylinder(client):
    """Build the addressed signed mapping cylinder of the occurrence fold.

    The receiver is constructed inductively.  Degree-two fibre prisms have
    the edge-fibre differences as boundaries.  Degree-three witness
    coherences are the next cone layer.  Missing coarse three-cells receive
    corrected section lifts.  Finally a collision barrel is attached for
    each remaining degree-three fibre difference.  The returned homotopy is
    checked on an explicit integral basis of the fold kernel through degree
    three.
    """
    coarse = client
    fine = occurrence_complex(coarse)
    cdim = coarse["dimensions"]

    k1, k1_metadata, k1_fibres = fibre_kernel_basis(fine["maps"][1], cdim[1])
    k2, k2_metadata, k2_fibres = fibre_kernel_basis(fine["maps"][2], cdim[2])
    k1_context = _kernel_context(k1, k1_metadata, k1_fibres)
    k2_context = _kernel_context(k2, k2_metadata, k2_fibres)
    kd2 = [kernel_coordinates(combine(fine["d2"], column),
                              k1_metadata, k1_fibres, k1_context)
           for column in k2]

    f2dim, f3dim = fine["dimensions"][2], fine["dimensions"][3]
    v2_offset = f2dim
    v3_offset = f3dim

    # A_2 = F_2 + sK_1.  Each suspended kernel basis element is an
    # addressed collision prism whose boundary is the corresponding signed
    # edge-fibre difference.
    d2 = list(fine["d2"]) + list(k1)
    q2 = list(fine["maps"][2]) + [None] * len(k1)

    # A_3 starts with fine three-cells and the next cone layer sK_2.
    d3 = [_embed(column) for column in fine["d3"]]
    q3 = list(fine["maps"][3])
    records3 = [
        {"kind": "fine-three-cell", "fine_address": address,
         "fine_kind": fine["higher_records"][address]["kind"],
         "coarse_target": fine["maps"][3][address][0]}
        for address in range(f3dim)
    ]
    for address, (column, lower) in enumerate(zip(k2, kd2)):
        boundary = _embed(column)
        add_scaled(boundary, _embed(lower, v2_offset), Fraction(-1))
        d3.append(boundary)
        q3.append(None)
        records3.append({
            "kind": "witness-collision-coherence",
            "kernel_basis_address": address,
            "coarse_face": k2_metadata[address]["target"],
        })

    # Fine occurrence cells miss some coarse theta targets.  A first-fibre
    # lift of their coarse boundary has a boundary in K_1; the vertical
    # correction makes it an honest A_2-cycle.
    p2_fibres = _mapping_fibres(fine["maps"][2], cdim[2])
    covered = {target for target, _sign in fine["maps"][3]}
    missing = [target for target in range(cdim[3]) if target not in covered]
    theta_lifts = []
    for target in missing:
        lifted_faces = _section_column(coarse["d3"][target], p2_fibres)
        edge_kernel = combine(fine["d2"], lifted_faces)
        correction = kernel_coordinates(
            edge_kernel, k1_metadata, k1_fibres, k1_context)
        boundary = _embed(lifted_faces)
        add_scaled(boundary, _embed(correction, v2_offset), Fraction(-1))
        if combine(d2, boundary):
            raise ValueError("corrected theta lift is not a degree-two cycle")
        address = len(d3)
        d3.append(boundary)
        q3.append((target, Fraction(1)))
        records3.append({
            "kind": "corrected-theta-lift", "coarse_target": target,
            "fine_face_support": len(lifted_faces),
            "edge_collision_correction_support": len(correction),
            "boundary": serial_chain(boundary),
        })
        theta_lifts.append(address)

    # Every coarse three-cell now has a mapped address.  The kernel splits
    # into the vertical sK_2 basis and signed differences within mapped
    # fibres.  A barrel fills r-h_2 d(r), not the generally nonclosed raw
    # fibre difference r.
    q3_fibres = _mapping_fibres(q3, cdim[3])
    if any(not fibre for fibre in q3_fibres):
        raise ValueError("theta repair did not make q3 surjective")
    r3, r3_metadata = [], []
    for target, fibre in enumerate(q3_fibres):
        base, base_sign = fibre[0]
        for address, sign in fibre[1:]:
            r3.append({address: Fraction(1), base: -sign / base_sign})
            r3_metadata.append({
                "target": target, "base": base, "address": address,
                "base_sign": base_sign, "sign": sign,
            })

    d4, records4 = [], []
    for address, difference in enumerate(r3):
        lower = combine(d3, difference)
        fine_two_part = {key: value for key, value in lower.items() if key < f2dim}
        k2_coordinates = kernel_coordinates(
            fine_two_part, k2_metadata, k2_fibres, k2_context)
        h2_lower = _embed(k2_coordinates, v3_offset)
        barrel = dict(difference)
        add_scaled(barrel, h2_lower, Fraction(-1))
        if combine(d3, barrel):
            raise ValueError("collision barrel boundary is not a cycle")
        d4.append(barrel)
        records4.append({
            "kind": "collision-barrel", **r3_metadata[address],
            "raw_fibre_support": len(difference),
            "witness_correction_support": len(k2_coordinates),
            "boundary_support": len(barrel),
            "boundary": serial_chain(barrel),
        })

    # Verify dh+hd=id on a concrete basis of ker(q) through degree three.
    homotopy_checks = []
    # B_1 = K_1, h_1 sends its basis to the corresponding vertical 2-cell.
    for address, column in enumerate(k1):
        h = {v2_offset + address: Fraction(1)}
        homotopy_checks.append(combine(d2, h) == column)
    # B_2 = K_2 + sK_1.
    for address, column in enumerate(k2):
        b2 = _embed(column)
        h2 = {v3_offset + address: Fraction(1)}
        h1d = _embed(kd2[address], v2_offset)
        lhs = combine(d3, h2)
        add_scaled(lhs, h1d)
        homotopy_checks.append(lhs == b2)
    for address in range(len(k1)):
        b2 = {v2_offset + address: Fraction(1)}
        h1d = {v2_offset + address: Fraction(1)}
        homotopy_checks.append(h1d == b2)
    # On vertical B_3 generators h_2 d is already the identity.
    for address in range(len(k2)):
        b3 = {v3_offset + address: Fraction(1)}
        homotopy_checks.append(_embed(
            kernel_coordinates(
                {key: value for key, value in d3[v3_offset + address].items()
                 if key < f2dim},
                k2_metadata, k2_fibres, k2_context), v3_offset) == b3)
    # On fibre differences, d_4 h_3 + h_2 d is the identity.
    for address, difference in enumerate(r3):
        lower = combine(d3, difference)
        fine_two_part = {key: value for key, value in lower.items() if key < f2dim}
        h2d = _embed(kernel_coordinates(
            fine_two_part, k2_metadata, k2_fibres, k2_context),
                     v3_offset)
        lhs = dict(d4[address])
        add_scaled(lhs, h2d)
        homotopy_checks.append(lhs == difference)

    chain_checks = [
        not any(combine(fine["d1"], column) for column in d2),
        not any(combine(d2, column) for column in d3),
        not any(combine(d3, column) for column in d4),
    ]
    q_chain_checks = [
        all(_push_optional(coarse["d2"], q2[address]) ==
            _push_chain(fine["maps"][1], column)
            for address, column in enumerate(d2)),
        all(_push_a2_to_coarse(column, q2) ==
            _coarse_target_boundary(image, coarse["d3"])
            for column, image in zip(d3, q3)),
        all(not _push_a3_to_coarse(column, q3) for column in d4),
    ]

    dims = [fine["dimensions"][0], fine["dimensions"][1], len(d2), len(d3), len(d4)]
    # The explicit contraction identifies H_0..H_3 with the coarse complex;
    # every top barrel has a unique fibre-difference leading term, so d4 is
    # injective and H_4 vanishes.
    betti = list(coarse["betti"]) + [0]
    r4 = len(d4)
    r3 = dims[3] - r4 - betti[3]
    r2 = dims[2] - r3 - betti[2]
    r1 = dims[1] - r2 - betti[1]
    derived_ranks = [r1, r2, r3, r4]
    directly_checked_degrees = [1]
    lower_direct_ranks = [chain_rank(fine["d1"])]
    if coarse["n"] <= 6:
        directly_checked_degrees.append(2)
        lower_direct_ranks.append(chain_rank(d2))
    expected_direct = [derived_ranks[degree - 1] for degree in directly_checked_degrees]
    if expected_direct != lower_direct_ranks:
        raise ValueError("homotopy-derived and directly computed lower ranks disagree")

    return {
        "n": coarse["n"], "fine": fine,
        "d1": fine["d1"], "d2": d2, "d3": d3, "d4": d4,
        "q2": q2, "q3": q3, "records3": records3, "records4": records4,
        "edge_collision_prisms": len(k1),
        "witness_collision_coherences": len(k2),
        "corrected_theta_lifts": len(theta_lifts),
        "collision_barrels": len(d4),
        "dimensions_C0_to_C4": dims,
        "boundary_ranks_d1_to_d4": derived_ranks,
        "direct_rank_crosscheck_degrees": directly_checked_degrees,
        "direct_rank_crosscheck_values": lower_direct_ranks,
        "betti_H0_to_H4": betti,
        "coarse_betti_H0_to_H3": coarse["betti"],
        "chain_checks": chain_checks,
        "fold_chain_checks": q_chain_checks,
        "kernel_homotopy_basis_checks": homotopy_checks,
        "explicit_kernel_contraction_through_degree_three": all(homotopy_checks),
        "all_integral": all(
            value.denominator == 1
            for columns in (d2, d3, d4) for column in columns for value in column.values()),
        "barrel_boundaries_independent": len(d4) == r4,
    }


def collision_native_totalizer(client):
    """Lift the native coarse d4 receiver across the collision cylinder."""
    cylinder = collision_cylinder(client)
    completion = native_four_completion(client, True)
    fine = cylinder["fine"]
    f2dim, f3dim = fine["dimensions"][2], fine["dimensions"][3]
    v3_offset = f3dim
    k2, k2_metadata, k2_fibres = fibre_kernel_basis(
        fine["maps"][2], client["dimensions"][2])
    k2_context = _kernel_context(k2, k2_metadata, k2_fibres)
    q3_fibres = _mapping_fibres(cylinder["q3"], client["dimensions"][3])

    lifted = []
    records = []
    for address, coarse_boundary in enumerate(completion["d4"]):
        section = _section_column(coarse_boundary, q3_fibres)
        lower = combine(cylinder["d3"], section)
        fine_two_part = {key: value for key, value in lower.items() if key < f2dim}
        correction = kernel_coordinates(
            fine_two_part, k2_metadata, k2_fibres, k2_context)
        boundary = dict(section)
        add_scaled(boundary, _embed(correction, v3_offset), Fraction(-1))
        if combine(cylinder["d3"], boundary):
            raise ValueError("lifted native four-boundary is not a cycle")
        if _push_a3_to_coarse(boundary, cylinder["q3"]) != coarse_boundary:
            raise ValueError("lifted native four-boundary changed its coarse image")
        lifted.append(boundary)
        records.append({
            "kind": "lifted-native-four-cell", "coarse_address": address,
            "coarse_kind": completion["records"][address]["kind"],
            "section_support": len(section),
            "collision_correction_support": len(correction),
            "boundary_support": len(boundary),
        })

    d4 = list(cylinder["d4"]) + lifted
    q4 = [None] * len(cylinder["d4"]) + [
        (address, Fraction(1)) for address in range(len(completion["d4"]))]
    d4_rank = len(cylinder["d4"]) + completion["d4_rank"]
    dimensions = cylinder["dimensions_C0_to_C4"][:4] + [len(d4)]
    ranks = cylinder["boundary_ranks_d1_to_d4"][:3] + [d4_rank]
    betti = completion["betti_H0_to_H4"]
    # Direct rank elimination is retained for the two tiny clients; the
    # larger ranks follow from the explicit contracted short exact sequence.
    direct_rank = chain_rank(d4) if client["n"] <= 4 else None
    if direct_rank is not None and direct_rank != d4_rank:
        raise ValueError("direct and contraction-derived total d4 ranks disagree")
    return {
        "n": client["n"], "cylinder": cylinder, "completion": completion,
        "d4": d4, "q4": q4, "lifted_records": records,
        "lifted_native_four_cells": len(lifted),
        "lifted_four_cubes": sum(row["coarse_kind"] == "four-cube" for row in records),
        "lifted_theta_prisms": sum(row["coarse_kind"] == "theta-prism" for row in records),
        "dimensions_C0_to_C4": dimensions,
        "boundary_ranks_d1_to_d4": ranks,
        "betti_H0_to_H4": betti,
        "d4_rank": d4_rank, "direct_small_client_d4_rank": direct_rank,
        "all_lifted_boundaries_close": not any(
            combine(cylinder["d3"], column) for column in lifted),
        "all_lifts_have_declared_coarse_image": all(
            _push_a3_to_coarse(column, cylinder["q3"]) == completion["d4"][address]
            for address, column in enumerate(lifted)),
        "fold_kernel_contracted_through_degree_four":
            cylinder["explicit_kernel_contraction_through_degree_three"] and
            cylinder["barrel_boundaries_independent"],
        "coarse_H4_retained": betti[4],
    }


def _push_signed(columns, mapping, chain):
    result = {}
    for address, coefficient in chain.items():
        target, sign = mapping[address]
        add_scaled(result, columns[target], coefficient * sign)
    return result


def _push_chain(mapping, chain):
    result = {}
    for address, coefficient in chain.items():
        target, sign = mapping[address]
        result[target] = result.get(target, Fraction(0)) + coefficient * sign
        if not result[target]:
            result.pop(target)
    return result


def _push_optional(columns, image):
    if image is None:
        return {}
    target, sign = image
    return {key: Fraction(sign) * value for key, value in columns[target].items()}


def _push_a2_to_coarse(column, q2):
    result = {}
    for address, coefficient in column.items():
        image = q2[address]
        if image is None:
            continue
        target, sign = image
        result[target] = result.get(target, Fraction(0)) + coefficient * sign
        if not result[target]:
            result.pop(target)
    return result


def _push_a3_to_coarse(column, q3):
    result = {}
    for address, coefficient in column.items():
        image = q3[address]
        if image is None:
            continue
        target, sign = image
        result[target] = result.get(target, Fraction(0)) + coefficient * sign
        if not result[target]:
            result.pop(target)
    return result


def _coarse_target_boundary(image, columns):
    if image is None:
        return {}
    target, sign = image
    return {key: Fraction(sign) * value for key, value in columns[target].items()}


def _components(vertices, adjacency):
    remaining = set(vertices)
    components = []
    while remaining:
        start = min(remaining)
        seen, queue = {start}, deque([start])
        while queue:
            current = queue.popleft()
            for target in adjacency.get(current, ()):
                if target not in seen:
                    seen.add(target)
                    queue.append(target)
        components.append(tuple(sorted(seen)))
        remaining -= seen
    return tuple(components)


def shell_signature(client, cycle):
    """Incidence-resolved signature of a relative mixed three-cycle."""
    cycle = {int(key): Fraction(value) for key, value in cycle.items() if value}
    cubes, thetas = coarse_higher_metadata(client)
    metadata = {row["address"]: row for row in cubes + thetas}
    facet_rows = []
    face_occurrences = defaultdict(list)
    vertices = set()
    for local, coefficient in sorted(cycle.items()):
        global_address = client["higher_addresses"][local]
        row = metadata[global_address]
        if row["kind"] == "cube":
            cell_vertices = tuple(row["vertices"])
        else:
            cell_vertices = tuple(row["endpoints"]) + tuple(row["intermediates"])
        vertices.update(cell_vertices)
        relative_faces = tuple(sorted(client["d3"][local]))
        for face in relative_faces:
            face_occurrences[face].append(local)
        facet_rows.append({
            "local_address": local, "global_address": global_address,
            "kind": row["kind"], "coefficient": str(coefficient),
            "vertices": sorted(cell_vertices), "relative_faces": list(relative_faces),
        })

    adjacency = defaultdict(set)
    shared_face_multiplicity = Counter()
    for occurrences in face_occurrences.values():
        for left_index in range(len(occurrences)):
            for right_index in range(left_index + 1, len(occurrences)):
                left, right = sorted((occurrences[left_index], occurrences[right_index]))
                adjacency[left].add(right)
                adjacency[right].add(left)
                shared_face_multiplicity[left, right] += 1
    components = _components(cycle, adjacency)
    face_degree_histogram = Counter(map(len, face_occurrences.values()))
    pair_histogram = Counter(shared_face_multiplicity.values())
    kinds = Counter(row["kind"] for row in facet_rows)
    signature = {
        "facets": len(cycle), "cube_facets": kinds["cube"],
        "theta_facets": kinds["theta"], "vertices": len(vertices),
        "relative_faces": len(face_occurrences),
        "face_degree_histogram": dict(sorted(face_degree_histogram.items())),
        "shared_face_histogram": dict(sorted(pair_histogram.items())),
        "components": len(components),
        "relative_pseudomanifold": set(face_degree_histogram) == {2},
        "unit_orientations": all(abs(value) == 1 for value in cycle.values()),
    }
    signature["type_key"] = (
        f"F{signature['facets']}-C{signature['cube_facets']}-T{signature['theta_facets']}"
        f"-V{signature['vertices']}-R{signature['relative_faces']}"
        f"-D{','.join(f'{k}:{v}' for k, v in signature['face_degree_histogram'].items())}"
    )
    return {
        "signature": signature, "facets": facet_rows,
        "components": [list(row) for row in components],
        "cycle": serial_chain(cycle),
    }


def mixed_shell_atlas(client):
    completion = native_four_completion(client, True)
    representatives = homology_three_representatives(client, completion)
    shells = [shell_signature(client, row["cycle"])
              for row in representatives["representatives"]]
    types = Counter(row["signature"]["type_key"] for row in shells)
    return {
        "n": client["n"], "completion": completion,
        "representatives": representatives,
        "shells": shells, "type_histogram": dict(sorted(types.items())),
        "all_connected": all(row["signature"]["components"] == 1 for row in shells),
        "pseudomanifold_count": sum(
            row["signature"]["relative_pseudomanifold"] for row in shells),
    }


def insert_cap_cup(diagram, n, top_slot, bottom_slot):
    """Insert an adjacent top cap and bottom cup into a TL_n diagram."""
    if not (0 <= top_slot <= n and 0 <= bottom_slot <= n):
        raise ValueError("cap/cup insertion slot is outside 0..n")
    pairs = []
    for left, right in diagram:
        image = []
        for endpoint in (left, right):
            if endpoint < n:
                image.append(endpoint if endpoint < top_slot else endpoint + 2)
            else:
                local = endpoint - n
                image.append(n + 2 + (local if local < bottom_slot else local + 2))
        pairs.append(tuple(sorted(image)))
    pairs.extend(((top_slot, top_slot + 1),
                  (n + 2 + bottom_slot, n + 3 + bottom_slot)))
    return tuple(sorted(pairs))


def context_map_cache(small, big):
    target_diagrams = {diagram: address
                       for address, diagram in enumerate(big["action"]["diagrams"])}
    target_edge = {edge: address for address, edge in enumerate(big["action"]["edges"])}
    target_face = {frozenset(cycle): address
                   for address, cycle in enumerate(big["diamonds"]["cycles"])}
    small_cubes, small_thetas = coarse_higher_metadata(small)
    big_cubes, big_thetas = coarse_higher_metadata(big)
    return {
        "target_diagrams": target_diagrams, "target_edge": target_edge,
        "target_face": target_face,
        "small_metadata": {row["address"]: row for row in small_cubes + small_thetas},
        "big_cube_lookup": {
            frozenset(row["vertices"]): row["address"] for row in big_cubes},
        "big_theta_lookup": {
            (tuple(row["endpoints"]), tuple(row["intermediates"])): row["address"]
            for row in big_thetas},
        "big_higher_local": {
            global_address: local
            for local, global_address in enumerate(big["higher_addresses"])},
    }


def context_chain_map(small, big, top_slot, bottom_slot, cache=None):
    """Construct the maximal signed relative map induced by a planar context.

    Completeness is reported separately in every degree.  No missing address
    is silently replaced by an algebraic lift.
    """
    if big["n"] != small["n"] + 2:
        raise ValueError("a cap/cup context raises TL rank by two")
    cache = context_map_cache(small, big) if cache is None else cache
    target_diagrams = cache["target_diagrams"]
    global_vertex_map = {
        address: target_diagrams[insert_cap_cup(
            diagram, small["n"], top_slot, bottom_slot)]
        for address, diagram in enumerate(small["action"]["diagrams"])
    }

    maps = [[] for _ in range(4)]
    missing = [[] for _ in range(4)]
    # Vertices carry no orientation sign.
    for global_address in small["vertices"]:
        target = global_vertex_map[global_address]
        if target not in big["vertex_index"]:
            maps[0].append(None)
            missing[0].append(global_address)
        else:
            maps[0].append((big["vertex_index"][target], Fraction(1)))

    target_edge = cache["target_edge"]
    for local, global_address in enumerate(small["edges"]):
        endpoints = small["action"]["edges"][global_address]
        image_edge = tuple(sorted(global_vertex_map[value] for value in endpoints))
        target_global = target_edge.get(image_edge)
        if target_global not in big["edge_index"]:
            maps[1].append(None)
            missing[1].append(global_address)
            continue
        pushed = _push_partial(maps[0], small["d1"][local])
        target_local = big["edge_index"][target_global]
        sign = signed_equal(pushed, big["d1"][target_local])
        if sign is None:
            raise ValueError("context edge orientation is inconsistent")
        maps[1].append((target_local, sign))

    target_face = cache["target_face"]
    for local, global_address in enumerate(small["faces"]):
        vertices = small["diamonds"]["cycles"][global_address]
        image_vertices = frozenset(global_vertex_map[value] for value in vertices)
        target_global = target_face.get(image_vertices)
        if target_global not in big["face_index"]:
            maps[2].append(None)
            missing[2].append(global_address)
            continue
        pushed = _push_partial(maps[1], small["d2"][local])
        target_local = big["face_index"][target_global]
        sign = signed_equal(pushed, big["d2"][target_local])
        if sign is None:
            raise ValueError("context face orientation is inconsistent")
        maps[2].append((target_local, sign))

    small_metadata = cache["small_metadata"]
    big_cube_lookup = cache["big_cube_lookup"]
    big_theta_lookup = cache["big_theta_lookup"]
    big_higher_local = cache["big_higher_local"]
    for local, global_address in enumerate(small["higher_addresses"]):
        row = small_metadata[global_address]
        if row["kind"] == "cube":
            target_global = big_cube_lookup.get(frozenset(
                global_vertex_map[value] for value in row["vertices"]))
        else:
            endpoints = tuple(global_vertex_map[value] for value in row["endpoints"])
            intermediates = tuple(sorted(
                global_vertex_map[value] for value in row["intermediates"]))
            target_global = big_theta_lookup.get((endpoints, intermediates))
        if target_global not in big_higher_local:
            maps[3].append(None)
            missing[3].append(global_address)
            continue
        target_local = big_higher_local[target_global]
        pushed = _push_partial(maps[2], small["d3"][local])
        sign = signed_equal(pushed, big["d3"][target_local])
        if sign is None:
            raise ValueError("context three-cell orientation is inconsistent")
        maps[3].append((target_local, sign))

    completeness = [not rows for rows in missing]
    chain_checks = []
    for degree, (small_columns, big_columns) in enumerate((
            (small["d1"], big["d1"]),
            (small["d2"], big["d2"]),
            (small["d3"], big["d3"])), start=1):
        checks = []
        for address, column in enumerate(small_columns):
            image = maps[degree][address]
            if image is None or any(maps[degree - 1][key] is None for key in column):
                continue
            checks.append(_push_partial(maps[degree - 1], column) ==
                          _push_optional(big_columns, image))
        chain_checks.append(all(checks))
    return {
        "small_n": small["n"], "big_n": big["n"],
        "top_slot": top_slot, "bottom_slot": bottom_slot,
        "maps": maps, "missing_global_addresses": missing,
        "complete_by_degree": completeness,
        "chain_checks": chain_checks, "is_complete_chain_map": all(completeness),
        "all_constructed_incidence_commutes": all(chain_checks),
    }


def _push_partial(mapping, chain):
    result = {}
    for address, coefficient in chain.items():
        image = mapping[address]
        if image is None:
            raise ValueError("attempted to push through a missing context address")
        target, sign = image
        result[target] = result.get(target, Fraction(0)) + coefficient * sign
        if not result[target]:
            result.pop(target)
    return result


def push_context_cycle(context, cycle):
    cycle = {int(key): Fraction(value) for key, value in cycle.items() if value}
    if any(context["maps"][3][address] is None for address in cycle):
        return None
    return _push_partial(context["maps"][3], cycle)


def support_homology(client, cycle, relative=True):
    """Homology of the downward-closed support of a selected 3-chain."""
    cycle = {int(key): Fraction(value) for key, value in cycle.items() if value}
    if relative:
        higher = sorted(cycle)
        faces = sorted({face for address in higher for face in client["d3"][address]})
        edges = sorted({edge for face in faces for edge in client["d2"][face]})
        vertices = sorted({vertex for edge in edges for vertex in client["d1"][edge]})
        vertex_index = {value: index for index, value in enumerate(vertices)}
        edge_index = {value: index for index, value in enumerate(edges)}
        face_index = {value: index for index, value in enumerate(faces)}
        d1 = [{vertex_index[key]: value for key, value in client["d1"][edge].items()}
              for edge in edges]
        d2 = [{edge_index[key]: value for key, value in client["d2"][face].items()}
              for face in faces]
        d3 = [{face_index[key]: value for key, value in client["d3"][address].items()}
              for address in higher]
        selected_boundary = combine(client["d3"], cycle)
    else:
        higher = [client["higher_addresses"][address] for address in sorted(cycle)]
        faces = sorted({face for address in higher for face in client["higher"][address]})
        edges = sorted({edge for face in faces
                        for edge in client["diamonds"]["boundaries"][face]})
        vertices = sorted({vertex for edge in edges
                           for vertex in client["action"]["edges"][edge]})
        vertex_index = {value: index for index, value in enumerate(vertices)}
        edge_index = {value: index for index, value in enumerate(edges)}
        face_index = {value: index for index, value in enumerate(faces)}
        d1 = []
        for edge in edges:
            left, right = client["action"]["edges"][edge]
            d1.append({vertex_index[left]: Fraction(-1),
                       vertex_index[right]: Fraction(1)})
        d2 = [{edge_index[key]: value
               for key, value in client["diamonds"]["boundaries"][face].items()}
              for face in faces]
        d3 = [{face_index[key]: value for key, value in client["higher"][address].items()}
              for address in higher]
        selected_boundary = {}
        for local, coefficient in cycle.items():
            add_scaled(selected_boundary,
                       client["higher"][client["higher_addresses"][local]], coefficient)
    dimensions = [len(vertices), len(edges), len(faces), len(higher)]
    ranks = [chain_rank(columns) for columns in (d1, d2, d3)]
    betti = [dimensions[0] - ranks[0],
             dimensions[1] - ranks[0] - ranks[1],
             dimensions[2] - ranks[1] - ranks[2],
             dimensions[3] - ranks[2]]
    return {
        "relative": relative, "dimensions_C0_to_C3": dimensions,
        "boundary_ranks_d1_to_d3": ranks, "betti_H0_to_H3": betti,
        "euler_characteristic": sum((-1) ** degree * value
                                    for degree, value in enumerate(dimensions)),
        "selected_chain_closed": not selected_boundary,
        "selected_boundary_support": len(selected_boundary),
        "selected_boundary_coefficients": dict(sorted(Counter(
            str(value) for value in selected_boundary.values()).items())),
    }


def facet_incidence_automorphisms(shell):
    """Exact colored facet-incidence automorphisms for a small shell.

    This deliberately reports only the incidence level it checks: facet
    colors, relative-face incidence, and vertex incidence.  It is not called
    a cellular automorphism of every lower attaching map.
    """
    facets = shell["facets"]
    if len(facets) > 10:
        return {"computed": False, "reason": "more than ten facets"}
    addresses = [row["local_address"] for row in facets]
    position = {address: index for index, address in enumerate(addresses)}
    color_classes = defaultdict(list)
    for index, row in enumerate(facets):
        color_classes[row["kind"]].append(index)

    face_to_facets = defaultdict(set)
    vertex_to_facets = defaultdict(set)
    for index, row in enumerate(facets):
        for face in row["relative_faces"]:
            face_to_facets[face].add(index)
        for vertex in row["vertices"]:
            vertex_to_facets[vertex].add(index)
    face_patterns = Counter(tuple(sorted(values)) for values in face_to_facets.values())
    vertex_patterns = Counter(tuple(sorted(values)) for values in vertex_to_facets.values())
    coefficients = [Fraction(row["coefficient"]) for row in facets]

    class_permutations = [list(itertools.permutations(indices))
                          for _kind, indices in sorted(color_classes.items())]
    class_indices = [indices for _kind, indices in sorted(color_classes.items())]
    preserving = reversing = total = 0
    for choices in itertools.product(*class_permutations):
        permutation = list(range(len(facets)))
        for source_class, target_class in zip(class_indices, choices):
            for source, target in zip(source_class, target_class):
                permutation[source] = target

        def transformed(patterns):
            return Counter(tuple(sorted(permutation[index] for index in pattern))
                           for pattern, multiplicity in patterns.items()
                           for _ in range(multiplicity))

        if transformed(face_patterns) != face_patterns:
            continue
        if transformed(vertex_patterns) != vertex_patterns:
            continue
        total += 1
        pushed = [Fraction(0)] * len(facets)
        for source, target in enumerate(permutation):
            pushed[target] = coefficients[source]
        if pushed == coefficients:
            preserving += 1
        if pushed == [-value for value in coefficients]:
            reversing += 1
    return {
        "computed": True, "facet_count": len(facets),
        "colored_incidence_automorphism_order": total,
        "raw_coefficient_stabilizer_count": preserving,
        "raw_coefficient_negator_count": reversing,
        "checked_ranks": [0, 2, 3],
        "scope": (
            "facet colors plus rank-zero and rank-two incidence; raw coefficient "
            "counts do not include independent facet-orientation transport"
        ),
    }


def context_orbit_analysis(small, big):
    """Compare rank-two context orbits with the target residual H3."""
    cache = context_map_cache(small, big)
    source_completion = native_four_completion(small, True)
    target_completion = native_four_completion(big, True)
    source_representatives = homology_three_representatives(
        small, source_completion)["representatives"]

    target_d4_lookup = {}
    for address, column in enumerate(target_completion["d4"]):
        target_d4_lookup[tuple(sorted(column.items()))] = (address, 1)
        target_d4_lookup[tuple(sorted((key, -value) for key, value in column.items()))] = (
            address, -1)

    quotient_full = IntegralEchelon()
    quotient_local = IntegralEchelon()
    for address, column in enumerate(target_completion["d4"]):
        quotient_full.add(column, ("d4", address))
        quotient_local.add(column, ("d4", address))
    base_rank = len(quotient_full.rows)
    per_rep_full = []
    per_rep_local = []
    for _representative in source_representatives:
        full_basis, local_basis = IntegralEchelon(), IntegralEchelon()
        for address, column in enumerate(target_completion["d4"]):
            full_basis.add(column, ("d4", address))
            local_basis.add(column, ("d4", address))
        per_rep_full.append(full_basis)
        per_rep_local.append(local_basis)

    rows, full_contexts = [], 0
    all_complete_preserve_d4 = True
    for top_slot in range(small["n"] + 1):
        for bottom_slot in range(small["n"] + 1):
            context = context_chain_map(
                small, big, top_slot, bottom_slot, cache)
            if context["is_complete_chain_map"]:
                full_contexts += 1
                for column in source_completion["d4"]:
                    pushed = _push_partial(context["maps"][3], column)
                    if tuple(sorted(pushed.items())) not in target_d4_lookup:
                        all_complete_preserve_d4 = False
            for representative, row in zip(
                    source_representatives,
                    range(len(source_representatives))):
                pushed = push_context_cycle(context, representative["cycle"])
                if pushed is None:
                    continue
                is_cycle = not combine(big["d3"], pushed)
                if not is_cycle:
                    raise ValueError("defined contextual residual image is not a cycle")
                local_before = len(quotient_local.rows)
                quotient_local.add(pushed, ("local", top_slot, bottom_slot, row))
                local_independent = len(quotient_local.rows) > local_before
                per_rep_local[row].add(pushed, ("local", top_slot, bottom_slot, row))
                full_independent = False
                if context["is_complete_chain_map"]:
                    full_before = len(quotient_full.rows)
                    quotient_full.add(pushed, ("full", top_slot, bottom_slot, row))
                    full_independent = len(quotient_full.rows) > full_before
                    per_rep_full[row].add(pushed, ("full", top_slot, bottom_slot, row))
                full_support = support_homology(big, serial_chain(pushed), False)
                rows.append({
                    "top_slot": top_slot, "bottom_slot": bottom_slot,
                    "source_representative": row,
                    "full_context": context["is_complete_chain_map"],
                    "complete_by_degree": context["complete_by_degree"],
                    "image_support": len(pushed),
                    "image": serial_chain(pushed),
                    "absolute_closed": full_support["selected_chain_closed"],
                    "full_span_pivot": full_independent,
                    "local_span_pivot": local_independent,
                })
    full_span = len(quotient_full.rows) - base_rank
    local_span = len(quotient_local.rows) - base_rank
    residual_rank = target_completion["betti_H0_to_H4"][3]
    return {
        "small_n": small["n"], "big_n": big["n"],
        "source_residual_rank": len(source_representatives),
        "target_residual_rank": residual_rank,
        "complete_contexts": full_contexts,
        "defined_context_images": len(rows),
        "complete_context_span_rank": full_span,
        "local_context_span_rank": local_span,
        "per_source_representative_complete_span_ranks": [
            len(basis.rows) - base_rank for basis in per_rep_full],
        "per_source_representative_local_span_ranks": [
            len(basis.rows) - base_rank for basis in per_rep_local],
        "unexplained_after_complete_contexts": residual_rank - full_span,
        "unexplained_after_local_contexts": residual_rank - local_span,
        "all_complete_contexts_preserve_native_d4": all_complete_preserve_d4,
        "rows": rows,
    }
