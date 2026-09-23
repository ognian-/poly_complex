#!/usr/bin/env python3
"""Version-pinned Theory246 campaign synthesis."""
from __future__ import annotations

import argparse

from theory241_common import ROOT, file_digest, load, seal, write_json


def build(write: bool = False):
    char = load("theory246-fermat-characters.json")
    ivhs = load("theory246-hodge-ivhs.json")
    prime = load("theory246-prime-transfer.json")
    sketch = load("theory246-sketch-v3.json")
    policy = load("theory246-policy.json")
    if any(row["automatic_promotions"] != 0 for row in
           (char, ivhs, prime, sketch, policy)):
        raise AssertionError("automatic promotion in evidence")
    result = seal({
        "schema": "Theory246-campaign-synthesis-v1",
        "parent_digest": load("theory245-synthesis.json")["digest"],
        "baseline_commit": "f626c747acff6e17d3516eeb65805391a93c860f",
        "baseline_atlas_semantic_digest": "472661d3ba40a1ffa268266c1bffc40df2ac050deda2dde3bf9c18423612b3f7",
        "baseline_grammar_target_digest": "642e1da8f9e42c8d14a6749391582ca0923a648ce601c153f3a027e9f3c7dbe0",
        "source_pins": {
            "prime_handoff_sha256": "cc9f1f99c118434d915e6d6b4d9cac83e72d014d29182718aba40d018f721072",
            "Ran_primary": "https://www.numdam.org/item/CM_1980__42_1_121_0.pdf",
            "Villaflor_Loyola_v5": "https://arxiv.org/pdf/1812.03964v5",
            "prime_source_audit_sha256": file_digest("theory246-prime-source-audit.md"),
        },
        "headline_discoveries": [
            "On the fixed Fermat octic fourfold, 15 pair/surface joins span 5701 of 5881 primitive rational Hodge directions; the 180 residual directions are filled by 3+3 joins of divisors on products of Fermat curves, completing the known special-fibre Hodge span of 5882 including h^2.",
            "Both join geometries carry a same-X rational Chow/Betti-Tate/de Rham comparison; a selected plane has an explicit residue coordinate, while one labelled join difference has a nonzero nonsplit IVHS product and cannot persist as that flat Hodge class.",
            "For a height-guarded growing univariate polynomial family, an explicit weighted exceptional-mass hypothesis implies base-b normality under every adaptive degree selector, with addressed boundary loss controlled; the necessary growing-degree analytic estimate remains open.",
            "ConstructionSketch V3 recovers the special-X two-join/filtered plan and names the separate nonsplit and uniform-normality holes; the trajectory policy remains typed but untrained OOD for these actions, while Lean checks the finite boundary-crossing kernel.",
        ],
        "exact_invariants": {
            "Fermat_primitive_rational_Hodge_rank": char["primitive_rational_Hodge_rank"],
            "Fermat_total_rational_Hodge_rank": char["total_rational_Hodge_rank_with_hyperplane_square"],
            "all_pair_join_union_rank": char["all_15_pair_join_support_union"],
            "pair_join_residual_rank": char["all_15_pair_join_residual"],
            "three_plus_three_join_union_rank": char["three_plus_three_join_support_union"],
            "exceptional_each_in_two_splits": char["exceptional_split_incidence"]["2"],
            "nonsplit_IVHS_coefficient": ivhs["coefficient"],
            "prime_finite_boundary_controls": len(prime["boundary_cases"]),
        },
        "benchmark_results": {
            "classical_hodge": "completed scoped Fermat-X rational Hodge span and same-X comparison; standing unrestricted obligations remain open",
            "categorical_kahler": "four no-change sentinels",
            "discrete_lie": "four no-change sentinels",
            "condensed_perfectoid": "four no-change sentinels",
            "hard_discharges": 0,
            "scoped_completed_instances": 1,
        },
        "recurrent_lanes": {
            "blind_benchmark": "fresh packet frozen before conditioned/corpus work",
            "conditioned_benchmark": "four clients; one completed special-fibre instance, three no-change clients",
            "read_only_corpus": "ran on pinned mirrored primary sources; no corpus edits",
            "orthogonal_surprise": "3+3 join reopening and weighted-blowdown guard",
            "trajectory_policy": "six-action typed registry and four canonical families; no OOD learned evaluation or model update",
            "selective_formal": "Lean finite crossing-window/union bound checked; analytic and geometric claims remain outside kernel scope",
        },
        "nonclaims": [
            "not a proof of the classical Hodge conjecture on arbitrary smooth octics or all varieties",
            "not a nonsplit continuation of every Fermat algebraic class; one labelled class has an explicit first-order separator",
            "not explicit equations or a full period matrix for all 45 residual curve-product divisor orbits",
            "not an unconditional growing-degree polynomial normality theorem or a prime classifier",
            "not a Fox-H contour theorem or a growing-arity prime-tuple theorem",
            "search proposals and source proximity never promote claims",
            "no categorical Kahler, discrete Lie, or condensed-perfectoid benchmark change",
        ],
        "successor_frontier": [
            "Construct explicit divisor correspondences and period matrices for the 45 residual rational Galois orbits of the 3+3 Fermat-curve joins, then test relative Hilbert/Chow transport and new cycle replacements on selected nonsplit octics.",
            "Compute the full Hodge-locus tangent and higher response of the two-join generated lattice, not just one labelled class; distinguish surviving subspace, monodromy, and actual relative algebraic cycle effectivity.",
            "Prove or falsify a degree- and height-uniform exceptional-digit estimate for univariate prime values; track constants through mean-value, digit-window, and selector union arguments. Do not assume gamma<1/3.",
            "Extend the guarded normality transfer to rising-factorial and then variable-arity gap/Hankel clients only after the separate prime-tuple/multivariate inputs are available.",
            "Expand Sketch V3 with an exact checker for curve-product divisor/period representatives, frozen Theory246 action trajectories and leakage-safe equal-budget policy evaluation; retain the current prime and nonsplit holes.",
            "Apply the weighted Cartier-versus-base-change fibre hostile to an eligible semistable fold chart, preserving scheme structure and existing regular-model guards.",
        ],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory246-synthesis.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"headline_count": len(row["headline_discoveries"]),
           "hard_discharges": row["benchmark_results"]["hard_discharges"],
           "digest": row["digest"]})
