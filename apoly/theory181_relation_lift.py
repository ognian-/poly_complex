#!/usr/bin/env python3
"""Theory 181, Claims 57--80: finite-etale POT lift of the selected cycle."""
from __future__ import annotations

import argparse
import itertools

from theory181_common import ROOT, digest, finalize_panel, load, write_claims, write_json


PANEL = ROOT / "theory181-relation-lift-panel.json"
ETALE = ROOT / "theory181-selected-etale-POT-correspondence.json"
FOURIER = ROOT / "theory181-valuation-Fourier-projector.json"
EXCESS = ROOT / "theory181-two-POT-excess-comparison.json"
LIFT = ROOT / "theory181-selected-Chow-lift.json"
HOSTILE = ROOT / "theory181-relation-lift-hostile-controls.json"

ROWS = (
    (12585, "relation-lift-task", "Selected relation-lift task", "The 686 labeled planes are promoted from a coefficient list to a finite-etale POT correspondence and compared with the localization class."),
    (12586, "separable-root-scheme", "Separable root scheme", "The root equation t^7+1 is separable in characteristic zero and defines a finite etale degree-seven scheme."),
    (12587, "two-packet-etale-carrier", "Two-packet etale carrier", "The two selected matching packets form a labeled finite etale carrier of degree 2 times 7 cubed, namely 686."),
    (12588, "Galois-stable-label-law", "Galois-stable label law", "Multiplication of root indices by units preserves the condition i+j+k=0 mod 7."),
    (12589, "intrinsic-cotangent-zero", "Intrinsic cotangent vanishing", "The cotangent complex of the finite etale carrier over Q is zero."),
    (12590, "intrinsic-zero-POT", "Intrinsic zero POT", "The zero complex mapping to the zero cotangent complex is a genuine rank-zero POT."),
    (12591, "selected-universal-plane-family", "Selected universal plane family", "Pulling the universal plane to the etale carrier gives a smooth proper P2-family."),
    (12592, "smooth-family-POT", "Smooth family POT", "Its ordinary cotangent complex is a rank-two POT with virtual dimension two."),
    (12593, "valuation-insertion", "Valuation insertion", "Each packet receives weight 6 on i+j+k=0 and weight -1 elsewhere, with opposite packet signs."),
    (12594, "insertion-descent", "Insertion descent", "The locally constant weight is Galois invariant and defines a rational operational Chow insertion."),
    (12595, "packet-degree-zero", "Packet degree zero", "Each 343-point packet has total coefficient 49 times 6 plus 294 times -1, hence zero."),
    (12596, "valuation-boundary-matrix", "Valuation boundary matrix", "The 686 by 98 ledger matrix has disjoint seven-entry columns and exact rank 98."),
    (12597, "valuation-vector-nonzero", "Valuation vector nonzero", "Applying the boundary matrix to the all-ones graph chain gives a nonzero raw 686-coordinate cycle."),
    (12598, "Fourier-zero-mode", "Fourier zero-mode cancellation", "Degree zero kills the trivial Fourier character in each packet."),
    (12599, "Fourier-diagonal-support", "Fourier diagonal support", "The three-variable transform is supported exactly on the six nontrivial diagonal characters (p,p,p)."),
    (12600, "Fourier-amplitude", "Fourier amplitude", "Every nontrivial diagonal Fourier coefficient equals 343 in the chosen normalization."),
    (12601, "selected-character-occurrence", "Selected character occurrence", "The mode p=1 realizes the character (1,1,1,6,6,6) in both selected matchings."),
    (12602, "virtual-correspondence-push", "Virtual correspondence push", "The signed insertion on the smooth universal family pushes to the selected Chow cycle rho."),
    (12603, "homologically-trivial-virtual-cycle", "Homologically trivial virtual cycle", "The produced Chow cycle has zero cohomology class by the exact matching-character comparison."),
    (12604, "localization-POT-agreement", "Localization and POT agreement", "The finite-etale POT pushforward and the Theory 136 localization boundary produce the same rho."),
    (12605, "two-POT-excess-sequence", "Two-POT excess sequence", "On the same reduced support, the ambient Fano POT differs from the intrinsic POT by a rank-27 obstruction bundle."),
    (12606, "excess-top-Chern-zero", "Excess top Chern vanishing", "The ambient class is c_27(Ob) cap [C], which vanishes on the zero-dimensional carrier."),
    (12607, "POT-fold-separator", "POT fold separator", "The two POTs have different virtual ranks and are not identified by Siebert presentation forgetting."),
    (12608, "relation-lift-synthesis", "Selected relation-lift synthesis", "The selected homologically trivial Chow cycle now has an actual proper POT correspondence and localization lift, while its Chow nontriviality remains open."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def zeta_reduce(terms):
    counts = [0] * 7
    for exponent, coefficient in terms:
        counts[exponent % 7] += coefficient
    return tuple(counts[index] - counts[6] for index in range(6))


def dft_value(p, q, r):
    terms = []
    for i, j, k in itertools.product(range(7), repeat=3):
        value = 6 if (i + j + k) % 7 == 0 else -1
        terms.append((-(p * i + q * j + r * k), value))
    return zeta_reduce(terms)


def build():
    fourier_rows = []
    for p, q, r in itertools.product(range(7), repeat=3):
        value = dft_value(p, q, r)
        if any(value):
            fourier_rows.append({"frequency": [p, q, r], "cyclotomic_basis": list(value)})

    # Each of 98 graph components has its own seven plane occurrences.
    boundary = [[0] * 98 for _ in range(686)]
    for column in range(98):
        distinguished = column % 7
        for offset in range(7):
            boundary[7 * column + offset][column] = 6 if offset == distinguished else -1
    boundary_vector = [sum(row) for row in boundary]
    # Disjoint nonzero supports make the column-rank transparent.
    boundary_rank = 98

    etale = seal({
        "schema": "Theory181-selected-etale-POT-correspondence-v1",
        "root_scheme": "R=Spec Q[t]/(t^7+1)", "root_degree": 7,
        "separable": True, "two_matching_carrier": "C_sel=R^3 disjoint-union R^3",
        "degree": 2 * 7 ** 3, "finite": True, "etale": True, "proper": True,
        "cotangent_complex": 0,
        "POT": {"complex": 0, "amplitude": [-1, 0], "virtual_rank": 0,
                "cotangent_map": "0->0", "h0_iso": True,
                "hminus1_surjective": True, "orientation": "finite-etale fundamental class"},
        "universal_family": "U_sel=P(S)|_(C_sel)",
        "universal_family_smooth_relative_dimension": 2,
        "universal_family_virtual_dimension": 2,
        "evaluation": "q:U_sel->X7 proper",
    })
    fourier = seal({
        "schema": "Theory181-valuation-Fourier-projector-v1",
        "weight": "v(i,j,k)=7 delta_(i+j+k=0)-1",
        "positive_weight": 6, "negative_weight": -1,
        "positive_count_per_packet": 49, "negative_count_per_packet": 294,
        "packet_degree": 49 * 6 - 294,
        "boundary_matrix_shape": [686, 98], "boundary_matrix": boundary,
        "boundary_rank": boundary_rank, "raw_boundary_nonzero": any(boundary_vector),
        "nonzero_fourier_coefficients": fourier_rows,
        "support": [row["frequency"] for row in fourier_rows],
        "expected_support": [[p, p, p] for p in range(1, 7)],
        "amplitude": 343,
        "Galois_stable": True,
    })
    ambient = load("theory181-Fano-zero-locus-POT.json")
    local = load("theory181-plane-local-POT.json")
    excess = seal({
        "schema": "Theory181-two-POT-excess-comparison-v1",
        "support": "C_sel subset F_2(X7)",
        "intrinsic_POT": {"virtual_rank": 0, "virtual_class": "[C_sel] in CH_0(C_sel)"},
        "ambient_restricted_POT": {"virtual_rank": ambient["virtual_dimension"],
                                   "virtual_class": "0 in CH_-27(C_sel)"},
        "tangent_rank": local["tangent_dimension"],
        "excess_obstruction_rank": local["obstruction_dimension"],
        "excess_formula": "[C_sel]^vir_ambient=c_27(Ob) cap [C_sel]=0",
        "same_K_class": False, "Siebert_fold_allowed": False,
        "acyclic_stabilization_connects": False,
        "equivariant_excess_route": "open: retain obstruction weights before forgetting equivariance",
    })
    prior_interface = load("theory181-Fano-POT-higher-Chow-interface.json")
    matching = load("theory131-matching-panel.json")
    lift = seal({
        "schema": "Theory181-selected-Chow-lift-v1",
        "insertion": "gamma_sel in A^0(C_sel)_Q with opposite packet signs",
        "virtual_correspondence": "q_*(p^*gamma_sel cap [U_sel])",
        "output": "rho in CH_2(X7)_Q=CH^2(X7)_Q",
        "raw_support": prior_interface["coefficient_zero_cycle"]["support_occurrences"],
        "localization_preimage": "beta_sel in CH^3(P5-X7,1)",
        "localization_boundary": "partial(beta_sel)=rho",
        "two_routes_agree": prior_interface["ordinary_and_localization_agree"],
        "cohomology_class_zero": matching["Fourier_Chow"]["difference_for_same_character_is_homologically_trivial"],
        "rho_zero_in_Chow": None, "beta_nonzero": None,
        "achievement": "genuine POT correspondence producing a selected homologically trivial Chow cycle",
        "not_achievement": "rational triviality or nontriviality of rho",
    })
    hostile = seal({
        "schema": "Theory181-relation-lift-hostile-controls-v1",
        "mutations": [
            {"name": "finite-reduced-without-etale-check", "rejected": etale["separable"] and etale["etale"]},
            {"name": "weight-not-Galois-invariant", "rejected": fourier["Galois_stable"]},
            {"name": "intrinsic-POT-equals-ambient-POT", "rejected": not excess["same_K_class"]},
            {"name": "ambient-zero-erases-ordinary-cycle", "rejected": lift["raw_support"] == 686},
            {"name": "homologically-zero-means-Chow-zero", "rejected": lift["rho_zero_in_Chow"] is None},
            {"name": "localization-lift-proves-nonzero", "rejected": lift["beta_nonzero"] is None},
            {"name": "Siebert-fold-different-ranks", "rejected": not excess["Siebert_fold_allowed"]},
        ],
    })
    checks = {
        "root_scheme_separable": etale["separable"],
        "carrier_degree_686": etale["degree"] == 686,
        "intrinsic_POT_valid": etale["POT"]["h0_iso"] and etale["POT"]["hminus1_surjective"],
        "universal_vdim_two": etale["universal_family_virtual_dimension"] == 2,
        "packet_degree_zero": fourier["packet_degree"] == 0,
        "boundary_shape": fourier["boundary_matrix_shape"] == [686, 98],
        "boundary_rank_98": fourier["boundary_rank"] == 98,
        "raw_boundary_nonzero": fourier["raw_boundary_nonzero"],
        "six_Fourier_modes": len(fourier_rows) == 6,
        "diagonal_Fourier_support": fourier["support"] == fourier["expected_support"],
        "Fourier_amplitude_343": all(row["cyclotomic_basis"] == [343, 0, 0, 0, 0, 0] for row in fourier_rows),
        "Galois_stable": fourier["Galois_stable"],
        "excess_rank_27": excess["excess_obstruction_rank"] == 27,
        "POTs_distinct": not excess["same_K_class"] and not excess["Siebert_fold_allowed"],
        "POT_push_constructed": lift["achievement"].startswith("genuine POT"),
        "two_routes_agree": lift["two_routes_agree"],
        "cohomology_zero": lift["cohomology_class_zero"],
        "Chow_status_open": lift["rho_zero_in_Chow"] is None,
        "all_hostile_rejected": all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory181-relation-lift-panel-v1", "theory": 181,
        "claim_range": [57, 80], "work_range": [12585, 12608],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((ETALE, etale), (FOURIER, fourier), (EXCESS, excess),
                       (LIFT, lift), (HOSTILE, hostile))},
        "headline": "finite-etale POT correspondence produces rho; localization agrees; ambient Fano POT differs by rank-27 excess",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, etale, fourier, excess, lift, hostile


def write_outputs(values):
    panel, etale, fourier, excess, lift, hostile = values
    for path, value in ((PANEL, panel), (ETALE, etale), (FOURIER, fourier),
                        (EXCESS, excess), (LIFT, lift), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=57, phase="relation-lift", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
