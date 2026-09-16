#!/usr/bin/env python3
"""Atlas-wide signed cycles and finite arithmetic dynamics for Theory 165.

Everything in this module is finite and exact.  In particular, the arithmetic
operators act on the algebraic finite-support basis ``|n>``.  They are a
gateway to, not a construction of, the analytic Bost--Connes system.
"""
from __future__ import annotations

from fractions import Fraction as Q
from math import gcd

from adaptive_operator_chart import AtlasOperatorChartDecoder, BoundarySidecar
from persistent_federated_atlas import PersistentFederatedAtlas
from theory159_factor_topology import topology
from theory163_mobius import factor_integer
from theory164_isotypic import nullspace
from theory164_sparse import (
    psd_row_sum_certificate, rayleigh_residual_certificate, sparse_boundary,
    sparse_hodge,
)
from theory165_common import ROOT, digest


MANIFEST = "atlas-deltas/theory164/atlas/manifest.json"


def _cycle_row(connection, higher_id: str, edge_ids: tuple[str, ...]):
    """Reconstruct a signed incidence cycle solely from canonical endpoints."""
    if len(set(edge_ids)) != len(edge_ids):
        return {"status": "partial-kernel", "reason": "repeated-incidence-target"}
    edges = []
    for edge_id in edge_ids:
        record = connection.execute(
            "SELECT collection FROM records WHERE id=?", (edge_id,)).fetchone()
        endpoints = connection.execute(
            "SELECT source_id,target_id FROM endpoints WHERE record_id=?", (edge_id,)
        ).fetchone()
        if record is None or record[0] != "edges" or endpoints is None or not all(endpoints):
            return {"status": "edge-without-endpoints", "edge": edge_id}
        edges.append(tuple(map(str, endpoints)))
    nodes = sorted({node for endpoints in edges for node in endpoints})
    node_index = {node: i for i, node in enumerate(nodes)}
    boundary = [[Q(0) for _ in edges] for _ in nodes]
    for j, (source, target) in enumerate(edges):
        boundary[node_index[source]][j] -= 1
        boundary[node_index[target]][j] += 1
    kernel = nullspace(boundary)
    kernel_dimension = len(kernel[0]) if kernel and kernel[0] else 0
    if kernel_dimension == 0:
        return {"status": "no-cycle", "nodes": len(nodes), "edges": len(edges),
                "kernel_dimension": 0}
    if kernel_dimension != 1:
        return {"status": "partial-kernel", "reason": "non-unique-kernel",
                "kernel_dimension": kernel_dimension}
    vector = [kernel[i][0] for i in range(len(edges))]
    if not vector or not all(vector):
        return {"status": "partial-kernel", "reason": "not-full-support",
                "kernel_dimension": kernel_dimension}
    first = vector[0]
    vector = [value / first for value in vector]
    if not all(abs(value) == 1 for value in vector):
        return {"status": "partial-kernel", "reason": "not-unit-coefficient",
                "kernel_dimension": kernel_dimension}
    return {
        "status": "unit-cycle", "nodes": len(nodes), "edges": len(edges),
        "kernel_dimension": 1,
        "coefficients": {edge_id: value for edge_id, value in zip(edge_ids, vector)},
    }


def atlas_signed_census(root=ROOT, manifest=MANIFEST, minimum=3, maximum=12):
    """Scan every current-root higher cell without copying semantic payloads."""
    atlas = PersistentFederatedAtlas(root, manifest)
    try:
        rows = atlas.connection.execute(
            "SELECT r.id,r.name,COUNT(i.position) "
            "FROM records r LEFT JOIN incidence i ON i.record_id=r.id "
            "WHERE r.collection='higher_cells' GROUP BY r.id,r.name ORDER BY r.id"
        ).fetchall()
        counts = {key: 0 for key in (
            "unit-cycle", "no-cycle", "partial-kernel",
            "edge-without-endpoints", "out-of-bound-incidence-cardinality",
        )}
        accepted = {}
        examples = {}
        for higher_id, name, cardinality in rows:
            cardinality = int(cardinality)
            if not minimum <= cardinality <= maximum:
                status = "out-of-bound-incidence-cardinality"
                result = {"status": status, "cardinality": cardinality}
            else:
                edge_ids = tuple(row[0] for row in atlas.connection.execute(
                    "SELECT target_id FROM incidence WHERE record_id=? ORDER BY position",
                    (higher_id,),
                ))
                result = _cycle_row(atlas.connection, str(higher_id), edge_ids)
                status = result["status"]
            counts[status] += 1
            examples.setdefault(status, str(higher_id))
            if status == "unit-cycle":
                accepted[str(higher_id)] = {
                    "name": name, "cardinality": cardinality,
                    "nodes": result["nodes"], "coefficients": result["coefficients"],
                }
        payload = {
            "source": "Theory165 atlas-wide canonical-endpoint cycle reconstruction",
            "entries": {
                cell_id: {
                    "boundary": row["coefficients"], "verified": True,
                    "authority": "reconstructed-from-canonical-atlas-edge-endpoints",
                    "address": f"native-atlas:{cell_id}",
                    "gradings": {"atlas-unit-cycle": 1},
                }
                for cell_id, row in accepted.items()
            },
        }
        sidecar = BoundarySidecar.from_dict(payload)
        payload["source_digest"] = sidecar.source_digest
        chart = AtlasOperatorChartDecoder(atlas).decode(
            "Theory165-atlas-wide-unit-cycles", tuple(accepted), sidecar)
        authorities = chart.operator_authority()
        degrees = {degree: len(chart.cells_at(degree))
                   for degree in range(chart.max_degree + 1)}
        sparse = []
        for degree in range(chart.max_degree + 1):
            laplacian = sparse_hodge(chart, degree)
            witness = ([1] + [0] * (laplacian.ncols - 1)) if laplacian.ncols else None
            sparse.append({
                "degree": degree, "shape": [laplacian.nrows, laplacian.ncols],
                "nnz": len(laplacian.entries), "rank": laplacian.rank(),
                "trace": laplacian.trace(),
                "trace_square": laplacian.power(2).trace(),
                "row_sum_certificate": psd_row_sum_certificate(laplacian),
                "rayleigh_certificate": (
                    rayleigh_residual_certificate(laplacian, witness) if witness else None),
            })
        boundary_rows = []
        for degree in range(1, chart.max_degree + 1):
            matrix, lower, upper, authority = sparse_boundary(chart, degree)
            boundary_rows.append({
                "degree": degree, "shape": [matrix.nrows, matrix.ncols],
                "nnz": len(matrix.entries), "rank": matrix.rank(),
                "lower_count": len(lower), "upper_count": len(upper),
                "verified_columns": sum(bool(item["verified"]) for item in authority),
            })
        return {
            "manifest": manifest, "atlas_root": atlas.root_digest,
            "higher_cells_scanned": len(rows), "incidence_bounds": [minimum, maximum],
            "counts": counts, "examples": examples,
            "accepted_ids": sorted(accepted),
            "sidecar": payload, "sidecar_digest": sidecar.source_digest,
            "chart": {
                "digest": chart.chart_digest, "degree_counts": degrees,
                "verified_boundaries": len(authorities["verified"]),
                "hypothetical_boundaries": len(authorities["hypothetical"]),
                "unsigned_cells": len(authorities["unsigned"]),
                "boundary_square_failures": list(chart.boundary_square_failures()),
                "boundaries": boundary_rows, "sparse_hodge": sparse,
            },
            "authority": {
                "endpoint_cycle_verified": True,
                "semantic_orientation_inferred": False,
                "unsigned_incidence_promoted": False,
                "payloads_copied": 0,
            },
        }
    finally:
        atlas.connection.close()


def divisors(n: int):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def mobius(n: int) -> int:
    factors = factor_integer(n)
    return 0 if any(exponent > 1 for _prime, exponent in factors) else (-1) ** len(factors)


def energy_word(n: int):
    """The exact formal logarithm log(n), stored in the prime basis."""
    return tuple(factor_integer(n))


def add_energy(left, right):
    values = {}
    for prime, exponent in tuple(left) + tuple(right):
        values[prime] = values.get(prime, 0) + exponent
    return tuple((prime, exponent) for prime, exponent in sorted(values.items()) if exponent)


def shift_table(limit: int, multiplier: int):
    return {n: multiplier * n for n in range(1, limit + 1) if multiplier * n <= limit}


def compose_partial(left, right):
    """Composition left after right for finite partial maps."""
    return {key: left[value] for key, value in right.items() if value in left}


def finite_arithmetic_dynamics(limit=96, phase_modulus=60):
    multipliers = (1, 2, 3, 5, 6, 10)
    shifts = {m: shift_table(limit, m) for m in multipliers}
    composition = []
    for m in (2, 3, 5):
        for k in (2, 3, 5):
            composition.append({
                "m": m, "k": k,
                "exact": compose_partial(shift_table(limit, m), shift_table(limit, k))
                         == shift_table(limit, m * k),
            })
    energy = []
    for m in (2, 3, 5, 6, 10):
        exact = all(energy_word(m * n) == add_energy(energy_word(m), energy_word(n))
                    for n in range(1, limit // m + 1))
        energy.append({"multiplier": m, "formal_log": energy_word(m),
                       "commutator_exact": exact})
    cyclotomic = []
    for m in (2, 3, 5):
        for residue in (1, 7, 11):
            exact = all((residue * (m * n)) % phase_modulus
                        == ((residue * m) % phase_modulus * n) % phase_modulus
                        for n in shifts[m])
            cyclotomic.append({"multiplier": m, "residue": residue,
                               "modulus": phase_modulus, "covariant": exact})
    traces = {}
    for beta in (2, 3):
        partition = sum((Q(1, n ** beta) for n in range(1, limit + 1)), Q(0))
        supertrace = sum((Q(mobius(n), n ** beta) for n in range(1, limit + 1)), Q(0))
        traces[beta] = {"partition": partition, "mobius_supertrace": supertrace}
    convolution = {
        n: sum(mobius(d) for d in divisors(n)) for n in range(1, limit + 1)
    }
    factor_heat = []
    for n in range(2, 49):
        complex_data = topology(n)
        factor_heat.append({
            "n": n,
            "augmented_superdimension": complex_data["reduced_euler"],
            "mobius": mobius(n),
            "equal": complex_data["reduced_euler"] == mobius(n),
        })
    bit_cost = []
    for bits in (8, 12, 16):
        n = 2 ** bits - 1
        bit_cost.append({
            "input_bits": bits, "cutoff": n, "basis_states": n,
            "states_per_input_bit": Q(n, bits),
            "polynomial_size_certificate": False,
        })
    mertens = []
    running = 0
    for n in range(1, limit + 1):
        running += mobius(n)
        if n in (8, 16, 32, 64, limit):
            mertens.append({"cutoff": n, "sum_mu": running})
    return {
        "carrier": {"name": "c_00-positive-integers", "finite_cutoff": limit,
                    "completion_constructed": False},
        "multiplication_shifts": {
            "multipliers": multipliers, "composition": composition,
            "all_exact": all(row["exact"] for row in composition),
            "leakage": {m: limit - len(shifts[m]) for m in multipliers},
        },
        "energy_derivation": {
            "rows": energy, "all_exact": all(row["commutator_exact"] for row in energy),
            "identity": "[H,U_m]=log(m) U_m on the algebraic finite-support domain",
        },
        "cyclotomic_covariance": {
            "rows": cyclotomic, "all_exact": all(row["covariant"] for row in cyclotomic),
            "identity": "E_r U_m = U_m E_(mr) in Q/Z phase exponents",
        },
        "finite_traces": traces,
        "dirichlet_inverse": {
            "coefficients": convolution,
            "unit_exact": all(value == int(n == 1) for n, value in convolution.items()),
        },
        "factor_complex_heat": {
            "rows": factor_heat, "all_euler_equal": all(row["equal"] for row in factor_heat),
            "heat_statement_authority": "finite-Hodge-supertrace standard comparison",
            "analytic_heat_kernel_computed": False,
        },
        "finite_mertens_samples": mertens,
        "bit_complexity": {
            "explicit_cutoff_cost": bit_cost,
            "current_carrier_polynomial_in_input_bits": False,
            "factorization_oracle_avoided": False,
            "efficient_integer_factorization_algorithm": False,
            "succinct_virtual_schema": "open target",
        },
        "scope": {
            "algebraic_finite_support_gateway": True,
            "full_Bost_Connes_Cstar_system": False,
            "KMS_classification": False,
            "zeta_analytic_continuation": False,
            "prime_asymptotics": False,
            "prime_cancellation_bound": False,
        },
    }


def full_panel():
    signed = atlas_signed_census()
    arithmetic = finite_arithmetic_dynamics()
    summary = {
        "signed_digest": signed["sidecar_digest"],
        "signed_cycles": signed["counts"]["unit-cycle"],
        "chart_digest": signed["chart"]["digest"],
        "arithmetic_digest": digest(arithmetic),
    }
    return {"signed_atlas": signed, "arithmetic_dynamics": arithmetic,
            "synthesis": summary}


__all__ = [
    "MANIFEST", "atlas_signed_census", "divisors", "mobius", "energy_word",
    "add_energy", "shift_table", "compose_partial", "finite_arithmetic_dynamics",
    "full_panel",
]
