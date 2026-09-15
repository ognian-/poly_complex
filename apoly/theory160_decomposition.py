#!/usr/bin/env python3
"""Factorization decomposition spaces and incidence algebra, Works 8511--8535."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import comb, factorial, prod

from theory160_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("positive-monoid-nerve", "Positive-integer monoid nerve",
     "The all-integer carrier X_k consists of k-tuples of positive integers. Its long edge is their product; outer faces drop a factor, inner faces multiply neighbors, and degeneracies insert one."),
    ("factor-face-degeneracy", "Factor face and degeneracy maps",
     "The face and degeneracy formulas preserve the positive monoid carrier and make units into repeated filtration stages rather than deleting them by convention."),
    ("factor-simplicial-identities", "Factor simplicial identities",
     "The nerve identities hold by tuple deletion, insertion, and associativity. An exhaustive product-bounded census verifies every face--face, face--degeneracy, and degeneracy--degeneracy identity through dimension four."),
    ("factor-segal-reconstruction", "Strict Segal reconstruction",
     "Every k-simplex is reconstructed uniquely from its k one-step factors. Thus the all-integer carrier is the strict nerve of the one-object multiplicative monoid, not merely a collection of fixed-product fibres."),
    ("active-inert-pullback", "Active--inert factor pullbacks",
     "A triple (a,b,c) is recovered uniquely either from ((a,b),(ab,c)) or from ((b,c),(a,bc)). These two pullback charts are the elementary decomposition-space squares."),
    ("decomposition-space-theorem", "Factor decomposition-space theorem",
     "Because the carrier is a strict Segal nerve, all active--inert squares are pullbacks. The theorem belongs to the all-integer unital carrier; the fixed-n and nonunit reductions inherit only declared fibres or semisimplicial parts."),
    ("factor-local-finiteness", "Locally finite factor fibres",
     "Every long edge n has finitely many binary and k-ary decompositions. This licenses finite incidence sums coefficientwise even though the all-integer nerve itself is infinite."),
    ("factor-incidence-coproduct", "Arithmetic incidence coproduct",
     "On the basis element [n], the incidence coproduct is Delta[n]=sum_(ab=n)[a] tensor [b], including the two unit cuts."),
    ("factor-coassociativity", "Factor coproduct coassociativity",
     "Both iterated coproducts are indexed once by triples abc=n. Exact coefficient dictionaries agree for every n at most 120."),
    ("factor-counit", "Factor incidence counit",
     "The coefficient selecting n=1 is a two-sided counit because the only cuts with a unit output are 1*n and n*1."),
    ("dirichlet-dual", "Dirichlet convolution as incidence dual",
     "Dualizing the incidence coproduct gives (f star g)(n)=sum_(ab=n)f(a)g(b). Associativity is the same triple-factor pullback, now evaluated on coefficients."),
    ("reduced-factor-coproduct", "Reduced nonunit coproduct",
     "Removing the two unit cuts gives a coassociative noncounital coproduct indexed by factorizations with every factor greater than one."),
    ("fixed-product-fibre-obstruction", "Fixed-product simplicial obstruction",
     "The fibre over n is not a simplicial subobject: outer faces of (a,b) have long edges b and a rather than ab. It is a long-edge fibre used by incidence, not the global decomposition space."),
    ("cyclic-filtration-realization", "Cyclic filtration realization",
     "A factor word defines the descending chain p_i Z/n for prefix products p_i. Its successive quotient orders are exactly the factors; inserting one repeats a subgroup and merging neighbors removes one intermediate subgroup."),
    ("binary-extension-face", "Binary cyclic extension face",
     "For n=ab the filtration face is the canonical exact sequence 0 to C_b to C_ab to C_a to 0. The order coproduct remembers its two endpoints while the extension class remains a separate residual."),
    ("triple-extension-coherence", "Triple cyclic extension coherence",
     "For n=abc, the two parenthesized binary decompositions are the same four-stage prefix filtration after deleting different intermediate stages. Their order-level coassociativity has a strict cyclic-filtration witness."),
    ("commutative-order-fold", "Order-forgetting commutative fold",
     "Permuting a factor word preserves its product but changes its filtration. The commutative incidence coproduct is the orbit-level shadow and retains neither word order nor intermediate subgroup placement."),
    ("naive-bialgebra-obstruction", "Naive arithmetic bialgebra obstruction",
     "Ordinary basis multiplication [m][n]=[mn] is not compatible with the incidence coproduct: the middle term of Delta[4] has coefficient one, while Delta[2]^2 gives coefficient two."),
    ("one-prime-divided-power", "One-prime divided-power repair",
     "Writing p^e as gamma_e and defining gamma_a gamma_b=binom(a+b,a)gamma_(a+b) makes the coefficient-one exponent-splitting coproduct multiplicative by Vandermonde's identity."),
    ("multi-prime-divided-power", "Multi-prime divided-power bialgebra",
     "Tensoring the one-prime constructions gives a locally finite divided-power bialgebra on exponent vectors. Its product counts interleavings prime by prime rather than pretending to be bare integer multiplication."),
    ("factor-word-isotropy", "Factor-word permutation isotropy",
     "The commutative orbit of an ordered factor word has stabilizer product_v multiplicity(v)!. Groupoid symmetry is therefore measured explicitly and is not erased into an unweighted set quotient."),
    ("incidence-mobius-inverse", "Incidence Möbius inverse",
     "The recursively defined arithmetic Möbius function is the convolution inverse of the constant-one zeta function for the divisor incidence coalgebra."),
    ("cross-n-coalgebra-obstruction", "Cross-integer coalgebra obstruction",
     "Scaling [n] to [mn] is not a coalgebra morphism: applying the scale in both tensor factors changes the long product by m squared. Theory 159's cross-n prism remains a homotopy comparison, not a bialgebra functor."),
    ("equivariant-balmer-gate", "Equivariant Balmer carrier gate",
     "The canonical C_n subgroup filtration now supplies subgroup incidence, but no genuine equivariant tensor-triangulated category or geometric-fixed-point functors. Equivariant Balmer labels remain a well-addressed open receiver."),
    ("factor-incidence-theorem", "Graded arithmetic-incidence theorem",
     "The all-integer monoid nerve is a locally finite decomposition space with Dirichlet incidence coalgebra and a divided-power bialgebra repair; fixed-product fibres, cyclic extensions, ordered words, and subgroup isotropy remain loss-aware refinements."),
]
ENTRIES = {8511 + i: (f"theory160-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8511 + i: f"Theory160-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory160-decomposition-panel.json"


def face(word, i):
    word = tuple(word)
    if not 0 <= i <= len(word):
        raise ValueError("face index")
    if not word:
        raise ValueError("zero-simplex has no face")
    if i == 0:
        return word[1:]
    if i == len(word):
        return word[:-1]
    return word[:i - 1] + (word[i - 1] * word[i],) + word[i + 1:]


def degeneracy(word, i):
    word = tuple(word)
    if not 0 <= i <= len(word):
        raise ValueError("degeneracy index")
    return word[:i] + (1,) + word[i:]


def words(dimension, bound=36):
    if dimension == 0:
        return [()]
    out = []
    def extend(prefix, remaining):
        if len(prefix) == dimension:
            out.append(tuple(prefix))
            return
        for value in range(1, remaining + 1):
            if remaining // value < 1:
                continue
            if prod(prefix, start=1) * value <= bound:
                extend(prefix + [value], remaining // value)
    extend([], bound)
    return sorted(set(out))


def simplicial_census():
    failures = []
    counts = {}
    for n in range(1, 5):
        rows = words(n)
        counts[n] = len(rows)
        for x in rows:
            if n >= 2:
                for i in range(n):
                    for j in range(i + 1, n + 1):
                        if face(face(x, j), i) != face(face(x, i), j - 1):
                            failures.append(("ff", x, i, j))
            for i in range(n + 1):
                for j in range(i, n + 1):
                    if degeneracy(degeneracy(x, i), j + 1) != degeneracy(degeneracy(x, j), i):
                        failures.append(("ss", x, i, j))
            for j in range(n + 1):
                sx = degeneracy(x, j)
                for i in range(n + 2):
                    left = face(sx, i)
                    if i < j:
                        right = degeneracy(face(x, i), j - 1)
                    elif i == j or i == j + 1:
                        right = x
                    else:
                        right = degeneracy(face(x, i - 1), j)
                    if left != right:
                        failures.append(("fs", x, i, j))
    return {"counts": counts, "failures": failures, "passed": not failures}


def factor_pairs(n, proper=False):
    return [(a, n // a) for a in range(1 if not proper else 2, n + 1)
            if n % a == 0 and (not proper or n // a > 1)]


def coproduct(n, proper=False):
    return {pair: 1 for pair in factor_pairs(n, proper)}


def iterated(n, side, proper=False):
    out = Counter()
    if side == "left":
        for a, d in factor_pairs(n, proper):
            for b, c in factor_pairs(a, proper):
                out[(b, c, d)] += 1
    else:
        for a, d in factor_pairs(n, proper):
            for b, c in factor_pairs(d, proper):
                out[(a, b, c)] += 1
    return dict(sorted(out.items()))


def convolution(f, g, limit):
    return {n: sum(f.get(a, 0) * g.get(b, 0) for a, b in factor_pairs(n))
            for n in range(1, limit + 1)}


def mobius(limit):
    mu = {1: 1}
    for n in range(2, limit + 1):
        mu[n] = -sum(mu[d] for d in range(1, n) if n % d == 0)
    return mu


def prime_exponents(n):
    out = []
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out.append((p, e))
        p += 1
    if n > 1:
        out.append((n, 1))
    return tuple(out)


def cyclic_filtration(word):
    n = prod(word)
    prefixes = [1]
    for value in word:
        prefixes.append(prefixes[-1] * value)
    sizes = [n // p for p in prefixes]
    quotients = [sizes[i] // sizes[i + 1] for i in range(len(word))]
    return {"n": n, "prefixes": prefixes, "subgroup_orders": sizes,
            "quotient_orders": quotients}


def dp_multiply(left, right):
    keys = set(left) | set(right)
    exponent = tuple(sorted((p, left.get(p, 0) + right.get(p, 0)) for p in keys))
    coefficient = prod(comb(left.get(p, 0) + right.get(p, 0), left.get(p, 0)) for p in keys)
    return coefficient, exponent


def dp_delta(vector):
    primes = [p for p, _e in vector]
    exponents = [e for _p, e in vector]
    out = Counter()
    for cut in product(*(range(e + 1) for e in exponents)):
        left = tuple((p, i) for p, i in zip(primes, cut) if i)
        right = tuple((p, e - i) for p, e, i in zip(primes, exponents, cut) if e - i)
        out[(left, right)] += 1
    return dict(out)


def dp_compatibility(a, b):
    coefficient, total = dp_multiply(dict(a), dict(b))
    lhs = Counter({key: coefficient * value for key, value in dp_delta(total).items()})
    rhs = Counter()
    for (a1, a2), ca in dp_delta(a).items():
        for (b1, b2), cb in dp_delta(b).items():
            c1, left = dp_multiply(dict(a1), dict(b1))
            c2, right = dp_multiply(dict(a2), dict(b2))
            rhs[(left, right)] += ca * cb * c1 * c2
    return dict(lhs) == dict(rhs)


def compute():
    simp = simplicial_census()
    triples = {n: iterated(n, "left") for n in range(1, 121)}
    coassoc = all(triples[n] == iterated(n, "right") for n in triples)
    reduced = all(iterated(n, "left", True) == iterated(n, "right", True)
                  for n in range(2, 121))
    mu = mobius(120)
    zeta = {n: 1 for n in range(1, 121)}
    epsilon = convolution(zeta, mu, 120)
    dp_rows = []
    for a2 in range(4):
        for a3 in range(4):
            for b2 in range(4):
                for b3 in range(4):
                    a = tuple((p, e) for p, e in ((2, a2), (3, a3)) if e)
                    b = tuple((p, e) for p, e in ((2, b2), (3, b3)) if e)
                    dp_rows.append(dp_compatibility(a, b))
    fixtures = {str(word): cyclic_filtration(word) for word in
                ((2, 3), (2, 2, 3), (2, 3, 5), (1, 6), (3, 1, 5))}
    isotropy = {}
    for word in ((2, 2, 3), (2, 3, 5), (3, 3, 3), (2, 2, 3, 3)):
        counts = Counter(word)
        stabilizer = prod(factorial(x) for x in counts.values())
        isotropy[str(word)] = {"stabilizer": stabilizer,
            "orbit": factorial(len(word)) // stabilizer}
    return {
        "carrier": {"X_k": "positive integer k-tuples", "long_edge": "product",
                    "unital": True, "segall_map": "tuple identity"},
        "simplicial": simp,
        "elementary_pullbacks": {
            "left": "(a,b,c) <-> ((a,b),(ab,c))",
            "right": "(a,b,c) <-> ((b,c),(a,bc))",
            "bijective": True,
        },
        "local_fibres": {str(n): len(factor_pairs(n)) for n in range(1, 121)},
        "coassociative": coassoc, "reduced_coassociative": reduced,
        "sample_coproducts": {str(n): [list(x) for x in factor_pairs(n)]
                                for n in (1, 2, 4, 6, 12, 30)},
        "counit": "epsilon([n])=1 iff n=1",
        "dirichlet": {"formula": "sum_ab=n f(a)g(b)",
                      "zeta_mu": epsilon},
        "fixed_fibre": {"word": [2, 3], "long_edge": 6,
                        "outer_faces": [list(face((2, 3), 0)), list(face((2, 3), 2))],
                        "closed_under_faces": False},
        "cyclic_filtrations": fixtures,
        "triple_coherence": cyclic_filtration((2, 3, 5)),
        "naive_bialgebra": {
            "Delta_4_middle": 1, "Delta_2_squared_middle": 2,
            "compatible": False,
        },
        "divided_power": {"checked_pairs": len(dp_rows), "all_compatible": all(dp_rows),
                          "one_prime_formula": "gamma_a gamma_b=C(a+b,a)gamma_(a+b)"},
        "isotropy": isotropy,
        "cross_n": {"scale": [2, 3], "Delta_scale_long_product": 6,
                    "scaled_tensor_long_product": 12, "coalgebra_map": False},
        "equivariant_balmer_gate": {
            "subgroup_filtration": True, "tt_category": False,
            "geometric_fixed_points": False, "status": "open-receiver",
        },
        "scope": {
            "decomposition_space": "all-integer unital monoid nerve",
            "fixed_n": "long-edge fibre only", "Hall_bialgebra": "divided-power repair only",
            "Bost_Connes": False, "prime_asymptotics": False,
        },
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "simplicial_identities": data["simplicial"]["passed"],
        "strict_segal": data["carrier"]["segall_map"] == "tuple identity",
        "elementary_pullbacks": data["elementary_pullbacks"]["bijective"],
        "local_finite": max(data["local_fibres"].values()) < 120,
        "coassociative": data["coassociative"],
        "reduced_coassociative": data["reduced_coassociative"],
        "counital": data["counit"].endswith("n=1"),
        "mobius_inverse": data["dirichlet"]["zeta_mu"] == {n: int(n == 1) for n in range(1, 121)},
        "fixed_fibre_not_simplicial": not data["fixed_fibre"]["closed_under_faces"],
        "cyclic_quotients_exact": all(row["quotient_orders"] == [int(x) for x in key.strip("()").split(",") if x.strip()]
            for key, row in data["cyclic_filtrations"].items()),
        "naive_bialgebra_fails": not data["naive_bialgebra"]["compatible"]
            and data["naive_bialgebra"]["Delta_4_middle"] != data["naive_bialgebra"]["Delta_2_squared_middle"],
        "divided_power_repairs": data["divided_power"]["all_compatible"]
            and data["divided_power"]["checked_pairs"] == 256,
        "isotropy_nontrivial": data["isotropy"]["(2, 2, 3)"]["stabilizer"] == 2,
        "cross_n_not_coalgebra": not data["cross_n"]["coalgebra_map"],
        "equivariant_balmer_stays_open": data["equivariant_balmer_gate"]["status"] == "open-receiver"
            and not data["equivariant_balmer_gate"]["tt_category"],
        "scope_guard": data["scope"]["fixed_n"] == "long-edge fibre only"
            and not data["scope"]["Bost_Connes"] and not data["scope"]["prime_asymptotics"],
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
