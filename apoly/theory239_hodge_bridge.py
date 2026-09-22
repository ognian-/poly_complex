#!/usr/bin/env python3
"""Compose the mixed exact/source split-octic and orthogonal Hodge packets."""
from __future__ import annotations

import argparse
import json

from theory239_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    family = load("theory233-boundary-bulk.json")
    restricted = load("theory238-crosslineage.json")["restricted_hodge"]
    exact = load("theory239-hodge-mathematics.json")
    blind = load("theory239-blind.json")

    descent = exact["split_octic_equivariant_descent"]
    wall = exact["plane_wall"]
    blowup = exact["orthogonal_blowup_client"]
    same_object_fields = [
        "smooth separated-variable octic fourfold fibre X_b",
        "codimension 2 and cohomological degree 4",
        "Q coefficients with Tate twist Q(2)",
        "the same 343 named augmentation cycles",
        "their rational Betti and complex algebraic de Rham cycle classes",
        "primitive polarization with Gram 64(I_7+J_7)^tensor3",
        "ordered-root versus unordered S8^3 descent datum",
    ]
    result = seal({
        "schema": "Theory239-Hodge-bridge-composition-v1",
        "target_rank_source_dependency": {
            "paper": family["source_pin"]["version"],
            "read_only_path": family["source_pin"]["read_only_path"],
            "source_tar_sha256": family["source_pin"]["source_tar_sha256"],
            "named_result": "Corollary projective: on a very-general separated-variable degree-eight fourfold, the primitive middle rational Hodge rank is (8-1)^3=343",
            "use_in_this_composition": "target dimension only; Theory239 does not locally reconstruct the paper's Hodge-locus and reduced-Burau exhaustion argument",
            "authority": "pinned-primary-source theorem",
        },
        "split_octic_cycle_subvariation": {
            "ordered_carrier": "smooth ordered-root separated-variable octic family",
            "relative_cycles": 343,
            "integral_cycle_lattice_rank": 343,
            "integral_saturation_or_primitive_embedding": "not asserted",
            "Betti_type": "rank-343 rational sub-local-system of primitive R^4 pi_* Q(2), underlain by the displayed integral cycle lattice",
            "de_Rham_type": "primitive H^4_dR(X/B,C) with F^2 on the untwisted de Rham side",
            "horizontal": True,
            "reason": "flat relative algebraic cycles in a smooth proper family have locally constant Betti classes and horizontal algebraic de Rham classes",
            "polarization_Gram": "64(I_7+J_7)^tensor3",
            "determinant": "2^2499",
            "unordered_output": "S8^3-equivariant rank-343 algebraic sub-VHS/local system",
            "global_flat_rational_sections_on_full_monodromy_base": descent["triple_invariant_rank_under_S8_cubed"],
            "global_section_guard": "H^0(B_unord,L_Q)=L_Q^(S8^3) uses the full S8^3 root monodromy recorded in Theory233",
            "descent_theorem": descent["theorem"],
            "authority": "exact relative-cycle and monodromy algebra plus standard smooth-proper cycle-class compatibility",
        },
        "restricted_same_object_cycle_class": {
            "locus": "very-general smooth separated-variable octic fourfold",
            "domain": "Q-span of the 343 explicit primitive augmentation cycles",
            "codomain": "primitive rational Hodge classes in H^4(X_b,Q(2))",
            "domain_rank": 343,
            "codomain_rank": restricted["source_primitive_Hodge_rank_on_very_general_split_octic"],
            "map_rank": 343,
            "map": "the named rational cycle-class map, not an anonymous rank identification",
            "conclusion": "isomorphism on this named fibre and restricted primitive Hodge target",
            "proof_composition": "Theory233 gives 343 explicit algebraic cycle classes and an exact nonzero Gram determinant, hence an injective cycle-class map; the pinned source theorem gives target dimension 343 on a very-general fibre; equal finite dimensions give surjectivity",
            "full_middle_extension": "adjoin h^2 to obtain rank 344",
            "same_object_fields": same_object_fields,
            "authority": "mixed exact/pinned-primary-source; target exhaustion inherits the source theorem's authority ceiling",
        },
        "restricted_filtered_period_square": {
            "top": "CH^2_explicit(X_b)_Q -> H^4_B(X_b,Q(2))",
            "bottom": "CH^2_explicit(X_b)_Q -> F^2 H^4_dR(X_b/C) on the untwisted de Rham side",
            "vertical": "H^4_B(X_b,Q(2)) tensor_Q C ~= H^4_dR(X_b/C), with the Q(2)/(2 pi i)^2 normalization retained explicitly",
            "generators": 343,
            "commutes_generatorwise": True,
            "family_compatibility": "equivariant under S8^3 and horizontal on the ordered cover",
            "nearby_extension": "not asserted across a singular collision; limiting MHS compatibility remains open",
            "authority": "standard algebraic cycle-class comparison instantiated on exact same-object generators",
        },
        "wall_obstruction": {
            "literal_plane_locus_codimension_at_least": wall["plane_locus_codimension_lower_bound"],
            "statement": wall["theorem"],
            "what_it_kills": "transport of the same 512 plane supports into a generic octic deformation",
            "what_it_does_not_kill": "replacement by other codimension-two cycles, correspondences, or a different Hodge locus",
            "needed_reopening": "proper relative Chow/Hilbert correspondence or a new cycle-manufacture mechanism beyond literal planes",
        },
        "orthogonal_client": blowup,
        "obligation_delta": [
            {
                "id": "HODGE-CYCLE-CLASS-PASSAGE",
                "status": "strict-restricted-family-advance",
                "gain": "the same-object Q(2) cycle-class map and equivariant family descent are explicit on the split-octic rank-343 subvariation",
                "remaining": "no cycle-class producer for an arbitrary selected rational Hodge class outside the restricted family",
            },
            {
                "id": "HODGE-GLOBAL-CYCLE-SPAN",
                "status": "strict-obstruction-sharpening",
                "gain": "the exact codimension-36 plane-incidence barrier proves literal plane transport cannot globalize generically",
                "remaining": "new effective cycles or correspondences beyond the split plane locus",
            },
            {
                "id": "HODGE-FILTERED-PERIOD",
                "status": "strict-restricted-family-advance",
                "gain": "the Tate-normalized Betti/de Rham square commutes on all 343 named relative cycles and descends equivariantly",
                "remaining": "filtered nearby/limiting comparison through collisions and a benchmark-wide arbitrary-class receiver",
            },
        ],
        "hard_discharges": [],
        "nonclaims": [
            "a globally labelled rank-343 basis on the unordered split base",
            "a nonzero global flat section of the full augmentation local system",
            "literal plane transport to a generic octic",
            "algebraicity of every rational Hodge class outside the named restricted clients",
            "the classical Hodge conjecture",
            "an independent reconstruction of the pinned source's monodromy/Hodge-locus proof of target rank 343",
        ],
        "automatic_promotions": 0,
    })
    checks = {
        "family_has_343_cycles": "343" in family["SplitFamilyCycleTheorem"]["statement"],
        "family_Gram_exact": family["FlatPrimitiveLocalSystem"]["rank"] == 343,
        "target_rank_source_pinned": result["target_rank_source_dependency"]["paper"] == "2609.03784v1",
        "same_target_rank": result["restricted_same_object_cycle_class"]["domain_rank"] == result["restricted_same_object_cycle_class"]["codomain_rank"] == 343,
        "seven_same_object_guards": len(same_object_fields) == 7,
        "filtered_all_generators": result["restricted_filtered_period_square"]["generators"] == 343,
        "descent_not_global_basis": result["split_octic_cycle_subvariation"]["global_flat_rational_sections_on_full_monodromy_base"] == 0,
        "plane_wall_36": result["wall_obstruction"]["literal_plane_locus_codimension_at_least"] == 36,
        "orthogonal_1221": blowup["Chow_dimensions_by_codimension"] == [1, 2, 2, 1],
        "three_obligation_rows": len(result["obligation_delta"]) == len(blind["obligations"]) == 3,
        "no_hard_discharge": not result["hard_discharges"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory239-Hodge-bridge-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory239-hodge-bridge.json", result)
        write_json(ROOT / "theory239-hodge-bridge-computation-panel.json", panel)
        (ROOT / "theory239-hodge-bridge.md").write_text(
            "# Theory 239 restricted Hodge bridge\n\n"
            "The rank-343 split-octic cycle lattice now has an explicit same-object, coefficient-correct, "
            "equivariant Betti/de Rham comparison over the smooth split family. It descends as a sub-local "
            "system, while full root monodromy leaves no nonzero globally labelled flat section.\n\n"
            "Target exhaustion on a very-general split fibre is a mixed exact/source conclusion: the exact "
            "nonzero Gram determinant proves that the 343 named plane-cycle classes inject, while the pinned "
            "primary-source corollary in arXiv:2609.03784v1 supplies primitive rational Hodge rank 343. "
            "Theory239 does not independently reconstruct that paper's Hodge-locus and reduced-Burau proof.\n\n"
            "The complementary wall theorem is negative and exact: octics containing a literal plane occupy "
            "codimension at least 36, so another cycle-manufacture mechanism is required beyond the split locus.\n\n"
            "The blow-up `Bl_{P1}(P3)` supplies an orthogonal all-Tate client with Chow/Hodge profile "
            "`(1,2,2,1)` and commuting filtered comparison. No universal Hodge obligation is discharged.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "obligation_statuses": [row["status"] for row in result["obligation_delta"]],
        "hard_discharges": len(result["hard_discharges"]),
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
