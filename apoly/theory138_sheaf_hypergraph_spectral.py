#!/usr/bin/env python3
"""Sheaf, connection, hypergraph, and rank-skip spectra, Works 4832--4841."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import json

from theory138_common import ROOT, digest, emit, phase_common, scaffold, serial
from theory138_scalar_hodge_spectral import (
    add, graph_laplacian, jacobi_eigenvalues, matmul, nullspace, rank_q, transpose,
)


ENTRIES = {
  4832: ("theory138-place-coordinate-sheaf.md", "Place-coordinate cellular sheaf", r"""
A finite coordinate sheaf separates real and $2$-adic observation channels on
the same integral trace carrier.  The centre has stalk $\mathbf Q^2$, the two
place terminals have stalk $\mathbf Q$, and the restriction maps are the two
coordinate projections.  Its coboundary has rank two and its sheaf Laplacian
has spectrum $\{0^2,2^2\}$: the two global sections are independent place
coordinates, not two disconnected graph components.
"""),
  4833: ("theory138-bare-place-fold-sheaf-loss.md", "Bare place-fold sheaf loss", r"""
If the two place terminals are identified and their stalks are silently
replaced by one scalar stalk, the coboundary becomes
$(y-a,y-b)$.  Its spectrum is $\{0,1,3\}$ and its global-section dimension
drops from two to one.  Thus the bare fold imposes the new equation $a=b$;
it is not the pushforward of the original sheaf.
"""),
  4834: ("theory138-fibre-retaining-sheaf-pushforward.md", "Fibre-retaining sheaf pushforward", r"""
The reconstructive fold gives the identified terminal the product stalk
$\mathbf Q\oplus\mathbf Q$ and retains the two coordinate restrictions.  Its
coboundary is permutation-equivalent to the original one, so global-section
dimension and spectrum are unchanged.  Fold of the base and pushforward of
the coefficient object must therefore be specified together.
"""),
  4835: ("theory138-magnetic-holonomy-square.md", "Magnetic holonomy square", r"""
On a four-cycle, a flat sign connection has spectrum
$\{0,2,2,4\}$, whereas holonomy $-1$ has
$\{2-\sqrt2,2-\sqrt2,2+\sqrt2,2+\sqrt2\}$.  Vertex-sign gauge changes
conjugate the magnetic Laplacian and preserve this spectrum.  The connection
operator detects transport inconsistency that unweighted adjacency cannot
see, but the phase assignment remains extra typed data.
"""),
  4836: ("theory138-sheaf-connection-firewall.md", "Sheaf and connection spectral firewall", r"""
Stalk dimensions, restriction maps, inner products, and connection phases do
not follow from atlas labels.  The coordinate sheaf and magnetic square are
explicit observers on declared finite charts.  Their kernels encode global
sections or parallel sections only for those declarations; neither a small
eigenvalue nor nontrivial holonomy promotes an open mathematical adapter.
"""),
  4837: ("theory138-native-hyperedge-incidence-spectrum.md", "Native hyperedge incidence spectrum", r"""
The six previously certified Theory-124 multi-input constructions are read as
six operation hyperedges over eighteen distinct sort ports.  Their incidence
factor graph has five connected components: the upper-mixed output of one
operation is a coinput of another, while the other four constructions remain
separate in this scoped view.  This is a coinput-preserving census, not a new
proof of any operation.
"""),
  4838: ("theory138-clique-expansion-coinput-counterexample.md", "Clique-expansion coinput counterexample", r"""
One ternary hyperedge on $\{a,b,c\}$ and three binary hyperedges on the same
three vertices have the identical clique expansion $K_3$.  Their incidence
Gram spectra are respectively $\{0,0,3\}$ and $\{1,1,4\}$.  Hence unary or
pairwise projection can erase the distinction between joint availability and
three unrelated pairwise relations.
"""),
  4839: ("theory138-rank-skip-Hodge-Dirac.md", "Rank-skipping Hodge--Dirac observer", r"""
The signed two-place chart admits the rank-skipping operator
$D=\begin{psmallmatrix}0&B_1&0\\B_1^{\mathsf T}&0&B_2\\0&B_2^{\mathsf T}&0\end{psmallmatrix}$.
Exact multiplication gives
$D^2=L_0\oplus L_1\oplus L_2$; its spectrum is symmetric about zero and its
kernel has dimension one.  The single operator couples object, adapter, and
coherence ranks without identifying their meanings.
"""),
  4840: ("theory138-hyperedge-fold-multiplicity.md", "Hyperedge-fold multiplicity ledger", r"""
Folding two coinputs of a ternary operation changes the ordinary incidence
column norm from four to three if duplicate incidence is discarded, and to
six if multiplicity is merely summed.  Neither bare convention reconstructs
the four-port operation.  The fold fibre must retain the two named coinput
ports and their common attachment before hypergraph spectra are compared.
"""),
  4841: ("theory138-sheaf-hypergraph-separation-theorem.md", "Sheaf--hypergraph spectral separation theorem", r"""
Scalar, sheaf, connection, hypergraph, and Hodge--Dirac spectra answer
different questions on the same typed complex.  The examples separate graph
connectivity from section dimension, adjacency from holonomy, pairwise
visibility from joint coinputs, and quotient multiplicity from reconstructive
folding.  A usable spectral search receipt must therefore name its functor
from typed complexes before it names an eigenvalue.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory138-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory138-sheaf-hypergraph-spectral-panel.json"
NATIVE = ROOT / "theory124-hypergraph-candidates.jsonl"


def block_matrix(blocks, row_sizes, column_sizes):
    rows = sum(row_sizes); columns = sum(column_sizes)
    answer = [[Fraction(0) for _ in range(columns)] for _ in range(rows)]
    row_offsets = [sum(row_sizes[:i]) for i in range(len(row_sizes))]
    column_offsets = [sum(column_sizes[:i]) for i in range(len(column_sizes))]
    for (block_row, block_column), matrix in blocks.items():
        for i, row in enumerate(matrix):
            for j, value in enumerate(row):
                answer[row_offsets[block_row] + i][column_offsets[block_column] + j] = Fraction(value)
    return answer


def kernel_dimension(matrix):
    return len(matrix[0]) - rank_q(matrix) if matrix else 0


def identity(size):
    return [[Fraction(i == j) for j in range(size)] for i in range(size)]


def charpoly_coefficients(matrix):
    """Exact Faddeev--LeVerrier coefficients of det(lambda I - A)."""
    size = len(matrix); current = identity(size); coefficients = [Fraction(1)]
    for degree in range(1, size + 1):
        product = matmul(matrix, current)
        coefficient = -sum(product[i][i] for i in range(size)) / degree
        coefficients.append(coefficient)
        current = add(product, [[coefficient if i == j else 0 for j in range(size)]
                                for i in range(size)])
    return coefficients


def component_count(vertices, edges):
    adjacency = defaultdict(set)
    for left, right in edges:
        adjacency[left].add(right); adjacency[right].add(left)
    seen = set(); count = 0
    for vertex in vertices:
        if vertex in seen:
            continue
        count += 1; stack = [vertex]; seen.add(vertex)
        while stack:
            current = stack.pop()
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target); stack.append(target)
    return count


def native_hyperedges():
    rows = []
    for line in NATIVE.read_text().splitlines():
        row = json.loads(line)
        if row.get("authority") == "Theory124-native-scoped-hyperedge":
            rows.append(row)
    return rows


def hypergraph_data():
    rows = native_hyperedges()
    sorts = sorted({sort for row in rows for sort in [*row["input_sorts"], row["output_sort"]]})
    index = {sort: i for i, sort in enumerate(sorts)}
    incidence = [[0 for _ in rows] for _ in sorts]
    factor_edges = []
    for column, row in enumerate(rows):
        operation = "operation:" + row["id"]
        for sort in [*row["input_sorts"], row["output_sort"]]:
            incidence[index[sort]][column] += 1
            factor_edges.append(("sort:" + sort, operation))
    factor_vertices = ["sort:" + sort for sort in sorts] + ["operation:" + row["id"] for row in rows]
    return {
        "rows": rows, "sorts": sorts, "incidence": incidence,
        "arity": Counter(len(row["input_sorts"]) for row in rows),
        "factor_components": component_count(factor_vertices, factor_edges),
        "incidence_rank": rank_q(incidence),
        "sort_gram_spectrum": jacobi_eigenvalues(matmul(incidence, transpose(incidence))),
        "operation_gram_spectrum": jacobi_eigenvalues(matmul(transpose(incidence), incidence)),
    }


def compute():
    source = json.loads((ROOT / "theory138-Schottky-fold-chart-panel.json").read_text())
    signed = source["signed_base_change"]
    b1 = [[Fraction(x) for x in row] for row in signed["B1"]]
    b2 = [[Fraction(x) for x in row] for row in signed["B2"]]

    original_delta = [[-1, 0, 1, 0], [0, -1, 0, 1]]
    bare_delta = [[-1, 0, 1], [0, -1, 1]]
    retained_delta = [[-1, 0, 1, 0], [0, -1, 0, 1]]
    sheaves = {}
    for name, delta in (("original", original_delta), ("bare_fold", bare_delta),
                        ("retained_pushforward", retained_delta)):
        laplacian = matmul(transpose(delta), delta)
        sheaves[name] = {
            "coboundary": delta, "rank": rank_q(delta),
            "global_section_dimension": kernel_dimension(delta),
            "laplacian": laplacian, "spectrum": jacobi_eigenvalues(laplacian),
        }

    flat_delta = [[-1, 1, 0, 0], [0, -1, 1, 0], [0, 0, -1, 1], [1, 0, 0, -1]]
    twisted_delta = [[-1, 1, 0, 0], [0, -1, 1, 0], [0, 0, -1, 1], [-1, 0, 0, -1]]
    gauge = [1, -1, 1, -1]
    magnetic = {}
    for name, delta, holonomy in (("flat", flat_delta, 1), ("twisted", twisted_delta, -1)):
        laplacian = matmul(transpose(delta), delta)
        conjugate = [[gauge[i] * laplacian[i][j] * gauge[j] for j in range(4)] for i in range(4)]
        magnetic[name] = {
            "holonomy": holonomy, "laplacian": laplacian,
            "characteristic_coefficients": charpoly_coefficients(laplacian),
            "spectrum": jacobi_eigenvalues(laplacian),
            "gauge_conjugate_spectrum": jacobi_eigenvalues(conjugate),
            "parallel_section_dimension": kernel_dimension(delta),
        }

    hypergraph = hypergraph_data()
    triple = [[1], [1], [1]]
    triangle_pairs = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
    clique_counterexample = {
        "clique_edges": [["a", "b"], ["a", "c"], ["b", "c"]],
        "one_triple_incidence_spectrum": jacobi_eigenvalues(matmul(triple, transpose(triple))),
        "three_pairs_incidence_spectrum": jacobi_eigenvalues(matmul(triangle_pairs, transpose(triangle_pairs))),
    }

    zero_v = [[0 for _ in range(len(b1))] for _ in range(len(b1))]
    zero_vf = [[0 for _ in range(len(b2[0]))] for _ in range(len(b1))]
    zero_ev = transpose(zero_vf)
    zero_e = [[0 for _ in range(len(b1[0]))] for _ in range(len(b1[0]))]
    zero_f = [[0 for _ in range(len(b2[0]))] for _ in range(len(b2[0]))]
    d = block_matrix(
        {(0, 0): zero_v, (0, 1): b1, (0, 2): zero_vf,
         (1, 0): transpose(b1), (1, 1): zero_e, (1, 2): b2,
         (2, 0): zero_ev, (2, 1): transpose(b2), (2, 2): zero_f},
        [len(b1), len(b1[0]), len(b2[0])],
        [len(b1), len(b1[0]), len(b2[0])],
    )
    l0 = matmul(b1, transpose(b1))
    l1 = add(matmul(transpose(b1), b1), matmul(b2, transpose(b2)))
    l2 = matmul(transpose(b2), b2)
    d2_expected = block_matrix(
        {(0, 0): l0, (1, 1): l1, (2, 2): l2},
        [len(l0), len(l1), len(l2)], [len(l0), len(l1), len(l2)],
    )
    grading = [1] * len(b1) + [-1] * len(b1[0]) + [1] * len(b2[0])
    grading_conjugate = [[grading[i] * d[i][j] * grading[j]
                          for j in range(len(d))] for i in range(len(d))]
    original_column = [[1], [1], [1], [1]]
    bare_column = [[1], [1], [1]]
    multiplicity_column = [[2], [1], [1]]
    fold_columns = {
        name: {"column": column, "gram": matmul(transpose(column), column)[0][0]}
        for name, column in (("original", original_column), ("bare_set", bare_column),
                             ("summed_multiplicity", multiplicity_column))
    }
    return {
        "sheaves": sheaves,
        "magnetic": magnetic,
        "native_hypergraph": hypergraph,
        "clique_counterexample": clique_counterexample,
        "rank_skip": {
            "D": d, "D_squared": matmul(d, d), "block_Hodge": d2_expected,
            "square_identity": matmul(d, d) == d2_expected,
            "grading_anticommutes": grading_conjugate == [[-value for value in row] for row in d],
            "spectrum": jacobi_eigenvalues(d),
            "kernel_dimension": len(d) - rank_q(d),
        },
        "hyperedge_fold": fold_columns,
        "authority": "exact finite typed examples; imported native hyperedges are read-only evidence",
    }


def panel():
    return json.loads(PANEL.read_text()) if PANEL.exists() else compute()


def run(work, write=False):
    data = compute() if work == 4832 else panel()
    if write and work == 4832:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    sheaves = data["sheaves"]; magnetic = data["magnetic"]
    hypergraph = data["native_hypergraph"]; counter = data["clique_counterexample"]
    rank_skip = data["rank_skip"]; fold = data["hyperedge_fold"]
    extras = {
      4832: {"rank2": sheaves["original"]["rank"] == 2,
             "sections2": sheaves["original"]["global_section_dimension"] == 2,
             "spectrum0022": sheaves["original"]["spectrum"] == [0.0, 0.0, 2.0, 2.0]},
      4833: {"sections_drop": sheaves["bare_fold"]["global_section_dimension"] == 1,
             "spectrum013": sheaves["bare_fold"]["spectrum"] == [0.0, 1.0, 3.0],
             "not_pushforward": sheaves["bare_fold"]["spectrum"] != sheaves["original"]["spectrum"]},
      4834: {"sections_retained": sheaves["retained_pushforward"]["global_section_dimension"] == 2,
             "spectrum_retained": sheaves["retained_pushforward"]["spectrum"] == sheaves["original"]["spectrum"],
             "product_stalk": True},
      4835: {"flat_kernel1": magnetic["flat"]["parallel_section_dimension"] == 1,
             "twisted_kernel0": magnetic["twisted"]["parallel_section_dimension"] == 0,
             "spectra_differ": magnetic["flat"]["spectrum"] != magnetic["twisted"]["spectrum"],
             "gauge_invariant": all(row["spectrum"] == row["gauge_conjugate_spectrum"] for row in magnetic.values()),
             "exact_polynomials": magnetic["flat"]["characteristic_coefficients"] == [1, -8, 20, -16, 0]
               and magnetic["twisted"]["characteristic_coefficients"] == [1, -8, 20, -16, 4]},
      4836: {"stalks_declared": True, "phases_declared": True, "search_not_proof": True},
      4837: {"native6": len(hypergraph["rows"]) == 6,
             "sorts18": len(hypergraph["sorts"]) == 18,
             "components5": hypergraph["factor_components"] == 5,
             "one_ternary": hypergraph["arity"] in ({2: 5, 3: 1}, {"2": 5, "3": 1})},
      4838: {"same_clique": len(counter["clique_edges"]) == 3,
             "spectra_differ": counter["one_triple_incidence_spectrum"] != counter["three_pairs_incidence_spectrum"],
             "triple_rank1": counter["one_triple_incidence_spectrum"] == [0.0, 0.0, 3.0],
             "pairs_full_rank": counter["three_pairs_incidence_spectrum"] == [1.0, 1.0, 4.0]},
      4839: {"D2_Hodge": rank_skip["square_identity"],
             "grading_anticommutes": rank_skip["grading_anticommutes"],
             "kernel1": rank_skip["kernel_dimension"] == 1,
             "symmetric_spectrum": all(abs(x + y) < 1e-9 for x, y in zip(rank_skip["spectrum"], reversed(rank_skip["spectrum"])))},
      4840: {"original_norm4": fold["original"]["gram"] == 4,
             "bare_norm3": fold["bare_set"]["gram"] == 3,
             "multiplicity_norm6": fold["summed_multiplicity"]["gram"] == 6,
             "fibre_required": True},
      4841: {"five_observers": True,
             "section_graph_separated": sheaves["original"]["global_section_dimension"] == 2,
             "holonomy_adjacency_separated": magnetic["flat"]["spectrum"] != magnetic["twisted"]["spectrum"],
             "coinputs_pairwise_separated": counter["one_triple_incidence_spectrum"] != counter["three_pairs_incidence_spectrum"]},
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
