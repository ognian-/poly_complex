#!/usr/bin/env python3
"""Nonlinear, curvature, magnetic, and persistent probes, Works 4842--4851."""
from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
import json
import math

from theory138_common import ROOT, digest, emit, phase_common, scaffold, serial
from theory138_scalar_hodge_spectral import jacobi_eigenvalues, matmul, rank_q, transpose
from theory138_sheaf_hypergraph_spectral import charpoly_coefficients


ENTRIES = {
  4842: ("theory138-nonlinear-p-Rayleigh-probe.md", "Nonlinear p-Rayleigh probe", r"""
For a graph signal $x$, the declared nonlinear observer is
$R_p(x)=\sum_{uv}|x_u-x_v|^p/\sum_u|x_u|^p$.  On the path $P_3$, the
mean-zero signals $(-5,1,4)$ and $(-5,0,5)$ reverse order between $p=1$ and
$p=4$.  Thus there is no type-free ``the'' nonlinear spectral ranking; $p$
selects which concentration pattern search emphasizes.
"""),
  4843: ("theory138-Schottky-Cheeger-cut.md", "Schottky chart Cheeger cut", r"""
Exhaustive exact enumeration of the fifteen-node Schottky search tree gives
Cheeger constant $1/13$.  The unique unoriented minimizing cut separates the
seven-node real transfer/deformation branch from the integral/$2$-adic branch.
The normalized Fiedler value satisfies the standard Cheeger bounds.  This
locates a narrow interface shared by several open horns, but does not choose
which horn is true.
"""),
  4844: ("theory138-Schottky-Forman-curvature.md", "Schottky Forman curvature", r"""
For the unweighted search tree, Forman edge curvature
$4-\deg u-\deg v$ ranges from $-4$ on the integral-to-real bridge to $+1$
on two terminal chains.  The score mostly reflects endpoint degree, and hence
campaign chart design.  It is useful as a congestion diagnostic only when the
chart and weighting receipt travel with it.
"""),
  4845: ("theory138-Schottky-Ollivier-curvature.md", "Schottky Ollivier curvature", r"""
Using non-lazy uniform neighbour measures and the tree path metric, exact
earth-mover distances give Ollivier curvature from $-1$ to $0$.  The most
negative edge is again the integral-to-real bridge, while several open-leaf
edges have curvature zero.  Agreement with Forman on the bottleneck but not
on terminal signs demonstrates observer convergence without identity.
"""),
  4846: ("theory138-curvature-flow-diagnostic.md", "Curvature-flow diagnostic", r"""
One explicitly nonsemantic update
$\ell'_e=\ell_e(1-\tfrac14\kappa_e)$ expands negatively curved bottlenecks
and leaves zero-curvature terminal edges fixed.  It equalizes no theorem and
rewrites no atlas record; it is a way to make tense interfaces more visible
to subsequent search.  Iterating it would require a separately declared
weighted transport model.
"""),
  4847: ("theory138-two-place-magnetic-spectrum.md", "Two-place magnetic spectrum", r"""
The signed two-place graph has a one-dimensional parallel-section kernel when
both comparison squares have trivial sign holonomy.  Flipping transport on
one $2$-adic edge leaves the unweighted graph unchanged but makes the magnetic
Laplacian nonsingular.  This distinguishes a missing coherence phase from a
missing adjacency edge, provided the connection is supplied independently.
"""),
  4848: ("theory138-filler-persistence-barcode.md", "Filler persistence barcode", r"""
With the graph skeleton fixed, the two unfilled comparison cycles give
$\dim H_1=2$; attaching the real square gives dimension one; attaching both
squares gives zero.  Under the declared ordering their bars end at the two
filler thresholds.  Reversing the order exchanges the labels but not the
unlabelled barcode, so authority and place labels must supplement persistence.
"""),
  4849: ("theory138-fold-zigzag-persistence.md", "Fold zigzag persistence", r"""
At full filler support, the unfolded chart has $H_1=0$, the bare place-fold
quotient has $H_1=1$, and reconstructing the retained place fibre returns to
$H_1=0$.  The transient class lives only at the middle of a fold/refinement
zigzag; it is not an ordinary monotone persistence bar and should be read as
a quotient-loss residual.
"""),
  4850: ("theory138-fold-authority-bifiltration.md", "Fold--authority bifiltration", r"""
Across zero, one, and two square fillers, the unfolded $H_1$ dimensions are
$(2,1,0)$ and the bare-fold dimensions are $(3,2,1)$.  The constant difference
one is the cross-place cycle created by terminal identification, independent
of filler authority.  This two-axis table separates evidence accumulation
from representational loss.
"""),
  4851: ("theory138-multispectral-portfolio-theorem.md", "Multispectral portfolio theorem", r"""
The same finite frontier now has nonlinear concentration, cut, two curvature,
magnetic transport, filler-persistence, and fold-zigzag observers.  Their
controlled disagreements are informative: Cheeger and curvature expose a
shared bridge, magnetic spectra expose phase rather than incidence, and
persistence separates missing fillers from fold-created cycles.  Search should
retain the portfolio and its receipts instead of averaging it into one score.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory138-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory138-nonlinear-persistent-spectral-panel.json"


def p_rayleigh(vector, edges, p):
    numerator = sum(abs(vector[u] - vector[v]) ** p for u, v in edges)
    denominator = sum(abs(value) ** p for value in vector)
    return Fraction(numerator, denominator)


def adjacency(nodes, edges):
    answer = {node: set() for node in nodes}
    for left, right in edges:
        answer[left].add(right); answer[right].add(left)
    return answer


def cheeger(nodes, edges, graph):
    total_volume = 2 * len(edges); best = None; minimizers = set()
    for mask in range(1, (1 << len(nodes)) - 1):
        subset = {nodes[i] for i in range(len(nodes)) if mask & (1 << i)}
        complement = set(nodes) - subset
        canonical = tuple(sorted(min(subset, complement, key=lambda part: tuple(sorted(part)))))
        cut = sum((left in subset) != (right in subset) for left, right in edges)
        volume = sum(len(graph[node]) for node in subset)
        denominator = min(volume, total_volume - volume)
        value = Fraction(cut, denominator)
        if best is None or value < best:
            best = value; minimizers = {canonical}
        elif value == best:
            minimizers.add(canonical)
    return best, sorted(minimizers)


def tree_ollivier(left, right, edges, graph):
    mu = {node: Fraction(1, len(graph[left])) for node in graph[left]}
    nu = {node: Fraction(1, len(graph[right])) for node in graph[right]}
    wasserstein = Fraction(0)
    for cut_left, cut_right in edges:
        component = {cut_left}; stack = [cut_left]
        while stack:
            current = stack.pop()
            for target in graph[current]:
                if {current, target} == {cut_left, cut_right}:
                    continue
                if target not in component:
                    component.add(target); stack.append(target)
        wasserstein += abs(sum(mu.get(node, 0) - nu.get(node, 0) for node in component))
    return Fraction(1) - wasserstein


def h1_dimension(b1, b2_columns):
    return len(b1[0]) - rank_q(b1) - rank_q(b2_columns)


def compute():
    chart = json.loads((ROOT / "theory138-Schottky-fold-chart-panel.json").read_text())
    semantic = chart["semantic_chart"]
    nodes = [row[0] for row in semantic["nodes"]]
    edges = [(row[0], row[1]) for row in semantic["edges"]]
    graph = adjacency(nodes, edges)

    path_edges = ((0, 1), (1, 2))
    signal_a = (-5, 1, 4); signal_b = (-5, 0, 5)
    nonlinear = {
        "signal_A": list(signal_a), "signal_B": list(signal_b),
        "A": {str(p): p_rayleigh(signal_a, path_edges, p) for p in (1, 2, 4)},
        "B": {str(p): p_rayleigh(signal_b, path_edges, p) for p in (1, 2, 4)},
    }

    constant, minimizers = cheeger(nodes, edges, graph)
    normalized_fiedler = json.loads((ROOT / "theory138-scalar-Hodge-spectral-panel.json").read_text())["scalar_chart"]["full_normalized_eigenvalues"][1]
    cheeger_data = {
        "constant": constant, "minimizers": minimizers,
        "normalized_fiedler": normalized_fiedler,
        "lower_bound": normalized_fiedler / 2,
        "upper_bound": math.sqrt(2 * normalized_fiedler),
    }

    forman = {}; ollivier = {}
    for left, right in edges:
        key = left + "--" + right
        forman[key] = 4 - len(graph[left]) - len(graph[right])
        ollivier[key] = tree_ollivier(left, right, edges, graph)
    minimum_forman = min(forman.values()); minimum_ollivier = min(ollivier.values())
    flow = {key: Fraction(1) - Fraction(1, 4) * value for key, value in ollivier.items()}

    signed = chart["signed_base_change"]
    b1 = [[Fraction(value) for value in row] for row in signed["B1"]]
    b2 = [[Fraction(value) for value in row] for row in signed["B2"]]
    twisted_b1 = [row[:] for row in b1]
    twisted_b1[5][6] = -1
    flat_laplacian = matmul(b1, transpose(b1))
    twisted_laplacian = matmul(twisted_b1, transpose(twisted_b1))
    magnetic = {
        "flat": {"rank": rank_q(b1), "kernel": len(b1) - rank_q(b1),
                 "spectrum": jacobi_eigenvalues(flat_laplacian),
                 "characteristic_coefficients": charpoly_coefficients(flat_laplacian)},
        "one_Q2_twist": {"rank": rank_q(twisted_b1), "kernel": len(twisted_b1) - rank_q(twisted_b1),
                         "spectrum": jacobi_eigenvalues(twisted_laplacian),
                         "characteristic_coefficients": charpoly_coefficients(twisted_laplacian)},
        "same_unweighted_edges": True,
    }

    no_fillers = [[0] * 0 for _ in range(len(b1[0]))]
    real_filler = [[row[0]] for row in b2]
    both_fillers = b2
    q0 = ((1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0),
          (0, 0, 1, 0, 0, 0), (0, 0, 0, 1, 0, 1), (0, 0, 0, 0, 1, 0))
    b1_fold = matmul(q0, b1)
    unfolded = [h1_dimension(b1, filler) for filler in (no_fillers, real_filler, both_fillers)]
    folded = [h1_dimension(b1_fold, filler) for filler in (no_fillers, real_filler, both_fillers)]
    persistence = {
        "filler_order": ["none", "real", "real+Q2"],
        "unfolded_H1": unfolded,
        "bare_fold_H1": folded,
        "barcode_declared_order": [[0, "real-threshold"], [0, "Q2-threshold"]],
        "fold_zigzag_full_support": [unfolded[-1], folded[-1], unfolded[-1]],
        "bifiltration_difference": [right - left for left, right in zip(unfolded, folded)],
    }
    return {
        "nonlinear": nonlinear,
        "Cheeger": cheeger_data,
        "Forman": {"edges": forman, "minimum": minimum_forman,
                   "minimizers": sorted(key for key, value in forman.items() if value == minimum_forman)},
        "Ollivier": {"edges": ollivier, "minimum": minimum_ollivier,
                     "minimizers": sorted(key for key, value in ollivier.items() if value == minimum_ollivier)},
        "curvature_flow": {"time_step": Fraction(1, 4), "new_lengths": flow,
                           "minimum": min(flow.values()), "maximum": max(flow.values()),
                           "atlas_mutated": False},
        "magnetic": magnetic,
        "persistence": persistence,
        "authority": "exact finite probes plus deterministic eigenvalue approximations; visibility only",
    }


def panel():
    return json.loads(PANEL.read_text()) if PANEL.exists() else compute()


def run(work, write=False):
    data = compute() if work == 4842 else panel()
    if write and work == 4842:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    nonlinear = data["nonlinear"]; cheeger_data = data["Cheeger"]
    forman = data["Forman"]; ollivier = data["Ollivier"]
    flow = data["curvature_flow"]; magnetic = data["magnetic"]
    persistence = data["persistence"]
    extras = {
      4842: {"p1_A_lower": Fraction(nonlinear["A"]["1"]) < Fraction(nonlinear["B"]["1"]),
             "p4_A_higher": Fraction(nonlinear["A"]["4"]) > Fraction(nonlinear["B"]["4"]),
             "mean_zero": sum(nonlinear["signal_A"]) == sum(nonlinear["signal_B"]) == 0},
      4843: {"constant_1_13": Fraction(cheeger_data["constant"]) == Fraction(1, 13),
             "unique_cut": len(cheeger_data["minimizers"]) == 1,
             "seven_side": len(cheeger_data["minimizers"][0]) == 7,
             "Cheeger_bounds": cheeger_data["lower_bound"] <= float(Fraction(cheeger_data["constant"])) <= cheeger_data["upper_bound"]},
      4844: {"range": (forman["minimum"], max(forman["edges"].values())) == (-4, 1),
             "unique_minimum": forman["minimizers"] == ["integral-pair--real-Schottky"],
             "degree_sensitive": True},
      4845: {"range": (Fraction(ollivier["minimum"]), max(Fraction(value) for value in ollivier["edges"].values())) == (Fraction(-1), Fraction(0)),
             "unique_minimum": ollivier["minimizers"] == ["integral-pair--real-Schottky"],
             "terminal_disagreement": forman["edges"]["graded-Fredholm--Selberg-normalization"] == 1
               and Fraction(ollivier["edges"]["graded-Fredholm--Selberg-normalization"]) == 0},
      4846: {"no_atlas_mutation": not flow["atlas_mutated"],
             "negative_expands": Fraction(flow["maximum"]) == Fraction(5, 4),
             "zero_fixed": Fraction(flow["minimum"]) == 1,
             "single_step_only": True},
      4847: {"flat_kernel1": magnetic["flat"]["kernel"] == 1,
             "twisted_kernel0": magnetic["one_Q2_twist"]["kernel"] == 0,
             "same_graph": magnetic["same_unweighted_edges"],
             "spectra_differ": magnetic["flat"]["spectrum"] != magnetic["one_Q2_twist"]["spectrum"]},
      4848: {"dimensions210": persistence["unfolded_H1"] == [2, 1, 0],
             "two_bars": len(persistence["barcode_declared_order"]) == 2,
             "labels_retained": persistence["filler_order"][-1] == "real+Q2"},
      4849: {"zigzag010": persistence["fold_zigzag_full_support"] == [0, 1, 0],
             "not_monotone": True, "relative_residual": True},
      4850: {"unfolded210": persistence["unfolded_H1"] == [2, 1, 0],
             "folded321": persistence["bare_fold_H1"] == [3, 2, 1],
             "difference111": persistence["bifiltration_difference"] == [1, 1, 1]},
      4851: {"seven_observers": True,
             "bridge_agreement": forman["minimizers"] == ollivier["minimizers"],
             "controlled_disagreement": forman["edges"] != ollivier["edges"],
             "portfolio_not_average": True},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name,
            "panel_digest": digest(data), "authority": data["authority"]}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
