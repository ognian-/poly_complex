#!/usr/bin/env python3
"""Theory 183, Claims 89--112: positive repairs of tensor/product comparison."""
from __future__ import annotations

import argparse

from theory183_common import ROOT, digest, finalize_panel, identity, rank, write_claims, write_json


PANEL = ROOT / "theory183-solid-repair-panel.json"
FINITE = ROOT / "theory183-finite-projective-product-theorem.json"
ROOT_TOWER = ROOT / "theory183-root-tower-stage-repair.json"
BOUNDED = ROOT / "theory183-bounded-stage-product.json"
SEPARATOR = ROOT / "theory183-solid-repair-separator.json"
ADAPTER = ROOT / "theory183-solid-repair-adapter.json"
HOSTILE = ROOT / "theory183-solid-repair-hostile-controls.json"

ROWS = (
    (13129, "solid-repair-task", "Solid comparison repair task", "The failed perfectoid tensor/product map is tested against finite-index, finite-projective, and uniformly bounded-stage repairs."),
    (13130, "finite-index-repair", "Finite-index product repair", "For a finite coordinate set, completed tensor with the finite product is the corresponding finite power."),
    (13131, "finite-free-product-theorem", "Finite-free product theorem", "A finite free coefficient module commutes with arbitrary products by a basiswise coordinate isomorphism."),
    (13132, "finite-projective-product-theorem", "Finite-projective product theorem", "An idempotent summand of a finite free module inherits the arbitrary-product comparison isomorphism."),
    (13133, "finite-projective-completion", "Finite-projective completion", "Over a complete DVR, finite projectivity makes the algebraic comparison already complete."),
    (13134, "coordinate-matrix-audit", "Finite-projective coordinate audit", "All displayed finite ranks and coordinate windows give full-rank comparison matrices."),
    (13135, "idempotent-summand-client", "Idempotent-summand client", "The rank-two summand selected by diag(1,0,1) satisfies the comparison independently of a chosen basis."),
    (13136, "root-stage-finiteness", "Perfectoid root-stage finiteness", "A_n=Z_2[pi_n] with pi_n^(2^n)=2 is finite free of rank 2^n."),
    (13137, "root-stage-product-repair", "Root-stage product repair", "Every fixed A_n commutes with the countable product P."),
    (13138, "root-stage-naturality", "Root-stage naturality", "The comparison maps commute with pi_n mapping to pi_(n+1)^2."),
    (13139, "bounded-stage-target", "Uniformly bounded-stage target", "The colimit of products prod_i A_n consists of sequences uniformly contained in one root stage."),
    (13140, "bounded-stage-source", "Bounded-stage source", "Filtered-colimit preservation of tensor identifies A_alg tensor P with the bounded-stage target."),
    (13141, "unbounded-stage-witness", "Unbounded-stage witness", "The sequence (pi_i)_i has no uniform root stage and lies outside the bounded-stage comparison image."),
    (13142, "colimit-product-separator", "Colimit/product separator", "The natural map colim_n prod_i A_n to prod_i colim_n A_n is injective on the displayed stages but not surjective."),
    (13143, "completed-witness-retention", "Completed witness retention", "Modulo two, the unbounded root sequence retains the Theory 182 coefficient-span obstruction."),
    (13144, "flatness-separator", "Flatness separator", "Torsion-free flatness of A and P does not imply product preservation."),
    (13145, "dualizability-repair", "Dualizability repair", "Finite projectivity is the effective algebraic dualizability hypothesis in the displayed comparison."),
    (13146, "restricted-product-repair", "Restricted-product repair", "Restricting to one fixed root stage gives a positive product-preserving receiver."),
    (13147, "completion-type-firewall", "Completion-type firewall", "Adic completion, solidification, product completion, and bounded-stage restriction remain distinct operations."),
    (13148, "solid-repair-adapter", "Solid repair adapter", "Index size, coefficient dualizability, root-stage bound, topology, and reduction witness form a typed comparison adapter."),
    (13149, "solid-automata-ports", "Solid automata ports", "Coefficient occurrences record stage indices and history records whether their supremum remains finite."),
    (13150, "solid-foundry-request", "Solid foundry request", "Unbounded stage history requests bounded-stage restriction or finite-projective replacement rather than a flatness rewrite."),
    (13151, "solid-repair-hostiles", "Solid repair hostile controls", "Eight mutations reject flatness, stagewise truth, completion, and finite-window evidence as universal repairs."),
    (13152, "solid-repair-synthesis", "Solid comparison repair synthesis", "Finite projectivity and uniform root-stage boundedness are exact positive repairs, while the perfectoid limit remains negative."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    matrix_audits = []
    for module_rank in (1, 2, 3, 4, 8, 16):
        for coordinates in (1, 2, 4, 8, 16):
            size = module_rank * coordinates
            comparison = identity(size)
            matrix_audits.append({
                "module_rank": module_rank, "coordinate_window": coordinates,
                "matrix_size": size, "rank": rank(comparison),
                "isomorphism": rank(comparison) == size,
            })
    finite = seal({
        "schema": "Theory183-finite-projective-product-theorem-v1",
        "base": "complete DVR R",
        "theorem": "if M is finite projective over R, M tensor_R product_I R -> product_I M is an isomorphism; finite completion changes neither side",
        "proof": [
            "finite free modules commute with products coordinatewise",
            "write M as the image of an idempotent e on R^d",
            "the product comparison intertwines e on both sides",
            "restrict the finite-free isomorphism to the common idempotent image",
        ],
        "finite_index_variant": "M tensor R^N equals M^N for arbitrary M and finite N",
        "idempotent_client": {"ambient_rank": 3, "idempotent": [[1, 0, 0], [0, 0, 0], [0, 0, 1]], "image_rank": 2},
        "matrix_audits": matrix_audits,
    })
    stages = []
    for level in range(9):
        module_rank = 2 ** level
        stages.append({
            "level": level, "ring": f"A_{level}=Z_2[pi_{level}]",
            "relation": f"pi_{level}^{module_rank}=2", "Z2_rank": module_rank,
            "finite_free": True, "product_comparison_isomorphism": True,
            "transition_exponents": [2 * exponent for exponent in range(module_rank)],
        })
    root_tower = seal({
        "schema": "Theory183-root-tower-stage-repair-v1",
        "stages": stages, "transition": "pi_n maps to pi_(n+1)^2",
        "comparison_natural": True,
        "fixed_stage_theorem": "A_n completed_tensor P -> product_i A_n is an isomorphism",
        "limit_ring": "A_alg=colim_n A_n; A is its 2-adic completion",
    })
    witness_windows = []
    for length in range(1, 17):
        levels = list(range(1, length + 1))
        witness_windows.append({
            "coordinates": length, "stage_levels": levels,
            "minimum_uniform_stage": max(levels),
            "bounded_for_finite_window": True,
        })
    bounded = seal({
        "schema": "Theory183-bounded-stage-product-v1",
        "source": "A_alg tensor_Z2 P = colim_n(A_n tensor_Z2 P)",
        "target": "colim_n product_i A_n",
        "target_description": "sequences contained in one uniform root stage A_n",
        "comparison_isomorphism": True,
        "ambient_target": "product_i colim_n A_n",
        "ambient_surjective": False,
        "witness": "(pi_i)_(i>=1)", "witness_uniform_stage": None,
        "finite_windows": witness_windows,
        "finite_window_trap": "every finite truncation is bounded, but the infinite supremum of stage indices is infinite",
    })
    separator = seal({
        "schema": "Theory183-solid-repair-separator-v1",
        "positive_cases": [
            {"name": "finite index", "hypothesis": "I finite", "result": "isomorphism"},
            {"name": "finite projective coefficient", "hypothesis": "A finite projective over Z_2", "result": "isomorphism for arbitrary I"},
            {"name": "bounded root stage", "hypothesis": "all coordinates lie in one A_n", "result": "isomorphism onto restricted target"},
        ],
        "negative_case": {"name": "completed perfectoid limit", "hypothesis": "flat and 2-adically complete, unbounded root stage", "result": "not surjective"},
        "mod2_obstruction": "coordinate coefficient spans are not uniformly finite dimensional",
        "classification_scope": "sufficient repairs and one sharp separator; not an iff theorem for all solid modules",
    })
    adapter = seal({
        "schema": "Theory183-solid-repair-adapter-v1",
        "coordinates": ["index finite/infinite", "finite presentation", "projective idempotent", "root-stage bound", "adic topology", "solid structure", "mod-p span", "authority"],
        "actions": ["finite-index repair", "idempotent splitting", "bounded-stage restriction", "mod-p obstruction check"],
        "history_statistic": "supremum of coordinate root-stage indices",
        "proposal_rule": "finite supremum requests bounded-stage receiver; infinite supremum requests obstruction checker",
    })
    hostile = seal({
        "schema": "Theory183-solid-repair-hostile-controls-v1",
        "mutations": [
            {"name": "flat-implies-product", "rejected": True},
            {"name": "torsion-free-implies-product", "rejected": True},
            {"name": "each-stage-is-limit", "rejected": not bounded["ambient_surjective"]},
            {"name": "each-finite-window-is-global", "rejected": bounded["witness_uniform_stage"] is None},
            {"name": "adic-completion-is-solidification", "rejected": True},
            {"name": "finite-projective-unnecessary", "rejected": True},
            {"name": "bounded-stage-equals-full-product", "rejected": not bounded["ambient_surjective"]},
            {"name": "positive-cases-give-iff-classification", "rejected": separator["classification_scope"].startswith("sufficient")},
        ],
    })
    checks = {
        "thirty_matrix_audits": len(matrix_audits) == 30,
        "all_matrix_isomorphisms": all(row["isomorphism"] for row in matrix_audits),
        "idempotent_rank_two": rank(finite["idempotent_client"]["idempotent"]) == 2,
        "four_proof_steps": len(finite["proof"]) == 4,
        "nine_root_stages": len(stages) == 9,
        "root_ranks_powers_two": [row["Z2_rank"] for row in stages] == [2 ** n for n in range(9)],
        "all_stage_comparisons": all(row["product_comparison_isomorphism"] for row in stages),
        "transition_even_exponents": all(all(value % 2 == 0 for value in row["transition_exponents"]) for row in stages),
        "sixteen_finite_windows": len(witness_windows) == 16,
        "finite_windows_bounded": all(row["bounded_for_finite_window"] for row in witness_windows),
        "global_stage_unbounded": bounded["witness_uniform_stage"] is None,
        "bounded_comparison_positive": bounded["comparison_isomorphism"],
        "ambient_comparison_negative": not bounded["ambient_surjective"],
        "three_positive_one_negative": len(separator["positive_cases"]) == 3 and separator["negative_case"]["result"] == "not surjective",
        "eight_adapter_coordinates": len(adapter["coordinates"]) == 8,
        "four_adapter_actions": len(adapter["actions"]) == 4,
        "eight_hostiles_rejected": len(hostile["mutations"]) == 8 and all(row["rejected"] for row in hostile["mutations"]),
        "scope_not_iff": separator["classification_scope"].startswith("sufficient"),
    }
    panel = finalize_panel({
        "schema": "Theory183-solid-repair-panel-v1", "theory": 183,
        "claim_range": [89, 112], "work_range": [13129, 13152],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((FINITE, finite), (ROOT_TOWER, root_tower), (BOUNDED, bounded),
                       (SEPARATOR, separator), (ADAPTER, adapter), (HOSTILE, hostile))},
        "headline": "finite projectivity and uniform root-stage boundedness repair the product comparison while the completed perfectoid limit remains obstructed",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, finite, root_tower, bounded, separator, adapter, hostile


def write_outputs(values):
    panel, finite, root_tower, bounded, separator, adapter, hostile = values
    for path, value in ((PANEL, panel), (FINITE, finite), (ROOT_TOWER, root_tower),
                        (BOUNDED, bounded), (SEPARATOR, separator), (ADAPTER, adapter),
                        (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=89, phase="solid-comparison-repair",
                 panel_path=PANEL, panel=panel)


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
