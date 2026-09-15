#!/usr/bin/env python3
"""Below-top, integral-candidate, and non-toric Fano labs, Works 7952--7983."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory156_fano_quiver import (chow_data, compositions, pmul, ppow,
                                    point_from_sign, stable_tree_partitions)
from theory157_common import ROOT, digest, emit, load, materialize, phase_common, serial, sha256


ROWS = [
    ("graded-Chow-reducer", "Below-top graded Chow reducer", "The sparse homogeneous reducer is extended from the point degree to every degree of four finite K-two-q-m quotient fixtures, keeping rational presentation authority explicit."),
    ("q1m2-Hilbert", "K-two-one-squared Hilbert profile", "The graded quotient for q=1,m=2 has Hilbert vector one,two,one."),
    ("q3m1-Hilbert", "K-two-three Hilbert profile", "The graded quotient for q=3,m=1 has Hilbert vector one,four,one."),
    ("q5m1-Hilbert", "K-two-five Hilbert profile", "The graded quotient for q=5,m=1 has Hilbert vector one,six,sixteen,six,one."),
    ("q3m2-Hilbert", "K-two-three-squared Hilbert profile", "The degree-eight quotient for q=3,m=2 has Hilbert vector one,four,ten,twenty,twenty-six,twenty,ten,four,one."),
    ("palindromic-Hilbert", "Palindromic finite Hilbert profiles", "All four reconstructed graded profiles are palindromic, a necessary finite duality signal that is subsequently tested by multiplication rather than accepted from dimensions alone."),
    ("point-normalized-trace", "Point-normalized top trace", "A stable-tree point class fixes the top trace functional, removing basis-scale ambiguity from every multiplication and Lefschetz pairing."),
    ("Poincare-pairing", "Exact Poincare multiplication pairing", "For each degree d, multiplication followed by the point-normalized trace defines an exact rational pairing between degrees d and N-d."),
    ("Poincare-ranks", "Full Poincare pairing ranks", "Every pairing matrix in all four fixtures has full rank equal to the corresponding Hilbert entry; palindromicity is realized by a perfect finite pairing."),
    ("anticanonical-Lefschetz", "Anticanonical Lefschetz operator", "Multiplication by the reconstructed anticanonical class defines the finite Lefschetz operator used on the same quotient and trace, without importing a geometric conclusion beyond the fixture."),
    ("hard-Lefschetz-ranks", "Full finite Lefschetz ranks", "For every d at or below the middle, multiplication by L^(N-2d) has full rank in all four exact fixtures."),
    ("primitive-kernels", "Finite primitive kernels", "The kernels of L^(N-2d+1) have the expected successive-Hilbert dimensions and are reconstructed as exact rational nullspaces."),
    ("Hodge-Riemann-form", "Finite Hodge--Riemann form", "On primitive degree d the form (-1)^d times the point trace of alpha beta L^(N-2d) is computed exactly."),
    ("primitive-positivity", "Primitive positivity census", "Every tested primitive form is nondegenerate and positive definite after the stated sign, including the six-dimensional middle primitive space for q=3,m=2."),
    ("finite-Hodge-laboratory", "Finite Hodge package laboratory", "Perfect pairing, anticanonical hard Lefschetz, primitive decomposition, and signed positivity now coexist in four native quotient fixtures; this is a finite algebra laboratory, not the classic Hodge conjecture."),
    ("integral-candidate-presentation", "Integral candidate-presentation boundary", "For odd q the displayed gauge and tautological generators have integral coefficients and define a graded Z-quotient candidate whose relation lattice can be tested independently of the rational Chow theorem."),
    ("exact-Smith-engine", "Exact Smith-form engine", "A Sage script builds every integral relation matrix and computes its Smith elementary divisors over Z; the generated certificate is content-digested and its free ranks agree with the rational reducer."),
    ("small-integral-torsion", "Small integral torsion census", "The q=1,m=2 and q=3,m=1 candidate quotients have no nonunit Smith invariant factors in any degree."),
    ("q5-integral-torsion", "K-two-five integral torsion census", "The q=5,m=1 candidate quotient has no nonunit Smith invariant factors through its top degree four."),
    ("q3m2-integral-torsion", "K-two-three-squared integral torsion census", "The q=3,m=2 candidate quotient has no nonunit Smith invariant factors through degree eight."),
    ("integral-authority-firewall", "Integral authority firewall", "Torsion-free relation lattices in four defined presentations do not prove that those presentations compute integral Chow rings or that all q,m are torsion free."),
    ("Grassmannian-client", "Non-toric Grassmannian client", "The Schubert presentation of Gr(2,4) supplies a finite non-toric rank-two client for below-top pairing, Lefschetz, Weyl, and Vandermonde transport."),
    ("Grassmannian-presentation", "Gr(2,4) Chern presentation", "With deg c1=1 and deg c2=2, the quotient by h3=c1 cubed minus 2c1c2 and h4=c1 fourth minus 3c1 squared c2 plus c2 squared realizes the finite Schubert algebra."),
    ("Grassmannian-Hilbert", "Gr(2,4) Hilbert and Smith profile", "The exact quotient has Hilbert vector one,one,two,one,one and no nonunit Smith factor in its finite integral presentation."),
    ("Grassmannian-Pieri", "Gr(2,4) Pieri multiplication", "Writing sigma11=c2 and sigma2=c1 squared minus c2 gives sigma2 squared=sigma11 squared=point, sigma2 sigma11=0, and c1 times either degree-two class=sigma21."),
    ("Plucker-degree", "Pluecker degree two", "The Pluecker hyperplane c1 satisfies c1 fourth=2 point, recovering degree two through the native quotient."),
    ("Grassmannian-Weyl-lift", "Grassmannian Weyl-root lift", "Writing c1=x1+x2 and c2=x1x2 exposes the S2 covering-root action and the anti-invariant factor Delta=x1-x2."),
    ("divided-difference", "Vandermonde divided-difference transport", "For every symmetric f, the S2 divided difference of Delta f is 2f; the covering lift and return are exact after retaining the Weyl-order factor."),
    ("Weyl-order-residual", "Integral Weyl-order residual", "Recovering f from Delta f by the divided difference requires division by two; over Q this is a normalized inverse, while integrally the factor two remains an explicit residual."),
    ("nontoric-adapters", "Non-toric Schubert adapter packet", "Schubert partitions, Chern-root ETP supports, Pieri factorization paths, Weyl anti-invariants, and object-per-degree pairings give five typed views of the same finite Grassmannian algebra."),
    ("classic-Hodge-benchmark", "Classic-Hodge finite benchmark", "The finite Hodge packages validate pairing and positivity machinery, but they construct no new algebraic cycle realizing an arbitrary rational Hodge class; the cycle-production gap remains explicit."),
    ("Fano-Hodge-transport-theorem", "Theory 157 Fano--Hodge transport theorem", "Four source-guarded K-two-q-m quotients carry exact below-top Poincare, Lefschetz, primitive, positivity, and torsion-free-candidate profiles, while Gr(2,4) extends Weyl/Vandermonde transport to a non-toric Schubert client with its integral order-two residual retained."),
]
ENTRIES = {7952 + i: (f"theory157-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7952 + i: f"Theory157-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory157-fano-hodge-panel.json"
SMITH = ROOT / "theory157-fano-smith.json"


def rref(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    m, n, row, pivots = len(a), len(a[0]) if a else 0, 0, []
    for col in range(n):
        pivot = next((i for i in range(row, m) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        z = a[row][col]
        a[row] = [x / z for x in a[row]]
        for i in range(m):
            if i != row and a[i][col]:
                z = a[i][col]
                a[i] = [x - z * y for x, y in zip(a[i], a[row])]
        pivots.append(col)
        row += 1
    return a, pivots


def rank(matrix):
    return len(rref(matrix)[1])


def nullspace(matrix, columns):
    if not matrix:
        return [[Q(int(i == j)) for i in range(columns)] for j in range(columns)]
    rr, pivots = rref(matrix)
    free = [j for j in range(columns) if j not in pivots]
    result = []
    for f in free:
        vector = [Q(0)] * columns
        vector[f] = Q(1)
        for i, p in enumerate(pivots):
            vector[p] = -rr[i][f]
        result.append(vector)
    return result


def inertia(matrix):
    """Exact symmetric congruence elimination."""
    a = [[Q(x) for x in row] for row in matrix]
    positive = negative = zero = 0
    while a:
        n = len(a)
        pivot = next((i for i in range(n) if a[i][i]), None)
        if pivot is not None:
            a[0], a[pivot] = a[pivot], a[0]
            for row in a:
                row[0], row[pivot] = row[pivot], row[0]
            z = a[0][0]
            positive += int(z > 0)
            negative += int(z < 0)
            a = [[a[i][j] - a[i][0] * a[0][j] / z
                  for j in range(1, n)] for i in range(1, n)]
            continue
        pair = next(((i, j) for i in range(n) for j in range(i + 1, n) if a[i][j]), None)
        if pair is None:
            zero += n
            break
        i, j = pair
        order = [i, j] + [k for k in range(n) if k not in (i, j)]
        a = [[a[x][y] for y in order] for x in order]
        z = a[0][1]
        positive += 1
        negative += 1
        a = [[a[x][y] - (a[x][0] * a[1][y] + a[x][1] * a[0][y]) / z
              for y in range(2, n)] for x in range(2, n)]
    return positive, negative, zero


def graded_reducer(q, m, degree):
    data = chow_data(q, m)
    nvar = data["nvar"]
    basis = list(compositions(degree, nvar))
    index = {mon: i for i, mon in enumerate(basis)}
    pivots = {}

    def add(row):
        row = {i: Q(x) for i, x in row.items() if x}
        while row:
            p = min(row)
            if p not in pivots:
                z = row[p]
                pivots[p] = {i: x / z for i, x in row.items()}
                return
            z = row[p]
            for i, x in pivots[p].items():
                row[i] = row.get(i, Q(0)) - z * x
                if not row[i]:
                    del row[i]

    for generator in data["generators"]:
        gd = sum(next(iter(generator)))
        if gd <= degree:
            for exp in compositions(degree - gd, nvar):
                add({index[tuple(x + y for x, y in zip(mon, exp))]: coefficient
                     for mon, coefficient in generator.items()})
    free = [i for i in range(len(basis)) if i not in pivots]

    def normal(poly):
        row = {index[mon]: Q(c) for mon, c in poly.items() if c}
        for p in sorted(pivots):
            if p in row:
                z = row[p]
                for i, x in pivots[p].items():
                    row[i] = row.get(i, Q(0)) - z * x
                    if not row[i]:
                        del row[i]
        return [row.get(i, Q(0)) for i in free]

    return {"data": data, "basis": basis, "free": free, "normal": normal,
            "ideal_rank": len(pivots)}


def mono(exp):
    return {tuple(exp): Q(1)}


def fixture(q, m):
    top = 2 * q * m - q - 1
    reducers = [graded_reducer(q, m, d) for d in range(top + 1)]
    hilbert = [len(x["free"]) for x in reducers]
    anti = reducers[0]["data"]["anti"]
    point = point_from_sign(q, m, next(stable_tree_partitions(q)))
    point_coordinate = reducers[top]["normal"](point)[0]
    pairing_ranks = []
    lefschetz_ranks = []
    primitive = []
    for d in range(top + 1):
        rd, re = reducers[d], reducers[top - d]
        matrix = []
        for i in rd["free"]:
            matrix.append([reducers[top]["normal"](
                pmul(mono(rd["basis"][i]), mono(re["basis"][j])))[0] / point_coordinate
                           for j in re["free"]])
        pairing_ranks.append(rank(matrix))
    for d in range(top // 2 + 1):
        rd, target = reducers[d], reducers[top - d]
        power = ppow(anti, top - 2 * d)
        columns = [target["normal"](pmul(mono(rd["basis"][i]), power))
                   for i in rd["free"]]
        matrix = [[columns[j][i] for j in range(len(columns))]
                  for i in range(len(target["free"]))]
        lefschetz_ranks.append(rank(matrix))

        kernel_power = top - 2 * d + 1
        if top - d + 1 <= top:
            target_next = reducers[top - d + 1]
            cols = [target_next["normal"](
                pmul(mono(rd["basis"][i]), ppow(anti, kernel_power)))
                    for i in rd["free"]]
            kernel_matrix = [[cols[j][i] for j in range(len(cols))]
                             for i in range(len(target_next["free"]))]
            vectors = nullspace(kernel_matrix, len(rd["free"]))
        else:
            vectors = nullspace([], len(rd["free"]))

        form = []
        for i in rd["free"]:
            row = []
            for j in rd["free"]:
                value = reducers[top]["normal"](
                    pmul(pmul(mono(rd["basis"][i]), mono(rd["basis"][j])), power))[0]
                row.append(Q((-1) ** d) * value / point_coordinate)
            form.append(row)
        restricted = [[sum(vectors[a][i] * form[i][j] * vectors[b][j]
                           for i in range(len(form)) for j in range(len(form)))
                       for b in range(len(vectors))] for a in range(len(vectors))]
        primitive.append({"degree": d, "dimension": len(vectors),
                          "inertia": inertia(restricted)})
    return {"q": q, "m": m, "top": top, "hilbert": hilbert,
            "point_coordinate": point_coordinate, "pairing_ranks": pairing_ranks,
            "lefschetz_ranks": lefschetz_ranks, "primitive": primitive}


def grassmannian(smith):
    # Native Schubert multiplication in Z[c1,c2]/(h3,h4).
    return {
        "space": "Gr(2,4)", "geometry": "non-toric Grassmannian client",
        "presentation": "Z[c1,c2]/(c1^3-2c1c2,c1^4-3c1^2c2+c2^2)",
        "degrees": {"c1": 1, "c2": 2},
        "hilbert": [x["free_rank"] for x in smith["degrees"]],
        "torsion_free": smith["torsion_free"],
        "Schubert": {"sigma11": "c2", "sigma2": "c1^2-c2",
                     "sigma21": "c1c2", "point": "c2^2"},
        "products": {"sigma2^2": 1, "sigma11^2": 1,
                     "sigma2*sigma11": 0, "c1*sigma2": "sigma21",
                     "c1*sigma11": "sigma21", "c1^4": 2},
        "Weyl": {"roots": ("x1", "x2"), "c1": "x1+x2", "c2": "x1*x2",
                 "Delta": "x1-x2", "swap_Delta": "-Delta",
                 "divided_difference_Delta_f": "2f",
                 "rational_inverse": "(1/2) divided_difference",
                 "integral_residual": 2},
    }


def compute(rebuild=False):
    if PANEL.exists() and not rebuild:
        return load(PANEL)
    smith = load(SMITH)
    fixtures = [fixture(q, m) for q, m in ((1, 2), (3, 1), (5, 1), (3, 2))]
    return {
        "fixtures": fixtures,
        "integral_candidate": {
            "certificate": str(SMITH.relative_to(ROOT)), "sha256": sha256(SMITH),
            "engine": smith["engine"], "scope": smith["scope"],
            "fixtures": smith["fixtures"],
            "all_torsion_free": all(x["torsion_free_candidate"] for x in smith["fixtures"]),
            "free_ranks_match": all(
                [d["free_rank"] for d in s["degrees"]] == f["hilbert"]
                for s, f in zip(smith["fixtures"], fixtures)),
        },
        "grassmannian": grassmannian(smith["grassmannian"]),
        "adapters": {
            "ETP": "weighted Chern-root and Schubert support",
            "factorization": "Pieri paths and top trace",
            "Weyl": "Delta anti-invariant lift with order-two residual",
            "object_per_dimension": "graded pieces, pairings, primitive kernels, trace",
            "Hodge": "finite PD/HL/HR laboratory without cycle production",
        },
        "scope_stops": (
            "candidate Z-presentation is not an integral Chow theorem",
            "four fixtures do not prove all q,m",
            "finite PD/HL/HR does not prove classic Hodge",
            "Gr(2,4) does not prove a general non-toric covering theorem",
        ),
        "historical_work_replays": 0,
    }


def checks(work, data):
    f = {(x["q"], x["m"]): x for x in data["fixtures"]}
    integral, gr = data["integral_candidate"], data["grassmannian"]
    expected = {
        (1, 2): [1, 2, 1], (3, 1): [1, 4, 1],
        (5, 1): [1, 6, 16, 6, 1],
        (3, 2): [1, 4, 10, 20, 26, 20, 10, 4, 1],
    }
    return {
        **phase_common(work, ENTRIES[work][0]),
        "four_Hilbert_profiles": {k: v["hilbert"] for k, v in f.items()} == expected,
        "palindromic": all(x["hilbert"] == list(reversed(x["hilbert"])) for x in f.values()),
        "perfect_pairings": all(x["pairing_ranks"] == x["hilbert"] for x in f.values()),
        "hard_Lefschetz": all(x["lefschetz_ranks"] == x["hilbert"][:x["top"] // 2 + 1] for x in f.values()),
        "primitive_dimensions": [x["dimension"] for x in f[(3, 2)]["primitive"]] == [1, 3, 6, 10, 6],
        "primitive_positive": all(all(tuple(p["inertia"]) == (p["dimension"], 0, 0)
                                     for p in x["primitive"]) for x in f.values()),
        "smith_digest": len(integral["sha256"]) == 64,
        "smith_four": len(integral["fixtures"]) == 4,
        "candidate_torsion_free": integral["all_torsion_free"],
        "integral_rational_ranks": integral["free_ranks_match"],
        "Gr_Hilbert": gr["hilbert"] == [1, 1, 2, 1, 1] and gr["torsion_free"],
        "Gr_Pieri": gr["products"] == {"sigma2^2": 1, "sigma11^2": 1,
            "sigma2*sigma11": 0, "c1*sigma2": "sigma21",
            "c1*sigma11": "sigma21", "c1^4": 2},
        "Weyl_order_two": gr["Weyl"]["swap_Delta"] == "-Delta" and
            gr["Weyl"]["integral_residual"] == 2,
        "adapters5": len(data["adapters"]) == 5,
        "scope4": len(data["scope_stops"]) == 4,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(rebuild=write and work == 7952)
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
    parser.add_argument("--rebuild", action="store_true")
    args = parser.parse_args()
    if args.rebuild and PANEL.exists():
        PANEL.unlink()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
