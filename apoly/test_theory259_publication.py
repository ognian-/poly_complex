"""Read-only publication review; publisher writes are intercepted in memory."""
import ast
from copy import deepcopy
import gzip,json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch
from theory257_adjudication import ROOT,file_sha
from atlas_delta_adapter import digest_value
from theory253_global_index import grammar_chain,coordinate_chain
import theory259_publication as pub
import theory259_live_search as live
import theory259_receivers as receivers
import theory259_incidence as incidence


def direct_fields(path,name):
    tree=ast.parse((ROOT/path).read_text())
    fun=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name)
    arg=fun.args.args[0].arg
    for node in ast.walk(fun):
        if (isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=="fields"
                and len(node.args)==2 and isinstance(node.args[0],ast.Name) and node.args[0].id==arg
                and isinstance(node.args[1],ast.Constant)):
            return node.args[1].value.split()
    raise AssertionError("No native top-level field declaration")


def capture_call(function):
    captured={}
    def keep(path,raw):
        if path in captured:raise AssertionError("Duplicate publication write")
        captured[path]=raw
    with patch.object(pub,"install",side_effect=keep):value=function()
    return value,captured


class PublicationContracts(unittest.TestCase):
    def test_exact_final_parent_versions_and_roles_are_not_executors(self):
        self.assertEqual(pub.PA,"atlas-deltas/theory258/atlas/manifest-v2.json")
        self.assertEqual(pub.PG,"atlas-deltas/theory258/grammar-manifest-v2.json")
        self.assertEqual(pub.PC,"theory258-coordinate-delta-v2.json")
        specs=pub.specs();self.assertEqual(len(specs),14)
        native=[s for s in specs if s["api"] is not None]
        self.assertEqual(len(native),10)
        self.assertEqual({s["slug"] for s in native},set(receivers.KINDS)|set(incidence.CONSTRUCTORS))
        for s in native:
            api=s["api"];self.assertEqual(api["entrypoint"],"construct")
            self.assertEqual(api["kind"],s["slug"])
            fun=("affine_input" if s["slug"] in ("rational_affine_fibre","integral_affine_lift")
                 else "action_input" if s["slug"]=="finite_action_groupoid" else s["slug"])
            self.assertEqual(s["input_fields"],direct_fields(api["path"],fun))
            self.assertIn("no generic atlas-record-to-input binding",s["debt"])
        self.assertIsNone(next(s for s in specs if s["slug"]=="graph-tower")["api"])

    def test_graph_theorem_does_not_advertise_an_infinite_native_api(self):
        row=next(s for s in pub.specs() if s["slug"]=="graph-tower")
        self.assertIsNone(row["api"])
        for guard in ("fixed finite graph","untwisted ordinary cochains",
                      "bonding induced by coefficient homomorphisms","one forest used at all stages",
                      "countable Ab Roos model","not arbitrary chain-map towers or solid completion"):
            self.assertIn(guard,row["guards"])
        self.assertIn("not-Lean",row["status"])

    def test_dry_grammar_delta_preserves_arity_ports_and_no_auto_execution(self):
        parent,_=grammar_chain(ROOT,pub.PG)
        with patch.object(pub,"reconstruct_grammar",return_value=parent):
            rows,writes=capture_call(pub.grammar)
        self.assertEqual(len(rows),14)
        for row,spec in zip(rows,pub.specs()):
            self.assertEqual(row["arity"],len(row["input_sorts"]))
            self.assertEqual(row["native_input_fields"],spec.get("input_fields"))
            self.assertEqual(row["manual_native_api"],spec["api"])
            self.assertIs(row["semantic_executable"],False);self.assertIsNone(row["executor"])
        manifest=json.loads(writes[pub.OUT_GRAMMAR])
        self.assertEqual(manifest["parent_manifest"],pub.PG)
        self.assertEqual(manifest["parent_manifest_sha256"],file_sha(ROOT/pub.PG))
        self.assertEqual(manifest["parent_length"],len(parent))
        self.assertEqual(manifest["target_digest"],digest_value(parent+rows))

    def test_dry_coordinate_refinements_preserve_values_and_v2_chain(self):
        (rows,manifest),writes=capture_call(pub.coordinates)
        reviews={r["record_id"]:r for r in map(json.loads,(ROOT/"adjudication/theory259/coordinate-review-v1.jsonl").read_text().splitlines())}
        parent=json.loads((ROOT/pub.PC).read_text())
        self.assertEqual(manifest["parent_delta"],parent["jsonl"])
        self.assertEqual(manifest["parent_count"],parent["target_count"])
        self.assertEqual(manifest["target_count"],parent["target_count"]+7)
        self.assertEqual(len(rows),7)
        byold={r["clarifies_prior_coordinate"]:r for r in rows}
        for oldid,row in byold.items():
            old=reviews[oldid]["coordinate_contract"]
            self.assertEqual(row["values"],old["values"])
            self.assertEqual(row["shape"],old["shape"])
            self.assertEqual(row["original_provenance"],old["provenance"])
            self.assertEqual(row["support_sources"],reviews[oldid]["support_sources"])
            self.assertNotEqual(row["id"],oldid)
            typed={k:row[k] for k in ("carrier","coefficient","coordinate_type","values","axes")}
            self.assertEqual(row["typed_value_hash"],digest_value(typed))
            self.assertEqual(row["raw_value_hash"],digest_value(old["values"]))
        self.assertEqual(byold["coord-rdic-forman-d4"]["axes"][1]["labels"],["curvature","multiplicity"])
        self.assertEqual(byold["coord-t235-syndrome-entropy"]["axes"][0]["labels"][2],"hidden-increment-count")
        self.assertIn("floating-computational-observer",byold["coord-t200-cyclic-cdf-n8"]["authority"])
        self.assertIn("no certified continuum error bound",byold["coord-t200-cyclic-cdf-n8"]["authority"])

    def test_admission_config_pins_and_address_corrections_last(self):
        cfg=json.loads((ROOT/"theory259-reviewed-inputs.json").read_text())
        self.assertIs(cfg["main_source_review_complete"],True)
        for key in ("main_review","strict_native_memory_audit"):
            spec=cfg[key];self.assertEqual(file_sha(ROOT/spec["path"]),spec["sha256"])
        for spec in cfg["inputs"]:
            self.assertEqual(file_sha(ROOT/spec["path"]),spec["sha256"])
            self.assertEqual(file_sha(ROOT/spec["main_review_argument"]),spec["argument_sha256"])
        self.assertEqual(cfg["inputs"][-1]["path"],"adjudication/theory259/bulk-address-corrections-v1.json")
        manifest=json.loads((ROOT/"adjudication/theory259/selection-manifest-v1.json").read_text())
        old="adjudication/theory258/operational-records-v1.jsonl.gz"
        self.assertEqual(file_sha(ROOT/old),manifest["exclusion_pins"][old])

    def test_changed_admitted_coordinate_or_argument_is_not_freshly_reauthorized(self):
        cfg=json.loads((ROOT/"theory259-reviewed-inputs.json").read_text())
        coord=next(r for r in cfg["inputs"] if r["path"].endswith("coordinate-review-v1.jsonl"))
        for relative in ("theory259-reviewed-inputs.json",cfg["main_review"]["path"],coord["path"],coord["main_review_argument"]):
            def altered(path):return "changed-admitted-source" if Path(path)==ROOT/relative else file_sha(path)
            with patch.object(pub,"file_sha",side_effect=altered):
                with self.assertRaises(AssertionError):pub.verify_main_inputs()

    def test_declared_api_statuses_include_inconclusive_and_guard_failures(self):
        specs={s["slug"]:s for s in pub.specs() if s["api"] is not None}
        for row in specs.values():
            self.assertIn("rejected",row["api"]["result_statuses"])
            self.assertIn("do not prove mathematical nonexistence",row["api"]["failure_semantics"])
            self.assertIn("explicit-failure",row["output"])
        self.assertEqual(set(specs["integral_affine_lift"]["api"]["result_statuses"]),
                         {"constructed","obstructed","rejected","dependency-unavailable"})
        self.assertEqual(set(specs["partial_trace_chains"]["api"]["result_statuses"]),
                         {"constructed","obstructed","rejected","budget-stop"})


class ActualNativeOutcomes(unittest.TestCase):
    def test_guard_rejection_is_not_mathematical_nonexistence(self):
        for module,kinds in ((receivers,receivers.KINDS),(incidence,incidence.CONSTRUCTORS)):
            for kind in kinds:
                out=module.construct(kind,{})
                self.assertEqual(out["status"],"rejected")
                self.assertEqual(out["automatic_promotions"],0)

    def test_budget_stop_and_dependency_failure_are_not_obstructions(self):
        stopped=incidence.construct("partial_trace_chains",{"states":2,"actions":[],"independent":[],"max_cells":1})
        self.assertEqual(stopped["status"],"budget-stop")
        payload={"source_rank":1,"target_rank":1,"matrix":[[1]],"offset":[0],"rhs":[0],"coefficient":"Z"}
        with patch.object(receivers,"smith_witness",side_effect=receivers.BackendUnavailable("test unavailability")):
            unavailable=receivers.construct("integral_affine_lift",payload)
        self.assertEqual(unavailable["status"],"dependency-unavailable")
        self.assertIs(unavailable["no_nonexistence_claim"],True)

    def test_modulus_one_is_an_admitted_zero_module_not_a_field_rank(self):
        out=receivers.construct("graph_modular_homology",{"vertices":1,"edges":[[0,0]],"modulus":1})
        self.assertEqual(out["status"],"constructed")
        self.assertEqual(out["group_orders"],[1,1])
        self.assertIs(out["uses_field_rank"],False)
        self.assertIs(out["coordinates_canonical"],False)


class LiveCurrentBoundary(unittest.TestCase):
    def test_current_wrapper_explicitly_indexes_current_publication_and_registry(self):
        record={"id":"current-role","collection":"nodes","operative_claim":"current scoped role",
                "source_ref":{"path":"native","sha256":"native-sha"},"relation_role":"scoped",
                "retained_debt":["native input required"],"authority":"source-role only"}
        class VirtualFile:
            def __init__(self,path):self.path=path
            def __str__(self):return self.path
            def read_text(self):
                if self.path!=live.OUT_COORD:raise AssertionError("Unexpected metadata source")
                return json.dumps({"jsonl":"current-coordinate-segment.jsonl"})
            def read_bytes(self):
                if self.path!=live.REG:raise AssertionError("Unexpected registry source")
                return gzip.compress((json.dumps(record)+"\n").encode())
        class VirtualRoot:
            def __truediv__(self,path):return VirtualFile(path)
        lock_state={"entered":False,"exclusive":False,"exited":False}
        class VirtualLock:
            def __enter__(self):lock_state["entered"]=True;return self
            def __exit__(self,*args):lock_state["entered"]=False;lock_state["exited"]=True
        class VirtualCache:
            def __init__(self,path):self.path=str(path)
            def __truediv__(self,path):return VirtualCache(self.path+"/"+path)
            def __str__(self):return self.path
            def mkdir(self,**kwargs):self.kwargs=kwargs
            def open(self,mode):
                self.mode=mode
                if not self.path.endswith("/theory259-live/constructor.lock"):raise AssertionError("unisolated cache lock")
                return VirtualLock()
        def acquire(lock,operation):
            self.assertTrue(lock_state["entered"])
            self.assertEqual(operation,live.fcntl.LOCK_EX)
            lock_state["exclusive"]=True
        connection=SimpleNamespace(execute=lambda sql:[("current-node","nodes","new node","fixed carrier","fixed receiver","native","native-sha")])
        index=SimpleNamespace(atlas=SimpleNamespace(connection=connection),grammar=[],coordinates=[],
                              coverage=lambda:{"all_records_discoverable":1})
        def guarded_index(*args,**kwargs):
            self.assertTrue(lock_state["entered"] and lock_state["exclusive"])
            self.assertTrue(str(kwargs["cache_dir"]).endswith("/poly-complex-atlas-cache/theory259-live"))
            return index
        lower=SimpleNamespace(pins={"old-reviewed-descriptors":"sha:old-reviewed-descriptors"},
                              propose=lambda q,limit:{"portfolio":[],"alternatives":[],"automatic_promotions":0})
        with patch.object(live,"ROOT",VirtualRoot()),patch.object(live,"GlobalMechanismIndex",side_effect=guarded_index) as make_index,\
             patch.object(live,"QuestionLowerer",return_value=lower),patch.object(live,"file_sha",side_effect=lambda p:"sha:"+str(p)),\
             patch.object(live,"Path",VirtualCache),patch.object(live.fcntl,"flock",side_effect=acquire),\
             patch("theory258_search.file_sha",side_effect=lambda p:"sha:"+str(p)),patch("theory258_search.ROOT",VirtualRoot()):
            engine=live.CurrentQuestionSearch()
            self.assertEqual(make_index.call_args.kwargs["atlas_manifest"],pub.OUT_ATLAS)
            self.assertEqual(make_index.call_args.kwargs["grammar_manifest"],pub.OUT_GRAMMAR)
            self.assertEqual(make_index.call_args.kwargs["coordinate_meta"],pub.OUT_COORD)
            self.assertEqual(engine.registry_path,pub.REG)
            result=engine.query("current scoped role",4)
            self.assertEqual(result["review_registry"],{"path":pub.REG,"sha256":"sha:"+pub.REG,"count":1})
            self.assertEqual(result["automatic_promotions"],0)
            self.assertEqual(result["source_versions"][pub.REG],"sha:"+pub.REG)
            self.assertFalse(lock_state["entered"]);self.assertTrue(lock_state["exited"])

    def test_live_fusion_does_not_fall_back_to_parent_registry(self):
        parent=SimpleNamespace(pins={"current":"pin"});router=SimpleNamespace(pins={"router":"pin"})
        with patch.object(live,"CurrentQuestionSearch",return_value=parent),patch.object(live,"ReceiverRouter",return_value=router):
            engine=live.LiveFusedSearch()
        self.assertIs(engine.parent,parent);self.assertEqual(engine.registry,pub.REG)
        self.assertEqual(engine.pins,{"current":"pin","router":"pin"})


class BuiltPublication(unittest.TestCase):
    def test_built_chain_if_root_has_published(self):
        if not (ROOT/pub.OUT_COORD).exists():self.skipTest("root has not published artifacts")
        rows,_=coordinate_chain(ROOT,pub.OUT_COORD)
        old,_=coordinate_chain(ROOT,pub.PC)
        self.assertEqual(rows[:len(old)],old)
        self.assertEqual(len(rows)-len(old),7)
        if (ROOT/pub.OUT_ATLAS).exists():
            atlas=json.loads((ROOT/pub.OUT_ATLAS).read_text())
            overlay=atlas["top_level_overlay"]
            self.assertEqual(atlas["parent_manifest"],pub.PA)
            self.assertEqual(overlay["grammar"],pub.OUT_GRAMMAR)
            self.assertEqual(overlay["active_search"]["default_review_registry"],pub.REG)
            self.assertEqual(overlay["active_search"]["entrypoint"],"apoly/theory259_live_search.py")
            final_grammar,_=grammar_chain(ROOT,pub.OUT_GRAMMAR)
            old_grammar,_=grammar_chain(ROOT,pub.PG)
            self.assertEqual(final_grammar[:len(old_grammar)],old_grammar)
            self.assertEqual(len(final_grammar)-len(old_grammar),14)
            for row,spec in zip(final_grammar[len(old_grammar):],pub.specs()):
                self.assertEqual(row["manual_native_api"],spec["api"])
                self.assertEqual(row["output_sort"],spec["output"])
                self.assertIs(row["semantic_executable"],False)
        registry=ROOT/pub.REG
        self.assertTrue(registry.exists())
        records=[json.loads(x) for x in gzip.open(registry,"rt")]
        self.assertEqual(len(records),83961)
        fresh=[r for r in records if r.get("campaign")=="Theory259"]
        self.assertEqual(len(fresh),27987)
        self.assertTrue(all(r["executable"] is False and r["mathematical_claim_verified"] is False for r in fresh))


if __name__=="__main__":unittest.main()
