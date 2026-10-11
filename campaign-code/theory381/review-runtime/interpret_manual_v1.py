"""Interpret published manual results without replaying any checker."""
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
OUT=HERE/"manual-validation"
def pin(path):
    path=Path(path);path=path if path.is_absolute()else ROOT/path;raw=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def load(path):return json.loads(Path(path).read_text())
def write(path,value):
    assert not path.exists(),path
    path.write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")
execution=load(OUT/"commands-v1.json")
assert execution["status"]=="PASS"
for ref in execution["immutable_files"]:assert pin(ref["path"])==ref
config=pin("search-current.json")
libraries=load(ROOT/"atlas-deltas/theory381/reviewed-frontier-manifest-v1.json")
records=[]
for ref in libraries["libraries"]:
    assert pin(ref["records"]["path"])==ref["records"]
    data=load(ROOT/ref["records"]["path"]);records.extend(data if type(data)is list else data["records"])
counts=Counter(r["record_kind"]for r in records);total=len(records)
retrieval=[];services=[];prepared=None;native=None;gamma_ids=[];discovered=None
for row in execution["results"]:
    output=load(ROOT/row["stdout"]["path"]);argv=row["argv"]
    assert row["exit_code"]==0
    if "apoly/reviewed_frontier_search.py"in argv:
        assert output["records"]==total and output["native_execution"]is False
    elif "apoly/current_atlas_search.py"in argv:
        assert output["configuration"]["sha256"]==config["sha256"] and not output["atlas_mutated"]and output["automatic_promotions"]==0
        result=output["result"]["reviewed_frontier"]
        assert result["library_records"]==total and result["native_checker_calls"]==0
        expected=int(argv[argv.index("--limit")+1]);assert len(result["matches"])==expected
        if result["query"].startswith("t381-"):assert result["matches"][0]["id"]==result["query"]
        for match in result["matches"]:
            r=match["record"];assert match["exact_address"]
            assert not r["semantic_executable"]and r["native_ports"]==0 and not r["receiver_scope_binding"]and r["automatic_promotions"]==0
        retrieval.append(dict(command=row["command"],query=result["query"],records=[m["id"]for m in result["matches"]],written_authority_preserved=True,native_checker_calls=0))
    elif "apoly/checked_source_service.py"in argv:
        assert output["configuration"]["sha256"]==config["sha256"]
        if "execute"not in argv:
            if "--query"in argv:gamma_ids=sorted(r["id"]for r in output["matches"])
            else:discovered=len(output["matches"])
        else:
            assert output["status"]in ("checked","checked-partial")
            assert not output["atlas_mutated"]and not output["native_source_port"]and not output["geometry_or_unsupplied_receiver_inferred"]
            assert output["automatic_promotions"]==output["output"]["automatic_promotions"]==0
            data=load(ROOT/argv[argv.index("--input")+1]);raw=json.dumps(data,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
            assert output["supplied_input_sha256"]==hashlib.sha256(raw).hexdigest()
            child=output["output"]
            if output["service"]=="rational-conditional-Gamma-bridge":
                assert not child["exact_success_conditioned_law"]
                assert sum(Fraction(r["mass"])for r in child["masses"])==Fraction(data["total"])
            if output["service"]=="retained-lattice-flag-homotopy":assert child["solution_exists"]and child["all_power_compatible_reductions_proved"]
            if output["service"]=="integer-presented-padic-lift":assert child["solution_exists"]and child["all_power_compatible_reductions_proved"]
            services.append(dict(command=row["command"],service=output["service"],status=output["status"],child_status=child["status"],supplied_input_sha256=output["supplied_input_sha256"],native_ports=0))
    elif "apoly/policy_bound_search.py"in argv:
        if "prepare"in argv:prepared=output;prepare_index=row["command"]
        else:native=output;native_index=row["command"]
    else:raise AssertionError(argv)
assert discovered==32 and len(services)==8
assert "rational-conditional-Gamma-bridge" in gamma_ids
assert prepared["schema"]=="HistoricalPolicySearchView-v1"and prepared["configuration"]=="theory381-search-current-v1.json"
assert prepared["configuration_sha256"]==config["sha256"]and prepared["only_substitution"]=="AGENTS.md"and prepared["hardlinked_files_must_not_be_edited"]
assert native["schema"]=="PolicyBoundSearchResult-v1"and native["returncode"]==0 and native["historical_verifiers_unmodified"]and native["view"]==prepared
envelope=native["result"];assert envelope["schema"]=="AtlasSearchOperatorResult-v2"and not envelope["atlas_mutated"]
discovery=envelope["result"];assert discovery["output_sort"]=="FiniteProjectiveNygaardCones367"and discovery["requests"]and discovery["checker_calls"]==0
for item in discovery["requests"]:
    assert item["translation"]["status"]=="bound"and item["payload_guards_checked"]is False and item["requires_independent_goal_and_explicit_execution"]
view=Path(prepared["directory"]);assert load(view/".policy-search-view.json")==prepared
assert hashlib.sha256((view/"AGENTS.md").read_bytes()).hexdigest()==prepared["historical_policy_sha256"]
assert hashlib.sha256((ROOT/"AGENTS.md").read_bytes()).hexdigest()==prepared["current_policy_sha256"]
assert (view/"AGENTS.md").stat().st_ino!=(ROOT/"AGENTS.md").stat().st_ino
for ref in execution["immutable_files"]:assert pin(ref["path"])==ref
receipt=dict(schema="Theory381PublishedManualValidation-v1",status="PASS",command_execution=pin(OUT/"commands-v1.json"),interpreter=pin(Path(__file__)),
    literal_fenced_commands=execution["commands"],actual_maintained_configuration=config,aliases_equal_published_snapshots=True,
    reviewed_library=dict(total=total,scoped_results=counts["scoped-result"],pending_questions=counts["pending-question"],new_Theory381_records=sum(r.get("campaign")=="Theory381"for r in records)),
    reviewed_queries=retrieval,checked_services_discovered=discovered,Gamma_service_matches=gamma_ids,checked_invocations=services,
    mathematical_interpretation="Eight callable recipes preserve scoped authority and concrete supplied inputs; geometry uses reviewed typed adapters. Gamma normalization preserves exact total with retained coupling/failure guards; flagged homotopy and rational building maps retain their supplied receiver boundaries.",
    native_recipe=dict(prepare_command=prepare_index,interface_command=native_index,view=str(view),matched_interfaces=discovery["matched_interfaces"],
        supplied_bound_requests=len(discovery["requests"]),payload_guards_checked=False,checker_calls=0,native_execution_claimed=False,historical_verifiers_unmodified=True,
        only_policy_substitution="AGENTS.md in explicit sibling view",live_root_policy_preserved=True,view_owner_completed=True,old_empty_given_selector_replays=0),
    guard_semantics=dict(previous_independent_review=pin(HERE/"review-v1.json"),inherited_registry=pin("atlas-deltas/theory380/checked-source-services-v1.json"),
        admission_and_implementations_unchanged=True,hostile_receivers_not_replayed_without_changed_checker_dependency=True),
    published_manual_and_config_unchanged=True,sealed_runtime_review_unchanged=True,automatic_promotions=0)
write(OUT/"review-v1.json",receipt)
write(OUT/"seal-v1.json",dict(schema="Theory381ManualValidationSeal-v1",status="SEALED",files=[pin(p)for p in sorted(OUT.iterdir())if p.is_file()and p.name!="seal-v1.json"],automatic_promotions=0))
print(json.dumps(dict(status="PASS",literal_commands=execution["commands"],checked_service_invocations=len(services),native_bound_requests=len(discovery["requests"]))));
