"""Exact linear-relation helpers for the singular oriented grove campaign.

Matrices use row-major tuples of :class:`fractions.Fraction`.  A subspace is
stored by the reduced-row-echelon basis of its row vectors.  The intended
fixtures are deliberately small and exact; this is not a numerical package.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations

from dirichlet_stasheff_common import (
    Q, determinant, identity, inverse, matrix, mmul, msub, rank, transpose,
    zero,
)


def shape(value, empty_columns=0):
    return len(value), len(value[0]) if value else empty_columns


def rref(value, columns=None):
    rows = len(value)
    if columns is None:
        columns = len(value[0]) if value else 0
    work = [list(row) for row in value]
    if any(len(row) != columns for row in work):
        raise ValueError("ragged matrix")
    pivots = []
    pivot_row = 0
    for column in range(columns):
        pivot = next((i for i in range(pivot_row, rows) if work[i][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [entry / scale for entry in work[pivot_row]]
        for i in range(rows):
            if i == pivot_row or not work[i][column]:
                continue
            scale = work[i][column]
            work[i] = [a - scale * b for a, b in zip(work[i], work[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return tuple(tuple(row) for row in work), tuple(pivots)


def row_basis(value, columns=None):
    reduced, _ = rref(value, columns)
    return tuple(row for row in reduced if any(row))


def nullspace(value, columns=None):
    if columns is None:
        columns = len(value[0]) if value else 0
    reduced, pivots = rref(value, columns)
    free = tuple(column for column in range(columns) if column not in pivots)
    answer = []
    for free_column in free:
        vector = [Q(0) for _ in range(columns)]
        vector[free_column] = Q(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row][free_column]
        answer.append(tuple(vector))
    return tuple(answer)


def hstack(left, right):
    if len(left) != len(right):
        raise ValueError("horizontal blocks need equal row count")
    return tuple(tuple(a) + tuple(b) for a, b in zip(left, right))


def vstack(top, bottom):
    if top and bottom and len(top[0]) != len(bottom[0]):
        raise ValueError("vertical blocks need equal column count")
    return tuple(top) + tuple(bottom)


def block_symmetric(interior, coupling, boundary):
    """Return [[boundary, coupling^T], [coupling, interior]]."""
    return vstack(hstack(boundary, transpose(coupling)),
                  hstack(coupling, interior))


def matvec(left, vector):
    return tuple(sum((entry * value for entry, value in zip(row, vector)), Q(0))
                 for row in left)


def vecmat(vector, right):
    return tuple(sum((vector[i] * right[i][j] for i in range(len(vector))), Q(0))
                 for j in range(len(right[0]) if right else 0))


def dot(left, right):
    return sum((a * b for a, b in zip(left, right)), Q(0))


def image_vectors(value, vectors):
    return tuple(matvec(value, vector) for vector in vectors)


def subspace_equal(left, right, columns=None):
    if columns is None:
        columns = len(left[0]) if left else (len(right[0]) if right else 0)
    return row_basis(left, columns) == row_basis(right, columns)


def annihilator_basis(vectors, ambient_dimension):
    return nullspace(vectors, ambient_dimension)


def complement_basis(subspace, ambient_dimension):
    """Choose coordinate vectors extending ``subspace`` to a full basis."""
    current = list(row_basis(subspace, ambient_dimension))
    complement = []
    current_rank = len(current)
    for index in range(ambient_dimension):
        candidate = tuple(Q(i == index) for i in range(ambient_dimension))
        trial = row_basis(tuple(current) + (candidate,), ambient_dimension)
        if len(trial) > current_rank:
            current.append(candidate)
            complement.append(candidate)
            current_rank += 1
        if current_rank == ambient_dimension:
            break
    return tuple(complement)


def symplectic_pair(left, right):
    if len(left) != len(right) or len(left) % 2:
        raise ValueError("symplectic vectors need equal even dimension")
    n = len(left) // 2
    return dot(left[:n], right[n:]) - dot(left[n:], right[:n])


def is_isotropic(relation):
    return all(symplectic_pair(left, right) == 0
               for left in relation for right in relation)


def relation_plucker(relation):
    """All maximal minors of a row basis, keyed by selected columns."""
    dimension = len(relation)
    ambient = len(relation[0]) if relation else 0
    return tuple(
        (chosen, determinant(tuple(tuple(relation[i][j] for j in chosen)
                                   for i in range(dimension))))
        for chosen in combinations(range(ambient), dimension)
    )


def exterior_reduce_packet(packet, boundary_dimension, keep):
    """Coisotropically reduce Pluecker coordinates by exterior contraction.

    For each forgotten port, contract with its current-coordinate covector;
    then project away both coordinates of that port.  A zero result records a
    nontransverse/excess reduction and is intentionally not repaired here.
    """
    n = boundary_dimension
    keep = tuple(keep)
    if len(set(keep)) != len(keep) or any(index < 0 or index >= n for index in keep):
        raise ValueError("invalid retained positions")
    if tuple(sorted(keep)) != keep:
        raise ValueError("exterior reducer currently requires ordered positions")
    coordinates = dict(packet)
    for dropped in (index for index in range(n) if index not in keep):
        current_index = n + dropped
        contracted = {}
        for key, value in coordinates.items():
            if current_index not in key:
                continue
            position = key.index(current_index)
            reduced_key = key[:position] + key[position + 1:]
            contracted[reduced_key] = contracted.get(reduced_key, Q(0)) + ((-1) ** position) * value
        coordinates = contracted

    reduced = []
    b = len(keep)
    for chosen in combinations(range(2 * b), b):
        old_key = tuple(sorted(
            keep[index] if index < b else n + keep[index - b]
            for index in chosen
        ))
        reduced.append((chosen, coordinates.get(old_key, Q(0))))
    return tuple(reduced)


def projective_normalize(coordinates):
    values = tuple(value for _, value in coordinates)
    pivot = next((value for value in values if value), None)
    if pivot is None:
        return tuple((key, Q(0)) for key, _ in coordinates)
    return tuple((key, value / pivot) for key, value in coordinates)


def permutation_sign(sequence):
    inversions = sum(sequence[i] > sequence[j]
                     for i in range(len(sequence))
                     for j in range(i + 1, len(sequence)))
    return Q(-1 if inversions % 2 else 1)


def bordered_plucker(interior, coupling, boundary):
    """Fraction-free graph-Pluecker packet indexed by n ambient columns.

    A selected potential set U has complement P; selected current columns are
    Q.  The coordinate is the shuffle sign times det [[A,B_Q],[B_P^T,D_PQ]].
    """
    m = len(interior)
    n = len(boundary)
    coordinates = []
    for chosen in combinations(range(2 * n), n):
        potentials = tuple(index for index in chosen if index < n)
        currents = tuple(index - n for index in chosen if index >= n)
        missing = tuple(index for index in range(n) if index not in potentials)
        if len(missing) != len(currents):
            raise AssertionError("Pluecker address has mismatched minor rank")
        rows = []
        for i in range(m):
            rows.append(tuple(interior[i]) + tuple(coupling[i][q] for q in currents))
        for p in missing:
            rows.append(tuple(coupling[i][p] for i in range(m))
                        + tuple(boundary[p][q] for q in currents))
        value = permutation_sign(potentials + missing) * determinant(matrix(rows))
        coordinates.append((chosen, value))
    return tuple(coordinates)


def boundary_relation(interior, coupling, boundary):
    """Return the exact existential boundary behavior and its defects.

    ``interior`` is A on X, ``coupling`` is B: U -> X, and ``boundary`` is
    D on U.  Relation rows are vectors ``(u,j)`` in U + U*.
    """
    m = len(interior)
    n = len(boundary)
    if any(len(row) != m for row in interior):
        raise ValueError("interior block must be square")
    if len(coupling) != m or any(len(row) != n for row in coupling):
        raise ValueError("coupling has wrong shape")
    if any(len(row) != n for row in boundary):
        raise ValueError("boundary block must be square")
    if transpose(interior) != interior or transpose(boundary) != boundary:
        raise ValueError("diagonal blocks must be symmetric")

    constraint = hstack(coupling, interior) if m else ()
    witnesses = nullspace(constraint, n + m)
    relation_vectors = []
    for witness in witnesses:
        u = witness[:n]
        x = witness[n:]
        boundary_current = matvec(boundary, u)
        interior_current = (matvec(transpose(coupling), x)
                            if m else tuple(Q(0) for _ in range(n)))
        current = tuple(a + b for a, b in zip(boundary_current, interior_current))
        relation_vectors.append(tuple(u) + current)
    relation = row_basis(tuple(relation_vectors), 2 * n)

    kernel_a = nullspace(interior, m)
    visible_vectors = tuple(matvec(transpose(coupling), vector) for vector in kernel_a)
    multivalue = row_basis(visible_vectors, n)
    silent = nullspace(vstack(interior, transpose(coupling)), m)
    domain = row_basis(tuple(row[:n] for row in relation), n)

    return {
        "relation": relation,
        "witness_space": witnesses,
        "kernel_A": kernel_a,
        "current_multivalue": multivalue,
        "silent_gauge": silent,
        "potential_domain": domain,
        "boundary_dimension": n,
        "interior_dimension": m,
    }


def quotient_silent_gauge(interior, coupling, boundary, complement=None):
    """Present the same boundary behavior after quotienting silent H."""
    data = boundary_relation(interior, coupling, boundary)
    h = data["silent_gauge"]
    m = len(interior)
    if complement is None:
        complement = complement_basis(h, m)
    # Keep the supplied quotient frame rather than replacing it by its RREF.
    # Its determinant scale is genuine determinant-line presentation data even
    # though it disappears after projectivizing the boundary relation.
    complement = tuple(tuple(Q(value) for value in row) for row in complement)
    if len(complement) != m - len(h) or len(row_basis(complement, m)) != len(complement):
        raise ValueError("complement has wrong dimension")
    if len(row_basis(tuple(h) + tuple(complement), m)) != m:
        raise ValueError("chosen rows do not complement silent gauge")
    if complement:
        reduced_a = mmul(mmul(complement, interior), transpose(complement))
        reduced_b = mmul(complement, coupling)
    else:
        reduced_a = ()
        reduced_b = ()
    reduced = boundary_relation(reduced_a, reduced_b, boundary)
    return {
        "interior": reduced_a,
        "coupling": reduced_b,
        "boundary": boundary,
        "complement": complement,
        "silent_gauge": h,
        "relation": reduced["relation"],
        "residual_silent_gauge": reduced["silent_gauge"],
    }


def schur_response(interior, coupling, boundary):
    return msub(boundary, mmul(mmul(transpose(coupling), inverse(interior)), coupling))


def graph_relation(response):
    n = len(response)
    return row_basis(tuple(tuple(identity(n)[i]) + tuple(response[j][i] for j in range(n))
                           for i in range(n)), 2 * n)


def relation_graph_matrix(relation):
    """Recover the symmetric map whose graph is ``relation``.

    Raises when the potential projection is not invertible.
    """
    n = len(relation)
    if not n:
        return ()
    potential = tuple(tuple(row[j] for j in range(n)) for row in relation)
    current = tuple(tuple(row[n + j] for j in range(n)) for row in relation)
    return transpose(mmul(inverse(potential), current))


def relation_domain(relation):
    n = len(relation[0]) // 2 if relation else 0
    return row_basis(tuple(row[:n] for row in relation), n)


def relation_multivalue(relation):
    n = len(relation[0]) // 2 if relation else 0
    if not relation:
        return ()
    potential = tuple(tuple(row[j] for j in range(n)) for row in relation)
    coefficients = nullspace(transpose(potential), len(relation))
    currents = tuple(vecmat(coeff, relation)[n:] for coeff in coefficients)
    return row_basis(currents, n)


def relation_profile(relation):
    n = len(relation[0]) // 2 if relation else 0
    domain = relation_domain(relation)
    multivalue = relation_multivalue(relation)
    return {
        "boundary_dimension": n,
        "relation_dimension": len(relation),
        "domain_dimension": len(domain),
        "multivalue_dimension": len(multivalue),
        "isotropic": is_isotropic(relation),
        "Lagrangian": len(relation) == n and is_isotropic(relation),
        "domain_is_multivalue_annihilator": subspace_equal(
            domain, annihilator_basis(multivalue, n), n),
    }


def reduce_relation(relation, keep):
    """Coisotropically reduce a potential/current relation.

    The currents on forgotten ports are set to zero and their potentials are
    existentially forgotten.  ``keep`` is an ordered tuple of old positions.
    """
    if not relation:
        if keep:
            raise ValueError("cannot keep ports of an empty relation")
        return {"relation": (), "trajectory_space": (), "excess": 0}
    n = len(relation[0]) // 2
    keep = tuple(keep)
    if len(set(keep)) != len(keep) or any(index < 0 or index >= n for index in keep):
        raise ValueError("invalid retained positions")
    eliminate = tuple(index for index in range(n) if index not in keep)
    current_constraint = tuple(
        tuple(relation[row][n + column] for row in range(len(relation)))
        for column in eliminate
    )
    coefficients = nullspace(current_constraint, len(relation))
    projected = []
    for coeff in coefficients:
        value = vecmat(coeff, relation)
        projected.append(tuple(value[index] for index in keep)
                         + tuple(value[n + index] for index in keep))
    reduced = row_basis(tuple(projected), 2 * len(keep))
    return {
        "relation": reduced,
        "trajectory_space": coefficients,
        "excess": len(coefficients) - len(reduced),
        "eliminated": eliminate,
    }


def reduction_trajectory(relation, keep):
    """Return trajectory and excess spaces for one coisotropic reduction."""
    reduced = reduce_relation(relation, keep)
    if not relation:
        return {**reduced, "trajectory_vectors": (), "excess_coefficients": (), "excess_vectors": ()}
    n = len(relation[0]) // 2
    trajectory_vectors = tuple(vecmat(coeff, relation)
                               for coeff in reduced["trajectory_space"])
    projected = tuple(
        tuple(value[index] for index in keep)
        + tuple(value[n + index] for index in keep)
        for value in trajectory_vectors
    )
    excess_coefficients = nullspace(transpose(projected), len(trajectory_vectors))
    excess_vectors = row_basis(
        tuple(vecmat(coeff, trajectory_vectors) for coeff in excess_coefficients),
        2 * n,
    )
    return {
        **reduced,
        "trajectory_vectors": trajectory_vectors,
        "excess_coefficients": excess_coefficients,
        "excess_vectors": excess_vectors,
    }


def relation_invariants(data):
    n = data["boundary_dimension"]
    relation = data["relation"]
    multivalue = data["current_multivalue"]
    domain = data["potential_domain"]
    silent = data["silent_gauge"]
    return {
        "relation_dimension": len(relation),
        "isotropic": is_isotropic(relation),
        "Lagrangian": len(relation) == n and is_isotropic(relation),
        "domain_dimension": len(domain),
        "multivalue_dimension": len(multivalue),
        "silent_dimension": len(silent),
        "domain_is_multivalue_annihilator": subspace_equal(
            domain, annihilator_basis(multivalue, n), n),
        "witness_dimension": len(data["witness_space"]),
        "exact_fibre_dimension": len(data["witness_space"]) - len(relation),
    }
