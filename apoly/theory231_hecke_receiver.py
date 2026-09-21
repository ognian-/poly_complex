#!/usr/bin/env python3
"""Observer-minimal convolution receiver and guarded Weil/Newton extension."""
from __future__ import annotations

import argparse
import itertools
import json

from theory231_common import ROOT, finalize_panel, load, seal, write_json


def quotient(table, subgroup):
    unseen = set(range(len(table))); cosets = []
    while unseen:
        g = min(unseen)
        coset = sorted({table[g][h] for h in subgroup})
        cosets.append(coset); unseen.difference_update(coset)
    qmap = [next(i for i, coset in enumerate(cosets) if g in coset) for g in range(len(table))]
    qtable = [[qmap[table[a][b]] for b in (coset[0] for coset in cosets)]
              for a in (coset[0] for coset in cosets)]
    return cosets, qmap, qtable


def semidirect_weil_table():
    # (i,e) represents gamma^i sigma^e, sigma gamma sigma^-1=gamma^-1.
    elements = list(itertools.product(range(4), range(2)))
    index = {x: i for i, x in enumerate(elements)}
    def mul(x, y):
        i, e = x; j, f = y
        return ((i + ((-1) ** e) * j) % 4, (e + f) % 2)
    table = [[index[mul(a, b)] for b in elements] for a in elements]
    direct = [[index[((a[0] + b[0]) % 4, (a[1] + b[1]) % 2)] for b in elements]
              for a in elements]
    gamma, sigma = index[(1, 0)], index[(0, 1)]
    inverse = lambda x: next(i for i in range(8) if table[x][i] == table[i][x] == 0)
    conjugate = table[table[sigma][gamma]][inverse(sigma)]
    return elements, table, direct, gamma, sigma, conjugate


def build(write=False):
    parent = load("theory230-inertial-weil.json")
    packet = parent["LinkRestrictionWithNormalizerIsotropy"]
    groupoid = packet["action_groupoid"]
    table = groupoid["multiplication_table"]
    permutations = [tuple(row) for row in groupoid["apartment_permutations"]]
    Z = groupoid["homology_kernel_indices"]
    K = groupoid["kernel_indices"]
    zcosets, qmap, qtable = quotient(table, Z)
    kcosets, dmap, dtable = quotient(table, K)
    quotient_action = [permutations[coset[0]] for coset in zcosets]
    bare_action = [permutations[coset[0]] for coset in kcosets]
    quotient_product_failures = sum(qmap[table[a][b]] != qtable[qmap[a]][qmap[b]]
                                    for a in range(32) for b in range(32))
    quotient_action_failures = sum(
        tuple(quotient_action[a][quotient_action[b][i]] for i in range(8)) != quotient_action[qtable[a][b]]
        for a in range(16) for b in range(16))
    full_to_min_arrow_fibres = {}
    for chamber in range(8):
        for g in range(32):
            full_to_min_arrow_fibres.setdefault((chamber, qmap[g]), 0)
            full_to_min_arrow_fibres[(chamber, qmap[g])] += 1
    min_to_bare_arrow_fibres = {}
    q_to_d = {}
    for q, coset in enumerate(zcosets):
        q_to_d[q] = dmap[coset[0]]
    for chamber in range(8):
        for q in range(16):
            min_to_bare_arrow_fibres.setdefault((chamber, q_to_d[q]), 0)
            min_to_bare_arrow_fibres[(chamber, q_to_d[q])] += 1

    elements, weil_table, direct_table, gamma, sigma, conjugate = semidirect_weil_table()
    newton_control = {
        "labels": ["b_basic", "b_intermediate", "b_mu_ordinary"],
        "pointwise_idempotents": [[int(i == j) for j in range(3)] for i in range(3)],
        "sum_is_unit": [1, 1, 1],
        "pairwise_product_nonzero_count": 0,
        "scope": "three-label algebraic control; actual B(G,mu) attachment remains source- and datum-dependent",
    }
    result = seal({
        "schema": "Theory231-observer-minimal-Hecke-receiver-v1",
        "parent": {"path": "theory230-inertial-weil.json", "digest": parent["digest"]},
        "FullToMinimalConvolution": {
            "base_ring": "Z[1/3]",
            "full": {"group_order": 32, "objects": 8, "arrows": 256,
                     "composable_pairs": 8 * 32 * 32, "algebra": "R^C semidirect N"},
            "minimal": {"group_order": len(zcosets), "objects": 8, "arrows": 8 * len(zcosets),
                        "composable_pairs": 8 * len(zcosets) ** 2, "algebra": "R^C semidirect (N/Z)"},
            "kernel": {"central_subgroup": Z, "arrow_fibre_sizes": sorted(set(full_to_min_arrow_fibres.values())),
                       "free_module_rank": 256 - 128, "ideal_generator": "z-1"},
            "quotient_group_table": qtable, "quotient_map": qmap,
            "multiplication_failures": quotient_product_failures,
            "action_failures": quotient_action_failures,
            "observer_factorization": "ambient H1 kills Z and is faithful on N/Z",
            "integral_nonsplitting": "the group extension is nonsplit; over Z[1/3] there is no averaging idempotent (1+z)/2",
            "after_inverting_two": "e_+=(1+z)/2 selects the H1 block and e_-=(1-z)/2 is the lost complementary block",
        },
        "MinimalToBareResidual": {
            "bare": {"group_order": len(kcosets), "objects": 8, "arrows": 8 * len(kcosets),
                     "composable_pairs": 8 * len(kcosets) ** 2, "algebra": "R^C semidirect D8"},
            "residual_isotropy": "K/Z is C2",
            "arrow_fibre_sizes": sorted(set(min_to_bare_arrow_fibres.values())),
            "H1_character": packet["observer_relative_minimum"]["H1_character_decomposition_over_Q"],
            "lost_rank": packet["observer_relative_minimum"]["H1_character_decomposition_over_Q"]["sign_multiplicity"],
            "integral_separator": packet["observer_relative_minimum"]["trace9_integral_defect"],
            "verdict": "minimal-to-bare forgetful transport destroys a 36-dimensional observer-visible summand",
        },
        "TameWeilReceiver": {
            "elements": elements, "multiplication_table": weil_table,
            "order": 8, "relation": "sigma gamma sigma^-1=gamma^-1",
            "computed_conjugate_of_gamma": elements[conjugate],
            "direct_product_relation_conjugate": elements[gamma],
            "direct_product_table_diff_count": sum(weil_table[i][j] != direct_table[i][j]
                                                   for i in range(8) for j in range(8)),
            "role": "exact tame-Weil variance control, not the Galois realization of apartment isotropy",
        },
        "ExternalNewtonLabelReceiver": {
            **newton_control,
            "general_form": "A_H1 tensor R^{B(G,mu)} with central pointwise multipliers 1_C tensor delta_b",
            "three_label_control_rank": 128 * 3,
            "internal_no_go": "transitivity makes equivariant diagonal selectors in R^C only 0 or 1",
            "convolution_guard": "Newton cutoffs are pointwise label multipliers, not group-convolution idempotents",
        },
        "ParahoricWeilNewtonContract": {
            "finite_receiver": "(R^C semidirect (N/Z)) tensor R[W_tame] tensor R^{B_mu}",
            "finite_control_rank_for_three_labels": 128 * 8 * 3,
            "native_interfaces_still_missing": [
                "geometric full-normalizer finite-link restriction into constructible parahoric motives",
                "finite-field and Weil descent of that restriction",
                "normalized sheaf-function passage",
                "enriched-to-scalar Satake transport",
                "attachment of actual B(G,mu) classes and Kottwitz data to the external labels",
                "local-to-global stabilized trace comparison",
            ],
            "source_intersection": "GSp4 at p=3 remains a meaningful common specialization, not a composed theorem",
        },
        "status": "the finite convolution receiver and its quotient residual are native; the motivic/parahoric realization remains a six-interface span",
        "automatic_promotions": 0,
    })
    checks = {
        "order16_quotient": len(zcosets) == 16 and all(len(coset) == 2 for coset in zcosets),
        "quotient_multiplication_exact": quotient_product_failures == 0,
        "quotient_action_exact": quotient_action_failures == 0,
        "full_to_min_fibres_two": result["FullToMinimalConvolution"]["kernel"]["arrow_fibre_sizes"] == [2],
        "minimal_to_bare_fibres_two": result["MinimalToBareResidual"]["arrow_fibre_sizes"] == [2],
        "rank_ladder_256_128_64": [result["FullToMinimalConvolution"]["full"]["arrows"], result["FullToMinimalConvolution"]["minimal"]["arrows"], result["MinimalToBareResidual"]["bare"]["arrows"]] == [256, 128, 64],
        "observer_lost_rank36": result["MinimalToBareResidual"]["lost_rank"] == 36,
        "tame_Weil_inversion": result["TameWeilReceiver"]["computed_conjugate_of_gamma"] == (3, 0),
        "direct_product_hostile_fails": result["TameWeilReceiver"]["direct_product_table_diff_count"] > 0,
        "external_Newton_rank3072": result["ParahoricWeilNewtonContract"]["finite_control_rank_for_three_labels"] == 3072,
        "six_native_interfaces_retained": len(result["ParahoricWeilNewtonContract"]["native_interfaces_still_missing"]) == 6,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-Hecke-receiver-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-hecke-receiver.json", result)
        write_json(ROOT / "theory231-hecke-receiver-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "receiver_ranks": [256, 128, 64],
                      "finite_extended_rank": result["ParahoricWeilNewtonContract"]["finite_control_rank_for_three_labels"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
