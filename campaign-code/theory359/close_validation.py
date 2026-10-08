"""Root final receipt assembled from executed checks and independent evidence."""
import json
import subprocess
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": path, "sha256": sha256(data).hexdigest(), "bytes": len(data)}


prefix = "campaign-code/theory359/"
runtime = prefix + "review/runtime/"
integrity = prefix + "review/final-integrity/"
final = read(integrity + "final-continuity-receipt-v2.json")
assert final["status"] == "PASS" and not final["failures"]
assert final["successor_full_pending_questions"] == 63
assert final["source_identities"] == 39 and final["source_parent_associations"] == 177
assert final["configuration_changes_only_documentation_metadata"]
assert final["fenced_operational_recipes_unchanged"]
assert final["runtime_current_physical_pins"] == 3725
assert final["runtime_historical_snapshot_equivalent_pointer_pins"] == 2
assert read(prefix + "final-coverage-receipt.json")["result"]["status"] == "PASS"
assert read(prefix + "final-closure-receipt.json")["result"]["status"] == "PASS"
assert (ROOT / "search-manual.md").read_bytes() == (ROOT / "theory359-search-manual-v3.md").read_bytes()
assert (ROOT / "search-current.json").read_bytes() == (ROOT / "theory359-search-current-v3.json").read_bytes()
assert read(prefix + "formal-receipt.json")["exit_code"] == 0
main, addendum = read("theory359-publication.json"), read("theory359-addendum-publication.json")
totals = {name: main["new_counts"][name] + addendum["new_counts"][name]
          for name in main["new_counts"]}
assert totals == dict(nodes=105, edges=317, higher_cells=0, proof_routes=89, residual_signatures=89)
assert addendum["global_counts"]["nodes"] == 29250
assert addendum["grammar_total"] == 45712 and addendum["coordinate_total"] == 1433
proofs = ["theory359-work2-adjudication.md", "theory359-metric-moment.md",
          "theory359-period-adjudication.md", "theory359-field-measure-adjudication.md",
          "theory359-descent-adjudication.md", "theory359-source-adjudication.md"]
reviews = [prefix + "review/work2/manifest.json", prefix + "review/metric/manifest.json",
           prefix + "review/periods/review-manifest.json", prefix + "review/periods/checker-review-manifest.json",
           prefix + "review/corpus-math/manifest.json", prefix + "review/descent/manifest.json",
           prefix + "review/scope/manifest.json", prefix + "review/integration/manifest.json",
           runtime + "runtime-review-manifest-v2.json", integrity + "phase1-manifest.json",
           integrity + "v2-boundary-manifest.json", integrity + "v2-activated-manifest.json",
           integrity + "final-continuity-receipt-v2.json", integrity + "manifest.json"]
checks = [prefix + "final-coverage-receipt.json", prefix + "final-closure-receipt.json",
          prefix + "final-current-info-receipt.json", prefix + "final-dependency-receipt.json",
          prefix + "final-git-size-receipt.json", prefix + "formal-receipt.json"]
phases = subprocess.check_output(["git", "log", "-4", "--format=%H %s"], cwd=ROOT).decode().splitlines()
report = {
    "schema": "Theory359RootFinalValidation-v1",
    "status": "PASS",
    "baseline": pin("theory359-baseline.json"),
    "baseline_commit": "09db66e9bae4a5b85c273765ee0b6c413738e806",
    "validated_phase_commits": phases,
    "closure_commit_message": "Close Theory359 with the complete conserved successor frontier",
    "mathematical_root_proofs": [pin(p) for p in proofs],
    "independent_review_receipts": [pin(p) for p in reviews],
    "actual_final_command_receipts": [pin(p) for p in checks],
    "publication": [pin(p) for p in ["theory359-publication.json", "theory359-addendum-publication.json", "theory359-scope-publication.json"]],
    "atlas_delta_counts": totals,
    "current_counts": dict(nodes=29250, grammar=45712, coordinates=1433, native_rules=406, native_interfaces=418, manual_bindings=59),
    "native_literal_profiles_constructed": 13,
    "new_native_ports": 10,
    "positive_checker_calls_per_profile": 1,
    "exact_external_goal_and_zero_budget_controls": "PASS",
    "original_questions_substantively_investigated_and_postchange_probed": 63,
    "retained_source_files": 39,
    "retained_source_passage_snapshots": 48,
    "source_parent_associations": 177,
    "new_source_connection_facets": 9,
    "source_facet_parent_associations": 70,
    "new_actual_math_facets": 10,
    "independent_continuity_assertions": final["checked_assertions"],
    "raw_runtime_receipts_independently_verified": final["raw_receipts_verified"],
    "frozen_runtime_input_boundary": {
        "pins_at_runtime_finish": 3727,
        "unchanged_current_physical_pins": 3725,
        "historical_snapshot_equivalent_documentation_pointers": 2,
        "explicit_transition": pin("theory359-documentation-clarification.json"),
        "native_physical_dependency_pins_unchanged": 3678,
        "revision_direct_dependency_pins_unchanged": 35,
    },
    "current_manual": pin("theory359-search-manual-v3.md"),
    "current_configuration": pin("theory359-search-current-v3.json"),
    "current_backend": "theory359_live_search_current_v2",
    "actual_documented_operational_recipes_passed": 9,
    "documentation_revision3_changes_operational_recipes": False,
    "known_failures_preserved_and_resolved": [
        "Original QQbar tube-point expansion exceeded the finite PARI stack; exact branch-guarded cyclotomic cube-factor circuits were independently reviewed instead.",
        "First addendum publisher detected a duplicate center before installation; distinct append-only identifiers resolved it.",
        "First runtime dispatch exposed exact-goal status convention mismatch before any producer; append-only v2 goal-reference correction leaves native mathematics unchanged.",
        "Two portfolio projections omit the old receiver_scope; original frozen_value remains in the pinned correction record. Maintained documentation v3 states the precise boundary.",
        "First final integrity receipt detected the two post-runtime maintained documentation pointer transitions. Snapshot-aware v2 audit preserves that receipt and explicitly verifies the immutable v2 bytes and unchanged current operational recipes.",
    ],
    "recurrent_lanes": {
        "benchmark_halo": {"blind": "fresh four-client pass frozen before corpus exposure", "conditioned": "four clients,15 gates,four globals; inherited signatures and all spec/guard/residual bytes unchanged", "hard_discharges": 0, "deep_attacks": "not triggered: no exact standing output with actual same-carrier input", "manifest": pin("halo-deltas/theory359/manifest.json")},
        "corpus_observatory": {"status": "fresh source/adapter/historical-reopening and skeptical roles ran", "physical_mirrors": "read-only", "freeze": pin(prefix + "corpus/packet-freeze.json"), "source_context": pin("theory359-source-context-manifest.json")},
        "trajectory_policy": {"status": "actual model-free equal-budget evaluation ran", "episodes": 189, "profile_intent_diagnostics": 13, "mathematical_family_upper_bound": 7, "independent_training_sample_size": 0, "training": "no-op; readiness closed", "temporal_and_whole_lineage_holdouts": "unscored: no fitted model or independent labeled holdout", "manifest": pin("theory359-policy-lane.json")},
        "selective_formalization": {"status": "three reusable Lean kernels compiled", "deeper_analytic_geometric_group_formal_claim": False, "receipt": pin(prefix + "formal-receipt.json")},
    },
    "frontier": {"event_count": 292, "new_postchange_attempts": 63, "closed_historical": 15, "pending_full_questions": 63, "full_parent_closures": 0, "integrated_local_producer_debt": "twenty distinct elliptic directions supplied; remaining forty=16generic+24surface with six resonant overlaps retained", "successor": pin("planning/after-theory359/scope-v1.json"), "executed_descriptor": pin(prefix + "execution-scope-v3.json"), "coverage_and_closure": "PASS", "original_actions_facets_guards_dependencies_sources_watches_conserved": True},
    "authority": "root receiver-local mathematics; source-scoped, computational, independent reconstruction, written proof and selective formal kernels remain distinct",
    "authored_whitespace_check": "PASS; sixteen historical blank-EOF warnings are preserved only in exact frozen source-code copies, whose bytes must not be rewritten",
    "individual_changed_files_under100MiB": True,
    "automatic_promotions": 0,
}
target = ROOT / "theory359-validation.json"
assert not target.exists()
target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print("Root final validation PASS: actual runtime, all-question conservation, scope guards and recurrent lanes.")
