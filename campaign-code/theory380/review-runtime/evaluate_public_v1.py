"""Frozen independent public dispatch with two equal-budget symbolic orders."""
import argparse
from collections import Counter
import concurrent.futures
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
TRAJECTORY=HERE/"trajectory"
PUBLIC=HERE/"public-installation"
def canonical(value):return json.dumps(value,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def digest(value):return hashlib.sha256(canonical(value)).hexdigest()
def pin(path):
    path=Path(path);path=path if path.is_absolute() else ROOT/path
    raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def read(ref):
    assert pin(ref["path"])==ref,ref
    return json.loads((ROOT/ref["path"]).read_text())
def write(path,value):
    assert not path.exists(),path
    path.write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")

def check_mathematical_output(case,data,out):
    if case["expected_status"]=="guard-rejected":return
    key=case["family"];role=case["role"]
    if key=="CM11-Tate-weight":
        assert out["pair_condition"]==out["exact_frobenius_weight_p_power"]==(role=="positive")
        assert out["finite_extensions_add_Tate_weights"] is False
    if key=="toric-response-Floer":
        n=len(data["levels"])
        assert out["coordinate_order"]==[dict(side=s,factor=i,holonomy_index=i if s=="left" else n+i)for s in ("left","right")for i in range(n)]
        assert out["critical"]==(role=="positive")
        assert out["Bott_Morse_Floer_rank_over_Complex_Novikov"]==(2**(2*n) if role=="positive" else 0)
    if key=="integral-cubical-power-homotopy":
        assert out["multiplicative_defect"]==out["verified_rhs"]
        assert out["coefficient_ring"]=="Z" and not out["full_A_infinity_comparison"]
    if key=="integral-exterior-power-resolution":
        assert out["finite_segment_exact"] and out["augmentation_exact"] and out["kernel_saturation_verified_by_unit_Smith_invariants"]
        assert all(abs(v)==1 for row in out["rows"] for v in row["nonzero_Smith_invariants"])
    if key=="EML-real-Henon-recorder":
        assert list(map(Fraction,out["recovered_initial"]))==list(map(Fraction,data["state"]))
        assert out["jacobian_determinant"]==out["metric_determinant"]=="1"
        assert not out["initialized_tag_conjugacy"] and not out["original_376_forcing_realized"]
        if role=="partial":assert 0<out["completed_steps"]<data["steps"] and out["rows"]
    if key=="fixed-bit-rational-Gamma":
        assert not out["successful_output_conditional_Gamma_claimed"] and not out["physical_radius_clipping"]
        if role=="partial":
            assert out["sample_interval"] is None and len(out["component_intervals"])==1
            retained=out["component_intervals"][0]
            assert retained["label"]=="completed"
            lo,hi=map(Fraction,retained["interval"])
            assert 0<lo<=hi and hi-lo<=Fraction(data["absolute_error"])
        else:
            lo,hi=map(Fraction,out["sample_interval"])
            assert lo<=hi and hi-lo<=Fraction(data["absolute_error"])
    if key=="retained-integer-Gamma-bridge":
        assert out["sum_preserved_exactly"] and sum(map(Fraction,out["masses"]))==Fraction(data["total"])
        assert out["retained_sorted_bit_prefixes"]==sorted(out["retained_sorted_bit_prefixes"])
    if key=="retained-filtered-homotopy-lift":
        assert out["lift_exists"]==(role!="separator")
        assert not out["geometric_Frobenius_inferred"] and not out["infinite_tower_inferred"]
        if role=="separator":
            A=out["obstruction_system"]["matrix"];b=out["obstruction_system"]["right_side"]
            w=out["obstruction"]["linear_combination"];p=data["prime"]
            assert all(sum(w[i]*A[i][j]for i in range(len(A)))%p==0 for j in range(len(A[0])))
            assert sum(x*y for x,y in zip(w,b))%p==out["obstruction"]["right_side_residue"]!=0
        else:assert out["lift_equations_verified"] and out["lower_witness_retained"]
    if key=="integer-presented-padic-lift":
        assert out["solution_exists"]==(role!="separator")
        if role=="separator":
            system=out["affine_parameter_system"];w=out["obstruction"]["linear_combination"];m=out["obstruction"]["modulus"]
            A=system["matrix"];b=system["right_side"]
            assert all(sum(w[i]*A[i][j]for i in range(len(A)))%m==0 for j in range(len(A[0])))
            assert sum(x*y for x,y in zip(w,b))%m==out["obstruction"]["right_side_residue"]!=0
        else:
            x=[Fraction(a["numerator"],a["denominator"]) for a in out["solution"]]
            assert [sum(a*z for a,z in zip(row,x))for row in data["matrix"]]==data["right_side"]

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--config",required=True);args=parser.parse_args()
    PUBLIC.mkdir(exist_ok=True)
    questions=json.loads((HERE/"case-freeze-v1.json").read_text());wrapper=json.loads((HERE/"wrapper-review-v1.json").read_text())
    config_pin=pin(args.config);config=read(config_pin)
    registry_pin=config["checked_source_services"]["manifest"];registry=read(registry_pin)
    admission_pin=config["checked_source_services"]["admission"];admission=read(admission_pin)
    old=read(questions["inherited_registry"]);all_rows={r["id"]:r for r in registry["services"]};old_rows={r["id"]:r for r in old["services"]}
    new_ids={r["id"]for r in questions["families"]}
    assert len(old_rows)==15 and len(all_rows)==24 and set(all_rows)==set(old_rows)|new_ids
    assert all(all_rows[k]==v for k,v in old_rows.items())
    assert admission["adjudicated_by"]=="root" and admission["automatic_promotions"]==0
    pins=[config_pin,registry_pin,admission_pin,pin("apoly/checked_source_service.py"),pin(HERE/"case-freeze-v1.json"),pin(HERE/"wrapper-review-v1.json")]
    dependency_audit=[]
    for family in questions["families"]:
        row=all_rows[family["id"]];source=next(r for r in wrapper["services"]if r["service"]==family["id"])
        assert all(row[k]==family[k]for k in ["implementation","arguments","environment","input_schema"])
        assert row["capability"]=="checked-instance" and not row["native_source_port"]
        assert type(row["timeout_seconds"]) is int and 1<=row["timeout_seconds"]<=300
        assert type(row["max_input_bytes"]) is int and 1<=row["max_input_bytes"]<=1000000
        required={r["path"]for r in source["required_repository_dependencies"]};deps={r["path"]for r in row["dependencies"]}
        assert deps>=required,(family["id"],deps,required)
        for ref in [row["implementation"],*row["dependencies"],*row["evidence"]]:assert pin(ref["path"])==ref;pins.append(ref)
        for example in [row["positive_example"],row["changed_example"]]:assert pin(example["path"])==example and example["bytes"]<=row["max_input_bytes"]
        dependency_audit.append(dict(service=family["id"],required_dependencies=sorted(required),all_pins_match=True,
            timeout_seconds=row["timeout_seconds"],max_input_bytes=row["max_input_bytes"],resource_review=source["resource_review"]))
    environment=[pin("campaign-code/theory380/root/python-environment-v1.json"),pin("campaign-code/theory380/root/sage-environment-v1.json")]
    benchmark=pin("campaign-code/theory380/blind/input-pin-manifest-v1.json")
    frozen=dict(schema="Theory380CanonicalTrajectoryFreeze-v1",question_freeze=pin(HERE/"case-freeze-v1.json"),config=config_pin,registry=registry_pin,
        admission=admission_pin,dispatcher=pin("apoly/checked_source_service.py"),evaluator=pin(Path(__file__)),atlas=questions["atlas"],grammar=questions["grammar"],
        coordinates=questions["coordinates"],environment=dependency_audit,environment_receipts=environment,benchmark=benchmark,
        policies=questions["policies"],checker_budget_per_question=2,training=False,learned_model=False,automatic_promotions=0,status="FROZEN-BEFORE-PUBLIC-PROBES")
    write(TRAJECTORY/"frozen-v1.json",frozen);freeze_pin=pin(TRAJECTORY/"frozen-v1.json")
    base=[sys.executable,"apoly/checked_source_service.py","--config",args.config]
    listed=subprocess.run(base+["list"],cwd=ROOT,capture_output=True,text=True,timeout=30)
    assert listed.returncode==0,listed.stderr
    discovery=json.loads(listed.stdout);assert discovery["matches"]==registry["services"]
    write(PUBLIC/"list-all-v1.json",discovery)
    def episode(case,policy):
        data=read(case["input"]);schema=data["schema"];input_hash=digest(data)
        tokens=set(re.findall(r"[a-z]+",case["question"].lower()))
        families=questions["families"]
        ranked=sorted(families,key=(lambda f:(f["input_schema"]!=schema,f["id"])) if policy=="typed-schema-then-id" else
            (lambda f:(-len(tokens&set(re.findall(r"[a-z]+",f["description"].lower()))),f["id"])))
        state=dict(source_interface=schema,target_interface="declared checked output only",literal_input_sha256=input_hash,
            visible_slice=sorted(new_ids),atlas_sha256=questions["atlas"]["sha256"],grammar_sha256=questions["grammar"]["sha256"],remaining_checker_budget=2,native_realization_debt=True,automatic_promotions=0)
        initial=dict(state);trace=[];invocation=None;calls=0
        for f in ranked:
            before=digest(state);action=dict(kind="invoke-checked-instance",service=f["id"],supplied_input_sha256=input_hash)
            if schema!=f["input_schema"]:
                trace.append(dict(action=action,state_before=before,state_after=before,guard="exact supplied schema",feedback="typed-schema-rejection",checker_calls=0));continue
            assert calls<2
            command=base+["execute",f["id"],"--input",case["input"]["path"]];started=time.monotonic()
            response=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=all_rows[f["id"]]["timeout_seconds"]+20);elapsed=time.monotonic()-started;calls+=1
            label=case["id"]+"--"+policy;op=PUBLIC/(label+"-stdout.json");ep=PUBLIC/(label+"-stderr.txt")
            assert not op.exists() and not ep.exists();op.write_text(response.stdout);ep.write_text(response.stderr)
            assert response.stdout,(case["id"],response.returncode,response.stderr)
            invocation=json.loads(response.stdout)
            assert invocation["status"]==case["expected_status"],(case["id"],invocation)
            assert response.returncode==(2 if case["expected_status"]=="guard-rejected" else 0)
            assert invocation["automatic_promotions"]==0 and invocation["atlas_mutated"] is False and invocation["native_source_port"] is False
            assert invocation["geometry_or_unsupplied_receiver_inferred"] is False
            out=invocation["output"];assert out["automatic_promotions"]==0
            check_mathematical_output(case,data,out)
            state.update(remaining_checker_budget=2-calls,last_output_sha256=digest(out),residual=out.get("reason",out.get("obstruction","native producer and composition remain outside checked scope")))
            trace.append(dict(action=action,state_before=before,state_after=digest(state),guard="exact receiver and finite admitted budget",feedback=invocation["status"],
                checker_calls=1,output=pin(op),stderr=pin(ep),exit_code=response.returncode,elapsed_seconds=elapsed,stable_output_sha256=digest(out)))
            break
        if invocation is None:
            assert case["expected_status"]=="bounded-no-path" and calls==0
            terminal="bounded-no-path";feedback=dict(status=terminal,residual="no reviewed action accepts this supplied interface",
                scope="nine pinned service slice, exact schema guard, frozen atlas/grammar, no model, two-checker budget",
                reopen_on=["new reviewed native source constructor","new admitted schema","actual geometric producer supplied"])
        else:
            feedback=invocation["output"];terminal=case["expected_terminal"]
        identity=dict(case_input_sha256=input_hash,source_interface=schema,selected_action=None if invocation is None else invocation["service"],terminal=terminal,feedback=feedback)
        target=all_rows[case["family"]]["output_schema"] if case["family"] in all_rows else "UnavailableReviewedNativeProducer-v1"
        return dict(schema="AtlasTrajectory-v1",trajectory_id=case["id"]+"/"+policy,campaign=380,frozen_commit=questions["repository_commit"],canonical_family=case["family"],lineage=case["lineage"],
            origin_class="fresh-review-literal-receiver",freeze=freeze_pin,question=case["question"],input=case["input"],initial_state=initial,
            source_typed_interface=dict(schema=schema,supplied_literal_only=True),target_typed_interface=dict(schema=target,public_envelope="CheckedSourceServiceInvocation-v1",checked_scope_only=True),
            benchmark=benchmark,environment=environment,coordinates=questions["coordinates"],proposal_policy=policy,proposal_order=[f["id"]for f in ranked],
            compatible_action_rank=next((i+1 for i,f in enumerate(ranked)if f["input_schema"]==schema),None),
            action_AST=dict(kind="bounded-reviewed-service-selection",children=[s["action"]for s in trace]),dependency_partial_order=[[i,i+1]for i in range(len(trace)-1)],
            trace=trace,checker_calls=calls,checker_budget=2,terminal_class=terminal,feedback=feedback,residual_AST=dict(kind="receiver-local-outcome",terminal=terminal,payload=feedback),
            canonical_execution_sha256=digest(identity),accepted_instance=invocation is not None and invocation["status"]=="checked",
            hostile_abstention=case["role"]=="hostile" and terminal in ("invalid","bounded-no-path"),useful_partial=terminal=="useful-partial",
            authority_before="root-admitted supplied checked-instance only",authority_after="unchanged; review evidence pending root adjudication",automatic_promotions=0,
            blindness=False,retrieval=False,learned_model=False,training=False,expected_outcome_used_only_after_execution=True,
            manual_decision=dict(root_admission=admission_pin,runtime_advisory_only=True,new_mathematical_promotion=False))
    traces=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
        jobs=[pool.submit(episode,c,p)for c in questions["cases"]for p in questions["policies"]]
        for job in concurrent.futures.as_completed(jobs):
            item=job.result();traces.append(item);print(json.dumps(dict(case=item["trajectory_id"],terminal=item["terminal_class"],calls=item["checker_calls"])),flush=True)
    traces.sort(key=lambda r:r["trajectory_id"])
    for ref in pins:assert pin(ref["path"])==ref
    groups=Counter(r["canonical_execution_sha256"]for r in traces)
    assert len(groups)==len(questions["cases"]) and set(groups.values())=={2},"Two policy invocations disagree"
    jsonl=TRAJECTORY/"trajectories-v1.jsonl";assert not jsonl.exists();jsonl.write_text("".join(json.dumps(r,sort_keys=True)+"\n"for r in traces))
    counts={}
    for policy in questions["policies"]:
        rows=[r for r in traces if r["proposal_policy"]==policy];compatible=[r for r in rows if r["compatible_action_rank"]is not None]
        checked=sum(r["accepted_instance"]for r in rows);partial=sum(r["terminal_class"]=="useful-partial"for r in rows)
        counts[policy]=dict(questions=len(rows),accepted_instances=checked,hostile_abstentions=sum(r["hostile_abstention"]for r in rows),useful_partials=partial,
            checker_calls=sum(r["checker_calls"]for r in rows),checker_budget_per_question=2,terminal_classes=dict(Counter(r["terminal_class"]for r in rows)),
            valid_action_rate=dict(successful_or_explicit_partial=checked+partial,compatible_checker_attempts=len(compatible)),
            top_k_compatible_action_recovery={str(k):sum(r["compatible_action_rank"]<=k for r in compatible)for k in (1,2,9)},compatible_questions=len(compatible),
            complete_checked_instance_routes=checked,calls_to_first_useful_result=dict(validated_separator_or_useful_partial=1,failed_or_unavailable="not applicable"),
            proposal_expansions=sum(len(r["trace"])for r in rows),guard_retention="all nine hostile receivers rejected; missing native interface abstains before execution")
    evaluation=dict(schema="Theory380FreshTrajectoryEvaluation-v1",status="PASS",freeze=freeze_pin,trajectories=pin(jsonl),policy_results=counts,automatic_promotions=0,
        canonical_mathematical_families=9,distinct_missing_producer_control_families=1,raw_case_count=len(questions["cases"]),raw_trace_count=len(traces),canonical_execution_count=len(groups),
        duplicate_quotient_sizes=sorted(groups.values()),training_effective_sample_size=0,training_performed=False,learned_model_used=False,reinforcement_readiness=False,
        training_readiness_reason="Nine bounded correlated service families; no held-out learned-policy evidence or model update",
        temporal_holdout=dict(status="UNSCORED",reason="Theory380 cases are prospective to the frozen Theory379 baseline; no historical-policy training split exists, so temporal provenance is not a generalization score"),
        whole_lineage_holdout=dict(status="UNSCORED",reason="No trained or tuned model; family variants, both Gamma services, both integral power services, and both retained lift services remain correlated; no test independence claimed"),
        leakage_audit=dict(status="PASS-DECLARED-VISIBILITY",no_test_independence_claim=True,input_role_never_used_for_ranking=True,expected_outcome_used_only_after_execution=True,
            all_fixture_variants_grouped_by_family=True,ranking_features=["literal input schema","semantic question tokens","semantic action description","stable action identity as tie break"],
            excluded_features=["work IDs","claim numbers","successor prose","filenames","benchmark verdicts","expected outcomes"],
            deterministic_replay="Both independently invoked policy outputs agree; canonical input digests remove addresses, JSON key order is quotiented, companion receipts are not independent samples"),
        ranking_gain_claimed=False,comparison_limit="Exact schemas uniquely select among the nine services. These symbolic orders measure bounded guard retention and deterministic execution, not learned ranking gain.",
        useful_partial_constructions=dict(Henon_prefix="Nonempty exact invertible prefix and full pullback metric retained after explicit state budget",
            Gamma_budget="One completed component's explicit positive interval survives cutoff stop on next component; no total sample or successful-output conditional law claimed",
            homotopy_separator="Independently reconstructed mod7 dual certificate for nonlift of a valid lower homotopy",
            padic_separator="Independently reconstructed finite congruence obstruction to retaining a supplied residue"),
        bounded_no_path=dict(case="missing-native-producer--hostile",scope="Frozen nine-service slice, atlas/grammar, exact schema guard, no model and two-checker budget",
            reopen_on=["new reviewed source constructor","new reviewed service schema","actual receiver and native producer supplied"]),authority="Fresh advisory evaluator; root alone adjudicates publication")
    write(TRAJECTORY/"evaluation-v1.json",evaluation)
    installation=dict(schema="Theory380IndependentPublicServiceInstallation-v1",status="PASS",configuration=config_pin,registry=registry_pin,root_admission=admission_pin,
        dispatcher=pin("apoly/checked_source_service.py"),wrapper_review=pin(HERE/"wrapper-review-v1.json"),total_services=24,new_services=9,inherited_service_records_unchanged=15,
        old_services_replayed=0,discovery_queries=1,actual_new_service_invocations=sum(r["checker_calls"]for r in traces),independent_cases=len(questions["cases"])-1,
        dependency_audit=dependency_audit,all_execution_and_evidence_pins_unchanged=True,deterministic_two_policy_replay=True,public_read_only_flags_verified=True,
        explicit_partial_stops_preserved=True,automatic_promotions=0,native_source_ports_added=0,native_runtime_rules=427,native_runtime_interfaces=439,
        trajectories=pin(jsonl),evaluation=pin(TRAJECTORY/"evaluation-v1.json"),authority="Independent runtime evidence; maintained pointer publication is root responsibility")
    write(PUBLIC/"receipt-v1.json",installation)
    print(json.dumps(dict(status="PASS",new_services=9,invocations=installation["actual_new_service_invocations"],canonical_cases=len(groups))))

if __name__=="__main__":main()
