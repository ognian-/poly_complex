"""Interpret the completed literal manual run without replay or evidence edits."""
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OUT = HERE / "manual-validation"


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def load(path):
    return json.loads(Path(path).read_text())


def write(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


execution = load(OUT / "commands-v1.json")
assert execution["status"] == "PASS" and execution["commands"] == 16
for ref in execution["immutable_files"]:
    assert pin(ref["path"]) == ref
outputs = {row["command"]: load(ROOT / row["stdout"]["path"]) for row in execution["results"]}
config = pin("search-current.json")
assert outputs[1]["records"] == 579 and outputs[1]["native_execution"] is False
libraries = load(ROOT / "atlas-deltas/theory379/reviewed-frontier-manifest-v1.json")
records = []
for ref in libraries["libraries"]:
    assert pin(ref["records"]["path"]) == ref["records"]
    data = load(ROOT / ref["records"]["path"])
    records.extend(data if type(data) is list else data["records"])
counts = Counter(record["record_kind"] for record in records)
assert counts == {"scoped-result":334,"pending-question":245}
assert sum(record.get("campaign")=="Theory379" for record in records) == 23
retrieval = []
for index in range(2,6):
    output = outputs[index]
    assert output["configuration"]["sha256"] == config["sha256"]
    assert output["atlas_mutated"] is False and output["automatic_promotions"] == 0
    result = output["result"]["reviewed_frontier"]
    assert result["library_records"] == 579 and result["native_checker_calls"] == 0
    assert len(result["matches"]) == (4 if index==5 else 1)
    if index<5:
        assert result["matches"][0]["id"] == result["query"]
    for match in result["matches"]:
        record = match["record"]
        assert match["exact_address"] is True
        assert record["semantic_executable"] is False and record["native_ports"] == 0
        assert record["receiver_scope_binding"] is False and record["automatic_promotions"] == 0
    retrieval.append(dict(command=index, query=result["query"], records=[match["id"] for match in result["matches"]], written_authority_preserved=True, native_checker_calls=0))
assert len(outputs[6]["matches"]) == 15
gamma_ids = {row["id"] for row in outputs[7]["matches"]}
assert {"fixed-partition-Gamma-simplex","rational-Gamma-marginal"} <= gamma_ids
services = []
for index in range(8,15):
    output = outputs[index]
    assert output["configuration"]["sha256"] == config["sha256"]
    assert output["status"] == ("checked-partial" if index==11 else "checked")
    assert not output["atlas_mutated"] and not output["native_source_port"]
    assert not output["geometry_or_unsupplied_receiver_inferred"]
    assert output["automatic_promotions"] == 0 and output["output"]["automatic_promotions"] == 0
    services.append(dict(command=index, service=output["service"], status=output["status"], child_status=output["output"]["status"], supplied_input_sha256=output["supplied_input_sha256"], native_ports=0))
tag = outputs[11]["output"]
assert tag["status"] == "budget-stop-step-limit" and tag["prefix_only"]
assert not tag["termination_claim"] and tag["round_trip_to_initialized_state"]
marginal = outputs[13]["output"]
assert marginal["component_count"] == 512 and not marginal["external_error_metadata_validated"]
assert Fraction(marginal["certified_interval_width"]) <= Fraction(marginal["requested_absolute_error"])
cusp_path = ROOT / "campaign-code/theory379/review-analytic/cusp-marginal-input-v2.json"
canonical_input = json.dumps(load(cusp_path),ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
assert outputs[13]["supplied_input_sha256"] == hashlib.sha256(canonical_input).hexdigest()
derived = outputs[14]["output"]
assert not derived["same_as_zero_in_homotopy_category"] and "obstruction" in derived
prepared = outputs[15]
assert prepared["schema"] == "HistoricalPolicySearchView-v1"
assert prepared["configuration"] == "theory379-search-current-v1.json"
assert prepared["configuration_sha256"] == config["sha256"]
assert prepared["only_substitution"] == "AGENTS.md" and prepared["hardlinked_files_must_not_be_edited"]
native = outputs[16]
assert native["schema"] == "PolicyBoundSearchResult-v1" and native["returncode"] == 0
assert native["historical_verifiers_unmodified"] and native["view"] == prepared
envelope = native["result"]
assert envelope["schema"] == "AtlasSearchOperatorResult-v2" and not envelope["atlas_mutated"]
discovery = envelope["result"]
assert discovery["output_sort"] == "FiniteProjectiveNygaardCones367"
assert discovery["requests"] and discovery["checker_calls"] == 0
for item in discovery["requests"]:
    assert item["translation"]["status"] == "bound"
    assert item["payload_guards_checked"] is False
    assert item["requires_independent_goal_and_explicit_execution"] is True
view = Path(prepared["directory"])
assert load(view / ".policy-search-view.json") == prepared
assert hashlib.sha256((view / "AGENTS.md").read_bytes()).hexdigest() == prepared["historical_policy_sha256"]
assert hashlib.sha256((ROOT / "AGENTS.md").read_bytes()).hexdigest() == prepared["current_policy_sha256"]
assert (view / "AGENTS.md").stat().st_ino != (ROOT / "AGENTS.md").stat().st_ino
for ref in execution["immutable_files"]:
    assert pin(ref["path"]) == ref
diagnosis = dict(
    schema="Theory379NativeConcurrentRouteDiagnosis-v1",
    exact_verifier_failure="pin route changed across full initial authorization",
    implementation=pin("apoly/verified_pin_snapshot.py"),
    mechanism="VerifiedPinSnapshot retains ancestor-directory signatures and compares the initial per-file routes with a final metadata batch after complete authorization; a directory route change is sufficient for rejection even when pinned bytes are unchanged.",
    original_owner_window_UTC_approx=["2026-10-11T15:58:07.719634+00:00","2026-10-11T16:00:34.378565+00:00"],
    observed_source_root_ctime_UTC="2026-10-11T16:00:28.091879+00:00",
    observed_concurrent_source_root_entries=[dict(path="theory379-synthesis-v1.md",ctime_UTC="2026-10-11T16:00:28.036764+00:00"),dict(path="next-campaign-after-theory379.md",ctime_UTC="2026-10-11T16:00:28.096774+00:00")],
    observed_prepared_view_root_ctime_UTC="2026-10-11T15:58:07.679316+00:00",
    identification_limit="The original rejection does not name its changed pin. Source-root mutation during that owner lifetime was directly observed and acknowledged by root; no claim is made to have recovered the inaccessible original per-pin snapshot.",
    quiet_window_control=execution.get("native_retry"),
    operational_condition="Keep source/view/mirror pinned routes stable throughout owner initialization; in particular defer source-root directory creation or removal until the owner exits.",
    verifier_or_expected_digest_modified=False, mathematical_counterexample_claimed=False, automatic_promotions=0)
write(OUT / "concurrent-route-diagnosis-v1.json", diagnosis)
receipt = dict(schema="Theory379PublishedManualValidation-v1", status="PASS", command_execution=pin(OUT / "commands-v1.json"), interpreter=pin(Path(__file__)), literal_fenced_commands=16, actual_maintained_configuration=config, aliases_equal_published_snapshots=True, reviewed_library=dict(total=579, scoped_results=334, pending_questions=245, new_Theory379_records=23), reviewed_queries=retrieval, checked_services_discovered=15, Gamma_service_matches=sorted(gamma_ids), checked_invocations=services,
    explicit_partial="Tag command11 yields checked-partial, exact initialized-history inverse and no termination claim", corrected_cusp_input=pin(cusp_path), cusp_contract="512 finite declared Gamma components; enclosure width within tolerance; external receiver/error metadata remains unvalidated by sampler", derived_obstruction="Command14 successfully checks a non-nullhomotopic supplied cochain map and returns an exact modular obstruction",
    native_recipe=dict(prepare_command=15, interface_command=16, view=str(view), matched_interfaces=discovery["matched_interfaces"], supplied_bound_requests=len(discovery["requests"]), payload_guards_checked=False, checker_calls=0, native_execution_claimed=False, historical_verifiers_unmodified=True, only_policy_substitution="AGENTS.md in explicit sibling view", live_root_policy_preserved=True, view_owner_completed=True, old_empty_given_selector_replays=0),
    guard_semantics=dict(previous_independent_review=pin(HERE / "review-v1.json"), inherited_registry=pin("atlas-deltas/theory379/checked-source-services-v1.json"), admission_and_implementations_unchanged=True, hostile_receivers_not_replayed_without_changed_checker_dependency=True),
    initial_native_concurrent_route_rejection=execution.get("initial_native_concurrent_route_rejection"), concurrent_route_diagnosis=pin(OUT / "concurrent-route-diagnosis-v1.json"), native_retry=execution.get("native_retry"), published_manual_and_config_unchanged=True, sealed_runtime_review_unchanged=True, automatic_promotions=0)
write(OUT / "review-v1.json", receipt)
write(OUT / "seal-v1.json", dict(schema="Theory379ManualValidationSeal-v1", status="SEALED", files=[pin(path) for path in sorted(OUT.iterdir()) if path.is_file() and path.name!="seal-v1.json"], automatic_promotions=0))
print(json.dumps(dict(status="PASS", literal_commands=16, checked_service_invocations=7, native_bound_requests=len(discovery["requests"]))))
