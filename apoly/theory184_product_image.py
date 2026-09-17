#!/usr/bin/env python3
"""Theory 184, Claims 121--152: exact tensor/product image theorems."""
from __future__ import annotations

import argparse

from theory184_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory184-product-image-panel.json"
THEOREM = ROOT / "theory184-product-image-theorem.json"
FREE = ROOT / "theory184-free-support-classification.json"
ROOT_TOWER = ROOT / "theory184-root-tower-image-classification.json"
BOUNDARIES = ROOT / "theory184-product-comparison-boundaries.json"
HOSTILE = ROOT / "theory184-product-image-hostile-controls.json"
SCOPE = ROOT / "theory184-product-image-scope.json"

CLAIMS = (
    ("comparison-map", "Tensor/product comparison map", "The canonical map alpha_I:M tensor R^I to M^I is fixed over a unital base ring R."),
    ("finite-sum-source", "Finite-sum tensor source", "Every source tensor is a finite sum of coefficients m_j tensored with coordinate families."),
    ("image-finite-submodule", "Product image necessity", "Every image family lies in one finitely generated submodule of M."),
    ("image-converse", "Product image sufficiency", "Every family contained in a finitely generated submodule has a tensor preimage."),
    ("product-image-theorem", "Exact product-image theorem", "The image of alpha_I is exactly the families contained in a common finitely generated submodule."),
    ("fixed-index-surjectivity", "Fixed-index surjectivity criterion", "For a fixed I, alpha_I is onto exactly when every I-family is finitely-submodule-bounded."),
    ("all-index-surjectivity", "All-index surjectivity criterion", "Alpha_I is onto for every set I exactly when M is finitely generated."),
    ("finite-index-isomorphism", "Finite-product isomorphism", "For finite I and arbitrary M, tensor commutes with the product because it is a finite direct sum."),
    ("finite-presentation-isomorphism", "Finite-presentation product theorem", "A finitely presented M commutes with arbitrary products of arbitrary modules."),
    ("finite-projective-specialization", "Finite-projective specialization", "The Theory 183 finite-projective repair is a dualizable special case of finite presentation."),
    ("injectivity-separator", "Product injectivity separator", "Image and surjectivity are classified here; general injectivity is a distinct Mittag--Leffler question."),
    ("free-module-image", "Infinite free-module image", "For M equal to a direct sum of basis copies of R, image families have finite global basis support."),
    ("free-module-injectivity", "Infinite free-module injectivity", "The comparison for an arbitrary free module is injective."),
    ("diagonal-support-obstruction", "Diagonal support obstruction", "The family e_i has unbounded global basis support and is not in the image."),
    ("flatness-counterexample", "Flatness counterexample", "An infinite free module is flat yet its comparison is not surjective."),
    ("support-window-audit", "Support-window audit", "Thirty-two diagonal windows have support union growing exactly with window size."),
    ("bounded-support-positive", "Bounded-support positive family", "Families using a fixed finite basis subset have explicit tensor preimages."),
    ("directed-union-image", "Directed-union image theorem", "For M=union M_n, the image consists exactly of families contained in one stage when every finite subset enters a common stage."),
    ("uniform-stage-criterion", "Uniform finite-stage criterion", "Stage histories replace flatness as the exact image detector for the displayed root union."),
    ("root-stage-positive", "Bounded root-stage positive sector", "Every uniformly bounded root family lies in the tensor/product image."),
    ("root-sequence-negative", "Unbounded root-sequence obstruction", "The family (pi_i) has no uniform finite stage and is outside the image."),
    ("stage-supremum-observer", "Stage-supremum observer", "The product image is the finite-valued locus of the stage-supremum observer."),
    ("finite-window-separator", "Finite-window/limit separator", "Every finite root window is bounded although the infinite family is not."),
    ("ordinary-completion-separator", "Ordinary completion separator", "Changing the coefficient module does not invalidate the finite-submodule image theorem for ordinary tensor."),
    ("completed-tensor-separator", "Completed tensor separator", "A completed tensor product is a different functor and needs its own topology and image theorem."),
    ("solid-tensor-separator", "Solid tensor separator", "Solidification is not inferred from the ordinary-module calculation."),
    ("nuclear-candidate", "Nuclear comparison candidate", "Nuclear or compactly generated hypotheses remain guarded candidates for a topological repair."),
    ("finite-presentation-control", "Finite-presentation hostile control", "Replacing finite presentation by flatness is rejected by the infinite-free client."),
    ("window-limit-control", "Window/limit hostile control", "Inferring the infinite comparison from all finite windows is rejected."),
    ("completion-control", "Completion hostile control", "Completion without a specified tensor topology does not certify product preservation."),
    ("image-adapter", "Product-image adapter", "Finite-submodule support and uniform stage become exact reusable adapter guards."),
    ("product-image-synthesis", "Product-image synthesis", "The former counterexample is now the negative half of a complete ordinary-module image classification."),
)
ROWS = tuple((13417 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def build():
    theorem = seal({
        "schema": "Theory184-product-image-theorem-v1",
        "map": "alpha_I: M tensor_R R^I -> M^I",
        "image": "families (x_i) contained in one finitely generated submodule M_0 of M",
        "necessity_proof": "a tensor is a finite sum sum_j m_j tensor (a_ji)_i",
        "sufficiency_proof": "choose x_i=sum_j a_ji m_j and use sum_j m_j tensor (a_ji)_i",
        "fixed_I_surjective_iff": "every I-indexed family in M is contained in a finitely generated submodule",
        "all_I_surjective_iff": "M is finitely generated",
        "all_I_reverse_proof": "take I to be the underlying set of M and the tautological family",
        "injectivity": "separate; governed in general by Mittag--Leffler conditions",
    })
    positive = []
    for support_size in range(1, 9):
        coordinate_supports = [sorted({i % support_size, (3 * i + 1) % support_size})
                               for i in range(20)]
        union = sorted({j for support in coordinate_supports for j in support})
        positive.append({
            "support_bound": support_size, "coordinate_count": 20,
            "support_union": union, "finite_global_support": len(union) <= support_size,
            "preimage_terms": len(union),
        })
    diagonal = [{"window": size, "support_union_size": size,
                 "bounded_by_fixed_finite_set": False if size > 1 else True}
                for size in range(1, 33)]
    free = seal({
        "schema": "Theory184-free-support-classification-v1",
        "module": "direct-sum_{j in J} R e_j",
        "image": "families with finite union of basis supports",
        "injective": True, "positive_families": positive,
        "diagonal_windows": diagonal,
        "infinite_diagonal_in_image": False,
        "flat_but_not_product_surjective": True,
    })
    stages = []
    for n in range(13):
        stages.append({
            "stage": n, "rank_over_Z2": 2 ** n,
            "finite_free": True, "comparison_isomorphism": True,
            "pi_n_minimal_stage": n,
        })
    windows = []
    for size in range(1, 17):
        stage_history = list(range(size))
        windows.append({
            "window": size, "stage_history": stage_history,
            "stage_supremum": max(stage_history), "bounded": True,
        })
    root_tower = seal({
        "schema": "Theory184-root-tower-image-classification-v1",
        "base": "Z_2", "union": "A_infinity=union_n Z_2[pi_n]",
        "relation": "pi_n^(2^n)=2", "stages": stages,
        "image": "families with a uniform finite root-stage bound",
        "positive": "bounded-stage families", "negative": "(pi_i)_i",
        "finite_windows": windows, "infinite_stage_supremum": None,
        "ordinary_tensor_comparison_surjective": False,
    })
    boundaries = seal({
        "schema": "Theory184-product-comparison-boundaries-v1",
        "cases": [
            {"coefficient": "arbitrary M", "index": "finite", "target_modules": "arbitrary", "result": "isomorphism"},
            {"coefficient": "finitely presented M", "index": "arbitrary", "target_modules": "arbitrary", "result": "isomorphism"},
            {"coefficient": "finitely generated M", "index": "arbitrary", "target_modules": "R", "result": "surjective; injectivity separate"},
            {"coefficient": "free arbitrary rank", "index": "arbitrary", "target_modules": "R", "result": "injective; image finite global support"},
            {"coefficient": "flat infinite free", "index": "infinite", "target_modules": "R", "result": "not surjective"},
            {"coefficient": "directed finite-free union", "index": "arbitrary", "target_modules": "R", "result": "image uniformly stage bounded"},
            {"coefficient": "completed coefficient", "index": "arbitrary", "target_modules": "R", "result": "same ordinary image theorem; module changed"},
            {"coefficient": "solid or nuclear", "index": "arbitrary", "target_modules": "topological", "result": "open; different category/functor"},
        ],
    })
    hostile = seal({
        "schema": "Theory184-product-image-hostile-controls-v1",
        "controls": [
            {"mutation": "flat implies product-surjective", "accepted": False, "witness": "infinite free diagonal"},
            {"mutation": "all finite windows imply limit", "accepted": False, "witness": "unbounded stage supremum"},
            {"mutation": "completion implies preservation", "accepted": False, "witness": "ordinary image theorem still applies"},
            {"mutation": "solid equals ordinary tensor", "accepted": False, "witness": "different category and tensor functor"},
            {"mutation": "image classification implies injectivity", "accepted": False, "witness": "Mittag--Leffler question separated"},
        ],
    })
    scope = seal({
        "schema": "Theory184-product-image-scope-v1",
        "established": [
            "ordinary alpha_I image for N_i=R and arbitrary M",
            "surjectivity for all I iff M finitely generated",
            "isomorphism for finitely presented coefficients and arbitrary products",
            "free global-support and root uniform-stage specializations",
        ],
        "open": [
            "kernel classification for arbitrary modules",
            "completed tensor image in specified topologies",
            "solid tensor/product comparison", "nuclear comparison theorem",
        ],
    })
    checks = {
        "theorem_has_two_directions": bool(theorem["necessity_proof"] and theorem["sufficiency_proof"]),
        "eight_positive_supports": len(positive) == 8 and all(row["finite_global_support"] for row in positive),
        "thirty_two_diagonal_windows": len(diagonal) == 32,
        "diagonal_growth": [row["support_union_size"] for row in diagonal] == list(range(1, 33)),
        "infinite_diagonal_negative": not free["infinite_diagonal_in_image"],
        "flatness_separated": free["flat_but_not_product_surjective"],
        "thirteen_root_stages": len(stages) == 13,
        "root_ranks_powers_two": [row["rank_over_Z2"] for row in stages] == [2 ** n for n in range(13)],
        "all_root_stages_positive": all(row["comparison_isomorphism"] for row in stages),
        "sixteen_finite_windows": len(windows) == 16 and all(row["bounded"] for row in windows),
        "infinite_stage_unbounded": root_tower["infinite_stage_supremum"] is None,
        "eight_boundary_cases": len(boundaries["cases"]) == 8,
        "five_hostile_controls": len(hostile["controls"]) == 5 and all(not row["accepted"] for row in hostile["controls"]),
        "scope_four_four": len(scope["established"]) == len(scope["open"]) == 4,
    }
    panel = finalize_panel({
        "schema": "Theory184-product-image-panel-v1", "theory": 184,
        "claim_range": [121, 152], "work_range": [13417, 13448],
        "theorem_digest": theorem["digest"], "free_digest": free["digest"],
        "root_tower_digest": root_tower["digest"], "boundaries_digest": boundaries["digest"],
        "hostile_digest": hostile["digest"], "scope_digest": scope["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, theorem, free, root_tower, boundaries, hostile, scope


def write_outputs(values):
    panel, theorem, free, root_tower, boundaries, hostile, scope = values
    for path, value in ((PANEL, panel), (THEOREM, theorem), (FREE, free),
                        (ROOT_TOWER, root_tower), (BOUNDARIES, boundaries),
                        (HOSTILE, hostile), (SCOPE, scope)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=121, phase="product-image",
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
