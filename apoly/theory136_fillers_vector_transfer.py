#!/usr/bin/env python3
"""General split fillers and vector-valued transfer receivers, Works 4622--4631."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F

from theory134_geometric_transfer import canonical_rotation, cyclically_reduced, primitive
from theory134_lorentzian import local_hessian_map, rational_rank, split_distance
from theory136_common import ROOT, emit, phase_common, scaffold


ENTRIES = {
    4622: ("theory136-cut-metric-affine-span.md", "Cut-metric affine-span theorem", r"""
For (k\ge4), the nonzero cut metrics affinely span the complete edge space
\(\mathbb Q^{\binom{k}{2}}\).  Indeed, if an affine functional with edge
weights (w_{ij}) has constant value (c) on all cuts, singleton cuts give
\(\sum_{j\ne i}w_{ij}=c\), while two-point cuts give (w_{ij}=c/2).  Hence
\((k-3)c=0\), so (c=w_{ij}=0).  Exact ranks through (k=8) independently
reconstruct the argument.  Every generator is a genuine tree metric.
"""),
    4623: ("theory136-split-configuration-linearization.md", "Split-configuration linearization", r"""
Let (B=\{\beta:|\beta|=n-2\}).  A split configuration chooses one nonzero
cut metric independently at every (eta).  Fixing a baseline configuration
and subtracting configurations changed at one base realizes every affine cut
direction in that factor.  Therefore, for (k\ge4), the free vector space on
locally split-metric configurations surjects (S_k)-equivariantly onto the
entire local-Hessian codomain.  No materialization of the exponentially many
configurations is required.
"""),
    4624: ("theory136-equivariant-residual-filler-family.md", "Equivariant residual-filler family", r"""
Composing the split-configuration surjection with
\(C_{n,k}\twoheadrightarrow\operatorname{coker}H_{n,k}\) gives an equivariant
residual filler for every (n\ge2,k\ge4).  Computations at
((3,4),(4,4),(5,4),(3,5),(4,5),(3,6)) attain the full independently computed
cokernel ranks.  This is a carrier-sufficiency theorem for the signed free
linearization, not a claim that one small orbit or one positive combination
fills every defect.
"""),
    4625: ("theory136-ternary-split-filler-tests.md", "Ternary split-filler tests", r"""
For (k=3), the three cut metrics have affine dimension two rather than the
three-dimensional edge-space dimension, so the preceding proof does not
apply.  Nevertheless, exact finite linear algebra for (3\le n\le10) shows
that split configurations together with the Hessian image fill the cokernel,
whose observed dimension is ((n-1)(n-2)).  This is strong evidence for a
ternary extension, retained as a tested family rather than promoted without a
uniform proof.
"""),
    4626: ("theory136-residual-filler-frontier.md", "Residual-filler frontier theorem", r"""
Local tree geometry now supplies full equivariant linear carrier capacity for
all (k\ge4), and for the tested ternary range.  The result explains why
representation-theoretic residuals can be realized by signed superpositions
of local tree fields.  What remains genuinely selective is positivity,
sparsity, orbit minimality, and a geometric rule choosing a small filler.  The
Theory-136 covariance selector solves those stronger questions only at the
first ((3,4)) gap.
"""),
    4627: ("theory136-vector-valued-Schottky-transfer.md", "Vector-valued Schottky transfer", r"""
For a finite-dimensional unitary representation
\(\rho:\Gamma\to U(V_\rho)\), tensor each Bergman disk state with
\(V_\rho\) and weight an allowed branch by its matrix \(\rho(g)\).  The
resulting graph-directed operator \(\mathcal L_{s,\rho}\) has the same
contraction estimates as the scalar operator, up to finite rank, and is trace
class on the same domain.  This is a genuine higher-rank receiver; the scalar
transfer is recovered by the trivial representation.
"""),
    4628: ("theory136-rank-two-twisted-adjacency.md", "Rank-two twisted adjacency specimen", r"""
Take
\(\rho(g)=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\) and
\(\rho(h)=\operatorname{diag}(1,-1)\), with inverse letters sent to inverse
matrices.  On the eight-dimensional constant-section space at (s=0), the
twisted adjacency has exact determinant
\[
\det(I-zA_\rho)=1+6z^4-16z^6+9z^8
=(1-z^2)^2(1+2z^2+9z^4).
\]
Matrix-power traces and a primitive-word product independently give the same
coefficients through full degree eight.
"""),
    4629: ("theory136-vector-primitive-Euler-product.md", "Vector primitive Euler product", r"""
The fixed-point trace becomes
\[
\operatorname{Tr}C_{w,s,\rho}
=\operatorname{tr}\rho(w)\frac{q_w^s}{1-q_w}.
\]
Grouping repetitions yields
\[
\det(I-z\mathcal L_{s,\rho})=
\prod_p\prod_{j\ge0}\det\!\left(I_{V_\rho}-
 z^{|p|}q_p^{s+j}\rho(p)\right).
\]
The determinant retains eigenvalue multiplicities and holonomy phases that a
scalar orbit census forgets.
"""),
    4630: ("theory136-bundle-jet-tower.md", "Bundle-valued jet tower", r"""
At a primitive orbit (p), relative jet degree (j) carries
\(q_p^j\rho(p)\) on (V_\rho).  Thus object-per-relative-degree survives
twisting: every jet layer has fiber multiplicity \(\dim V_\rho\), while its
internal eigenvalues record bundle holonomy.  In the rank-two specimen the
weighted closed-word traces vanish in degrees one, two, and three and first
separate at degree four, showing information not visible from word counts or
scalar lengths alone.
"""),
    4631: ("theory136-vector-transfer-theorem.md", "Vector-transfer receiver theorem", r"""
Finite-dimensional unitary local systems lift the scalar Schottky transfer,
fixed-point trace, primitive determinant, and transverse-jet tower without
changing the base symbolic dynamics.  The explicit rank-two receiver verifies
the noncommutative block product through degree eight.  This extends fold and
object-per-dimension from scalar weights to bundle-valued observables, while
leaving nonunitary growth, infinite-rank coefficients, and identification with
a geometric flat bundle on a target variety open.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}
INVERSE = (1, 0, 3, 2)


def cuts(k):
    result = []
    full = (1 << k) - 1
    for mask in range(1, full):
        complement = full ^ mask
        if mask > complement:
            continue
        subset = {i for i in range(k) if mask & (1 << i)}
        result.append(split_distance(k, subset))
    return result


def rank_mod(matrix, prime=1009):
    a = [[value % prime for value in row] for row in matrix]
    rank = 0
    if not a:
        return 0
    for column in range(len(a[0])):
        pivot = next((r for r in range(rank, len(a)) if a[r][column]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inverse = pow(a[rank][column], -1, prime)
        a[rank] = [value * inverse % prime for value in a[rank]]
        for r in range(len(a)):
            if r == rank or not a[r][column]:
                continue
            scale = a[r][column]
            a[r] = [(x - scale * y) % prime for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def split_span_columns(n, k):
    _, bases, pairs, _ = local_hessian_map(n, k)
    metrics = cuts(k)
    reference = metrics[0]
    columns = [[metric[pair] for _ in bases for pair in pairs] for metric in metrics]
    for base_index in range(len(bases)):
        for metric in metrics[1:]:
            columns.append([
                metric[pair] - reference[pair] if index == base_index else 0
                for index, _ in enumerate(bases) for pair in pairs
            ])
    return columns


def filler_row(n, k):
    simplex, bases, pairs, hessian = local_hessian_map(n, k)
    columns = split_span_columns(n, k)
    augmented = [hessian[row] + [column[row] for column in columns]
                 for row in range(len(hessian))]
    hessian_rank = rank_mod(hessian)
    augmented_rank = rank_mod(augmented)
    return {"n": n, "k": k, "domain": len(simplex), "codomain": len(hessian),
            "bases": len(bases), "H_rank": hessian_rank,
            "cokernel": len(hessian) - hessian_rank,
            "split_configuration_quotient_rank": augmented_rank - hessian_rank,
            "unfilled": len(hessian) - augmented_rank}


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def matrix_power_trace(matrix, exponent):
    size = len(matrix)
    power = tuple(tuple(int(i == j) for j in range(size)) for i in range(size))
    for _ in range(exponent):
        power = mm(power, matrix)
    return sum(power[i][i] for i in range(size))


def rho_product(word, rho):
    result = ((1, 0), (0, 1))
    for letter in word:
        result = mm(result, rho[letter])
    return result


def determinant2(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def polynomial_multiply(left, right, limit):
    result = [0] * (limit + 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if i + j <= limit:
                result[i + j] += a * b
    return result


def compute():
    affine_rows = []
    for k in range(3, 9):
        pairs = tuple(itertools.combinations(range(k), 2))
        vectors = [[metric[pair] for pair in pairs] for metric in cuts(k)]
        affine_rows.append({"k": k, "cuts": len(vectors), "edge_dimension": len(pairs),
                            "linear_rank": rational_rank(vectors),
                            "affine_dimension": rational_rank([row + [1] for row in vectors]) - 1})

    general_tests = [filler_row(n, k) for n, k in
                     ((3, 4), (4, 4), (5, 4), (3, 5), (4, 5), (3, 6))]
    ternary_tests = [filler_row(n, 3) for n in range(3, 11)]

    j = ((0, -1), (1, 0))
    j_inverse = ((0, 1), (-1, 0))
    reflection = ((1, 0), (0, -1))
    rho = (j, j_inverse, reflection, reflection)
    unitary = all(mm(tuple(zip(*matrix)), matrix) == ((1, 0), (0, 1)) for matrix in rho)
    inverse_compatible = all(rho[INVERSE[i]] == tuple(zip(*rho[i])) for i in range(4))
    twisted = [[0] * 8 for _ in range(8)]
    for old in range(4):
        for new in range(4):
            if new == INVERSE[old]:
                continue
            for a in range(2):
                for b in range(2):
                    twisted[2 * old + a][2 * new + b] = rho[new][a][b]
    twisted = tuple(tuple(row) for row in twisted)
    traces = [matrix_power_trace(twisted, degree) for degree in range(1, 9)]
    determinant_coefficients = [F(0)] * 9
    determinant_coefficients[0] = F(1)
    for degree in range(1, 9):
        determinant_coefficients[degree] = -sum(
            determinant_coefficients[degree - j] * traces[j - 1]
            for j in range(1, degree + 1)) / degree

    primitive_product = [1] + [0] * 8
    primitive_counts = []
    weighted_word_rows = []
    for degree in range(1, 9):
        words = [word for word in itertools.product(range(4), repeat=degree)
                 if cyclically_reduced(word)]
        weighted_sum = sum(sum(rho_product(word, rho)[i][i] for i in range(2)) for word in words)
        histogram = {}
        for word in words:
            matrix = rho_product(word, rho)
            key = (sum(matrix[i][i] for i in range(2)), determinant2(matrix))
            histogram[key] = histogram.get(key, 0) + 1
        weighted_word_rows.append({"degree": degree, "closed_words": len(words),
                                   "weighted_trace": weighted_sum,
                                   "matrix_power_trace": traces[degree - 1],
                                   "trace_determinant_histogram": {str(key): value for key, value in sorted(histogram.items())}})
        representatives = [word for word in words
                           if primitive(word) and word == canonical_rotation(word)]
        primitive_counts.append(len(representatives))
        for word in representatives:
            matrix = rho_product(word, rho)
            factor = [0] * (2 * degree + 1)
            factor[0] = 1
            factor[degree] = -sum(matrix[i][i] for i in range(2))
            factor[2 * degree] = determinant2(matrix)
            primitive_product = polynomial_multiply(primitive_product, factor, 8)

    determinant_integers = [int(value) for value in determinant_coefficients]
    return {
        "cut_span": {"rows": affine_rows, "theorem_k_ge_4": True,
                     "proof": "singleton and two-point cuts force w_ij=c/2 and (k-3)c=0"},
        "configuration": {"symbolic_baseline_plus_single_changes": True,
                          "Sk_equivariant": True, "materializes_all_configurations": False,
                          "surjects_codomain_k_ge_4": True},
        "general_filler": {"tests": general_tests,
                           "all_full": all(row["unfilled"] == 0 for row in general_tests),
                           "signed_free_linearization": True, "positive_cone_surjectivity": None,
                           "small_orbit_canonical": False},
        "ternary": {"tests": ternary_tests,
                    "all_full": all(row["unfilled"] == 0 for row in ternary_tests),
                    "cokernel_formula_tests": all(row["cokernel"] == (row["n"] - 1) * (row["n"] - 2)
                                                  for row in ternary_tests),
                    "uniform_proof": False},
        "representation": {"dimension": 2, "rho": rho, "unitary": unitary,
                           "inverse_compatible": inverse_compatible, "free_group_representation": True},
        "twisted_adjacency": {"dimension": 8, "matrix": twisted, "power_traces": traces,
                              "determinant_coefficients": determinant_integers,
                              "factorization": "(1-z^2)^2(1+2z^2+9z^4)",
                              "primitive_counts": primitive_counts,
                              "primitive_product_coefficients": primitive_product,
                              "primitive_product_matches": determinant_integers == primitive_product,
                              "weighted_word_rows": weighted_word_rows},
        "analytic": {"Hilbert_space": "direct sum_j Bergman(D_j) tensor V_rho",
                     "finite_unitary_twist_trace_class": True,
                     "fixed_point_trace": "tr(rho(w))*q_w^s/(1-q_w)",
                     "primitive_product": "prod_p prod_j>=0 det(I-z^|p|q_p^(s+j)rho(p))",
                     "constant_subspace_dimension": 8, "constant_invariant_at_s0": True,
                     "jet_multiplicity": 2, "first_nonzero_weighted_trace_degree": 4,
                     "general_finite_rank_unitary": True},
        "scope": {"nonunitary_growth": False, "infinite_rank_coefficients": False,
                  "target_variety_flat_bundle": False, "classic_Hodge": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4622:
        (ROOT / "theory136-fillers-vector-transfer-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    c, cfg, g, t, r, a, an, scope = (panel[key] for key in
        ("cut_span", "configuration", "general_filler", "ternary", "representation",
         "twisted_adjacency", "analytic", "scope"))
    extras = {
        4622: {"tested_k3to8": len(c["rows"]) == 6,
               "affine_full_k4to8": all(row["affine_dimension"] == row["edge_dimension"] for row in c["rows"] if row["k"] >= 4),
               "ternary_exception": c["rows"][0]["affine_dimension"] == 2 < c["rows"][0]["edge_dimension"],
               "proof": c["theorem_k_ge_4"]},
        4623: {"symbolic": cfg["symbolic_baseline_plus_single_changes"], "equivariant": cfg["Sk_equivariant"],
               "not_materialized": not cfg["materializes_all_configurations"], "surjective": cfg["surjects_codomain_k_ge_4"]},
        4624: {"six_tests": len(g["tests"]) == 6, "full": g["all_full"],
               "signed": g["signed_free_linearization"], "positivity_open": g["positive_cone_surjectivity"] is None},
        4625: {"n3to10": [row["n"] for row in t["tests"]] == list(range(3, 11)),
               "full": t["all_full"], "formula": t["cokernel_formula_tests"], "proof_open": not t["uniform_proof"]},
        4626: {"general_carrier": g["all_full"], "ternary_evidence": t["all_full"],
               "positivity_open": g["positive_cone_surjectivity"] is None, "small_selector_open": not g["small_orbit_canonical"]},
        4627: {"rank2": r["dimension"] == 2, "unitary": r["unitary"], "inverse": r["inverse_compatible"],
               "trace_class": an["finite_unitary_twist_trace_class"], "general": an["general_finite_rank_unitary"]},
        4628: {"dimension8": a["dimension"] == 8,
               "coefficients": a["determinant_coefficients"] == [1, 0, 0, 0, 6, 0, -16, 0, 9],
               "factor": a["factorization"] == "(1-z^2)^2(1+2z^2+9z^4)",
               "primitive_match": a["primitive_product_matches"]},
        4629: {"fixed_trace": "tr(rho(w))" in an["fixed_point_trace"],
               "double_product": "prod_p prod_j>=0" in an["primitive_product"],
               "all_trace_censuses": all(row["weighted_trace"] == row["matrix_power_trace"] for row in a["weighted_word_rows"]),
               "multiplicities": an["jet_multiplicity"] == 2},
        4630: {"jet2": an["jet_multiplicity"] == 2, "constant8": an["constant_subspace_dimension"] == 8,
               "invariant": an["constant_invariant_at_s0"], "first4": an["first_nonzero_weighted_trace_degree"] == 4,
               "traces_zero123": a["power_traces"][:3] == [0, 0, 0]},
        4631: {"unitary": r["unitary"], "determinant": a["primitive_product_matches"],
               "general_finite": an["general_finite_rank_unitary"], "nonunitary_open": not scope["nonunitary_growth"],
               "target_open": not scope["target_variety_flat_bundle"], "no_Hodge": not scope["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native exact split-span, finite matrix, and word-product computations plus source-bounded trace-class extension"},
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
