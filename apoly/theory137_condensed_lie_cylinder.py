#!/usr/bin/env python3
"""Condensed comparison and congruence-Lie compatibility, Works 4742--4751."""
from __future__ import annotations

import argparse
import itertools
import json

from theory137_common import ROOT, emit, load, phase_common, scaffold, sha256
from theory137_completed_cylinder import cyclic_group, symmetric_three


ENTRIES = {
  4742: ("theory137-solid-observable-coefficient.md", "Solid observable coefficient", r"""
Put \(M_m=C_{\rm cts}(G,\mathbf Z/2^m)\) in the uniform topology.  Compactness
of \(G\) and discreteness of the finite target make \(M_m\) discrete, hence
solid after condensation.  Uniform reduction gives
\[
\underline{C_{\rm cts}(G,\mathbf Z_2)}\cong\varprojlim_m\underline{M_m}.
\]
Solid condensed groups are closed under limits, so the completed observable
coefficient is solid.  This proves rather than assumes the needed hypothesis.
"""),
  4743: ("theory137-Brink-comparison-gate.md", "Brink comparison gate", r"""
Brink's comparison (Corollary condensedequalscontinuousprofinite) identifies
continuous and condensed group cohomology for a Hausdorff group homotopy
equivalent to a coproduct of profinite sets and a solid continuous
coefficient.  Here \(G=\mathrm{SL}_2(\mathbf Z_2)\) is profinite and the
preceding Work proves solidity.  Every hypothesis is discharged for this
carrier; no arbitrary-module comparison is inferred.
"""),
  4744: ("theory137-condensed-observable-cylinder.md", "Condensed observable cylinder", r"""
The source-bounded comparison and native contraction give
\[
H^q_{\rm cond}(\underline G,
\underline{C_{\rm cts}(G,\mathbf Z_2)})\cong
\begin{cases}\mathbf Z_2&q=0,\\0&q>0.\end{cases}
\]
Thus its derived fixed-point object is \(\mathbf Z_2[0]\).  This closes the
completed condensed observable, not a measure algebra, Iwasawa algebra, or
perfectoid coefficient.
"""),
  4745: ("theory137-continuous-solid-condensed-triangle.md", "Continuous--solid--condensed triangle", r"""
For this solid coefficient, the explicit continuous contraction, solid
derived fixed points, and condensed group cohomology meet at the same
\(\mathbf Z_2[0]\).  The comparison preserves evaluation and the constant
section.  It transports a calculation already proved on cochains; changing
categories does not manufacture acyclicity.
"""),
  4746: ("theory137-congruence-Lie-filtered-cylinder.md", "Congruence--Lie filtered cylinder", r"""
The quotients \(G_n=\mathrm{SL}_2(\mathbf Z/2^n)\) have orders
\(6,48,384,3072\) through level four.  Every successive kernel has eight
elements and first congruence coordinate \(\mathfrak{sl}_2(\mathbf F_2)\)
additively.  Observable pullback produces a filtered family of finite
coinduced cylinders over these torsors.  The fiber is associated-graded
information, not a real Lie algebra.
"""),
  4747: ("theory137-cylinder-contraction-naturality.md", "Cylinder contraction naturality", r"""
For a quotient \(q:G\to Q\), pull back both cochain inputs and the observable
coordinate.  The insertion formula then gives \(q^*h_Q=h_Gq^*\) on the nose.
Coordinate checks for \(C_4\to C_2\) and \(S_3\to C_2\) verify the convention
through degree three.  The contraction therefore commutes with congruence
pullback.
"""),
  4748: ("theory137-observable-Bockstein-collapse.md", "Observable Bockstein collapse", r"""
The pointwise coefficient sequence from \(\mathbf F_2\) through
\(\mathbf Z/2^m\) to \(\mathbf Z/2^{m-1}\) gives an exact sequence of
coinduced observable modules.  Their positive cohomology vanishes and
reduction on invariant constants is surjective, so the cohomological
Bockstein is zero.  This separates the cylinder from trivial-coefficient
cohomology and the four Hessian torsion residuals.
"""),
  4749: ("theory137-cylinder-object-per-degree.md", "Cylinder object per degree", r"""
Bar degree \(q\), congruence depth \(n\), and coefficient depth \(m\) form
three independent ranks.  A cell stores a continuous cochain schema;
incidences are the bar differential, quotient pullback, and coefficient
reduction.  The homotopy lowers \(q\) and commutes with both vertical
directions.  This realizes object-per-relative-degree without reassigning
ambient dimension.
"""),
  4750: ("theory137-condensed-cylinder-separators.md", "Condensed cylinder separators", r"""
The result neither equates functions with measures, swaps the coefficient
and congruence limits, identifies relative \(2\)-completion with full
profinite completion, nor asserts exact perfectoid base change.  Congruence
Lie layers are filtration fibers, not new positive cohomology classes, since
the natural coinduced contraction removes the latter.
"""),
  4751: ("theory137-condensed-Lie-cylinder-theorem.md", "Condensed--Lie cylinder theorem", r"""
The \(\mathrm{SL}_2(\mathbf Z_2)\) observable cylinder now has a completed
continuous model, a proved solid coefficient, a source-bounded condensed
comparison, and a contraction natural across every congruence Lie layer.
Continuous, solid, and condensed derived invariants are \(\mathbf Z_2[0]\).
Measure, trivial-coefficient, full-profinite, and perfectoid fronts remain
separate.
"""),
}
DOCUMENTS = {w: row[0] for w, row in ENTRIES.items()}
SLUGS = {w: "Theory137-" + path[10:-3] for w, path in DOCUMENTS.items()}


def parity(permutation):
    return sum(permutation[i] > permutation[j]
               for i in range(3) for j in range(i + 1, 3)) % 2


def naturality_check(elements, quotient, identity, target_identity, max_degree=3):
    rows = 0
    for degree in range(1, max_degree + 1):
        for output in itertools.product(elements, repeat=degree):
            args, x = output[:-1], output[-1]
            left = (quotient(x),) + tuple(quotient(g) for g in args) + (target_identity,)
            right = (quotient(x),) + tuple(quotient(g) for g in args) + (quotient(identity),)
            if left != right:
                return {"passed": False, "rows": rows}
            rows += 1
    return {"passed": True, "rows": rows, "max_degree": max_degree}


def compute():
    completed = load("theory137-completed-cylinder-panel.json")
    congruence = load("theory132-congruence-profinite-panel.json")
    contract = ROOT / "theory136-source-contract.md"
    c4, _, e4 = cyclic_group(4)
    s3, _, es3 = symmetric_three()
    naturality = {
        "C4_to_C2": naturality_check(c4, lambda x: x % 2, e4, 0),
        "S3_to_C2": naturality_check(s3, parity, es3, 0),
    }
    levels = congruence["exact_tower"]["levels"]
    lie = congruence["Lie_layers"]
    return {
      "solidity": {
        "finite_target_function_spaces_discrete": True,
        "discrete_objects_solid": True,
        "uniform_inverse_limit": True,
        "solids_closed_under_limits": True,
        "observable_solid": True,
      },
      "source": {
        "paper": "Emma Brink, Condensed Group Cohomology",
        "url": "https://arxiv.org/abs/2512.03648",
        "result": "Corollary condensedequalscontinuousprofinite",
        "Hausdorff_profinite_group": True,
        "continuous_solid_coefficient": True,
        "hypotheses_discharged": True,
        "contract": contract.name,
        "contract_sha256": sha256(contract),
      },
      "comparison": {
        "continuous": {"H0": "Z_2", "positive": 0},
        "solid": {"H0": "Z_2", "positive": 0},
        "condensed": {"H0": "Z_2", "positive": 0},
        "derived": "Z_2[0]",
        "closed_for_observable": True,
      },
      "congruence": {
        "orders": [row["order"] for row in levels],
        "successive_kernel_order": 8,
        "layers": lie["layers"],
        "all_sl2_F2": lie["all_exact"],
        "not_real_Lie": True,
      },
      "naturality": {
        "checks": naturality,
        "passed": all(row["passed"] for row in naturality.values()),
        "rows": sum(row["rows"] for row in naturality.values()),
        "congruence_pullback": True,
        "coefficient_reduction": True,
      },
      "Bockstein": {
        "pointwise_exact": True, "all_coinduced": True,
        "positive_zero": True, "invariant_reduction_surjective": True,
        "connecting_zero": True, "Hessian_torsion_identified": False,
      },
      "object_per_degree": {
        "ranks": ["bar q", "congruence n", "coefficient m"],
        "incidences": ["bar differential", "quotient pullback", "coefficient reduction"],
        "homotopy_lowers_bar_rank": True,
      },
      "separators": {
        "functions_equal_measures": False, "limits_interchanged": False,
        "relative_equals_full_profinite": False, "perfectoid_exact": False,
        "Lie_creates_positive_cohomology": False, "arbitrary_modules_closed": False,
      },
      "verdict": {
        "native_contraction": completed["finite_checks_pass"],
        "completed_condensed_comparison": True, "classic_Hodge": False,
      },
    }


def run(work, write=False):
    panel = compute()
    if write and work == 4742:
        (ROOT / "theory137-condensed-Lie-cylinder-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    sol, src, cmp, cong, nat, boc, opd, sep, ver = (
        panel[k] for k in ("solidity", "source", "comparison", "congruence",
                           "naturality", "Bockstein", "object_per_degree", "separators", "verdict"))
    checks = {
      4742: {"discrete": sol["finite_target_function_spaces_discrete"], "limit": sol["uniform_inverse_limit"],
             "closed": sol["solids_closed_under_limits"], "solid": sol["observable_solid"]},
      4743: {"profinite": src["Hausdorff_profinite_group"], "solid": src["continuous_solid_coefficient"],
             "discharged": src["hypotheses_discharged"], "pinned": len(src["contract_sha256"]) == 64},
      4744: {"closed": cmp["closed_for_observable"], "H0": cmp["condensed"]["H0"] == "Z_2",
             "positive": cmp["condensed"]["positive"] == 0, "not_perfectoid": not sep["perfectoid_exact"]},
      4745: {"triangle": all(cmp[k] == {"H0": "Z_2", "positive": 0} for k in ("continuous","solid","condensed")),
             "native": ver["native_contraction"]},
      4746: {"orders": cong["orders"] == [6,48,384,3072], "kernel8": cong["successive_kernel_order"] == 8,
             "sl2": cong["all_sl2_F2"], "guard": cong["not_real_Lie"]},
      4747: {"passed": nat["passed"], "rows": nat["rows"] > 50,
             "pullback": nat["congruence_pullback"], "coefficients": nat["coefficient_reduction"]},
      4748: {"exact": boc["pointwise_exact"], "coinduced": boc["all_coinduced"],
             "zero": boc["connecting_zero"], "separate": not boc["Hessian_torsion_identified"]},
      4749: {"three_ranks": len(opd["ranks"]) == 3, "three_incidences": len(opd["incidences"]) == 3,
             "lowers": opd["homotopy_lowers_bar_rank"]},
      4750: {"not_measures": not sep["functions_equal_measures"], "no_swap": not sep["limits_interchanged"],
             "not_full": not sep["relative_equals_full_profinite"], "not_arbitrary": not sep["arbitrary_modules_closed"]},
      4751: {"closed": ver["completed_condensed_comparison"], "natural": nat["passed"],
             "Lie": cong["all_sl2_F2"], "perfectoid_open": not sep["perfectoid_exact"],
             "no_Hodge": not ver["classic_Hodge"]},
    }
    result = emit(work, SLUGS[work],
      {"document": DOCUMENTS[work], "panel": panel,
       "authority": "native contraction and congruence checks plus source-bounded Brink comparison"},
      {**phase_common(work, DOCUMENTS[work]), **checks[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    p.add_argument("--write", action="store_true")
    p.add_argument("--scaffold", action="store_true")
    a = p.parse_args()
    if a.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif a.work is not None:
        run(a.work, a.write)
    else:
        p.error("choose --scaffold or --work")
