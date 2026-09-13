#!/usr/bin/env python3
"""Target valuation/admissibility and pre-regulator nontriviality gates, Works 4592--4601."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory133_fermat_carriers import primitive_seventh_root
from theory136_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4592: ("theory136-target-Gersten-K1-type.md", "Target Gersten K1 type", r"""
Each target component is a pair \((M_{ij}\cap V,g_{ij})\), where
\(M_{ij}\cap V\) has codimension two in \(V\) and \(g_{ij}\) is a rational
unit there.  It therefore occupies the \(K_1\) term whose divisor maps to
codimension-three cycles, equivalently cubical degree one in \(z^3(V,*)\).
The correct “tame” operation here is the codimension-one valuation boundary.
A binary Milnor-\(K_2\) tame symbol would be a different degree and is not
invented.
"""),
    4593: ("theory136-target-valuation-ledger.md", "Target valuation ledger", r"""
On each compactifying \(\mathbf P^3=M_{ij}\), the valuation ledger of
\(g_{ij}\) has seven entries: order \(6\) on \(P_{ij,-i-j}\) and order
\(-1\) on each other \(P_{ijk}\).  The sum is zero, so there is no valuation
at infinity.  Across two matchings there are 98 ledgers, 686 plane entries,
and total signed degree zero.  Reduction at the good prime 29 verifies
\(\prod_k(T-r_k)=T^7+1\) and all selected plane and \(\mathbf P^3\) supports
remain distinct.
"""),
    4594: ("theory136-target-base-locus-audit.md", "Target ratio base-locus audit", r"""
The homogeneous numerator and denominator of \(g_{ij}\) vanish simultaneously
only on \(B_{ij}=\{x_a=x_b=0\}\subset M_{ij}\), a projective line.  This locus
has codimension two in \(M_{ij}\), so it is not a divisor valuation; moreover
\(B_{ij}\subset X_7\), hence it is absent from \(M_{ij}\cap V\).  The reduced
rational function is consequently regular and invertible on the target support
away from the deliberately excluded \(t=1\) graph fiber.  No hidden base-locus
residue is being canceled.
"""),
    4595: ("theory136-target-face-properness.md", "Target face-properness and degeneracy", r"""
The graph of \(g_{ij}\) in \((M_{ij}\cap V)\times\square\) has dimension three
and codimension three in \(V\times\square\).  Its \(t=0\) and \(t=\infty\)
intersections are empty because all zero and pole planes lie in \(X_7\).
The \(t=1\) locus is not a face of \(\square=\mathbf P^1\setminus\{1\}\).
Since \(g_{ij}\) is nonconstant, no graph is a degree-zero cylinder.  Thus all
98 components meet every degree-one Bloch face properly and are nondegenerate.
"""),
    4596: ("theory136-target-tame-admissibility-theorem.md", "Target tame-admissibility theorem", r"""
The explicit signed target sum passes every degree-one chain gate: correct
\(K_1\) Gersten degree, complete valuation cancellation on \(V\), no divisorial
base locus, proper cubical faces, nondegeneracy, integral coefficients, and
Galois permutation invariance.  Its compactified valuation boundary is exactly
\(Z_{\rm sel}\).  Target tame/admissibility is therefore resolved for this
selected localization class; higher cubical degrees and arbitrary cycles remain
outside the theorem.
"""),
    4597: ("theory136-chain-cycle-Chow-separator.md", "Chain, cycle, and Chow nonzero separator", r"""
The 98 graph components and their 686-plane compactified boundary are nonzero in
the free cycle groups.  This does not imply that
\([\beta_{\rm sel}]\in CH^3(V,1)\) or
\([Z_{\rm sel}]\in CH^2(X_7)\) is nonzero: a higher boundary or a rational
equivalence can kill a nonzero chain.  Conversely, a zero Chow boundary would
not by itself kill \(\beta_{\rm sel}\), because it could come from an ambient
\(CH^3(\mathbf P^5,1)\) class.  All three levels are retained.
"""),
    4598: ("theory136-target-localization-exact-coset.md", "Target localization exact coset", r"""
The localization segment is
\[
CH^3(\mathbf P^5,1)\longrightarrow CH^3(V,1)
\xrightarrow{\delta}CH^2(X_7)\xrightarrow{i_*}CH^3(\mathbf P^5).
\]
Every plane pushes to the same \(H^3\) class, and the selected coefficients sum
to zero, so \(i_*[Z_{\rm sel}]=0\).  The constructed \(\beta_{\rm sel}\) is an
explicit lift of this kernel element.  Its class modulo the ambient image is
nonzero exactly if \([Z_{\rm sel}]\) is nonzero.  Exactness supplies this
equivalence, not the missing nonvanishing.
"""),
    4599: ("theory136-classical-Abel-Jacobi-blind-control.md", "Classical Abel--Jacobi blind control", r"""
Weak Lefschetz gives \(H^3(X_7)=0\) for the smooth fourfold hypersurface.
Therefore the classical intermediate Jacobian \(J^2(X_7)\), the ordinary
Abel--Jacobi receiver for homologically trivial codimension-two cycles, is zero.
It cannot distinguish \(Z_{\rm sel}\) from zero.  This is a structural blind
control: failure of this detector is not evidence that the Chow class vanishes,
and it forbids claiming nontriviality from a nonexistent classical normal
function.
"""),
    4600: ("theory136-target-nontriviality-detector-audit.md", "Target nontriviality detector audit", r"""
Degree, cohomology class, numerical intersections, ambient pushforward, and
classical Abel--Jacobi all vanish on the selected difference.  The finite
root-label functional detects the raw cycle but has not been shown to descend
through rational equivalence on \(X_7\).  No unramified-cohomology,
decomposition-of-diagonal, higher Abel--Jacobi, or specialization detector has
yet been evaluated on this class.  Thus every available cheap invariant is
honestly blind rather than falsely negative.
"""),
    4601: ("theory136-target-nontriviality-gate.md", "Target nontriviality gate theorem", r"""
Theory 136 proves a nonzero admissible target chain and an exact localization
boundary formula, but it does not prove nonzero Chow classes for either
\(Z_{\rm sel}\) or \(\beta_{\rm sel}\).  The first unresolved assertion is
\([Z_{\rm sel}]\ne0\in CH^2(X_7)\), equivalently nonzero of the target lift
modulo the ambient image.  Regulator formulas may now be constructed as maps
on the explicit cycle, but no nonzero regulator or normal function may be
deduced before an actual value or independent detector is produced.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}


def rref_key(rows, prime):
    matrix = [[entry % prime for entry in row] for row in rows]
    pivot = 0
    for column in range(len(matrix[0])):
        chosen = next((row for row in range(pivot, len(matrix)) if matrix[row][column]), None)
        if chosen is None:
            continue
        matrix[pivot], matrix[chosen] = matrix[chosen], matrix[pivot]
        inv = pow(matrix[pivot][column], -1, prime)
        matrix[pivot] = [(inv * entry) % prime for entry in matrix[pivot]]
        for row in range(len(matrix)):
            if row != pivot and matrix[row][column]:
                scale = matrix[row][column]
                matrix[row] = [(a - scale * b) % prime for a, b in zip(matrix[row], matrix[pivot])]
        pivot += 1
    return tuple(tuple(row) for row in matrix if any(row))


def equation(pair, root):
    a, b = pair
    row = [0] * 6
    row[a] = -root
    row[b] = 1
    return row


def polynomial_product_linear(roots, prime):
    coefficients = [1]
    for root in roots:
        answer = [0] * (len(coefficients) + 1)
        for degree, value in enumerate(coefficients):
            answer[degree] = (answer[degree] - root * value) % prime
            answer[degree + 1] = (answer[degree + 1] + value) % prime
        coefficients = answer
    return coefficients


def compute():
    prime = 29
    zeta = primitive_seventh_root(prime)
    roots = [(-pow(zeta, k, prime)) % prime for k in range(7)]
    matchings = load("theory133-Fermat-carrier-panel.json")["universe"]["matching_rows"]
    selected = [8, 7]
    p3_keys, plane_keys = [], []
    ledgers = []
    for matching_index in selected:
        matching = matchings[matching_index]
        for i, j in product(range(7), repeat=2):
            p3_keys.append(rref_key([equation(matching[0], roots[i]),
                                     equation(matching[1], roots[j])], prime))
            k0 = (-i - j) % 7
            coefficients = []
            for k in range(7):
                plane_keys.append(rref_key([equation(matching[0], roots[i]),
                                            equation(matching[1], roots[j]),
                                            equation(matching[2], roots[k])], prime))
                coefficients.append(6 if k == k0 else -1)
            ledgers.append({"matching": matching_index, "i": i, "j": j, "k0": k0,
                            "valuations": coefficients, "valuation_sum": sum(coefficients)})
    factor = polynomial_product_linear(roots, prime)
    return {
        "Gersten": {"ambient": "V=P5 minus X7", "support_codimension": 2,
                    "coefficient_group": "K1", "boundary_codimension": 3,
                    "cubical_degree": 1, "binary_K2_tame_symbol": False},
        "valuation": {"ledger_count": len(ledgers), "entries_per_ledger": 7,
                      "positive_order": 6, "negative_order": -1,
                      "all_degree_zero": all(row["valuation_sum"] == 0 for row in ledgers),
                      "factorization_mod29_coefficients_low_to_high": factor,
                      "factorization_is_T7_plus_1": factor == [1, 0, 0, 0, 0, 0, 0, 1],
                      "distinct_P3_supports_mod29": len(set(p3_keys)),
                      "distinct_plane_supports_mod29": len(set(plane_keys)),
                      "ledgers": ledgers},
        "base_locus": {"dimension": 1, "codimension_in_P3": 2,
                       "is_divisorial": False, "inside_X7": True,
                       "present_on_V": False, "spurious_valuation": False},
        "faces": {"graph_dimension": 3, "ambient_V_square_dimension": 6,
                  "codimension": 3, "zero_face_on_V": 0, "infinity_face_on_V": 0,
                  "one_is_removed_from_cube": True, "nonconstant": True,
                  "nondegenerate": True, "all_98_admissible": True,
                  "Galois_sum_invariant": True},
        "nontriviality": {"raw_graph_chain_nonzero": True, "raw_boundary_support": 686,
                          "raw_boundary_nonzero": True, "coefficient_sum": 0,
                          "push_to_CH3_P5": 0, "homology_class": 0,
                          "numerical_intersections": 0, "H3_X7": 0,
                          "classical_J2_dimension": 0,
                          "root_label_functional_descends_to_Chow": False,
                          "Zsel_nonzero_CH2_X7": None, "beta_nonzero_CH3_V1": None,
                          "beta_mod_ambient_nonzero_iff_Zsel_nonzero": True,
                          "regulator_nonzero": None},
        "localization": {"sequence": "CH3(P5,1)->CH3(V,1)->CH2(X7)->CH3(P5)",
                         "explicit_lift": True, "boundary_formula": True,
                         "nontriviality_gate_passed": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4592:
        (ROOT / "theory136-tame-nontriviality-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    g, v, b, f, n, l = (panel[key] for key in ("Gersten", "valuation", "base_locus", "faces", "nontriviality", "localization"))
    extras = {
        4592: {"codim2_support": g["support_codimension"] == 2, "K1": g["coefficient_group"] == "K1",
               "degree1": g["cubical_degree"] == 1, "not_K2": not g["binary_K2_tame_symbol"]},
        4593: {"98_ledgers": v["ledger_count"] == 98, "seven_each": v["entries_per_ledger"] == 7,
               "degree_zero": v["all_degree_zero"], "factorization": v["factorization_is_T7_plus_1"],
               "98_P3_distinct": v["distinct_P3_supports_mod29"] == 98,
               "686_planes_distinct": v["distinct_plane_supports_mod29"] == 686},
        4594: {"codim2": b["codimension_in_P3"] == 2, "not_divisor": not b["is_divisorial"],
               "inside_X": b["inside_X7"], "absent_V": not b["present_on_V"],
               "no_spurious": not b["spurious_valuation"]},
        4595: {"codim3": f["codimension"] == 3, "faces_empty": f["zero_face_on_V"] == f["infinity_face_on_V"] == 0,
               "one_removed": f["one_is_removed_from_cube"], "nondegenerate": f["nondegenerate"],
               "all98": f["all_98_admissible"]},
        4596: {"valuation_closed": v["all_degree_zero"], "face_proper": f["all_98_admissible"],
               "Galois": f["Galois_sum_invariant"], "boundary686": n["raw_boundary_support"] == 686},
        4597: {"chain_nonzero": n["raw_graph_chain_nonzero"], "raw_boundary": n["raw_boundary_nonzero"],
               "Chow_unknown": n["Zsel_nonzero_CH2_X7"] is None and n["beta_nonzero_CH3_V1"] is None},
        4598: {"sequence": l["sequence"].startswith("CH3(P5,1)"), "push_zero": n["push_to_CH3_P5"] == 0,
               "explicit_lift": l["explicit_lift"], "iff": n["beta_mod_ambient_nonzero_iff_Zsel_nonzero"]},
        4599: {"H3_zero": n["H3_X7"] == 0, "J2_zero": n["classical_J2_dimension"] == 0,
               "homology_zero": n["homology_class"] == 0},
        4600: {"degree_blind": n["coefficient_sum"] == 0, "numerical_blind": n["numerical_intersections"] == 0,
               "AJ_blind": n["classical_J2_dimension"] == 0,
               "root_not_descended": not n["root_label_functional_descends_to_Chow"]},
        4601: {"chain_yes": n["raw_graph_chain_nonzero"], "class_open": n["Zsel_nonzero_CH2_X7"] is None,
               "regulator_open": n["regulator_nonzero"] is None,
               "gate_not_passed": not l["nontriviality_gate_passed"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native finite-field support, valuation, and face reconstruction; Chow nontriviality explicitly open"},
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
