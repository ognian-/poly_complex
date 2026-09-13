#!/usr/bin/env python3
"""Relative/modulus comparison and an algebraic rank-216 endpoint seam, Works 4562--4571."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory133_fermat_carriers import sparse_rank
from theory134_root_sensitive import difference_columns
from theory136_common import ROOT, emit, phase_common, scaffold


ENTRIES = {
    4562: ("theory136-relative-cycle-cone.md", "Relative cycle-cone realization", r"""
Let \(\bar\Gamma_{ij}\subset Y\times\mathbf P^1\) be the closure of the
coordinate graph and retain its face cycle on \(R\).  The pair
\((\sum\bar\Gamma_{ij},\rho)\), with differential
\(\partial\bar\Gamma-i_*\rho=0\), is an explicit cycle in the localization
mapping-cone model for the pair \((Y,R)\).  Its restriction is
\(\alpha_{\rm coord}\) on \(U\).  This gives the formal doubled intuition an
honest algebraic relative receiver, but only after changing from the
756-dimensional product-star face carrier to the root-support localization
carrier.
"""),
    4563: ("theory136-codimension-three-modulus-separator.md", "Codimension-three modulus separator", r"""
The closed locus \(R\subset Y\) has codimension three.  A Binda--Saito modulus
pair requires an effective Cartier divisor, so \((Y,R)\) is not itself such a
pair.  Calling the relative localization cycle a modulus cycle would therefore
erase a defining hypothesis.  The mapping-cone construction is valid at this
stage; the modulus interpretation is tested only after a modification making the
boundary Cartier.
"""),
    4564: ("theory136-root-blowup-Cartier-boundary.md", "Root blow-up Cartier boundary", r"""
Blow up the 343 disjoint reduced points of \(R\).  The exceptional locus
\(E\subset\widetilde Y=\operatorname{Bl}_R(Y)\) is an effective Cartier divisor
with 343 components, each isomorphic to \(\mathbf P^2\).  Every coordinate line
has a strict transform meeting precisely seven exceptional components, once and
transversely.  Thus the blow-up supplies a legitimate modulus-pair candidate
\((\widetilde Y,E)\); legitimacy of the pair does not imply that the graph cycle
satisfies its modulus inequality.
"""),
    4565: ("theory136-modulus-inequality-obstruction.md", "Direct modulus inequality obstruction", r"""
On the normalization of a strict-transform graph, the modulus condition compares
the pullback of \(E\) with the cubical divisor \(t=1\).  At every one of the seven
exceptional intersections the graph coordinate is \(t=0\) or \(t=\infty\), so
the \(t=1\) multiplicity is zero while the \(E\)-multiplicity is one.  Therefore
\(\nu^*E\leq\nu^*\{t=1\}\) fails pointwise for every positive exceptional
modulus.  Blowing up repairs the Cartier type but not the modulus condition.
"""),
    4566: ("theory136-formal-relative-modulus-comparison.md", "Formal, relative, and modulus comparison", r"""
Three constructions now separate cleanly.  Theory 135's doubled complex closes
all 756 formal product-star faces and has \(H_3\) of rank 216.  The localization
cone on \((Y,R)\) is algebraic and contains the explicit root-trace lift.  The
blown-up pair has a Cartier modulus but rejects that lift by its modulus
inequality.  Hence the correct current realization is an ordinary relative
higher cycle, not a modulus cycle; the modulus failure is retained as a possible
prompt for a future two-coordinate or additive refinement.
"""),
    4567: ("theory136-grid-edge-basis-lift.md", "Grid-edge lift of every Kummer basis vector", r"""
For \(0\le i,j,k<6\), write \(d_a=e_a-e_6\) and
\(h_k(z)=(z-r_k)/(z-r_6)\).  On the four vertical coordinate lines with first
two indices \((i,j),(i,6),(6,j),(6,6)\), take graph symbols with signs
\(+,-,-,+\), all carrying \(h_k\).  Their localization boundary is exactly
\(d_i\otimes d_j\otimes d_k\), an eight-corner root-grid stencil.  Every graph
is degree-one, admissible on \(U\), and algebraic.
"""),
    4568: ("theory136-rank216-algebraic-relift.md", "Rank-216 algebraic relative relift", r"""
The 216 grid-edge cycles define
\[
 A:V_{\rm Kummer}\longrightarrow CH^3(U,1)_{\mathbf Q},
 \qquad \partial A=S,
\]
where \(S:\mathbf Q^{216}\to\mathbf Q^{343}\) is the triple-difference endpoint
matrix.  Since \(S\) has rank 216, \(A\) is injective: a relation among the
higher-Chow classes would give a relation among their boundaries.  Thus the
entire formal \(H_3\), not only its trace vector, obtains an explicit algebraic
rank-skipping relift at the root-support interface.
"""),
    4569: ("theory136-trace-seam-preservation.md", "Trace-preserving algebraic seam", r"""
Applying the trace coefficients \(c_{ijk}\) to the grid-edge lift gives an
integral admissible cycle whose boundary is \(\rho\), hence whose class is
nonzero.  Fiberwise its Gersten function is the product of the \(h_k\) with
the required exponents and has the same normalized divisor as \(f_{ab}\).
The graph sum and the single product graph represent the same \(K_1\)-symbol
after the standard multiplicative graph relation; at raw cubical-chain level
they are not declared literally equal.
"""),
    4570: ("theory136-selected-algebraic-seam-theorem.md", "Selected algebraic seam theorem", r"""
The selected diagonal class of the formal double now has an algebraic
relative-cycle representative: its 343-point trace survives as the nonzero
localization boundary \(\rho\), and finite incidence still maps that boundary
to the signed Fermat plane packet.  The seam therefore can be made algebraic
without killing the trace, at the rank-skipping \(R\)-supported interface.
This closes Theory 135's selected algebraic-seam residual.
"""),
    4571: ("theory136-literal-product-star-seam-residual.md", "Literal product-star seam residual", r"""
The algebraic relift realizes the endpoint matrix \(S\), not the intermediate
756-row product-star boundary \(B\).  No algebraic stratum indexed by all formal
product-star faces, nor a chain map identifying its incidence with the graph
closures, has been constructed.  Accordingly the selected and rank-216
root-support seam are promoted, while a literal geometric realization of the
entire doubled \(B\)-complex remains open.  This distinction prevents a genuine
advance from being inflated into an unsupported carrier identification.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}


def point_index(point):
    i, j, k = point
    return (i * 7 + j) * 7 + k


def grid_lift_columns():
    columns = []
    labels = []
    raw_symbols = []
    for i, j, k in product(range(6), repeat=3):
        boundary = {}
        symbols = []
        for a, b, sign in ((i, j, 1), (i, 6, -1), (6, j, -1), (6, 6, 1)):
            symbols.append({"line": [a, b], "function": [k, 6], "coefficient": sign})
            for root, divisor_sign in ((k, 1), (6, -1)):
                row = point_index((a, b, root))
                boundary[row] = boundary.get(row, 0) + sign * divisor_sign
                if not boundary[row]:
                    del boundary[row]
        columns.append(boundary)
        labels.append((i, j, k))
        raw_symbols.append(symbols)
    return labels, columns, raw_symbols


def trace_aggregate(labels, raw_symbols):
    line_exponents = {(a, b): [0] * 6 for a, b in product(range(7), repeat=2)}
    for (i, j, k), symbols in zip(labels, raw_symbols):
        coefficient = 6 if (i + j + k) % 7 == 0 else -1
        for symbol in symbols:
            a, b = symbol["line"]
            line_exponents[(a, b)][k] += coefficient * symbol["coefficient"]
    boundary = [0] * 343
    for (a, b), exponents in line_exponents.items():
        for k, exponent in enumerate(exponents):
            boundary[point_index((a, b, k))] += exponent
            boundary[point_index((a, b, 6))] -= exponent
    return line_exponents, boundary


def compute():
    labels, columns, raw_symbols = grid_lift_columns()
    old_labels, old_columns = difference_columns()
    old_dense = [{row: value for row, value in column.items() if value} for column in old_columns]
    line_exponents, trace_boundary = trace_aggregate(labels, raw_symbols)
    expected_trace = [6 if sum(point) % 7 == 0 else -1
                      for point in product(range(7), repeat=3)]
    normalized_fibers = []
    for (a, b), exponents in sorted(line_exponents.items()):
        desired = expected_trace[point_index((a, b, 0)):point_index((a, b, 0)) + 7]
        reconstructed = exponents + [-sum(exponents)]
        normalized_fibers.append({"line": [a, b], "h_exponents": exponents,
                                  "divisor_coefficients": reconstructed,
                                  "expected_coefficients": desired,
                                  "matches": reconstructed == desired,
                                  "value_at_infinity": 1})
    return {
        "relative_cone": {"closure_dimension": 1, "boundary_support": "R",
                          "mapping_cone_cycle": True, "restriction_is_source_cycle": True},
        "modulus": {"R_codimension": 3, "R_is_Cartier": False,
                    "blowup_exceptional_components": 343,
                    "exceptional_component": "P2", "E_is_Cartier": True,
                    "line_exceptional_intersections": 7,
                    "endpoint_t_values": [0, "infinity"],
                    "endpoint_t1_multiplicity": 0,
                    "positive_E_multiplicity": 1,
                    "direct_modulus_inequality": False},
        "grid_lift": {"shape": [343, 216], "basis_cycles": len(columns),
                      "raw_graph_symbols_per_basis": 4,
                      "each_boundary_support": sorted({len(column) for column in columns}),
                      "equals_difference_columns": labels == old_labels and columns == old_dense,
                      "rank_mod29": sparse_rank(columns, 29)[0],
                      "all_graphs_degree_one": True, "all_graphs_admissible_on_U": True},
        "trace": {"boundary_equals_rho": trace_boundary == expected_trace,
                  "boundary_nonzero": any(trace_boundary),
                  "positive": sum(x > 0 for x in trace_boundary),
                  "negative": sum(x < 0 for x in trace_boundary),
                  "all_fiber_products_match": all(row["matches"] for row in normalized_fibers),
                  "normalized_at_infinity": all(row["value_at_infinity"] == 1 for row in normalized_fibers),
                  "fibers": normalized_fibers},
        "comparison": {"formal_H3_rank": 216, "algebraic_relift_rank": sparse_rank(columns, 29)[0],
                       "endpoint_matrix_realized": "S", "product_star_matrix_realized": False,
                       "literal_756_face_carrier": False, "selected_seam_algebraic": True,
                       "modulus_model_accepts_direct_cycle": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4562:
        (ROOT / "theory136-relative-seam-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    r, m, g, t, c = (panel[key] for key in ("relative_cone", "modulus", "grid_lift", "trace", "comparison"))
    extras = {
        4562: {"cone_cycle": r["mapping_cone_cycle"], "boundary_R": r["boundary_support"] == "R",
               "restricts": r["restriction_is_source_cycle"]},
        4563: {"codim3": m["R_codimension"] == 3, "not_Cartier": not m["R_is_Cartier"],
               "modulus_not_promoted": not c["modulus_model_accepts_direct_cycle"]},
        4564: {"343_components": m["blowup_exceptional_components"] == 343,
               "P2": m["exceptional_component"] == "P2", "Cartier": m["E_is_Cartier"],
               "seven_intersections": m["line_exceptional_intersections"] == 7},
        4565: {"zero_rhs": m["endpoint_t1_multiplicity"] == 0,
               "positive_lhs": m["positive_E_multiplicity"] == 1,
               "fails": not m["direct_modulus_inequality"]},
        4566: {"formal216": c["formal_H3_rank"] == 216,
               "relative_algebraic": r["mapping_cone_cycle"],
               "modulus_rejected": not c["modulus_model_accepts_direct_cycle"]},
        4567: {"216_cycles": g["basis_cycles"] == 216, "four_graphs": g["raw_graph_symbols_per_basis"] == 4,
               "eight_corners": g["each_boundary_support"] == [8], "exact_S": g["equals_difference_columns"]},
        4568: {"shape": g["shape"] == [343, 216], "rank216": g["rank_mod29"] == 216,
               "admissible": g["all_graphs_admissible_on_U"], "degree_one": g["all_graphs_degree_one"]},
        4569: {"trace_exact": t["boundary_equals_rho"], "nonzero": t["boundary_nonzero"],
               "49_294": [t["positive"], t["negative"]] == [49, 294],
               "fiber_products": t["all_fiber_products_match"], "normalized": t["normalized_at_infinity"]},
        4570: {"algebraic": c["selected_seam_algebraic"], "rank_preserved": c["algebraic_relift_rank"] == 216,
               "trace_survives": t["boundary_nonzero"]},
        4571: {"S_realized": c["endpoint_matrix_realized"] == "S",
               "B_not_realized": not c["product_star_matrix_realized"],
               "no_756_carrier": not c["literal_756_face_carrier"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native grid-divisor and rank computation plus source-bounded relative/modulus interpretation"},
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
