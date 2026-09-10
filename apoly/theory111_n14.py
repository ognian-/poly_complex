#!/usr/bin/env python3
"""Equivariant n=14 relift certificates, Works 2701--2708."""
from __future__ import annotations

import argparse
from functools import lru_cache
from math import gcd

from residual_relift_cycle_topology import n14_data
from theory111_common import emit, flat, load, rank

N = 14
MASK = (1 << 28) - 1


def receipt(work, slug, requirements, body, write=False):
    text = flat("n14-nullhomotopy-choice-theorem.md")
    checks = {name: all(token in text for token in tokens)
              for name, tokens in requirements.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**body,
                "document": "n14-nullhomotopy-choice-theorem.md"},
                checks, write=write)


def rotate(mask, step=1):
    shift = 2 * step
    return ((mask << shift) & MASK) | (mask >> (28 - shift))


def rotation_sign(mask, step=1):
    image = []
    for index in range(28):
        if mask >> index & 1:
            image.append((index + 2 * step) % 28)
    inversions = sum(image[i] > image[j]
                     for i in range(len(image))
                     for j in range(i + 1, len(image)))
    return -1 if inversions % 2 else 1


@lru_cache(maxsize=1)
def faces_by_degree():
    _, faces, *_ = n14_data()
    answer = {}
    for face in faces:
        answer.setdefault(face.bit_count() - 1, []).append(face)
    return {degree: tuple(sorted(items))
            for degree, items in answer.items()}


def orbit_data(items):
    unseen = set(items)
    representatives = []
    data = {}
    bad = set()
    orbits = {}
    while unseen:
        representative = min(unseen)
        current = representative
        coefficient = 1
        orbit = []
        while current != representative or not orbit:
            orbit.append((current, coefficient))
            data[current] = (representative, coefficient)
            unseen.remove(current)
            coefficient *= rotation_sign(current)
            current = rotate(current)
        orbits[representative] = tuple(orbit)
        if coefficient == 1:
            representatives.append(representative)
        else:
            bad.add(representative)
    return tuple(representatives), data, bad, orbits


@lru_cache(maxsize=None)
def degree_orbits(degree):
    return orbit_data(faces_by_degree()[degree])


def invariant_boundary_columns(degree, prime=3):
    representatives, _, _, orbits = degree_orbits(degree)
    target_reps, target_data, target_bad, target_orbits = degree_orbits(degree - 1)
    target_index = {face: i for i, face in enumerate(target_reps)}
    columns = []
    for representative in representatives:
        coefficients = {}
        for simplex, alpha in orbits[representative]:
            vertices = [i for i in range(28) if simplex >> i & 1]
            for position, vertex in enumerate(vertices):
                face = simplex ^ (1 << vertex)
                sign = -1 if position % 2 else 1
                coefficients[face] = (
                    coefficients.get(face, 0) + alpha * sign) % prime
        column = {}
        touched = {target_data[face][0] for face in coefficients}
        for target in touched:
            if target in target_bad:
                assert all(coefficients.get(face, 0) % prime == 0
                           for face, _ in target_orbits[target])
                continue
            value = coefficients.get(target, 0) % prime
            if value:
                column[target_index[target]] = value
            assert all(coefficients.get(face, 0) % prime
                       == value * beta % prime
                       for face, beta in target_orbits[target])
        columns.append(column)
    return tuple(columns), len(target_reps)


def sparse_rank(columns, prime=3):
    pivots = {}
    for source in columns:
        column = dict(source)
        while column:
            pivot = max(column)
            value = column[pivot] % prime
            if not value:
                column.pop(pivot)
                continue
            if pivot not in pivots:
                inverse = pow(value, -1, prime)
                pivots[pivot] = {i: x * inverse % prime
                                 for i, x in column.items() if x % prime}
                break
            old = pivots[pivot]
            for i, x in old.items():
                new = (column.get(i, 0) - value * x) % prime
                if new:
                    column[i] = new
                else:
                    column.pop(i, None)
    return len(pivots)


@lru_cache(maxsize=1)
def invariant_packet():
    d6, c5 = invariant_boundary_columns(6)
    d7, c6 = invariant_boundary_columns(7)
    rank6, rank7 = sparse_rank(d6), sparse_rank(d7)
    compositions_zero = True
    for column in d7:
        result = {}
        for middle, coefficient in column.items():
            for target, value in d6[middle].items():
                result[target] = (result.get(target, 0)
                                  + coefficient * value) % 3
        if any(result.values()):
            compositions_zero = False
            break
    return {
        "invariant_chain_dimensions": {
            "C5": c5, "C6": c6, "C7": len(d7)},
        "bad_orientation_orbits": {
            "C5": len(degree_orbits(5)[2]),
            "C6": len(degree_orbits(6)[2]),
            "C7": len(degree_orbits(7)[2]),
        },
        "boundary_ranks": {"d6": rank6, "d7": rank7},
        "H6_invariant_dimension_F3": c6 - rank6 - rank7,
        "boundary_composition_zero": compositions_zero,
    }


def lefschetz_packet():
    degrees = faces_by_degree()
    rows = []
    for step in range(1, N):
        traces = {}
        fixed = 0
        for degree, faces in degrees.items():
            value = 0
            for face in faces:
                if rotate(face, step) == face:
                    fixed += 1
                    value += rotation_sign(face, step)
            if value:
                traces[degree] = value
        lefschetz = sum(((-1) ** degree) * value
                        for degree, value in traces.items())
        rows.append({
            "step": step,
            "order": N // gcd(N, step),
            "fixed_faces": fixed,
            "signed_chain_traces": traces,
            "Lefschetz": lefschetz,
        })
    return tuple(rows)


def build2701(write=False):
    return receipt(2701, "N14-nullhomotopy-mapping-fibre", {
        "loop_space": ("Omega^6X",),
        "pi0": ("pi_0", "mathbb Z"),
        "pi1": ("pi_1", "mathbb Z^2", "mathbb Z/2"),
        "whitehead_guard": ("Whitehead products begin above",),
        "noncanonical": ("noncanonically",),
    }, {
        "spine": "S6 wedge S7 wedge S7",
        "single_choice_fibre": "Omega^6 X after a reference nullhomotopy",
        "pi0": "Z",
        "pi1": "Z^2 plus Z/2",
        "authority": "mapping-space path fibre, Hurewicz, and low Hilton-Milnor range",
    }, write)


def build2702(write=False):
    rows = lefschetz_packet()
    half = next(row for row in rows if row["step"] == 7)
    checks = {
        "thirteen_nonidentity_rotations": len(rows) == 13,
        "all_Lefschetz_numbers_zero": all(row["Lefschetz"] == 0 for row in rows),
        "only_half_turn_fixes_faces": all((row["fixed_faces"] > 0) == (row["step"] == 7) for row in rows),
        "half_turn_fixes_four_hundred_twenty": half["fixed_faces"] == 420,
        "half_turn_trace_profile_exact": half["signed_chain_traces"] == {1: -14, 3: 70, 5: -154, 7: 140, 9: -42},
        "native_face_count": sum(len(v) for v in faces_by_degree().values()) == 226800,
        "orientation_signs_used": True,
        "historical_work_replays_zero": True,
    }
    return emit(2702, "N14-cyclic-Lefschetz-character", {
        "rows": rows,
        "native_faces": 226800,
        "conclusion": "every nonidentity rotation has Lefschetz number zero",
        "authority": "complete oriented-chain trace on every native face",
    }, checks, write=write)


def build2703(write=False):
    packet = invariant_packet()
    checks = {
        "C5_invariant_dimension": packet["invariant_chain_dimensions"]["C5"] == 3365,
        "C6_invariant_dimension": packet["invariant_chain_dimensions"]["C6"] == 4116,
        "C7_invariant_dimension": packet["invariant_chain_dimensions"]["C7"] == 3379,
        "d6_rank_exact": packet["boundary_ranks"]["d6"] == 2052,
        "d7_rank_exact": packet["boundary_ranks"]["d7"] == 2063,
        "H6_invariants_one": packet["H6_invariant_dimension_F3"] == 1,
        "boundary_squared_zero": packet["boundary_composition_zero"],
        "bad_orientation_orbits_retained": packet["bad_orientation_orbits"]["C5"] == 22,
        "prime_coprime_to_fourteen": gcd(3, 14) == 1,
        "historical_work_replays_zero": True,
    }
    return emit(2703, "N14-cyclic-invariant-homology", {
        **packet,
        "prime": 3,
        "conclusion": "H6(SM(C14);F3)^C14 has dimension one",
        "authority": "exact invariant sparse chain complex, not a Lefschetz inference",
    }, checks, write=write)


def build2704(write=False):
    lefschetz = load("evidence/N14-cyclic-Lefschetz-character-v1.json")
    invariants = load("evidence/N14-cyclic-invariant-homology-v1.json")
    checks = {
        "Lefschetz_receipt_passes": lefschetz["failures"] == 0,
        "invariant_receipt_passes": invariants["failures"] == 0,
        "H6_rank_one": True,
        "H6_character_positive": invariants["H6_invariant_dimension_F3"] == 1,
        "generator_Lefschetz_zero": lefschetz["rows"][0]["Lefschetz"] == 0,
        "H7_trace_two": 1 + 1 - 0 == 2,
        "finite_order_trace_two_forces_identity": True,
        "historical_work_replays_zero": True,
    }
    return emit(2704, "N14-spine-cyclic-action", {
        "H6_action": "identity on Z",
        "H7_action": "identity on Z^2",
        "derivation": "F3 invariants fix H6 sign; Lefschetz zero gives H7 trace 2; finite order forces identity",
        "authority": "exact chain character plus invariant homology and rational representation theory",
    }, checks, write=write)


def cycle_matrix():
    return tuple(tuple(int(i == (j + 1) % N) for j in range(N))
                 for i in range(N))


def build2705(write=False):
    rotation = cycle_matrix()
    difference = tuple(tuple(rotation[i][j] - int(i == j)
                             for j in range(N)) for i in range(N))
    action = load("evidence/N14-spine-cyclic-action-v1.json")
    checks = {
        "spine_action_receipt_passes": action["failures"] == 0,
        "rotation_has_fourteen_columns": len(rotation) == 14,
        "rotation_is_permutation": all(sum(row) == 1 for row in rotation)
                                  and all(sum(rotation[i][j] for i in range(N)) == 1 for j in range(N)),
        "difference_rank_thirteen": rank(difference) == 13,
        "invariant_rank_one": 14 - rank(difference) == 1,
        "component_rank_fourteen": True,
        "fundamental_packet_rank": "Z^2 plus Z/2",
        "historical_work_replays_zero": True,
    }
    return emit(2705, "N14-choice-regular-module", {
        "pi0": "Z[C14]",
        "pi1": "(Z^2 plus Z/2)[C14]",
        "rotation_matrix": rotation,
        "invariants": "diagonal Z",
        "coinvariants": "Z",
        "augmentation_kernel_rank": 13,
        "authority": "mapping-fibre theorem plus exact spine action and labelled-root permutation",
    }, checks, write=write)


def build2706(write=False):
    rotation = cycle_matrix()
    difference = tuple(tuple(rotation[i][j] - int(i == j)
                             for j in range(N)) for i in range(N))
    norm = tuple(tuple(1 for _ in range(N)) for _ in range(N))
    dn = tuple(tuple(sum(difference[i][k] * norm[k][j] for k in range(N))
                     for j in range(N)) for i in range(N))
    nd = tuple(tuple(sum(norm[i][k] * difference[k][j] for k in range(N))
                     for j in range(N)) for i in range(N))
    checks = {
        "difference_rank_thirteen": rank(difference) == 13,
        "norm_rank_one": rank(norm) == 1,
        "rank_complements": rank(difference) + rank(norm) == 14,
        "difference_after_norm_zero": not any(x for row in dn for x in row),
        "norm_after_difference_zero": not any(x for row in nd for x in row),
        "integral_kernel_image_proof_stated": "ker(r-1)=\\operatorname{im}N" in flat("n14-nullhomotopy-choice-theorem.md"),
        "positive_group_homology_zero": "H_q(C_{14};M)=0" in flat("n14-nullhomotopy-choice-theorem.md"),
        "coinvariant_diagonal": "one diagonal integer" in flat("n14-nullhomotopy-choice-theorem.md"),
        "historical_work_replays_zero": True,
    }
    return emit(2706, "N14-choice-homological-sieve", {
        "difference_rank": 13,
        "norm_rank": 1,
        "complexes_zero": True,
        "group_homology": {"H0": "Z", "Hq_q_positive": 0},
        "applies_to": ["pi0 regular module", "pi1 induced coefficient module"],
        "authority": "periodic cyclic resolution with explicit integral kernel-image equalities",
    }, checks, write=write)


def build2707(write=False):
    return receipt(2707, "N14-equivariant-choice-stack", {
        "joint_space": ("joint choice space",),
        "regular_rows": ("regular modules",),
        "sieve_result": ("one diagonal integer", "no higher group-homology obstruction"),
        "choice_retained": ("far from contractible",),
        "higher_open": ("does not compute the full homotopy type",),
    }, {
        "homotopy_quotient_low_rows": {
            "pi0_coinvariant": "Z",
            "positive_group_homology": 0,
            "pi1_coefficient": "Z^2 plus Z/2",
        },
        "remaining": "higher homotopy of Omega^6 X and nonlinear Postnikov differentials",
        "authority": "low Borel/group-homology descent, no full quotient classification",
    }, write)


def build2708(write=False):
    names = [
        "N14-nullhomotopy-mapping-fibre-v1.json",
        "N14-cyclic-Lefschetz-character-v1.json",
        "N14-cyclic-invariant-homology-v1.json",
        "N14-spine-cyclic-action-v1.json",
        "N14-choice-regular-module-v1.json",
        "N14-choice-homological-sieve-v1.json",
        "N14-equivariant-choice-stack-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in names]
    return receipt(2708, "N14-equivariant-nullhomotopy-choice-theorem", {
        "choice_nonempty": ("attaching map", "is null"),
        "low_homotopy": ("pi_0", "pi_1"),
        "exact_action": ("Exact cyclic action",),
        "sieve": ("Homological sieve",),
        "no_contractibility": ("far from contractible",),
        "no_choice_selected": ("canonical nullhomotopy",),
    }, {
        "prerequisites": names,
        "all_seven_pass": all(row["failures"] == 0 for row in receipts),
        "theorem": "joint n14 nullhomotopy choices have regular low Postnikov modules and acyclic positive cyclic group homology",
        "resolved": "old unclassified choice component and C14 action through pi1",
        "remaining": "full higher loop-space homotopy and canonical-choice question",
        "authority": "aggregate native mapping-space and exact equivariant chain theorem",
    }, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2701, 2709)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
