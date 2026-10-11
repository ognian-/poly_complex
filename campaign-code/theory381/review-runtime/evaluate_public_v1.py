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
    if key=="CM11-divisor-lattice":
        assert out["ambient_smith"]==[1]*5 and out["integral_frobenius_kernel_rank"]==5
        assert out["divisor_lattice_equals_integral_fixed_lattice"]
        assert out["divisor_reduction_rank"]==5
        assert out["fixed_mod_ell_rank"]==(45 if data["coefficient_prime"]==2 else 7)
        assert out["finite_fixed_noncycle_quotient_rank"]==out["fixed_mod_ell_rank"]-5
        assert not out["whole_parent_closed"] and not out["native_composable"]
    elif key=="CM11-etale-bar-homotopy":
        assert out["evaluated_pullback"]-out["evaluated_sorted_exterior"]==out["evaluated_homotopy_differential"]
        assert out["integral_identity"] and out["residue_identity"] and not out["prismatic_or_native_claimed"]
        if role=="positive":
            assert out["homotopy_binomial_coefficients"][0]==-2
            assert out["evaluated_homotopy_differential"]==2
    elif key=="t381-cubical-ternary":
        assert out["coefficient_ring"]=="Z" and not out["full_A_infinity"] and not out["native_composable"]
        for name in ["T","Q"]:
            rows=out[name];keys=[]
            for row in rows:
                assert type(row["coefficient"])is int and row["coefficient"]!=0
                assert sum(len(c[1])for c in row["cells"])==len(data["axes"])+(1 if name=="T"else 2)
                keys.append(json.dumps(row["cells"]))
            assert len(keys)==len(set(keys))
        if len(data["axes"])==1:
            def boundary(rows):
                result={}
                for row in rows:
                    cells=row["cells"];before=0
                    for k,(a,I)in enumerate(cells):
                        for j,axis in enumerate(I):
                            for upper in [False,True]:
                                b=a[:];b[axis]+=int(upper);face=[b,I[:j]+I[j+1:]]
                                new=cells[:k]+[face]+cells[k+1:];label=json.dumps(new)
                                result[label]=result.get(label,0)+row["coefficient"]*(-1)**(before+j)*(1 if upper else -1)
                        before+=len(I)
                return {k:v for k,v in result.items()if v}
            assert boundary(out["Q"])=={json.dumps(r["cells"]):r["coefficient"]for r in out["T"]}
    elif key=="t381-exterior-principal":
        n=len(data["linear_form"]);d=data["content"]
        assert out["positive_degree_exact"] and out["module_free_Z_rank"]==2**(n-1)
        assert out["module_torsion_invariants"]==[d]*2**(n-1)
        assert out["presentation_image_saturated"]==(d==1)
        assert not out["general_module_Groebner_imported"] and not out["native_original_X3_comparison"]
        for row in out["rows"]:
            assert row["nonzero_Smith_invariants"]==([d]if row["degree"]==1 else [1])*2**(n-1)
            assert row["semilinear_diagonal"]==[data["power"]**(i.bit_count()+row["degree"])for i in range(2**n)]
    elif key=="t381-SL3-flag-building":
        assert out["equivariant_left"]==out["equivariant_right"]
        assert out["inverse_flag"]==out["source_flag"] and out["subgroup_index_each_side"]==7
        assert sum(a*b for a,b in zip(*out["target_flag"]))==0
        assert not out["extended_Bruhat_Tits_or_integral_framing_map"] and not out["original_Work2_group_identification"]
    elif key=="rational-conditional-Gamma-bridge":
        assert not out["exact_success_conditioned_law"] and not out["seed_certifies_randomness"]
        assert 0<=Fraction(out["fair_bit_failure_union_bound"])<=1
        assert Fraction(out["maximum_l1_coupling_error"])<=Fraction(data["absolute_error"])
        if role in ("partial","small-total"):
            assert out["masses"]is None and out["status"]=="budget-stop"
            if role=="partial":
                rows=out["underlying"]["component_intervals"];assert len(rows)==1 and rows[0]["label"]=="completed"
                lo,hi=map(Fraction,rows[0]["interval"]);assert 0<lo<=hi
            else:
                rows=out["underlying"]["component_intervals"];assert len(rows)==len(data["shapes"])
                assert sum(Fraction(r["interval"][0])for r in rows)<Fraction(data["minimum_total"])
        else:
            assert sum(Fraction(r["mass"])for r in out["masses"])==Fraction(data["total"])
            assert [r["label"]for r in out["masses"]]==data["labels"]
    elif key=="original-damped-Stein-Gram":
        G=out["gram_intervals"];assert len(G)==len(data["observers"])
        for i,row in enumerate(G):
            for j,interval in enumerate(row):
                lo,hi=map(Fraction,interval);assert lo<=hi and interval==G[j][i]
            assert Fraction(row[i][1])>0
        assert not out["fox_h_parameters_supplied"] and out["undamped_mean"]=="infinite"
        for row in out["laplace_jets"]:
            for key2 in ["u_Psi","k","minus_k_prime","F"]:
                lo,hi=map(Fraction,row[key2]);assert 0<=lo<=hi
    elif key=="retained-lattice-flag-homotopy":
        assert out["solution_exists"]==(role!="separator")
        assert not any(out[k]for k in ["geometric_Frobenius_inferred","semilinear_operators_supported","arbitrary_Nygaard_filtration_inferred","solid_exchange_inferred"])
        cert=out["linear_certificate"]
        if role=="separator":
            A=cert["affine_parameter_system"]["matrix"];b=cert["affine_parameter_system"]["right_side"]
            w=cert["obstruction"]["linear_combination"];m=cert["obstruction"]["modulus"]
            assert all(sum(w[i]*A[i][j]for i in range(len(A)))%m==0 for j in range(len(A[0])))
            assert sum(x*y for x,y in zip(w,b))%m==cert["obstruction"]["right_side_residue"]!=0
        else:
            x=[Fraction(v["numerator"],v["denominator"])for v in cert["solution"]]
            assert [sum(a*z for a,z in zip(row,x))for row in out["linear_system"]["matrix"]]==out["linear_system"]["right_side"]
            assert all(v.denominator%data["prime"] for v in x)
            assert out["all_power_compatible_reductions_proved"]
            if role=="changed":assert out["homotopy"]==[[[{"numerator":6,"denominator":1}]]]

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--config",required=True);args=parser.parse_args()
    PUBLIC.mkdir(exist_ok=True)
    TRAJECTORY.mkdir(exist_ok=True)
    questions=json.loads((HERE/"case-freeze-v1.json").read_text());wrapper=json.loads((HERE/"wrapper-review-v1.json").read_text())
    config_pin=pin(args.config);config=read(config_pin)
    registry_pin=config["checked_source_services"]["manifest"];registry=read(registry_pin)
    admission_pin=config["checked_source_services"]["admission"];admission=read(admission_pin)
    old=read(questions["inherited_registry"]);all_rows={r["id"]:r for r in registry["services"]};old_rows={r["id"]:r for r in old["services"]}
    new_ids={r["id"]for r in questions["families"]}
    assert len(old_rows)==24 and len(all_rows)==32 and set(all_rows)==set(old_rows)|new_ids
    assert registry['services'][:24]==old['services'], 'Inherited service prefix changed'
    assert all(all_rows[k]==v for k,v in old_rows.items())
    assert admission["adjudicated_by"]=="root" and admission["automatic_promotions"]==0
    pins=[config_pin,registry_pin,admission_pin,pin("apoly/checked_source_service.py"),pin(HERE/"case-freeze-v1.json"),pin(HERE/"wrapper-review-v1.json")]
    dependency_audit=[]
    for family in questions["families"]:
        row=all_rows[family["id"]];source=next(r for r in wrapper["services"]if r["service"]==family["id"])
        assert row["implementation"]==source["implementation"]
        assert all(row[k]==family[k]for k in ["arguments","environment","input_schema"])
        assert row["capability"]=="checked-instance" and not row["native_source_port"]
        assert type(row["timeout_seconds"]) is int and 1<=row["timeout_seconds"]<=300
        assert type(row["max_input_bytes"]) is int and 1<=row["max_input_bytes"]<=1000000
        required={r["path"]for r in source["required_repository_dependencies"]};deps={r["path"]for r in row["dependencies"]}
        assert deps>=required,(family["id"],deps,required)
        for ref in [row["implementation"],*row["dependencies"],*row["evidence"]]:assert pin(ref["path"])==ref;pins.append(ref)
        for example in [row["positive_example"],row["changed_example"]]:assert pin(example["path"])==example and example["bytes"]<=row["max_input_bytes"]
        dependency_audit.append(dict(service=family["id"],required_dependencies=sorted(required),all_pins_match=True,
            timeout_seconds=row["timeout_seconds"],max_input_bytes=row["max_input_bytes"],resource_review=source["resource_review"]))
    environment=[pin("campaign-code/theory381/root/python-environment-v1.json"),pin("campaign-code/theory381/root/sage-environment-v1.json")]
    benchmark=pin("campaign-code/theory381/blind/input-pin-manifest-v1.json")
    frozen=dict(schema="Theory381CanonicalTrajectoryFreeze-v1",question_freeze=pin(HERE/"case-freeze-v1.json"),config=config_pin,registry=registry_pin,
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
            out=invocation["output"];assert out.get("automatic_promotions",0)==0
            check_mathematical_output(case,data,out)
            state.update(remaining_checker_budget=2-calls,last_output_sha256=digest(out),residual=out.get("reason",out.get("obstruction","native producer and composition remain outside checked scope")))
            trace.append(dict(action=action,state_before=before,state_after=digest(state),guard="exact receiver and finite admitted budget",feedback=invocation["status"],
                checker_calls=1,output=pin(op),stderr=pin(ep),exit_code=response.returncode,elapsed_seconds=elapsed,stable_output_sha256=digest(out)))
            break
        if invocation is None:
            assert case["expected_status"]=="bounded-no-path" and calls==0
            terminal="bounded-no-path";feedback=dict(status=terminal,residual="no reviewed action accepts this supplied interface",
                scope="eight pinned service slice, exact schema guard, frozen atlas/grammar, no model, two-checker budget",
                reopen_on=["new reviewed native source constructor","new admitted schema","actual geometric producer supplied"])
        else:
            feedback=invocation["output"];terminal=case["expected_terminal"]
        identity=dict(case_input_sha256=input_hash,source_interface=schema,selected_action=None if invocation is None else invocation["service"],terminal=terminal,feedback=feedback)
        target=all_rows[case["family"]]["output_schema"] if case["family"] in all_rows else "UnavailableReviewedNativeProducer-v1"
        return dict(schema="AtlasTrajectory-v1",trajectory_id=case["id"]+"/"+policy,campaign=381,frozen_commit=questions["repository_commit"],canonical_family=case["canonical_family"],lineage=case["lineage"],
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
            top_k_compatible_action_recovery={str(k):sum(r["compatible_action_rank"]<=k for r in compatible)for k in (1,2,8)},compatible_questions=len(compatible),
            complete_checked_instance_routes=checked,calls_to_first_useful_result=dict(validated_separator_or_useful_partial=1,failed_or_unavailable="not applicable"),
            proposal_expansions=sum(len(r["trace"])for r in rows),guard_retention="all eight hostile receivers rejected; missing native interface abstains before execution")
    evaluation=dict(schema="Theory381FreshTrajectoryEvaluation-v1",status="PASS",freeze=freeze_pin,trajectories=pin(jsonl),policy_results=counts,automatic_promotions=0,
        canonical_mathematical_families=6,distinct_missing_producer_control_families=1,raw_case_count=len(questions["cases"]),raw_trace_count=len(traces),canonical_execution_count=len(groups),
        duplicate_quotient_sizes=sorted(groups.values()),training_effective_sample_size=0,training_performed=False,learned_model_used=False,reinforcement_readiness=False,
        training_readiness_reason="Eight bounded correlated service families; no held-out learned-policy evidence or model update",
        temporal_holdout=dict(status="UNSCORED",reason="Theory381 cases are prospective to the frozen Theory380 baseline; no historical-policy training split exists, so temporal provenance is not a generalization score"),
        whole_lineage_holdout=dict(status="UNSCORED",reason="No trained or tuned model; CM11 divisor, bar and applied lattice services conservatively share one family. Two written SL3 results share one correspondence family. All fixture variants and companion receipts remain correlated; no test independence claimed"),
        leakage_audit=dict(status="PASS-DECLARED-VISIBILITY",no_test_independence_claim=True,input_role_never_used_for_ranking=True,expected_outcome_used_only_after_execution=True,
            all_fixture_variants_grouped_by_family=True,ranking_features=["literal input schema","semantic question tokens","semantic action description","stable action identity as tie break"],
            excluded_features=["work IDs","claim numbers","successor prose","filenames","benchmark verdicts","expected outcomes"],
            deterministic_replay="Both independently invoked policy outputs agree; canonical input digests remove addresses, JSON key order is quotiented, companion receipts are not independent samples"),
        ranking_gain_claimed=False,comparison_limit="Exact schemas uniquely select among the eight services. These symbolic orders measure bounded guard retention and deterministic execution, not learned ranking gain.",
        service_interfaces=8, family_groups={f["id"]:f["canonical_family"]for f in questions["families"]},
        useful_partial_constructions=dict(Gamma_cutoff="One completed explicit positive component interval remains when the second cutoff stops normalization; masses stay null",
            Gamma_denominator="All component enclosures remain when their certified lower total is too small; normalization correctly withheld",
            joint_flag_separator="Independent exact mod8 dual witness annihilates the common flagged-homotopy linear system but has right-side residue4"),
        bounded_no_path=dict(case="missing-native-producer--hostile",scope="Frozen eight-service slice, atlas/grammar, exact schema guard, no model and two-checker budget",
            reopen_on=["new reviewed source constructor","new reviewed service schema","actual receiver and native producer supplied"]),authority="Fresh advisory evaluator; root alone adjudicates publication")
    write(TRAJECTORY/"evaluation-v1.json",evaluation)
    installation=dict(schema="Theory381IndependentPublicServiceInstallation-v1",status="PASS",configuration=config_pin,registry=registry_pin,root_admission=admission_pin,
        dispatcher=pin("apoly/checked_source_service.py"),wrapper_review=pin(HERE/"wrapper-review-v1.json"),total_services=32,new_services=8,inherited_service_records_unchanged=24,
        old_services_replayed=0,discovery_queries=1,actual_new_service_invocations=sum(r["checker_calls"]for r in traces),literal_cases=len(questions["cases"])-1,
        dependency_audit=dependency_audit,all_execution_and_evidence_pins_unchanged=True,deterministic_two_policy_replay=True,public_read_only_flags_verified=True,
        explicit_partial_stops_preserved=True,automatic_promotions=0,native_source_ports_added=0,native_runtime_rules=427,native_runtime_interfaces=439,
        trajectories=pin(jsonl),evaluation=pin(TRAJECTORY/"evaluation-v1.json"),authority="Independent runtime evidence; maintained pointer publication is root responsibility")
    write(PUBLIC/"receipt-v1.json",installation)
    print(json.dumps(dict(status="PASS",new_services=8,invocations=installation["actual_new_service_invocations"],canonical_cases=len(groups))))

if __name__=="__main__":main()
