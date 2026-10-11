"""Seal independent advisory runtime evidence; literal manual pass follows publication."""
import hashlib
import json
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
def pin(path):
    path=Path(path);path=path if path.is_absolute()else ROOT/path;raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def write(path,value):
    assert not path.exists(),path
    path.write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")
questions=json.loads((HERE/"case-freeze-v1.json").read_text())
public=json.loads((HERE/"public-installation/receipt-v1.json").read_text())
examples=json.loads((HERE/"public-installation/advertised-examples-v1.json").read_text())
evaluation=json.loads((HERE/"trajectory/evaluation-v1.json").read_text())
wrapper=json.loads((HERE/"wrapper-review-v1.json").read_text())
assert public["status"]==examples["status"]==evaluation["status"]=="PASS"
native_files=["apoly/checked_source_service.py","apoly/policy_bound_search.py","apoly/theory368_search.py"]
for path in native_files:
    prior=subprocess.check_output(["git","show",questions["repository_commit"]+":"+path],cwd=ROOT)
    assert prior==(ROOT/path).read_bytes(),path
review=dict(schema="Theory380IndependentRuntimeReview-v1",status="PASS",
    authority="Fresh bounded independent advisory review; root remains sole mathematical and admission authority",automatic_promotions=0,
    baseline=questions["campaign_baseline"],reviewed_current_search=questions["current_search"],configuration=public["configuration"],registry=public["registry"],root_admission=public["root_admission"],
    environments=[pin("campaign-code/theory380/root/python-environment-v1.json"),pin("campaign-code/theory380/root/sage-environment-v1.json")],
    wrappers=dict(review=pin(HERE/"wrapper-review-v1.json"),all_nine_dependency_schema_and_byte_budgets_reviewed=True,original_sealed_implementations_preserved=True),
    public_installation=pin(HERE/"public-installation/receipt-v1.json"),advertised_examples=pin(HERE/"public-installation/advertised-examples-v1.json"),
    trajectory_evaluation=pin(HERE/"trajectory/evaluation-v1.json"),trajectory_typed_metadata="Explicit interfaces, environment, benchmark, coordinates, residual AST and manual-admission metadata are embedded in every AtlasTrajectory-v1 row",
    actual_public_invocations=public["actual_new_service_invocations"]+examples["invocations"],new_services_tested=9,all_services_discovered=24,inherited_service_records_unchanged=15,
    inherited_service_replays=0,all_new_positive_changed_hostile_cases_pass=True,
    explicit_partial_guards=dict(Henon_state_budget="PASS: nonempty exactly invertible orbit prefix, derivative and full metric retained under state bit budget",
        Gamma_cutoff="PASS: completed first component has explicit positive interval; second component cutoff stops, total interval null, no conditional exact law claimed"),
    exact_negative_certificates=dict(retained_homotopy="PASS independently reconstructed dual row annihilates mod7 system and not its right side",
        retained_padic="PASS independently reconstructed finite congruence obstruction; a checked negative mathematical answer is not a rejected input"),
    whole_cusp_example=dict(public_invocations=1,components=512,probability_scope="Ideal independent fair bits; external process/arithmetic/hardware failures excluded",external_continuum_certificate="Separate mathematical-review evidence"),
    finite_budgets={r["service"]:r["resource_review"]for r in wrapper["services"]},dependency_pins_verified=True,
    read_only_boundary=dict(source_inspection="Reviewed bodies read supplied input and CM11 dependency; no authoritative write operation",
        observed_public_flags="Every public invocation reports atlas_mutated=false, native_source_port=false and automatic_promotions=0",
        policy_pins="Registry, admission, immutable test configuration, dispatcher, implementation and evidence pins unchanged through dispatch",filesystem_monitoring_claimed=False),
    unchanged_native_runtime=dict(rules=427,interfaces=439,new_rules=0,new_interfaces=0,old_native_port_promotions=0,
        files_byte_identical_to_baseline=[pin(p)for p in native_files],selector_replay=False,reason="No changed native dependency or schema justifies inherited empty-given selector replay"),
    trajectory_summary=dict(raw_cases=evaluation["raw_case_count"],raw_traces=evaluation["raw_trace_count"],canonical_cases=evaluation["canonical_execution_count"],mathematical_service_families=9,
        trained_model=False,training_effective_sample_size=0,learned_ranking_gain_claimed=False,temporal_holdout="UNSCORED; no learned training split",whole_lineage_holdout="UNSCORED; correlated families grouped",readiness=False,
        manual_usefulness="Nonempty partial computations and exact nonlift certificates are useful bounded results; all hostile inputs rejected; missing producer abstains",portfolio_diversity="Nine service families plus one distinct native-producer control"),
    unresolved_debt=["Separately callable services do not supply native Source producers or composition",
        "Source-scoped Floer interpretation and rational Tate classes do not imply general geometric, integral-cycle or categorical realization",
        "Gamma physical randomness and continuum certificates remain separate; successful-output conditioning is not exact Gamma law",
        "No trained-policy or holdout generalization conclusion from this correlated bounded portfolio"],
    recurrent_lane_receipt=dict(runtime_and_trajectory="Ran fresh bounded public dispatch and canonical typed evaluation",blind_benchmark="Parent campaign separately froze blind sentinels; runtime review is conditioned",
        corpus="No mirror mutation or new literature claim in bounded runtime role",training_and_RL="Not run; readiness gate not established",inherited_service_and_native_selector_replays="Intentional no-op: records/code/dependencies unchanged",
        literal_current_manual="Prepared script; runs after root publishes maintained aliases and grants repository quiet window; separate append-only receipt follows"))
write(HERE/"review-v1.json",review)
files=sorted(p for p in HERE.rglob("*")if p.is_file()and "__pycache__"not in p.parts and p.name!="seal-v1.json")
write(HERE/"seal-v1.json",dict(schema="Theory380RuntimeReviewSeal-v1",status="SEALED",files=[pin(p)for p in files],file_count=len(files),automatic_promotions=0,
    authority="Append-only advisory runtime evidence; does not admit or mutate atlas services. Later manual validation appends evidence outside this sealed snapshot."))
print(json.dumps(dict(status="PASS",public_invocations=review["actual_public_invocations"],files=len(files))))
