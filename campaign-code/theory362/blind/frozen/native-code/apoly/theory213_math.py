#!/usr/bin/env python3
"""Exact relative rank-five and Mellin--Barnes helpers for Theory213."""
from __future__ import annotations

import cmath
import itertools
import math
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction

from theory204_k7_two_lift import operations_commute
from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory205_k7_threefaces import orient_three_boundary
from theory210_math import add_scaled, chain_rank, combine
from theory211_math import (
    _cube_vertices,
    coarse_higher_metadata,
    native_four_completion,
)


def global_native_four_completion(client):
    """Construct rank-four cells in the filtered carrier before quotienting deep cells."""
    action = client["action"]
    operations = action["operations"]
    cubes, thetas = coarse_higher_metadata(client)
    cube_by_vertices = {frozenset(row["vertices"]): row["address"] for row in cubes}
    theta_by_shape = {
        (tuple(row["endpoints"]), tuple(row["intermediates"])): row["address"]
        for row in thetas
    }
    records, columns, seen = [], [], set()

    def register(kind, facets, metadata):
        facets = tuple(sorted(facets))
        if facets in seen or not set(facets) <= client["higher_all"]:
            return False
        try:
            signs = orient_three_boundary(facets, client["higher"])
        except ValueError:
            return False
        seen.add(facets)
        records.append({
            "kind": kind,
            "global_facets": facets,
            "deep": set(facets) <= client["higher_deep"],
            **metadata,
        })
        columns.append(signs)
        return True

    for source in range(len(action["diagrams"])):
        for quadruple in itertools.combinations(operations, 4):
            if not all(operations_commute(left, right)
                       for left, right in itertools.combinations(quadruple, 2)):
                continue
            vertices = _cube_vertices(action, source, quadruple)
            if vertices is None:
                continue
            facets = []
            for coordinate in range(4):
                for bit in (0, 1):
                    key = frozenset(value for mask, value in vertices.items()
                                    if (mask >> coordinate) & 1 == bit)
                    if key not in cube_by_vertices:
                        facets = []
                        break
                    facets.append(cube_by_vertices[key])
                if not facets:
                    break
            if len(facets) == 8:
                register("four-cube", facets, {
                    "source": source,
                    "operations": quadruple,
                    "vertices": tuple(sorted(vertices.values())),
                })

    for theta in thetas:
        old_vertices = set(theta["endpoints"]) | set(theta["intermediates"])
        for operation in operations:
            image = {vertex: action["active"].get((vertex, operation))
                     for vertex in old_vertices}
            if None in image.values() or len(set(image.values())) != len(image):
                continue
            new_endpoints = tuple(image[vertex] for vertex in theta["endpoints"])
            new_intermediates = tuple(sorted(
                image[vertex] for vertex in theta["intermediates"]))
            target = theta_by_shape.get((new_endpoints, new_intermediates))
            if target is None:
                continue
            side_cubes = []
            for face in theta["faces"]:
                face_vertices = set(client["diamonds"]["cycles"][face])
                key = frozenset(face_vertices | {image[value] for value in face_vertices})
                if key not in cube_by_vertices:
                    side_cubes = []
                    break
                side_cubes.append(cube_by_vertices[key])
            if side_cubes:
                register("theta-prism", [theta["address"], target, *side_cubes], {
                    "source_theta": theta["address"],
                    "target_theta": target,
                    "operation": operation,
                })
    return {"records": records, "d4": columns}


def _image_theta(theta, operation, theta_by_shape, action):
    vertices = set(theta["endpoints"]) | set(theta["intermediates"])
    image = {vertex: action["active"].get((vertex, operation)) for vertex in vertices}
    if None in image.values() or len(set(image.values())) != len(image):
        return None
    shape = (
        tuple(image[vertex] for vertex in theta["endpoints"]),
        tuple(sorted(image[vertex] for vertex in theta["intermediates"])),
    )
    return theta_by_shape.get(shape)


def _image_vertices(vertices, operation, action):
    result = {action["active"].get((vertex, operation)) for vertex in vertices}
    return None if None in result or len(result) != len(vertices) else result


def native_five_completion(client):
    """Enumerate filtered five-cubes and theta-by-square cells.

    A global rank-four facet lying wholly in the deep subcomplex is retained
    in the incidence proof and then vanishes in the relative boundary.
    """
    relative_four = native_four_completion(client, True)
    global_four = global_native_four_completion(client)
    action, operations = client["action"], client["action"]["operations"]
    relative_by_facets = {
        tuple(row["global_facets"]): address
        for address, row in enumerate(relative_four["records"])
    }
    nondeep = [not row["deep"] for row in global_four["records"]]
    if sum(nondeep) != len(relative_four["records"]):
        raise ValueError("global/relative rank-four registry mismatch")
    for row in global_four["records"]:
        if not row["deep"] and tuple(row["global_facets"]) not in relative_by_facets:
            raise ValueError("nondeep global four-cell missing from relative receiver")

    global_cube = {
        frozenset(row["vertices"]): address
        for address, row in enumerate(global_four["records"])
        if row["kind"] == "four-cube"
    }
    records, d5, seen = [], [], set()

    def register(kind, global_facets, metadata):
        global_facets = tuple(sorted(set(global_facets)))
        if global_facets in seen:
            return False
        try:
            signs = orient_three_boundary(global_facets, global_four["d4"])
        except ValueError:
            return False
        relative = {}
        deep_facets = []
        for address, coefficient in signs.items():
            row = global_four["records"][address]
            if row["deep"]:
                deep_facets.append(address)
                continue
            target = relative_by_facets[tuple(row["global_facets"])]
            relative[target] = coefficient
        if not relative or combine(relative_four["d4"], relative):
            return False
        seen.add(global_facets)
        d5.append(relative)
        records.append({
            "kind": kind,
            "global_four_facets": global_facets,
            "relative_four_facets": tuple(sorted(relative)),
            "deep_four_facets": tuple(sorted(deep_facets)),
            "relative_boundary": serial_chain(relative),
            **metadata,
        })
        return True

    for source in range(len(action["diagrams"])):
        for five_operations in itertools.combinations(operations, 5):
            if not all(operations_commute(left, right)
                       for left, right in itertools.combinations(five_operations, 2)):
                continue
            vertices = _cube_vertices(action, source, five_operations)
            if vertices is None:
                continue
            facets = []
            for coordinate in range(5):
                for bit in (0, 1):
                    key = frozenset(value for mask, value in vertices.items()
                                    if (mask >> coordinate) & 1 == bit)
                    if key not in global_cube:
                        facets = []
                        break
                    facets.append(global_cube[key])
                if not facets:
                    break
            if len(facets) == 10:
                register("five-cube", facets, {
                    "source": source,
                    "operations": five_operations,
                    "vertices": tuple(sorted(vertices.values())),
                })

    _cubes, thetas = coarse_higher_metadata(client)
    theta_by_shape = {
        (tuple(row["endpoints"]), tuple(row["intermediates"])): row
        for row in thetas
    }
    theta_prism = {
        (frozenset((row["source_theta"], row["target_theta"])),
         tuple(row["operation"])): address
        for address, row in enumerate(global_four["records"])
        if row["kind"] == "theta-prism"
    }
    for theta in thetas:
        for first, second in itertools.combinations(operations, 2):
            if not operations_commute(first, second):
                continue
            first_theta = _image_theta(theta, first, theta_by_shape, action)
            second_theta = _image_theta(theta, second, theta_by_shape, action)
            if first_theta is None or second_theta is None:
                continue
            terminal_a = _image_theta(first_theta, second, theta_by_shape, action)
            terminal_b = _image_theta(second_theta, first, theta_by_shape, action)
            if terminal_a is None or terminal_b is None or \
                    terminal_a["address"] != terminal_b["address"]:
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
                if key not in global_cube:
                    valid = False
                    break
                facets.append(global_cube[key])
            if valid and len(set(facets)) == 7:
                register("theta-square", facets, {
                    "source_theta": theta["address"],
                    "terminal_theta": terminal["address"],
                    "operations": (first, second),
                })

    rank = chain_rank(d5)
    old_h4 = relative_four["betti_H0_to_H4"][4]
    strict = [column for column, row in zip(d5, records) if not row["deep_four_facets"]]
    return {
        "n": client["n"],
        "relative_four": relative_four,
        "global_four": global_four,
        "records": records,
        "d5": d5,
        "five_cubes": sum(row["kind"] == "five-cube" for row in records),
        "theta_squares": sum(row["kind"] == "theta-square" for row in records),
        "d5_rank": rank,
        "strict_d5_cells": len(strict),
        "strict_d5_rank": chain_rank(strict),
        "betti_H4_H5": [old_h4 - rank, len(d5) - rank],
        "all_boundaries_close": not any(combine(relative_four["d4"], column)
                                         for column in d5),
    }


def homology_four_representatives(five_completion):
    """Integral representatives for H4 after native relative d5."""
    four = five_completion["relative_four"]
    kernel_echelon = IntegralEchelon()
    cycles = []
    for address, column in enumerate(four["d4"]):
        independent, relation = kernel_echelon.add(column, address)
        if not independent:
            relation = {key: value for key, value in relation.items() if value}
            if combine(four["d4"], relation):
                raise ValueError("d4 dependency is not a cycle")
            cycles.append(relation)
    quotient = IntegralEchelon()
    for address, column in enumerate(five_completion["d5"]):
        quotient.add(column, ("d5", address))
    base_rank = len(quotient.rows)
    representatives = []
    for address, cycle in enumerate(cycles):
        independent, _relation = quotient.add(cycle, ("cycle", address))
        if not independent:
            continue
        kinds = Counter(four["records"][cell]["kind"] for cell in cycle)
        representatives.append({
            "cycle_address": address,
            "support": len(cycle),
            "four_cube_support": kinds["four-cube"],
            "theta_prism_support": kinds["theta-prism"],
            "coefficient_set": sorted({str(value) for value in cycle.values()}),
            "integral": all(value.denominator == 1 for value in cycle.values()),
            "cycle": serial_chain(cycle),
        })
    expected = five_completion["betti_H4_H5"][0]
    if len(representatives) != expected:
        raise ValueError("primitive H4 representatives do not match rank arithmetic")
    return {
        "kernel_rank": len(cycles),
        "d5_image_rank": base_rank,
        "residual_rank": len(representatives),
        "representatives": representatives,
        "all_integral": all(row["integral"] for row in representatives),
    }


# Lanczos data are retained locally so analytic pilots do not depend on a
# mutable third-party special-function package.
_LANCZOS = (
    0.99999999999980993,
    676.5203681218851,
    -1259.1392167224028,
    771.32342877765313,
    -176.61502916214059,
    12.507343278686905,
    -0.13857109526572012,
    9.9843695780195716e-6,
    1.5056327351493116e-7,
)


def complex_gamma(z):
    if z.real < 0.5:
        return math.pi / (cmath.sin(math.pi * z) * complex_gamma(1 - z))
    z -= 1
    x = _LANCZOS[0]
    for index, coefficient in enumerate(_LANCZOS[1:], 1):
        x += coefficient / (z + index)
    t = z + 7.5
    return cmath.sqrt(2 * math.pi) * t ** (z + 0.5) * cmath.exp(-t) * x


def simpson_complex(function, left, right, intervals):
    if intervals % 2:
        raise ValueError("Simpson intervals must be even")
    step = (right - left) / intervals
    total = function(left) + function(right)
    for index in range(1, intervals):
        total += (4 if index % 2 else 2) * function(left + index * step)
    return total * step / 3


def vertical_mellin_barnes(theta, z, c, height=18.0, intervals=12000,
                            branch=0):
    logz = math.log(abs(z)) + 1j * (cmath.phase(z) + 2 * math.pi * branch)

    def integrand(t):
        s = c + 1j * t
        return theta(s) * cmath.exp(-s * logz)

    return simpson_complex(integrand, -height, height, intervals) / (2 * math.pi)

