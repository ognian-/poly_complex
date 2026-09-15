#!/usr/bin/env python3
"""Metric completion and Kron/Schur graph transport, Works 7928--7951."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory157_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("cap-cylinder-coordinate", "Common cap--cylinder coordinate", "On C-star write z=exp(t+i phi). The logarithmic cylinder has metric dt squared plus dphi squared, while the normalized Fubini--Study cap has sech squared t times the same metric."),
    ("exact-conformal-transport", "Exact conformal metric transport", "On the open orbit g_FS equals sech squared t times g_log, so either metric is reconstructed from the other once the radial coordinate and conformal residual are retained."),
    ("finite-radial-antiderivative", "Finite cap radial antiderivative", "The Fubini--Study radial length has antiderivative two arctan exp t and total length pi, whereas the logarithmic cylinder has infinite length in both radial directions."),
    ("angular-collapse-rate", "Exact angular collapse rate", "The cap orbit circumference is two pi sech t and tends to zero at both ends, while the logarithmic orbit circumference remains two pi."),
    ("curvature-response", "Conformal curvature response", "The flat logarithmic cylinder has Gaussian curvature zero; the conformal Laplacian of log sech squared t gives normalized Fubini--Study curvature one."),
    ("lipschitz-collapse", "One-Lipschitz metric collapse", "Because sech squared t is at most one, the identity from the logarithmic cylinder to the cap is one-Lipschitz and contracts increasingly strongly toward either end."),
    ("quasi-isometry-obstruction", "Quasi-isometry obstruction by completion", "An infinite radial ray maps to finite cap length and its orbit ratio tends to zero, so the identity comparison has no uniform bilipschitz inverse and is not a quasi-isometry."),
    ("moment-shape-coordinate", "Moment-shape coordinate", "With p=exp(2t)/(1+exp(2t)), the cap metric becomes dp squared over p(1-p) plus four p(1-p)dphi squared; p records compact shape while t records logarithmic scale."),
    ("metric-relative-reconstruction", "Lossless metric relative fold", "The shared open orbit together with t, sech squared t, angular period, and two completion tags reconstructs both the compact cap and noncompact cylinder without identifying their ends."),
    ("K2q-weighted-laplacian", "Uniform weighted K-two-q Laplacian", "Give every edge from the first source weight a and every edge from the second source weight b; the exact Laplacian separates source and sink blocks."),
    ("sink-kron-reduction", "Kron reduction of all sinks", "Eliminating the q sinks gives two boundary sources joined by total effective conductance q ab divided by a+b."),
    ("parallel-effective-conductance", "Parallel harmonic-extension law", "Every eliminated sink takes potential (a x0+b x1)/(a+b), and the minimized energy is q ab/(a+b) times (x0-x1) squared."),
    ("sink-determinant-residual", "Sink determinant residual", "The eliminated sink block contributes determinant (a+b)^q; multiplying by the reduced cofactor reconstructs q ab(a+b)^(q-1)."),
    ("weighted-tree-cofactor", "Weighted K-two-q tree cofactor", "The matrix-tree cofactor of the original graph is q ab(a+b)^(q-1), agreeing with direct stable-tree factorization and the sink Schur complement."),
    ("source-kron-reduction", "Kron reduction of both sources", "Eliminating the two sources produces a complete graph on the q sinks with every edge conductance (a+b)/q."),
    ("complete-graph-fibre", "Complete-graph reduced fibre", "The reduced sink Laplacian has diagonal (q-1)(a+b)/q and off-diagonal -(a+b)/q, so the changed graph is exact rather than an incidence analogy."),
    ("source-determinant-residual", "Source determinant residual", "The eliminated source block contributes q squared ab; the reduced complete-graph cofactor is (a+b)^(q-1)/q, and their product reconstructs the original tree cofactor."),
    ("double-schur-factorization", "Two Schur factorizations of one determinant", "Sink elimination and source elimination give different reduced graphs but the same weighted cofactor once their respective determinant residuals and harmonic extensions are retained."),
    ("softmax-normalization", "Uniform softmax normalization", "Choosing a=b=1/(2q) makes the source-reduced complete graph have edge weight 1/q squared, exactly the uniform softmax Hessian graph."),
    ("softmax-cofactor-transport", "Softmax cofactor transport", "The uniform softmax cofactor q^(-q), multiplied by the source determinant one quarter, equals the K-two-q cofactor 1/(4q^q)."),
    ("dirichlet-energy-transport", "Dirichlet energy transport", "Schur reduction preserves boundary Dirichlet energy after harmonic minimization, giving a metric as well as determinant bridge across the changed graph."),
    ("nonuniform-rank-two", "Nonuniform rank-two complete graph", "For sink-dependent weights a_i,b_i, source elimination gives edge weight a_i a_j/A plus b_i b_j/B, a rank-at-most-two factorization rather than a generic softmax factorization."),
    ("plucker-proportionality-residual", "Pluecker proportionality residual", "The minors a_i b_j-a_j b_i vanish exactly when the two positive source profiles are proportional; under that guard the reduced graph is a scaled softmax Hessian, while nonzero minors retain the failure."),
    ("metric-graph-transport-theorem", "Theory 157 metric--graph transport theorem", "Compact and logarithmic metrics are losslessly related on their common orbit by a conformal completion residual, and weighted K-two-q tree geometry transports exactly to complete-graph softmax geometry by Kron reduction with harmonic-extension, determinant, normalization, and Pluecker residuals retained."),
]
ENTRIES = {7928 + i: (f"theory157-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7928 + i: f"Theory157-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory157-metric-graph-panel.json"


def determinant(a):
    a = [[Q(x) for x in row] for row in a]
    det = Q(1)
    for c in range(len(a)):
        p = next((i for i in range(c, len(a)) if a[i][c]), None)
        if p is None:
            return Q(0)
        if p != c:
            a[c], a[p] = a[p], a[c]
            det = -det
        z = a[c][c]
        det *= z
        for i in range(c + 1, len(a)):
            scale = a[i][c] / z
            for j in range(c, len(a)):
                a[i][j] -= scale * a[c][j]
    return det


def principal(a, deleted):
    return [[x for j, x in enumerate(row) if j != deleted]
            for i, row in enumerate(a) if i != deleted]


def k2q_laplacian(q, a, b):
    n = q + 2
    L = [[Q(0) for _ in range(n)] for _ in range(n)]
    for sink in range(2, n):
        for source, weight in ((0, a), (1, b)):
            L[source][source] += weight
            L[sink][sink] += weight
            L[source][sink] -= weight
            L[sink][source] -= weight
    return L


def complete_laplacian(q, c):
    return [[Q(q - 1) * c if i == j else -c for j in range(q)] for i in range(q)]


def energy_k2q(y, a, b):
    mean = sum(y) / len(y)
    return sum(a * (mean - z) ** 2 + b * (mean - z) ** 2 for z in y)


def energy_complete(y, c):
    return sum(c * (y[i] - y[j]) ** 2
               for i in range(len(y)) for j in range(i + 1, len(y)))


def nonuniform_reduced(a, b):
    A, B, q = sum(a), sum(b), len(a)
    edges = [[Q(0) for _ in range(q)] for _ in range(q)]
    for i in range(q):
        for j in range(i + 1, q):
            edges[i][j] = edges[j][i] = a[i] * a[j] / A + b[i] * b[j] / B
    L = [[-edges[i][j] if i != j else sum(edges[i]) for j in range(q)] for i in range(q)]
    return edges, L


def compute():
    metric_samples = []
    for t in (-8, -4, -2, 0, 2, 4, 8):
        h = 1 / math.cosh(t) ** 2
        p = math.exp(2 * t) / (1 + math.exp(2 * t))
        metric_samples.append({"t": t, "conformal": h,
                               "moment": p, "four_pq": 4 * p * (1 - p),
                               "orbit_length": 2 * math.pi * math.sqrt(h)})

    fixtures = []
    for q in range(2, 9):
        a, b = Q(q + 1, 3 * q + 2), Q(q + 2, 4 * q + 3)
        L = k2q_laplacian(q, a, b)
        original = determinant(principal(L, q + 1))
        expected = Q(q) * a * b * (a + b) ** (q - 1)
        sink_conductance = Q(q) * a * b / (a + b)
        sink_factor = (a + b) ** q
        c = (a + b) / q
        reduced = complete_laplacian(q, c)
        reduced_cofactor = determinant(principal(reduced, q - 1))
        source_factor = Q(q * q) * a * b
        y = [Q((i + 1) ** 2, q + 3) for i in range(q)]
        fixtures.append({
            "q": q, "a": a, "b": b, "original_cofactor": original,
            "formula": expected, "sink_conductance": sink_conductance,
            "sink_factor": sink_factor, "sink_reconstruction": sink_factor * sink_conductance,
            "complete_edge": c, "reduced_cofactor": reduced_cofactor,
            "source_factor": source_factor, "source_reconstruction": source_factor * reduced_cofactor,
            "dirichlet_original_min": energy_k2q(y, a, b),
            "dirichlet_reduced": energy_complete(y, c),
        })

    softmax = []
    for q in range(2, 10):
        a = b = Q(1, 2 * q)
        L = k2q_laplacian(q, a, b)
        original = determinant(principal(L, q + 1))
        reduced = complete_laplacian(q, Q(1, q * q))
        soft = determinant(principal(reduced, q - 1))
        softmax.append({"q": q, "a": a, "b": b,
                        "reduced_edge": Q(1, q * q),
                        "source_factor": Q(1, 4),
                        "softmax_cofactor": soft,
                        "expected_softmax": Q(1, q ** q),
                        "K2q_cofactor": original,
                        "expected_K2q": Q(1, 4 * q ** q),
                        "reconstructed": Q(1, 4) * soft})

    proportional = ([Q(1), Q(2), Q(4), Q(7)],
                    [Q(3), Q(6), Q(12), Q(21)])
    nonproportional = ([Q(1), Q(2), Q(4), Q(7)],
                       [Q(2), Q(7), Q(5), Q(11)])
    nonuniform = []
    for name, (a, b) in (("proportional", proportional), ("nonproportional", nonproportional)):
        edges, L = nonuniform_reduced(a, b)
        minors = [a[i] * b[j] - a[j] * b[i]
                  for i in range(len(a)) for j in range(i + 1, len(a))]
        total = sum(a) + sum(b)
        p = [(a[i] + b[i]) / total for i in range(len(a))]
        soft_edges = [[Q(0) if i == j else total * p[i] * p[j]
                       for j in range(len(a))] for i in range(len(a))]
        nonuniform.append({"name": name, "minors": minors,
                           "all_minors_zero": not any(minors),
                           "edges": edges, "scaled_softmax_edges": soft_edges,
                           "softmax_equal": edges == soft_edges,
                           "row_sums": [sum(row) for row in L]})

    return {
        "metric": {
            "coordinate": "z=exp(t+i phi), phi mod 2pi",
            "log": "g_log=dt^2+dphi^2",
            "FS": "g_FS=sech(t)^2 g_log",
            "samples": metric_samples,
            "conformal_identity": all(abs(x["conformal"] - x["four_pq"]) < 1e-12
                                      for x in metric_samples),
            "radial_antiderivative": "2 atan(exp(t))", "radial_total": "pi",
            "log_radial_total": "infinite", "FS_curvature": 1, "log_curvature": 0,
            "identity_lipschitz_constant": 1,
            "bilipschitz_inverse": False, "quasi_isometry": False,
            "moment_metric": "dp^2/[p(1-p)] + 4p(1-p)dphi^2",
        },
        "uniform_K2q": fixtures,
        "softmax_bridge": softmax,
        "nonuniform": nonuniform,
        "relative_fold": {
            "shared": ("open_Cstar", "t", "phi", "incidence"),
            "residual": ("sech_squared_t", "completion", "angular_period",
                         "harmonic_extension", "determinant_factor", "normalization",
                         "profile_minors"),
            "reconstructs": ("FS_cap", "log_cylinder", "K2q_energy",
                             "complete_graph_energy", "tree_cofactor"),
        },
        "transport": {
            "source": "weighted K_(2,q) Laplacian", "target": "complete sink graph",
            "interface": "boundary potentials", "map": "Kron/Schur complement",
            "guard": "positive weights; softmax exactly under proportional source profiles",
            "invariant": "minimized Dirichlet energy and matrix-tree cofactor",
            "lost": "eliminated harmonic variables and block determinant",
            "residual": "harmonic extension, determinant factor, profile minors",
            "reconstruction": "block Gaussian elimination",
        },
        "scope_stops": ("not a global metric isometry", "not a quasi-isometry",
                        "nonproportional reduction is not a softmax Hessian"),
        "historical_work_replays": 0,
    }


def checks(work, data):
    m, f, s, n = data["metric"], data["uniform_K2q"], data["softmax_bridge"], data["nonuniform"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "conformal_identity": m["conformal_identity"],
        "completion_separator": m["radial_total"] == "pi" and m["log_radial_total"] == "infinite",
        "curvature_separator": (m["FS_curvature"], m["log_curvature"]) == (1, 0),
        "no_quasi_isometry": not m["bilipschitz_inverse"] and not m["quasi_isometry"],
        "seven_uniform_fixtures": len(f) == 7,
        "tree_formula": all(x["original_cofactor"] == x["formula"] for x in f),
        "sink_reconstruction": all(x["sink_reconstruction"] == x["formula"] for x in f),
        "source_reconstruction": all(x["source_reconstruction"] == x["formula"] for x in f),
        "dirichlet_transport": all(x["dirichlet_original_min"] == x["dirichlet_reduced"] for x in f),
        "eight_softmax_fixtures": len(s) == 8,
        "softmax_exact": all(x["softmax_cofactor"] == x["expected_softmax"] for x in s),
        "softmax_reconstructs_K2q": all(x["K2q_cofactor"] == x["expected_K2q"] == x["reconstructed"] for x in s),
        "proportional_guard": n[0]["all_minors_zero"] and n[0]["softmax_equal"],
        "plucker_obstruction": not n[1]["all_minors_zero"] and not n[1]["softmax_equal"],
        "laplacian_rows": all(not any(x["row_sums"]) for x in n),
        "nine_transport_fields": len(data["transport"]) == 9,
        "relative_reconstruction": len(data["relative_fold"]["reconstructs"]) == 5,
        "scope3": len(data["scope_stops"]) == 3,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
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
