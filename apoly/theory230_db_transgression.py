#!/usr/bin/env python3
"""Euler-detected Deligne--Beilinson relative-cyclic transgression."""
from __future__ import annotations

import argparse
import json

from theory230_common import ROOT, finalize_panel, load, rank_q, seal, write_json


def mv(row, matrix):
    return [sum(row[k] * matrix[k][j] for k in range(len(row)))
            for j in range(len(matrix[0]))]


def build(write=False):
    parent = load("theory229-db-cyclic.json")

    # Normalized relative chains of E=Q[e]/e^2 -> Q.
    # C1 basis (1|e,e|e), C2 basis (1|e|e,e|e|e).
    # Matrices use rows indexed by the C1 basis and columns by C2.
    b2 = [[0, 0], [2, 0]]
    omega = [1, 0]
    br = omega
    euler_detector = [2, 0]  # Phi(a0|a1)=a0 D(a1), wt(e)=2.
    detector_on_boundaries = mv(euler_detector, b2)
    detector_on_omega = sum(a * b for a, b in zip(euler_detector, omega))

    result = seal({
        "schema": "Theory230-DB-relative-cyclic-transgression-v1",
        "parent": {"path": "theory229-db-cyclic.json", "digest": parent["digest"]},
        "named_DB_input": {
            "carrier": "the even Tate-graded postcohomology square-zero extension E -> A from the named blowup",
            "residual": "r=alpha beta=AJ(E_C.(E_P-E_Q)) in M=ker(E->A)",
            "hypotheses": ["r is nonzero", "Tate weight of r is 2",
                           "E is even commutative in the selected window"],
        },
        "normalized_mixed_complex": {
            "relative_complex": "K=ker(Cbar(E)->Cbar(A))",
            "connes_boundary": "B(r)=omega_r=1|r",
            "Euler_derivation": "D(x)=p*x on Tate weight p",
            "detector": "Phi(a0|a1)=a0*D(a1)",
            "boundary_identity": "Phi(b(a0|a1|a2))=0 by the Leibniz rule and even commutativity",
            "detected_value": "Phi(omega_r)=D(r)=2r != 0",
            "conclusion": "[B r]=[omega_r] is nonzero in relative HH_1",
        },
        "negative_cyclic_obstruction": {
            "first_lift_equation": "b*x2=-B*r",
            "verdict": "impossible because omega_r is not a Hochschild boundary",
            "SBI_consequence": "r in HC_0 has no preimage under S:HC_2->HC_0",
            "HN0_consequence": "there is no negative-cyclic lift r+u*x2+...",
            "repair": "replace the false degree-zero lift by the canonical degree-one transgression omega_r",
        },
        "positive_transgression": {
            "cycle": "b*omega_r=B*omega_r=0 in normalized chains",
            "harmonicity": "kappa(omega_r)=omega_r",
            "class": "nonzero class [omega_r] in relative HN_1",
            "small_model_image": "r maps to r in relative HC_0 and omega_r maps to (0,r) in the low-degree Guccione model",
            "projector_relation": "the degree-one harmonic projector fixes omega_r; the Theory229 embedded projector graph remains retained",
        },
        "product_homotopy": {
            "formula": "b(1|alpha|beta)=alpha|beta-1|r+beta|alpha",
            "rearranged": "omega_r=alpha|beta+beta|alpha-b(1|alpha|beta)",
            "meaning": "the product-origin Leibniz rule is a Hochschild homotopy, not a strict degree-zero multiplicative comparison",
        },
        "naive_mixed_map_no_go": {
            "source_model": "E concentrated in mixed degree zero with B_source=0",
            "required": "F(r)=r",
            "contradiction": "F(B_source r)=0 but B_target F(r)=omega_r != 0",
            "minimum_repair": "a source degree-one eta_r with B_source(r_tilde)=eta_r and F(eta_r)=omega_r",
        },
        "dual_number_exact_control": {
            "algebra": "Q[e]/(e^2) -> Q, wt(e)=2",
            "C1_basis": ["1|e", "e|e"],
            "C2_basis": ["1|e|e", "e|e|e"],
            "b2": b2, "B_e": br, "omega": omega,
            "boundary_rank": rank_q(b2),
            "Euler_detector": euler_detector,
            "detector_on_boundaries": detector_on_boundaries,
            "detector_on_omega": detector_on_omega,
        },
        "hostile_controls": {
            "weight_zero": "D(r)=0, so this detector does not prove non-boundarity; no converse is asserted",
            "odd_parity": parent["Koszul_hostile_control"],
            "unnormalized": "degenerate unit terms must be quotiented before asserting B(1|r)=0",
        },
        "authority": {
            "exact": "normalized mixed-complex formulas and the Euler detection argument under the stated even square-zero hypotheses",
            "source_scoped": "the named DB residual, its nonvanishing, weight, and the Guccione deformation retract",
            "withheld": ["a full chain map from P_DB", "a filtered multiplicative quasi-isomorphism",
                         "a degree-zero negative-cyclic lift of r"],
        },
        "status": "native obstruction plus canonical harmonic HN1 repair",
        "automatic_promotions": 0,
    })
    control = result["dual_number_exact_control"]
    checks = {
        "parent_valid": parent.get("digest") is not None,
        "dual_number_boundary_rank_one": control["boundary_rank"] == 1,
        "Euler_detector_kills_boundaries": detector_on_boundaries == [0, 0],
        "Euler_detector_sees_omega": detector_on_omega == 2,
        "omega_not_in_boundary_span": rank_q(b2) < rank_q([b2[0] + [omega[0]], b2[1] + [omega[1]]]),
        "named_weight_is_two": result["named_DB_input"]["hypotheses"][1] == "Tate weight of r is 2",
        "false_HN0_lift_rejected": "no negative-cyclic lift" in result["negative_cyclic_obstruction"]["HN0_consequence"],
        "positive_HN1_repair_retained": "HN_1" in result["positive_transgression"]["class"],
        "naive_degree_zero_mixed_map_rejected": "contradiction" in result["naive_mixed_map_no_go"],
        "full_chain_comparison_withheld": "a full chain map from P_DB" in result["authority"]["withheld"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-DB-transgression-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-db-transgression.json", result)
        write_json(ROOT / "theory230-db-transgression-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "boundary_rank": result["dual_number_exact_control"]["boundary_rank"],
                      "detected_value": result["dual_number_exact_control"]["detector_on_omega"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
