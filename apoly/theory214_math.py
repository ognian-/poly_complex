#!/usr/bin/env python3
"""Native rank-six and arbitrary residue-jet helpers for Theory214."""
from __future__ import annotations

import cmath
import itertools
import math
from collections import Counter, defaultdict
from fractions import Fraction

from theory204_k7_two_lift import operations_commute
from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory205_k7_threefaces import orient_three_boundary
from theory210_math import chain_rank, combine
from theory211_math import _cube_vertices, coarse_higher_metadata
from theory213_math import (
    _image_theta, _image_vertices, global_native_four_completion,
    native_five_completion,
)


def global_native_five_completion(client):
    """Enumerate five-cubes and theta-by-square cells before relative projection."""
    four = global_native_four_completion(client)
    action, operations = client["action"], client["action"]["operations"]
    cube_by_vertices = {
        frozenset(row["vertices"]): address
        for address, row in enumerate(four["records"])
        if row["kind"] == "four-cube"
    }
    records, d5, seen = [], [], set()

    def register(kind, facets, metadata):
        facets = tuple(sorted(set(facets)))
        if facets in seen:
            return False
        try:
            signs = orient_three_boundary(facets, four["d4"])
        except ValueError:
            return False
        if combine(four["d4"], signs):
            return False
        seen.add(facets)
        records.append({
            "kind": kind, "global_four_facets": facets,
            "deep": all(four["records"][address]["deep"] for address in facets),
            **metadata,
        })
        d5.append(signs)
        return True

    commuting_fives = [row for row in itertools.combinations(operations, 5)
                       if all(operations_commute(left, right)
                              for left, right in itertools.combinations(row, 2))]
    for source in range(len(action["diagrams"])):
        for five_operations in commuting_fives:
            vertices = _cube_vertices(action, source, five_operations)
            if vertices is None:
                continue
            facets = []
            for coordinate in range(5):
                for bit in (0, 1):
                    key = frozenset(value for mask, value in vertices.items()
                                    if (mask >> coordinate) & 1 == bit)
                    if key not in cube_by_vertices:
                        facets = []
                        break
                    facets.append(cube_by_vertices[key])
                if not facets:
                    break
            if len(facets) == 10:
                register("five-cube", facets, {
                    "source": source, "operations": five_operations,
                    "vertices": tuple(sorted(vertices.values())),
                })

    _cubes, thetas = coarse_higher_metadata(client)
    theta_by_shape = {
        (tuple(row["endpoints"]), tuple(row["intermediates"])): row
        for row in thetas
    }
    theta_prism = {
        (frozenset((row["source_theta"], row["target_theta"])), tuple(row["operation"])): address
        for address, row in enumerate(four["records"])
        if row["kind"] == "theta-prism"
    }
    commuting_pairs = [row for row in itertools.combinations(operations, 2)
                       if operations_commute(*row)]
    for theta in thetas:
        for first, second in commuting_pairs:
            first_theta = _image_theta(theta, first, theta_by_shape, action)
            second_theta = _image_theta(theta, second, theta_by_shape, action)
            if first_theta is None or second_theta is None:
                continue
            terminal_a = _image_theta(first_theta, second, theta_by_shape, action)
            terminal_b = _image_theta(second_theta, first, theta_by_shape, action)
            if terminal_a is None or terminal_b is None or terminal_a["address"] != terminal_b["address"]:
                continue
            terminal = terminal_a
            prism_keys = [
                (frozenset((theta["address"], first_theta["address"])), tuple(first)),
                (frozenset((theta["address"], second_theta["address"])), tuple(second)),
                (frozenset((second_theta["address"], terminal["address"])), tuple(first)),
                (frozenset((first_theta["address"], terminal["address"])), tuple(second)),
            ]
            if any(key not in theta_prism for key in prism_keys):
                continue
            facets = [theta_prism[key] for key in prism_keys]
            valid = True
            for face in theta["faces"]:
                base = set(client["diamonds"]["cycles"][face])
                image_first = _image_vertices(base, first, action)
                image_second = _image_vertices(base, second, action)
                if image_first is None or image_second is None:
                    valid = False
                    break
                terminal_vertices = _image_vertices(image_first, second, action)
                if terminal_vertices is None:
                    valid = False
                    break
                key = frozenset(base | image_first | image_second | terminal_vertices)
                if key not in cube_by_vertices:
                    valid = False
                    break
                facets.append(cube_by_vertices[key])
            theta_vertices = frozenset((theta["address"], first_theta["address"],
                                        second_theta["address"], terminal["address"]))
            if valid and len(set(facets)) == 7:
                register("theta-square", facets, {
                    "source_theta": theta["address"], "terminal_theta": terminal["address"],
                    "operations": (first, second),
                    "theta_vertices": tuple(sorted(theta_vertices)),
                })
    return {"records": records, "d5": d5,
            "rank": chain_rank(d5),
            "all_boundaries_close": not any(combine(four["d4"], column) for column in d5),
            "global_four": four}


def _theta_cube_vertices(theta, operations, theta_by_shape, action):
    images = {0: theta}
    for mask in range(1, 1 << len(operations)):
        bit = (mask & -mask).bit_length() - 1
        previous = images.get(mask ^ (1 << bit))
        if previous is None:
            return None
        target = _image_theta(previous, operations[bit], theta_by_shape, action)
        if target is None:
            return None
        images[mask] = target
    if len({row["address"] for row in images.values()}) != len(images):
        return None
    return images


def _face_cube_vertices(base, operations, action):
    images = {0: set(base)}
    for mask in range(1, 1 << len(operations)):
        bit = (mask & -mask).bit_length() - 1
        previous = images.get(mask ^ (1 << bit))
        if previous is None:
            return None
        target = _image_vertices(previous, operations[bit], action)
        if target is None:
            return None
        images[mask] = target
    union = set().union(*images.values())
    return union if len(union) == len(base) * (1 << len(operations)) else None


def native_six_completion(client):
    """Enumerate six-cubes and theta-by-cube cells with global provenance."""
    relative_five = native_five_completion(client)
    global_five = global_native_five_completion(client)
    action, operations = client["action"], client["action"]["operations"]
    relative_by_facets = {
        tuple(row["global_four_facets"]): address
        for address, row in enumerate(relative_five["records"])
    }
    nondeep = [not row["deep"] for row in global_five["records"]]
    if sum(nondeep) != len(relative_five["records"]):
        raise ValueError("global/relative rank-five registry mismatch")
    for row in global_five["records"]:
        if not row["deep"] and tuple(row["global_four_facets"]) not in relative_by_facets:
            raise ValueError("nondeep global five-cell missing from relative receiver")

    five_cube_by_vertices = {
        frozenset(row["vertices"]): address
        for address, row in enumerate(global_five["records"])
        if row["kind"] == "five-cube"
    }
    theta_square_by_vertices = {
        frozenset(row["theta_vertices"]): address
        for address, row in enumerate(global_five["records"])
        if row["kind"] == "theta-square"
    }
    records, d6, seen = [], [], set()

    def register(kind, global_facets, metadata):
        global_facets = tuple(sorted(set(global_facets)))
        if global_facets in seen:
            return False
        try:
            signs = orient_three_boundary(global_facets, global_five["d5"])
        except ValueError:
            return False
        relative, deep_facets = {}, []
        for address, coefficient in signs.items():
            row = global_five["records"][address]
            if row["deep"]:
                deep_facets.append(address)
            else:
                relative[relative_by_facets[tuple(row["global_four_facets"])]] = coefficient
        if not relative or combine(relative_five["d5"], relative):
            return False
        seen.add(global_facets)
        records.append({
            "kind": kind, "global_five_facets": global_facets,
            "relative_five_facets": tuple(sorted(relative)),
            "deep_five_facets": tuple(sorted(deep_facets)),
            "relative_boundary": serial_chain(relative), **metadata,
        })
        d6.append(relative)
        return True

    commuting_sixes = [row for row in itertools.combinations(operations, 6)
                       if all(operations_commute(left, right)
                              for left, right in itertools.combinations(row, 2))]
    for source in range(len(action["diagrams"])):
        for six_operations in commuting_sixes:
            vertices = _cube_vertices(action, source, six_operations)
            if vertices is None:
                continue
            facets = []
            for coordinate in range(6):
                for bit in (0, 1):
                    key = frozenset(value for mask, value in vertices.items()
                                    if (mask >> coordinate) & 1 == bit)
                    if key not in five_cube_by_vertices:
                        facets = []
                        break
                    facets.append(five_cube_by_vertices[key])
                if not facets:
                    break
            if len(facets) == 12:
                register("six-cube", facets, {
                    "source": source, "operations": six_operations,
                    "vertices": tuple(sorted(vertices.values())),
                })

    _cubes, thetas = coarse_higher_metadata(client)
    theta_by_shape = {
        (tuple(row["endpoints"]), tuple(row["intermediates"])): row
        for row in thetas
    }
    commuting_triples = [row for row in itertools.combinations(operations, 3)
                         if all(operations_commute(left, right)
                                for left, right in itertools.combinations(row, 2))]
    for theta in thetas:
        for triple in commuting_triples:
            theta_images = _theta_cube_vertices(theta, triple, theta_by_shape, action)
            if theta_images is None:
                continue
            facets, valid = [], True
            for coordinate in range(3):
                for bit in (0, 1):
                    key = frozenset(row["address"] for mask, row in theta_images.items()
                                    if (mask >> coordinate) & 1 == bit)
                    if key not in theta_square_by_vertices:
                        valid = False
                        break
                    facets.append(theta_square_by_vertices[key])
                if not valid:
                    break
            if not valid:
                continue
            for face in theta["faces"]:
                base = set(client["diamonds"]["cycles"][face])
                vertices = _face_cube_vertices(base, triple, action)
                key = frozenset(vertices) if vertices is not None else None
                if key not in five_cube_by_vertices:
                    valid = False
                    break
                facets.append(five_cube_by_vertices[key])
            if valid and len(set(facets)) == 9:
                register("theta-cube", facets, {
                    "source_theta": theta["address"], "operations": triple,
                    "theta_vertices": tuple(sorted(row["address"] for row in theta_images.values())),
                })

    rank = chain_rank(d6)
    old_h5 = relative_five["betti_H4_H5"][1]
    strict = [column for column, row in zip(d6, records) if not row["deep_five_facets"]]
    return {
        "n": client["n"], "relative_five": relative_five, "global_five": global_five,
        "records": records, "d6": d6,
        "six_cubes": sum(row["kind"] == "six-cube" for row in records),
        "theta_cubes": sum(row["kind"] == "theta-cube" for row in records),
        "d6_rank": rank, "strict_d6_cells": len(strict), "strict_d6_rank": chain_rank(strict),
        "betti_H5_H6": [old_h5 - rank, len(d6) - rank],
        "all_boundaries_close": not any(combine(relative_five["d5"], column) for column in d6),
    }


def homology_five_representatives(six_completion):
    five = six_completion["relative_five"]
    kernel = IntegralEchelon()
    cycles = []
    for address, column in enumerate(five["d5"]):
        independent, relation = kernel.add(column, address)
        if not independent:
            relation = {key: value for key, value in relation.items() if value}
            if combine(five["d5"], relation):
                raise ValueError("d5 dependency is not a cycle")
            cycles.append(relation)
    quotient = IntegralEchelon()
    for address, column in enumerate(six_completion["d6"]):
        quotient.add(column, ("d6", address))
    representatives = []
    for address, cycle in enumerate(cycles):
        independent, _relation = quotient.add(cycle, ("cycle", address))
        if independent:
            kinds = Counter(five["records"][cell]["kind"] for cell in cycle)
            representatives.append({
                "cycle_address": address, "support": len(cycle),
                "five_cube_support": kinds["five-cube"],
                "theta_square_support": kinds["theta-square"],
                "integral": all(value.denominator == 1 for value in cycle.values()),
                "cycle": serial_chain(cycle),
            })
    if len(representatives) != six_completion["betti_H5_H6"][0]:
        raise ValueError("residual H5 representatives do not match rank arithmetic")
    return {"kernel_rank": len(cycles), "d6_image_rank": chain_rank(six_completion["d6"]),
            "residual_rank": len(representatives), "representatives": representatives,
            "all_integral": all(row["integral"] for row in representatives)}


ZETA = {
    2: math.pi ** 2 / 6,
    3: 1.2020569031595942854,
    4: math.pi ** 4 / 90,
    5: 1.0369277551433699263,
    6: math.pi ** 6 / 945,
    7: 1.0083492773819228268,
    8: math.pi ** 8 / 9450,
}
EULER_GAMMA = 0.5772156649015328606


def gamma_regular_jet(multiplicity, log_z, degree):
    """Finite jet of Gamma(1+s)^r exp(-log(z)s) through ``degree``."""
    if multiplicity < 1 or degree < 0:
        raise ValueError("positive multiplicity and nonnegative degree required")
    logarithm = [0.0] * (degree + 1)
    if degree:
        logarithm[1] = -(multiplicity * EULER_GAMMA + log_z)
    for order in range(2, degree + 1):
        logarithm[order] = multiplicity * ((-1) ** order) * ZETA[order] / order
    exponential = [0.0] * (degree + 1)
    exponential[0] = 1.0
    for order in range(1, degree + 1):
        exponential[order] = sum(
            k * logarithm[k] * exponential[order - k]
            for k in range(1, order + 1)) / order
    return {"multiplicity": multiplicity, "degree": degree,
            "log_series": logarithm, "regular_jet": exponential}


def gamma_power_residue_jet(multiplicity, log_z):
    """Coefficient of s^(r-1) in Gamma(1+s)^r exp(-log(z)s)."""
    degree = multiplicity - 1
    packet = gamma_regular_jet(multiplicity, log_z, degree)
    return {**packet, "required_jet_order": degree,
            "residue": packet["regular_jet"][degree]}


def finite_pole_chambers(depth, lower, upper):
    """Exact one-parameter collision arrangement for Gamma(s)Gamma(s+delta)."""
    walls = sorted({Fraction(left - right) for left in range(depth) for right in range(depth)
                    if lower <= Fraction(left - right) <= upper})
    chambers = []
    cursor = Fraction(lower)
    for wall in walls:
        if cursor < wall:
            chambers.append({"left": str(cursor), "right": str(wall), "kind": "open"})
        chambers.append({"value": str(wall), "kind": "collision-wall",
                         "collision_count": sum(left - right == wall
                                                for left in range(depth) for right in range(depth))})
        cursor = wall
    if cursor < upper:
        chambers.append({"left": str(cursor), "right": str(upper), "kind": "open"})
    return {"depth": depth, "range": [str(lower), str(upper)],
            "walls": [str(value) for value in walls], "strata": chambers}
