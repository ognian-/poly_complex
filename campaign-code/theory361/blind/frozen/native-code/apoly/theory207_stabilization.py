#!/usr/bin/env python3
"""Exact finite stabilization and parabolic generation for TL_n, n=3,...,8."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import defaultdict
from fractions import Fraction

from theory205_diamond_syzygy import IntegralEchelon, modular_rank
from theory205_k7_threefaces import orient_three_boundary
from theory207_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory207_parabolic import action_data, diamond_data


def parse_coefficient(value):
    if isinstance(value, int):
        return Fraction(value)
    numerator, denominator = value.split("/")
    return Fraction(int(numerator), int(denominator))


def parse_chain(row):
    return {int(key): parse_coefficient(value) for key, value in row.items()}


def higher_boundaries(action, diamonds):
    operations, active = action["operations"], action["active"]
    cycles, families, diamond_boundaries = (
        diamonds["cycles"], diamonds["families"], diamonds["boundaries"])
    address = {frozenset(cycle): index for index, cycle in enumerate(cycles)}
    cube_families = {}
    for source in range(len(action["diagrams"])):
        for triple in itertools.combinations(operations, 3):
            if not all((left[0] != right[0]) or abs(left[1] - right[1]) > 1
                       for left, right in itertools.combinations(triple, 2)):
                continue
            vertices, valid = {0: source}, True
            for mask in range(1, 8):
                selected = [triple[index] for index in range(3) if mask >> index & 1]
                outcomes = set()
                for permutation in itertools.permutations(selected):
                    target = source
                    for operation in permutation:
                        target = active.get((target, operation))
                        if target is None:
                            break
                    outcomes.add(target)
                if None in outcomes or len(outcomes) != 1:
                    valid = False
                    break
                vertices[mask] = outcomes.pop()
            if not valid or len(set(vertices.values())) != 8:
                continue
            faces = []
            for coordinate in range(3):
                for bit in (0, 1):
                    key = frozenset(value for mask, value in vertices.items()
                                    if (mask >> coordinate) & 1 == bit)
                    if key not in address:
                        valid = False
                        break
                    faces.append(address[key])
                if not valid:
                    break
            if valid:
                cube_families.setdefault(tuple(sorted(faces)), (source, triple))
    cubes = []
    for faces in sorted(cube_families):
        signs = orient_three_boundary(faces, diamond_boundaries)
        cubes.append({face: Fraction(signs[face]) for face in faces})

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
                    theta_families.setdefault(tuple(sorted(faces)), (endpoints, triple))
    thetas = []
    for faces in sorted(theta_families):
        signs = orient_three_boundary(faces, diamond_boundaries)
        thetas.append({face: Fraction(signs[face]) for face in faces})
    return cubes, thetas


def certificate_digest(provenance):
    rows = [[str(label), str(value)] for label, value in sorted(provenance.items(),
                                                                key=lambda row: str(row[0]))]
    return digest(rows)


def client(n, residue_client):
    action = action_data(n)
    diamonds = diamond_data(action)
    cubes, thetas = higher_boundaries(action, diamonds)
    residue_cycles = [parse_chain(row["fundamental_cycle"])
                      for row in residue_client["residues"]]

    diamond_basis = IntegralEchelon()
    for index, column in enumerate(diamonds["boundaries"]):
        diamond_basis.add(column, index)
    diamond_rank = len(diamond_basis.rows)
    syzygy_rank = len(diamonds["boundaries"]) - diamond_rank

    higher_basis = IntegralEchelon()
    for index, column in enumerate(cubes):
        higher_basis.add(column, f"cube:{index}")
    cube_rank = len(higher_basis.rows)
    for index, column in enumerate(thetas):
        higher_basis.add(column, f"theta:{index}")
    native_rank = len(higher_basis.rows)

    transport = []
    independent, _relation = higher_basis.add(residue_cycles[0], "residue:0")
    if not independent:
        raise ValueError(f"first TL{n} parabolic residue already bounds")
    completion_rank = len(higher_basis.rows)
    transport.append({
        "residue": 0, "transport_scalar": 1, "certificate_support": 1,
        "certificate_digest": digest([["residue:0", "1"]]),
    })
    for index, cycle in enumerate(residue_cycles[1:], 1):
        remainder, provenance = higher_basis.reduce(cycle, {f"candidate:{index}": Fraction(1)})
        if remainder:
            raise ValueError(f"TL{n} residue {index} is not transported to the first")
        scalar = -provenance.get("residue:0", Fraction(0))
        transport.append({
            "residue": index,
            "transport_scalar": int(scalar) if scalar.denominator == 1 else str(scalar),
            "certificate_support": len(provenance),
            "certificate_digest": certificate_digest(provenance),
        })

    primes = (2, 101, 1009)
    native_columns = cubes + thetas
    modular_native = {str(prime): modular_rank(native_columns, len(diamonds["cycles"]), prime)
                      for prime in primes}
    modular_completed = {
        str(prime): modular_rank(native_columns + [residue_cycles[0]],
                                 len(diamonds["cycles"]), prime)
        for prime in primes
    }
    return {
        "n": n, "vertices": len(action["diagrams"]), "edges": len(action["edges"]),
        "diamonds": len(diamonds["cycles"]), "diamond_boundary_rank": diamond_rank,
        "diamond_syzygy_rank": syzygy_rank,
        "cubes": len(cubes), "cube_boundary_rank": cube_rank,
        "directed_thetas": len(thetas), "cube_theta_boundary_rank": native_rank,
        "cube_only_residual": syzygy_rank - cube_rank,
        "cube_theta_residual": syzygy_rank - native_rank,
        "parabolic_residues": len(residue_cycles),
        "parabolic_completion_rank": completion_rank,
        "completed_residual": syzygy_rank - completion_rank,
        "all_residues_transport_to_first": len(transport) == len(residue_cycles),
        "transport_scalars": sorted({row["transport_scalar"] for row in transport}),
        "transport_certificate_support": {
            "min": min(row["certificate_support"] for row in transport),
            "max": max(row["certificate_support"] for row in transport),
            "total": sum(row["certificate_support"] for row in transport),
        },
        "transport_certificates": transport,
        "modular_native_ranks": modular_native,
        "modular_completed_ranks": modular_completed,
        "all_diamond_cycles_span_graph_cycles":
            diamond_rank == len(action["edges"]) - len(action["diagrams"]) + 1,
    }


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    clients = [client(row["n"], row) for row in parabolic["clients"]]
    result = seal({
        "schema": "Theory207-TLn-parabolic-stabilization-v1",
        "parent_digest": parabolic["digest"],
        "clients": clients,
        "sequence_fields": {
            key: [row[key] for row in clients]
            for key in ("vertices", "edges", "diamonds", "diamond_syzygy_rank", "cubes",
                        "cube_boundary_rank", "directed_thetas", "cube_theta_boundary_rank",
                        "cube_only_residual", "cube_theta_residual", "parabolic_residues",
                        "completed_residual")
        },
        "conditional_theorem": {
            "statement": (
                "For a finite chain client K=ker(d2) and B=im(d3), if registered residue "
                "cycles span K/B, all residue classes agree, and one residue class is nonzero, "
                "then dim(K/B)=1; adjoining that residue boundary makes the quotient zero."
            ),
            "premises": ["residue generation", "connected signed transport", "nonzero base residue"],
            "formalization_target": "EnvLean.ParabolicResidue.residual_rank_one",
        },
        "generic_scope_boundary": (
            "The exact clients discharge all three premises only for 3 <= n <= 8. "
            "The all-n problem is now the combinatorial theorem that rank-two parabolic residues "
            "generate and their cube/theta transport graph is connected."
        ),
        "authority": "exact rational sparse incidence ranks with independent finite-field checks",
    })
    checks = {
        "six_clients_3_through_8": [row["n"] for row in clients] == list(range(3, 9)),
        "TL8_extended_exactly": clients[-1]["vertices"] == 1430 and
            clients[-1]["diamonds"] == 18601 and clients[-1]["cube_theta_residual"] == 1,
        "residual_one_all_six": all(row["cube_theta_residual"] == 1 for row in clients),
        "parabolic_completion_exact_all_six": all(row["completed_residual"] == 0 for row in clients),
        "residue_counts_Cn_minus_2": [row["parabolic_residues"] for row in clients] ==
            [1, 2, 5, 14, 42, 132],
        "every_residue_transported": all(row["all_residues_transport_to_first"] for row in clients),
        "transport_is_signed_unit": all(set(row["transport_scalars"]) <= {-1, 1}
                                         for row in clients),
        "completion_adds_exactly_one_rank": all(
            row["parabolic_completion_rank"] == row["cube_theta_boundary_rank"] + 1
            for row in clients),
        "modular_native_agrees": all(
            set(row["modular_native_ranks"].values()) == {row["cube_theta_boundary_rank"]}
            for row in clients),
        "modular_completion_agrees": all(
            set(row["modular_completed_ranks"].values()) == {row["parabolic_completion_rank"]}
            for row in clients),
        "diamonds_span_graph_cycles": all(row["all_diamond_cycles_span_graph_cycles"]
                                           for row in clients),
        "theta_direction_is_material": any(row["cube_only_residual"] > 1 for row in clients),
    }
    panel = finalize_panel({
        "schema": "Theory207-TLn-parabolic-stabilization-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory207-stabilization.json", result)
        write_json(ROOT / "theory207-stabilization-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "clients": [{key: row[key] for key in (
            "n", "diamond_syzygy_rank", "cube_theta_boundary_rank",
            "cube_theta_residual", "parabolic_residues", "completed_residual")}
                    for row in result["clients"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
