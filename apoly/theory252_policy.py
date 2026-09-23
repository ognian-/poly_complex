#!/usr/bin/env python3
"""Canonical Theory 252 trajectory export; no trained-policy update."""
from __future__ import annotations

import hashlib

from mechanism_discovery import canonical, digest
from theory241_common import ROOT, file_digest, load, seal, write_json


def build(write=False):
    frozen = load("theory252-search-freeze.json")
    common = {"schema": "AtlasTrajectory-v1", "campaign": "Theory252",
              "frozen_commit": frozen["baseline_commit"],
              "atlas_digest": frozen["atlas_target_digest"],
              "grammar_digest": frozen["grammar_target_digest"],
              "benchmark_digest": load("benchmark-clients/manifest-v29.json")["digest"],
              "model_used": False, "automatic_promotions": 0}
    rows = [
        {**common, "trajectory_id": "t252-w33-normalizer-family",
         "family": "finite-normalizer-equivariant-chain-inclusion",
         "origin_class": "manual exact construction, not search-originated",
         "construction_ast": ["EnumerateNormalizer", "CloseAdjacentApartmentOrbit",
                              "OrientIncidenceChains", "VerifyAllActionsAndInclusion"],
         "guards": ["full Sp4(3) apartment stabilizer", "integral incidence",
                    "no global rigidity transfer"],
         "residual_ast": "no old-source N action or measurable/global realization",
         "terminal": "validated-bounded-finite", "checker": "apoly/test_theory252_w33_normalizer.py",
         "hostile": "D8 action shadow erases nontrivial pointwise-kernel action",
         "provenance": ["theory252-w33-normalizer.json", "theory252-w33-normalizer.md"],
         "manual_decision": True},
        {**common, "trajectory_id": "t252-filtered-hensel-family",
         "family": "finite-quotient-filtered-hensel",
         "origin_class": "manual-algebraic construction plus exact and conditional Lean checks",
         "construction_ast": ["PresentQJet", "SolveFrozenDerivative",
                              "VerifyDividedDifferenceGain", "IterateToTarget", "CheckResidual"],
         "guards": ["rational coefficients", "simple rational constant root",
                    "finite target A", "Lean only conditional gain"],
         "residual_ast": "convolution/divided difference not formalized; no general completion",
         "terminal": "validated-finite-receiver", "checker": "apoly/theory252_filtered_hensel.py",
         "hostile": "multiple root and near-unit raw squaring; grouped with this family",
         "provenance": ["theory252-filtered-hensel.md", "env-lean/EnvLean/FilteredSPC252.lean"],
         "manual_decision": True},
        {**common, "trajectory_id": "t252-metric-descent-family",
         "family": "native-graph-metric-descent-obstruction",
         "origin_class": "answer-blind question, authored abductive test, exact local probe",
         "construction_ast": ["FreezeThreeCharts", "RetrieveAndAbduce",
                              "CheckUnionMetric", "RecordShortcutResidual", "FeedbackGuard"],
         "guards": ["finite simple unit-edge graphs", "fixed vertex pushout",
                    "edge retention", "pairwise isometry and literal cocycle"],
         "residual_ast": "one chart distance shortened by one through a cross-chart path",
         "terminal": "validated-scoped-counterexample", "checker": "apoly/theory252_metric_descent.py",
         "hostile": "generic graph/metric guard retrieval is irrelevant to native isometric gluing",
         "provenance": ["theory252-search-freeze.json", "theory252-search-first.json",
                        "theory252-metric-descent.json", "theory252-search-feedback.json"],
         "manual_decision": True, "search_attribution": "no unassisted first-origin claim"},
    ]
    raw = "".join(canonical(row) + "\n" for row in rows).encode("ascii")
    receipt = seal({"schema": "Theory252-trajectory-policy-no-update-v1",
                    "trajectory_path": "theory252-trajectories.jsonl",
                    "trajectory_sha256": hashlib.sha256(raw).hexdigest(),
                    "raw_records": 3, "canonical_records": 3,
                    "independent_mathematical_families": 3,
                    "effective_sample_size": 3,
                    "hostile_controls_grouped_with_positive_families": True,
                    "policy_model_update": False, "weights_written": False,
                    "training_readiness": "closed: three campaign-local families and no whole-lineage holdout",
                    "temporal_holdout": "not run; no learned model",
                    "whole_lineage_holdout": "not run; no learned model",
                    "hostile_abstention": "symbolic guards reject broad transfers; no learned-policy measurement",
                    "useful_partial_constructions": 2,
                    "leakage_audit": "Q1/Q2 answers sealed as calibration; Q3 source pool froze before probe",
                    "equal_checker_budget_gain": "unmeasured; no learned versus symbolic comparison",
                    "environment_digest": digest({"script": file_digest("apoly/theory252_policy.py"),
                                                  "search": file_digest("apoly/theory252_metric_search.py")}),
                    "authority": "canonical manual trajectories and no-update model card",
                    "automatic_promotions": 0})
    if write:
        (ROOT / "theory252-trajectories.jsonl").write_bytes(raw)
        write_json(ROOT / "theory252-policy.json", receipt)
    return receipt


if __name__ == "__main__":
    print(build(True)["digest"])
