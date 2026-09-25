"""Fresh residual source-role allocation with inherited declaration semantics.

Native literal localization is NOT full factory equivalence or mathematics.
Unsupported bindings remain individual exceptions, never generic acceptance.
"""
import argparse,ast,gzip,json,re,time
from collections import Counter
from datetime import datetime,timezone
from theory257_adjudication import ROOT,digest,file_sha,install,json_data
from theory257_role_kernels import require
from theory258_observers import ObserverReview,ObserverSources,walk
from theory260_bulk_selection import selected,MANIFEST,BASELINE
from theory260_bulk_review import complete,snapshot,ERRORS
from theory258_bulk_tail import Tail

OUT="adjudication/theory260/bulk-residual-review-v1.jsonl.gz"
SUMMARY="adjudication/theory260/bulk-residual-summary-v1.json"


class Sources(ObserverSources):
    def path(self,relative):
        require(not re.search(r"theory260-(blind|development|heldout|corpus)",relative),"sealed current campaign input forbidden")
        return super().path(relative)


class ResidualReview(ObserverReview):
    def __init__(self,rows):
        self.s=Sources();self.old=self.s.data("theory257-observer-frame-v2.jsonl");self.canonical=None
        self.ids={r["record_id"] for r in rows}
        self.tail=Tail([]);self.tail.s=self.s;self.tail.c.s=self.s

    def dynamic_binding(self,row,python_paths):
        p=row["payload"];rid=p["id"]
        sidecars={"T165-SIDECAR-REJECT-EdgeWithoutEndpoints":"edge-without-endpoints",
                  "T165-SIDECAR-REJECT-OutOfBoundIncidenceCardinality":"out-of-bound-incidence-cardinality",
                  "T165-SIDECAR-REJECT-PartialKernel":"partial-kernel"}
        if rid in sidecars:
            source="theory165-signed-arithmetic-panel.json";native=self.s.data(source)["signed_atlas"]
            name=sidecars[rid];count=native["counts"][name]
            require(native["incidence_bounds"]==[3,12] and native["manifest"]=="atlas-deltas/theory164/atlas/manifest.json","bounded sidecar receiver changed")
            path="apoly/theory165_publication.py";env=self.tail.env(path,name=name,count=count)
            env["GUARDS"]=self.tail.env("apoly/theory165_catalog.py")["GUARDS"]
            # Native cap is just the explicitly reviewed hyphen-token title join.
            cap=next(n for n in self.tail.tree(path).body if isinstance(n,ast.FunctionDef) and n.name=="cap")
            require(ast.unparse(cap)=="def cap(name):\n    return ''.join((part.title() for part in re.split('[^A-Za-z0-9]+', name) if part))","native cap helper changed")
            env["__native_cap__"]=True
            ref=self.tail.exact_dict(path,p,env)
            return [{**self.s.ref(source,json_pointer="/signed_atlas"),"native_literal":{"reason":name,"count":count,"bounds":[3,12],"manifest":native["manifest"]},
                     "authority":"bounded endpoint-incidence eligibility rejection count; partial-kernel includes repeated incidence, nonunique kernel, nonfull support or nonunit normalized coefficients; not absence of semantic higher fillers"},
                    {**ref,"native_literal":p,"authority":"exact native count-to-residual projection"},
                    {**self.s.ref("apoly/theory165_catalog.py"),"native_literal":{"GUARDS":env["GUARDS"]},"authority":"actual imported guard list"},
                    {**self.s.ref("apoly/theory165_dynamics.py",line=28),"native_literal":{"reason":name,"mathematical_census_replayed":False},
                     "authority":"inspected endpoint-existence/cardinality gate only"}]
        if rid in ("T220-RESIDUAL-BENCHMARK-2","T220-RESIDUAL-BENCHMARK-4","T221-RESIDUAL-BENCHMARK-4","T220-RESIDUAL-BENCHMARK-5","T221-RESIDUAL-BENCHMARK-1"):
            n=int(rid[1:4]);index=int(rid.rsplit("-",1)[1]);field="ladders" if n==220 else "lanes"
            source=f"theory{n}-benchmarks.json";operand=self.s.data(source)[field][index-1]
            path=f"apoly/theory{n}_publication.py";ref=self.tail.exact_dict(path,p,self.tail.env(path,row=operand,i=index,index=index))
            return [{**self.s.ref(source,json_pointer=f"/{field}/{index-1}"),"native_literal":operand,
                     "authority":"actual list-valued missing native inputs, not three scalar-name matches or a discharged benchmark"},
                    {**ref,"native_literal":p,"authority":"full native ordered debt-list publication projection"}]
        return super().dynamic_binding(row,python_paths)

    def native_bindings(self,row):
        p=row["payload"];rid=row["record_id"]
        if rid=="T157-SCOPE-06":
            path="apoly/theory157_atlas.py";source="theory157-interactions-panel.json"
            stop=self.s.data(source)["scope_stops"][5]
            require(stop=="Z2 and SL2 clients do not prove discrete-Lie rigidity","scope stop changed")
            ref=self.tail.exact_dict(path,p,self.tail.env(path,i=5,stop=stop))
            return [{**self.s.ref(source,json_pointer="/scope_stops/5"),"native_literal":stop,
                     "authority":"explicit source nonpromotion boundary; not a new rigidity counterexample"},
                    {**ref,"native_literal":p,"authority":"exact indexed scope-stop publication"}]
        if rid=="T168-OPEN-HODGE-ARITHMETIC":
            path="apoly/theory168_publication.py";source="theory168-interaction-matrix.json"
            hits=[(i,r) for i,r in enumerate(self.s.data(source)["rows"]) if (r["source"],r["target"])==("hodge","arithmetic")]
            require(len(hits)==1,"ambiguous native interaction")
            i,operand=hits[0];require(operand["status"]=="open","native interaction not open")
            nid="t168-interaction-hodge-arithmetic"
            ref=self.tail.exact_dict(path,p,self.tail.env(path,row=operand,nid=nid))
            return [{**self.s.ref(source,json_pointer=f"/rows/{i}"),"native_literal":operand,
                     "authority":"Hodge flow and Bost--Connes time evolution remain without comparison functor"},
                    {**ref,"native_literal":p,"authority":"exact native open-comparison declaration"}]
        return super().native_bindings(row)

    def overlay(self,row):
        p,ref=self.s.selected_occurrence(row);path="apoly/theory155_search.py"
        require(row["record_id"]=="t155-residual-center","outside exceptional overlay")
        native=self.tail.exact_dict(path,{**p,"collection":"residual_signatures"})
        require(p["status"]=="open" and p["residual"]=="Drinfeld center lift absent" and
                p["incidence"]==["t155-affine-projective"],"center overlay scope changed")
        publication="apoly/theory155_atlas.py"
        require('collection = copy.pop("collection")' in self.s.text(publication) and
                'collections[collection].append(copy)' in self.s.text(publication),"overlay publication changed")
        nodes=self.s.by_id("atlas-deltas/theory155/atlas/nodes.jsonl","nodes")
        endpoint,endpoint_ref=nodes[p["incidence"][0]]
        verdict={"record_id":row["record_id"],"kernel_id":"named-open-construction-obligation",
            "source_ref":ref,"support_sources":[native,self.s.ref(publication,line=237),endpoint_ref],
            "record_role_verified":True,"mathematical_claim_verified":False,"automatic_promotions":0,
            "retained_claim":{"native_overlay":p,"addressed_endpoint":endpoint,
                "scope":"Open affine-Iwahori categorical center/half-braiding request; the default native-exact fibre label does not construct a Drinfeld center lift.",
                "missing_standard_residual_fields":["carrier","observer","kernel","zero_means"],
                "invented_standard_fields":False,"rank_supplied":False},
            "retained_debt":["Supply the actual categorical center lift and compatible half-braiding before use.",
                "The integral-lattice residual descriptor and the addressed Q(q) affine-projective category are distinct native fibre declarations; no coefficient transport is inferred.",
                "No zero criterion or linear kernel is invented for this legacy overlay schema."],
            "literal_record_semantics":{"residual_field":p["residual"],"historical_zero_means_field":None,
                "named_loss_or_obligation_field":p["residual"],"actual_carrier_map_and_witness_supplied":False,
                "legacy_schema_no_zero_field":True}}
        return complete(row,verdict,"ResidualReviewLegacyOverlay")

    def adjudicate(self,row):
        require(row["record_id"] in self.ids and row["collection"]=="residual_signatures","outside exact residual allocation")
        if row["record_id"]=="t155-residual-center":return self.overlay(row)
        result=super().adjudicate(row)
        # Localize exact shared native literals/rows, but do not overclaim that
        # partial field localization reconstructs a publisher or proves its law.
        result["baseline_commit"]=BASELINE;result["schema"]="Theory260ResidualSourceReview-v1"
        result["source_check_strength"]=("exact selected occurrence and unchanged canonical ancestry; named node/rule contacts uninstantiated"
            if row["stratum"]=="canonical-base" else "exact selected occurrence plus inspected native literal/source-row localization; not full publisher equivalence")
        result["retained_debt"].append("The historical zero_means field may contain a target, a scope stop or even negative prose; no formal iff, vanishing assertion or polarity reversal is inferred.")
        result["retained_claim_fields"]["zero_field_is_not_formal_vanishing_equivalence"]=True
        result["literal_record_semantics"]={"carrier_field":row["payload"]["carrier"],"observer_field":row["payload"]["observer"],
            "named_loss_or_obligation_field":row["payload"]["kernel"],"historical_zero_means_field":row["payload"]["zero_means"],
            "kernel_field_is_not_necessarily_linear_kernel":True,"actual_carrier_map_and_witness_supplied":False}
        return complete(row,result,"ResidualReview")


def run(write=False):
    start=time.monotonic();clock=datetime.now(timezone.utc).isoformat()
    rows=[r for r in selected() if r["collection"]=="residual_signatures"];require(len(rows)==500,"residual allocation changed")
    engine=ResidualReview(rows);out=[];errors=[]
    for row in rows:
        try:out.append(engine.adjudicate(row))
        except ERRORS as error:errors.append({"record_id":row["record_id"],"reason":str(error),"selected_payload":row["payload"]})
    pins={};snapshot(pins,engine.s)
    summary={"schema":"Theory260-residual-source-role-v1","allocated":500,"completed":len(out),"exceptions":errors,
        "by_kernel":dict(Counter(r["kernel_id"] for r in out)),"source_pins":pins,"selection_manifest_sha256":file_sha(ROOT/MANIFEST),
        "started_utc":clock,"finished_utc":datetime.now(timezone.utc).isoformat(),"script_elapsed_seconds":time.monotonic()-start,
        "mathematical_claims_verified":0,"fresh_mathematical_results":0,"automatic_promotions":0}
    if write:
        require(not errors,"unresolved residual bindings require individual source review")
        install(OUT,gzip.compress("".join(json.dumps(r,sort_keys=True)+"\n" for r in out).encode(),mtime=0))
        import sys
        from pathlib import Path
        modules={m.__file__ for name,m in sys.modules.items() if name.startswith(("theory257_","theory258_","theory259_","theory260_bulk")) and getattr(m,"__file__",None)}
        summary.update(decision_records=OUT,decision_records_sha256=file_sha(ROOT/OUT),code_sha256=file_sha(ROOT/"apoly/theory260_bulk_residuals.py"),argument_sha256=file_sha(ROOT/"theory260-bulk-residuals.md"),
            code_pins={str(Path(p).relative_to(ROOT)):file_sha(p) for p in modules},
            argument_pins={p:file_sha(ROOT/p) for p in ("theory258-observer-review.md","theory259-bulk-residuals.md","theory260-bulk-residuals.md")},main_adjudication_status="pending")
        install(SUMMARY,json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if k!="source_pins"},indent=2))


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");run(parser.parse_args().write)
