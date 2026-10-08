"""Root synthesis of already executed checks and independent final reviews."""
import json
from hashlib import sha256
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, sha256=sha256(raw).hexdigest(), bytes=len(raw))


base = "campaign-code/theory360/"
runtime = base + "review/runtime/"
scope = base + "review/scope/"
integrity = base + "review/final-integrity/"
final = read(integrity + "late-closure-integrity-v2.json")
assert not final["failures"] and len(final["checks"]) == 23
assert all(row["passed"] for row in final["checks"].values())
assert final["verified_original_questions"] == 63
assert final["verified_new_facet_parent_incidences"] == 137
assert final["physical_raw_runtime_receipts"] == 89
assert final["all_full_parents_remain_pending"] and final["native_constructor_replays"] == 0
conservation = read(scope + "final-successor-conservation-v1.json")
assert conservation["status"] == "PASS" and not conservation["failures"]
assert conservation["actual_postactivation_v2_63_question_raw_provenance_audited"]
assert conservation["v3_preserves_v2_mathematics_scope_and_authority_classes"]
assert read(runtime + "advisory-final-v1.json")["status"] == "PASS"
assert read(base + "final-coverage-receipt.json")["result"]["status"] == "PASS"
assert read(base + "final-closure-receipt.json")["result"]["status"] == "PASS"
assert read(base + "final-closure-receipt.json")["result"]["attempted"] == 63
assert read(base + "final-dependency-receipt.json")["status"] == "PASS"
assert read(base + "final-whitespace-receipt.json")["status"] == "PASS"
assert read(base + "formal-receipt.json")["exit_code"] == 0
assert (ROOT / "search-current.json").read_bytes() == (ROOT / "theory360-search-current-v2.json").read_bytes()
assert (ROOT / "search-manual.md").read_bytes() == (ROOT / "theory360-search-manual-v2.md").read_bytes()
pub = read("theory360-publication.json")
assert pub["new_counts"] == dict(nodes=93, edges=308, higher_cells=0, proof_routes=82, residual_signatures=82)
assert pub["global_counts"]["nodes"] == 29343 and pub["grammar_total"] == 45737 and pub["coordinate_total"] == 1443
assert read("theory360-current-context-publication.json")["mathematical_rows_added"] == 0
reviews = [
    base + "review/periods/manifest-v1.json",
    base + "review/periods/weight-deck/manifest-v1.json",
    base + "review/root-math/freeze-manifest.json",
    base + "review/group-source/manifest.json",
    scope + "adjudication-v2-conservation.json",
    scope + "final-successor-conservation-v1.json", scope + "manifest-v1.json",
    runtime + "advisory-manifest-v1.json",
    integrity + "manifest-v1.json", integrity + "manifest-v2.json",
    integrity + "manifest-v3.json", integrity + "late-closure-integrity-v2.json",
    integrity + "manifest-v4.json",
]
proofs = ["theory360-period-adjudication.md", "theory360-work2-adjudication.md",
          "theory360-mellin-support.md", "theory360-source-adjudication.md", "theory360-eml-law.md"]
checks = [base + "final-coverage-receipt.json", base + "final-closure-receipt.json",
          base + "final-dependency-receipt.json", base + "final-git-size-receipt.json",
          base + "final-whitespace-receipt.json", base + "formal-receipt.json"]
phases = subprocess.check_output(["git", "log", "-4", "--format=%H %s"], cwd=ROOT).decode().splitlines()
report = dict(
    schema="Theory360RootFinalValidation-v1", status="PASS", automatic_promotions=0,
    baseline=pin("theory360-baseline.json"), baseline_commit="045a79f11a5de10629a403546ed8ba54b96fc17d",
    validated_phase_commits=phases,
    closure_commit_message="Close Theory360 with complete conserved cross-line successor frontier",
    root_proofs=[pin(p) for p in proofs], independent_reviews=[pin(p) for p in reviews],
    actual_final_checks=[pin(p) for p in checks],
    publication=[pin("theory360-publication.json"), pin("theory360-current-context-publication.json")],
    atlas_delta_counts=pub["new_counts"], grammar_added=25, coordinates_added=10, work_records=20,
    current_counts=dict(nodes=29343, grammar=45737, coordinates=1443, native_rules=412,
                        native_interfaces=424, manual_bindings=69, distinct_manual_interfaces=30),
    native_profiles_constructed=10, new_native_ports=6, positive_checker_calls_per_profile=1,
    native_guards="PASS: source-card, rawsort, strict output, external goal/envelope, zero-budget and boolean-zero rejection",
    full_questions_substantively_investigated_and_postchange_probed=63,
    source_context=dict(identities=81, physical_paths=62, predecessor_identities_retained=39,
                        current_question_source_associations=431,
                        historical_aliases_and_physical_path_digest_alignment_preserved=True,
                        exact_passages=95,
                        manifest=pin("theory360-source-context-manifest-v2.json")),
    discoveries=dict(new_facets=17, root_actual_math_facets=9, source_facets=8,
                     existing_parent_attachments=137, new_full_questions=0),
    primary_result=dict(actual_rational_period_rank=84, previously_missing_rational_directions_integrated=40,
                        actual_producer_integral_index=729,
                        pure_weight_intersection_sum_index="3^73",
                        weight_premises="explicit rational SNC/Griffiths sectors; Gamma powers alone do not establish them",
                        splitting_boundary="integral deck-equivariant pure-sector splitting obstructed; ordinary integral complements remain possible",
                        standing_Hodge_target_or_CM_KS_correspondence_supplied=False),
    actual_current_backend="theory360_live_search_current_v2",
    current_manual=pin("theory360-search-manual-v2.md"), current_configuration=pin("theory360-search-current-v2.json"),
    documented_recipes_passed=9,
    runtime_boundary=dict(immutable_math_pins=4361, immutable_revision_pins=14, active_review_pins=4384,
                          active_review_raw_receipts=89,
                          mathematical_activation=pin("theory360-native-activation.json"),
                          current_metadata_activation=pin("theory360-current-context-activation.json"),
                          frozen_input_bytes_unchanged=True, mathematical_rows_in_metadata_overlay=0),
    continuity=pin("theory360-final-continuity.json"),
    recurrent_lanes=dict(
        benchmark_halo=dict(blind="fresh four-client sentinel frozen before corpus exposure",
                            conditioned="15 hardgates and four globals; inherited signatures and client specs/guards/residuals unchanged",
                            hard_discharges=0, deep_attacks="not triggered: no exact standing output with supplied same-carrier inputs",
                            manifest=pin("halo-deltas/theory360/manifest.json")),
        corpus_observatory=dict(status="fresh exact-source, adapter, surprise and skeptical roles ran", mirrors="read-only",
                                prospective_questions=pin(base + "corpus/questions-before-retrieval.json"),
                                packet=pin(base + "corpus/packet-freeze.json")),
        trajectory_policy=dict(status="actual deterministic equal-budget evaluation ran", episodes=189,
                               literal_profiles=10, mathematical_family_upper_bound=5,
                               independent_training_sample_size=0, training="no-op; readiness closed",
                               temporal_and_whole_lineage_holdouts="unscored: no fitted model or independent labeled holdout",
                               retrieval_diversity="limit4 distinct interface slots109→245, more on60of63 and fewer on0; no semantic or first-origin gain claimed",
                               manifest=pin("theory360-policy-lane.json")),
        selective_formalization=dict(status="four stable reusable Lean kernels compiled",
                                      deeper_analytic_geometric_group_formal_claims=False,
                                      receipt=pin(base + "formal-receipt.json"))),
    frontier=dict(event_count=356, unchanged_opening_events=292, new_postchange_attempts=63,
                  historical_closed=15, pending_full_questions=63, new_full_parent_closures=0,
                  original_actions_facets_guards_dependencies_sources_watches_conserved=True,
                  integrated_local_debt="actual rational84periods, complexsupport, D8 examples, balancedtwo-star cone and source-native intermediates are inputs; missing integral/general/domain/target maps remain",
                  successor=pin("planning/after-theory360/scope-v1.json"),
                  executed_scope=pin(base + "execution-scope-v2.json"), coverage_and_closure="PASS"),
    known_failures_preserved_and_resolved=[
        "Initial root source-context builder confused historical and fresh aliases; final union preserves all81 identities and62 physical paths.",
        "Initial conservation review identified35 source omissions; V2 union fixed them before current publication. Frozen V3 keeps the diagnostic as history; final continuity addendum points to the passing V2/V3 audits.",
        "Three candidate queue proof hashes referred to preadmission prose. Exact frozen drafts and current proofs are separately retained and resolved by the explicit refinement; scope/mathematics unchanged.",
        "Initial literal-envelope and Python import/normalization parser assumptions were corrected before admission; raw failures and successful checks remain in recovery artifacts.",
        "Inherited atlas current pointers selected359metadata; independently reviewed zero-rowV2 overlay corrects them without changing mathematics.",
        "Raw Ricci rotating-eigenspace lead was falsified for spectral functions; the guarded additional-observer/carrier-map question remains.",
        "Cubic329 finite-field dense Grassmannian experiment reached its60second bound; no absence claim or characteristic-zero conclusion follows.",
        "Initial audit parsers treated historical proposed refs, canonical question hashes or full profile bindings incorrectly. Corrected read-only audits preserve the initial diagnostics and validate exact frozen/current provenance.",
    ],
    authored_whitespace="PASS;52 immutable source-excerpt/copy files intentionally retain original whitespace",
    whole_campaign_individual_files_under100MiB=True,
    authority="Root receiver-local adjudication; source-premise, computational, independently reconstructed, written and four kernel-checked Lean results remain distinct",
    synthesis=pin("theory360-synthesis.md"))
target = ROOT / "theory360-validation.json"
assert not target.exists()
target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
print("Root final validation PASS: independent mathematics, actualV2 runtime, all63/137 conservation and recurrent lanes")
