"""Pinned recurrent halo/policy lanes and four useful selective Lean kernels.

Exports post-outcome family summaries, NOT independent training examples or
reconstructed historical search episodes. No learned model is trained and no
source/geometry theorem is silently promoted to kernel-checked authority.
"""
import argparse
import json
import subprocess
from copy import deepcopy

from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT, file_sha, install, json_data


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return {"path": path, "sha256": file_sha(ROOT / path)}


def formal():
    output = "theory303-formal.json"
    source = "env-lean/EnvLean/Theory303Core.lean"
    if (ROOT / output).exists():
        assert read(output)["source"] == pin(source), "formal receipt source drift"
        return
    command = [str(ROOT / "lean-env.sh"), "lake", "env", "lean",
               "EnvLean/Theory303Core.lean"]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert "sorryAx" not in result.stdout + result.stderr
    install(output, json_data({
        "schema": "Theory303Formal-v1", "source": pin(source),
        "compile": {"command": command, "exit_code": result.returncode,
                    "stdout": result.stdout, "stderr": result.stderr},
        "theorems": ["idempotent_nilpotent_zero", "split_matrix_projector",
                     "curvature_defect_coefficient", "equal_stiffness_stationary_numerator"],
        "formal_scope": ["idempotent plus nilpotent implies zero",
                         "split rectangular matrix pair yields an idempotent",
                         "guarded scalar curvature/average coefficient identity",
                         "exact pole-gap derivative numerator identity"],
        "not_formalized": ["Kimura nilpotence or Fermat finite-dimensional motive",
                           "cycle production, intersection normalization or Chow identification",
                           "orthogonal Grassmannian Hilbert compactification or Chow equivalence",
                           "native noncommutative coefficient relations and localization theorem",
                           "analytic spectral inverse or global experimental optimality"],
        "automatic_promotions": 0,
    }))


def build():
    required = ["theory303-publication-spec.json", "theory303-conditioned-halo.md",
                "theory303-policy.md", "theory303-ac.md", "theory303-corpus.json",
                "theory303-native-probes.json", "theory303-source-probes.json",
                "theory303-sketch.json", "theory303-review-native.md",
                "theory303-review-hodge-metric.md"]
    missing = [path for path in required if not (ROOT / path).exists()]
    if missing:
        raise ValueError("auxiliary freeze awaits final dependencies: " + ", ".join(missing))
    old = read("theory302-conditioned-halo.json")
    parent = read("halo-deltas/theory302/manifest.json")
    changes = {
        "classical-hodge": (
            "Native compact CI Hilbert components, calibrated rational cycle coordinates and "
            "source-authorized Tate splitting of the specified Fermat Hodge-orbit motive; "
            "general projective Hodge obligation unchanged.",
            ["theory303-hodge.md", "theory303-geometry.md", "theory303-corpus.json"],
            "scoped advance"),
        "condensed-perfectoid": (
            "Native coefficient averaging exposes a uniform obstruction in the prescribed "
            "second-order prefix module; completed F words persist, while unrestricted "
            "coefficient sections and solid realization remain unpaid.",
            ["theory303-native.md", "theory303-review-native.md"], "residual sharpened"),
        "discrete-lie": (
            "Uniform negative-frequency weak-data separator and equal-stiffness probe design; "
            "no new native action, building or ambient-extension mechanism.",
            ["theory303-metric.md", "theory303-review-hodge-metric.md"], "no broad change"),
        "categorical-kahler": (
            "No new nonlinear moment or categorical reconstruction mechanism; "
            "prior gauge-stratum obligations retained.",
            ["theory303-conditioned-halo.md"], "no broad change"),
    }
    clients = deepcopy(old["clients"])
    for row in clients:
        spec = read("benchmark-clients/" + row["client_id"] + "-v31.json")
        assert row["obligations"] == spec["hard_obligations"]
        delta, paths, classification = changes[row["client_id"]]
        row.update(
            delta=delta, residual_before=deepcopy(spec["normalized_residuals"]),
            residual_after=delta,
            receiver_residual_after="Scoped native theorem or obstruction; all15 broad gates remain open.",
            standing_residual_ASTs=deepcopy(spec["normalized_residuals"]),
            standing_residual_after=deepcopy(spec["normalized_residuals"]),
            frontier_evidence=[pin(path) for path in paths], route_change_scope="named receiver only",
            route_change_class=classification,
            conditioned_deep_attack=row["client_id"] in ("classical-hodge", "condensed-perfectoid"),
            standing_obligation_ASTs_unchanged=True, hard_gate_status="unchanged-open",
            authority="main-reviewed written proof and exact companions; specified external "
                      "motive theorems remain source-authorized, not kernel checked")
    install("theory303-conditioned-halo.json", json_data({
        "schema": "Theory303ConditionedHalo-v1", "parent": pin("theory302-conditioned-halo.json"),
        "baseline": pin("theory303-baseline.json"), "source": pin("theory303-conditioned-halo.md"),
        "prefrontier": pin("theory303-halo-blind.json"), "clients": clients,
        "fresh_blind_claim": True, "corpus": pin("theory303-corpus.json"),
        "all_fifteen_hard_gates_remain_open": True, "hard_obligations_discharged": 0,
        "inherited_scoped_exchange_discharge": old["inherited_scoped_exchange_discharge"],
        "new_scoped_discharge": "compact native cycle components and Fermat Tate orbit summand; "
                                "restricted coefficient-curvature obstruction; exact probe design",
        "automatic_promotions": 0,
    }))
    cards = deepcopy(parent["conditioned_obligation_cards"])
    assert len(cards) == 15 and all(card["status"] == "open" for card in cards)
    install("halo-deltas/theory303/manifest.json", json_data({
        "schema": "Theory303HaloManifest-v1",
        "parent_manifest": pin("halo-deltas/theory302/manifest.json"),
        "conditioned_receipt": pin("theory303-conditioned-halo.json"),
        "packets": [pin("theory303-halo-blind.json"), pin("theory303-corpus.json")],
        "conditioned_obligation_cards": cards, "parent_obligation_count": 15,
        "target_obligation_count": 15, "delta_obligation_count": 0,
        "standing_residual_ASTs_unchanged": True, "all_cards_open": True,
        "parent_obligation_digest": digest_value(cards), "target_obligation_digest": digest_value(cards),
        "automatic_promotions": 0,
    }))

    spec = read("theory303-publication-spec.json")
    trajectories = []
    families = {"Hodge": ["theory303-hodge.md", "theory303-geometry.md"],
                "metric": ["theory303-metric.md"], "native": ["theory303-native.md"]}
    for family, paths in families.items():
        actions = [title for title, path in spec["works"] if path in paths]
        assert actions, "each origin family must have actual publication works"
        trajectories.append({
            "family": family, "origin_family": family, "proofs": [pin(path) for path in paths],
            "steps": [{"action": action, "completed_prefix": actions[:i + 1],
                       "checker_calls": None} for i, action in enumerate(actions)],
            "curated_after_outcomes": True, "historical_execution_log": False,
            "canonical_training_export_complete": False, "automatic_promotions": 0,
        })
    install("theory303-policy.json", json_data({
        "schema": "Theory303Policy-v1", "source": pin("theory303-policy.md"),
        "baseline": pin("theory303-baseline.json"), "trajectories": trajectories,
        "family_records": 3, "origin_family_count": 3,
        "effective_independent_sample_size": None, "companions_not_independent": True,
        "geometry_and_Gram_same_origin_family": True, "training_enabled": False,
        "weights_written": False, "readiness": "closed", "temporal_holdout": False,
        "whole_lineage_holdout": False, "learned_hostile_abstention": None,
        "equal_checker_learned_gain": None, "return_conditioning_enabled": False,
        "reinforcement_learning_enabled": False,
        "leakage_audit": "Post-outcome curated summaries are not historical or blind episodes. "
                         "Keep the whole Hodge family together; no training-ready export is claimed.",
        "actual_supplied_probe_events": len(read("theory303-native-probes.json")["events"]),
        "source_question_count": len(read("theory303-source-probes.json")["queries"]),
        "proof_shape_sketches": len(read("theory303-sketch.json")["results"]),
        "native_source_bindings": 0,
        "native_probes": pin("theory303-native-probes.json"),
        "source_probes": pin("theory303-source-probes.json"),
        "sketch": pin("theory303-sketch.json"), "automatic_promotions": 0,
    }))
    install("theory303-ac.json", json_data({
        "schema": "Theory303AC-v1", "source": pin("theory303-ac.md"),
        "prior": pin("theory302-ac.json"), "new_native_mechanism": False,
        "new_panel_run": False, "reason": "no expansion into permitted Andrews-Curtis moves",
        "reopen": "native legal-move mechanism", "automatic_promotions": 0,
    }))
    formal()
    print("PASS recurring lanes and four Lean kernels")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--formal-only", action="store_true")
    args = parser.parse_args()
    formal() if args.formal_only else build()
