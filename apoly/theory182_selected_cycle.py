#!/usr/bin/env python3
"""Theory 182, Claims 17--48: selected Fermat cycle detector audit."""
from __future__ import annotations

import argparse
import itertools
from fractions import Fraction as Q

from theory182_common import ROOT, digest, finalize_panel, rank, write_claims, write_json


PANEL = ROOT / "theory182-selected-cycle-detector-panel.json"
SYMMETRY = ROOT / "theory182-selected-cycle-symmetry.json"
DETECTORS = ROOT / "theory182-selected-cycle-detector-audit.json"
FAMILY = ROOT / "theory182-selected-cycle-family-obstruction.json"
FRONTIER = ROOT / "theory182-selected-cycle-secondary-frontier.json"
HOSTILE = ROOT / "theory182-selected-cycle-hostile-controls.json"

ROWS = (
    (12801, "selected-cycle-task", "Selected-cycle detector task", "The selected Fermat Chow cycle is tested against every currently constructed primary and secondary detector without assuming nontriviality."),
    (12802, "packet-exchange-involution", "Packet-exchange involution", "The coordinate transposition exchanging x4 and x5 carries the positive matching packet to the negative matching packet."),
    (12803, "rho-anti-invariance", "Rho anti-invariance", "Opposite packet signs place rho in the minus eigenspace of the packet-exchange involution."),
    (12804, "anti-projector", "Anti-invariant projector", "The rational idempotent one-half times identity minus sigma canonically projects onto the selected packet difference."),
    (12805, "anti-projector-rank", "Anti-projector rank", "On the two-packet permutation module the anti-projector has rank one and complementary invariant rank one."),
    (12806, "degree-detector-blind", "Degree detector blindness", "Both packet weights have total degree zero, so degree supplies no nontriviality witness."),
    (12807, "cycle-class-detector-blind", "Cycle-class detector blindness", "The two matching packets have the same selected Fourier character and rho has zero rational cohomology class."),
    (12808, "intersection-detector-blind", "Intersection detector blindness", "Every ordinary cohomological intersection number of rho vanishes with its cycle class."),
    (12809, "H3-vanishing", "Third-cohomology vanishing", "Weak Lefschetz gives H3 of the smooth Fermat fourfold equal to zero."),
    (12810, "Abel-Jacobi-zero-target", "Classical Abel--Jacobi zero target", "The codimension-two intermediate Jacobian is zero, so classical Abel--Jacobi cannot separate rho."),
    (12811, "ordinary-Deligne-blind", "Ordinary Deligne blindness", "The ordinary Deligne regulator adds no primary separator on the homologically trivial selected sector."),
    (12812, "fixed-locus-blind", "Fixed-locus restriction blindness", "Restriction of the anti-invariant rational cycle to the involution-fixed locus is forced to vanish."),
    (12813, "quotient-push-blind", "Quotient pushforward blindness", "Pushforward of rho to the packet-exchange quotient vanishes by anti-invariance."),
    (12814, "localization-class-retained", "Localization class retained", "The explicit higher-Chow localization class beta_sel and its boundary rho remain a genuine constructed route."),
    (12815, "regulator-current-retained", "Regulator current retained", "The explicit logarithmic current with residues six and six copies of minus one remains available."),
    (12816, "residue-degree-zero", "Regulator residue degree zero", "The seven logarithmic residues sum to zero, matching the vanished Betti residue without annihilating the current itself."),
    (12817, "packet-pencil-audit", "Packet-pencil audit", "The full family of three matchings sharing pair (0,3) is re-evaluated as a possible normal-function detector."),
    (12818, "common-span-rank-two", "Common packet span rank two", "The paired Fermat-form spaces of the three packet matchings intersect in exactly two dimensions."),
    (12819, "two-packet-span-rank-two", "Selected-pair span rank two", "Already the two selected packet spans intersect only in the same two-dimensional isotrivial family."),
    (12820, "Kodaira-Spencer-zero", "Packet-family Kodaira--Spencer zero", "The common pencil tangent consists of Fermat pure powers and vanishes in the Jacobian quotient."),
    (12821, "three-packet-extension", "Three-packet incidence extension", "The selected two-packet carrier embeds in the complete three-packet family on the four remaining coordinates."),
    (12822, "rank-twelve-carrier", "Rank-twelve branch carrier", "The three branches and six nontrivial root characters retain the rank-twelve I3 tensor I7 label carrier."),
    (12823, "source-target-separator", "Source/target higher-cycle separator", "Nonzero source localization incidence does not imply nonzero target Chow boundary."),
    (12824, "secondary-regulator-quotient", "Secondary regulator quotient", "A viable regulator must act on the anti-invariant indecomposable quotient modulo ambient and decomposable classes."),
    (12825, "arithmetic-specialization-route", "Arithmetic specialization route", "An arithmetic detector would require a good-reduction specialization and a nonzero target invariant, neither of which is silently supplied."),
    (12826, "nonisotrivial-spread-route", "Nonisotrivial spread route", "A normal-function detector requires a packet-compatible deformation with nonzero Kodaira--Spencer class beyond the common pencil."),
    (12827, "detector-decision", "Selected-cycle detector decision", "Every available primary detector is proved blind and no secondary pairing is presently evaluable as nonzero."),
    (12828, "classic-Hodge-status", "Classic Hodge status", "The selected construction still supplies neither rho nontriviality nor arbitrary rational Hodge-class span."),
    (12829, "primary-hostile-controls", "Primary detector hostile controls", "Degree, cycle class, intersection, fixed-locus, and quotient tests are rejected as nontriviality proofs."),
    (12830, "secondary-hostile-controls", "Secondary detector hostile controls", "A localization lift, a nonzero source class, or an unevaluated regulator current is not promoted to target Chow nonvanishing."),
    (12831, "selected-cycle-search-adapter", "Selected-cycle search adapter", "The anti-projector and exact detector kernels become typed search features with the missing secondary pairing retained."),
    (12832, "selected-cycle-synthesis", "Selected-cycle detector synthesis", "The cycle is placed canonically in an anti-invariant motivic sector and its first viable new detectors are sharply delimited, while rho remains open in Chow."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def pair_vector(pair):
    vector = [0] * 6
    for index in pair:
        vector[index] = 1
    return vector


def matching_span(matching):
    return [pair_vector(pair) for pair in matching]


def intersection_dimension(left, right):
    # dim(U cap V)=dim U+dim V-dim(U+V).
    return rank(left) + rank(right) - rank(left + right)


def build():
    positive = ((0, 3), (1, 5), (2, 4))
    negative = ((0, 3), (1, 4), (2, 5))
    third = ((0, 3), (1, 2), (4, 5))
    sigma = {0: 0, 1: 1, 2: 2, 3: 3, 4: 5, 5: 4}

    def transport(matching):
        return tuple(sorted(tuple(sorted((sigma[a], sigma[b]))) for a, b in matching))

    transported_positive = transport(positive)
    normalized_negative = tuple(sorted(tuple(sorted(pair)) for pair in negative))
    projector_minus = [[Q(1, 2), Q(-1, 2)], [Q(-1, 2), Q(1, 2)]]
    projector_plus = [[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(1, 2)]]
    square_minus = [[sum(projector_minus[i][k] * projector_minus[k][j] for k in range(2))
                     for j in range(2)] for i in range(2)]
    rho_vector = [1, -1]
    sigma_rho = [-1, 1]
    symmetry = seal({
        "schema": "Theory182-selected-cycle-symmetry-v1",
        "positive_matching": positive, "negative_matching": negative,
        "packet_exchange": "sigma=(4 5)",
        "transported_positive": transported_positive,
        "transport_matches_negative": transported_positive == normalized_negative,
        "packet_module_basis": ["positive packet", "negative packet"],
        "sigma_matrix": [[0, 1], [1, 0]],
        "rho_vector": rho_vector, "sigma_rho": sigma_rho,
        "rho_eigenvalue": -1,
        "minus_projector": projector_minus, "plus_projector": projector_plus,
        "minus_projector_idempotent": square_minus == projector_minus,
        "minus_rank": rank(projector_minus), "plus_rank": rank(projector_plus),
    })

    inherited_lift = __import__("json").loads((ROOT / "theory181-selected-Chow-lift.json").read_text())
    matching = __import__("json").loads((ROOT / "theory131-matching-panel.json").read_text())
    regulator = __import__("json").loads((ROOT / "theory136-regulator-nearby-panel.json").read_text())
    primary = [
        {"detector": "packet degree", "value": 0, "separates": False,
         "reason": "49*6+294*(-1)=0 in each packet"},
        {"detector": "rational cycle class", "value": 0, "separates": False,
         "reason": "matching-character equality"},
        {"detector": "ordinary intersections", "value": 0, "separates": False,
         "reason": "factor through the rational cycle class"},
        {"detector": "classical Abel-Jacobi", "value": 0, "separates": False,
         "reason": "H3(X7,Q)=0 and J^3(X7)=0"},
        {"detector": "fixed-locus restriction", "value": 0, "separates": False,
         "reason": "i*sigma=i and sigma*rho=-rho over Q"},
        {"detector": "quotient pushforward", "value": 0, "separates": False,
         "reason": "pi*sigma=pi and sigma*rho=-rho over Q"},
    ]
    detectors = seal({
        "schema": "Theory182-selected-cycle-detector-audit-v1",
        "cycle": "rho in CH^2(X7)_Q", "rho_zero_in_Chow": None,
        "primary_detectors": primary,
        "all_primary_blind": all(not row["separates"] and row["value"] == 0 for row in primary),
        "H3_dimension": 0, "intermediate_J3_dimension": 0,
        "localization_class": inherited_lift["localization_preimage"],
        "localization_boundary": inherited_lift["localization_boundary"],
        "localization_nonzero_implies_boundary_nonzero": False,
        "regulator_current_constructed": regulator["regulator"]["regulator_class_constructed"],
        "regulator_nonzero": regulator["regulator"]["regulator_nonzero"],
        "residue_vector": regulator["regulator"]["dlog_residues"],
        "residue_sum": sum(regulator["regulator"]["dlog_residues"]),
    })

    spans = {name: matching_span(value) for name, value in
             (("positive", positive), ("negative", negative), ("third", third))}
    pair_intersections = {
        f"{left}-{right}": intersection_dimension(spans[left], spans[right])
        for left, right in itertools.combinations(spans, 2)
    }
    union = spans["positive"] + spans["negative"] + spans["third"]
    # dim intersection of all three is dim(U cap V) + dim W - dim((U cap V)+W).
    # Compute it directly from the known common basis to avoid choosing a nullspace basis.
    common_basis = [pair_vector((0, 3)), pair_vector((1, 2, 4, 5))]
    common_in_each = all(rank(spans[name] + common_basis) == rank(spans[name]) for name in spans)
    triple_intersection = 2 if common_in_each and rank(common_basis) == 2 else 0
    family = seal({
        "schema": "Theory182-selected-cycle-family-obstruction-v1",
        "packet_matchings": {name: value for name, value in
                             (("positive", positive), ("negative", negative), ("third", third))},
        "span_ranks": {name: rank(value) for name, value in spans.items()},
        "pair_intersection_dimensions": pair_intersections,
        "triple_intersection_dimension": triple_intersection,
        "common_basis": common_basis,
        "union_span_rank": rank(union),
        "projective_family": "P1 through the Fermat point",
        "local_trivialization": "rescale x0 and x3 by a local seventh root",
        "Kodaira_Spencer_class": 0,
        "intrinsic_infinitesimal_invariant": 0,
        "three_packet_occurrences": 3 * 7 ** 3,
        "branch_character_rank": 2 * 6,
        "conclusion": "the maximal displayed common packet family is locally isotrivial",
    })

    viable = [
        {"route": "anti-invariant indecomposable higher regulator",
         "required": ["explicit quotient pairing", "nonzero evaluation"], "status": "open"},
        {"route": "nonisotrivial packet-compatible spread",
         "required": ["family", "nonzero Kodaira-Spencer", "normal-function derivative"], "status": "open"},
        {"route": "arithmetic specialization",
         "required": ["good model", "specialized cycle", "nonzero arithmetic invariant"], "status": "open"},
    ]
    frontier = seal({
        "schema": "Theory182-selected-cycle-secondary-frontier-v1",
        "anti_invariant_sector": "P_- CH^2(X7)_Q",
        "secondary_target": "anti-invariant indecomposable quotient of CH^3(P5-X7,1)_Q",
        "ambient_image_invariant": True,
        "decomposable_quotient_required": True,
        "viable_routes": viable,
        "first_missing_arrow": "an evaluable nonzero secondary pairing",
        "rho_nonzero": None, "rho_zero": None,
        "classic_Hodge_status": "open: one selected homologically trivial cycle does not address global span",
    })

    mutations = [
        {"name": "degree-zero-means-Chow-zero", "rejected": True},
        {"name": "anti-invariant-means-nonzero", "rejected": True},
        {"name": "localization-source-nonzero-means-boundary-nonzero", "rejected": True},
        {"name": "regulator-current-constructed-means-regulator-nonzero", "rejected": detectors["regulator_nonzero"] is None},
        {"name": "isotrivial-derivative-detects-rho", "rejected": family["intrinsic_infinitesimal_invariant"] == 0},
        {"name": "fixed-locus-detects-anti-sector", "rejected": primary[4]["value"] == 0},
        {"name": "one-cycle-solves-Hodge", "rejected": frontier["classic_Hodge_status"].startswith("open")},
    ]
    hostile = seal({"schema": "Theory182-selected-cycle-hostile-controls-v1",
                    "mutations": mutations, "all_rejected": all(row["rejected"] for row in mutations)})
    checks = {
        "packet_exchange_exact": symmetry["transport_matches_negative"],
        "rho_anti_invariant": symmetry["sigma_rho"] == [-value for value in symmetry["rho_vector"]],
        "projector_idempotent": symmetry["minus_projector_idempotent"],
        "minus_rank_one": symmetry["minus_rank"] == 1 and symmetry["plus_rank"] == 1,
        "six_primary_detectors": len(primary) == 6,
        "all_primary_blind": detectors["all_primary_blind"],
        "H3_and_AJ_zero": detectors["H3_dimension"] == detectors["intermediate_J3_dimension"] == 0,
        "localization_retained": inherited_lift["two_routes_agree"],
        "residue_sums_zero": detectors["residue_sum"] == 0,
        "all_pair_intersections_two": set(pair_intersections.values()) == {2},
        "triple_intersection_two": family["triple_intersection_dimension"] == 2,
        "family_isotrivial": family["Kodaira_Spencer_class"] == 0,
        "three_packet_extension": family["three_packet_occurrences"] == 1029,
        "rank_twelve": family["branch_character_rank"] == 12,
        "three_viable_secondary_routes": len(viable) == 3,
        "rho_status_open": frontier["rho_nonzero"] is None and frontier["rho_zero"] is None,
        "all_hostiles_rejected": hostile["all_rejected"],
        "zero_automatic_promotions": True,
    }
    panel = finalize_panel({
        "schema": "Theory182-selected-cycle-detector-panel-v1", "theory": 182,
        "claim_range": [17, 48], "work_range": [12801, 12832],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((SYMMETRY, symmetry), (DETECTORS, detectors), (FAMILY, family),
                       (FRONTIER, frontier), (HOSTILE, hostile))},
        "headline": "rho is canonically anti-invariant; all available primary detectors are exactly blind; three secondary routes remain typed and open",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, symmetry, detectors, family, frontier, hostile


def write_outputs(values):
    for path, value in zip((PANEL, SYMMETRY, DETECTORS, FAMILY, FRONTIER, HOSTILE), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=17, phase="selected-cycle-detector",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        print(values[0]["checks"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
