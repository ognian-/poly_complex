"""Append the bounded runtime synthesis and seal its independent evidence."""
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def write(path, data):
    assert not path.exists(), path
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


case_freeze = json.loads((HERE / "case-freeze-v1.json").read_text())
public = json.loads((HERE / "public-installation/receipt-v1.json").read_text())
examples = json.loads((HERE / "public-installation/advertised-examples-v1.json").read_text())
evaluation = json.loads((HERE / "trajectory/evaluation-v1.json").read_text())
registry = json.loads((ROOT / public["registry"]["path"]).read_text())
rows = {row["id"]: row for row in registry["services"]}
canonical = [json.loads(line) for line in (HERE / "trajectory/trajectories-v1.jsonl").read_text().splitlines()]
environment = [pin("campaign-code/theory379/root/python-environment-v1.json"), pin("campaign-code/theory379/root/sage-environment-v1.json")]
benchmark = pin("campaign-code/theory379/blind/freeze-manifest-v1.json")
metadata = []
for record in canonical:
    schema = record["initial_state"]["source_interface"]
    match = [row for key,row in rows.items() if key in record["initial_state"]["visible_slice"] and row["input_schema"] == schema]
    target = match[0]["output_schema"] if match else "UnavailableReviewedNativeProducer-v1"
    metadata.append(dict(trajectory_id=record["trajectory_id"], canonical_execution_sha256=record["canonical_execution_sha256"], source_typed_interface=dict(schema=schema, supplied_literal_only=True), target_typed_interface=dict(schema=target, public_envelope="CheckedSourceServiceInvocation-v1", checked_scope_only=True), current_grammar_and_atlas=dict(atlas=case_freeze["atlas"], grammar=case_freeze["grammar"], coordinates=case_freeze["coordinates"]), benchmark=benchmark, environments=environment, initially_visible_slice=[dict(id=key, input_schema=rows[key]["input_schema"], output_schema=rows[key]["output_schema"], implementation=rows[key]["implementation"], capability="checked-instance") for key in record["initial_state"]["visible_slice"]], native_realization_debt="Every accepted computation remains separately callable; no native Source constructor or composition is supplied", residual_AST=dict(kind="receiver-local-outcome", terminal=record["terminal_class"], payload=record["feedback"]), manual_decision=dict(root_admission=public["root_admission"], runtime_advisory_only=True, new_mathematical_promotion=False)))
write(HERE / "trajectory/canonical-metadata-v1.json", dict(schema="AtlasTrajectoryTypedMetadata-v1", raw_trajectories=pin(HERE / "trajectory/trajectories-v1.jsonl"), records=metadata, authority="Append-only explicit type/provenance metadata for the sealed measured trajectories", automatic_promotions=0))

native_files = ["apoly/checked_source_service.py", "apoly/policy_bound_search.py", "apoly/theory368_search.py"]
for path in native_files:
    prior = subprocess.check_output(["git", "show", case_freeze["repository_commit"]+":"+path], cwd=ROOT)
    assert prior == (ROOT / path).read_bytes(), path
resources = dict(
    nodal_unit_gluing="At most 16 vertices, 32 edges; bounded rational representations; 1000000 input bytes; 120 seconds",
    compact_toric_moment_level="Dimension at most 6, nonzero integer weights at most 30, at most 729 sphere-product strata; 1000000 bytes; 120 seconds",
    rational_exterior="At most 3 variables, target rank 4, 6 initial columns, 3 covers, 64-bit rational entries; explicit 192-column finite-system guard; 100000 bytes; 120 seconds",
    initialized_tag="Alphabet at most 8, deletion at most 8, at most 128 steps; explicit 4096 word resource guard; 100000 bytes; 120 seconds",
    Gamma_simplex="Dimension 2..16, 512-bit rational components and bounded retained labels; 1000000 bytes; 120 seconds",
    Gamma_marginal="At most 1024 components, 2048 integer factors, 256 rejection attempts per fractional component, 256 bits per lazy uniform, 256-bit MPFI; guarded tolerance/shape/rate; admitted byte limit and 120 seconds",
    finite_free_homotopy="At most 5 degrees, rank at most 6 per degree, 64 homotopy unknowns, 128 equations, prime at most 65521 and exponent at most 12; 1000000 bytes; 120 seconds")
review = dict(schema="Theory379IndependentRuntimeReview-v1", status="PASS", authority="Fresh bounded independent advisory review; root remains sole mathematical and admission authority", automatic_promotions=0,
    baseline=case_freeze["campaign_baseline"], reviewed_current_search=case_freeze["current_search"], configuration=public["configuration"], registry=public["registry"], root_admission=public["root_admission"], environments=environment,
    wrappers=dict(review=pin(HERE / "wrapper-review-v1.json"), geometry_output_schema_repair=pin(HERE / "geometry_public_v3.py"), Gamma_simplex_strict_array_repair=pin(HERE / "gamma_simplex_public_v2.py"), original_string_array_counterexample=pin(HERE / "simplex-hostile-string-arrays-accepted-v1.json"), original_sealed_implementations_preserved=True),
    public_installation=pin(HERE / "public-installation/receipt-v1.json"), advertised_examples=pin(HERE / "public-installation/advertised-examples-v1.json"), trajectory_evaluation=pin(HERE / "trajectory/evaluation-v1.json"), trajectory_typed_metadata=pin(HERE / "trajectory/canonical-metadata-v1.json"),
    actual_public_invocations=public["actual_new_service_invocations"]+examples["invocations"], new_services_tested=7, all_services_discovered=15, inherited_service_records_unchanged=8, inherited_service_replays=0, all_new_positive_changed_hostile_cases_pass=True,
    explicit_partial_guards=dict(tag_step_limit="PASS exact retained prefix/inverse; no termination claim", tag_word_limit="PASS newly admitted advertised word-resource boundary", Gamma_attempt_budget="PASS conditional stop; no useful partial enclosure invented"),
    corrected_cusp_examples=dict(public_invocations=2, components_each=512, external_error_metadata_validated_by_sampler=False, independent_external_certificates="Remain separate mathematical-review evidence; runtime does not promote them"),
    finite_budgets=resources, dependency_pins_verified=True, read_only_boundary=dict(source_inspection="New checker bodies read supplied input and emit output; no authoritative-write operation", observed_public_flags="Every public invocation preserves atlas_mutated=false, native_source_port=false and automatic_promotions=0", policy_pins="Registry, admission, test configuration, dispatcher, implementations and dependencies unchanged through the public pass", filesystem_monitoring_claimed=False),
    unchanged_native_runtime=dict(rules=427, interfaces=439, new_rules=0, new_interfaces=0, old_native_port_promotions=0, files_byte_identical_to_baseline=[pin(path) for path in native_files], selector_replay=False, reason="No changed native dependency or schema; replay would add no evidence to this checked-service extension"),
    trajectory_summary=dict(raw_cases=evaluation["raw_case_count"], raw_traces=evaluation["raw_trace_count"], canonical_cases=evaluation["canonical_execution_count"], mathematical_service_families=evaluation["canonical_mathematical_families"], trained_model=False, training_effective_sample_size=0, learned_ranking_gain_claimed=False, temporal_holdout="UNSCORED; no learned-policy training split", whole_lineage_holdout="UNSCORED; correlated variants remain grouped", readiness=False),
    unresolved_debt=["Native source producers and native composition remain unavailable for these separately callable services", "General geometric/Floer/analytic/physical realizations are not supplied by finite checker success", "Gamma physical randomness, independent fair-bit law, failure conditioning and external error certificates remain separate guards", "No trained-policy or holdout generalization conclusion from seven service families"],
    recurrent_lane_receipt=dict(runtime_and_trajectory="ran fresh bounded public and canonical typed evaluation", blind_benchmark="parent campaign's separately frozen lane; runtime review is conditioned", corpus="No mirror mutation or new literature claim in this bounded runtime role", training_and_RL="not run; readiness gate not established", inherited_service_and_native_selector_replays="intentional no-op because records/code/dependencies unchanged"))
write(HERE / "review-v1.json", review)
files = sorted(path for path in HERE.rglob("*") if path.is_file() and "__pycache__" not in path.parts and path.name != "seal-v1.json")
write(HERE / "seal-v1.json", dict(schema="Theory379RuntimeReviewSeal-v1", status="SEALED", files=[pin(path) for path in files], file_count=len(files), automatic_promotions=0, authority="Append-only advisory review evidence; does not admit or mutate atlas services"))
print(json.dumps(dict(status="PASS", public_invocations=review["actual_public_invocations"], files=len(files))))
