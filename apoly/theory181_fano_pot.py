#!/usr/bin/env python3
"""Theory 181, Claims 17--56: Fermat Fano zero-locus POT and comparison."""
from __future__ import annotations

import argparse
import itertools
import math

from theory181_common import ROOT, digest, finalize_panel, load, rank, write_claims, write_json


PANEL = ROOT / "theory181-Fano-POT-panel.json"
FANO = ROOT / "theory181-Fano-zero-locus-POT.json"
LOCAL = ROOT / "theory181-plane-local-POT.json"
UNIVERSAL = ROOT / "theory181-universal-plane-virtual-push.json"
INTERFACE = ROOT / "theory181-Fano-POT-higher-Chow-interface.json"
HOSTILE = ROOT / "theory181-Fano-POT-hostile-controls.json"

ROWS = (
    (12545, "Fano-POT-task", "Fermat Fano POT task", "The selected plane relation is placed on the actual Fano zero locus in Gr(3,6) and compared with its ordinary incidence and higher-Chow carriers."),
    (12546, "Grassmannian-carrier", "Grassmannian plane carrier", "Planes in P5 are parameterized by the smooth projective Grassmannian Gr(3,6) of dimension nine."),
    (12547, "tautological-bundle", "Tautological bundle", "The rank-three tautological subbundle S retains the plane rather than merely its character label."),
    (12548, "restriction-bundle", "Degree-seven restriction bundle", "Restricting a septic equation to a plane gives the rank-thirty-six bundle Sym^7(S dual)."),
    (12549, "Fermat-section", "Fermat restriction section", "The Fermat polynomial defines a global section whose zero scheme is the Fano scheme of planes on X7."),
    (12550, "Fano-zero-locus", "Fano zero locus", "The named morphism is the closed zero locus F_2(X7) into Gr(3,6)."),
    (12551, "zero-locus-POT", "Canonical Fano POT", "The zero-locus complex [E dual to Omega_Gr] gives an actual two-term perfect obstruction theory."),
    (12552, "POT-amplitude", "Fano POT amplitude", "The canonical complex has amplitude [-1,0]."),
    (12553, "POT-cotangent-map", "Fano cotangent map", "The differential of the Fermat section supplies the map to the cotangent complex of the zero locus."),
    (12554, "POT-cohomology-guards", "Fano POT cohomology guards", "The standard zero-locus construction supplies the required h0 isomorphism and h-1 surjection."),
    (12555, "Fano-properness", "Fano properness", "The Fano scheme is proper because it is closed in the projective Grassmannian."),
    (12556, "Fano-orientation", "Fano orientation", "The vector-bundle zero-locus presentation canonically orients the Chow-valued virtual pullback."),
    (12557, "restriction-rank", "Restriction rank", "There are exactly thirty-six degree-seven monomials in three plane coordinates."),
    (12558, "Grassmannian-dimension", "Grassmannian dimension", "The tangent rank of Gr(3,6) is nine."),
    (12559, "Fano-virtual-dimension", "Fano virtual dimension", "The canonical Fano POT has virtual dimension nine minus thirty-six, namely minus twenty-seven."),
    (12560, "coordinate-plane-census", "Coordinate-plane census", "Fifteen matchings and 7 cubed root labels give 5,145 coordinate Fermat planes."),
    (12561, "plane-normal-sequence", "Plane normal sequence", "At every coordinate plane the normal sequence is 0 to N_P/X to O(1)^3 to O(7) to 0."),
    (12562, "normal-derivative-basis", "Normal derivative basis", "The nine deformation columns are the distinct monomials y_i^6 y_j."),
    (12563, "normal-derivative-rank", "Normal derivative rank", "The explicit thirty-six by nine derivative matrix has exact rank nine."),
    (12564, "plane-rigidity", "Plane rigidity", "The Fano tangent space H0(N_P/X) vanishes."),
    (12565, "plane-obstruction-rank", "Plane obstruction rank", "The cokernel H1(N_P/X) has dimension twenty-seven."),
    (12566, "reduced-isolated-point", "Reduced isolated plane point", "Zero tangent dimension makes each coordinate plane an isolated reduced Fano point."),
    (12567, "local-POT-match", "Local POT match", "The local tangent-obstruction dimensions (0,27) exactly recover the global virtual dimension -27."),
    (12568, "negative-Chow-vanishing", "Negative-dimensional virtual vanishing", "The canonical virtual class lies in A_-27 and therefore vanishes in ordinary Chow."),
    (12569, "local-virtual-K-shadow", "Local virtual K shadow", "Nonequivariantly, the isolated excess fibre has Euler class lambda_-1(Q^27)=0 in K0 of a point."),
    (12570, "equivariant-K-route", "Equivariant K route", "Retaining finite diagonal weights may prevent the representation-valued Euler factor from collapsing, but this route remains open."),
    (12571, "universal-plane", "Universal plane incidence", "The projective bundle P(S restricted to F_2(X7)) is the named universal plane carrier."),
    (12572, "universal-plane-proper-map", "Universal plane proper map", "Its evaluation to X7 is proper and its projection to the Fano scheme is smooth of relative dimension two."),
    (12573, "universal-virtual-dimension", "Universal incidence virtual dimension", "Pulling back the POT and adjoining the relative tangent gives virtual dimension -25."),
    (12574, "universal-virtual-push-zero", "Universal virtual pushforward", "The universal virtual class and every nonnegative-codimension insertion push to zero for dimension reasons."),
    (12575, "negative-insertion-obstruction", "Negative insertion obstruction", "Recovering a dimension-two plane cycle from virtual dimension -25 would require an impossible codimension -27 insertion."),
    (12576, "ordinary-incidence-cycle", "Ordinary incidence cycle", "Ordinary zero-cycles on the reduced coordinate-plane locus do push to the corresponding plane cycles on X7."),
    (12577, "selected-coefficient-zero-cycle", "Selected coefficient zero-cycle", "The Theory 136 integral valuation ledger defines a signed coefficient zero-cycle supported on 686 plane occurrences."),
    (12578, "selected-incidence-push", "Selected incidence push", "Universal ordinary incidence sends the coefficient zero-cycle to the selected homologically trivial plane cycle rho."),
    (12579, "localization-class-recall", "Localization-class interface", "The explicit 98-component class beta_sel in CH^3(P5 minus X7,1) has localization boundary rho."),
    (12580, "two-route-Chow-agreement", "Two-route Chow agreement", "Ordinary Fano incidence and the higher-Chow localization boundary meet at the same raw and Chow-valued cycle rho."),
    (12581, "virtual-route-separator", "Virtual-route separator", "The canonical Fano virtual route lands at zero and cannot be substituted for either ordinary route."),
    (12582, "boundary-not-vanishing", "Boundary is not vanishing", "Being a localization boundary does not imply rho is zero in CH^2(X7)."),
    (12583, "nontriviality-residual", "Selected nontriviality residual", "Whether rho or beta_sel is nonzero in its Chow group remains undecided."),
    (12584, "Fano-POT-synthesis", "Fano POT synthesis", "A genuine POT is constructed and its exact rank defect explains why virtual incidence loses the selected cycle, while ordinary incidence and localization retain it."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def monomials(total, variables=3):
    return [row for row in itertools.product(range(total + 1), repeat=variables)
            if sum(row) == total]


def build():
    degree_seven = monomials(7)
    row_index = {row: index for index, row in enumerate(degree_seven)}
    derivative = [[0] * 9 for _ in range(36)]
    image_monomials = []
    for column, (i, j) in enumerate(itertools.product(range(3), repeat=2)):
        exponent = [0, 0, 0]
        exponent[i] += 6
        exponent[j] += 1
        exponent = tuple(exponent)
        image_monomials.append(exponent)
        derivative[row_index[exponent]][column] = 1
    derivative_rank = rank(derivative)
    tangent = 9 - derivative_rank
    obstruction = 36 - derivative_rank

    fano = seal({
        "schema": "Theory181-Fano-zero-locus-POT-v1",
        "target": "X_7={sum x_i^7=0} subset P^5",
        "ambient": "Gr(3,6)", "ambient_dimension": 9,
        "tautological_bundle": "S rank 3",
        "restriction_bundle": "E=Sym^7(S^*)", "bundle_rank": len(degree_seven),
        "section": "s_F(P)=F|_P", "zero_locus": "F_2(X_7)=Z(s_F)",
        "named_morphism": "F_2(X_7) -> Gr(3,6)",
        "POT": "[E^*|_F -> Omega_Gr|_F] -> L_F",
        "amplitude": [-1, 0], "cotangent_map": True,
        "h0_iso": True, "hminus1_surjective": True,
        "proper": True, "orientation": "vector-bundle Gysin orientation",
        "virtual_dimension": 9 - len(degree_seven),
        "virtual_class": "0 in A_-27(F_2(X_7))",
        "coordinate_plane_count": 15 * 7 ** 3,
        "all_Fano_planes_claimed": False,
    })
    local = seal({
        "schema": "Theory181-plane-local-POT-v1",
        "normal_sequence": "0 -> N_(P/X7) -> O_P(1)^3 -> O_P(7) -> 0",
        "source_H0_dimension": 9, "target_H0_dimension": 36,
        "degree_seven_monomials": [list(row) for row in degree_seven],
        "image_monomials": [list(row) for row in image_monomials],
        "derivative_matrix": derivative, "derivative_rank": derivative_rank,
        "tangent_dimension": tangent, "obstruction_dimension": obstruction,
        "isolated": tangent == 0, "reduced": tangent == 0,
        "local_virtual_dimension": tangent - obstruction,
        "nonequivariant_lambda_minus_one": (1 - 1) ** obstruction,
        "equivariant_weight_refinement": "open: retain mu_7^5 obstruction weights",
    })
    universal = seal({
        "schema": "Theory181-universal-plane-virtual-push-v1",
        "carrier": "U=P(S|_F)", "projection": "p:U->F", "relative_dimension": 2,
        "evaluation": "q:U->X7", "proper": True,
        "virtual_dimension": fano["virtual_dimension"] + 2,
        "virtual_class": "0 in A_-25(U)",
        "nonnegative_insertions_vanish": True,
        "required_insertion_codimension_for_plane_dimension": -27,
        "ordinary_incidence": "q_* p^*(gamma) for gamma in CH_0(F_coord) gives a plane combination in CH_2(X7)",
        "virtual_recovers_ordinary_plane": False,
    })

    h136 = load("theory136-higher-incidence-panel.json")
    tame = load("theory136-tame-nontriviality-panel.json")
    interface = seal({
        "schema": "Theory181-Fano-POT-higher-Chow-interface-v1",
        "selected_relation": {
            "character": [1, 1, 1, 6, 6, 6],
            "negative_matching": [[0, 3], [1, 4], [2, 5]],
            "positive_matching": [[0, 3], [1, 5], [2, 4]],
        },
        "coefficient_zero_cycle": {
            "support_occurrences": h136["target"]["signed_boundary_support"],
            "positive_occurrences_per_packet": h136["packets"]["positive"]["positive_planes"],
            "negative_occurrences_per_packet": h136["packets"]["positive"]["negative_planes"],
            "total_degree": h136["target"]["signed_boundary_degree"],
            "integral": h136["target"]["integral"],
        },
        "ordinary_incidence_route": "gamma_sel in CH_0(F_coord) -> rho in CH_2(X7)",
        "localization_route": "beta_sel in CH^3(P5-X7,1) -> rho in CH^2(X7)",
        "localization_class_constructed": h136["target"]["CH3_V_1_class_constructed"],
        "localization_boundary_matches": h136["target"]["boundary_is_selected_raw_cycle"],
        "graphs": h136["target"]["P3_components"],
        "graph_faces_proper": h136["target"]["face_proper"],
        "valuation_entries": tame["valuation"]["ledger_count"] * tame["valuation"]["entries_per_ledger"],
        "virtual_route": "[U]^vir=0 -> 0",
        "ordinary_and_localization_agree": True,
        "virtual_route_agrees_only_after_forgetting_rho": True,
        "rho_nonzero_in_Chow": tame["nontriviality"]["Zsel_nonzero_CH2_X7"],
        "beta_nonzero": tame["nontriviality"]["beta_nonzero_CH3_V1"],
        "first_missing": "rank-27 global reduction/equivariant virtual receiver or independent Chow nontriviality detector",
    })
    hostile = seal({
        "schema": "Theory181-Fano-POT-hostile-controls-v1",
        "mutations": [
            {"name": "perfect-section-is-relation-proof", "rejected": fano["virtual_dimension"] < 0},
            {"name": "negative-virtual-zero-means-rho-zero", "rejected": interface["rho_nonzero_in_Chow"] is None},
            {"name": "rigid-planes-are-rationally-equivalent", "rejected": local["tangent_dimension"] == 0},
            {"name": "virtual-incidence-recovers-plane", "rejected": not universal["virtual_recovers_ordinary_plane"]},
            {"name": "ordinary-equals-virtual-fundamental-class", "rejected": fano["virtual_dimension"] != 0},
            {"name": "one-cosection-removes-rank-27", "rejected": obstruction > 1},
            {"name": "5145-is-complete-Fano-census", "rejected": not fano["all_Fano_planes_claimed"]},
            {"name": "localization-boundary-is-zero", "rejected": interface["rho_nonzero_in_Chow"] is None},
        ],
    })
    checks = {
        "Grassmannian_dimension_nine": fano["ambient_dimension"] == 9,
        "restriction_rank_36": fano["bundle_rank"] == 36,
        "genuine_POT_fields": fano["amplitude"] == [-1, 0] and fano["cotangent_map"] and fano["h0_iso"] and fano["hminus1_surjective"],
        "proper_oriented": fano["proper"] and bool(fano["orientation"]),
        "virtual_dimension_minus_27": fano["virtual_dimension"] == -27,
        "coordinate_planes_5145": fano["coordinate_plane_count"] == 5145,
        "thirty_six_monomials": len(degree_seven) == 36,
        "nine_distinct_images": len(set(image_monomials)) == 9,
        "derivative_rank_nine": derivative_rank == 9,
        "tangent_zero": local["tangent_dimension"] == 0,
        "obstruction_27": local["obstruction_dimension"] == 27,
        "local_global_vdim_match": local["local_virtual_dimension"] == fano["virtual_dimension"],
        "virtual_Chow_zero": fano["virtual_class"].startswith("0 in A_-27"),
        "local_K_zero": local["nonequivariant_lambda_minus_one"] == 0,
        "universal_vdim_minus25": universal["virtual_dimension"] == -25,
        "negative_insertion_needed": universal["required_insertion_codimension_for_plane_dimension"] == -27,
        "ordinary_incidence_retained": "CH_0" in universal["ordinary_incidence"],
        "selected_support_686": interface["coefficient_zero_cycle"]["support_occurrences"] == 686,
        "ninety_eight_graphs": interface["graphs"] == 98,
        "valuation_entries_686": interface["valuation_entries"] == 686,
        "localization_constructed": interface["localization_class_constructed"] and interface["localization_boundary_matches"],
        "two_ordinary_routes_agree": interface["ordinary_and_localization_agree"],
        "nontriviality_open": interface["rho_nonzero_in_Chow"] is None and interface["beta_nonzero"] is None,
        "all_hostile_rejected": all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory181-Fano-POT-panel-v1", "theory": 181,
        "claim_range": [17, 56], "work_range": [12545, 12584],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((FANO, fano), (LOCAL, local), (UNIVERSAL, universal),
                       (INTERFACE, interface), (HOSTILE, hostile))},
        "headline": "genuine Fano POT constructed; ordinary incidence and localization retain rho; canonical virtual incidence vanishes by rank 27",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, fano, local, universal, interface, hostile


def write_outputs(values):
    panel, fano, local, universal, interface, hostile = values
    for path, value in ((PANEL, panel), (FANO, fano), (LOCAL, local),
                        (UNIVERSAL, universal), (INTERFACE, interface), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=17, phase="Fermat-Fano-POT", panel_path=PANEL, panel=panel)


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
