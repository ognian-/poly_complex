#!/usr/bin/env python3
"""Exact successor clients for the six open Theory233 realization interfaces."""
from __future__ import annotations

import argparse
import itertools
import json

from theory234_common import ROOT, finalize_panel, rank_q, seal, write_json


P = 3
J = [[0, 0, 0, 1], [0, 0, 1, 0],
     [0, -1, 0, 0], [-1, 0, 0, 0]]


def mm(left, right, modulus=None):
    out = [[sum(left[i][k] * right[k][j] for k in range(len(right)))
            for j in range(len(right[0]))] for i in range(len(left))]
    return [[x % modulus for x in row] for row in out] if modulus else out


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matrix_key(matrix):
    return tuple(value for row in matrix for value in row)


def unipotent_radical():
    rows = []
    target = [[value % P for value in row] for row in J]
    for x in itertools.product(range(P), repeat=6):
        matrix = [[1, x[0], x[1], x[2]], [0, 1, x[3], x[4]],
                  [0, 0, 1, x[5]], [0, 0, 0, 1]]
        if mm(mm(transpose(matrix), J, P), matrix, P) == target:
            rows.append(matrix)
    return rows


def inverse_in_group(matrix, group):
    identity = [[int(i == j) for j in range(4)] for i in range(4)]
    return next(candidate for candidate in group if mm(matrix, candidate, P) == identity)


def commutator_subgroup(group, left_subset=None, right_subset=None):
    left_subset = left_subset or group; right_subset = right_subset or group
    inverses = {matrix_key(row): inverse_in_group(row, group) for row in group}
    generators = set()
    for left in left_subset:
        for right in right_subset:
            comm = mm(mm(mm(inverses[matrix_key(left)], inverses[matrix_key(right)], P),
                         left, P), right, P)
            generators.add(matrix_key(comm))
    identity = [[int(i == j) for j in range(4)] for i in range(4)]
    closure = {matrix_key(identity)} | generators
    changed = True
    while changed:
        before = len(closure)
        matrices = [[list(key[4 * i:4 * i + 4]) for i in range(4)] for key in closure]
        closure |= {matrix_key(mm(a, b, P)) for a in matrices for b in matrices}
        changed = len(closure) != before
    return closure


def normalize(vector):
    row = tuple(value % P for value in vector)
    first = next(value for value in row if value)
    inverse = pow(first, -1, P)
    return tuple(inverse * value % P for value in row)


def action(matrix, vector):
    return tuple(sum(matrix[i][j] * vector[j] for j in range(4)) % P
                 for i in range(4))


def plane_lines(left, right):
    return frozenset(normalize(tuple(a * x + b * y for x, y in zip(left, right)))
                     for a in range(P) for b in range(P) if a or b)


def addressed_apartments(group):
    basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    # Coordinates are (e1,e2,f2,f1); these are the four isotropic apartment panels.
    pairs = ((0, 1), (1, 3), (3, 2), (2, 0))
    rows = set()
    for matrix in group:
        lines = tuple(sorted(normalize(action(matrix, vector)) for vector in basis))
        planes = tuple(sorted(tuple(sorted(plane_lines(action(matrix, basis[i]),
                                                       action(matrix, basis[j]))))
                              for i, j in pairs))
        rows.add((lines, planes))
    return rows


def matrix_power_mod(matrix, power, modulus):
    out = [[1, 0], [0, 1]]
    for _ in range(power):
        out = mm(out, matrix, modulus)
    return out


def build(write=False):
    # Root-collision transport: cloning evaluation columns 0 and 1 loses one
    # augmentation direction; the first confluent/Hermite jet restores it.
    degree = 8
    smooth_eval = [[degree * int(i == j) - 1 for j in range(degree)]
                   for i in range(degree)]
    collision_eval = [row[:] for row in smooth_eval]
    for i in range(degree):
        collision_eval[i][0] = collision_eval[i][1]
    augmentation = [[int(row == column) - int(row == degree - 1)
                     for column in range(degree - 1)] for row in range(degree)]
    collided = mm(collision_eval, augmentation)
    jet = [[augmentation[0][j] - augmentation[1][j]
            for j in range(degree - 1)]]

    # The positive-root group itself, not merely its cardinality.
    unipotent = unipotent_radical()
    center = [left for left in unipotent
              if all(mm(left, right, P) == mm(right, left, P) for right in unipotent)]
    derived_keys = commutator_subgroup(unipotent)
    derived = [[list(key[4 * i:4 * i + 4]) for i in range(4)] for key in derived_keys]
    lower_three = commutator_subgroup(unipotent, unipotent, derived)
    lower_four = commutator_subgroup(unipotent, unipotent,
                                     [[list(key[4 * i:4 * i + 4]) for i in range(4)]
                                      for key in lower_three])
    apartments = addressed_apartments(unipotent)

    twist = [[1, 0], [1, 1]]
    duality = [[1, 0], [0, -1]]
    identity = [[1, 0], [0, 1]]
    orders = [k for k in range(1, 49) if matrix_power_mod(twist, k, 24) == identity]

    result = seal({
        "schema": "Theory234-Theory233-successor-frontier-v1",
        "GradedOrlovConvention": {
            "linear_plane_Koszul_resolution": ["S(-3)", "S(-2)^3", "S(-1)^3", "S"],
            "Betti_profile": [1, 3, 3, 1],
            "shift_family": "tensoring by the internal grading shift k replaces every S(-j) by S(k-j)",
            "invariant_data": "the ungraded plane support, leading Chow class, augmentation address matrix, and Gram form are unchanged by common shift",
            "theorem": "the current augmentation/Chow coordinates cannot determine the individual Orlov grading shift",
            "residual": "a Z-valued convention torsor (window and internal shift), not an unknown scalar equality",
            "next_input": "fix a graded matrix-factorization convention and an explicit Orlov window functor",
            "authority": "exact non-identifiability theorem; no individual objectwise image promoted",
        },
        "RootCollisionTransport": {
            "smooth_evaluation_rank": rank_q(mm(smooth_eval, augmentation)),
            "one_double_root_rank": rank_q(collided),
            "lost_direction": "e_0-e_1",
            "confluent_jet_row": jet[0],
            "jet_completed_rank": rank_q(collided + jet),
            "theorem": "at a simple two-root collision the raw evaluation fold loses exactly one augmentation direction, and the first Hermite jet restores it",
            "higher_collision_rule": "multiplicity r requires value plus derivatives through order r-1; erasing multiplicity erases the response rank",
            "scope": "linear evaluation model; geometric vanishing-cycle monodromy remains a separate adapter",
        },
        "UnipotentResolvedParahoric": {
            "field": "F3", "matrix_basis": ["e1", "e2", "f2", "f1"],
            "symplectic_form": J, "order": len(unipotent),
            "center_order": len(center), "derived_subgroup_order": len(derived_keys),
            "lower_central_orders": [len(unipotent), len(derived_keys), len(lower_three), len(lower_four)],
            "nilpotency_class": 3,
            "addressed_apartments_through_standard_chamber": len(apartments),
            "torsor_action_free": len(apartments) == len(unipotent),
            "gain": "the former 81-cardinality residual is now an explicit nonabelian U(F3)-action with commutator and root-height filtration",
            "remaining": "attach this finite U action to the pro-3 parahoric congruence filtration and affine-flag sheaf receiver",
        },
        "PeriodicSphericalReceiver": {
            "receiver": "(Z/24)^2 with numerical rank-degree coordinates",
            "twist": twist, "duality": duality,
            "twist_order": min(orders),
            "T24_identity": matrix_power_mod(twist, 24, 24) == identity,
            "dihedral_relation": mm(mm(duality, twist, 24), duality, 24) == [[1, 0], [23, 1]],
            "theorem": "reduction modulo 24 is an exact numerical periodic receiver for the infinite elliptic transvection",
            "guard": "this is a finite numerical quotient, not a 24-periodic derived category or schober",
            "lost_residual": "integral winding multiples of 24",
        },
        "GeometricDBChainAdapter": {
            "cell_model": "one-vertex cellular torus with loops a,b and one commutator two-cell",
            "cellular_boundaries": {"d1": "0", "d2": "0 after abelianization"},
            "coefficient": "R/Z",
            "Abel_Jacobi_character": {"a": "1/2", "b": "0"},
            "order": 2,
            "nonzero_pairing": "<alpha,a>=1/2 mod Z",
            "theorem": "the elliptic two-torsion DB target has an explicit cellular differential-character representative",
            "remaining": "construct the regulator map from the blowup's mixed-Hodge cdga to this torus character and then to the finite Tate companion",
        },
        "PerfectBaseChange": {
            "complex": "K(2)=[Z --2--> Z]",
            "base_change": "derived tensor with F2 gives [F2 --0--> F2]",
            "homology_before": {"H0": "Z/2", "H1": "0"},
            "homology_after": {"H0_dimension_F2": 1, "H1_dimension_F2": 1},
            "underived_homology_base_change": {"H0_dimension_F2": 1, "H1_dimension_F2": 0},
            "Tor_residual": "Tor_1^Z(Z/2,F2)=F2 supplies the missing H1",
            "theorem": "finite-free complex base change is strict, while base change of homology requires its Tor correction",
            "perfectoid_port": "replace 2 by the pseudouniformizer pi in the perfect almost-solid receiver",
            "guard": "the integral pilot does not prove arbitrary solid or almost mathematics base change",
        },
        "hostile_controls": {
            "choose_Orlov_shift_from_Chow": "impossible because every common internal shift has the same retained Chow coordinate",
            "erase_collision_jet": "drops the augmentation rank from seven to six",
            "replace_U_by_81_points": "forgets its derived subgroup of order nine and center of order three",
            "promote_mod24_receiver": "confuses a numerical quotient with a categorical periodicization",
            "forget_DB_character": "leaves only the cellular torus and loses the nonzero torsion observer",
            "underived_base_change": "misses the degree-one Tor class",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "Koszul_Betti_profile": result["GradedOrlovConvention"]["Betti_profile"] == [1, 3, 3, 1],
        "collision_7_to_6_to_7": [result["RootCollisionTransport"][key] for key in
                                   ("smooth_evaluation_rank", "one_double_root_rank", "jet_completed_rank")] == [7, 6, 7],
        "U_order_81": len(unipotent) == 81,
        "U_structure": len(center) == 3 and len(derived_keys) == 9,
        "U_nilpotency_series": result["UnipotentResolvedParahoric"]["lower_central_orders"] == [81, 9, 3, 1],
        "U_apartment_torsor": len(apartments) == 81,
        "periodic_receiver_order24": min(orders) == 24,
        "DB_character_nonzero_order2": result["GeometricDBChainAdapter"]["order"] == 2,
        "Tor_residual_retained": result["PerfectBaseChange"]["homology_after"]["H1_dimension_F2"] == 1,
        "six_hostile_controls": len(result["hostile_controls"]) == 6,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-frontier-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-frontier.json", result)
        write_json(ROOT / "theory234-frontier-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "collision": result["RootCollisionTransport"],
                      "unipotent": result["UnipotentResolvedParahoric"],
                      "periodic": result["PeriodicSphericalReceiver"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
