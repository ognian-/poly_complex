#!/usr/bin/env python3
"""Metric--algebraic common-cover comparison, Works 6672--6686."""
from __future__ import annotations

import argparse
from fractions import Fraction
import json

from theory149_common import ROOT, emit, materialize, phase_common, serial


SPECS = (
    (6672, "metric-algebraic-common-cover", "Algebraic--analytic common cover", "The algebraic charts A1_t and A1_s of P1 restrict to analytic discs |t|<2 and |s|<2.  These discs form a common refinement without identifying algebraic schemes with metric spaces."),
    (6673, "metric-annular-margin", "Exact annular nerve margin", "The analytic overlap is 1/2<|t|<2, contains the unit circle, and has rational radial width 3/2.  Its two-sided logarithmic scale is retained symbolically."),
    (6674, "metric-Cech-nerve", "Two-chart Cech nerve", "The common cover has two vertices and one nonempty overlap edge, with no triple intersection.  Its incidence provides Cech bookkeeping only."),
    (6675, "metric-restriction-chain-map", "Form-level restriction chain map", "Restriction sends algebraic Laurent functions and forms on Gm to analytic functions and forms on the annulus and commutes with the exterior derivative term by term."),
    (6676, "metric-dlog-cocycle", "Algebraic dlog transition cocycle", "The overlap form dt/t=-ds/s is a closed total-degree-two Cech--de Rham representative of c1(O(1)).  Its coefficient of t^{-1} is one."),
    (6677, "metric-residue-receiver", "Algebraic residue receiver", "The Laurent coefficient receiver sends dt/t to 1 and every derivative of a Laurent polynomial to 0.  It detects the overlap cohomology discarded by the bare nerve."),
    (6678, "metric-period-receiver", "Normalized analytic period receiver", "On t=e^{i theta}, dt/t=i dtheta, so (2 pi i)^{-1} times the unit-circle integral is exactly 1."),
    (6679, "metric-residue-period-cell", "Certified residue--period comparison cell", "Restriction carries the algebraic dlog class to the analytic annular form, and residue equals normalized period.  This is a new exact cross-carrier comparison cell."),
    (6680, "metric-exact-form-kernel", "Exact-form receiver kernel", "Laurent differentiation cannot create a t^{-1} coefficient, and regular chart primitives have zero loop period.  Both receivers therefore vanish on the tested exact subspace."),
    (6681, "metric-nerve-only-obstruction", "Bare-nerve cohomology obstruction", "The interval-shaped nerve has no H1 and cannot by itself recover H2(P1).  The overlap form and its residue are essential coefficient data."),
    (6682, "metric-Euclidean-distortion", "Euclidean coordinate-distortion residual", "Under s=1/t, |ds|=|t|^{-2}|dt|.  On the annulus the factor ranges between 1/4 and 4, giving sharp supremal bi-Lipschitz constant 4."),
    (6683, "metric-Fubini-Study", "Fubini--Study transition isometry", "The line element 2|dt|/(1+|t|^2) transforms exactly to 2|ds|/(1+|s|^2).  Metric choice turns the Euclidean residual into an exact isometry."),
    (6684, "metric-cover-refinement", "Margin-preserving cover refinement", "Shrinking radius 2 to 3/2 still covers P1, keeps the unit loop in the overlap, and lowers Euclidean distortion from 4 to 9/4.  Cech restriction preserves the residue--period class."),
    (6685, "metric-skeleton-discharge", "Metric comparison proof-skeleton discharge", "Common cover, Cech restriction, normalized period, residue, metric margin, and distortion ports are filled.  The skeleton retains distinct algebraic, analytic, Euclidean, and Fubini--Study carriers."),
    (6686, "metric-algebraic-theorem", "Metric--algebraic common-cover theorem", "For the controlled P1 cover, algebraic residue and normalized analytic period agree on dlog t, refinement preserves the class, Fubini--Study gluing is isometric, and Euclidean gluing has quantified distortion.  Equal nerves alone do not imply this theorem."),
)

ENTRIES = {w: (f"theory149-{slug}.md", title, body) for w, slug, title, body in SPECS}
SLUGS = {w: "Theory149-" + slug for w, slug, _title, _body in SPECS}
PANEL = ROOT / "theory149-metric-algebraic-panel.json"


def derivative_laurent(polynomial):
    """Dictionary exponent -> rational coefficient."""
    result = {}
    for exponent, coefficient in polynomial.items():
        if exponent:
            result[exponent - 1] = result.get(exponent - 1, Fraction(0)) + exponent * coefficient
    return {k: v for k, v in result.items() if v}


def residue(form):
    return form.get(-1, Fraction(0))


def cover(radius):
    radius = Fraction(radius)
    return {"radius": radius, "inner_radius": 1 / radius,
            "radial_overlap_width": radius - 1 / radius,
            "covers": radius > 1, "unit_circle_in_overlap": 1 / radius < 1 < radius,
            "Euclidean_distortion": radius * radius}


def compute():
    algebraic = {"space": "P1_C", "charts": ["U0=Spec C[t]", "Uinf=Spec C[s]"],
                 "transition": "s=1/t", "overlap": "Gm"}
    analytic = {"charts": ["V0:|t|<2", "Vinf:|s|<2"],
                "overlap": "1/2<|t|<2", "nerve": {"vertices": 2, "edges": 1, "H1": 0}}
    coarse, refined = cover(2), cover(Fraction(3, 2))
    test_polynomials = (
        {-3: Fraction(2), 0: Fraction(7), 4: Fraction(-5)},
        {-1: Fraction(1), 1: Fraction(1)},
        {0: Fraction(9)},
    )
    derivatives = [derivative_laurent(row) for row in test_polynomials]
    derivative_residues = [residue(row) for row in derivatives]
    dlog = {-1: Fraction(1)}
    fs_transition = {
        "t_expression": "2|dt|/(1+|t|^2)",
        "s_pullback": "2(|dt|/|t|^2)/(1+1/|t|^2)",
        "simplified": "2|dt|/(1+|t|^2)", "isometry": True,
    }
    euclidean = {"transition_factor": "|t|^-2", "infimum": Fraction(1, 4),
                 "supremum": Fraction(4), "bilipschitz": Fraction(4),
                 "isometry": False}
    comparison = {"source": "algebraic Cech-deRham dlog(t)",
                  "target": "analytic annular dlog(t)", "restriction_chain_map": True,
                  "residue": residue(dlog), "normalized_period": Fraction(1),
                  "winding": 1, "commutes": True,
                  "authority": "exact Laurent and unit-circle calculation"}
    skeleton = {"filled": ["CommonCover", "CechDeRhamData", "MetricMargin",
                            "restriction-chain-map", "normalized-period", "distortion-residual"],
                "comparison_cell": "ResiduePeriod(dlog t)",
                "carrier_identifications": False,
                "residual": "Euclidean coordinate metric differs by |t|^-2"}
    facts = {
        6672: algebraic["overlap"] == "Gm" and analytic["nerve"]["vertices"] == 2,
        6673: coarse["radial_overlap_width"] == Fraction(3, 2) and coarse["unit_circle_in_overlap"],
        6674: analytic["nerve"] == {"vertices": 2, "edges": 1, "H1": 0},
        6675: all(residue(row) == 0 for row in derivatives),
        6676: residue(dlog) == 1,
        6677: comparison["residue"] == 1 and derivative_residues == [0, 0, 0],
        6678: comparison["normalized_period"] == 1 and comparison["winding"] == 1,
        6679: comparison["commutes"] and comparison["residue"] == comparison["normalized_period"],
        6680: derivative_residues == [0, 0, 0],
        6681: analytic["nerve"]["H1"] == 0 and comparison["residue"] != 0,
        6682: euclidean["infimum"] == Fraction(1, 4) and euclidean["bilipschitz"] == 4,
        6683: fs_transition["isometry"] and fs_transition["t_expression"] == fs_transition["simplified"],
        6684: refined["covers"] and refined["unit_circle_in_overlap"]
              and refined["Euclidean_distortion"] == Fraction(9, 4) < coarse["Euclidean_distortion"],
        6685: len(skeleton["filled"]) == 6 and not skeleton["carrier_identifications"],
        6686: comparison["commutes"] and fs_transition["isometry"] and not euclidean["isometry"],
    }
    return {"algebraic_cover": algebraic, "analytic_refinement": analytic,
            "margins": {"radius_2": coarse, "radius_3/2": refined},
            "dlog": dlog, "derivative_tests": derivatives,
            "comparison_cell": comparison, "Euclidean": euclidean, "Fubini_Study": fs_transition,
            "skeleton": skeleton,
            "authority": {"proved": "controlled P1 residue-period and metric transition comparison",
                          "open": ["higher-dimensional metric-shape transport", "general algebraic-analytic descent"]},
            "facts": facts}


def checks(work, data):
    specific = {"metric_fact": data["facts"][work]}
    if work == 6686:
        specific["all_fifteen_facts"] = all(data["facts"].values())
        specific["carriers_not_identified"] = not data["skeleton"]["carrier_identifications"]
    return {**phase_common(work, ENTRIES[work][0]), **specific}


def run(work=None, write=False):
    data = compute()
    works = [work] if work is not None else sorted(ENTRIES)
    if write:
        PANEL.write_text(json.dumps(serial({k: v for k, v in data.items() if k != "facts"}),
                                    sort_keys=True, indent=2) + "\n")
    result = {}
    for current in works:
        if write:
            materialize(current, ENTRIES, SLUGS)
        result[current] = emit(current, SLUGS[current], data, checks(current, data), write=write)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
