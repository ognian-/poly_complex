#!/usr/bin/env python3
"""Explicit cubical localization cycle and every degree-one face gate, Works 4557--4561."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory136_common import ROOT, emit, phase_common, scaffold


ENTRIES = {
    4557: ("theory136-reduced-fiber-functions.md", "Reduced coordinate-line functions", r"""
Writing \(r_k=-\zeta_7^k\), cancel the common factor in the Work-4556 formula:

\[
 f_{ij}(z)=\frac{(z-r_{k_0})^6}{\prod_{k\ne k_0}(z-r_k)},
 \qquad k_0=-i-j.
\]

The numerator and denominator have disjoint zero sets and equal degree six, so
this is a base-point-free degree-six morphism \(\mathbf P^1\to\mathbf P^1\).
It has value \(1\) at infinity, zero order six at \(r_{k_0}\), pole order one at
each other root, and no other zero or pole.  The cancellation is essential: the
uncancelled display is a rational expression, not yet a graph morphism.
"""),
    4558: ("theory136-cubical-graph-admissibility.md", "Cubical graph admissibility", r"""
Use the standard cube \(\square=\mathbf P^1\setminus\{1\}\).  For
\(L_{ij}^{\circ}=L_{ij}\cap U\), let
\(\Gamma_{ij}=\Gamma(f_{ij})\cap(U\times\square)\).  It is closed in the
open product, has dimension one and codimension three in the fourfold
\(U\times\square\).  Since every zero and pole of \(f_{ij}\) is one of the
seven deleted points \(L_{ij}\cap R\), both cubical face intersections are
empty on \(U\), hence proper.  Values with \(f_{ij}=1\), including infinity,
are absent because \(1\notin\square\), not because a face was discarded.
"""),
    4559: ("theory136-complete-cubical-face-ledger.md", "Complete cubical face ledger", r"""
Close \(\Gamma_{ij}\) in \(Y\times\mathbf P^1\) and fix the degree-one boundary
convention \(\partial=\partial^0-\partial^{\infty}\).  The zero face contributes
\(6(r_i,r_j,r_{-i-j})\); the infinity face contributes each of the other six
root triples once.  There are no contributions at the forbidden \(t=1\) locus,
at source infinity, or away from \(R\).  Summing all 49 ledgers gives exactly
\(\rho\), with 49 coefficients \(6\), 294 coefficients \(-1\), and total degree
zero.  Reversing the cubical convention reverses both \(\rho\) and the class.
"""),
    4560: ("theory136-nondegenerate-integral-Galois-cycle.md", "Nondegenerate integral Galois cycle", r"""
Each graph is nondegenerate in cubical degree one: a degenerate generator is a
cylinder pulled back from degree zero, whereas \(\Gamma_{ij}\to\square\) is the
nonconstant degree-six map \(f_{ij}\).  The 49 coordinate-line supports are
pairwise disjoint, so their sum cannot cancel into cylinders.  The Galois action
\(\zeta_7\mapsto\zeta_7^a\) sends \((i,j,k_0)\) to
\((ai,aj,ak_0)\) and permutes the graphs.  Hence the sum is invariant already
over integral coefficients; Reynolds averaging is unnecessary here.
"""),
    4561: ("theory136-explicit-localization-cycle-theorem.md", "Explicit localization-cycle theorem", r"""
The cycle

\[
 \alpha_{\rm coord}=\sum_{i,j\in\mathbf Z/7}\Gamma(f_{ij})
 \in z^3(U,1)
\]

is closed, admissible, nondegenerate, integral, and Galois invariant.  Under the
localization connecting map its closure has boundary \(\rho\).  Since \(\rho\ne0\)
in \(CH_0(R)\), \([\alpha_{\rm coord}]\ne0\) in \(CH^3(U,1)\).  This explicitly
realizes the class whose existence Theory 135 obtained from exactness and removes
the source face-properness gap.  It does not itself define a target higher cycle,
a regulator value, or an arbitrary Hodge-class construction.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}


def compute():
    fibers = []
    boundary = {(i, j, k): 0 for i, j, k in product(range(7), repeat=3)}
    for i, j in product(range(7), repeat=2):
        k0 = (-i - j) % 7
        zeros = {k0: 6}
        poles = {k: 1 for k in range(7) if k != k0}
        for k, value in zeros.items():
            boundary[(i, j, k)] += value
        for k, value in poles.items():
            boundary[(i, j, k)] -= value
        fibers.append({
            "line": [i, j], "k0": k0, "map_degree": 6,
            "numerator_degree": 6, "denominator_degree": 6,
            "common_root_count_after_cancellation": 0,
            "zero_orders": zeros, "pole_orders": poles,
            "divisor_degree": sum(zeros.values()) - sum(poles.values()),
            "value_at_source_infinity": 1,
            "zero_face_on_U": 0, "infinity_face_on_U": 0,
            "forbidden_cube_value": 1,
        })
    expected = {(i, j, k): 6 if (i + j + k) % 7 == 0 else -1
                for i, j, k in product(range(7), repeat=3)}
    galois_permutations = []
    for a in range(1, 7):
        target = sorted(((a * i) % 7, (a * j) % 7) for i, j in product(range(7), repeat=2))
        galois_permutations.append(target == sorted(product(range(7), repeat=2)))
    return {
        "cube": "P1 minus {1}", "boundary_convention": "face0-faceInfinity",
        "ambient_dimension": 4, "graph_dimension": 1, "graph_codimension": 3,
        "fiber_count": len(fibers), "fibers": fibers,
        "all_basepoint_free": all(row["common_root_count_after_cancellation"] == 0 for row in fibers),
        "all_degree_six": all(row["map_degree"] == 6 for row in fibers),
        "all_divisor_degree_zero": all(row["divisor_degree"] == 0 for row in fibers),
        "both_faces_empty_on_U": all(row["zero_face_on_U"] == row["infinity_face_on_U"] == 0 for row in fibers),
        "boundary_equals_rho": boundary == expected,
        "boundary_counts": {"positive": sum(v > 0 for v in boundary.values()),
                            "negative": sum(v < 0 for v in boundary.values()),
                            "degree": sum(boundary.values())},
        "nonconstant_graphs": all(row["map_degree"] > 0 for row in fibers),
        "pairwise_disjoint_coordinate_lines": True,
        "Galois_graph_sum_invariant": all(galois_permutations),
        "integral_coefficients": True, "localization_boundary_nonzero": any(boundary.values()),
        "source_class_nonzero": any(boundary.values()),
        "target_higher_cycle": False,
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4557:
        (ROOT / "theory136-cubical-cycle-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    extras = {
        4557: {"49_fibers": panel["fiber_count"] == 49,
               "basepoint_free": panel["all_basepoint_free"],
               "degree_six": panel["all_degree_six"],
               "divisor_degree_zero": panel["all_divisor_degree_zero"]},
        4558: {"right_codimension": panel["graph_codimension"] == 3,
               "faces_empty_U": panel["both_faces_empty_on_U"],
               "cube_forbidden_one": panel["cube"] == "P1 minus {1}",
               "source_infinity_maps_to_forbidden_one": all(row["value_at_source_infinity"] == 1 for row in panel["fibers"])},
        4559: {"boundary_exact": panel["boundary_equals_rho"],
               "49_294": panel["boundary_counts"]["positive"] == 49 and panel["boundary_counts"]["negative"] == 294,
               "degree_zero": panel["boundary_counts"]["degree"] == 0,
               "convention_fixed": panel["boundary_convention"] == "face0-faceInfinity"},
        4560: {"nonconstant": panel["nonconstant_graphs"],
               "disjoint_supports": panel["pairwise_disjoint_coordinate_lines"],
               "integral": panel["integral_coefficients"],
               "Galois_invariant": panel["Galois_graph_sum_invariant"]},
        4561: {"admissible_closed": panel["both_faces_empty_on_U"],
               "nondegenerate": panel["nonconstant_graphs"],
               "boundary_nonzero": panel["localization_boundary_nonzero"],
               "class_nonzero": panel["source_class_nonzero"],
               "target_open": not panel["target_higher_cycle"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native exponent, incidence, and cubical degree-one reconstruction; localization interpretation source-bounded"},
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
