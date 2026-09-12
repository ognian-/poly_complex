#!/usr/bin/env sage
"""Exact S6 intertwiner from matching-nerve H2 to the signed eigen-one packet."""
from itertools import combinations
import json
import os
from pathlib import Path


ROOT = Path(os.environ.get("POLY_COMPLEX_ROOT", Path.cwd())).resolve()
OUTPUT = ROOT / "theory131-matching-intertwiner.json"


def matchings(vertices):
    vertices = tuple(vertices)
    if not vertices:
        yield ()
        return
    first = vertices[0]
    for position in range(1, len(vertices)):
        second = vertices[position]
        remaining = vertices[1:position] + vertices[position + 1:]
        for tail in matchings(remaining):
            yield tuple(sorted(((first, second),) + tail))


def action_on_matchings(permutation, rows):
    lookup = {row: i for i, row in enumerate(rows)}
    result = []
    for row in rows:
        image = tuple(sorted(tuple(sorted((permutation[a], permutation[b]))) for a, b in row))
        result.append(lookup[image])
    return result


def sign_of_order(values):
    inversions = sum(values[i] > values[j] for i in range(len(values)) for j in range(i+1, len(values)))
    return -1 if inversions % 2 else 1


def permutation_sign(permutation):
    return sign_of_order(permutation)


def chain_action(permutation, simplices, matching_rows):
    match_action = action_on_matchings(permutation, matching_rows)
    lookup = {simplex: i for i, simplex in enumerate(simplices)}
    action_matrix = matrix(QQ, len(simplices), len(simplices))
    for column, simplex in enumerate(simplices):
        raw = [match_action[i] for i in simplex]
        ordered = tuple(sorted(raw))
        action_matrix[lookup[ordered], column] = sign_of_order(raw)
    return action_matrix


def boundary(source, target):
    lookup = {simplex: i for i, simplex in enumerate(target)}
    out = matrix(QQ, len(target), len(source))
    for column, simplex in enumerate(source):
        for position in range(len(simplex)):
            face = simplex[:position] + simplex[position+1:]
            out[lookup[face], column] = (-1)^position
    return out


def coordinates_in_row_basis(basis_matrix, vector):
    return basis_matrix.transpose().solve_right(vector)


def restricted_action(ambient_action, basis_rows, prefix_rows=()):
    combined = matrix(QQ, list(prefix_rows) + list(basis_rows))
    columns = []
    for basis in basis_rows:
        image = ambient_action * vector(QQ, basis)
        coords = coordinates_in_row_basis(combined, image)
        columns.append(vector(QQ, coords[len(prefix_rows):]))
    return matrix(QQ, columns).transpose()


def solve_intertwiner(h_actions, e_actions):
    equations = []
    for AH, AE in zip(h_actions, e_actions):
        contributions = []
        for row in range(9):
            for column in range(9):
                unit = matrix(QQ, 9, 9)
                unit[row, column] = 1
                contributions.append(unit * AH - AE * unit)
        # flatten each contribution in the same row-major order
        block = matrix(QQ, [[contributions[var][r][c]
                             for var in range(81)]
                            for r in range(9) for c in range(9)])
        equations.append(block)
    system = block_matrix([[equations[0]], [equations[1]]])
    kernel = system.right_kernel()
    candidates = []
    for coeffs in kernel.basis():
        X = matrix(QQ, 9, 9, list(coeffs))
        candidates.append(X)
        if X.rank() == 9:
            return X, kernel.dimension(), system.rank()
    # If a generic combination is needed, a bounded deterministic search keeps
    # the certificate reproducible.
    for scale in range(1, 50):
        coeffs = sum(((scale^i) * vector(QQ, row) for i, row in enumerate(kernel.basis())),
                     vector(QQ, 81))
        X = matrix(QQ, 9, 9, list(coeffs))
        if X.rank() == 9:
            return X, kernel.dimension(), system.rank()
    raise RuntimeError("no invertible equivariant intertwiner found")


def compute():
    matching_rows = sorted(set(matchings(range(6))))
    # Packet intersections depend only on shared matching edges in the Theory
    # 130 exact cover: every pair intersects, and a higher tuple lies in the
    # support nerve exactly when its common character packet is nonempty.  We
    # reconstruct that nerve from the pinned 1860-character criterion.
    def residue(value):
        return ((value - 1) % 7) + 1
    rational = [row for row in cartesian_product([range(1, 7)] * 6)
                if sum(row) % 7 == 0
                and all(sum(residue(unit * entry) for entry in row) == 21 for unit in range(1, 7))]
    packets = [set(tuple(row) for row in rational
                   if all(row[a] + row[b] == 7 for a, b in matching))
               for matching in matching_rows]
    simplices = []
    for arity in range(1, 16):
        level = [simplex for simplex in combinations(range(15), arity)
                 if set.intersection(*(packets[i] for i in simplex))]
        if not level:
            break
        simplices.append(level)
    B2 = boundary(simplices[2], simplices[1])
    B3 = boundary(simplices[3], simplices[2])
    boundaries = list(B3.column_space().basis())
    span = VectorSpace(QQ, len(simplices[2])).subspace(boundaries)
    h_basis = []
    for cycle in B2.right_kernel().basis():
        if cycle not in span:
            h_basis.append(cycle)
            span = VectorSpace(QQ, len(simplices[2])).subspace(boundaries + h_basis)
    assert len(h_basis) == 9

    adjacency = matrix(QQ, 15, 15)
    for i, j in combinations(range(15), 2):
        adjacency[i, j] = adjacency[j, i] = int(bool(set(matching_rows[i]) & set(matching_rows[j])))
    e_basis = list((adjacency - identity_matrix(QQ, 15)).right_kernel().basis())
    assert len(e_basis) == 9

    generators = [
        [1, 0, 2, 3, 4, 5],
        [1, 2, 3, 4, 5, 0],
    ]
    h_actions = []
    e_actions = []
    for permutation in generators:
        G2 = chain_action(permutation, simplices[2], matching_rows)
        h_actions.append(restricted_action(G2, h_basis, boundaries))
        match = action_on_matchings(permutation, matching_rows)
        PM = matrix(QQ, 15, 15)
        for column, target in enumerate(match):
            PM[target, column] = permutation_sign(permutation)
        e_actions.append(restricted_action(PM, e_basis))
    X, hom_dimension, equation_rank = solve_intertwiner(h_actions, e_actions)
    scale = lcm([entry.denominator() for entry in X.list()])
    integral = scale * X
    divisor = gcd([ZZ(entry) for entry in integral.list() if entry])
    integral = integral / divisor
    checks = {
        "matching_count": len(matching_rows) == 15,
        "nerve_f_vector": [len(level) for level in simplices] == [15, 105, 200, 150, 60, 10],
        "boundary_ranks": [B2.rank(), B3.rank()] == [91, 100],
        "H2_dimension": len(h_basis) == 9,
        "eigen1_dimension": len(e_basis) == 9,
        "intertwiner_rank": integral.rank() == 9,
        "generator_equivariance": all(integral * AH == AE * integral for AH, AE in zip(h_actions, e_actions)),
    }
    payload = {
        "checks": checks,
        "failures": int(sum(not bool(value) for value in checks.values())),
        "H2_basis_rows": [[int(x) for x in row] for row in h_basis],
        "eigen1_basis_rows": [[int(x) for x in row] for row in e_basis],
        "H2_generator_actions": [[[int(x) for x in row] for row in M.rows()] for M in h_actions],
        "signed_eigen1_generator_actions": [[[int(x) for x in row] for row in M.rows()] for M in e_actions],
        "intertwiner": [[int(x) for x in row] for row in integral.rows()],
        "intertwiner_determinant": int(integral.det()),
        "Hom_equation_rank": int(equation_rank),
        "Hom_space_dimension": int(hom_dimension),
        "interpretation": "explicit S6-equivariant isomorphism H2(N_match;Q) -> sign tensor E_1(A_match); not a map to geometric edge Ext",
    }
    OUTPUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    if payload["failures"]:
        raise SystemExit(1)


compute()
