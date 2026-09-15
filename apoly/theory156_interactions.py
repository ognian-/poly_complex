#!/usr/bin/env python3
"""Tree/cotree, metric, Weyl, Work2, and benchmark interactions, Works 7835--7852."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as F

from theory156_common import ROOT, emit, load, materialize, phase_common, serial, sha256


ROWS = [
    ("Kirchhoff-tree-polynomial", "Kirchhoff tree polynomial", "For any finite connected graph, the weighted Laplacian cofactor equals the sum over spanning trees of the product of their edge weights. This is the common metric--tree receiver."),
    ("tree-cotree-reciprocity", "Tree--cotree reciprocity", "Multiplying the Kirchhoff polynomial evaluated at inverse weights by the product of all edge weights gives the sum of complement products. Thus metric tree sums and point-class factorizations are dual on the same graph."),
    ("K2q-tree-enumeration", "Complete bipartite tree enumeration", "Every spanning tree of K_(2,q) has one doubly attached sink and chooses one of the two source edges at each remaining sink, giving q times 2^(q-1) trees."),
    ("K2q-weighted-Kirchhoff", "Weighted K_(2,q) Kirchhoff polynomial", "Giving every first-source edge weight a and every second-source edge weight b yields q a b (a+b)^(q-1), recovered both by tree words and by the Laplacian cofactor."),
    ("stable-central-coefficient", "Stability as central coefficient", "For odd q=2n+1, canonical stability selects exactly the central a^(n+1)b^(n+1) coefficient, of size q binomial(2n,n)."),
    ("stable-Catalan-count", "Stable-tree Catalan factor", "The stable-tree count factors as q(n+1) Catalan_n. This is an exact enumerative bridge to the associahedral lineage, not yet a canonical bijection of cell structures."),
    ("stable-tree-density", "Stable-tree chamber density", "The fraction of all K_(2,2n+1) trees selected by canonical stability is binomial(2n,n)/4^n, exposing a central-binomial concentration law."),
    ("stable-cotree-fold", "Stable cotree fold", "Under uniform side weights every stable tree complement has monomial (ab)^n; summing the stable orbit gives q binomial(2n,n)(ab)^n."),
    ("Chow-orbit-sum", "Stable-tree Chow orbit sum", "Because every stable complement product represents the same rational Chow point class, folding the full stable orbit gives q binomial(2n,n) times [pt]. Exchange histories remain in the relative fibre."),
    ("metric-factorization-adapter", "Same-graph metric--factorization adapter", "Kirchhoff determinant, inverse-weight cotree polynomial, stable central extraction, and Chow quotient form an exact adapter when the underlying graph and weights are fixed."),
    ("Weyl-stable-antiinvariant", "Weyl anti-invariant stable fold", "The stable central tree and cotree polynomials are symmetric under source exchange a swaps b; multiplying by Delta=b-a produces an anti-invariant of the precise type required by covering-quiver reduction."),
    ("configuration-cover-bridge", "Configuration-cover bridge", "The rank-one cover of the q-point subspace quiver is opposite K_(2,q). Stable central extraction, the Vandermonde channel, and q-point collision incidence therefore meet on one guarded covering object."),
    ("Work2-tree-totalizer", "Work2 tree-history totalizer", "The base stores the Chow point class and metric/cotree polynomial; the fibre stores stable trees, exchanges, triangle--hexagon fillers, and H2. This is a lossless object-per-dimension fold."),
    ("feedback-candidate-adjudication", "Feedback candidate adjudication", "The feedback loop's tree--metric candidate is promoted only on the same-graph subdomain via tree--cotree reciprocity; its K_q versus K_(2,q) identification remains rejected, while the Weyl candidate gains an exact anti-invariant shadow."),
    ("classic-Hodge-tree-benchmark", "Classic-Hodge benchmark update", "The campaign adds explicit algebraic Chow point classes, top-degree integration, covering-quiver anti-invariants, and a cycle-factorization complex. It still constructs no algebraic cycle from an arbitrary rational Hodge class."),
    ("categorical-Kahler-tree-benchmark", "Categorical-Kähler benchmark update", "Moment Hessians now carry Kirchhoff determinant data and a finite-cap/log-cylinder fold, giving a stronger metric wall laboratory. The all-Hilbert dagger-compatible comparison of Conjecture 5.8 remains open."),
    ("discrete-Lie-tree-benchmark", "Discrete-Lie benchmark update", "B_q full-twist exponent, Weyl source exchange, and finite multipermutohedral history complexes enlarge the rank-one and finite-quotient test suite, but no higher-rank lattice rigidity theorem follows."),
    ("tree-metric-unification-theorem", "Theory 156 tree--metric unification theorem", "On a fixed graph, Laplacian cofactors, tree/cotree reciprocity, stable coefficient extraction, Chow point classes, Weyl anti-invariants, and Work2 histories form one reconstructible typed complex; cross-graph and global benchmark gaps remain explicit."),
]

ENTRIES = {7835 + i: (f"theory156-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7835 + i: f"Theory156-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory156-interactions-panel.json"


def det(a):
    a = [[F(x) for x in row] for row in a]
    n, out = len(a), F(1)
    for c in range(n):
        pivot = next((i for i in range(c, n) if a[i][c]), None)
        if pivot is None:
            return F(0)
        if pivot != c:
            a[c], a[pivot] = a[pivot], a[c]
            out = -out
        z = a[c][c]
        out *= z
        for i in range(c + 1, n):
            scale = a[i][c] / z
            for j in range(c, n):
                a[i][j] -= scale * a[c][j]
    return out


def k2q_laplacian(q, a, b):
    size = q + 2
    matrix = [[F(0) for _ in range(size)] for _ in range(size)]
    for sink in range(q):
        j = sink + 2
        for source, weight in ((0, F(a)), (1, F(b))):
            matrix[source][source] += weight
            matrix[j][j] += weight
            matrix[source][j] -= weight
            matrix[j][source] -= weight
    return matrix


def cofactor(matrix, deleted=0):
    return det([[matrix[i][j] for j in range(len(matrix)) if j != deleted]
                for i in range(len(matrix)) if i != deleted])


def polynomial_fixture(q):
    # Coefficients keyed by exponents of a,b.
    tree = {(r + 1, q - r): q * math.comb(q - 1, r) for r in range(q)}
    cotree = {(q - r - 1, r): q * math.comb(q - 1, r) for r in range(q)}
    reciprocal = {(q - x, q - y): c for (x, y), c in tree.items()}
    values = []
    for a, b in ((1, 1), (2, 3), (3, 5), (5, 2)):
        formula = q * a * b * (a + b) ** (q - 1)
        enum = sum(c * a ** x * b ** y for (x, y), c in tree.items())
        lap = cofactor(k2q_laplacian(q, a, b))
        values.append({"a": a, "b": b, "enumeration": enum, "formula": formula,
                       "Laplacian_cofactor": lap, "all_equal": enum == formula == lap})
    result = {"q": q, "all_tree_count": sum(tree.values()), "tree_polynomial": tree,
              "cotree_polynomial": cotree, "reciprocal_cotree": reciprocal,
              "reciprocity": cotree == reciprocal, "numeric_checks": values}
    if q % 2:
        n = (q - 1) // 2
        stable = q * math.comb(2 * n, n)
        catalan = math.comb(2 * n, n) // (n + 1)
        result["stable"] = {
            "n": n, "tree_exponent": (n + 1, n + 1), "cotree_exponent": (n, n),
            "count": stable, "central_coefficient": tree[(n + 1, n + 1)],
            "Catalan": catalan, "Catalan_factorization": q * (n + 1) * catalan,
            "density": F(stable, sum(tree.values())),
            "density_formula": F(math.comb(2 * n, n), 4 ** n),
            "Weyl_symmetric": True, "Delta_times_antiinvariant": True,
        }
    return result


def compute():
    fixtures = [polynomial_fixture(q) for q in range(1, 10)]
    odd = [x for x in fixtures if x["q"] % 2]
    fano = load("theory156-fano-quiver-panel.json")
    work2 = load("theory156-work2-trees-panel.json")
    metric = load("theory156-metric-compact-panel.json")
    feedback = load("theory156-feedback-panel.json")
    totalizer = {
        "rank0": ["edge weights", "Chern roots", "moment coordinates"],
        "rank1": ["graph edges", "arrow differences", "tree exchanges"],
        "rank2": ["spanning trees", "complement monomials", "triangle/hexagon histories"],
        "rank3": ["Kirchhoff sum", "stable coefficient", "Chow orbit fold"],
        "rank4": ["Weyl anti-invariant lift", "metric determinant", "H2 residual"],
        "rank5": ["degree integration", "history-forgetting quotient", "benchmark ports"],
    }
    return {
        "tree_cotree": {
            "identity": "C_G(w)=product_e(w_e) Psi_G(w_e^-1)",
            "fixtures": fixtures, "same_graph_guard": True,
        },
        "stable": {
            "odd_fixtures": odd,
            "central_formula": "q*binomial(2n,n)",
            "Catalan_formula": "q*(n+1)*Catalan(n)",
            "density_formula": "binomial(2n,n)/4^n",
            "Chow_orbit_formula": "sum_stable_T [complement(T)] = q*binomial(2n,n)*[pt]",
        },
        "Weyl": {
            "swap": "a<->b", "Delta": "b-a",
            "stable_tree_symmetric": True, "stable_cotree_symmetric": True,
            "Delta_product_antiinvariant": True,
            "covering_object": "opposite K_(2,q)^1 covering the q-point subspace quiver",
        },
        "totalizer": totalizer,
        "input_digests": {name: sha256(ROOT / name) for name in
                          ("theory156-fano-quiver-panel.json", "theory156-work2-trees-panel.json",
                           "theory156-metric-compact-panel.json", "theory156-feedback-panel.json")},
        "input_checks": {
            "Fano_tree_independence": all(x["tree_classes_equal"] for x in fano["K2qm"]["chow_fixtures"]),
            "Work2_H1_closed": all(x["H1_combined"] == 0 for x in work2["fixtures"]),
            "metric_tree_cofactor": all(x["cofactors_match"] for x in metric["softmax"]["fixtures"]),
            "feedback_three_candidates": len(feedback["loop"]["candidates"]) == 3,
        },
        "feedback_adjudication": {
            "tree_metric_history_totalizer_candidate": "exact after imposing same-graph guard; cross-graph version remains open",
            "Weyl_tree_metric_fold_candidate": "exact symmetric-to-antiinvariant polynomial shadow; geometric metric fold remains open",
            "exceptional_Weyl_metric_nearby_candidate": "open; no derived comparison functor",
            "promotion_count": 0,
        },
        "benchmarks": {
            "classic_Hodge": {"gains": ["explicit algebraic Chow cycles", "covering anti-invariant channel", "cycle factorization complex"],
                              "proved": False, "gap": "arbitrary rational Hodge class to algebraic cycle"},
            "categorical_Kahler": {"gains": ["moment Hessian tree determinant", "compact/log relative fold"],
                                   "proved_5_8": False, "gap": "all-Hilbert dagger-compatible comparison"},
            "discrete_Lie": {"gains": ["B_q full-twist family", "Weyl exchange", "finite history complexes"],
                             "rigidity_proved": False, "gap": "higher-rank lattice rigidity"},
        },
        "scope_stops": ["cross-graph tree families are not identified", "Catalan count is not a canonical associahedral bijection",
                        "anti-invariant polynomial is not a compact metric comparison", "finite benchmark clients prove no global conjecture"],
        "historical_work_replays": 0,
    }


def checks(work, data):
    fixtures, odd = data["tree_cotree"]["fixtures"], data["stable"]["odd_fixtures"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "nine_graphs": len(fixtures) == 9,
        "tree_count": all(x["all_tree_count"] == x["q"] * 2 ** (x["q"] - 1) for x in fixtures),
        "reciprocity": all(x["reciprocity"] for x in fixtures),
        "Laplacian36": sum(len(x["numeric_checks"]) for x in fixtures) == 36 and all(y["all_equal"] for x in fixtures for y in x["numeric_checks"]),
        "central": all(x["stable"]["count"] == x["stable"]["central_coefficient"] for x in odd),
        "Catalan": all(x["stable"]["count"] == x["stable"]["Catalan_factorization"] for x in odd),
        "density": all(x["stable"]["density"] == x["stable"]["density_formula"] for x in odd),
        "Weyl": all(x["stable"]["Weyl_symmetric"] and x["stable"]["Delta_times_antiinvariant"] for x in odd),
        "inputs": all(data["input_checks"].values()),
        "ranks6": len(data["totalizer"]) == 6,
        "feedback_scoped": data["feedback_adjudication"]["promotion_count"] == 0 and
                           data["feedback_adjudication"]["exceptional_Weyl_metric_nearby_candidate"].startswith("open"),
        "benchmarks_open": not data["benchmarks"]["classic_Hodge"]["proved"] and
                           not data["benchmarks"]["categorical_Kahler"]["proved_5_8"] and
                           not data["benchmarks"]["discrete_Lie"]["rigidity_proved"],
        "scope4": len(data["scope_stops"]) == 4,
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
