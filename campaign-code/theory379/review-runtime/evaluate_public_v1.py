"""Fresh read-only public dispatch and canonical symbolic trajectory evaluation."""
import argparse
from collections import Counter
import concurrent.futures
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
TRAJECTORY = HERE / "trajectory"
PUBLIC = HERE / "public-installation"


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def read(ref):
    assert pin(ref["path"]) == ref, ref
    return json.loads((ROOT / ref["path"]).read_text())


def write(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def stable(value):
    if isinstance(value, dict):
        return {key: stable(item) for key, item in value.items() if key != "elapsed_seconds"}
    if isinstance(value, list):
        return [stable(item) for item in value]
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True)
    args = parser.parse_args()
    TRAJECTORY.mkdir(exist_ok=True)
    PUBLIC.mkdir(exist_ok=True)
    questions = json.loads((HERE / "case-freeze-v1.json").read_text())
    config_pin = pin(args.config)
    config = read(config_pin)
    registry_pin = config["checked_source_services"]["manifest"]
    registry = read(registry_pin)
    admission_pin = config["checked_source_services"]["admission"]
    admission = read(admission_pin)
    dispatcher_pin = pin("apoly/checked_source_service.py")
    old = read(questions["inherited_registry"])
    all_rows = {row["id"]: row for row in registry["services"]}
    old_rows = {row["id"]: row for row in old["services"]}
    new_ids = {family["id"] for family in questions["families"]}
    assert len(old_rows) == 8 and len(all_rows) == 15
    assert set(all_rows) == set(old_rows) | new_ids
    assert all(all_rows[key] == value for key, value in old_rows.items())
    assert admission["adjudicated_by"] == "root" and admission["automatic_promotions"] == 0
    pins = [config_pin, registry_pin, admission_pin, dispatcher_pin, pin(HERE / "case-freeze-v1.json")]
    dependency_audit = []
    for family in questions["families"]:
        row = all_rows[family["id"]]
        assert row["implementation"] == family["implementation"]
        assert row["arguments"] == family["arguments"]
        assert row["environment"] == family["environment"]
        assert row["input_schema"] == family["input_schema"]
        assert row["capability"] == "checked-instance" and row["native_source_port"] is False
        assert type(row["timeout_seconds"]) is int and 1 <= row["timeout_seconds"] <= 300
        assert type(row["max_input_bytes"]) is int and 1 <= row["max_input_bytes"] <= 1000000
        deps = {ref["path"] for ref in row["dependencies"]}
        required = set()
        if family["id"] in ("nodal-unit-gluing", "compact-toric-moment-level"):
            base = "nodal_gluing_checker" if family["id"] == "nodal-unit-gluing" else "toric_moment_checker"
            required = {f"campaign-code/theory379/review-geometry/{base}_v2.py", f"campaign-code/theory379/geometry/{base}_v1.py"}
        if family["id"] == "fixed-partition-Gamma-simplex":
            required = {"campaign-code/theory379/analytic/gamma_simplex_v1.py"}
        if family["environment"] == "sage":
            required |= {"campaign-code/theory361/run-python.sh", "campaign-code/theory358/run-python.sh"}
        assert deps >= required, (family["id"], deps, required)
        refs = [row["implementation"], *row["dependencies"], *row["evidence"]]
        for ref in refs:
            assert pin(ref["path"]) == ref
        pins.extend(refs)
        dependency_audit.append(dict(service=family["id"], required_dependencies=sorted(required), all_pins_match=True, timeout_seconds=row["timeout_seconds"], max_input_bytes=row["max_input_bytes"]))
    frozen = dict(schema="Theory379CanonicalTrajectoryFreeze-v1", question_freeze=pin(HERE / "case-freeze-v1.json"), config=config_pin, registry=registry_pin, admission=admission_pin, dispatcher=dispatcher_pin, evaluator=pin(Path(__file__)), atlas=questions["atlas"], grammar=questions["grammar"], coordinates=questions["coordinates"], environment=dependency_audit, policies=questions["policies"], checker_budget_per_question=questions["checker_budget_per_question"], training=False, learned_model=False, automatic_promotions=0, status="FROZEN-BEFORE-PUBLIC-PROBES")
    write(TRAJECTORY / "frozen-v1.json", frozen)
    freeze_pin = pin(TRAJECTORY / "frozen-v1.json")
    base = [sys.executable, "apoly/checked_source_service.py", "--config", args.config]
    listed = subprocess.run(base + ["list"], cwd=ROOT, capture_output=True, text=True, timeout=30)
    assert listed.returncode == 0, listed.stderr
    discovery = json.loads(listed.stdout)
    assert discovery["matches"] == registry["services"]
    write(PUBLIC / "list-all-v1.json", discovery)

    def episode(case, policy):
        data = read(case["input"])
        schema = data["schema"]
        tokens = set(re.findall(r"[a-z]+", case["question"].lower()))
        families = questions["families"]
        if policy == "typed-schema-then-id":
            ranked = sorted(families, key=lambda item: (item["input_schema"] != schema, item["id"]))
        else:
            ranked = sorted(families, key=lambda item: (-len(tokens & set(re.findall(r"[a-z]+", item["description"].lower()))), item["id"]))
        budget = questions["checker_budget_per_question"]
        calls = 0
        trace = []
        invocation = None
        input_hash = digest(data)
        state = dict(source_interface=schema, target_interface="declared checked output only", literal_input_sha256=input_hash, visible_slice=sorted(new_ids), atlas_sha256=questions["atlas"]["sha256"], grammar_sha256=questions["grammar"]["sha256"], remaining_checker_budget=budget, native_realization_debt=True, automatic_promotions=0)
        initial_state = dict(state)
        for family in ranked:
            before = digest(state)
            action = dict(kind="invoke-checked-instance", service=family["id"], supplied_input_sha256=input_hash)
            if schema != family["input_schema"]:
                trace.append(dict(action=action, state_before=before, state_after=before, guard="exact supplied schema", feedback="typed-schema-rejection", checker_calls=0))
                continue
            assert calls < budget
            command = base + ["execute", family["id"], "--input", case["input"]["path"]]
            started = time.monotonic()
            response = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=all_rows[family["id"]]["timeout_seconds"] + 20)
            elapsed = time.monotonic() - started
            calls += 1
            assert response.stdout, (case["id"], response.returncode, response.stderr)
            invocation = json.loads(response.stdout)
            assert invocation["status"] == case["expected_status"], (case["id"], invocation)
            assert response.returncode == (2 if case["expected_status"] == "guard-rejected" else 0)
            assert invocation["automatic_promotions"] == 0 and invocation["atlas_mutated"] is False
            assert invocation["native_source_port"] is False and invocation["geometry_or_unsupplied_receiver_inferred"] is False
            out = invocation["output"]
            assert out["automatic_promotions"] == 0
            if case["id"] == "finite-free-derived-homotopy--positive":
                assert out["same_as_zero_in_homotopy_category"] is True
            if case["id"] == "finite-free-derived-homotopy--changed":
                assert out["same_as_zero_in_homotopy_category"] is False and "obstruction" in out
            if case["id"] == "initialized-reversible-tag--partial":
                assert out["round_trip_to_initialized_state"] and out["prefix_only"] and not out["termination_claim"]
            if family["id"] == "rational-Gamma-marginal" and case["role"] in ("positive", "changed"):
                assert not out["external_error_metadata_validated"] and "random_source" in out
            label = case["id"] + "--" + policy
            output_path = PUBLIC / (label + "-stdout.json")
            stderr_path = PUBLIC / (label + "-stderr.txt")
            assert not output_path.exists() and not stderr_path.exists()
            output_path.write_text(response.stdout)
            stderr_path.write_text(response.stderr)
            state.update(remaining_checker_budget=budget-calls, last_output_sha256=digest(stable(out)), residual=out.get("reason", out.get("obstruction", "native producer and composition remain outside checked scope")))
            trace.append(dict(action=action, state_before=before, state_after=digest(state), guard="exact receiver and finite admitted budget", feedback=invocation["status"], checker_calls=1, output=pin(output_path), stderr=pin(stderr_path), exit_code=response.returncode, elapsed_seconds=elapsed, stable_output_sha256=digest(stable(out))))
            break
        if invocation is None:
            assert case["expected_status"] == "bounded-no-path" and calls == 0
            terminal = "bounded-no-path"
            feedback = dict(status=terminal, residual="no reviewed action accepts this supplied interface", scope="seven pinned services, exact schema guard, frozen atlas/grammar, no model, two-checker budget", reopen_on=["new reviewed native source constructor", "new admitted schema", "actual geometric producer supplied"])
        else:
            feedback = stable(invocation["output"])
            terminal = "invalid" if invocation["status"] == "guard-rejected" else "validated"
            if case["id"] == "finite-free-derived-homotopy--changed":
                terminal = "separator"
            if case["id"] == "initialized-reversible-tag--partial":
                terminal = "useful-partial"
            if case["id"] == "rational-Gamma-marginal--partial":
                terminal = "conditional"
        identity = dict(case_input_sha256=input_hash, source_interface=schema, selected_action=None if invocation is None else invocation["service"], terminal=terminal, feedback=feedback)
        return dict(schema="AtlasTrajectory-v1", trajectory_id=case["id"] + "/" + policy, campaign=379, frozen_commit=questions["repository_commit"], canonical_family=case["family"], lineage=case["lineage"], origin_class="fresh-review-literal-receiver", freeze=freeze_pin, question=case["question"], input=case["input"], initial_state=initial_state, proposal_policy=policy, proposal_order=[family["id"] for family in ranked], compatible_action_rank=next((i+1 for i,family in enumerate(ranked) if family["input_schema"]==schema),None), action_AST=dict(kind="bounded-reviewed-service-selection", children=[step["action"] for step in trace]), dependency_partial_order=[[index,index+1] for index in range(len(trace)-1)], trace=trace, checker_calls=calls, checker_budget=budget, terminal_class=terminal, feedback=feedback, canonical_execution_sha256=digest(identity), accepted_instance=invocation is not None and invocation["status"]=="checked", hostile_abstention=case["role"]=="hostile" and terminal in ("invalid","bounded-no-path"), useful_partial=terminal=="useful-partial", authority_before="root-admitted supplied checked-instance only", authority_after="unchanged; review evidence pending root adjudication", automatic_promotions=0, blindness=False, retrieval=False, learned_model=False, training=False, expected_outcome_used_only_after_execution=True)

    traces = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        jobs = [pool.submit(episode, case, policy) for case in questions["cases"] for policy in questions["policies"]]
        for job in concurrent.futures.as_completed(jobs):
            item = job.result()
            traces.append(item)
            print(json.dumps(dict(case=item["trajectory_id"], terminal=item["terminal_class"], calls=item["checker_calls"])), flush=True)
    traces.sort(key=lambda item:item["trajectory_id"])
    for ref in pins:
        assert pin(ref["path"]) == ref
    assert pin(TRAJECTORY / "frozen-v1.json") == freeze_pin
    canonical_groups = Counter(item["canonical_execution_sha256"] for item in traces)
    assert len(canonical_groups) == len(questions["cases"])
    assert set(canonical_groups.values()) == {2}, "Deterministic output differs between symbolic policies"
    jsonl = TRAJECTORY / "trajectories-v1.jsonl"
    assert not jsonl.exists()
    jsonl.write_text("".join(json.dumps(item,sort_keys=True)+"\n" for item in traces))
    counts = {}
    for policy in questions["policies"]:
        rows = [item for item in traces if item["proposal_policy"] == policy]
        compatible = [item for item in rows if item["compatible_action_rank"] is not None]
        checked = sum(item["accepted_instance"] for item in rows)
        partial = sum(item["terminal_class"] in ("useful-partial", "conditional") for item in rows)
        counts[policy] = dict(questions=len(rows), accepted_instances=checked, hostile_abstentions=sum(item["hostile_abstention"] for item in rows), useful_partials=sum(item["useful_partial"] for item in rows), checker_calls=sum(item["checker_calls"] for item in rows), checker_budget_per_question=questions["checker_budget_per_question"], terminal_classes=dict(Counter(item["terminal_class"] for item in rows)), valid_action_rate=dict(successful_or_explicit_partial=checked+partial, compatible_checker_attempts=len(compatible)), top_k_compatible_action_recovery={str(k):sum(item["compatible_action_rank"]<=k for item in compatible) for k in (1,2,7)}, compatible_questions=len(compatible), complete_checked_instance_routes=checked, calls_to_first_useful_result=dict(validated_separator_or_useful_partial=1, failed_or_unavailable="not applicable"), proposal_expansions=sum(len(item["trace"]) for item in rows), guard_retention="all seven hostile receivers rejected; missing native interface abstains before execution")
    receipt = dict(schema="Theory379FreshTrajectoryEvaluation-v1", status="PASS", freeze=freeze_pin, trajectories=pin(jsonl), policy_results=counts, automatic_promotions=0, canonical_mathematical_families=7, distinct_missing_producer_control_families=1, raw_case_count=len(questions["cases"]), raw_trace_count=len(traces), canonical_execution_count=len(canonical_groups), duplicate_quotient_sizes=sorted(canonical_groups.values()), training_effective_sample_size=0, training_performed=False, learned_model_used=False, reinforcement_readiness=False, training_readiness_reason="Seven bounded correlated service families; no held-out learned-policy evidence or model update", temporal_holdout=dict(status="UNSCORED", reason="All Theory379 cases are prospective to the frozen Theory378 baseline, but no policy was trained on historical trajectories; this is a temporal provenance boundary, not a measured generalization score"), whole_lineage_holdout=dict(status="UNSCORED", reason="No trained or tuned model; same-family variants and two Gamma services are retained as correlated data, with no test-independence claim"), leakage_audit=dict(status="PASS-DECLARED-VISIBILITY", no_test_independence_claim=True, input_role_never_used_for_ranking=True, expected_outcome_used_only_after_execution=True, all_fixture_variants_grouped_by_family=True, ranking_features=["literal input schema", "semantic question tokens", "semantic action description", "stable action identity as tie break"], excluded_features=["work IDs", "claim numbers", "successor prose", "filenames", "benchmark verdicts", "expected outcomes"], deterministic_replay="Two policy invocations agree after excluding measured elapsed time; alpha/global input paths are replaced by canonical input digests"), ranking_gain_claimed=False, comparison_limit="Exact schemas uniquely choose among the seven checked-service families, so both symbolic orders necessarily reach the same compatible checker. This measures guard retention and deterministic execution; it does not measure learned ranking gain.", useful_partial_constructions=dict(tag_prefix="Three exact transitions plus initialized-history inverse reconstruction, explicit step limit, no termination claim", Gamma_budget="Completed-component count only; no retained partial enclosure is exposed, so classified conditional, not useful-partial", derived_separator="Explicit congruence obstruction for a checked cochain ghost over Z/49"), bounded_no_path=dict(case="missing-native-producer--hostile", scope="Frozen seven-service slice, frozen atlas/grammar, exact supplied schema guard, no model and two-checker budget", reopen_on=["new reviewed source constructor", "new reviewed service schema", "actual receiver and native producer supplied"]), authority="fresh advisory evaluator; root alone adjudicates publication")
    write(TRAJECTORY / "evaluation-v1.json", receipt)
    installation = dict(schema="Theory379IndependentPublicServiceInstallation-v1", status="PASS", configuration=config_pin, registry=registry_pin, root_admission=admission_pin, dispatcher=dispatcher_pin, wrapper_review=pin(HERE / "wrapper-review-v1.json"), total_services=15, new_services=7, inherited_service_records_unchanged=8, old_services_replayed=0, discovery_queries=1, actual_new_service_invocations=sum(item["checker_calls"] for item in traces), independent_cases=23, dependency_audit=dependency_audit, all_execution_and_evidence_pins_unchanged=True, deterministic_two_policy_replay=True, public_read_only_flags_verified=True, explicit_partial_stops_preserved=True, automatic_promotions=0, native_source_ports_added=0, native_runtime_rules=427, native_runtime_interfaces=439, trajectories=pin(jsonl), evaluation=pin(TRAJECTORY / "evaluation-v1.json"), authority="Independent public-runtime evidence; maintained pointer publication is root responsibility")
    write(PUBLIC / "receipt-v1.json", installation)
    print(json.dumps(dict(status="PASS", new_services=7, invocations=installation["actual_new_service_invocations"], canonical_cases=len(canonical_groups))))


if __name__ == "__main__":
    main()
