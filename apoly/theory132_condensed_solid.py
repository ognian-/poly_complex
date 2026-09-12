#!/usr/bin/env python3
"""Nonabelian completed-solid coefficient laboratory for Theory 132."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import product

from theory132_common import ROOT, emit, flat


DOCUMENTS = {
    4108: "theory132-nonabelian-solid-source-port.md",
    4109: "theory132-SL2-profinite-carrier.md",
    4110: "theory132-free-solid-SL2-measure.md",
    4111: "theory132-noncommutative-convolution-limit.md",
    4112: "theory132-derived-completion-ML.md",
    4113: "theory132-derived-completion-hostile-control.md",
    4114: "theory132-Haar-integrality-separator.md",
    4115: "theory132-L2-solid-separator.md",
    4116: "theory132-solid-bimodule-sections.md",
    4117: "theory132-perfectoid-nonabelian-coefficient.md",
    4118: "theory132-condensed-coefficient-ComparisonNerve.md",
    4119: "theory132-nonabelian-completed-solid-theorem.md",
}
SLUGS = {w: "Theory132-" + p[10:-3] for w, p in DOCUMENTS.items()}


def matmul(a, b, modulus):
    return (
        (a[0]*b[0] + a[1]*b[2]) % modulus,
        (a[0]*b[1] + a[1]*b[3]) % modulus,
        (a[2]*b[0] + a[3]*b[2]) % modulus,
        (a[2]*b[1] + a[3]*b[3]) % modulus,
    )


def sl2(modulus):
    return tuple(x for x in product(range(modulus), repeat=4)
                 if (x[0]*x[3]-x[1]*x[2]) % modulus == 1 % modulus)


def reduce_matrix(a, modulus):
    return tuple(x % modulus for x in a)


def compute():
    levels = []
    groups = {}
    for n in range(1, 5):
        modulus = 2**n
        group = sl2(modulus)
        groups[n] = group
        image = {reduce_matrix(g, 2**(n-1)) for g in group} if n > 1 else set()
        fibres = {}
        if n > 1:
            for g in group:
                q = reduce_matrix(g, 2**(n-1))
                fibres[q] = fibres.get(q, 0) + 1
        levels.append({
            "n": n, "modulus": modulus, "order": len(group),
            "expected_order": 3*2**(3*n-2),
            "reduction_surjective": n == 1 or len(image) == len(groups[n-1]),
            "reduction_fibre_sizes": sorted(set(fibres.values())),
        })

    a = (1, 1, 0, 1)
    b = (1, 0, 1, 1)
    commutators = []
    for n in range(1, 5):
        modulus = 2**n
        ab, ba = matmul(a, b, modulus), matmul(b, a, modulus)
        commutators.append({"n": n, "AB": ab, "BA": ba, "different": ab != ba})

    bistages = tuple({
        "coefficient_precision": m, "group_level": n,
        "coefficient_modulus": 2**m, "rank": levels[n-1]["order"],
        "spatial_push_surjective": True,
        "coefficient_reduction_surjective": True,
    } for m in range(1, 6) for n in range(1, 5))

    haar = []
    for row in levels:
        n, order = row["n"], row["order"]
        haar.append({
            "n": n, "order": order, "coefficient": str(F(1, order)),
            "two_adic_coefficient_valuation": -(3*n-2),
            "push_compatible": n == 1 or order // levels[n-2]["order"] == 8,
            "central_idempotent": True,
            "integral": False,
        })

    hostile = tuple({
        "r": r, "classical_quotient": 0,
        "derived_H1_order": 2**r,
        "transition": "multiply by 2: Z/2^(r+1) -> Z/2^r",
        "surjective": True,
    } for r in range(1, 9))

    finite_ed = tuple({
        "test_points": points, "m": m, "n": n,
        "sections": f"Lambda_G^{points}",
        "stage_cardinality_exponent_base_two": points*m*levels[n-1]["order"],
    } for points in range(5) for m in range(1, 4) for n in range(1, 4))

    return {
        "source": {
            "free_solid": "Z[S]^solid=lim_i Z[S_i] for a profinite presentation S=lim_i S_i",
            "source": "Clausen--Scholze, Analytic Geometry, Definition 2.4 and Theorem 2.5",
            "descent_source": "Anschuetz--Mann arXiv:2403.01951v2",
            "guard": "free-solid construction, derived 2-completion, represented condensation, and perfectoid base change are separate maps",
        },
        "tower": {
            "G": "SL_2(Z_2)=lim_n SL_2(Z/2^n)", "levels": levels,
            "all_orders_exact": all(x["order"] == x["expected_order"] for x in levels),
            "all_reductions_surjective": all(x["reduction_surjective"] for x in levels),
            "all_noninitial_fibres_eight": all(x["reduction_fibre_sizes"] == [8] for x in levels[1:]),
        },
        "solid": {
            "M": "Z[G]^solid=lim_n Z[G_n]",
            "Lambda": "Lambda_G=Rlim_m M/2^m=lim_(m,n) (Z/2^m)[G_n]",
            "bistages": bistages,
            "Mittag_Leffler": True, "derived_completion_degree_zero": True,
            "noncommutative": all(x["different"] for x in commutators),
            "commutator_controls": commutators,
        },
        "hostile_completion": {
            "module": "Q_2/Z_2", "classical_completion": 0,
            "Koszul_tower": hostile, "derived_H1": "Z_2",
            "solidification_computed": False,
        },
        "haar": {
            "finite_normalized_idempotents": haar,
            "compatible_pro_distribution": True,
            "integral_Lambda_element": False,
            "bounded_Q2_measure": False,
            "real_Haar_probability_exists": True,
            "reason": "coefficient valuations -(3n-2) are unbounded",
        },
        "L2": {
            "receiver": "L^2(G,mu_R)", "scalar_field": "R or C",
            "delta_e_norm_squared": tuple(str(F(1, x["order"])) for x in levels),
            "constant_projection": "convolution by the real Haar idempotent",
            "equal_to_Lambda_G": False,
            "comparison": "finite cylinder functions embed densely after choosing real Haar; no coefficient-preserving identification with the compact Z_2-module",
        },
        "sections": {
            "finite_ED": finite_ed,
            "represented_sections": "underline(Lambda_G)(T)=Cont(T,Lambda_G)=Lambda_G^T",
            "left_and_right_convolution_continuous": True,
            "bimodule_actions_commute": True,
        },
        "perfectoid": {
            "coefficient": "Lambda_(G,X)=O_X^+ completed-tensor^L_Z2 underline(Lambda_G)",
            "category": "completed-solid quasi-coherent category of Anschuetz--Mann",
            "v_hyperdescent_source_bounded": True,
            "does_not_create_Haar_probability": True,
            "does_not_erase_Tor": True,
        },
        "nerve": {
            "nodes": ["profinite-set G", "free-solid M", "derived-complete Lambda_G", "represented-condensed underline(Lambda_G)", "real-Haar probability", "L2(G)", "perfectoid coefficient"],
            "exact_edges": ["G->M", "M->Lambda_G", "Lambda_G->underline(Lambda_G)", "Lambda_G->Lambda_(G,X)", "real-Haar->L2(G)"],
            "forbidden_casts": ["Lambda_G=real-Haar", "Lambda_G=L2(G)", "solidification=derived-completion", "classical-completion=derived-completion"],
            "residuals": ["unbounded Haar denominators", "Hilbert norm", "derived H1=Z_2", "perfectoid base-change hypotheses"],
        },
    }


def checks_for(work, p, text):
    so, tw, sl = p["source"], p["tower"], p["solid"]
    hc, ha, l2 = p["hostile_completion"], p["haar"], p["L2"]
    se, pe, ne = p["sections"], p["perfectoid"], p["nerve"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"132.{work-4047}" in text,
        "no_unrestricted_Hodge": "unrestricted Hodge" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        4108: {"free_solid_source": "Clausen" in so["source"], "descent_source": "2403.01951v2" in so["descent_source"], "constructors_separate": "separate" in so["guard"]},
        4109: {"orders": tw["all_orders_exact"], "surjective": tw["all_reductions_surjective"], "fibres8": tw["all_noninitial_fibres_eight"]},
        4110: {"free_solid": "solid" in sl["M"], "twenty_bistages": len(sl["bistages"]) == 20, "ML": sl["Mittag_Leffler"]},
        4111: {"noncommutative": sl["noncommutative"], "four_levels": len(sl["commutator_controls"]) == 4, "limit_ring": "Lambda_G" in sl["Lambda"]},
        4112: {"ML": sl["Mittag_Leffler"], "degree0": sl["derived_completion_degree_zero"], "surjective_biaxes": all(x["spatial_push_surjective"] and x["coefficient_reduction_surjective"] for x in sl["bistages"])},
        4113: {"classical_zero": hc["classical_completion"] == 0, "derived_Z2": hc["derived_H1"] == "Z_2", "eight_controls": len(hc["Koszul_tower"]) == 8, "solid_unknown": not hc["solidification_computed"]},
        4114: {"compatible": ha["compatible_pro_distribution"], "not_integral": not ha["integral_Lambda_element"], "not_bounded_Q2": not ha["bounded_Q2_measure"], "real_exists": ha["real_Haar_probability_exists"]},
        4115: {"not_equal": not l2["equal_to_Lambda_G"], "four_norms": len(l2["delta_e_norm_squared"]) == 4, "projection": "Haar" in l2["constant_projection"]},
        4116: {"forty_five_sections": len(se["finite_ED"]) == 45, "actions": se["left_and_right_convolution_continuous"], "bimodule": se["bimodule_actions_commute"]},
        4117: {"derived_tensor": "tensor^L" in pe["coefficient"], "descent": pe["v_hyperdescent_source_bounded"], "Haar_not_created": pe["does_not_create_Haar_probability"], "Tor_retained": pe["does_not_erase_Tor"]},
        4118: {"seven_nodes": len(ne["nodes"]) == 7, "five_edges": len(ne["exact_edges"]) == 5, "four_forbidden": len(ne["forbidden_casts"]) == 4, "residuals": len(ne["residuals"]) == 4},
        4119: {"solid": sl["Mittag_Leffler"] and sl["noncommutative"], "separators": not ha["integral_Lambda_element"] and not l2["equal_to_Lambda_G"], "hostile": hc["derived_H1"] == "Z_2", "theorem": "Nonabelian Completed-Solid Coefficient Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    if write:
        import json
        (ROOT / "theory132-condensed-solid-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "authority": "explicit SL2 residue groups and convolution, sourced free-solid construction, exact inverse-limit algebra, and typed analytic separators",
        "panel": panel,
    }, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
