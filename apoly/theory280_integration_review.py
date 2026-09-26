"""Read-only final materialization/count/pin audit; writes only its review receipt."""
from pathlib import Path
import hashlib
import json

from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value
from theory279_live_search_current import CURRENT as PARENT
from theory280_live_search_current import CURRENT
from theory280_native import engine
from theory269_live_search import catalogue

ROOT=Path(__file__).resolve().parents[1]
COLS=("nodes","edges","higher_cells","proof_routes","residual_signatures")


def read(path):return json.loads((ROOT/path).read_text())
def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def pin_check(value, checked):
    if isinstance(value,dict):
        if isinstance(value.get("path"),str) and isinstance(value.get("sha256"),str):
            path=value["path"]
            assert (ROOT/path).is_file(),"missing pinned file: "+path
            assert sha(path)==value["sha256"],"changed pin: "+path
            checked.add(path)
        for child in value.values():pin_check(child,checked)
    elif isinstance(value,list):
        for child in value:pin_check(child,checked)


def no_promotions(value):
    if isinstance(value,dict):
        if "automatic_promotions" in value:assert value["automatic_promotions"]==0
        for child in value.values():no_promotions(child)
    elif isinstance(value,list):
        for child in value:no_promotions(child)


def main():
    publication=read("theory280-publication.json")
    old=fast_materialize(PARENT["atlas"]);new=fast_materialize(CURRENT["atlas"])
    checked=set();counts={}
    for name in COLS:
        assert new[name][:len(old[name])]==old[name],"mutated historical "+name
        delta=new[name][len(old[name]):]
        assert len(delta)==publication["new_counts"][name]
        assert len(new[name])==publication["global_counts"][name]
        assert len({row["id"] for row in new[name]})==len(new[name])
        pin_check(delta,checked);no_promotions(delta)
        counts[name]={"parent":len(old[name]),"added":len(delta),"current":len(new[name])}
    ids={r["id"] for r in new["nodes"]}
    assert all(e["source"] in ids and e["target"] in ids for e in new["edges"][len(old["edges"]):])
    edge_ids={r["id"] for r in new["edges"]}
    assert all(set(c["incidence"])<=edge_ids for c in new["higher_cells"][len(old["higher_cells"]):])
    og=reconstruct_grammar(PARENT["grammar"]);ng=reconstruct_grammar(CURRENT["grammar"])
    assert ng[:len(og)]==og
    additions=ng[len(og):]
    assert len(additions)==publication["grammar_added"]==10
    assert len({r["id"] for r in ng})==len(ng)
    assert [r["executor"] for r in additions if r["semantic_executable"]]==["relation-lattice-moment-exact"]
    guarded={r["name"]:r["guards"] for r in additions}
    assert "characters exactly u,v,uv on subgroups of T^2" in guarded["Theory280[ReducedSpectralLimit]"]
    assert "proper Cartesian normalization square and dim(N minus N_U)<=1" in guarded["Theory280[ProductOpenTrace]"]
    assert "proper closed chart lift and dense h!=0 isomorphism" in guarded["Theory280[FullNormalizationBlowup]"]
    no_promotions(additions);pin_check(additions,checked)
    previous=read(PARENT["coordinates"]);coords=read(CURRENT["coordinates"])
    assert coords["parent_count"]==previous["target_count"]
    assert coords["new_count"]==publication["coordinates_added"]==7
    assert coords["target_count"]==coords["parent_count"]+coords["new_count"]
    assert sha(coords["jsonl"])==coords["jsonl_sha256"]
    coordinate_rows=[json.loads(line) for line in (ROOT/coords["jsonl"]).read_text().splitlines()]
    assert coordinate_rows==coords["records"]
    for row in coordinate_rows:
        assert row["raw_value_hash"]==digest_value(row["values"])
        assert row["shape_hash"]==digest_value(row["shape"])
        copy=dict(row);copy.pop("semantic_hash")
        assert row["semantic_hash"]==digest_value(copy)
    pin_check(coords,checked);no_promotions(coords)
    by_id={r["id"]:r for r in coordinate_rows}
    assert by_id["coord-t280-hodge-localization"]["values"]==[2,4,2,3,4]
    assert by_id["coord-t280-disconnected-law"]["values"]==["1/2",16,768,4]
    assert by_id["coord-t280-AC-family"]["values"]==["3m+8","4m+4","5m^2+16m+30"]
    assert by_id["coord-t280-AC-panel"]["values"]==[10,8,12,12]
    ac_scope=by_id["coord-t280-AC-panel"]["receiver_scope"]
    assert ac_scope["atom_peak_work_caps"]==[96,96,8192]
    assert (ac_scope["native_call_ceiling"],ac_scope["C2_replay_reserve"],ac_scope["C2_search_ceiling"])==(4096,96,4000)
    review_paths=[f"theory280-{s}-review.json" for s in ("hodge","solid","spectral","ac","mellin","native","search")]
    for path in review_paths:
        data=read(path);no_promotions(data);pin_check(data,checked)
        for p,expected in data.get("pins",{}).items():
            if isinstance(expected,str):assert sha(p)==expected,(path,p)
    works=new["phase_grouped_work_records"]
    assert works["count"]==publication["work_addresses"]==34
    assert (works["first"],works["last"])==(39121,39154)
    for record in works["records"]:
        assert sha(record["path"])==record["sha256"]
        assert sha(record["evidence"]["path"])==record["evidence"]["sha256"]
        pin_check(read(record["evidence"]["path"]),checked)
    active=new["active_search"]
    native=engine([])
    assert len(native._rules)==active["supplied_native_rules"]
    assert len(native._interfaces)==active["supplied_native_interfaces"]
    assert len(catalogue())==active["literal_catalogue_objects"]==54
    manifest=read(CURRENT["atlas"])
    assert manifest["target_semantic_digest"]==digest_value(new)
    assert manifest["parent_semantic_digest"]==digest_value(old)
    assert read("theory280-current-config.json")["data"]==CURRENT
    ac_review=read("theory280-ac-review.json")
    assert ac_review["author_calls"]+ac_review["inherited_audit_calls"]==54470
    assert ac_review["fresh_literal_operations"]==9013
    for path in ("theory280-search-probes.json","theory280-conditioned-halo.json","theory280-policy.json"):
        value=read(path);no_promotions(value);pin_check(value,checked)
    halo=read("theory280-conditioned-halo.json")
    old_halo={r["client_id"]:r for r in read("theory279-conditioned-halo.json")["clients"]}
    assert len(halo["clients"])==4 and halo["all_fifteen_hard_gates_remain_open"]
    obligations=0
    for client in halo["clients"]:
        prior=old_halo[client["client_id"]]
        assert client["obligations"]==prior["obligations"]
        assert client["standing_residual_ASTs"]==prior["standing_residual_ASTs"]
        assert all(item["status"]=="open" for item in client["obligations"])
        obligations+=len(client["obligations"])
    assert obligations==15
    policy=read("theory280-policy.json")
    assert policy["canonical_records"]==policy["families"]==6 and policy["action_steps"]==35
    gate=policy["learning_readiness"]
    assert gate["gate"]=="closed"
    assert all(not gate[k] for k in ("training_enabled","weights_written","return_conditioning_enabled",
                                     "reinforcement_learning_enabled","temporal_holdout","whole_lineage_holdout"))
    probes=read("theory280-search-probes.json")
    assert [r["result_status"] for r in probes["events"]]==["constructed"]*3+["no-certificate"]*2
    assert sum(r["checker_calls"] for r in probes["events"])==5
    result={"schema":"Theory280IntegrationIndependentReview-v1","automatic_promotions":0,
        "verdict":"accept guarded append-only publication after independent scoped reviews",
        "collection_counts":counts,"grammar":{"parent":len(og),"added":len(additions),"current":len(ng)},
        "coordinates":{"parent":coords["parent_count"],"added":7,"current":coords["target_count"]},
        "work_recovery_addresses":34,"native_rules":len(native._rules),"native_interfaces":len(native._interfaces),
        "literal_catalogue_objects":len(catalogue()),
        "standing_clients":4,"unchanged_open_obligations":15,
        "policy":{"families":6,"curated_action_prefixes":35,"training_enabled":False},
        "prepublication_parent_data_probes":{"constructed":3,"hostile_no_certificate":2,"checker_calls":5},
        "checked_relative_pin_paths":sorted(checked),"review_receipts_checked":review_paths,
        "historical_prefixes_unchanged":True,"actual_parent_and_target_semantic_digests_checked":True,
        "only_new_executable_grammar":"relation-lattice-moment-exact",
        "AC_native_calls":{"author_plus_inherited_audit":54470,"fresh_independent_review":9013,"total":63483},
        "pins":{p:sha(p) for p in ("theory280-main-integration.md","theory280-publication.json",
            "apoly/theory280_publication.py",CURRENT["atlas"],CURRENT["grammar"],CURRENT["coordinates"],
            "theory280-current-config.json","theory280-search-manual-snapshot.md",
            "apoly/theory280_integration_review.py")},
        "boundary":"metadata/count/pin validation and independent textual synthesis review; no full old-theory replay",
        "retained_operational_issue":"duplicate Mellin review path overwrite restored to its original pinned hash; secondary draft never executed"}
    with (ROOT/"theory280-integration-review.json").open("x") as stream:
        json.dump(result,stream,indent=2,sort_keys=True);stream.write("\n")
    print(json.dumps({"collections":counts,"grammar":result["grammar"],"coordinates":result["coordinates"],
                      "rules":len(native._rules),"interfaces":len(native._interfaces)},sort_keys=True))


if __name__=="__main__":main()
