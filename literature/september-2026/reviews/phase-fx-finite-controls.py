"""Exact small fixtures; no source theorem or numerical experiment verified."""
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path


def rank(a):
    a = [[F(v) for v in row] for row in a]
    piv = 0
    for j in range(len(a[0]) if a else 0):
        k = next((i for i in range(piv, len(a)) if a[i][j]), None)
        if k is None:
            continue
        a[piv], a[k] = a[k], a[piv]
        z = a[piv][j]
        a[piv] = [v / z for v in a[piv]]
        for i in range(len(a)):
            if i != piv and a[i][j]:
                z = a[i][j]
                a[i] = [x - z*y for x, y in zip(a[i], a[piv])]
        piv += 1
    return piv


def gauge_rank(n):
    variables = [(r, i, j) for r in range(n) for i in range(n) for j in range(i+1, n)]
    outputs = [(i, r, s) for i in range(n) for r in range(n) for s in range(r, n)]
    columns = []
    for r, i, j in variables:
        u = {(i, r, j): 1, (j, r, i): -1}
        columns.append([u.get((k, s, t), 0) + u.get((k, t, s), 0)
                        for k, s, t in outputs])
    matrix = [[col[i] for col in columns] for i in range(len(outputs))]
    q = rank(matrix)
    assert q == n*(n*n-1)//3
    assert len(variables)-q == n*(n-1)*(n-2)//6
    return {"n": n, "raw_dimension": len(variables), "rank": q, "kernel": len(variables)-q}


def main():
    ranks = [gauge_rank(n) for n in range(1, 7)]
    # A pointwise valid cut is not a global lower objective at a selected point.
    true_cost = {0: F(0), 1: F(10)}
    cut = dict(true_cost)
    surrogate = {0: F(100), 1: F(10)}
    rho = F(1, 2)
    hybrid = {x: cut[x]+rho*max(F(0), surrogate[x]-cut[x]) for x in cut}
    selected = min(hybrid, key=hybrid.get)
    assert selected == 1
    assert cut[selected] == true_cost[selected] == 10
    assert min(cut.values()) == min(true_cost.values()) == 0
    # Hamming cuts are valid under L but fall BELOW L beyond distance one.
    visited, q0, lower = (0, 0, 0), F(7), F(2)
    vals = []
    for x in itertools.product([0, 1], repeat=3):
        d = sum(a != b for a, b in zip(x, visited))
        rhs = lower+(q0-lower)*(1-d)
        assert rhs == q0 if d == 0 else rhs <= lower
        vals.append({"point": x, "hamming": d, "cut": str(rhs)})
    assert min(F(v["cut"]) for v in vals) == -8
    # Source-reported K4-C4 is positive in Q(sqrt2), checked coefficientwise.
    diff = [F(6481, 7595)-F(13, 49), F(2364, 7595)-F(12, 49)]
    assert all(v > 0 for v in diff)
    # Equal scalar traces do not identify the directional quadratic tensor.
    a, b = [[F(2), F(0)], [F(0), F(0)]], [[F(0), F(0)], [F(0), F(2)]]
    assert a[0][0]+a[1][1] == b[0][0]+b[1][1] == 2 and a != b
    projections = [(1, 0), (0, 1), (1, 1)]
    evals = [[u*u, 2*u*v, v*v] for u, v in projections]
    assert rank(evals) == 3
    # Exact ordered reference-history updates need not commute.
    mm = lambda x, y: [[sum(x[i][k]*y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    f1, f2 = [[1, 1], [0, 1]], [[1, 0], [1, 1]]
    assert mm(f2, f1) != mm(f1, f2)
    assert mm(f2, f1) != f2
    print(json.dumps({"schema": "SeptemberFiniteSeparationReceipt-v1", "phase": "PhaseFX",
        "gauge_rank_fixtures": ranks, "candidate_cut_value": 10,
        "global_cut_minimum": 0, "hamming_cut_values": vals,
        "K4_minus_C4_coefficients": list(map(str, diff)), "projection_rank": 3,
        "ordered_history_product": mm(f2, f1),
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "automatic_promotions": 0, "native_checker_calls": 0,
        "claim": "Exact bounded algebraic controls; no source PDE, stochastic convergence, learned optimizer or empirical claim verified."}, indent=2))


if __name__ == "__main__":
    main()
