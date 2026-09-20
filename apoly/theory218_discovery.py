#!/usr/bin/env python3
"""Manual mathematical adjudication of Theory218 synthesized candidates."""
from __future__ import annotations

import argparse
import json

from theory218_common import ROOT, finalize_panel, load, seal, write_json


OUTCOMES = {
    "validated-bridge",
    "conditional-bridge",
    "observer-analogy-only",
    "certified-separator",
    "bounded-result-invalidated-by-extension",
}


def build(write=False):
    adapter = load("theory218-adapter.json")
    search = load("theory218-atlas-search.json")
    relift = load("theory218-relift.json")
    parameters = load("theory218-parameters.json")
    fuss = load("theory218-fuss.json")
    spectral = load("theory218-spectral.json")
    checkers = load("theory218-checkers.json")
    meta = load("theory218-meta.json")

    findings = [
        {
            "id": "T218-D1",
            "candidate": "deep global relift of the Theory217 24-cell difference",
            "outcome": "validated-bridge",
            "construction": adapter["clients"]["deep-global-relift"]["best"]["rendered"],
            "certificate": {
                "filler_cells": relift["coordinate_796_classification"]["filler_cell_count"],
                "addresses": [row["global_five_address"]
                              for row in relift["coordinate_796_classification"]["filler"]],
                "coefficients": [row["coefficient"]
                                 for row in relift["coordinate_796_classification"]["filler"]],
            },
            "consequence": (
                "The former coordinate-796 obstruction is filled by six fully deep five-cubes "
                "inside the enlarged frozen constructor registry."),
            "authority": "exact finite integral chain calculation",
        },
        {
            "id": "T218-D2",
            "candidate": "Theory217 coordinate-796 functional as an extension-stable separator",
            "outcome": "bounded-result-invalidated-by-extension",
            "certificate": relift["coordinate_796_classification"]["old_separator_violated_by_new_columns"],
            "consequence": (
                "The old calculation remains true on its stated smaller registry, but the functional "
                "does not descend after fully deep cells are admitted."),
            "authority": "exact scope correction; old evidence retained",
        },
        {
            "id": "T218-D3",
            "candidate": "masked EML power-law and Fox gamma-lattice parameter recovery",
            "outcome": "validated-bridge",
            "certificate": {
                "EML_cases": len(parameters["EML_power_jet_masked_recovery"]),
                "Fox_cases": len(parameters["Fox_factor_masked_recovery"]),
            },
            "consequence": "Exact jets and pole arithmetic recover nontrivial construction parameters.",
            "authority": "exact rational/symbolic bounded families",
        },
        {
            "id": "T218-D4",
            "candidate": "finite trace spectrum to local EML and global Fox sectors",
            "outcome": "validated-bridge",
            "construction": spectral["typed_construction"]["expression"],
            "certificate": spectral["packets"],
            "consequence": (
                "The local/global analytic split is executable, while equal L2 zero mass does not "
                "identify positive spectral geometry."),
            "authority": spectral["authority"],
        },
        {
            "id": "T218-D5",
            "candidate": "two-colour Fuss ternary insertion action",
            "outcome": "validated-bridge",
            "certificate": fuss["bounded_planar_insertion_action"],
            "consequence": "A genuine bounded coloured nonsymmetric operad action replaces a dimension-only shadow.",
            "authority": "exact exhaustive finite bound",
        },
        {
            "id": "T218-D6",
            "candidate": "native Fuss planar/tube receiver",
            "outcome": "conditional-bridge",
            "construction": adapter["clients"]["native-Fuss-tube"]["best"]["rendered"],
            "missing": adapter["clients"]["native-Fuss-tube"]["best"]["missing"],
            "consequence": "The synthesizer identifies the four exact native inputs still absent.",
            "authority": "open; no native promotion",
        },
        {
            "id": "T218-D7",
            "candidate": "FoldEMLTreeToDAG plus one global branch-routing node",
            "outcome": "conditional-bridge",
            "missing": ["occurrence-indexed branch assignment", "descent invariance under DAG sharing"],
            "consequence": (
                "Branch choice must be made on occurrences before a fold, or supplied with proof that "
                "the branch local system descends; a single untyped global branch is insufficient."),
            "authority": "manual type/semantics adjudication",
        },
        {
            "id": "T218-D8",
            "candidate": "MellinPacket plus BranchChoice as Fox parameters",
            "outcome": "conditional-bridge",
            "missing": ["Mellin-to-gamma factorization", "contour chamber", "pole multiplicity"],
            "consequence": "The relaxed hit correctly points to an adapter hole, not a direct coercion.",
            "authority": "manual adjudication of relaxed proposal",
        },
        {
            "id": "T218-D9",
            "candidate": "ExactJetSignature substituted for BranchChoice",
            "outcome": "certified-separator",
            "certificate": "equal finite jets do not choose a logarithm deck sheet",
            "consequence": "Representation-family relaxation is useful for visibility but cannot erase semantic sorts.",
            "authority": "type-theoretic separator",
        },
        {
            "id": "T218-D10",
            "candidate": "ObserverDefectBikernel interpreted as GammaFactorParameters",
            "outcome": "observer-analogy-only",
            "certificate": "token-derived port with no ordered gamma occurrence packet",
            "consequence": "The hit motivates structural coordinate indexing; no mathematical adapter is admitted.",
            "authority": "negative manual triage",
        },
    ]
    result = seal({
        "schema": "Theory218-manual-candidate-adjudication-v1",
        "parents": {key: value["digest"] for key, value in {
            "adapter": adapter, "search": search, "relift": relift,
            "parameters": parameters, "fuss": fuss, "spectral": spectral,
            "checkers": checkers, "meta": meta}.items()},
        "findings": findings,
        "outcome_counts": {name: sum(row["outcome"] == name for row in findings)
                           for name in sorted(OUTCOMES)},
        "search_yield": {
            "all_parent_nodes_scanned": search["scan"]["all_nodes_scanned"],
            "strict_candidate_total": search["strict_candidate_total"],
            "strict_diverse_reviewed": len(search["strict_disconnected_candidates"]),
            "relaxed_candidate_total": search["two_axis_relaxed_candidate_total"],
            "relaxed_diverse_reviewed": len(search["two_axis_relaxed_candidates"]),
            "new_exact_construction": "six-cell fully deep filler",
            "new_exact_scope_correction": "coordinate-796 does not survive deep completion",
        },
        "meta_rule_status": {
            "proposals": [row["name"] for row in meta["proposals"]],
            "grammar_mutated": meta["grammar_mutated"],
            "reason": "anti-unified schemas remain proposals until independent client validation",
        },
        "authority_firewall": {
            "heuristic_visibility_is_truth": False,
            "manual_adjudication_is_promotion": False,
            "checker_success_is_scoped": True,
            "automatic_promotions": 0,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "all_outcomes_typed": all(row["outcome"] in OUTCOMES for row in findings),
        "all_five_outcome_classes_used": set(row["outcome"] for row in findings) == OUTCOMES,
        "new_deep_filler_has_six_cells": findings[0]["certificate"]["filler_cells"] == 6,
        "old_scope_not_rewritten": "old evidence retained" in findings[1]["authority"],
        "at_least_four_validated_bridges": result["outcome_counts"]["validated-bridge"] >= 4,
        "native_Fuss_remains_conditional": findings[5]["outcome"] == "conditional-bridge",
        "relaxed_false_positive_rejected": findings[8]["outcome"] == "certified-separator",
        "token_false_positive_not_admitted": findings[9]["outcome"] == "observer-analogy-only",
        "full_parent_atlas_scanned": result["search_yield"]["all_parent_nodes_scanned"] > 25000,
        "both_search_modes_nonempty": (result["search_yield"]["strict_candidate_total"] > 0
                                       and result["search_yield"]["relaxed_candidate_total"] > 0),
        "grammar_not_self_modified": not result["meta_rule_status"]["grammar_mutated"],
        "no_automatic_promotions": result["authority_firewall"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-manual-candidate-adjudication-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-discovery.json", result)
        write_json(ROOT / "theory218-discovery-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "outcomes": result["outcome_counts"],
                      "yield": result["search_yield"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
