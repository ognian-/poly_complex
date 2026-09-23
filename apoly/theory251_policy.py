#!/usr/bin/env python3
"""Canonical no-training trajectory export for two receiver-local families."""
from __future__ import annotations

import hashlib
import json

from mechanism_discovery import canonical, digest
from theory241_common import ROOT, file_digest, load, seal, write_json


def trajectories():
    atlas = load("atlas-deltas/theory250/atlas/manifest.json")["target_semantic_digest"]
    grammar = load("atlas-deltas/theory250/grammar-manifest.json")["target_digest"]
    frozen = load("theory251-freeze.json")
    weighted = load("theory251-weighted-calibration.json")
    lie = load("theory251-w33-kernel-slice.json")
    common = {"schema": "AtlasTrajectory-v1", "campaign": "Theory251",
              "frozen_commit": "3d89a04c5", "atlas_digest": atlas,
              "grammar_digest": grammar,
              "benchmark_digest": "08381dfdce6ef1de950b930465e9e7ef28d519433d19176c5fe04d712ec7cc64",
              "environment_digest": digest({"runtime": file_digest("apoly/mechanism_runtime.py"),
                                            "contracts": file_digest("theory251-techniques.json")}),
              "model_used": False, "automatic_promotions": 0}
    first = {**common, "trajectory_id": "t251-weighted-fold-family",
             "origin_class": "source-conditioned manual exact; calibration, not holdout",
             "family": "weighted-fibre-versus-exceptional-fold",
             "source_interface": "graded (2,3) weighted blowup over Q with named centre fibre",
             "target_interface": "faithful fold residual retaining nilpotent fibre comparison",
             "visible_slice": "theory251-source-mechanisms.json:weighted-23-fibre-example",
             "construction_ast": ["CompareIdeals(I=(s^2u,s^3v),J=(s))",
                                  "Localize(D(u),D(v))", "Test(K^2!=0,K^3=0)"],
             "dependency_order": [[0, 1], [1, 2]],
             "state_hashes": [weighted["positive"]["state_digest"]],
             "guards": ["graded-fibre-presentation", "named-base-map", "stack/coarse distinction"],
             "residual_ast": "K=J/I, K^2 nonzero, K^3 zero",
             "checker": "apoly/theory251_weighted_fold.py",
             "hostile": "ordinary (1,1) weights: I=(su,sv)=J on U; stale certificate rejected",
             "terminal": "scoped-separator", "authority_before": "source-example",
             "authority_after": "receiver-local exact Q reconstruction",
             "provenance": ["theory251-weighted-fold.md", "theory251-weighted-calibration.json"],
             "blinded": False, "manual_decision": True}
    second = {**common, "trajectory_id": "t251-w33-kernel-overlap-family",
              "origin_class": "answer-blind question followed by independent manual exact probe",
              "family": "finite-building-kernel-overlap",
              "source_interface": "pointwise C2^2 kernel of W(3,3) apartment normalizer",
              "target_interface": "k-action on the first k-stable adjacent-apartment union H1 image",
              "visible_slice": "theory251-frozen-questions.json:LIE-W33-KERNEL-OVERLAP",
              "construction_ast": ["Choose(k,A,A')", "Union(A,A',kA')",
                                   "BuildOrientedGraphChains", "ComputeH1AndKMinusIdentity"],
              "dependency_order": [[0, 1], [1, 2], [2, 3]],
              "state_hashes": [digest(lie["exact"]["k_matrix"]), digest(lie["exact"]["slice"])],
              "guards": ["integral incidence orientation", "k^2=1",
                         "k-stable slice", "full normalizer retained as provenance"],
              "residual_ast": "one nontrivial anti-invariant H1 direction on X",
              "checker": "apoly/theory251_w33_kernel_slice.py",
              "hostile": "A alone has trivial pointwise-kernel action; D8 quotient erases k",
              "terminal": "validated-bounded-finite", "authority_before": "open finite overlap question",
              "authority_after": "receiver-local finite exact, not global rigidity",
              "provenance": ["theory251-w33-kernel-overlap.md", "theory251-w33-kernel-slice.json"],
              "blinded": True, "manual_decision": True,
              "search_attribution": "none; generic cospan did not supply the construction"}
    return [first, second]


def build(write=False):
    rows = trajectories()
    raw = "".join(canonical(row) + "\n" for row in rows).encode("ascii")
    receipt = seal({"schema": "Theory251-trajectory-policy-no-update-v1",
                    "trajectory_path": "theory251-trajectories.jsonl",
                    "trajectory_sha256": hashlib.sha256(raw).hexdigest(),
                    "raw_records": 2, "canonical_records": 2,
                    "independent_mathematical_families": 2,
                    "weighted_hostile_grouped_with_positive": True,
                    "policy_model_update": False, "weights_written": False,
                    "training_readiness": "closed: two independent families are not a viable supervised or return-conditioned dataset",
                    "temporal_holdout": "not run; no learned model",
                    "whole_lineage_holdout": "not run; no learned model",
                    "hostile_abstention": "symbolic scoped certificate rejects stale ordinary-weight transfer; no learned-policy measurement",
                    "equal_checker_budget_gain": "unmeasured; no learned proposal compared",
                    "authority": "canonical manual trajectories and no-update model card",
                    "automatic_promotions": 0})
    if write:
        (ROOT / "theory251-trajectories.jsonl").write_bytes(raw)
        write_json(ROOT / "theory251-policy.json", receipt)
    return receipt


if __name__ == "__main__":
    print(build(True)["digest"])
