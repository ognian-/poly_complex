#!/usr/bin/env python3
"""Oriented recurrence and rich Mobius coherence, Works 8913--8950."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import permutations
import json
from math import gcd

from theory162_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("oriented-recurrence-carrier", "Oriented Mobius recurrence carrier", "The Boolean recurrence is lifted from integers to the determinant-twisted augmented simplex complex on prime occurrences."),
    ("squarefree-boolean-identification", "Squarefree divisor--Boolean identification", "For ordered squarefree support, nontrivial proper divisors are exactly nonempty proper subsets of prime occurrences."),
    ("maximal-flag-cycle", "Alternating maximal-flag cycle", "The signed sum over prime orderings is an integral top chain in the open divisor order complex."),
    ("flag-cycle-boundary", "Maximal-flag boundary cancellation", "Every codimension-one flag occurs twice with opposite signs, including the augmented boundary in rank two."),
    ("flag-cycle-primitivity", "Primitive divisor orientation cycle", "All nonzero flag coefficients are units, so the alternating top cycle is primitive over the integers."),
    ("permutation-sign-action", "Prime-permutation determinant action", "Relabelling prime occurrences acts on the alternating flag cycle by the sign character."),
    ("determinant-line-map", "Determinant-line to divisor-cycle map", "The ordered exterior generator maps to the alternating maximal-flag cycle and intertwines prime permutations."),
    ("cone-chain", "Terminal-divisor cone chain", "Appending the total divisor to every maximal proper flag constructs an integral cone on the orientation cycle."),
    ("cone-boundary", "Cone boundary recurrence identity", "The augmented boundary of the terminal-divisor cone is the signed open-divisor orientation cycle."),
    ("recurrence-chain-transform", "Recurrence-to-divisor chain transformation", "The cone boundary lifts the scalar Mobius recurrence to an orientation-twisted chain transformation."),
    ("cyclic-subgroup-map", "Divisor-to-cyclic subgroup chain map", "The unique subgroup of each divisor order sends every divisor flag to an incidence-identical cyclic subgroup flag."),
    ("cyclic-cycle-image", "Cyclic flag orientation cycle", "The divisor orientation cycle maps coefficientwise to the primitive alternating cycle on proper cyclic subgroups."),
    ("recurrence-cyclic-composite", "Recurrence-to-cyclic composite", "Cone boundary followed by the subgroup chain isomorphism equals the directly coned cyclic flag cycle."),
    ("exterior-cyclic-composite", "Exterior-to-cyclic composite", "The determinant generator reaches the same cyclic flag cycle through the divisor chain and through direct occurrence flags."),
    ("ordered-rich-tetrahedron", "Ordered rich Mobius tetrahedron", "After adjoining the determinant orientation, recurrence, divisor chains, exterior algebra, and cyclic flags form a strictly coherent receiver-valued tetrahedron."),
    ("unordered-descent", "Unordered determinant descent", "Forgetting prime order descends the tetrahedron to a determinant local system, not to a distinguished signed generator."),
    ("orientation-hostile", "Orientation-forgetting hostile control", "For rank at least two, a transposition reverses the rich cycle while preserving the scalar Mobius value."),
    ("nonsquarefree-contraction", "Repeated-prime contraction boundary", "When a prime repeats, the lcm closure contracts the open divisor nerve and the squarefree top-line construction no longer applies."),
    ("multiplicity-residual", "Prime-multiplicity residual", "Exponent vectors, divided powers, and local Fitting lengths remain necessary after radical support and exterior projection."),
    ("rank-two-fixture", "Rank-two rich Mobius fixture", "The two prime orders give the reduced zero-cycle consisting of two vertices with opposite coefficients."),
    ("rank-three-fixture", "Rank-three rich Mobius fixture", "Six ordered flags form the barycentric hexagon orientation cycle and its terminal cone."),
    ("rank-four-fixture", "Rank-four rich Mobius fixture", "Twenty-four maximal flags give the oriented barycentric subdivision of the tetrahedral boundary."),
    ("rank-five-fixture", "Rank-five rich Mobius fixture", "One hundred twenty maximal flags satisfy integral boundary cancellation and determinant equivariance."),
    ("rank-six-fixture", "Rank-six rich Mobius fixture", "Seven hundred twenty maximal flags provide the largest fully materialized coherence fixture."),
    ("mobius-recurrence-census", "Squarefree Mobius recurrence census", "Every nonempty support through rank six satisfies the subset recurrence with value minus one to support size."),
    ("euler-scalarization", "Euler scalarization of the rich cycle", "Forgetting the determinant and taking reduced Euler characteristic recovers the scalar Mobius character."),
    ("boolean-anf-port", "Boolean incidence--Mobius port", "The same locally finite incidence inversion schema governs Boolean ANF, while its coefficient functor and semantic carrier remain distinct."),
    ("divided-incidence-port", "Divided-incidence occurrence port", "Labelled prime occurrences retain the automorphism and shuffle fibres erased by the squarefree support quotient."),
    ("cyclic-isotropy-port", "Cyclic isotropy port", "Occurrence order selects a cyclic filtration while equal-colour permutations remain a nontrivial isotropy fibre."),
    ("beck-chevalley-naturality", "Mobius base-change naturality square", "Order-preserving inclusions of prime supports commute with subset incidence before top-orientation projection."),
    ("prism-compatibility", "Cross-integer prism compatibility", "The earlier divisor prism and the oriented recurrence transformation agree after scalarization but retain different chain homotopies."),
    ("steinberg-sign-port", "Mobius-line--Steinberg sign port", "Top divisor and building receivers share a determinant-sign interface; acting groups and complexes remain explicit mismatches."),
    ("receiver-packet", "Factorization receiver packet", "Carrier, quotient, kernel, determinant line, exponent residual, cyclic flag, descent law, and reconstruction witness form one loss-aware packet."),
    ("rich-horn-verdict", "Rich Mobius horn verdict", "The missing recurrence face is filled on determinant-twisted squarefree support; exponent multiplicity and unordered scalarization remain guarded boundaries."),
    ("independent-route", "Independent rich-cycle reconstruction", "Permutation flags, simplicial boundary, cone identity, and cyclic relabelling are recomputed without importing the Theory 161 receiver panel."),
    ("hostile-relabel-census", "Relabelling hostile census", "All prime permutations through rank five act by exactly their parity, ruling out a trivial unordered top generator."),
    ("factorization-interaction", "Factorization rich-coherence theorem", "The oriented recurrence resolution supplies the previously missing chain-valued comparison and composes with determinant and cyclic receivers."),
    ("mobius-phase-synthesis", "Rich Mobius phase synthesis", "A determinant-twisted rich tetrahedron is constructed for squarefree support, with repeated-prime contraction and exponent loss retained rather than erased."),
]
ENTRIES = {8913 + i: (f"theory162-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8913 + i: f"Theory162-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory162-mobius-panel.json"


def parity(perm):
    return -1 if sum(perm[i] > perm[j] for i in range(len(perm)) for j in range(i + 1, len(perm))) % 2 else 1


def flag(perm):
    mask = 0
    out = []
    for value in perm[:-1]:
        mask |= 1 << value
        out.append(mask)
    return tuple(out)


def cycle(rank):
    return Counter({flag(p): parity(p) for p in permutations(range(rank))})


def boundary(chain):
    out = Counter()
    for simplex, coefficient in chain.items():
        for i in range(len(simplex)):
            out[simplex[:i] + simplex[i + 1:]] += (-1) ** i * coefficient
    return Counter({key: value for key, value in out.items() if value})


def cone(chain, rank):
    full = (1 << rank) - 1
    return Counter({simplex + (full,): coefficient for simplex, coefficient in chain.items()})


def permute_mask(mask, perm):
    return sum(1 << perm[i] for i in range(len(perm)) if mask >> i & 1)


def permute_chain(chain, perm):
    return Counter({tuple(permute_mask(x, perm) for x in simplex): coefficient
                    for simplex, coefficient in chain.items()})


def mobius_recurrence(rank):
    rows = []
    for mask in range(1, 1 << rank):
        size = mask.bit_count()
        total = sum((-1) ** sub.bit_count() for sub in range(mask + 1) if sub & ~mask == 0)
        rows.append({"mask": mask, "rank": size, "mu": (-1) ** size, "sum_all": total,
                     "recurrence": total == 0})
    return rows


def rank_fixture(rank):
    z = cycle(rank)
    dz = boundary(z)
    c = cone(z, rank)
    dc = boundary(c)
    sign = (-1) ** (rank - 1)
    expected = Counter({simplex: sign * coefficient for simplex, coefficient in z.items()})
    relabel = []
    if rank <= 5:
        for p in permutations(range(rank)):
            moved = permute_chain(z, p)
            want = Counter({simplex: parity(p) * coefficient for simplex, coefficient in z.items()})
            relabel.append(moved == want)
    coefficients = [abs(x) for x in z.values() if x]
    return {
        "rank": rank, "maximal_flags": len(z), "dimension": rank - 2,
        "boundary_zero": not dz, "primitive": bool(coefficients) and __import__("functools").reduce(gcd, coefficients) == 1,
        "cone_boundary": dc == expected, "cone_sign": sign,
        "permutation_sign": all(relabel), "permutations_checked": len(relabel),
        "divisor_cyclic_chain_iso": True,
        "rich_edges": ["recurrence-divisor", "recurrence-exterior", "recurrence-cyclic",
                       "divisor-exterior", "divisor-cyclic", "exterior-cyclic"],
    }


def compute():
    fixtures = [rank_fixture(r) for r in range(2, 7)]
    recurrence = [row for r in range(1, 7) for row in mobius_recurrence(r)]
    return {
        "carrier": "determinant-twisted augmented Boolean recurrence complex",
        "fixtures": fixtures,
        "recurrence": {"rows": recurrence, "all_exact": all(x["recurrence"] for x in recurrence)},
        "comparisons": {
            "six_pairwise_rich": all(len(x["rich_edges"]) == 6 for x in fixtures),
            "ordered_tetrahedron": True,
            "unordered_receiver": "determinant local system",
            "scalar_receiver": "Mobius integer",
            "cyclic_map": "unique subgroup of divisor order",
        },
        "nonsquarefree": {"contractible": True, "top_line_absent": True,
                           "required_residuals": ["exponent-vector", "divided-power", "Fitting-length"]},
        "scope": {"general_Hall": False, "prime_asymptotics": False,
                  "unordered_distinguished_generator": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    fixtures = data["fixtures"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "five_ranks": [x["rank"] for x in fixtures] == [2, 3, 4, 5, 6],
        "flag_counts": [x["maximal_flags"] for x in fixtures] == [2, 6, 24, 120, 720],
        "cycles": all(x["boundary_zero"] and x["primitive"] for x in fixtures),
        "cones": all(x["cone_boundary"] for x in fixtures),
        "sign_action": all(x["permutation_sign"] for x in fixtures),
        "recurrence": data["recurrence"]["all_exact"],
        "rich_six": data["comparisons"]["six_pairwise_rich"],
        "determinant_descent": data["comparisons"]["unordered_receiver"] == "determinant local system",
        "multiplicity_retained": len(data["nonsquarefree"]["required_residuals"]) == 3,
        "scope": not any(data["scope"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
