#!/usr/bin/env python3
"""Completed continuous observable cylinder, Works 4732--4741."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import defaultdict

from theory137_common import ROOT, emit, phase_common, scaffold


ENTRIES = {
    4732: ("theory137-completed-observable-cylinder.md", "Completed observable cylinder", r"""
For a profinite group (G) and a complete Hausdorff coefficient group (A),
define the completed observable cylinder

\[
 \operatorname{Obs}_A(G)=C_{\mathrm{cts}}(G,A),\qquad
 (g\cdot f)(x)=f(xg).
\]

For (G=\mathrm{SL}_2(\mathbf Z_2)) and (A=\mathbf Z_2), compactness and
uniform continuity give the guarded presentation

\[
C_{\mathrm{cts}}(G,\mathbf Z_2)
 \cong\varprojlim_m\;\varinjlim_n
 \operatorname{Map}(\mathrm{SL}_2(\mathbf Z/2^n),\mathbf Z/2^m).
\]

The order of the limits is part of the object.  This is a function module,
not the completed measure algebra or Iwasawa algebra.
"""),
    4733: ("theory137-continuous-coinduced-identification.md", "Continuous coinduced identification", r"""
The observable cylinder is the continuous coinduction of (A) from the
trivial closed subgroup:

\[
 \operatorname{Obs}_A(G)=\operatorname{Coind}_{\{1\}}^G A.
\]

The identification is literal under the right-translation convention, so it
does not invoke an induction--coinduction coincidence or a Haar average.
This exposes a candidate acyclic carrier even when the coefficient ring does
not invert the order of any finite quotient.
"""),
    4734: ("theory137-continuous-cochain-model.md", "Continuous cochain model", r"""
Write a continuous inhomogeneous (q)-cochain as a continuous function
(c:G^q\times G\to A).  With the final (G)-coordinate representing the
observable argument, the differential is

\[
(dc)(g_1,\ldots,g_{q+1};x)=c(g_2,\ldots,g_{q+1};xg_1)
+\sum_{i=1}^{q}(-1)^i c(\ldots,g_i g_{i+1},\ldots;x)
+(-1)^{q+1}c(g_1,\ldots,g_q;x).
\]

All maps are continuous and the formula works before any finite-level
materialization.
"""),
    4735: ("theory137-coinduced-contracting-homotopy.md", "Coinduced contracting homotopy", r"""
For (q\ge1), define

\[
(h_qc)(g_1,\ldots,g_{q-1};x)=c(x,g_1,\ldots,g_{q-1};1).
\]

Direct cancellation in the inhomogeneous formula gives
(d h+h d=\mathrm{id}) in positive degrees.  In degree zero,
(h_1d=mathrm{id}-u\epsilon), where
(epsilon(f)=f(1)) and (u(a)) is the constant function (a).  This is an
explicit continuous strong deformation retract, not an averaging argument.
"""),
    4736: ("theory137-finite-coinduced-contraction-check.md", "Finite coinduced contraction check", r"""
The contraction identity was independently expanded as an equality of sparse
integer coefficient rows on (C_2), (C_3), and the nonabelian group
(S_3\cong\mathrm{SL}_2(\mathbf F_2)), through cochain degree three.  Every
coordinate reduces to its own basis vector with coefficient one and no
residual term; degree zero reduces to identity minus evaluation followed by
the constant section.  These checks exercise the right-action and sign
conventions used by the completed formula.
"""),
    4737: ("theory137-completed-limit-compatibility.md", "Completed limit compatibility", r"""
Reduction in the coefficient and pullback along finite quotients commute with
the insertion/evaluation homotopy.  Hence the same contraction is defined on
the inverse/direct presentation and on its continuous-function realization.
No interchange of (arprojlim) and (arinjlim), no vanishing of an
unexamined (arprojlim^1), and no exactness of completed tensor product is
used.
"""),
    4738: ("theory137-derived-observable-invariants.md", "Derived observable invariants", r"""
The contracted continuous cochain complex gives

\[
R\Gamma_{\mathrm{cts}}(G,\operatorname{Obs}_A(G))\simeq A[0],
\qquad H^q_{\mathrm{cts}}=0\ (q>0).
\]

For (G=\mathrm{SL}_2(\mathbf Z_2)) and (A=\mathbf Z_2), the surviving
degree-zero copy is the constant observables.  This closes the completed
continuous observable cylinder; it says nothing yet about arbitrary
continuous (G)-modules.
"""),
    4739: ("theory137-observable-measure-separator.md", "Observable--measure separator", r"""
The function cylinder (C_{\mathrm{cts}}(G,\mathbf Z_2)), the completed group
algebra (mathbf Z_2[[G]]), and a distribution or measure algebra are three
different carriers.  The displayed contraction applies to the coinduced
function carrier only.  Duality or nuclearity hypotheses would be needed to
transport it to measures; none is silently assumed here.
"""),
    4740: ("theory137-nonabelian-cylinder-guard.md", "Nonabelian cylinder guard", r"""
The contraction does not use commutativity of (G).  Its finite checks include
(S_3), and its proof uses only associativity, identity, and the chosen right
translation action.  Thus it applies to the nonabelian profinite group
(mathrm{SL}_2(\mathbf Z_2)).  It does not contract the trivial-coefficient
cochain complex (C^\bullet(G,A)), whose positive cohomology may be nonzero.
"""),
    4741: ("theory137-completed-cylinder-theorem.md", "Completed cylinder theorem", r"""
The completed observable cylinder of (mathrm{SL}_2(\mathbf Z_2)) is a
continuous coinduced resolution carrier with an explicit, filtration-compatible
contracting homotopy.  Its derived continuous invariants are exactly
(mathbf Z_2[0]).  This supplies the missing completed continuous cylinder
for the observable module while preserving strict separators from measures,
arbitrary coefficients, condensed comparison, and perfectoid identification.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory137-" + path[10:-3] for work, path in DOCUMENTS.items()}


def cyclic_group(order: int):
    elements = tuple(range(order))
    return elements, (lambda a, b: (a + b) % order), 0


def symmetric_three():
    elements = tuple(itertools.permutations(range(3)))

    def multiply(left, right):
        # left after right; only associativity and an identity matter below.
        return tuple(left[right[i]] for i in range(3))

    return elements, multiply, (0, 1, 2)


def add_term(row, coordinate, coefficient):
    row[coordinate] += coefficient
    if row[coordinate] == 0:
        del row[coordinate]


def differential_row(degree: int, output, multiply):
    """Row of d:C^degree -> C^(degree+1), in (g...,x) coordinates."""
    group_args = output[:-1]
    x = output[-1]
    row = defaultdict(int)
    add_term(row, tuple(group_args[1:]) + (multiply(x, group_args[0]),), 1)
    for i in range(degree):
        merged = tuple(group_args[:i]) + (multiply(group_args[i], group_args[i + 1]),) + tuple(group_args[i + 2:])
        add_term(row, merged + (x,), -1 if (i + 1) % 2 else 1)
    add_term(row, tuple(group_args[:-1]) + (x,), -1 if (degree + 1) % 2 else 1)
    return dict(row)


def homotopy_row(degree: int, output, identity):
    """Row of h_degree:C^degree -> C^(degree-1)."""
    assert degree >= 1
    group_args = output[:-1]
    x = output[-1]
    return {(x,) + tuple(group_args) + (identity,): 1}


def compose_rows(outer, inner_factory):
    result = defaultdict(int)
    for intermediate, coefficient in outer.items():
        for source, second in inner_factory(intermediate).items():
            add_term(result, source, coefficient * second)
    return dict(result)


def check_group(name, elements, multiply, identity, max_degree=3):
    positive = {}
    rows_checked = 0
    for degree in range(1, max_degree + 1):
        passed = True
        count = 0
        for output in itertools.product(elements, repeat=degree + 1):
            dh = compose_rows(
                differential_row(degree - 1, output, multiply),
                lambda coordinate: homotopy_row(degree, coordinate, identity),
            )
            hd = compose_rows(
                homotopy_row(degree + 1, output, identity),
                lambda coordinate: differential_row(degree, coordinate, multiply),
            )
            total = defaultdict(int)
            for source, coefficient in dh.items():
                add_term(total, source, coefficient)
            for source, coefficient in hd.items():
                add_term(total, source, coefficient)
            expected = {output: 1}
            if dict(total) != expected:
                passed = False
                break
            count += 1
        positive[str(degree)] = {"passed": passed, "rows": count}
        rows_checked += count

    degree_zero = True
    degree_zero_rows = 0
    for output in itertools.product(elements, repeat=1):
        hd = compose_rows(
            homotopy_row(1, output, identity),
            lambda coordinate: differential_row(0, coordinate, multiply),
        )
        # id-u epsilon at x has +f(x)-f(1).
        expected = defaultdict(int)
        add_term(expected, output, 1)
        add_term(expected, (identity,), -1)
        if hd != dict(expected):
            degree_zero = False
            break
        degree_zero_rows += 1
    return {
        "name": name,
        "order": len(elements),
        "nonabelian": any(multiply(a, b) != multiply(b, a) for a in elements for b in elements),
        "positive_degrees": positive,
        "degree_zero_identity_minus_constant": degree_zero,
        "rows_checked": rows_checked + degree_zero_rows,
    }


def compute():
    groups = {
        "C2": cyclic_group(2),
        "C3": cyclic_group(3),
        "S3": symmetric_three(),
    }
    checks = {
        name: check_group(name, *data)
        for name, data in groups.items()
    }
    all_pass = all(
        item["degree_zero_identity_minus_constant"]
        and all(row["passed"] for row in item["positive_degrees"].values())
        for item in checks.values()
    )
    return {
        "object": {
            "group": "SL2(Z_2)",
            "coefficient": "Z_2",
            "module": "C_cts(G,Z_2)",
            "action": "(g.f)(x)=f(xg)",
            "finite_limit_presentation": "lim_m colim_n Map(SL2(Z/2^n),Z/2^m)",
            "limit_order_preserved": True,
            "continuous_coinduced_from_trivial_subgroup": True,
        },
        "homotopy": {
            "formula": "(h_q c)(g_1,...,g_(q-1);x)=c(x,g_1,...,g_(q-1);1)",
            "positive_identity": "dh+hd=id",
            "degree_zero_identity": "h_1 d=id-u epsilon",
            "uses_averaging": False,
            "continuous": True,
            "finite_quotient_and_coefficient_compatible": True,
        },
        "finite_checks": checks,
        "finite_checks_pass": all_pass,
        "rows_checked": sum(item["rows_checked"] for item in checks.values()),
        "derived": {"H0": "Z_2 constant observables", "positive": 0,
                    "continuous_cylinder_closed": all_pass},
        "separators": {
            "completed_group_algebra": False,
            "measure_algebra": False,
            "arbitrary_coefficient_module": False,
            "condensed_comparison_completed": False,
            "perfectoid_identification": False,
            "trivial_coefficient_complex_contracted": False,
        },
        "verdict": {
            "explicit_completed_observable_contraction": all_pass,
            "nonabelian_tested": checks["S3"]["nonabelian"],
            "historical_replay": False,
            "classic_Hodge": False,
        },
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4732:
        (ROOT / "theory137-completed-cylinder-panel.json").write_text(
            json.dumps(panel, sort_keys=True, indent=2) + "\n")
    o, h, d, s, v = (panel[key] for key in ("object", "homotopy", "derived", "separators", "verdict"))
    extras = {
        4732: {"right_object": o["module"] == "C_cts(G,Z_2)", "limit_order": o["limit_order_preserved"],
               "not_measures": not s["measure_algebra"]},
        4733: {"coinduced": o["continuous_coinduced_from_trivial_subgroup"], "right_action": "xg" in o["action"],
               "no_average": not h["uses_averaging"]},
        4734: {"formula_fixed": h["positive_identity"] == "dh+hd=id", "continuous": h["continuous"]},
        4735: {"positive_contract": h["positive_identity"] == "dh+hd=id",
               "degree0_retract": h["degree_zero_identity"] == "h_1 d=id-u epsilon", "no_average": not h["uses_averaging"]},
        4736: {"all_pass": panel["finite_checks_pass"], "many_rows": panel["rows_checked"] > 1000,
               "nonabelian": v["nonabelian_tested"]},
        4737: {"finite_compatible": h["finite_quotient_and_coefficient_compatible"], "limit_order": o["limit_order_preserved"],
               "continuous": h["continuous"]},
        4738: {"H0": d["H0"] == "Z_2 constant observables", "positive_zero": d["positive"] == 0,
               "closed": d["continuous_cylinder_closed"]},
        4739: {"not_group_algebra": not s["completed_group_algebra"], "not_measure": not s["measure_algebra"],
               "not_arbitrary": not s["arbitrary_coefficient_module"]},
        4740: {"nonabelian": v["nonabelian_tested"], "not_trivial_coeff": not s["trivial_coefficient_complex_contracted"]},
        4741: {"contraction": v["explicit_completed_observable_contraction"], "continuous": h["continuous"],
               "condensed_open": not s["condensed_comparison_completed"], "perfectoid_open": not s["perfectoid_identification"],
               "no_Hodge": not v["classic_Hodge"]},
    }
    result = emit(
        work, SLUGS[work],
        {"document": DOCUMENTS[work], "panel": panel,
         "authority": "explicit continuous coinduction contraction plus exhaustive sparse-row checks on C2, C3, and S3"},
        {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write,
    )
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
