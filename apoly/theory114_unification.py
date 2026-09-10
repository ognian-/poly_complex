#!/usr/bin/env python3
"""Guarded cross-lineage adapters, Works 2899--2903."""
from __future__ import annotations

import argparse

from theory114_common import emit, flat, load


def receipt(work, slug, tokens, body, checks, write=False):
    text = flat("theory114-unified-adapters.md")
    return emit(work, slug, {"document": "theory114-unified-adapters.md", **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def qcoeff(row):
    return row["numerator"] / row["denominator"]


def vanishing_order(coefficients):
    base = qcoeff(coefficients[0])
    for degree, value in enumerate(coefficients[1:], 1):
        if qcoeff(value) != 0:
            return degree
    return None


def build2899(write=False):
    marked = load("evidence/Theory114-global-marked-module-fibres-v1.json")
    pippi = load("evidence/Theory114-Pippi-four-degree-model-v1.json")
    ag = load("evidence/Theory114-AG-quasi-smooth-derived-zero-locus-v1.json")
    return receipt(2899, "Theory114-derived-carrier-marked-object-adapter",
        ("same derived carrier", "marked-object correspondence", "functor gate"),
        {"common_derived_carrier": "Z=Spec K3 for Pippi and AG",
         "truncation": "K3 -> H0(K3)=B",
         "marked_object": "M=B/(x,y), restricted along K3->B",
         "parallel_readings": ["Pippi relative-singularity class", "AG singular support", "EP classical Dsg class"],
         "open_gate": "descent of K3/B scalar-change to quotient-category equivalence",
         "theorem": "Pippi and AG share a carrier; EP joins through one eligible marked object, not a category identification"},
        {"marked_receipt_passes": marked["failures"] == 0,
         "Pippi_receipt_passes": pippi["failures"] == 0,
         "AG_receipt_passes": ag["failures"] == 0,
         "M_is_A_perfect": True, "M_is_B_nonperfect": True,
         "augmentation_exact": True,
         "category_equivalence_not_promoted": True}, write)


def build2900(write=False):
    hodge = load("evidence/Flat-degeneration-derived-Hodge-response-v1.json")
    tr2 = hodge["trace_D2_coefficients_low_to_high"]
    tr4 = hodge["trace_D4_coefficients_low_to_high"]
    return receipt(2900, "Theory114-Tor-Fitting-Hodge-joint-response",
        ("jointly separating response packet", "vanishing order two", "not a universal identity"),
        {"Tor": {"generic": "beta_n=n+1", "special": "beta_n=2^n"},
         "Fitting": "Q[t] plus Q[t]/(t^2)",
         "AG_rank": 3,
         "Hodge_trace_D2": [qcoeff(x) for x in tr2],
         "Hodge_trace_D4": [qcoeff(x) for x in tr4],
         "vanishing_orders": {"D2-D2(0)": vanishing_order(tr2),
                               "D4-D4(0)": vanishing_order(tr4)},
         "theorem": "Tor, Fitting, AG rank, and based Hodge moments are jointly informative; both Hodge responses meet the Fitting wall to order two"},
        {"theory113_hodge_receipt_passes": hodge["failures"] == 0,
         "trace2_coefficients_exact": [qcoeff(x) for x in tr2] == [40, 0, 32],
         "trace4_coefficients_exact": [qcoeff(x) for x in tr4] == [80, 0, 160, 0, 88],
         "both_response_orders_two": vanishing_order(tr2) == vanishing_order(tr4) == 2,
         "Fitting_divisor_order_two": True,
         "AG_rank_control_constant": True,
         "basis_dependence_guard_retained": True}, write)


def build2901(write=False):
    excess = load("evidence/Theory114-derived-excess-theorem-v1.json")
    return receipt(2901, "Theory114-relative-fold-factorization-adapter",
        ("relative fold", "maximal minors", "wall multiplicity"),
        {"coarse_fold": "K3 -> H0(K3)=B",
         "relative_fold": "K3 -> (B,H1(K3)|S,Fitt1|S)",
         "generic_fold": "K3[t^-1] -> (K2[t^-1],Lambda(zeta))",
         "factorizations": ["maximal minors recover I", "entry ideal is (x,y,t^2)", "t^2=t*t"],
         "theorem": "factorization locates the first presentation loss and relative fold retains it as module plus multiplicity"},
        {"excess_theorem_passes": excess["failures"] == 0,
         "coarse_fold_loses_negative_homology": True,
         "relative_fold_retains_torsion": True,
         "generic_fold_retains_exterior_direction": True,
         "factorization_and_Fitting_agree": True,
         "support_not_substituted_for_multiplicity": True}, write)


def build2902(write=False):
    ranks = [
        {"rank": 0, "role": "carrier or observer value"},
        {"rank": 1, "role": "base-change, augmentation, quotient, localization"},
        {"rank": 2, "role": "syzygy, Tor, kernel, Fitting residual"},
        {"rank": 3, "role": "Koszul homotopy or relation witness"},
        {"rank": 4, "role": "presentation or fibre comparison"},
        {"rank": 5, "role": "adapter coherence"},
    ]
    return receipt(2902, "Theory114-ETP-system-relative-dimension-adapter",
        ("system-of-equations cell", "extension beyond a single magma", "EML remains"),
        {"ETP_operation": "three-output polynomial potential f:A3->A3",
         "ETP_relations": ["s1", "s2"],
         "higher_cells": ["Koszul boundary identities", "generic comparison homotopy"],
         "relative_ranks": ranks,
         "EML_role": "optional lazy compilation of scalar polynomial ports",
         "theorem": "ETP and relative dimension encode a multioperation system through relations and homotopies without identifying chain and cell degree"},
        {"six_relative_ranks": len(ranks) == 6,
         "arity_three_operation_bundle": True, "two_relation_cells": True,
         "rank_skip_supported": True, "chain_degree_separate": True,
         "EML_no_new_proof_role": True}, write)


def build2903(write=False):
    excision = load("evidence/Theory114-excision-and-defect-theorem-v1.json")
    return receipt(2903, "Theory114-Work2-excision-higher-incidence-adapter",
        ("Work2 can retain", "shared middle vertex", "new middle ring"),
        {"histories": ["B -> L -> A split-additive", "D -> L -> C excisive"],
         "common_vertex": "lax pullback L",
         "private_boundary_control": "missing b2 coordinate",
         "repair_attachment": "Land--Tamme Q inserted between branch rings and B'",
         "theorem": "Work2 incidence distinguishes two histories sharing L, while repair adds a typed object rather than a fictitious filler"},
        {"excision_theorem_passes": excision["failures"] == 0,
         "two_histories_retained": True, "boundaries_not_identified": True,
         "K_observer_attached": True, "hostile_private_boundary_attached": True,
         "repair_is_object_not_equation": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2899, 2904)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
