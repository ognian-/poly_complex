#!/usr/bin/env python3
"""Pinned governance for the Theory 241 Hodge follow-up."""
from __future__ import annotations

import argparse
import json

from theory241_common import FIRST_WORK, LAST_WORK, ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    parent = load("theory240-synthesis.json")
    result = seal({
        "schema": "Theory241-campaign-governance-v1",
        "baseline": {
            "commit": "104aee0b8",
            "parent_theory": 240,
            "parent_synthesis_digest": parent["digest"],
            "parent_grammar_manifest": "atlas-deltas/theory240/grammar-manifest.json",
            "parent_grammar_sha256": file_digest("atlas-deltas/theory240/grammar-manifest.json"),
            "parent_atlas_manifest": "atlas-deltas/theory240/atlas/manifest.json",
            "parent_atlas_sha256": file_digest("atlas-deltas/theory240/atlas/manifest.json"),
            "parent_benchmark_manifest": "benchmark-clients/manifest-v18.json",
            "parent_benchmark_sha256": file_digest("benchmark-clients/manifest-v18.json"),
        },
        "objective": "convert the selected rank-49 collision packet into explicit higher, correspondence, categorical, filtered, and Hodge-locus constructions while probing the arbitrary-class frontier",
        "work_range": [FIRST_WORK, LAST_WORK],
        "governing_rule": "freeze evidence, not ontology",
        "execution_order": [
            "fresh blind Hodge attacker, four-client sentinel, and skeptic",
            "manual exact lattice, higher-cycle, incidence, categorical, and IVHS work",
            "read-only primary-source and broad-corpus intake after the blind packet is frozen",
            "guarded recursive/meta search and complete manual adjudication",
            "trajectory policy, independent reconstruction, hostile review, selective Lean, and append-only publication",
        ],
        "success_ladder": [
            "construct or sharply obstruct one explicit selected higher-Chow cycle",
            "construct a degree-correct nonsplit Hodge-locus return or prove the target quantifier wrong",
            "close the selected filtered/integral comparison as far as the Gram permits",
            "compute selected categorical projection data and preserve every source/action guard",
            "identify one finite experiment that distinguishes replacement cycles from infinitesimal coincidence",
            "produce an arbitrary-Hodge-class mechanism only if the construction actually consumes (X,alpha)",
        ],
        "hostile_controls": [
            "matching ranks or Gram matrices without the generatorwise map",
            "a projector mistaken for a cycle generator",
            "a selected packet promoted to the arbitrary-class quantifier",
            "a boundary-branch normal function called a clean limit",
            "first-order Hodge tangency mistaken for an integrable cycle family",
            "two equivariant actions collapsed before reading the source theorem",
        ],
        "explicit_nonclaims": [
            "the classical Hodge conjecture for octic fourfolds or all smooth projective varieties",
            "a full-moduli nonzero primitive algebraic local system",
            "integral ambient primitivity of the rank-49 lattice",
            "a relative sheaf-side Orlov projector across the singular central fibre",
            "truth authority for search, literature proximity, or model ranking",
        ],
        "recurrent_lanes": {"blind_halo": True, "corpus_observatory": True, "trajectory_policy": True,
                            "guarded_search": True, "manual_adjudication": True, "selective_Lean": True},
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "parent_valid": valid_digest(parent),
        "work_range_768": LAST_WORK - FIRST_WORK + 1 == 768,
        "six_success_rungs": len(result["success_ladder"]) == 6,
        "six_hostiles": len(result["hostile_controls"]) == 6,
        "five_nonclaims": len(result["explicit_nonclaims"]) == 5,
        "all_recurrent_lanes": all(result["recurrent_lanes"].values()),
        "zero_replays": result["historical_work_replays"] == 0,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-governance-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-governance.json", result)
        write_json(ROOT / "theory241-governance-computation-panel.json", panel)
        (ROOT / "theory241-plan.md").write_text(
            "# Theory 241 plan: Hodge-locus return and second-response fork\n\n"
            "This follow-up begins from Theory240's native rank-49 semistable packet. It attacks the "
            "higher-cycle, locuswise proper-return, selected categorical, integral/filtered, and "
            "infinitesimal Hodge-locus interfaces together. Fresh blind roles precede literature; "
            "search remains propositional; manual receiver-local mathematics decides every claim. "
            "The campaign is open to a global route but will not substitute a selected packet for the "
            "arbitrary input `(X,alpha)`.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "work_range": result["work_range"],
                      "objective": result["objective"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
