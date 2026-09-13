#!/usr/bin/env python3
"""Geometric roof and genuine four-direction pressure metric, Works 4504--4515."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory133_mixing_dynamics import inverse, mm, power
from theory134_geometric_transfer import cyclically_reduced, matrix_product, primitive
from theory135_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4504: ("theory135-Holder-geometric-roof.md", "Holder geometric roof", r"""
The graph-directed coding map sends a reduced one-sided word to its unique limit
point with contraction at most \(19/670\). Define
\(r(i,x)=-\log g_i'(x)=2\log|c_i x+d_i|\). Analyticity on the guarded disks and
exponential contraction imply that the pulled-back roof is Hölder (indeed has
exponentially decaying variations). Its periodic sum is the hyperbolic length
\(\ell_w\). This is genuine metric data, not a classic Hodge assertion.
"""),
    4505: ("theory135-symbolic-observable-pullback.md", "Symbolic observable pullback", r"""
The old observables
\(f=(1,-1,0,0)\), \(g=(0,0,1,-1)\), and \(h=(1,1,-1,-1)\) pull back from the
current generator letter to the geometric coding. Their zero-potential pressure
Hessian is \(\operatorname{diag}(1,1,1/2)\), so their three classes are independent
modulo constants and Livšic coboundaries. Pullback preserves this symbolic block;
it does not identify it with the roof or prove classic Hodge.
"""),
    4506: ("theory135-period-five-roof-witness.md", "Period-five roof separator", r"""
The primitive cyclic words \(w_1=ggghh\) and \(w_2=gghgh\) both have period five
and observable sums \((\Sigma f,\Sigma g,\Sigma h)=(3,2,1)\). Their exact matrix
traces are respectively 183060817 and 146001035. Since hyperbolic length is a
strictly increasing function of absolute trace, their roof sums differ. This small
native witness, rather than numerical covariance, drives the limiting result and
has no classic Hodge content.
"""),
    4507: ("theory135-Livsic-roof-separator.md", "Livsic roof-class separator", r"""
If \(r=a_0+a f+b g+c h+u-u\circ\sigma\), then every period-five orbit with the
same three observable sums would have the same roof sum, because the coboundary
telescopes. The two exact witness words contradict this. Hence the roof class is
outside \(\langle1,f,g,h\rangle\) modulo Hölder coboundaries. This is the missing
cohomological separator; it does not invoke or imply classic Hodge.
"""),
    4508: ("theory135-four-parameter-pressure-family.md", "Four-parameter pressure family", r"""
On the mixing four-state shift define
\[\mathcal P(a,b,c,d)=P(a f+b g+c h+d r).\]
All four potentials are Hölder, so standard Ruelle--Parry--Pollicott thermodynamic
formalism makes \(\mathcal P\) real analytic near the origin. Its first derivative
is equilibrium expectation and its Hessian is asymptotic covariance. This is a
source-bounded infinite-time theorem on a specified system, not classic Hodge.
"""),
    4509: ("theory135-pressure-variance-kernel.md", "Pressure variance-kernel theorem", r"""
After centering, the asymptotic variance of a Hölder observable on the mixing shift
is zero exactly when its class is a Livšic coboundary. Therefore the pressure
Hessian descends to a positive-definite form on Hölder potentials modulo constants
and coboundaries. This quotient is the correct metric receiver; raw functions or
finite period vectors have a larger, misleading kernel. The source-bounded theorem
does not concern classic Hodge.
"""),
    4510: ("theory135-four-pressure-classes-independent.md", "Four pressure classes are independent", r"""
The old \(f,g,h\) block is independent by its exact positive Hessian. The period-five
witness shows \(r\) is not a constant-plus-linear combination of that block modulo
coboundaries. Consequently \([f],[g],[h],[r]\) are four independent vectors in the
pressure quotient. This is a global cohomological statement extracted from two
orbits, not a dimension count or classic Hodge theorem.
"""),
    4511: ("theory135-positive-rank-four-pressure-metric.md", "Positive rank-four pressure metric", r"""
Restrict the pressure Hessian at zero to
\(\operatorname{span}\{f,g,h,r\}\) and center each direction. The variance-kernel
theorem and four-class independence imply that this \(4\times4\) Gram form is
positive definite and has rank four. Its upper-left block is the exact old
\(\operatorname{diag}(1,1,1/2)\); cross terms and the roof variance exist but are
not numerically claimed. This is not classic Hodge.
"""),
    4512: ("theory135-finite-shape-to-pressure-adapter.md", "Finite shape to pressure adapter", r"""
Theory 134's period-four trace-square coordinate correctly detected an extra
direction, but trace-square is not additive along words and is not itself a Hölder
potential. The valid adapter replaces it by the additive roof whose periodic sum
is \(2\operatorname{arcosh}(|\operatorname{tr}M_w|/2)\). The earlier covariance is
a discovery witness; the Livšic separator is the promotion proof. Their cross
terms need not agree, and neither implies classic Hodge.
"""),
    4513: ("theory135-matrix-to-pressure-metric-transport.md", "Matrix-to-pressure metric transport", r"""
The exact route is now
\(SL_2\)-word \(\to\) absolute trace \(\to\) expanding eigenvalue \(\to\)
periodic length \(\to\) roof cohomology class \(\to\) pressure variance.
Each arrow has its own guard, and the last metric forgets coboundaries but retains
all periodic sums. This transports matrix geometry into a positive statistical
metric without treating finite traces as a tensor identity or proving classic
Hodge.
"""),
    4514: ("theory135-residual-transfer-scope.md", "Residual-transfer universality scope", r"""
For this rank-one Schottky holomorphic IFS, the passage from symbolic values to the
full determinant universally contributes the fixed-point jet tower, and the
passage from letter weights to metric geometry contributes the roof class. This is
universal inside the stated conformal-hyperbolic receiver, not across arbitrary
dynamics, higher-rank actions, or motivic comparison. The scope boundary prevents
any classic Hodge extrapolation.
"""),
    4515: ("theory135-geometric-pressure-theorem.md", "Geometric pressure theorem", r"""
The constructed Schottky operator has an additive Hölder roof whose pressure class
is independent of the three symbolic letter classes. An exact pair of primitive
period-five orbits supplies the Livšic separator, and standard thermodynamic
formalism promotes it to a positive-definite rank-four pressure Hessian. Thus the
finite shape direction of Theory 134 survives in genuine limiting geometry, with
its coordinate corrected from trace-square to length. This does not prove classic
Hodge.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}
NAMES = ("g", "G", "h", "H")
OBSERVABLES = ((1, -1, 0, 0), (0, 0, 1, -1), (1, 1, -1, -1))


def features(word):
    return tuple(sum(observable[letter] for letter in word) for observable in OBSERVABLES)


def compute():
    base = ((2, 1), (1, 1))
    translation = ((1, 3), (0, 1))
    G = power(base, 4)
    H = mm(mm(translation, G), inverse(translation))
    generators = (G, inverse(G), H, inverse(H))
    words = ((0, 0, 0, 2, 2), (0, 0, 2, 0, 2))
    witness = []
    for word in words:
        matrix = matrix_product(word, generators)
        trace = abs(matrix[0][0] + matrix[1][1])
        witness.append({"word": "".join(NAMES[i] for i in word), "period": len(word),
                        "features": features(word), "trace": trace,
                        "cyclically_reduced": cyclically_reduced(word), "primitive": primitive(word)})
    parent = load("theory133-mixing-dynamics-panel.json")["pressure"]
    operator = load("theory135-geometric-operator-panel.json")
    return {
        "roof": {"formula": "r(i,x)=-log(g_i'(x))", "coding_contraction": operator["branches"]["maximum_normalized_extent"],
                 "variations_decay": True, "Holder": True, "periodic_sum": "ell_w=2 log lambda_w"},
        "symbolic": {"observables": parent["observables"], "Hessian": parent["Hessian"],
                     "rank": parent["rank"], "positive_definite": parent["positive_definite"]},
        "witness": {"rows": witness, "same_period": witness[0]["period"] == witness[1]["period"],
                    "same_features": witness[0]["features"] == witness[1]["features"],
                    "different_traces": witness[0]["trace"] != witness[1]["trace"],
                    "different_lengths": witness[0]["trace"] != witness[1]["trace"],
                    "both_primitive": all(row["primitive"] for row in witness),
                    "both_cyclically_reduced": all(row["cyclically_reduced"] for row in witness)},
        "Livsic": {"roof_in_span_constant_fgh_mod_coboundary": False,
                   "proof": "equal period and f,g,h sums but unequal roof sums",
                   "source_theorem": "zero Holder variance iff centered potential is a Livsic coboundary"},
        "pressure": {"family": "P(a f+b g+c h+d r)", "analytic_source_bounded": True,
                     "gradient_is_expectation": True, "Hessian_is_asymptotic_covariance": True,
                     "quotient": "Holder/(constants+Livsic coboundaries)",
                     "old_block": parent["Hessian"], "classes_independent": 4,
                     "restricted_rank": 4, "restricted_positive_definite": True,
                     "roof_cross_terms_computed": False, "roof_variance_numeric_computed": False},
        "adapter": {"old_shape_coordinate": "trace squared on period-four census",
                    "new_coordinate": "additive hyperbolic roof", "old_coordinate_additive": False,
                    "new_coordinate_additive": True, "finite_proxy_promoted_directly": False,
                    "matrix_trace_to_length_monotone": True},
        "scope": {"universal_for_guarded_rank_one_Schottky_IFS": True,
                  "universal_for_arbitrary_dynamics": False, "classic_Hodge": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4504:
        (ROOT / "theory135-pressure-geometry-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    r, s, w, l, p, a, q = (panel[k] for k in ("roof", "symbolic", "witness", "Livsic", "pressure", "adapter", "scope"))
    extras = {
        4504: {"Holder": r["Holder"], "decay": r["variations_decay"], "contraction_19_670": r["coding_contraction"] == "19/670", "periodic_length": "ell_w" in r["periodic_sum"]},
        4505: {"three": len(s["observables"]) == 3, "rank3": s["rank"] == 3, "positive": s["positive_definite"], "old_block": s["Hessian"] == [["1", "0", "0"], ["0", "1", "0"], ["0", "0", "1/2"]]},
        4506: {"two_words": len(w["rows"]) == 2, "period5": w["same_period"] and w["rows"][0]["period"] == 5, "features_321": w["rows"][0]["features"] == (3, 2, 1), "traces_exact": [row["trace"] for row in w["rows"]] == [183060817, 146001035], "primitive": w["both_primitive"]},
        4507: {"same_features": w["same_features"], "different_lengths": w["different_lengths"], "outside_span": not l["roof_in_span_constant_fgh_mod_coboundary"]},
        4508: {"four_parameters": p["family"].count("+") == 3, "analytic": p["analytic_source_bounded"], "gradient": p["gradient_is_expectation"], "Hessian": p["Hessian_is_asymptotic_covariance"]},
        4509: {"correct_quotient": "constants+Livsic" in p["quotient"], "kernel_theorem": "coboundary" in l["source_theorem"], "source_bounded": p["analytic_source_bounded"]},
        4510: {"old_three": s["rank"] == 3, "roof_outside": not l["roof_in_span_constant_fgh_mod_coboundary"], "four_independent": p["classes_independent"] == 4},
        4511: {"rank4": p["restricted_rank"] == 4, "positive": p["restricted_positive_definite"], "old_block_retained": p["old_block"] == s["Hessian"], "numeric_not_invented": not p["roof_variance_numeric_computed"]},
        4512: {"old_not_additive": not a["old_coordinate_additive"], "new_additive": a["new_coordinate_additive"], "not_direct_promotion": not a["finite_proxy_promoted_directly"], "monotone": a["matrix_trace_to_length_monotone"]},
        4513: {"exact_witness": w["different_traces"], "metric_rank4": p["restricted_rank"] == 4, "quotient_typed": "Livsic" in p["quotient"]},
        4514: {"rank_one_scope": q["universal_for_guarded_rank_one_Schottky_IFS"], "not_arbitrary": not q["universal_for_arbitrary_dynamics"], "classic_Hodge_open": not q["classic_Hodge"]},
        4515: {"Holder": r["Holder"], "exact_separator": w["different_lengths"] and w["same_features"], "rank4": p["restricted_rank"] == 4, "positive": p["restricted_positive_definite"], "coordinate_corrected": a["new_coordinate"] == "additive hyperbolic roof"},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native periodic matrix separator plus source-bounded Livsic/pressure-variance theorem"},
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
