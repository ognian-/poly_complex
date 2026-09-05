"""Exact finite-linear helpers for derived formal relation folds.

The native carrier is deliberately represented as a flag of maps.  Matrix
rows are target coordinates and columns are source coordinates unless a
subspace basis is explicitly documented as row vectors.
"""
from __future__ import annotations

from dirichlet_stasheff_common import Q, matrix, rank, transpose
from singular_relation_common import (
    annihilator_basis, boundary_relation, hstack, matvec, nullspace,
    reduction_trajectory, row_basis, subspace_equal, transpose as sr_transpose,
    vecmat,
)


def encode(rows):
    return tuple(tuple(str(value) for value in row) for row in rows)


def linear_complex_profile(differential, source_dimension, target_dimension):
    """Homology dimensions of a two-term complex source -> target."""
    differential = tuple(tuple(Q(value) for value in row) for row in differential)
    differential_rank = rank(differential) if differential else 0
    return {
        "source_dimension": source_dimension,
        "target_dimension": target_dimension,
        "rank": differential_rank,
        "kernel_dimension": source_dimension - differential_rank,
        "cokernel_dimension": target_dimension - differential_rank,
        "Euler_characteristic": source_dimension - target_dimension,
    }


def carrier_flag(interior, coupling, boundary):
    """Return the Euler/witness/boundary flag of a symmetric block.

    E is ``U + X -> X*`` with matrix ``[B A]``.  Its degree-zero cycles are
    the solution witnesses S.  The witness evaluation maps S to the boundary
    symplectic space V; its image is R and its kernel is H.  Finally the
    potential projection maps R to U; its kernel is the visible multivalue M
    and its cokernel is dual to M over a field.
    """
    interior = matrix(interior); coupling = matrix(coupling); boundary = matrix(boundary)
    data = boundary_relation(interior, coupling, boundary)
    n = data["boundary_dimension"]; m = data["interior_dimension"]

    euler_map = hstack(coupling, interior) if m else ()
    euler = linear_complex_profile(euler_map, n + m, m)

    witnesses = data["witness_space"]
    witness_images = []
    for witness in witnesses:
        u = witness[:n]; x = witness[n:]
        current = tuple(a + b for a, b in zip(
            matvec(boundary, u), matvec(transpose(coupling), x) if m else (Q(0),) * n))
        witness_images.append(tuple(u) + current)
    witness_rank = len(row_basis(tuple(witness_images), 2 * n))
    witness = {
        "source_dimension": len(witnesses),
        "boundary_ambient_dimension": 2 * n,
        "image_dimension": witness_rank,
        "kernel_dimension": len(witnesses) - witness_rank,
        "cokernel_dimension": 2 * n - witness_rank,
    }

    relation = data["relation"]
    potential_matrix = transpose(tuple(tuple(row[index] for index in range(n))
                                       for row in relation))
    boundary_projection = linear_complex_profile(potential_matrix, len(relation), n)

    return {
        "boundary_dimension": n,
        "interior_dimension": m,
        "Euler_map": encode(euler_map),
        "Euler_complex": euler,
        "solution_witnesses": encode(witnesses),
        "witness_evaluation": witness,
        "boundary_projection_complex": boundary_projection,
        "relation": encode(relation),
        "relation_dimension": len(relation),
        "visible_dimension": len(data["current_multivalue"]),
        "silent_dimension": len(data["silent_gauge"]),
        "potential_domain_dimension": len(data["potential_domain"]),
        "exactness": {
            "Euler_cokernel_is_silent_dual": euler["cokernel_dimension"] == len(data["silent_gauge"]),
            "witness_kernel_is_silent": witness["kernel_dimension"] == len(data["silent_gauge"]),
            "witness_image_is_relation": witness_rank == len(relation),
            "boundary_kernel_is_visible": boundary_projection["kernel_dimension"] == len(data["current_multivalue"]),
            "boundary_cokernel_is_visible_dual": boundary_projection["cokernel_dimension"] == len(data["current_multivalue"]),
        },
    }


def standard_field_fixtures():
    return (
        ("regular", ((2,),), ((-1, -1),), ((1, 0), (0, 1))),
        ("visible", ((0,),), ((-1, 1),), ((1, 0), (0, -1))),
        ("floating", ((5, -5), (-5, 5)), ((0, 0), (0, 0)), ((3, -3), (-3, 3))),
        ("zero", ((0,),), ((0, 0),), ((0, 0), (0, 0))),
        ("mixed", ((0, 0), (0, 0)), ((1, -1), (0, 0)), ((0, 0), (0, 0))),
    )


def derived_reduction_flag(relation, keep):
    """Derived constraint flag for coisotropic boundary reduction.

    The first differential restricts a relation vector to currents on the
    forgotten ports.  Its cycles are admissible trajectories and its
    obstruction cokernel is dual to the invisible-potential excess.
    """
    relation = tuple(tuple(Q(value) for value in row) for row in relation)
    if not relation:
        if keep:
            raise ValueError("cannot retain ports of an empty relation")
        return {
            "boundary_dimension": 0, "kept": (), "forgotten": (),
            "constraint_complex": linear_complex_profile((), 0, 0),
            "trajectory_dimension": 0, "endpoint_dimension": 0,
            "excess_dimension": 0, "obstruction_dimension": 0,
            "excess_is_obstruction_dual": True,
        }
    n = len(relation[0]) // 2
    keep = tuple(keep); forgotten = tuple(i for i in range(n) if i not in keep)
    if tuple(sorted(keep)) != keep or len(set(keep)) != len(keep):
        raise ValueError("kept ports must be ordered and distinct")
    constraint = tuple(
        tuple(relation[column][n + index] for column in range(len(relation)))
        for index in forgotten
    )
    profile = linear_complex_profile(constraint, len(relation), len(forgotten))
    reduced = reduction_trajectory(relation, keep)
    image_covectors = row_basis(sr_transpose(constraint), len(forgotten)) if forgotten else ()
    annihilator = annihilator_basis(image_covectors, len(forgotten))
    excess_potentials = row_basis(tuple(
        tuple(vector[index] for index in forgotten)
        for vector in reduced["excess_vectors"]
    ), len(forgotten)) if forgotten else ()
    return {
        "boundary_dimension": n,
        "kept": keep,
        "forgotten": forgotten,
        "constraint_map": encode(constraint),
        "constraint_complex": profile,
        "trajectory_dimension": len(reduced["trajectory_vectors"]),
        "endpoint_dimension": len(reduced["relation"]),
        "endpoint_relation": encode(reduced["relation"]),
        "excess_dimension": reduced["excess"],
        "obstruction_dimension": profile["cokernel_dimension"],
        "excess_potential_basis": encode(excess_potentials),
        "obstruction_dual_basis": encode(annihilator),
        "excess_is_obstruction_dual": subspace_equal(excess_potentials, annihilator, len(forgotten)),
    }
