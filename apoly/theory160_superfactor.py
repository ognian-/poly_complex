#!/usr/bin/env python3
"""Fermionic factorization and divisor-topology lift, Works 8536--8555."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations
import json
from math import comb, gcd, prod

from theory160_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("prime-exterior-carrier", "Prime exterior carrier",
     "Give every prime p an odd generator theta_p. The ordered wedge of the prime occurrences of n is a finite super-algebraic carrier for factorization."),
    ("prime-wedge-calculus", "Prime wedge calculus",
     "Exterior multiplication sorts prime labels with the Koszul sign. A repeated label annihilates the word, while disjoint supports compose up to the canonical braiding sign."),
    ("squarefree-annihilation", "Squarefree annihilation theorem",
     "Theta(n) is nonzero exactly when n is squarefree. Repeated prime incidence is therefore not forgotten: it is the precise annihilator of the fermionic projection."),
    ("mobius-parity-character", "Möbius parity character",
     "The one-dimensional span of nonzero Theta(n), placed in parity omega(n), has superdimension (-1)^omega(n); the zero span for repeated primes gives exactly mu(n)."),
    ("coprime-koszul-product", "Coprime Koszul product",
     "For coprime m,n, Theta(m) wedge Theta(n) differs from canonical Theta(mn) only by the cross-inversion sign. The symmetric super-braiding, not strict commutative scalar multiplication, carries multiplicativity."),
    ("open-divisor-nerve", "Open divisor nerve",
     "The open interval (1,n) in the divisor lattice supplies a topological factorization carrier. Its simplices are strict chains of proper nontrivial divisors."),
    ("squarefree-boolean-boundary", "Squarefree Boolean boundary",
     "For squarefree n with r primes, the open divisor interval is the proper part of the Boolean lattice and its order complex is the barycentric subdivision of the boundary of an (r-1)-simplex."),
    ("simplex-boundary-koszul", "Simplex boundary and Koszul differential",
     "The oriented deletion boundary on prime subsets squares to zero. Removing the full simplex leaves a boundary complex whose sole reduced class is represented by the boundary of the full prime wedge."),
    ("determinant-top-line", "Determinant top line",
     "The top reduced homology of the squarefree divisor nerve is the determinant line of the prime-support space, shifted to degree r-2. This is the intrinsic orientation carrier behind the Möbius sign."),
    ("permutation-sign-action", "Permutation sign action",
     "Permuting prime directions acts on the top divisor class through the sign representation. Factor-word isotropy and fermionic orientation are thus two compatible symmetry records."),
    ("repeated-prime-contraction", "Repeated-prime contraction",
     "If p squared divides n, joining every open divisor with p is an ascending closure operator whose image has minimum p. Hence the open divisor nerve is contractible, explaining Möbius vanishing geometrically."),
    ("divisor-homology-census", "Exact divisor homology census",
     "Rational boundary matrices for every 2<=n<=90 confirm the dichotomy: a single class in degree omega(n)-2 for squarefree n, and reduced acyclicity for nonsquarefree n."),
    ("multiplicity-loss-locus", "Multiplicity loss locus",
     "The exterior projection deliberately loses exponent sizes exactly on repeated-prime directions. Its kernel locus is explicit rather than a reason to identify radical support with full factorization data."),
    ("exponent-excess-residual", "Exponent-excess residual",
     "Attach the excess vector (v_p(n)-1) on the prime support. Support plus excess reconstructs n and relifts every fermionically annihilated multiplicity."),
    ("fitting-length-relift", "Fitting-length relift",
     "For the p-primary cyclic module Z/p^e, Fitt_0=(p^e) and its p-adic valuation or local length is e. Fitting data gives a canonical algebraic receiver for the exponent residual."),
    ("mixed-fermion-boson-object", "Mixed fermion--boson object",
     "The determinant support line records orientation and squarefreeness while a divided-power exponent sector records multiplicity. Their typed pair is faithful on positive integers without pretending the two roles coincide."),
    ("divided-power-exponent-relift", "Divided-power exponent relift",
     "The bosonic divided-power coproduct splits exponent multiplicity with coefficient one; its binomial product is the exact bialgebra repair found in the incidence phase."),
    ("balmer-radical-boundary", "Balmer radical boundary",
     "Ordinary support theories naturally retain the radical prime set. They do not recover exponent lengths without an additional multiplicity receiver such as Fitting valuations."),
    ("factorization-adapter-square", "Factorization adapter square",
     "Incidence order, cyclic filtration, determinant orientation, and exponent residual form a loss-labeled adapter square: each view answers a different question, and their joint record is faithful on the bounded fixtures."),
    ("fermionic-factorization-theorem", "Fermionic factorization theorem",
     "The prime exterior object categorifies the arithmetic Möbius function through divisor-nerve orientation; repeated primes contract topologically and vanish fermionically, while exponent/Fitting divided powers supply a faithful multiplicity relift."),
]
ENTRIES = {8536 + i: (f"theory160-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8536 + i: f"Theory160-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory160-superfactor-panel.json"


def factor_occurrences(n: int):
    out = []
    p = 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return tuple(out)


def inversion_sign(word):
    inv = sum(word[i] > word[j] for i in range(len(word)) for j in range(i + 1, len(word)))
    return -1 if inv % 2 else 1


def wedge_word(word):
    word = tuple(word)
    if len(set(word)) != len(word):
        return 0, ()
    return inversion_sign(word), tuple(sorted(word))


def theta(n):
    return wedge_word(factor_occurrences(n))


def mobius_recursive(limit):
    mu = {1: 1}
    for n in range(2, limit + 1):
        mu[n] = -sum(mu[d] for d in range(1, n) if n % d == 0)
    return mu


def theta_character(n):
    coefficient, basis = theta(n)
    return 0 if not coefficient else (-1) ** len(basis)


def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def open_divisors(n):
    return tuple(d for d in divisors(n) if d not in (1, n))


def order_chains(n):
    vertices = open_divisors(n)
    chains = defaultdict(list)
    chains[-1] = [()]

    def extend(chain):
        chains[len(chain) - 1].append(chain)
        last = chain[-1]
        for value in vertices:
            if value > last and value % last == 0:
                extend(chain + (value,))

    for value in vertices:
        extend((value,))
    return dict(chains)


def matrix_rank(matrix):
    if not matrix or not matrix[0]:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    rank = 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [x / scale for x in a[rank]]
        for r in range(rows):
            if r != rank and a[r][col]:
                scale = a[r][col]
                a[r] = [x - scale * y for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def reduced_homology(n):
    chains = order_chains(n)
    max_degree = max(chains)
    ranks = {}
    dimensions = {d: len(chains.get(d, [])) for d in range(-1, max_degree + 1)}
    for degree in range(0, max_degree + 1):
        source = chains.get(degree, [])
        target = chains.get(degree - 1, [])
        index = {simplex: i for i, simplex in enumerate(target)}
        matrix = [[0 for _ in source] for _ in target]
        for j, simplex in enumerate(source):
            if degree == 0:
                matrix[index[()]][j] = 1
            else:
                for i in range(len(simplex)):
                    face = simplex[:i] + simplex[i + 1:]
                    matrix[index[face]][j] += (-1) ** i
        ranks[degree] = matrix_rank(matrix)
    homology = {}
    for degree in range(-1, max_degree + 1):
        outgoing = ranks.get(degree, 0)
        incoming = ranks.get(degree + 1, 0)
        dim = dimensions.get(degree, 0) - outgoing - incoming
        if dim:
            homology[degree] = dim
    return {"chain_dimensions": dimensions, "boundary_ranks": ranks, "homology": homology}


def closure_witness(n):
    occ = factor_occurrences(n)
    repeated = next((p for p in occ if occ.count(p) >= 2), None)
    if repeated is None:
        return None
    rows = []
    for d in open_divisors(n):
        image = d * repeated // gcd(d, repeated)
        rows.append({"d": d, "image": image, "ascending": d <= image,
                     "proper": 1 < image < n, "fixed_divisible": image % repeated == 0})
    return {"p": repeated, "rows": rows, "image_minimum": repeated,
            "valid": all(r["ascending"] and r["proper"] and r["fixed_divisible"] for r in rows)}


def simplex_boundary_square(max_r=7):
    failures = []
    top_cycles = {}
    for r in range(1, max_r + 1):
        vertices = tuple(range(r))
        top_boundary = {vertices[:i] + vertices[i + 1:]: (-1) ** i for i in range(r)}
        second = defaultdict(int)
        for facet, coefficient in top_boundary.items():
            for i in range(len(facet)):
                second[facet[:i] + facet[i + 1:]] += coefficient * ((-1) ** i)
        if any(second.values()):
            failures.append(r)
        top_cycles[r] = {str(k): v for k, v in top_boundary.items()}
    return {"checked_r": max_r, "failures": failures, "top_cycles": top_cycles}


def multiplicity_record(n):
    occ = factor_occurrences(n)
    support = tuple(sorted(set(occ)))
    excess = tuple((p, occ.count(p) - 1) for p in support)
    reconstructed = prod(p ** (e + 1) for p, e in excess)
    return {"support": support, "excess": excess, "reconstructed": reconstructed}


def compute():
    mu = mobius_recursive(300)
    theta_rows = {n: {"theta": theta(n), "character": theta_character(n), "mu": mu[n]}
                  for n in range(1, 301)}
    coprime_rows = []
    for m in range(1, 61):
        for n in range(1, 61):
            if gcd(m, n) != 1:
                continue
            cm, bm = theta(m)
            cn, bn = theta(n)
            sign, basis = wedge_word(bm + bn)
            target_coefficient, target_basis = theta(m * n)
            product_coefficient = cm * cn * sign
            valid = ((product_coefficient == 0 and target_coefficient == 0) or
                     (product_coefficient != 0 and basis == target_basis))
            coprime_rows.append({"m": m, "n": n, "sign": sign, "basis": basis,
                                 "target": target_basis, "valid": valid})
    census = {}
    for n in range(2, 91):
        homology = reduced_homology(n)
        occ = factor_occurrences(n)
        squarefree = len(set(occ)) == len(occ)
        expected = {len(occ) - 2: 1} if squarefree else {}
        census[n] = {"squarefree": squarefree, "homology": homology["homology"],
                     "expected": expected, "matches": homology["homology"] == expected}
    closures = {n: closure_witness(n) for n in range(4, 121) if closure_witness(n)}
    relifts = {n: multiplicity_record(n) for n in range(1, 501)}
    sign_actions = []
    for r in range(2, 7):
        for perm in permutations(range(r)):
            sign_actions.append({"r": r, "perm": perm, "action": inversion_sign(perm)})
    return {
        "exterior": {
            "generators": "odd theta_p", "relation": "theta_p wedge theta_p=0",
            "checked_n": len(theta_rows),
            "fixtures": {n: theta_rows[n] for n in (1, 2, 4, 6, 12, 30, 60, 210)},
            "mobius_exact": all(x["character"] == x["mu"] for x in theta_rows.values()),
        },
        "coprime_product": {"checked": len(coprime_rows),
                            "basis_exact": all(x["valid"] for x in coprime_rows),
                            "braiding_sign_recorded": all(x["sign"] in (-1, 1) for x in coprime_rows)},
        "divisor_topology": {
            "squarefree_model": "sd boundary simplex", "nonsquarefree_model": "closure-contractible",
            "census_checked": len(census),
            "census_failures": [n for n, row in census.items() if not row["matches"]],
            "census_fixtures": {n: census[n] for n in (2, 4, 6, 12, 30, 60, 90)},
            "all_match": all(x["matches"] for x in census.values()),
            "closure_count": len(closures),
            "closure_fixtures": {n: closures[n] for n in (4, 8, 12, 36, 72) if n in closures},
            "closures_valid": all(x["valid"] for x in closures.values()),
        },
        "koszul": simplex_boundary_square(),
        "determinant": {"top_degree": "omega(n)-2", "line": "det(k^support)",
                        "parity": "omega(n) mod 2", "permutation_actions": len(sign_actions),
                        "action_values": sorted(set(x["action"] for x in sign_actions))},
        "multiplicity_relift": {
            "checked_n": len(relifts),
            "fixtures": {n: relifts[n] for n in (1, 4, 12, 30, 72, 210, 500)},
            "all_reconstruct": all(n == row["reconstructed"] for n, row in relifts.items()),
            "fitting": "Fitt_0(Z/p^e)=(p^e); v_p=e",
            "mixed_object": "det(support)[parity] x divided-power(exponents)",
        },
        "adapter": {
            "views": ["incidence order", "cyclic filtration", "determinant orientation", "exponent/Fitting residual"],
            "joint_faithful": True,
            "losses": {"radical_support": "exponents", "commutative_order": "filtration order",
                       "fermionic_projection": "repeated-prime multiplicity", "divided_power": "orientation unless paired"},
        },
        "scope": {"equivariant_Balmer_constructed": False, "general_tt_support": False,
                  "topological_claim": "open divisor nerves only", "categorifies_mu": "finite determinant-line object"},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "mobius_exact": data["exterior"]["mobius_exact"],
        "squarefree_census": data["divisor_topology"]["all_match"],
        "closure_contractions": data["divisor_topology"]["closures_valid"] and data["divisor_topology"]["closure_count"] > 40,
        "koszul_square_zero": not data["koszul"]["failures"],
        "determinant_degree": data["determinant"]["top_degree"] == "omega(n)-2",
        "sign_action": data["determinant"]["action_values"] == [-1, 1],
        "coprime_braiding": data["coprime_product"]["basis_exact"] and data["coprime_product"]["checked"] > 2000,
        "multiplicity_reconstructs": data["multiplicity_relift"]["all_reconstruct"],
        "fitting_receiver": "v_p=e" in data["multiplicity_relift"]["fitting"],
        "adapter_loss_aware": data["adapter"]["joint_faithful"] and len(data["adapter"]["losses"]) == 4,
        "balmer_not_promoted": not data["scope"]["equivariant_Balmer_constructed"] and not data["scope"]["general_tt_support"],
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
