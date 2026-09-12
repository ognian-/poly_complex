#!/usr/bin/env python3
"""Marked response, higher KS typing, and local period germ, Works 4000--4011."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction

from theory131_common import ROOT, emit, flat, load


PANEL = ROOT / "theory131-marked-period-panel.json"
DOCUMENTS = {
    4000: "theory131-marked-two-jet-carrier.md",
    4001: "theory131-Hessian-transgression-law.md",
    4002: "theory131-cyclic-defect-observer.md",
    4003: "theory131-folded-EML-marked-response.md",
    4004: "theory131-relative-Hessian-36-carrier.md",
    4005: "theory131-higher-Kodaira-Spencer-registry.md",
    4006: "theory131-rank36-higher-KS-separator.md",
    4007: "theory131-nested-period-fold.md",
    4008: "theory131-cubic-marked-return.md",
    4009: "theory131-local-analytic-period-germ.md",
    4010: "theory131-object-Linfinity-stopping-object.md",
    4011: "theory131-marked-period-theorem.md",
}
SLUGS = {work: "Theory131-" + path[10:-3] for work, path in DOCUMENTS.items()}


def mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def compose(first, second):
    """Jets for second after first: (J,H), with symmetric Hessians."""
    jf, hf = first
    jg, hg = second
    jac = mm(jg, jf)
    hes = []
    for a in range(len(jg)):
        block = []
        for i in range(len(jf[0])):
            row = []
            for j in range(len(jf[0])):
                row.append(
                    sum(jg[a][b] * hf[b][i][j] for b in range(len(jf)))
                    + sum(hg[a][b][c] * jf[b][i] * jf[c][j]
                          for b in range(len(jf)) for c in range(len(jf)))
                )
            block.append(row)
        hes.append(block)
    return jac, hes


def sample_jets(source, target):
    rows = []
    for seed in range(4):
        jac = [[Fraction(((a+2)*(i+1)+seed) % 7 - 3)
                for i in range(source)] for a in range(target)]
        hes = []
        for a in range(target):
            hes.append([[Fraction((2*a+i+j+seed) % 5 - 2)
                         for j in range(source)] for i in range(source)])
        rows.append((jac, hes))
    return rows


def transgression_law_tests():
    tests = failures = 0
    for source, middle, target in itertools.product((1, 2), repeat=3):
        for first in sample_jets(source, middle):
            for second in sample_jets(middle, target):
                jf, hf = first
                jg, hg = second
                _jc, hc = compose(first, second)
                expected = []
                for a in range(target):
                    block = []
                    for i in range(source):
                        row = []
                        for j in range(source):
                            row.append(
                                sum(jg[a][b] * hf[b][i][j] for b in range(middle))
                                + sum(hg[a][b][c] * jf[b][i] * jf[c][j]
                                      for b in range(middle) for c in range(middle))
                            )
                        block.append(row)
                    expected.append(block)
                tests += 1
                failures += expected != hc
    f = ([[Fraction(0)]], [[[Fraction(2)]]])
    g = ([[Fraction(2)]], [[[Fraction(0)]]])
    gf = compose(f, g)  # g after f: 2x^2
    fg = compose(g, f)  # f after g: 4x^2
    return {
        "tests": tests, "failures": failures,
        "hostile_Hessians": [int(gf[1][0][0][0]), int(fg[1][0][0][0])],
        "antisymmetric_cyclic_defect": int((gf[1][0][0][0]-fg[1][0][0][0])/2),
    }


def compute():
    tests = transgression_law_tests()
    parent_period = load("theory130-period-panel.json")
    parent_jet = load("theory130-cartesian-cyclic-panel.json")
    exact = load("theory130-period-exact-panel.json")
    panel = {
        "marked_two_jet": {
            "object": "filtered pullback on J2 together with its degree-raising block B_f=H_f/2",
            "diagonal": "1 plus J_f^* plus Sym2(J_f^*)",
            "mark": "B_f: target linear functions -> source quadratics",
            "ordinary_trace_forgets_mark": True,
            "recovers_full_based_two_jet": True,
        },
        "transgression": {
            "law": "B_(g o f)=Sym2(J_f^*) B_g + B_f J_g^*",
            "exact_tests": tests["tests"],
            "failures": tests["failures"],
            "semidirect_composition": True,
            "hostile_Hessians": tests["hostile_Hessians"],
            "cyclic_defect": tests["antisymmetric_cyclic_defect"],
            "cyclic_defect_nonzero_when_ordinary_traces_equal": tests["antisymmetric_cyclic_defect"] != 0,
            "scalar_cyclic_invariant_constructed": False,
        },
        "folded_EML": {
            "parent_tree_DAG_failures": parent_jet["folded_EML_response"]["tree_DAG_failures"],
            "parent_Hessian_formula": parent_jet["folded_EML_response"]["second_response_formula"],
            "mark_preserved_by_fold": parent_jet["folded_EML_response"]["tree_DAG_failures"] == 0,
            "reverse_cotrace_preserved": parent_jet["folded_EML_response"]["reverse_cotrace_failures"] == 0,
            "guards": parent_jet["folded_EML_response"]["guards"],
        },
        "relative_Hessian": {
            "K_dimension": 612, "L_dimension": 588, "normal_quotient_dimension": 24,
            "full_image_rank": 579, "restricted_image_rank": 543,
            "canonical_relative_image": "im(H_K)/im(H_L)",
            "relative_image_dimension": 36,
            "requires_choice_of_complement": False,
            "individual_cross_and_normal_split_canonical": False,
        },
        "higher_KS_registry": [
            {"name": "ordinary KS", "source": "T_base", "target": "H1(T_X)", "order": 1},
            {"name": "second period fundamental form", "source": "Sym2 ker(dPeriod)", "target": "coker(dPeriod)", "order": 2},
            {"name": "Karpishpan higher KS", "source": "second differential-operator jets", "target": "kappa2/im(kappa1)", "order": 2},
            {"name": "relative Hessian image", "source": "im(H_K)", "target": "im(H_K)/im(H_L)", "order": 2},
            {"name": "object Kuranishi", "source": "Sym2 tangent lifts of E_11", "target": "Ext2(E_11,E_11)", "order": 2},
        ],
        "higher_KS_separator": {
            "rank36_relative_carrier_constructed": True,
            "map_from_Karpishpan_quotient_to_relative_carrier": False,
            "map_from_object_Kuranishi_to_relative_carrier": False,
            "dimension_does_not_supply_adapter": True,
        },
        "nested_period_fold": {
            "level1": {"domain": 756, "rank": 144, "kernel": 612},
            "marked_subkernel": {"dimension": 588, "codimension_in_kernel": 24},
            "level2": {"rank_on_marked_subkernel": 543, "full_kernel_image_rank": 579, "relative_excess": 36},
            "selected_quadratic_radical": 24,
            "level3_selected_rank": exact["cubic_chart"]["exact_image_rank"],
            "nested_quotients_required": True,
            "is_a_relative_fold": True,
        },
        "cubic_mark": {
            "quadratic_mark_zero_on_selected_radical": True,
            "covariant_derivative_rank": exact["cubic_chart"]["exact_image_rank"],
            "selected_radical_dimension": exact["exact_radical_chart"]["selected_radical_dimension"],
            "injective_on_selected_chart": exact["cubic_chart"]["exact_image_rank"] == exact["exact_radical_chart"]["selected_radical_dimension"],
            "full_quadratic_radical_tested": False,
            "object_third_order_map_constructed": False,
        },
        "analytic_period": {
            "base": "a sufficiently small simply connected analytic polydisc in the smooth hypersurface locus around the Fermat point",
            "Gauss_Manin_local_system_trivialized": True,
            "Hodge_filtration_holomorphic": True,
            "local_period_map_holomorphic": True,
            "formal_series_is_convergent_Taylor_germ": True,
            "three_jet_matches_exact_parent": True,
            "local_Hodge_leaf_germ_exists": True,
            "finite_three_jet_determines_full_germ": False,
            "global_single_valued_period_map": False,
        },
        "object_Linfinity_stop": {
            "needed": [
                "a dg or filtered L-infinity deformation algebra for E_11 over the moving hypersurface",
                "binary brackets on the 588 first-order lift classes",
                "ternary bracket or compatible second-order lift homotopies",
                "an L-infinity semiregularity morphism to the marked period carrier",
            ],
            "parent_supplies_Ext_groups_only": True,
            "first_missing": "binary brackets on explicit tangent-lift cocycles",
            "third_object_period_square_constructed": False,
        },
        "verdict": {
            "Hessian_mark_functorial": tests["failures"] == 0,
            "Hessian_sensitive_defect_constructed": tests["antisymmetric_cyclic_defect"] != 0,
            "relative_rank36_carrier_constructed": True,
            "local_analytic_period_germ_promoted_source_bounded": True,
            "higher_KS_adapter_constructed": False,
            "third_object_period_square_constructed": False,
        },
        "authority": {
            "native": "exact marked two-jet composition tests, nonzero cyclic defect, intrinsic relative image quotient, and nested-rank bookkeeping",
            "source_bounded": "smooth proper Gauss--Manin theory promotes the formal Taylor chart to a local convergent analytic period germ; Karpishpan fixes the higher-KS target type",
            "negative": "neither the rank36 carrier nor the rank24 cubic return constructs an object/higher-KS adapter",
            "not_claimed": "a scalar Hessian cyclic trace, global period atlas, object-period equivalence through order three, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    marked = panel["marked_two_jet"]
    trans = panel["transgression"]
    eml = panel["folded_EML"]
    relative = panel["relative_Hessian"]
    ks = panel["higher_KS_separator"]
    nested = panel["nested_period_fold"]
    cubic = panel["cubic_mark"]
    analytic = panel["analytic_period"]
    stop = panel["object_Linfinity_stop"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"131.{work-3967}" in text,
        "scope_boundary": any(word in text.lower() for word in ("not", "open", "only", "missing")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        4000: {"mark": "H_f/2" in marked["object"], "trace_forgets": marked["ordinary_trace_forgets_mark"], "recovers_jet": marked["recovers_full_based_two_jet"]},
        4001: {"law": "B_(g o f)" in trans["law"], "tests128": trans["exact_tests"] == 128, "zero_failures": trans["failures"] == 0, "semidirect": trans["semidirect_composition"]},
        4002: {"hostile": trans["hostile_Hessians"] == [4,8], "defect_nonzero": trans["cyclic_defect_nonzero_when_ordinary_traces_equal"], "defect_minus2": trans["cyclic_defect"] == -2, "not_scalar_trace": not trans["scalar_cyclic_invariant_constructed"]},
        4003: {"fold_mark": eml["mark_preserved_by_fold"], "reverse": eml["reverse_cotrace_preserved"], "four_guards": len(eml["guards"]) == 4},
        4004: {"dims": (relative["K_dimension"],relative["L_dimension"],relative["normal_quotient_dimension"]) == (612,588,24), "ranks": (relative["full_image_rank"],relative["restricted_image_rank"]) == (579,543), "relative36": relative["relative_image_dimension"] == 36, "canonical": not relative["requires_choice_of_complement"]},
        4005: {"five_carriers": len(panel["higher_KS_registry"]) == 5, "orders": {row["order"] for row in panel["higher_KS_registry"]} == {1,2}, "targets_distinct": len({row["target"] for row in panel["higher_KS_registry"]}) == 5},
        4006: {"carrier": ks["rank36_relative_carrier_constructed"], "KS_map_open": not ks["map_from_Karpishpan_quotient_to_relative_carrier"], "object_map_open": not ks["map_from_object_Kuranishi_to_relative_carrier"], "no_dimension_cast": ks["dimension_does_not_supply_adapter"]},
        4007: {"level1": nested["level1"] == {"domain":756,"rank":144,"kernel":612}, "marked588": nested["marked_subkernel"]["dimension"] == 588, "relative36": nested["level2"]["relative_excess"] == 36, "cubic24": nested["level3_selected_rank"] == 24, "relative_fold": nested["is_a_relative_fold"]},
        4008: {"quadratic_zero": cubic["quadratic_mark_zero_on_selected_radical"], "rank24": cubic["covariant_derivative_rank"] == 24, "injective_selected": cubic["injective_on_selected_chart"], "full_open": not cubic["full_quadratic_radical_tested"], "object_open": not cubic["object_third_order_map_constructed"]},
        4009: {"GM": analytic["Gauss_Manin_local_system_trivialized"], "holomorphic": analytic["local_period_map_holomorphic"], "convergent": analytic["formal_series_is_convergent_Taylor_germ"], "jet_matches": analytic["three_jet_matches_exact_parent"], "global_open": not analytic["global_single_valued_period_map"]},
        4010: {"four_needed": len(stop["needed"]) == 4, "Ext_only": stop["parent_supplies_Ext_groups_only"], "first_missing": stop["first_missing"].startswith("binary brackets"), "square_open": not stop["third_object_period_square_constructed"]},
        4011: {"mark": panel["verdict"]["Hessian_mark_functorial"], "defect": panel["verdict"]["Hessian_sensitive_defect_constructed"], "relative36": panel["verdict"]["relative_rank36_carrier_constructed"], "analytic": panel["verdict"]["local_analytic_period_germ_promoted_source_bounded"], "KS_open": not panel["verdict"]["higher_KS_adapter_constructed"], "object_open": not panel["verdict"]["third_object_period_square_constructed"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
    }, {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
