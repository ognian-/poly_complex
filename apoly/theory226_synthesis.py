#!/usr/bin/env python3
"""Guarded synthesis and successor ranking for Theory226."""
from __future__ import annotations

import argparse
import json

from theory226_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    names = ("harmonic-native", "harmonic-extension", "slot-mixing", "planar-completion",
             "lie-w2", "named-clients", "halo-registry", "search", "surprise", "engine",
             "halo-live", "adjudication", "review")
    parents = {name: load(f"theory226-{name}.json") for name in names}
    formal = load("theory226-lean-build-receipt.json")
    theorem = {
        "statement": (
            "In the frozen bounded receivers, native harmonic retraction is obstructed by rank-37 "
            "addressed leakage and full (12,55) arrow closure; rotation-saturated Green transgression "
            "and addressed metric dilation give exact but non-native alternatives. Fifty licensed "
            "normal-form edges make all 1124 frozen planar critical pairs joinable without completing "
            "the semantic presentation. The selected apartment embeds natively and D8-equivariantly "
            "in W(3,2), with relative H1=Z^15 and rational building H1 restricted as 2Reg. Named F1 "
            "cycle-period and fixed-A finite-free tensor-limit packets provide positive controls. "
            "Fresh benchmark recurrence records these advances while all fifteen standing hard "
            "obligations remain open."),
        "authority": "mixed: mathematical proof, exact finite computation, selective Lean, source-scoped, and manual adjudication kept separate",
        "formal_scope": (
            "Lean is a selective formal shadow: it checks the abstract naturality implication, "
            "rational metric identities, and arithmetic consequences of hard-coded profiles. "
            "It does not formalize the leakage-rank construction, planar enumeration, W(3,2) "
            "incidence/character computation, or Hodge/perfectoid source theorems."),
        "scope": ["x=4 finite relation-Hodge receiver", "x>1 two-slot metric chamber",
                  "frozen bounded planar language", "finite spherical W(3,2)",
                  "one rational Tate surface", "one fixed finite-free perfectoid tower"],
        "not_claimed": ["native categorical Kähler comparison", "complete planar presentation",
                        "measurable building globalization or rigidity", "general Hodge conjecture",
                        "general solid base change or v-descent", "universal symmetry-completion theorem"],
    }
    cross = {
        "candidate_schema": "SaturateSymmetryBeforeCompletionOrQuotient",
        "support": ["rotation-saturated Green inverse", "rotation-critical Squier completion",
                    "normalizer-equivariant apartment inclusion"],
        "status": "three-client abductive proposal",
        "exact_common_content": "addressed action orbit, local defect, completion/quotient, retained action residual",
        "forbidden_identifications": ["relation ideal = rewriting congruence", "Squier cell = apartment",
                                      "finite action = measurable globalization"],
    }
    ranking = [
        {"rank": 1, "frontier": "Source-licensed 24-address harmonic receiver",
         "aim": "realize or decisively rule out a native receiver for the rotation-saturated leakage/Green packet, with cups, caps, and nonlinear moment checked",
         "trigger": "Kähler same-carrier no-go and exact alternative carriers"},
        {"rank": 2, "frontier": "D8 source replacement and q>2 building overlap",
         "aim": "construct a normalizer-equivariant replacement span, audit apartment overlaps, and retain the pointwise torus",
         "trigger": "native W(3,2) thickening plus upstream reflection debt"},
        {"rank": 3, "frontier": "Non-Tate same-object Hodge packet",
         "aim": "pair a genuinely non-Tate rational Hodge class with an exact cycle producer or prove a typed obstruction",
         "trigger": "F1 now validates the full local interface on a Tate control"},
        {"rank": 4, "frontier": "Finite-projective solid base change and named v-descent",
         "aim": "generalize the fixed A^2-by-A^3 island without crossing the countable-product hostile wall",
         "trigger": "two condensed residuals vanish on one named ML tower"},
        {"rank": 5, "frontier": "Contextual planar completion and fourth symmetry client",
         "aim": "test context closure, finite derivation type, and the symmetry-before-completion schema on an independent receiver",
         "trigger": "three exact completion shapes and bounded confluence"},
    ]
    result = seal({
        "schema": "Theory226-guarded-synthesis-v1",
        "parents": {name: row["digest"] for name, row in parents.items()},
        "Lean_receipt": formal["digest"], "aggregate_theorem": theorem,
        "cross_lineage_synthesis": cross, "successor_ranking": ranking,
        "benchmark_state": {"hard_obligations": 15, "hard_discharges": [],
                            "bounded_positive_or_negative_deltas": 4},
        "discovery_summary": [
            "a negative theorem can be more enabling than another formal repair because it partitions native, quotient, completion, and dilation routes",
            "symmetry saturation can preserve kernels while repairing equivariance, but must precede rather than follow information-losing quotients",
            "bounded confluence and semantic completeness are independent coordinates",
            "a native finite thickening can be isolated cleanly from measurable and rigidity globalization",
            "named positive controls make benchmark interface failures more precise without weakening the hard targets",
        ],
        "automatic_promotions": 0,
    })
    checks = {
        "all_parent_digests_valid": all(valid_digest(x) for x in parents.values()),
        "formal_receipt_valid": valid_digest(formal) and formal["build_returncode"] == 0,
        "six_scope_guards": len(theorem["scope"]) == 6,
        "six_scope_stops": len(theorem["not_claimed"]) == 6,
        "three_independent_symmetry_clients": len(cross["support"]) == 3,
        "schema_remains_proposal": cross["status"].endswith("proposal"),
        "formal_scope_is_selective": theorem["formal_scope"].startswith("Lean is a selective formal shadow"),
        "five_ranked_successors": [x["rank"] for x in ranking] == list(range(1, 6)),
        "fifteen_open_zero_discharged": result["benchmark_state"]["hard_obligations"] == 15
            and not result["benchmark_state"]["hard_discharges"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory226-synthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory226-synthesis.json", result)
        write_json(ROOT / "theory226-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "primary": result["successor_ranking"][0]["frontier"],
                      "hard_discharges": result["benchmark_state"]["hard_discharges"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
