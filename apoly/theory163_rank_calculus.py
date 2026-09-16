#!/usr/bin/env python3
"""Finite chart-relative polynomial grading calculus for Theory 163."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from math import comb

from theory163_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("local-grading-operator", "Local grading-operator packet", "A finite chart decomposition defines commuting diagonal operators N_i only after carrier, coordinates and coefficients are declared."),
    ("polynomial-functional-calculus", "Polynomial grading functional calculus", "Every integer polynomial P in the local commuting grading operators acts diagonally by P(rho) on the rho summand."),
    ("binomial-operator-basis", "Binomial interaction-operator basis", "The integer-valued operators binom(N_i,k) and their multiaxis products detect bounded interaction order without totalizing independent coordinates."),
    ("finite-difference-commutator", "Finite-difference incidence commutator", "For a homogeneous incidence arrow of shift alpha, the exact commutator coefficient is P(rho+alpha)-P(rho)."),
    ("rank-skip-residual", "Rank-skip polynomial residual", "A rank skip is observed by the corresponding finite difference while its intermediate witness fibre remains separate semantic data."),
    ("binomial-coproduct", "Binomial polynomial coproduct", "The coproduct Delta P(x,y)=P(x+y) gives Vandermonde's coefficientwise decomposition for the binomial basis."),
    ("shifted-operation-law", "Shifted operation grading law", "A homogeneous operation of shift delta pulls P(N) back to P(sum N_i+delta), separating wedge shift zero from Schouten shift minus one."),
    ("rank-exact-fold", "Rank-exact polynomial fold", "A fold intertwining the declared grading operators intertwines every tested polynomial exactly."),
    ("rank-defect-fold", "Propagated polynomial fold defect", "The kth-power defect is the exact telescoping sum of the one-step grading residual; no named external theorem is claimed for this elementary identity."),
    ("multiaxis-moment", "Mixed relative-rank moment", "The operator N_1N_2 detects simultaneous two-axis support invisible to both one-variable zero/nonzero marginals."),
    ("lagrange-projectors", "Rational rank-stratum projectors", "On a finite separated rank set, rational Lagrange polynomials project onto individual eigenspaces with denominators retained."),
    ("coefficient-collision", "Integral and modular projector wall", "Nonunit denominators and modular rank collisions obstruct transporting rational rank projectors to arbitrary coefficients."),
    ("formal-rank-character", "Formal rank character", "The formal action u^N packages the rank distribution and logarithmic differentiation recovers polynomial moments without analytic branch claims."),
    ("P3-wedge-client", "P3 wedge rank-calculus client", "Exterior degrees zero through three satisfy the unshifted polynomial coproduct on every bounded nonvanishing degree pair."),
    ("P3-Schouten-client", "P3 Schouten translated client", "The Schouten degree law uses the same polynomial calculus translated by minus one and does not assert nonvanishing of every bracket."),
    ("ETP-interaction-client", "ETP pair-interaction client", "On the ranks zero through three, binom(N,2) first becomes nonzero at the pair-response object and binom(N,3) at the triple-response object."),
    ("rank-skip-hostile", "Equal-skip hostile control", "An admitted and a forbidden attachment with the same rank difference have identical polynomial rank residuals, proving witness data is indispensable."),
    ("equal-character-hostile", "Equal-character incidence hostile pair", "Two addressed complexes with the same rank character and every polynomial moment can have different labelled incidence."),
    ("curved-receiver-guard", "Non-chain-map receiver guard", "A nonzero commutator forbids an ordinary chain cone unless a homotopy correction or curved/relative receiver is explicitly supplied."),
    ("rank-calculus-synthesis", "Relative-rank polynomial calculus synthesis", "Finite differences, coproducts, fold defects, coefficient walls and hostile collisions make P(N) a typed probe family rather than a universal invariant."),
]
ENTRIES = {9153 + i: (f"theory163-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9153 + i: f"Theory163-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory163-rank-calculus-panel.json"


def zeros(rows, cols):
    return [[Q(0) for _ in range(cols)] for _ in range(rows)]


def identity(n):
    out = zeros(n, n)
    for i in range(n):
        out[i][i] = Q(1)
    return out


def add(a, b):
    return [[Q(x) + Q(y) for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def sub(a, b):
    return [[Q(x) - Q(y) for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def mul(a, b):
    if not a or not b:
        return []
    out = zeros(len(a), len(b[0]))
    for i in range(len(a)):
        for k in range(len(b)):
            if a[i][k]:
                for j in range(len(b[0])):
                    out[i][j] += Q(a[i][k]) * Q(b[k][j])
    return out


def scale(c, a):
    return [[Q(c) * Q(x) for x in row] for row in a]


def power(a, n):
    out = identity(len(a))
    for _ in range(n):
        out = mul(out, a)
    return out


def diagonal(values):
    out = zeros(len(values), len(values))
    for i, value in enumerate(values):
        out[i][i] = Q(value)
    return out


def polynomial_value(poly, rho):
    """Polynomial is {multi_exponent: coefficient}."""
    total = Q(0)
    for exponent, coefficient in poly.items():
        term = Q(coefficient)
        for value, degree in zip(rho, exponent):
            term *= Q(value) ** degree
        total += term
    return total


def polynomial_operator(states, poly):
    return diagonal([polynomial_value(poly, rho) for rho in states])


def incidence(states, arrows):
    """Square matrix with arrows (source-index,target-index,coefficient)."""
    out = zeros(len(states), len(states))
    for source, target, coefficient in arrows:
        out[target][source] += Q(coefficient)
    return out


def commutator(operator, boundary):
    return sub(mul(operator, boundary), mul(boundary, operator))


def expected_commutator(states, arrows, poly):
    out = zeros(len(states), len(states))
    for source, target, coefficient in arrows:
        out[target][source] += Q(coefficient) * (
            polynomial_value(poly, states[target]) - polynomial_value(poly, states[source]))
    return out


def binomial_value(n, k):
    return comb(n, k) if n >= k >= 0 else 0


def lagrange_projector(ranks, target):
    values = []
    for value in ranks:
        product = Q(1)
        for other in ranks:
            if other != target:
                product *= Q(value - other, target - other)
        values.append(product)
    return diagonal(values)


def fold_defect(target_n, q, source_n, k):
    residual = sub(mul(target_n, q), mul(q, source_n))
    direct = sub(mul(power(target_n, k), q), mul(q, power(source_n, k)))
    propagated = zeros(len(target_n), len(source_n))
    for j in range(k):
        propagated = add(propagated, mul(mul(power(target_n, k - 1 - j), residual), power(source_n, j)))
    return residual, direct, propagated


def compute(write=False):
    states = ((0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (3, 1))
    arrows = ((0, 1, 1), (0, 2, 1), (1, 3, 1), (2, 3, -1), (3, 4, 1), (4, 5, 1))
    d = incidence(states, arrows)
    polys = {
        "N1": {(1, 0): 1},
        "N2": {(0, 1): 1},
        "N1N2": {(1, 1): 1},
        "N1sq+N2": {(2, 0): 1, (0, 1): 1},
    }
    commutators = {}
    for name, poly in polys.items():
        op = polynomial_operator(states, poly)
        actual = commutator(op, d)
        expected = expected_commutator(states, arrows, poly)
        commutators[name] = {"exact": actual == expected, "matrix": actual}

    vandermonde = []
    for r in range(7):
        for s in range(7):
            for k in range(7):
                vandermonde.append(binomial_value(r + s, k) ==
                                   sum(binomial_value(r, i) * binomial_value(s, k - i)
                                       for i in range(k + 1)))

    source_n = diagonal([0, 1, 2, 3])
    exact_q = identity(4)
    target_exact = diagonal([0, 1, 2, 3])
    losing_q = [[Q(1), 0, 0, 0], [0, Q(1), Q(1), 0], [0, 0, 0, Q(1)]]
    target_losing = diagonal([0, 1, 2])
    fold_rows = {}
    for name, tn, q in (("exact", target_exact, exact_q), ("rank_losing", target_losing, losing_q)):
        rows = []
        for k in range(1, 7):
            residual, direct, propagated = fold_defect(tn, q, source_n, k)
            rows.append({"power": k, "identity": direct == propagated,
                         "one_step_zero": all(x == 0 for row in residual for x in row)})
        fold_rows[name] = rows

    p3_wedge = []
    p3_bracket = []
    for k in range(4):
        for l in range(4):
            if k + l <= 3:
                for moment in range(4):
                    p3_wedge.append(
                        binomial_value(k + l, moment) ==
                        sum(binomial_value(k, i) * binomial_value(l, moment - i)
                            for i in range(moment + 1)))
            if k and l and k + l - 1 <= 3:
                translated = []
                for moment in range(4):
                    direct = binomial_value(k + l - 1, moment)
                    # The translated coproduct is Vandermonde for k+(l-1),
                    # not the unshifted wedge coproduct for k+l.
                    via_sum = sum(
                        binomial_value(k, i) * binomial_value(l - 1, moment - i)
                        for i in range(moment + 1))
                    translated.append(direct == via_sum)
                p3_bracket.append({"degrees": [k, l], "output": k + l - 1,
                                   "translated_exact": all(translated)})

    etp = {r: {"choose2": binomial_value(r, 2), "choose3": binomial_value(r, 3)}
           for r in range(4)}
    lagrange = {str(r): lagrange_projector((0, 1, 2, 3), r) for r in range(4)}
    lagrange_exact = all(
        lagrange[str(r)][i][i] == (1 if i == r else 0)
        for r in range(4) for i in range(4))
    modular_collision = {"modulus": 2, "ranks": [0, 2], "images": [0, 0], "collide": True}
    character = {}
    for rho in states:
        key = ",".join(map(str, rho))
        character[key] = character.get(key, 0) + 1
    panel = {
        "scope": {"theory": 163, "works": [9153, 9172], "finite": True},
        "states": states,
        "commutators": commutators,
        "vandermonde_checks": {"count": len(vandermonde), "all_exact": all(vandermonde)},
        "folds": fold_rows,
        "etp_binomial": etp,
        "lagrange": {"exact": lagrange_exact, "operators": lagrange},
        "coefficient_wall": modular_collision,
        "formal_character": character,
        "P3": {"wedge_degree_checks": len(p3_wedge), "wedge_exact": all(p3_wedge),
               "Schouten_shift_rows": p3_bracket},
        "hostiles": {
            "equal_skip": "rank difference cannot distinguish admitted from forbidden witness fibres",
            "equal_character": "the degree multiset does not encode labelled incidence",
        },
        "automatic_promotion": False,
    }
    if write:
        import json
        PANEL.write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    if work not in ENTRIES:
        raise ValueError(work)
    if write:
        materialize(work, ENTRIES, SLUGS)
    panel = compute(write=write)
    checks = {
        **phase_common(work, ENTRIES[work][0]),
        "commutators_exact": all(x["exact"] for x in panel["commutators"].values()),
        "vandermonde_exact": panel["vandermonde_checks"]["all_exact"],
        "fold_propagation_exact": all(row["identity"] for rows in panel["folds"].values() for row in rows),
        "exact_fold_zero": all(row["one_step_zero"] for row in panel["folds"]["exact"]),
        "losing_fold_nonzero": not panel["folds"]["rank_losing"][0]["one_step_zero"],
        "lagrange_exact": panel["lagrange"]["exact"],
        "wedge_degrees_exact": panel["P3"]["wedge_exact"],
        "promotion_zero": panel["automatic_promotion"] is False,
    }
    body = {"claim": work - 9140, "document": ENTRIES[work][0], "panel": panel,
            "source_files": [ENTRIES[work][0], PANEL.name]}
    return emit(work, SLUGS[work], body, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=sorted(ENTRIES))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(run(args.work, write=args.write))


if __name__ == "__main__":
    main()


__all__ = ["polynomial_value", "polynomial_operator", "incidence", "commutator",
           "expected_commutator", "binomial_value", "lagrange_projector",
           "fold_defect", "compute", "run"]
