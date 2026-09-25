"""Individually allocated third-tranche source exceptions; no generic acceptance."""
from __future__ import annotations
import argparse, ast, gzip, json, re, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from theory257_adjudication import ROOT,digest,file_sha,install,json_data
from theory257_role_kernels import require,literal_assignment,DeclaredFields
from theory257_noncanonical_higher import LaterHigher
from theory258_bulk_tail import Tail
from theory259_bulk_selection import selected
from theory259_bulk_review import complete, snapshot, EXCEPTIONS, ERRORS

OUTPUT="adjudication/theory259/bulk-tail-review-v1.jsonl.gz"
SUMMARY="adjudication/theory259/bulk-tail-summary-v1.json"
LITERAL_ROUTES={
    "NFM-PUB":"nonconjugate_multiplihedron_capstone",
    "CCP-J3":"canonical_comparison_relation_atlas",
    "DCC-CLEAN":"defect_correspondence_capstone",
    "TRANSVERSE-EXTENSION-CAMPAIGN":"transverse_extension_promoted_atlas",
    "SEG-DEPENDENT-PACKET":"stratified_extension_promoted_atlas"}
LITERAL_CELLS={"ecfH13":"exact_cotangent_floer_capstone", "nfmH14":"nonconjugate_multiplihedron_capstone",
    "dccH11":"defect_correspondence_capstone"}


class ThirdTail(Tail):
    def __init__(self, rows):
        super().__init__([])
        self.ids={r["record_id"] for r in rows}

    def boundary(self,row,p):
        result=[]
        if row["stratum"]=="canonical-base":
            for address in p["incidence"]:
                hits=[]
                for col in ("nodes","edges","higher_cells"):
                    for native in self.c.atlas[col]:
                        if native["id"]==address:hits.append({"collection":col,"payload":native})
                require(hits,"canonical boundary address absent")
                result.append({"native_term":address,"actual_occurrences":hits,"native_binding_supplied":False})
        else:
            base=Path(row["source_address"]["path"]).parent
            for address in p["incidence"]:
                hits=[]
                for col in ("nodes","edges","higher_cells"):
                    path=str(base/(col+".jsonl"))
                    if self.s.path(path).exists():
                        index=self.s.by_id(path,col)
                        if address in index:
                            native,ref=index[address];hits.append({"collection":col,"payload":native,"source_ref":ref})
                result.append({"native_term":address,"actual_occurrences":hits,"native_binding_supplied":False,
                               "unresolved_namespace":None if hits else "external or native symbolic address; no map inferred"})
        return result

    def adjudicate(self,row):
        require(row["record_id"] in self.ids,"outside individually frozen exception allocation")
        p,ref=self.s.selected_occurrence(row);rid=p["id"];refs=[ref];operand=None;scope="";extra={}
        if rid in LITERAL_ROUTES:
            path="apoly/"+LITERAL_ROUTES[rid]+".py";refs.append(self.exact_dict(path,p))
            for w in p["works"]:
                wp=f"work-{w}.md";require(re.search(rf"^#\s*Work\s+{w}\b",self.s.text(wp),re.M),"archival Work header mismatch");refs.append(self.s.ref(wp))
            scope="Exact native publication/derivation Work block: historic proof, cleanroom, closure and analytic-horn labels remain source attribution, not a new proof or a general closed frontier."
        elif rid in LITERAL_CELLS:
            path="apoly/"+LITERAL_CELLS[rid]+".py";env=self.env(path)
            if rid=="dccH11":
                fn=next(n for n in self.tree(path).body if isinstance(n,ast.FunctionDef) and n.name=="atlas_payload")
                calls=next(n.value for n in fn.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="new_edges" for t in n.targets))
                require(all(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=="edge" for n in calls.elts),"publication edge factory differs")
                operand=[ast.literal_eval(n.args[0]) for n in calls.elts]
                require(operand==list(range(1,13)),"publication edge order differs")
                env["new_edges"]=[{"id":f"dccP{i:02d}"} for i in operand]
            refs.append(self.exact_dict(path,p,env))
            scope="Exact native literal publication or primitive-shift cell with its actual addressed boundary; no new analytic, coefficient, determinant or coherence upgrade."
        elif rid.startswith(("sorH","dffH","dccH")):
            stem=("singular_oriented_grove_relation_atlas" if rid.startswith("sor") else
                  "derived_formal_fold_atlas_grammar" if rid.startswith("dff") else "defect_correspondence_relation_atlas")
            path="apoly/"+stem+".py";env=self.env(path);operand=next(x for x in env["NEW_HIGHER"] if x[0]==rid)
            if rid.startswith("sor"):identifier,name,incidence=operand;env.update(identifier=identifier,name=name,incidence=incidence)
            elif rid.startswith("dff"):i,n,inc=operand;env.update(i=i,n=n,inc=inc)
            else:identifier,name,incidence,status=operand;env.update(identifier=identifier,name=name,incidence=incidence,status=status)
            refs.append(self.exact_dict(path,p,env))
            scope="Exact named native higher-table entry and all ordered incidence addresses. Singular visible/silent, tangent/contact, determinant, formal-tower, search-ingestion and selector-information roles remain distinct; named comparison is not a supplied filler."
        elif rid.startswith("ac-h"):
            path="apoly/admissibility_curvature_promoted_atlas.py";env=self.env(path);k=int(rid.split("h")[1])-1
            n,inc,r,st=env["HIGHER"][k];operand=[n,inc,r,st];env.update(k=k,n=n,inc=inc,r=r,st=st)
            refs.append(self.exact_dict(path,p,env));scope="Native normalized-section Bianchi/gauge or admissibility Beck-Chevalley request; quadratic curvature, kernel action and cone-cartesianness guards are not discharged by the boundary declaration."
        elif rid.startswith("kcn-h"):
            path="apoly/kahler_comparison_nerve_promoted_atlas.py";env=self.env(path);index=int(rid.split("h")[1])-1
            name,keys,rank,status=env["HIGHER_SPECS"][index];operand=[name,keys,rank,status]
            edge_id={x[0]:f"c{436+i}" for i,x in enumerate(env["EDGE_SPECS"])}
            env.update(index=index,name=name,keys=keys,rank=rank,status=status,edge_id=edge_id)
            refs.append(self.exact_dict(path,p,env));scope="Actual metric/Parseval or shared-coupling-response boundary. Parseval remains coefficient/receiver guarded; the shared-coupling higher response jet is explicitly open, not filled by common endpoint names."
        elif rid.startswith("CNL-GRADIENT-PROOF-PATH-"):
            source="evidence/C5-contraction-higher-cells-v1.json";i=int(rid.rsplit("-",1)[1])-1;operand=self.data(source)["gradient_routes"][i]
            expected={"id":rid,"evidence":source,"role":"gradient-proof-path","status":"retained-even-after-minimization",
                      "witness":operand,"nodes":["cnl-p1061"],"works":[2169]}
            require(p==expected and self.c.nodes["cnl-p1061"]["carrier"]=="ContractionHigherCells","gradient source projection differs")
            refs += [self.s.ref(source,json_pointer=f"/gradient_routes/{i}"),self.s.ref("apoly/coefficiented_native_lift_promoted_atlas.py",line=388)]
            scope="Exact signed monomial quotient and chosen ordered gradient path retained even after minimization. Source/target faces and sign are proof-choice data, not a canonical contraction or arbitrary deletion permission."
        elif rid.startswith("RH-HELDOUT-"):
            source="evidence/Relative-handle-search-native-reveal-v1.json";data=self.data(source);name=rid.removeprefix("RH-HELDOUT-")
            operand={"outcome":data["outcomes"][name],"witness":data["witnesses"][name]}
            path="apoly/relative_handle_campaign_close.py"
            refs += [self.s.ref(source,json_pointer=f"/witnesses/{name}"),self.exact_dict(path,p,self.env(path,name=name,value=operand["outcome"],reveal=data))]
            scope="Frozen native heldout reveal, not a new predictive test. Boundary rank, path cofiber, Smith matrix, Fitting ideal, occurrence distinction, invariant algebra and added acyclic pair each retain their own displayed native witness and polarity."
        elif rid=="rrsj-theory-109":
            path="apoly/residual_relift_atlas.py";refs.append(self.exact_dict(path,p));refs.append(self.s.ref(p["evidence"]))
            scope="Central ResidualReliftSecondJetDescent campaign-carrier declaration at relative rank four, not an instantiated descent object or second-jet theorem."
        elif rid.startswith("RRSJ-HELDOUT-"):
            path="apoly/residual_relift_atlas.py";sp="evidence/Residual-relift-heldout-higher-search-v1.json";fp="evidence/Residual-relift-reflection-prospective-freeze-v1.json"
            search,freeze=self.data(sp),self.data(fp);operand=next(r for r in freeze["heldouts"] if "RRSJ-HELDOUT-"+r["id"]==rid)
            refs += [self.s.ref(sp),self.s.ref(fp),self.exact_dict(path,p,self.env(path,row=operand,search=search))]
            scope="Actual frozen relift-without-fold target and native typed-unresolved verdict; a missing prerequisite in the fixed grammar is not a universal obstruction or native relift."
        elif rid=="ATLAS:T127:adapter:004":
            source="theory127-joint-comparison-panel.json";operand=self.data(source)["promoted_adapters"][4]
            require(operand=={"guard":"right dualizable bimodule and shadow","name":"morita.trace-close","proof":"finite Morita laboratory"},"unreviewed Morita closure operand")
            require(p=={"id":rid,"authority":"native","payload":operand,"role":"guarded adapter","status":"native-promoted-scoped"},"adapter wrapper differs")
            refs += [self.s.ref(source,json_pointer="/promoted_adapters/4"),self.s.ref("apoly/theory127_integration.py"),self.s.ref("apoly/theory127_joint_comparison.py")]
            scope="Morita trace-close signature requires the actual right-dualizable bimodule and shadow. The finite laboratory proof label does not instantiate these hypotheses on an arbitrary receiver."
        elif rid=="t140-h-reflection":
            path="apoly/theory140_integration.py";refs.append(self.exact_dict(path,p))
            scope="Exactly the five semantic visibility edges 15 through 19, with heuristic-nonproof authority; a three-input visibility join is not a coherence proof."
        elif rid=="t141-h-reflect-00":
            source="theory141-reflection-panel.json";operand=self.data(source)["cells"][0];path="apoly/theory141_integration.py";env=self.env(path)
            edges=self.env("apoly/theory141_reflection.py")["EDGE_DATA"];refs.append(self.s.ref("apoly/theory141_reflection.py"))
            pair_to_edge={frozenset((s,t)):f"t141-e-rel-{i:02d}" for i,(s,t,_st,_law) in enumerate(edges)}
            cycle=operand["cycle"]
            expected={"id":rid,"name":operand["name"],"rank":len(cycle),"status":operand["status"],
                "incidence":[pair_to_edge[frozenset((a,b))] for a,b in zip(cycle,cycle[1:]+cycle[:1])]}
            require(p==expected,"native unordered-pair cycle-to-edge projection differs")
            refs += [self.s.ref(source,json_pointer="/cells/0"),self.s.ref(path,line=135)]
            scope="Native five-vertex poly-typed-fold cycle preserves ordered relation incidences; guarded coherence is an obligation, not an inhabited composite or filler."
        elif rid=="t143-h-cycle-T143-RC-5":
            source="theory143-cycle-search-panel.json";data=self.data(source);operand=next(r for r in data["residual_basis"] if r["id"]=="T143-RC-5")
            path="apoly/theory143_atlas.py";refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,row=operand))]
            scope="Valuation/condensed residual-basis contact with native open-comparison status, not an exact comparison across incompatible coefficient/completion receivers."
        elif rid in ("P6225","P6226","P6227"):
            source="theory149-interaction-calculus-panel.json";name=p["title"];operand=next(r for r in self.data(source)["rules"] if r["name"]==name)
            require(name in ("Refine","Coarsen","ResidualTransport"),"unallocated interaction signature")
            path="apoly/theory149_atlas.py";refs += [self.s.ref(source),self.s.ref("apoly/typed_interactions.py"),self.exact_dict(path,p,self.env(path,rule=DeclaredFields(operand)),omit_id=True)]
            # Verify these native signatures against their actual rule() arguments,
            # not merely a same-named panel row.
            tree=self.tree("apoly/typed_interactions.py");calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=="rule" and n.args and isinstance(n.args[0],ast.Constant) and n.args[0].value==name]
            require(len(calls)==1,"native rule address ambiguous");args=[ast.literal_eval(a) for a in calls[0].args]
            require(operand["input_sorts"]==list(args[1]) and operand["output_sort"]==args[2] and operand["guards"]==list(args[3]),"native interaction signature differs")
            scope="Refine requires a comparison map; Coarsen requires retraction or residual; binary ResidualTransport requires a naturality square. The native apply method accepts witness/discharge strings and checks preserved axes only against its first input; all actual map, coinput and witness validation remains due."
            extra["all_uninstantiated_slots"]=[{"slot":i,"sort":x} for i,x in enumerate(p["input_sorts"])]
        elif rid=="P6872":
            source="theory152-interactions-panel.json";data=self.data(source);operand=next(r for r in data["strict"]+data["relaxed"] if "T152Route"+r["name"]==p["name"])
            path="apoly/theory152_atlas.py";refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,row=operand),omit_id=True)]
            require(p["arity"]==len(p["input_sorts"])+1 and p["semantic_executable"] is False,"native nonexecuting arity defect absent")
            extra.update(well_formed_input_arity=False,executable_binding_admissible=False)
            scope="RootDatumToCharacter source route counts all four steps as arity but gives three coinputs. Preserve the malformed nonexecuting archival declaration; a new typed signature is needed for executable admission."
        elif rid in ("P13720","P13727","P13732"):
            path="apoly/theory173_publication.py";fn=next(n for n in self.tree(path).body if isinstance(n,ast.FunctionDef) and n.name=="grammar_schema_rows")
            table=ast.literal_eval(next(n.value for n in fn.body if isinstance(n,ast.Return)))
            name,inputs,output,status=next(r for r in table if "T173"+r[0]==p["name"]);operand=[name,inputs,output,status]
            guards=literal_assignment(self.tree(path),"guards","grammar_rows")
            env=self.env(path,name=name,inputs=inputs,output=output,status=status,guards=guards,__receipt_resolver__=lambda w:"evidence/Theory173-combined-integration-synthesis-v1.json" if w==10776 else None)
            refs += [self.exact_dict(path,p,env,omit_id=True),self.s.ref(p["evidence"])];extra["all_uninstantiated_slots"]=[{"slot":i,"sort":x} for i,x in enumerate(inputs)]
            scope="TransferM7, relative Spencer and derived-fibre native signatures retain their CDGA/tree, smooth-base or family/fibre operands. An executable flag supplies no native contraction, geometric smooth-base hypothesis or Tor-compatible comparison."
        elif rid=="t155-metric":
            path="apoly/theory155_search.py";refs += [self.exact_dict(path,{**p,"collection":"nodes"}),self.s.ref("apoly/theory155_atlas.py",line=238)]
            scope="Wonderful logarithmic metric finite search overlay, at its real-coefficient local three-point chart and retained shape residual; this does not supply arbitrary categorical or global metric comparison."
        elif rid in ("t158-h-curved","t158s-h-natural"):
            supplement=rid.startswith("t158s");path="apoly/theory158_supplement_atlas.py" if supplement else "apoly/theory158_atlas.py"
            source="theory158-supplement-reflection-panel.json" if supplement else "theory158-reflection-panel.json";key="overlay" if supplement else "base_overlay"
            data=self.data(source);hits=[r for r in data[key] if r["id"]==rid];require(len(hits)==1,"native overlay absent");operand=hits[0]
            expected={k:v for k,v in operand.items() if k!="collection"}
            evidence="evidence/Theory158-supplement-reflection-v1.json" if supplement else "evidence/Theory158-reflection-theorem-v1.json"
            expected.setdefault("evidence",evidence)
            require(operand["collection"]=="higher_cells" and p==expected,"native overlay projection differs")
            refs += [self.s.ref(source),self.s.ref(path,line=242 if supplement else 310),self.s.ref(p["evidence"])]
            require(p["fiber"]["authority"]=="heuristic-only" and "rank" not in p,"native rankless proposal scope changed")
            scope="Rankless heuristic candidate horn between the actual two named operands. Rank absence is not forged into a dimension; the curved or naturality filler remains a proposal."
        elif rid.startswith("t168-h-interaction-"):
            source="theory168-interaction-matrix.json";data=self.data(source)
            operand=next(r for r in data["rows"] if "t168-h-interaction-"+r["source"]+"-"+r["target"]==rid)
            path="apoly/theory168_publication.py";nid="t168-interaction-"+operand["source"]+"-"+operand["target"]
            refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,row=operand,nid=nid))]
            scope="Actual Hodge-tree or arithmetic-search interaction row with its source/target lane nodes and comparison node; a matrix status is source attribution, not a new inter-lane functor."
        elif rid=="t168-nerve-cube-search-f0-0":
            source="theory168-naturality-comparison-nerve.json";operand=next(r for r in self.data(source)["filled_squares"] if "t168-nerve-"+r["id"]==rid)
            path="apoly/theory168_publication.py";refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,item=operand))]
            scope="A rank-two face within a named search cube, not the rank-three cube itself. Its four ordered arrows register deterministic paid observations; metadata commutation supplies no geometric naturality."
        elif rid=="t196-cell-morphism-CM06":
            source="theory196-coordinate-morphisms.json";hits=[(i,r) for i,r in enumerate(self.data(source)["morphisms"]) if r["id"]=="CM06"];require(len(hits)==1,"CM06 ambiguous");i,operand=hits[0]
            higher=LaterHigher();higher.s=self.s;refs += [self.s.ref(source,json_pointer=f"/morphisms/{i}")]+higher.morphism_binding(196,p,operand,Path(row["source_address"]["path"]).parent)
            path="apoly/theory196_publication.py";refs.append(self.exact_dict(path,p,self.env(path,m=operand,inc=p["incidence"])))
            scope="Exact CM06 Hodge diagonal-sum source and target, distinguished from same-named CM07; ordered coordinate extraction is not geometric realization or Hodge reconstruction."
        elif re.fullmatch(r"t(224|225|228)-e-benchmark-\d+",rid):
            n=int(rid[1:4]);version={224:2,225:3,228:6}[n];index=int(rid.rsplit("-",1)[1]);source=f"benchmark-clients/manifest-v{version}.json"
            entry=self.data(source)["clients"][index-1];spec=self.data(entry["path"])
            require(entry["path"]==p["evidence"] and entry["digest"]==spec["digest"],"historical benchmark spec mismatch")
            slug=re.sub(r"[^a-z0-9]+","-",spec["client_id"].lower()).strip("-");node=f"t{n}-benchmark-"+slug;path=f"apoly/theory{n}_publication.py"
            refs += [self.s.ref(source,json_pointer=f"/clients/{index-1}"),self.s.ref(entry["path"]),self.exact_dict(path,p,self.env(path,index=index,entry=entry,node=node,nid=node))];operand=spec
            scope="Immutable historical v2/v3/v6 standing-client spec and halo membership, not the current mutable registry; hard obligations remain open and reflects is not proof reflection."
        elif rid=="t228-e-client-halo-registry":
            path="apoly/theory228_publication.py";operand=next(r for r in literal_assignment(self.tree(path),"clients","atlas_additions") if r[0]=="halo-registry")
            slug,title,status=operand;refs += [self.exact_dict(path,p,self.env(path,slug=slug,title=title,status=status,evidence="theory228-halo-registry.json"))]
            scope="Declared halo-registry client with a historically absent artifact path. The missing file is retained as address debt; this exact edge does not establish that the source artifact exists or proves a benchmark result."
            extra["evidence_path_exists"]=self.s.path(p["evidence"]).exists()
        elif rid in ("T229-HALO-BLIND-HODGE","T229-HALO-HALO-SYNTHESIS"):
            source=p["evidence"];operand=self.data(source)
            expected={"id":rid,"role":"benchmark-halo","status":"hard-state-open","evidence":source,"route":[operand["id"],operand["role"]],"authority":"manual-advisory","residual":"standing obligations remain open"}
            require(p==expected,"halo packet projection differs");refs += [self.s.ref(source),self.s.ref("apoly/theory229_publication.py",line=326)]
            scope="Actual historical blind Hodge or halo-synthesis advisory packet; all standing obligations remain open, and this is not a fresh sentinel or hard-state discharge."
        elif rid in ("T242-SUCCESSOR-01","T242-SUCCESSOR-03"):
            source="theory242-synthesis.json";i=int(rid.rsplit("-",1)[1]);operand=self.data(source)["successor_frontier"][i-1];path="apoly/theory242_publication.py"
            refs += [self.s.ref(source,json_pointer=f"/successor_frontier/{i-1}"),self.exact_dict(path,p,self.env(path,i=i,text=operand,rid=rid))]
            scope="Open mixed Hessian/higher deformation or native semistable Gauss-Manin/V-filtration successor. The identical request is its residual; no contour or producer is supplied."
        elif rid=="t248-e-bridge-t247-client-hodge-t248-client-relative":
            path="apoly/theory248_publication.py";bridges=literal_assignment(self.tree(path),"bridges","atlas_bundle")
            require((p["source"],p["target"]) in bridges,"native bridge tuple absent")
            source="atlas-deltas/theory247/atlas/nodes.jsonl";native=self.s.by_id(source,"nodes");require(p["source"] in native,"native parent source absent")
            refs += [native[p["source"]][1],self.exact_dict(path,p,self.env(path,source=p["source"],target=p["target"]))]
            scope="Guarded historical Hodge-to-relative client inheritance explicitly not identification. Split-sum, selected class, Chow-versus-equation descent and branch/deck guards remain; no universal Hodge cycle producer."
        else:raise ValueError("new individual source reading required: "+rid)
        claim={"native_record":p,"native_operand":operand,"operative_scope":scope,**extra}
        if row["collection"]=="higher_cells":claim["actual_boundary_roles"]=self.boundary(row,p)
        return complete(row,self.wrap(row,claim,refs,kernel="Theory259-individually-bound-source-tail"),"ThirdTail")


def run(write=False):
    started=datetime.now(timezone.utc).isoformat();start=time.monotonic()
    ids={r["record_id"] for r in json.loads((ROOT/EXCEPTIONS).read_text())["records"]};rows=[r for r in selected() if r["record_id"] in ids]
    engine=ThirdTail(rows);out=[];errors=[]
    for row in rows:
        try:out.append(engine.adjudicate(row))
        except ERRORS as error:errors.append({"record_id":row["record_id"],"reason":str(error)})
    pins={};snapshot(pins,engine.s)
    summary={"schema":"Theory259-individual-tail-v1","allocated":len(rows),"completed":len(out),"exceptions":errors,
        "by_collection":dict(Counter(r["collection"] for r in out)),"source_pins":pins,
        "input_exception_sha256":file_sha(ROOT/EXCEPTIONS),"started_utc":started,
        "finished_utc":datetime.now(timezone.utc).isoformat(),"script_elapsed_seconds":time.monotonic()-start,
        "mathematical_claims_verified":0,"fresh_mathematical_results":0,"automatic_promotions":0}
    if write:
        require(not errors,"cannot freeze unresolved tail")
        install(OUTPUT,gzip.compress("".join(json.dumps(r,sort_keys=True)+"\n" for r in out).encode(),mtime=0))
        summary.update(decision_records=OUTPUT,decision_records_sha256=file_sha(ROOT/OUTPUT),
            code_sha256=file_sha(ROOT/"apoly/theory259_bulk_tail.py"),argument_sha256=file_sha(ROOT/"theory259-bulk-tail.md"))
        install(SUMMARY,json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if k!="source_pins"},indent=2))


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");run(parser.parse_args().write)
