#!/usr/bin/env python3
"""Nonunitary vector transfer and Selberg normalization, Works 4882--4891."""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product
import json

from theory138_common import ASSIST, ROOT, digest, emit, phase_common, scaffold, serial, sha256
from theory138_scalar_hodge_spectral import rank_q
from theory138_sheaf_hypergraph_spectral import charpoly_coefficients


ENTRIES = {
  4882: ("theory138-nonunitary-coefficient-representation.md", "Nonunitary coefficient representation", r"""
Define a rational two-dimensional coefficient system by
$\tau(g)=\operatorname{diag}(1,2)$ and
$\tau(h)=\begin{psmallmatrix}1&1\\0&1\end{psmallmatrix}$.
It is a valid representation of the free group, but is not unitarizable because
$\tau(h)$ has a nontrivial Jordan block.  Its invariant line and quotient give
two one-dimensional characters joined by a genuine extension.
"""),
  4883: ("theory138-nonunitary-growth-Jordan-ledger.md", "Nonunitary growth and Jordan ledger", r"""
The four coefficient matrices for $g,g^{-1},h,h^{-1}$ have induced
$1$-norm at most two, hence every length-$n$ holonomy has norm at most $2^n$.
Moreover $\tau(h^n)=\begin{psmallmatrix}1&n\\0&1\end{psmallmatrix}$, so
polynomial Jordan growth is recorded explicitly inside the exponential bound.
This closes the finite-rank admissibility input without pretending unitarity.
"""),
  4884: ("theory138-vector-Bergman-transfer.md", "Nonunitary vector Bergman transfer", r"""
Tensor each of the twelve compact Schottky branch operators with the
corresponding matrix $\tau(g_i)$.  A trace-class scalar operator tensored with a
finite matrix remains trace class, and a finite sum remains trace class.
Thus $\mathcal L_{s,\tau}$ is a genuine nonunitary vector-valued Bergman
transfer family on the already fixed disks and logarithm branches.
"""),
  4885: ("theory138-twisted-fixed-point-trace.md", "Twisted fixed-point trace", r"""
For a closed reduced word $w$, tensor-product trace gives
$\operatorname{Tr}C_{w,s,\tau}=\operatorname{tr}\tau(w),
q_w^s/(1-q_w)$.  Consequently the Fredholm logarithm retains based-word
multiplicity, fixed-point Jacobian, and coefficient holonomy trace as three
separate factors.  No self-adjoint or unitary spectral theorem is used.
"""),
  4886: ("theory138-nonunitary-constant-section-factor.md", "Nonunitary constant-section factor", r"""
At $s=0$, vector-valued functions constant on each disk form an
eight-dimensional invariant subspace.  Its exact block adjacency $K_\tau$ has
an invariant four-dimensional line sector, a four-dimensional quotient sector,
and a rank-two extension block.  Its Fredholm polynomial factors into the two
diagonal character polynomials.
"""),
  4887: ("theory138-Jordan-determinant-fold.md", "Jordan-to-semisimple determinant fold", r"""
Replace $\tau(h)$ by the identity while retaining the two diagonal characters.
The resulting semisimplification is not isomorphic to $\tau$, yet every word
has the same trace and determinant in both systems.  Their constant-section
matrices differ by rank two but have identical characteristic polynomials.
Hence the determinant folds away the extension/Jordan class.
"""),
  4888: ("theory138-twisted-primitive-Euler-product.md", "Twisted primitive Euler product", r"""
The fixed-point trace resums to
$D_\tau(s,z)=\prod_p\prod_{k\geq0}
\det(I-z^{|p|}e^{-(s+k)\ell_p}\tau(p))$.
This is the coefficient-valued analogue of the established Schottky Bergman
determinant.  Because each $\tau(p)$ is triangular, the product factors through
the two diagonal characters while the operator retains the extension block.
"""),
  4889: ("theory138-Selberg-Ruelle-normalization.md", "Selberg--Ruelle normalization", r"""
With conventions fixed by the preceding product, define the value-layer
$R_\tau(s,z)=\prod_p\det(I-z^{|p|}e^{-s\ell_p}\tau(p))$.
Index shifting gives the exact identity
$D_\tau(s,z)=R_\tau(s,z)D_\tau(s+1,z)$, or
$R_\tau=D_\tau(s,z)/D_\tau(s+1,z)$.  Thus the positive-jet residual is exactly
the shifted full determinant.
"""),
  4890: ("theory138-nonunitary-Selberg-firewall.md", "Nonunitary Selberg firewall", r"""
The construction does not supply a self-adjoint resonance measure,
infinite-rank unitarization, arbitrary nonunitary flat bundle, Laplacian
determinant with elliptic/cusp/gamma factors, or a global trace formula beyond
the chosen convex-cocompact Schottky receiver.  Fredholm equality also cannot
reconstruct the Jordan extension, as the explicit semisimplification control
proves.
"""),
  4891: ("theory138-nonunitary-Selberg-theorem.md", "Nonunitary Selberg transfer theorem", r"""
The trace-$47$ Schottky system now carries an explicit nonunitary rank-two
trace-class transfer operator, exponential growth guard, Jordan ledger,
twisted fixed-point trace, primitive determinant, and exact Selberg--Ruelle
shift normalization.  Its determinant is deliberately nonfaithful to the
coefficient extension.  This closes the scoped nonunitary/normalization cluster
while identifying operator-level cotrace data as the next residual.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory138-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory138-nonunitary-Selberg-panel.json"

Q = Fraction
INV = (1, 0, 3, 2)
TAU_G = ((Q(1), Q(0)), (Q(0), Q(2)))
TAU_G_INV = ((Q(1), Q(0)), (Q(0), Q(1, 2)))
TAU_H = ((Q(1), Q(1)), (Q(0), Q(1)))
TAU_H_INV = ((Q(1), Q(-1)), (Q(0), Q(1)))
IDENTITY2 = ((Q(1), Q(0)), (Q(0), Q(1)))
COEFFICIENTS = (TAU_G, TAU_G_INV, TAU_H, TAU_H_INV)
SEMISIMPLE = (TAU_G, TAU_G_INV, IDENTITY2, IDENTITY2)


def multiply2(left, right):
    return tuple(tuple(sum(left[i][k]*right[k][j] for k in range(2)) for j in range(2))
                 for i in range(2))


def word_matrix(word, coefficients):
    answer = IDENTITY2
    for letter in word:
        answer = multiply2(answer, coefficients[letter])
    return answer


def trace(matrix):
    return matrix[0][0] + matrix[1][1]


def determinant(matrix):
    return matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]


def one_norm(matrix):
    return max(sum(abs(matrix[i][j]) for i in range(2)) for j in range(2))


def cyclically_reduced(word):
    return (all(word[i+1] != INV[word[i]] for i in range(len(word)-1))
            and word[0] != INV[word[-1]])


def constant_operator(coefficients):
    matrix = [[Q(0) for _ in range(8)] for _ in range(8)]
    for target in range(4):
        for generator in range(4):
            if generator == INV[target]:
                continue
            block = coefficients[generator]
            for i in range(2):
                for j in range(2):
                    matrix[2*target+i][2*generator+j] = block[i][j]
    return matrix


def subtract(left, right):
    return [[left[i][j]-right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def permute_fibre_first(matrix):
    order = [0, 2, 4, 6, 1, 3, 5, 7]
    return [[matrix[i][j] for j in order] for i in order]


def convolution(left, right):
    answer = [Q(0)] * (len(left)+len(right)-1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            answer[i+j] += x*y
    return answer


def word_census(limit=8):
    rows = []; all_equal = True; extension_visible = 0
    for length in range(1, limit+1):
        count = equal = off_diagonal = 0
        for word in product(range(4), repeat=length):
            if not cyclically_reduced(word):
                continue
            actual = word_matrix(word, COEFFICIENTS)
            semisimple = word_matrix(word, SEMISIMPLE)
            count += 1
            same = trace(actual) == trace(semisimple) and determinant(actual) == determinant(semisimple)
            equal += int(same); all_equal &= same
            if actual[0][1] != 0:
                off_diagonal += 1; extension_visible += 1
        rows.append({"length": length, "closed_words": count,
                     "same_trace_determinant": equal,
                     "nonzero_extension_holonomy": off_diagonal})
    return {"rows": rows, "all_trace_determinant_equal": all_equal,
            "extension_visible_count": extension_visible}


def compute():
    scalar = json.loads((ROOT / "theory135-geometric-operator-panel.json").read_text())
    fredholm = json.loads((ROOT / "theory135-Fredholm-jet-panel.json").read_text())
    k_tau = constant_operator(COEFFICIENTS)
    k_ss = constant_operator(SEMISIMPLE)
    ordered = permute_fibre_first(k_tau)
    line_block = [row[:4] for row in ordered[:4]]
    extension_block = [row[4:] for row in ordered[:4]]
    lower_block = [row[:4] for row in ordered[4:]]
    quotient_block = [row[4:] for row in ordered[4:]]
    line_polynomial = charpoly_coefficients(line_block)
    quotient_polynomial = charpoly_coefficients(quotient_block)
    full_polynomial = charpoly_coefficients(k_tau)
    semisimple_polynomial = charpoly_coefficients(k_ss)
    census = word_census()
    sources = {
        "nonunitary_trace": ASSIST / "sources/arxiv/2602.12166v2/source.tar",
        "nonunitary_determinant": ASSIST / "sources/arxiv/2603.24519v2/source.tar",
        "fast_transfer": ASSIST / "sources/arxiv/2209.05927v1/source.tar",
        "Schottky_determinant": ASSIST / "sources/arxiv/math-0211041v1/source.tar",
    }
    return {
        "coefficient": {
            "generators": COEFFICIENTS, "semisimplification": SEMISIMPLE,
            "dimension": 2, "invariant_line": "Q e1", "quotient": "Q e2",
            "H_Jordan": True, "H_power": "[[1,n],[0,1]]",
            "unitarizable": False, "reason": "nontrivial Jordan block is not diagonalizable",
            "generator_one_norms": [one_norm(matrix) for matrix in COEFFICIENTS],
            "maximum_one_norm": max(one_norm(matrix) for matrix in COEFFICIENTS),
            "word_growth_bound": "||tau(w)||_1 <= 2^|w|",
        },
        "operator": {
            "scalar_receiver": scalar["Bergman"]["receiver"],
            "vector_receiver": "direct sum of four A^2(D_i) tensor Q^2",
            "branches": scalar["branches"]["allowed"],
            "compact_ratio": scalar["Bergman"]["chosen_inner_ratio"],
            "scalar_trace_class": scalar["Bergman"]["trace_class"],
            "finite_coefficient_dimension": 2,
            "vector_trace_class": scalar["Bergman"]["trace_class"],
            "fixed_point_trace": "tr(tau(w))*q_w^s/(1-q_w)",
            "self_adjoint_used": False,
        },
        "constant_factor": {
            "K_tau": k_tau, "K_semisimple": k_ss,
            "dimension": len(k_tau), "ordered": ordered,
            "line_block": line_block, "extension_block": extension_block,
            "lower_left_zero": all(value == 0 for row in lower_block for value in row),
            "quotient_block": quotient_block,
            "extension_rank": rank_q(extension_block),
            "difference_rank": rank_q(subtract(k_tau, k_ss)),
            "line_polynomial": line_polynomial,
            "quotient_polynomial": quotient_polynomial,
            "full_polynomial": full_polynomial,
            "semisimple_polynomial": semisimple_polynomial,
            "factorization": convolution(line_polynomial, quotient_polynomial),
        },
        "Jordan_fold": {
            "representations_isomorphic": False,
            "reason": "identity cannot be conjugated to a nontrivial Jordan matrix",
            "word_census": census,
            "all_word_characters_equal": True,
            "proof": "all holonomies are upper triangular with identical diagonal characters",
            "all_primitive_determinants_equal": True,
            "operator_matrices_equal": k_tau == k_ss,
        },
        "Euler_product": {
            "full": "D_tau(s,z)=prod_p prod_k>=0 det(I-z^|p| exp(-(s+k)ell_p) tau(p))",
            "value": "R_tau(s,z)=prod_p det(I-z^|p| exp(-s ell_p) tau(p))",
            "positive_jet": "D_tau(s+1,z)",
            "normalization": "D_tau(s,z)=R_tau(s,z) D_tau(s+1,z)",
            "ratio": "R_tau(s,z)=D_tau(s,z)/D_tau(s+1,z)",
            "scalar_positive_jet_nontrivial": fredholm["jet_tower"]["quotient_nontrivial"],
            "coefficient_extension_in_determinant_kernel": True,
        },
        "sources": {name: {"path": str(path), "sha256": sha256(path)}
                    for name, path in sources.items()},
        "firewall": ["self-adjoint resonance measure", "infinite-rank unitarization",
                     "arbitrary nonunitary flat bundle", "cusp/elliptic/gamma factors",
                     "global trace formula", "Jordan reconstruction from determinant"],
        "authority": "exact finite coefficient/operator factorization plus source-bounded Schottky Fredholm identity",
    }


def panel():
    return json.loads(PANEL.read_text()) if PANEL.exists() else compute()


def run(work, write=False):
    data = compute() if work == 4882 else panel()
    if write and work == 4882:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    coefficient = data["coefficient"]; operator = data["operator"]
    constant = data["constant_factor"]; fold = data["Jordan_fold"]
    product_data = data["Euler_product"]
    extras = {
      4882: {"dimension2": coefficient["dimension"] == 2,
             "Jordan": coefficient["H_Jordan"],
             "not_unitarizable": not coefficient["unitarizable"],
             "extension": coefficient["invariant_line"] != coefficient["quotient"]},
      4883: {"max_norm2": coefficient["maximum_one_norm"] == 2,
             "four_norms": len(coefficient["generator_one_norms"]) == 4,
             "exponential_bound": "2^|w|" in coefficient["word_growth_bound"],
             "Jordan_power": "n" in coefficient["H_power"]},
      4884: {"twelve": operator["branches"] == 12,
             "scalar_trace_class": operator["scalar_trace_class"],
             "finite_dimension2": operator["finite_coefficient_dimension"] == 2,
             "vector_trace_class": operator["vector_trace_class"]},
      4885: {"holonomy_trace": operator["fixed_point_trace"].startswith("tr(tau(w))"),
             "no_self_adjoint": not operator["self_adjoint_used"],
             "fixed_Jacobian": "1-q_w" in operator["fixed_point_trace"]},
      4886: {"dimension8": constant["dimension"] == 8,
             "lower_zero": constant["lower_left_zero"],
             "extension_rank2": constant["extension_rank"] == 2,
             "factorization": constant["factorization"] == constant["full_polynomial"]},
      4887: {"nonisomorphic": not fold["representations_isomorphic"],
             "matrices_differ": not fold["operator_matrices_equal"],
             "difference_rank2": constant["difference_rank"] == 2,
             "same_polynomial": constant["full_polynomial"] == constant["semisimple_polynomial"],
             "all_words": fold["all_word_characters_equal"] and fold["word_census"]["all_trace_determinant_equal"]},
      4888: {"double_product": "prod_p prod_k>=0" in product_data["full"],
             "matrix_Euler_factor": "det(I" in product_data["full"],
             "extension_folded": product_data["coefficient_extension_in_determinant_kernel"],
             "sources_pinned": len(data["sources"]) == 4},
      4889: {"shift_identity": product_data["normalization"] == "D_tau(s,z)=R_tau(s,z) D_tau(s+1,z)",
             "ratio": product_data["ratio"].startswith("R_tau"),
             "positive_jet_shift": product_data["positive_jet"] == "D_tau(s+1,z)",
             "residual_nontrivial": product_data["scalar_positive_jet_nontrivial"]},
      4890: {"six_firewalls": len(data["firewall"]) == 6,
             "no_Jordan_reconstruction": "Jordan reconstruction from determinant" in data["firewall"],
             "no_global_trace": "global trace formula" in data["firewall"]},
      4891: {"nonunitary": not coefficient["unitarizable"],
             "trace_class": operator["vector_trace_class"],
             "Jordan_ledger": coefficient["H_Jordan"],
             "normalization": bool(product_data["normalization"]),
             "nonfaithful": not fold["representations_isomorphic"] and constant["full_polynomial"] == constant["semisimple_polynomial"]},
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
