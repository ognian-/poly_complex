"""Independent native/live packaging review with explicit inherited data config.

Does not publish current manifests or modify examples. Prints only.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import json
import sys

from theory286_native import engine
from theory286_live_search_current import AtlasObjectBoundSearch, CURRENT as NEW_CURRENT
from theory285_live_search_current import CURRENT as FROZEN_DATA
from theory269_live_search import catalogue
from theory258_constructors import GuardError

ROOT=Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT/name).read_text())


def run():
    watched=["apoly/theory286_native.py","apoly/theory286_live_search_current.py",
             "apoly/theory286_native_probes.py","theory286-native.md"]
    watched += [f"search-examples/t286-{tag}-{kind}.json" for tag in ("regular","collision")
                for kind in ("inputs","goal","request")]
    before={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in watched}
    given=[]
    for tag in ("regular","collision"):
        given += read(f"search-examples/t286-{tag}-inputs.json")
    partial={"id":"partial-input","type":"RegularDefectInput","value":{
        "kind":"polynomial","coefficient":"Q","degree_bound":[3],"cutoffs":[1],
        "terms":[{"word":[3],"coefficient":[1,1]}]}}
    wrong={"id":"wrong-input","type":"RegularDefectInput","value":{
        "kind":"right-law","coefficient":"Q","degree_bound":[3],"cutoffs":[3],
        "a":[1],"b":[2],"order":"same"}}
    given += [partial,wrong]
    native=engine(given)
    results=[]
    for tag in ("regular","collision"):
        request=read(f"search-examples/t286-{tag}-request.json")
        goal=read(f"search-examples/t286-{tag}-goal.json")
        translation=native.translate(request)
        assert translation["goal"] == goal
        result=native.execute(native.plan(goal),goal=goal,reviewer="independent endpoint review",
                              evidence="literal canonical goal equality",checker_budget=1)
        assert result["status"]=="constructed" and result["checker_calls"]==1
        results.append({"tag":tag,"goal_equal":True,"outer_status":result["status"],
                        "inner_status":result["result"]["status"]})
    partial_request={"interface":"regular-algebra-defect-exact","inputs":["partial-input"]}
    partial_goal=native.translate(partial_request)["goal"]
    partial_result=native.execute(native.plan(partial_goal),goal=partial_goal,
        reviewer="independent endpoint review",evidence="partial must stay diagnostic",checker_budget=1)
    assert partial_result["status"]=="constructed"
    assert partial_result["result"]["status"]=="partial-cutoff"
    assert partial_result["result"]["residual"] and not partial_result["result"]["bound_sufficient"]
    wrong_goal=native.translate({"interface":"regular-algebra-defect-exact","inputs":["wrong-input"]})["goal"]
    wrong_result=native.execute(native.plan(wrong_goal),goal=wrong_goal,
        reviewer="independent endpoint review",evidence="orientation hostile",checker_budget=1)
    assert wrong_result["certificate"] is None
    assert wrong_result["events"][0]["result"]["status"]=="rejected"
    mismatch=native.translate({"interface":"regular-algebra-defect-exact","inputs":["collision-input"]})
    assert mismatch["status"]=="type-mismatch" and mismatch["checker_calls"]==0
    # Root has not yet published Theory286 data; test real live class with explicit
    # frozen prior data, never mislabel this as default-current validation.
    live=AtlasObjectBoundSearch(given=given,use_catalogue=False,config=FROZEN_DATA)
    live_results=[]
    try:
        for tag in ("regular","collision"):
            request=read(f"search-examples/t286-{tag}-request.json")
            goal=read(f"search-examples/t286-{tag}-goal.json")
            envelope=live.propose(request,max_steps=1)
            assert envelope["translation"]["goal"]==goal
            assert envelope["generic_record_to_port_binding"] is False
            result=live.run(envelope,goal=goal,reviewer="independent endpoint review",
                            evidence="actual live envelope, explicit frozen prior data",checker_budget=1)
            assert result["status"]=="constructed" and result["checker_calls"]==1
            narrower=deepcopy(goal);narrower["accepted_statuses"]=["constructed"]
            try:
                live.run(envelope,goal=narrower,reviewer="independent endpoint review",
                         evidence="mismatched expected goal hostile",checker_budget=1)
            except ValueError as exc:
                assert "independently requested goal differ" in str(exc)
            else:
                raise AssertionError("mismatched live goal accepted")
            live_results.append({"tag":tag,"outer_status":result["status"],"checker_calls":1,
                                 "narrower_goal_rejected":True,"source_binding":False})
        envelope=live.propose(partial_request,max_steps=1)
        result=live.run(envelope,goal=partial_goal,reviewer="independent endpoint review",
                        evidence="live partial diagnostic must remain visible",checker_budget=1)
        assert result["status"]=="constructed" and result["result"]["status"]=="partial-cutoff"
        assert result["result"]["residual"]
    finally:
        live.close()
    source_catalogue=catalogue()
    after={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in watched}
    assert before==after
    return {"campaign":"Theory286","role":"independent_endpoint_review","automatic_promotions":0,
            "direct_examples":results,"direct_partial_outer_status":partial_result["status"],
            "direct_partial_inner_status":partial_result["result"]["status"],
            "partial_residual":partial_result["result"]["residual"],
            "wrong_order_rejected":True,"wrong_sort_rejected_before_checker":True,
            "live_examples":live_results,"live_partial_preserved":True,
            "live_data_config":dict(FROZEN_DATA),"default_Theory286_data_tested":False,
            "default_config_present_at_review":{k:(ROOT/p).exists() for k,p in NEW_CURRENT.items()},
            "default_replay_obligation":"main must replay published Theory286 default current after publication",
            "native_rule_count":len(native._rules),"native_interface_count":len(native._interfaces),
            "unchanged_catalogue_object_count":len(source_catalogue),"author_files_unchanged":True,
            "watched_pins":[{"path":p,"sha256":h} for p,h in before.items()],
            "runtime":{"python":sys.version,"executable":sys.executable}}


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
