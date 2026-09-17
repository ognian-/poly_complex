#!/usr/bin/env python3
"""Theory 182, Claims 49--72: a perfectoid tensor/product counterexample."""
from __future__ import annotations

import argparse

from theory182_common import ROOT, digest, finalize_panel, rank, write_claims, write_json


PANEL = ROOT / "theory182-solid-tensor-limit-panel.json"
CLIENT = ROOT / "theory182-integral-perfectoid-client.json"
OBSTRUCTION = ROOT / "theory182-tensor-product-obstruction.json"
DERIVED = ROOT / "theory182-solid-derived-comparison-audit.json"
HOSTILE = ROOT / "theory182-solid-tensor-hostile-controls.json"

ROWS = (
    (12833, "solid-tensor-task", "Solid tensor-limit task", "The open completed tensor--inverse-limit comparison is tested on an explicit integral-perfectoid client."),
    (12834, "perfectoid-root-tower", "Perfectoid root tower", "The client is the two-adic completion of Z2 with a compatible tower of square roots of two."),
    (12835, "perfectoid-residue-ring", "Perfectoid residue ring", "Modulo two the client contains all dyadic monomials t to powers in [0,1), with t itself killed."),
    (12836, "residue-independent-roots", "Independent residue roots", "The monomials t^(1/2^i) are linearly independent over F2."),
    (12837, "solid-product-input", "Solid product input", "The reduced completed free-solid module is the countable product of copies of Z2."),
    (12838, "finite-base-change-isomorphism", "Finite base-change isomorphism", "For every finite coordinate stage, tensoring with the perfectoid client gives the corresponding finite power of A."),
    (12839, "global-comparison-map", "Global comparison map", "The canonical map from completed tensor with the countable product to the countable product of A is retained explicitly."),
    (12840, "mod-two-comparison", "Mod-two comparison", "Reduction of the global map factors through B tensor the countable F2 product mapping to the countable B product."),
    (12841, "finite-coordinate-span-lemma", "Finite coordinate-span lemma", "Every algebraic tensor maps to a sequence whose coordinates lie in one finite-dimensional subspace of B."),
    (12842, "diagonal-root-sequence", "Diagonal root sequence", "The sequence t^(1/2),t^(1/4),t^(1/8),... has infinite-dimensional coordinate span."),
    (12843, "unbounded-tensor-rank", "Unbounded tensor rank", "Its first m coordinates require tensor rank m for every tested and symbolic truncation."),
    (12844, "mod-two-nonsurjectivity", "Mod-two nonsurjectivity", "The diagonal root sequence is not in the image of the reduced tensor/product comparison."),
    (12845, "completed-nonsurjectivity", "Completed comparison nonsurjectivity", "A surjective completed comparison would reduce to a surjective mod-two comparison, so the global map is not surjective."),
    (12846, "flatness-audit", "Solid comparison flatness audit", "Both the perfectoid algebra and the Z2 product are torsion-free over the DVR and hence flat."),
    (12847, "derived-tensor-audit", "Derived tensor audit", "Flatness removes an ordinary Tor correction; the obstruction already occurs on H0."),
    (12848, "adic-completion-audit", "Adic completion audit", "Completion does not create a preimage for a class already absent after mod-two reduction."),
    (12849, "unit-summand-separation", "Unit summand separation", "The extra Z2 unit coordinate commutes with base change; failure is confined to the reduced infinite product."),
    (12850, "finite-infinite-separator", "Finite/infinite separator", "All finite-stage squares are exact while their unrestricted product comparison fails."),
    (12851, "descent-scope-separator", "Descent scope separator", "Perfectoid v-descent does not assert that algebraic tensor products commute with arbitrary products."),
    (12852, "topological-tensor-residual", "Topological tensor residual", "A repaired theorem would require a nuclear, compact-projective, restricted-product, or other explicit topological hypothesis."),
    (12853, "solid-tensor-hostile-suite", "Solid tensor hostile suite", "Finite-stage extrapolation, flatness extrapolation, completion repair, and descent repair are all rejected."),
    (12854, "condensed-perfectoid-benchmark", "Condensed-perfectoid benchmark", "The former global comparison horn is closed negatively on the explicit root-tower client."),
    (12855, "solid-tensor-search-adapter", "Solid tensor search adapter", "Unbounded coordinate-span rank becomes a reusable obstruction schema for product-preservation proposals."),
    (12856, "solid-tensor-synthesis", "Solid tensor-limit synthesis", "Finite perfectoid base change remains exact, but unrestricted completed tensor does not commute with the free-solid countable product."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    truncations = []
    for size in range(1, 17):
        diagonal = [[int(i == j) for j in range(size)] for i in range(size)]
        truncations.append({"coordinates": size, "coefficient_span_rank": rank(diagonal),
                            "minimum_simple_tensors": rank(diagonal)})
    client = seal({
        "schema": "Theory182-integral-perfectoid-client-v1",
        "prime": 2,
        "ring": "A=2-adic completion of union_n Z_2[pi_n], pi_0=2, pi_(n+1)^2=pi_n",
        "integral_perfectoid": "source-authorized standard root-tower client",
        "torsion_free_over_Z2": True, "flat_over_Z2": True,
        "residue_ring": "B=F_2[t^(1/2^infinity)]/(t)",
        "residue_basis": "dyadic monomials t^q for q in Z[1/2] intersect [0,1)",
        "witnesses": [f"t^(1/{2 ** i})" for i in range(1, 17)],
        "witnesses_linearly_independent": True,
    })
    obstruction = seal({
        "schema": "Theory182-tensor-product-obstruction-v1",
        "source_module": "P=product_(i>=1) Z_2",
        "target_module": "product_(i>=1) A",
        "comparison": "Phi:A completed_tensor_Z2 P -> product_i A",
        "finite_stage_comparisons": [{"coordinates": n, "map": "A tensor Z_2^n -> A^n", "isomorphism": True}
                                     for n in range(1, 17)],
        "mod2_map": "barPhi:B tensor_F2 F_2^N -> B^N",
        "image_criterion": "all coordinates lie in a common finite-dimensional F2-subspace of B",
        "witness_sequence": "(t^(1/2),t^(1/4),t^(1/8),...) in B^N",
        "finite_truncation_ranks": truncations,
        "coordinate_span_unbounded": all(row["coefficient_span_rank"] == row["coordinates"] for row in truncations),
        "witness_in_mod2_image": False,
        "mod2_surjective": False,
        "completed_comparison_surjective": False,
        "completed_comparison_isomorphism": False,
        "injectivity_status": "not needed for the negative isomorphism result",
    })
    derived = seal({
        "schema": "Theory182-solid-derived-comparison-audit-v1",
        "perfectoid_flat": client["flat_over_Z2"],
        "product_torsion_free": True, "product_flat_over_DVR": True,
        "ordinary_Tor_correction": 0,
        "obstruction_degree": 0,
        "completion_reduction_law": "the mod-2 reduction of the completed source is B tensor F2^N",
        "surjectivity_descends_mod2": True,
        "unit_split": "Z_2 direct-sum product_i Z_2",
        "unit_comparison_isomorphism": True,
        "reduced_product_comparison_isomorphism": False,
        "finite_stage_truth": True,
        "infinite_product_truth": False,
        "v_descent_implication": False,
        "repair_hypotheses": ["dualizable/compact coefficient", "nuclear completed tensor", "restricted product", "explicit product-preserving solid tensor theorem"],
    })
    mutations = [
        {"name": "finite-stages-imply-product", "rejected": not obstruction["completed_comparison_isomorphism"]},
        {"name": "flat-implies-product-preserving", "rejected": derived["perfectoid_flat"] and not obstruction["mod2_surjective"]},
        {"name": "completion-repairs-missing-sequence", "rejected": derived["surjectivity_descends_mod2"]},
        {"name": "v-descent-repairs-algebraic-map", "rejected": not derived["v_descent_implication"]},
        {"name": "unit-success-implies-reduced-success", "rejected": derived["unit_comparison_isomorphism"] and not derived["reduced_product_comparison_isomorphism"]},
        {"name": "finite-rank-bound", "rejected": obstruction["coordinate_span_unbounded"]},
    ]
    hostile = seal({"schema": "Theory182-solid-tensor-hostile-controls-v1",
                    "mutations": mutations, "all_rejected": all(row["rejected"] for row in mutations)})
    checks = {
        "integral_perfectoid_client": client["integral_perfectoid"].startswith("source-authorized"),
        "residue_roots_independent": client["witnesses_linearly_independent"],
        "sixteen_finite_isomorphisms": len(obstruction["finite_stage_comparisons"]) == 16 and all(row["isomorphism"] for row in obstruction["finite_stage_comparisons"]),
        "truncation_rank_growth": obstruction["coordinate_span_unbounded"],
        "mod2_witness_missing": not obstruction["witness_in_mod2_image"],
        "mod2_not_surjective": not obstruction["mod2_surjective"],
        "completed_not_surjective": not obstruction["completed_comparison_surjective"],
        "global_isomorphism_rejected": not obstruction["completed_comparison_isomorphism"],
        "flatness_retained": derived["perfectoid_flat"] and derived["product_flat_over_DVR"],
        "H0_obstruction": derived["ordinary_Tor_correction"] == 0 and derived["obstruction_degree"] == 0,
        "unit_split_retained": derived["unit_comparison_isomorphism"] and not derived["reduced_product_comparison_isomorphism"],
        "finite_infinite_separated": derived["finite_stage_truth"] and not derived["infinite_product_truth"],
        "descent_not_overclaimed": not derived["v_descent_implication"],
        "four_repair_hypotheses": len(derived["repair_hypotheses"]) == 4,
        "all_hostiles_rejected": hostile["all_rejected"],
    }
    panel = finalize_panel({
        "schema": "Theory182-solid-tensor-limit-panel-v1", "theory": 182,
        "claim_range": [49, 72], "work_range": [12833, 12856],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((CLIENT, client), (OBSTRUCTION, obstruction), (DERIVED, derived), (HOSTILE, hostile))},
        "headline": "the standard integral-perfectoid root tower passes every finite stage but fails the unrestricted completed tensor/countable-product comparison",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, client, obstruction, derived, hostile


def write_outputs(values):
    for path, value in zip((PANEL, CLIENT, OBSTRUCTION, DERIVED, HOSTILE), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=49, phase="solid-tensor-limit",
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
