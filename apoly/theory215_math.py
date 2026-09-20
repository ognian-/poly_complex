#!/usr/bin/env python3
"""Exact core mathematics for Theory215.

The module deliberately separates constructor-qualified cells, globally closed
shells, relative-only cycles, exact finite spectral algebra, and analytic
bounds.  A shared numerical value never supplies an adapter by itself.
"""
from __future__ import annotations

from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
import itertools
import math

from theory200_math import (
    catalan, noncrossing_pairings, tl_closure_loops, tl_generator_pairing,
    tl_multiply,
)
from theory204_k7_two_lift import operations_commute
from theory210_math import chain_rank, combine
from theory211_math import coarse_higher_metadata
from theory213_math import (
    global_native_four_completion, homology_four_representatives,
    native_five_completion,
)
from theory214_math import native_six_completion


def _fraction_chain(serial):
    return {int(key): Q(value) for key, value in serial.items()}


def _simple_cycle(edges):
    adjacency = defaultdict(set)
    for left, right in edges:
        adjacency[left].add(right); adjacency[right].add(left)
    if len(edges) != len(adjacency) or any(len(row) != 2 for row in adjacency.values()):
        return False
    seen, queue = set(), deque([next(iter(adjacency))])
    while queue:
        vertex = queue.popleft()
        if vertex in seen:
            continue
        seen.add(vertex); queue.extend(adjacency[vertex] - seen)
    return len(seen) == len(adjacency)


def contextual_theta_completion(client):
    """Split primitive H4 by global lift and promote only minimal fibred diamonds.

    A contextual theta diamond has four theta-prism facets forming a simple
    context cycle and three four-cube facets, one for each theta face.  Unlike
    the older Cartesian theta-square constructor, edge labels may vary around
    the base square.  The full global boundary must close before projection.
    """
    five = native_five_completion(client)
    primitive = homology_four_representatives(five)
    relative_four = five["relative_four"]
    global_four = global_native_four_completion(client)
    global_by_facets = {
        tuple(row["global_facets"]): address
        for address, row in enumerate(global_four["records"])
    }
    rows, native_columns = [], []
    for index, representative in enumerate(primitive["representatives"]):
        relative_chain = _fraction_chain(representative["cycle"])
        global_chain = {
            global_by_facets[tuple(relative_four["records"][address]["global_facets"])]: coefficient
            for address, coefficient in relative_chain.items()
        }
        global_defect = combine(global_four["d4"], global_chain)
        records = [relative_four["records"][address] for address in relative_chain]
        theta = [row for row in records if row["kind"] == "theta-prism"]
        cubes = [row for row in records if row["kind"] == "four-cube"]
        theta_edges = [(row["source_theta"], row["target_theta"]) for row in theta]
        context_cycle = _simple_cycle(theta_edges)
        coefficient_units = all(abs(value) == 1 for value in relative_chain.values())
        minimal = (not global_defect and len(theta) == 4 and len(cubes) == 3
                   and context_cycle and coefficient_units)
        if minimal:
            native_columns.append(relative_chain)
        rows.append({
            "primitive_address": index,
            "support": len(relative_chain),
            "four_cube_facets": len(cubes),
            "theta_prism_facets": len(theta),
            "theta_context_cycle": context_cycle,
            "context_operations": [list(row["operation"]) for row in theta],
            "global_boundary_defect_support": len(global_defect),
            "global_lift": not global_defect,
            "coefficient_units": coefficient_units,
            "classification": (
                "native-contextual-theta-diamond" if minimal else
                "global-composite-shell" if not global_defect else
                "relative-only-cycle"
            ),
            "relative_boundary": representative["cycle"],
        })
    augmented = list(five["d5"]) + native_columns
    old_rank, new_rank = chain_rank(five["d5"]), chain_rank(augmented)
    old_h4 = primitive["residual_rank"]
    return {
        "n": client["n"], "parent": five,
        "primitive_rows": rows,
        "classification_counts": dict(Counter(row["classification"] for row in rows)),
        "global_lift_count": sum(row["global_lift"] for row in rows),
        "native_contextual_cells": len(native_columns),
        "native_d5_columns": native_columns,
        "old_d5_rank": old_rank, "augmented_d5_rank": new_rank,
        "rank_gain": new_rank - old_rank,
        "old_H4": old_h4, "new_H4": old_h4 - (new_rank - old_rank),
        "new_cells_create_no_d5_kernel": len(native_columns) == new_rank - old_rank,
        "all_native_boundaries_close": not any(
            combine(relative_four["d4"], column) for column in native_columns),
        "constructor": (
            "Grothendieck/fibred theta transport over an addressed context diamond; "
            "four transport facets plus one four-cube per theta face"
        ),
    }


def rank_seven_availability(client):
    """Finite pre-constructor test for Cartesian rank-seven products."""
    operations = client["action"]["operations"]
    commuting = [
        row for size in range(len(operations) + 1)
        for row in itertools.combinations(operations, size)
        if all(operations_commute(left, right)
               for left, right in itertools.combinations(row, 2))
    ]
    max_commuting = max(map(len, commuting), default=0)
    seven_directions = sum(len(row) == 7 for row in commuting)
    quadruples = [row for row in commuting if len(row) == 4]
    _cubes, thetas = coarse_higher_metadata(client)
    theta_by_shape = {
        (tuple(row["endpoints"]), tuple(row["intermediates"])): row for row in thetas
    }

    def image_theta(theta, operation):
        vertices = set(theta["endpoints"]) | set(theta["intermediates"])
        image = {vertex: client["action"]["active"].get((vertex, operation))
                 for vertex in vertices}
        if None in image.values() or len(set(image.values())) != len(image):
            return None
        return theta_by_shape.get((
            tuple(image[vertex] for vertex in theta["endpoints"]),
            tuple(sorted(image[vertex] for vertex in theta["intermediates"])),
        ))

    valid_theta_four = 0
    for theta in thetas:
        for directions in quadruples:
            images = {0: theta}; valid = True
            for mask in range(1, 16):
                bit = (mask & -mask).bit_length() - 1
                previous = images.get(mask ^ (1 << bit))
                target = image_theta(previous, directions[bit]) if previous else None
                if target is None:
                    valid = False; break
                images[mask] = target
            if valid and len({row["address"] for row in images.values()}) == 16:
                valid_theta_four += 1
    six = native_six_completion(client)
    return {
        "n": client["n"], "operation_count": len(operations),
        "max_pairwise_commuting": max_commuting,
        "commuting_seven_direction_sets": seven_directions,
        "commuting_quadruple_sets": len(quadruples),
        "theta_occurrences": len(thetas),
        "theta_by_four_cube_precandidates": valid_theta_four,
        "registered_rank_six_cells": len(six["records"]),
        "rank_seven_cartesian_cells": 0 if not seven_directions and not valid_theta_four else None,
    }


def product_facet_law(base_facets, cube_dimension):
    """Facets of C times I^k: base_facets + 2k."""
    if base_facets < 1 or cube_dimension < 0:
        raise ValueError("positive base facets and nonnegative cube dimension required")
    return {
        "base_facets": base_facets, "cube_dimension": cube_dimension,
        "transport_facets": 2 * cube_dimension,
        "inherited_facets": base_facets,
        "total_facets": base_facets + 2 * cube_dimension,
    }


def affine_gamma_collision_walls(left_shift, left_slope, right_shift,
                                 right_slope, depth):
    """Walls for Gamma(b+B s) and Gamma(c+delta+C s)."""
    b, B, c, C = map(Q, (left_shift, left_slope, right_shift, right_slope))
    if B <= 0 or C <= 0 or depth < 1:
        raise ValueError("positive rational slopes and depth required")
    walls = defaultdict(list)
    for left_index in range(depth):
        for right_index in range(depth):
            delta = C * (b + left_index) / B - c - right_index
            pole = -(b + left_index) / B
            walls[delta].append({"left_index": left_index, "right_index": right_index,
                                 "pole": str(pole)})
    return [{"delta": str(delta), "multiplicity": len(rows), "collisions": rows}
            for delta, rows in sorted(walls.items())]


def gamma_half_vertical_tail_bound(multiplicity, z_abs, height, argument=0.0):
    """Certified absolute tail bound for Gamma(1/2+it)^r z^(-1/2-it).

    Uses |Gamma(1/2+it)|^2=pi/cosh(pi t) and
    cosh(pi t)>=exp(pi|t|)/2.  The contour sector is
    |argument| < r*pi/2.
    """
    if multiplicity < 1 or z_abs <= 0 or height < 0:
        raise ValueError("positive multiplicity and z modulus, nonnegative height required")
    decay = multiplicity * math.pi / 2
    if abs(argument) >= decay:
        return {"finite": False, "bound": None, "sector_margin": decay - abs(argument)}
    prefactor = (2 * math.pi) ** (multiplicity / 2) / (2 * math.pi * math.sqrt(z_abs))
    positive = math.exp(-(decay - argument) * height) / (decay - argument)
    negative = math.exp(-(decay + argument) * height) / (decay + argument)
    return {
        "finite": True, "bound": prefactor * (positive + negative),
        "sector_margin": decay - abs(argument),
        "identity": "|Gamma(1/2+it)|^2=pi/cosh(pi t)",
        "majorant": "|Gamma|^r <= (2pi)^(r/2) exp(-r pi |t|/2)",
    }


def semicircle_density(lam):
    if lam <= 0 or lam >= 4:
        return 0.0
    return math.sqrt(lam * (4 - lam)) / (2 * math.pi)


def semicircle_negative_moment(s):
    if s >= 1.5:
        return math.inf
    return (4 ** (-s) * 4 / math.sqrt(math.pi)
            * math.gamma(1.5 - s) / math.gamma(3 - s))


def bessel_i1(x, terms=100):
    total = term = x / 2
    quarter = x * x / 4
    for k in range(1, terms):
        term *= quarter / (k * (k + 1))
        total += term
        if abs(term) < 1e-16 * max(1, abs(total)):
            break
    return total


def halfline_heat_trace(t):
    if t == 0:
        return 1.0
    return math.exp(-2 * t) * bessel_i1(2 * t) / t


def halfline_root_moments(max_power=16):
    """Exact root moments of adjacency on the half-line via finite walks."""
    states = {0: 1}; rows = []
    for power in range(max_power + 1):
        moment = states.get(0, 0)
        expected = catalan(power // 2) if power % 2 == 0 else 0
        rows.append({"power": power, "moment": moment, "expected": expected,
                     "Catalan_control": moment == expected})
        next_states = defaultdict(int)
        for vertex, count in states.items():
            next_states[vertex + 1] += count
            if vertex:
                next_states[vertex - 1] += count
        states = dict(next_states)
    return rows


def finite_path_root_moment(vertices, power):
    """Root adjacency moment on the path with vertices 0,...,vertices-1."""
    if vertices < 1 or power < 0:
        raise ValueError("positive vertex count and nonnegative power required")
    states = {0: 1}
    for _step in range(power):
        next_states = defaultdict(int)
        for vertex, count in states.items():
            if vertex + 1 < vertices:
                next_states[vertex + 1] += count
            if vertex:
                next_states[vertex - 1] += count
        states = dict(next_states)
    return states.get(0, 0)


def tl_linear_product(n, left, right, delta=2):
    out = defaultdict(Q)
    for upper, left_coefficient in left.items():
        for lower, right_coefficient in right.items():
            loops, diagram = tl_multiply(n, upper, lower)
            out[diagram] += left_coefficient * right_coefficient * Q(delta) ** loops
    return {diagram: coefficient for diagram, coefficient in out.items() if coefficient}


def tl_markov_trace(n, element, delta=2):
    return sum(coefficient * Q(delta) ** (tl_closure_loops(n, diagram) - n)
               for diagram, coefficient in element.items())


def tl3_markov_energy_packet(delta=2):
    basis = noncrossing_pairings(6)
    e0, e1 = (tl_generator_pairing(3, index) for index in range(2))
    witness = {e0: Q(1), e1: Q(-1)}
    square = tl_linear_product(3, witness, witness, delta)
    trace = tl_markov_trace(3, witness, delta)
    energy = tl_markov_trace(3, square, delta)
    trace_vector = [Q(delta) ** (tl_closure_loops(3, diagram) - 3) for diagram in basis]
    return {
        "delta": delta, "basis_dimension": len(basis),
        "markov_functional_rank": int(any(trace_vector)),
        "markov_kernel_dimension": len(basis) - int(any(trace_vector)),
        "witness": "e_1-e_2", "witness_trace": trace,
        "witness_square": {str(diagram): coefficient for diagram, coefficient in square.items()},
        "positive_energy": energy,
        "distinct_from_zero": bool(witness),
        "same_markov_scalar_as_zero": trace == 0,
    }
