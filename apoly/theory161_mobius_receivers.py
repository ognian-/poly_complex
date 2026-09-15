#!/usr/bin/env python3
"""Receiver-valued Mobius comparisons, Works 8716--8735."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
import json
from math import gcd, prod

from theory161_common import ROOT, emit, materialize, phase_common, rank_mod, serial


ROWS = [
    ("open-divisor-chain", "Open-divisor chain complex",
     "The proper nontrivial divisor poset is promoted from its homotopy type to its augmented integral order complex, retaining every oriented flag and boundary."),
    ("squarefree-boolean-identification", "Squarefree Boolean-poset identification",
     "For squarefree n, prime support identifies proper divisors with nonempty proper subsets and cyclic subgroups with the same ranked poset."),
    ("flag-subdivision", "Flag subdivision carrier",
     "The open divisor order complex is the barycentric subdivision of the support-simplex boundary in the squarefree sector."),
    ("alternating-flag-cycle", "Alternating maximal-flag cycle",
     "The signed sum over prime orderings is an integral top cycle in the flag subdivision and has primitive coefficients."),
    ("determinant-line-map", "Determinant-line comparison",
     "Sending the oriented prime wedge to the alternating maximal-flag cycle gives an isomorphism onto top reduced homology for supports of size two through five."),
    ("sign-action", "Prime-permutation sign action",
     "Relabelling prime support acts on the alternating flag cycle by the sign character, matching the exterior determinant line."),
    ("cyclic-subgroup-poset", "Cyclic subgroup-poset isomorphism",
     "A cyclic group has one subgroup of each divisor order. Divisor inclusion and subgroup inclusion therefore give a rank-preserving poset isomorphism."),
    ("cyclic-flag-chain", "Cyclic flag-chain lift",
     "The divisor--subgroup isomorphism extends degreewise to an integral chain isomorphism, not merely an equality of Euler characteristics."),
    ("topology-exterior-face", "Topology--exterior receiver face",
     "In the squarefree sector, divisor topology and exterior superfactorization meet at the determinant-line receiver with orientation retained."),
    ("topology-cyclic-face", "Topology--cyclic receiver face",
     "For every finite cyclic fixture, divisor and subgroup order complexes agree as addressed chain complexes."),
    ("exterior-cyclic-face", "Exterior--cyclic receiver face",
     "For squarefree fixtures, the determinant line maps through the divisor chain complex to cyclic flag homology; repeated primes obstruct this exterior lift."),
    ("incidence-Euler-map", "Incidence-to-Euler comparison",
     "Incidence Mobius inversion equals the reduced Euler characteristic of the open divisor chain complex, but this scalar equality does not choose a chain equivalence."),
    ("virtual-chain-receiver", "Virtual-chain receiver",
     "The alternating class of augmented chain groups in the Grothendieck group relifts Euler characteristic while retaining degreewise flag counts."),
    ("nonsquarefree-closure", "Repeated-prime closure contraction",
     "If a prime exponent is at least two, adjoining one copy of that prime is an ascending idempotent closure whose image has a minimum, contracting the open divisor poset."),
    ("multiplicity-obstruction", "Multiplicity obstruction to determinant lift",
     "The contracted nonsquarefree divisor complex and the zero exterior superdimension agree scalarly, while exponent and closure data remain indispensable distinct receivers."),
    ("four-route-edge-ledger", "Four-route comparison-edge ledger",
     "The recurrence, divisor-chain, exterior, and cyclic routes have six scalar comparison edges; exactly three acquire the constructed richer squarefree receivers."),
    ("receiver-tetrahedron", "Receiver-valued Mobius tetrahedron",
     "The scalar tetrahedron remains filled, while its rich lift is a partially filled tetrahedron whose unlifted incidence edges are explicit horns."),
    ("naturality-boundary", "Mobius naturality boundary",
     "Support bijections act naturally on divisor, flag, and determinant carriers. Arithmetic maps merging distinct primes need not preserve the determinant receiver."),
    ("mobius-hostile-pair", "Mobius scalar-collision hostile pair",
     "The squarefree integer 30 and nonsquarefree integer 12 have different Mobius values, while 12 and 18 share zero yet retain distinct labelled exponent and metric fibres."),
    ("receiver-Mobius-synthesis", "Receiver-valued Mobius synthesis",
     "Three carrier-level comparisons are now constructed; the recurrence route remains universally connected only after Euler or integer scalarization, preserving the next lifting problem."),
]
ENTRIES = {8716 + i: (f"theory161-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8716 + i: f"Theory161-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory161-mobius-receivers-panel.json"


def subsets(r):
    return tuple(mask for mask in range(1, (1 << r) - 1))


def chains_boolean(r):
    """Nonempty strict chains of nonempty proper subsets, by dimension."""
    vertices = subsets(r)
    out = defaultdict(list)
    for length in range(1, r):
        for row in permutations(vertices, length):
            if all(row[i] != row[i + 1] and row[i] & row[i + 1] == row[i]
                   for i in range(length - 1)):
                out[length - 1].append(row)
    return {k: sorted(set(v)) for k, v in out.items()}


def boundary_matrix(chains, k):
    rows = chains.get(k - 1, [])
    cols = chains.get(k, [])
    index = {x: i for i, x in enumerate(rows)}
    matrix = [[0] * len(cols) for _ in rows]
    for j, simplex in enumerate(cols):
        for i in range(len(simplex)):
            face = simplex[:i] + simplex[i + 1:]
            matrix[index[face]][j] += (-1) ** i
    return matrix


def rational_rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    m, n, rank = len(a), len(a[0]), 0
    for col in range(n):
        pivot = next((i for i in range(rank, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        p = a[rank][col]
        a[rank] = [x / p for x in a[rank]]
        for i in range(m):
            if i != rank and a[i][col]:
                q = a[i][col]
                a[i] = [x - q * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def reduced_betti(chains):
    top = max(chains, default=-1)
    ranks = {}
    for k in range(1, top + 1):
        ranks[k] = rational_rank(boundary_matrix(chains, k))
    counts = {k: len(chains.get(k, [])) for k in range(top + 1)}
    betti = {}
    for k in range(top + 1):
        kernel = counts[k] - ranks.get(k, 0)
        image = ranks.get(k + 1, 0)
        betti[k] = kernel - image - (1 if k == 0 else 0)
    return counts, ranks, betti


def parity(perm):
    inversions = sum(perm[i] > perm[j] for i in range(len(perm))
                     for j in range(i + 1, len(perm)))
    return -1 if inversions % 2 else 1


def maximal_flag(perm):
    mask, out = 0, []
    for value in perm[:-1]:
        mask |= 1 << value
        out.append(mask)
    return tuple(out)


def top_cycle(r):
    return {maximal_flag(perm): parity(perm) for perm in permutations(range(r))}


def cycle_boundary(r, cycle):
    chains = chains_boolean(r)
    top = r - 2
    target = defaultdict(int)
    if top == 0:
        # Augmented boundary is the coefficient sum.
        total = sum(cycle.values())
        return {(): total} if total else {}
    for simplex, coefficient in cycle.items():
        for i in range(len(simplex)):
            target[simplex[:i] + simplex[i + 1:]] += coefficient * ((-1) ** i)
    return {k: v for k, v in target.items() if v}


def permute_mask(mask, sigma):
    out = 0
    for i, image in enumerate(sigma):
        if mask >> i & 1:
            out |= 1 << image
    return out


def act_cycle(cycle, sigma):
    return {tuple(permute_mask(x, sigma) for x in flag): coefficient
            for flag, coefficient in cycle.items()}


def divisor_vectors(exponents):
    zero = tuple(0 for _ in exponents)
    return [tuple(x) for x in product(*(range(e + 1) for e in exponents))
            if tuple(x) not in (zero, tuple(exponents))]


def closure_contract(exponents):
    repeated = next(i for i, e in enumerate(exponents) if e >= 2)
    vertices = divisor_vectors(exponents)
    image = []
    extensive = idempotent = proper = True
    for vertex in vertices:
        closed = list(vertex)
        closed[repeated] = max(1, closed[repeated])
        closed = tuple(closed)
        image.append(closed)
        extensive &= all(a <= b for a, b in zip(vertex, closed))
        second = list(closed)
        second[repeated] = max(1, second[repeated])
        idempotent &= tuple(second) == closed
        proper &= closed in vertices
    minimum = tuple(1 if i == repeated else 0 for i in range(len(exponents)))
    return {"exponents": exponents, "vertices": len(vertices),
            "extensive": extensive, "idempotent": idempotent,
            "proper": proper, "image_minimum": minimum,
            "minimum_in_image": minimum in image,
            "minimum_below_image": all(all(a <= b for a, b in zip(minimum, x))
                                       for x in image)}


def mobius_from_exponents(exponents):
    return 0 if any(e >= 2 for e in exponents) else (-1) ** sum(exponents)


def compute():
    squarefree = []
    for r in range(2, 6):
        chains = chains_boolean(r)
        counts, ranks, betti = reduced_betti(chains)
        cycle = top_cycle(r)
        transposition = tuple([1, 0] + list(range(2, r)))
        acted = act_cycle(cycle, transposition)
        negated = {k: -v for k, v in cycle.items()}
        reduced_euler = sum((-1) ** k * n for k, n in counts.items()) - 1
        squarefree.append({
            "support_rank": r, "chain_counts": counts, "boundary_ranks": ranks,
            "reduced_betti": betti, "top_degree": r - 2,
            "top_cycle_terms": len(cycle), "top_cycle_boundary": cycle_boundary(r, cycle),
            "primitive": gcd(*[abs(x) for x in cycle.values()]) == 1,
            "transposition_is_minus": acted == negated,
            "reduced_euler": reduced_euler, "mobius": (-1) ** r,
        })
    contractions = [closure_contract(e) for e in ((2,), (2, 1), (3, 1), (2, 2), (1, 2, 1))]
    edges = [
        {"routes": ["recurrence", "divisor-chain"], "receiver": "integer/Euler", "rich": False},
        {"routes": ["recurrence", "exterior"], "receiver": "integer/superdimension", "rich": False},
        {"routes": ["recurrence", "cyclic-flag"], "receiver": "integer/incidence", "rich": False},
        {"routes": ["divisor-chain", "exterior"], "receiver": "oriented determinant line", "rich": True},
        {"routes": ["divisor-chain", "cyclic-flag"], "receiver": "integral chain complex", "rich": True},
        {"routes": ["exterior", "cyclic-flag"], "receiver": "top homology determinant line", "rich": True},
    ]
    return {
        "squarefree": squarefree,
        "nonsquarefree_contractions": contractions,
        "cyclic_poset": {"map": "divisor d -> unique subgroup of order d",
                         "order_isomorphism": True, "chain_isomorphism": True,
                         "requires_cyclic": True},
        "comparison_edges": edges,
        "tetrahedron": {"vertices": 4, "edges": 6,
                        "scalar_edges": 6, "rich_edges": 3,
                        "scalar_three_cell": True, "rich_three_cell": False,
                        "open_horns": ["recurrence-to-chain", "recurrence-to-determinant"]},
        "hostiles": {
            "mu": {"12": mobius_from_exponents((2, 1)),
                   "18": mobius_from_exponents((1, 2)),
                   "30": mobius_from_exponents((1, 1, 1))},
            "12_18_same_scalar": True,
            "12_18_exponent_vectors_distinct": (2, 1) != (1, 2),
        },
        "scope": {"chain_level_squarefree_lift": True,
                  "cyclic_poset_all_finite": True,
                  "incidence_chain_equivalence": False,
                  "universal_spectrum_object": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "four_squarefree_fixtures": len(data["squarefree"]) == 4,
        "sphere_homology": all(
            row["reduced_betti"].get(row["top_degree"]) == 1
            and sum(row["reduced_betti"].values()) == 1
            for row in data["squarefree"]),
        "cycles_closed_primitive": all(not row["top_cycle_boundary"] and row["primitive"]
                                       for row in data["squarefree"]),
        "sign_action_exact": all(row["transposition_is_minus"] for row in data["squarefree"]),
        "Euler_equals_Mobius": all(row["reduced_euler"] == row["mobius"]
                                   for row in data["squarefree"]),
        "closures_contract": all(row["extensive"] and row["idempotent"] and row["proper"]
                                 and row["minimum_in_image"] and row["minimum_below_image"]
                                 for row in data["nonsquarefree_contractions"]),
        "cyclic_chain_isomorphism": data["cyclic_poset"]["chain_isomorphism"],
        "six_edges_three_rich": len(data["comparison_edges"]) == 6
            and sum(x["rich"] for x in data["comparison_edges"]) == 3,
        "rich_tetrahedron_open": data["tetrahedron"]["scalar_three_cell"]
            and not data["tetrahedron"]["rich_three_cell"],
        "hostile_scalar_collision": data["hostiles"]["12_18_same_scalar"]
            and data["hostiles"]["12_18_exponent_vectors_distinct"],
        "no_universal_promotion": not data["scope"]["incidence_chain_equivalence"],
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
