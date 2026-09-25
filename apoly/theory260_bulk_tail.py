"""Individually allocated fourth-tranche source exceptions; no generic acceptance."""
from __future__ import annotations
import argparse, ast, gzip, json, re, time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from theory257_adjudication import ROOT,digest,file_sha,install,json_data
from theory257_role_kernels import require,literal_assignment,DeclaredFields
from theory257_noncanonical_higher import LaterHigher
from theory258_bulk_tail import Tail
from theory260_bulk_selection import selected
from theory260_bulk_review import complete, snapshot, EXCEPTIONS, ERRORS

OUTPUT="adjudication/theory260/bulk-tail-review-v1.jsonl.gz"
SUMMARY="adjudication/theory260/bulk-tail-summary-v1.json"
LITERAL_ROUTES={
    "NFM-PUB":"nonconjugate_multiplihedron_capstone",
    "CCP-J3":"canonical_comparison_relation_atlas",
    "DCC-CLEAN":"defect_correspondence_capstone",
    "TRANSVERSE-EXTENSION-CAMPAIGN":"transverse_extension_promoted_atlas",
    "SEG-DEPENDENT-PACKET":"stratified_extension_promoted_atlas",
    "CCP-FLOER":"canonical_comparison_relation_atlas", "DCC-PUB":"defect_correspondence_capstone"}
LITERAL_CELLS={"ecfH13":"exact_cotangent_floer_capstone", "nfmH14":"nonconjugate_multiplihedron_capstone",
    "dccH11":"defect_correspondence_capstone", "nfmH13":"nonconjugate_multiplihedron_capstone"}


class FourthTail(Tail):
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
        elif rid=="sorH13":
            path="apoly/singular_oriented_grove_theorem.py";fn=next(n for n in self.tree(path).body if isinstance(n,ast.FunctionDef) and n.name=="promoted_atlas_payload")
            calls=next(n.value for n in fn.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="new_edges" for t in n.targets))
            require(all(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=="atlas_edge" for n in calls.elts),"sor synthesis edge source differs")
            operand=[ast.literal_eval(n.args[0]) for n in calls.elts]
            refs.append(self.exact_dict(path,p,self.env(path,new_edges=[{"id":x} for x in operand])))
            scope="Nine actual synthesis-edge addresses retain pivot-free relation, determinant, valued-germ, signed-cancellation, tangent and native-lineage guards; publication synthesis is not a common unguarded theorem."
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
            refs.append(self.exact_dict(path,p,env));scope="Painted dependency cell combines asymptotic Schur, nested scale, family seam and equivariant-projector addresses, with open-constructor status. Four localizations do not supply a painted constructor or a simultaneous equivariant filler."
        elif rid.startswith("kcn-h"):
            path="apoly/kahler_comparison_nerve_promoted_atlas.py";env=self.env(path);index=int(rid.split("h")[1])-1
            name,keys,rank,status=env["HIGHER_SPECS"][index];operand=[name,keys,rank,status]
            edge_id={x[0]:f"c{436+i}" for i,x in enumerate(env["EDGE_SPECS"])}
            env.update(index=index,name=name,keys=keys,rank=rank,status=status,edge_id=edge_id)
            refs.append(self.exact_dict(path,p,env));scope={
                "kcn-h4":"Bounded admissibility-completion incidence: positive representation fibre, star-moment Beck-Chevalley, universal seminorm and C-star completion. No arbitrary completion or geometric Kahler comparison is supplied.",
                "kcn-h9":"Split collision-isotropy incidence retains Weyl action-groupoid stabilizers and relative finite-rank harmonic reconstruction; coarse orbit names do not identify the action groupoid.",
                "kcn-h13":"Split-polystable norm descent is closed only on its split receiver and retains the off-diagonal extension boundary as open. The one-edge incidence is not an off-diagonal response producer."}[rid]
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
            scope={"RH-HELDOUT-H02":"Frozen negative H02 reveal has contractible link, n=9 and seven path edges; a retained local link control is not a fresh homotopy theorem or universal handle deletion rule.",
                "RH-HELDOUT-H11":"Frozen negative H11 reveal retains Jacobian exp(x), -1/y and log domain y!=0. Nonlinear response and analytic branch/domain debt cannot be inferred from a common zero fibre.",
                "RH-HELDOUT-H13":"Frozen positive H13 reveal retains cellular boundary 2 and Smith factor 2, not merely rational rank. It is a source-scoped integer chain witness, not a freshly executed predictive test."}[rid]
        elif rid=="rrsj-theory-109":
            path="apoly/residual_relift_atlas.py";refs.append(self.exact_dict(path,p));refs.append(self.s.ref(p["evidence"]))
            scope="Central ResidualReliftSecondJetDescent campaign-carrier declaration at relative rank four, not an instantiated descent object or second-jet theorem."
        elif rid.startswith("RRSJ-HELDOUT-"):
            path="apoly/residual_relift_atlas.py";sp="evidence/Residual-relift-heldout-higher-search-v1.json";fp="evidence/Residual-relift-reflection-prospective-freeze-v1.json"
            search,freeze=self.data(sp),self.data(fp);operand=next(r for r in freeze["heldouts"] if "RRSJ-HELDOUT-"+r["id"]==rid)
            refs += [self.s.ref(sp),self.s.ref(fp),self.exact_dict(path,p,self.env(path,row=operand,search=search))]
            scope="Actual frozen RH4 response-without-jet question forbids LabelSecondJet while requiring MetricResidual and an analyzed metric endpoint. Its typed-unresolved result is bounded by this grammar and is not universal nonlinear-response impossibility."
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
        elif rid=="t143-h-cycle-T143-RC-4":
            source="theory143-cycle-search-panel.json";data=self.data(source);operand=next(r for r in data["residual_basis"] if r["id"]=="T143-RC-4")
            path="apoly/theory143_atlas.py";refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,row=operand))]
            scope="Norm/spectral residual-basis contact with native open-comparison status, not an exact comparison across incompatible coefficient/completion receivers."
        elif rid=="P6230":
            source="theory149-interaction-calculus-panel.json";name=p["title"];operand=next(r for r in self.data(source)["rules"] if r["name"]==name)
            require(name in ("BaseChange",),"unallocated interaction signature")
            path="apoly/theory149_atlas.py";refs += [self.s.ref(source),self.s.ref("apoly/typed_interactions.py"),self.exact_dict(path,p,self.env(path,rule=DeclaredFields(operand)),omit_id=True)]
            # Verify these native signatures against their actual rule() arguments,
            # not merely a same-named panel row.
            tree=self.tree("apoly/typed_interactions.py");calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=="rule" and n.args and isinstance(n.args[0],ast.Constant) and n.args[0].value==name]
            require(len(calls)==1,"native rule address ambiguous");args=[ast.literal_eval(a) for a in calls[0].args]
            require(operand["input_sorts"]==list(args[1]) and operand["output_sort"]==args[2] and operand["guards"]==list(args[3]),"native interaction signature differs")
            scope="BaseChange requires both a Family and BaseMap, a cartesian square and flatness or derived data. The native apply method accepts witness/discharge strings and checks preserved axes only against its first input; all actual map, coinput and witness validation remains due."
            extra["all_uninstantiated_slots"]=[{"slot":i,"sort":x} for i,x in enumerate(p["input_sorts"])]
        elif rid in ("P6877","P6879","P6884"):
            source="theory152-interactions-panel.json";data=self.data(source);operand=next(r for r in data["strict"]+data["relaxed"] if "T152Route"+r["name"]==p["name"])
            path="apoly/theory152_atlas.py";refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,row=operand),omit_id=True)]
            require(p["arity"]==len(p["input_sorts"])+1 and p["semantic_executable"] is False,"native nonexecuting arity defect absent")
            extra.update(well_formed_input_arity=False,executable_binding_admissible=False)
            scope="The selected native route counts all displayed steps as arity but declares all but the last as coinputs. Preserve the malformed nonexecuting archival declaration; a new typed signature is needed for executable admission."
        elif rid in ("P13724","P13729","P13744","P13746"):
            path="apoly/theory173_publication.py";fn=next(n for n in self.tree(path).body if isinstance(n,ast.FunctionDef) and n.name=="grammar_schema_rows")
            table=ast.literal_eval(next(n.value for n in fn.body if isinstance(n,ast.Return)))
            name,inputs,output,status=next(r for r in table if "T173"+r[0]==p["name"]);operand=[name,inputs,output,status]
            guards=literal_assignment(self.tree(path),"guards","grammar_rows")
            env=self.env(path,name=name,inputs=inputs,output=output,status=status,guards=guards,__receipt_resolver__=lambda w:"evidence/Theory173-combined-integration-synthesis-v1.json" if w==10776 else None)
            refs += [self.exact_dict(path,p,env,omit_id=True),self.s.ref(p["evidence"])];extra["all_uninstantiated_slots"]=[{"slot":i,"sort":x} for i,x in enumerate(inputs)]
            scope="FacetGauge, relative exterior resolution, multisort ETP and benchmark publication signatures retain their ordered oriented-boundary/facet, cotangent/form-degree, typed-operation/incidence and atlas/question inputs. An executable flag supplies no native contraction, geometric smooth-base hypothesis or Tor-compatible comparison."
        elif rid in ("t155-modular-parity","t155-h-strong"):
            path="apoly/theory155_search.py";refs += [self.exact_dict(path,{**p,"collection":row["collection"]}),self.s.ref("apoly/theory155_atlas.py",line=238)]
            scope="Exact native rankless search overlay: F2 proper-even pair nearby parity data or the strong-monoidal wall horn with missing affine comparison face. Default native-exact fibre attribution supplies no new object, rank or diagrammatic affine comparison functor."
        elif rid in ("t158-h-emlkernel","t158-h-benchmarks"):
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
        elif rid=="t168-nerve-cube-search-f2-0":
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
        elif rid=="T229-HALO-BLIND-KAHLER":
            source=p["evidence"];operand=self.data(source)
            expected={"id":rid,"role":"benchmark-halo","status":"hard-state-open","evidence":source,"route":[operand["id"],operand["role"]],"authority":"manual-advisory","residual":"standing obligations remain open"}
            require(p==expected,"halo packet projection differs");refs += [self.s.ref(source),self.s.ref("apoly/theory229_publication.py",line=326)]
            scope="Actual historical blind categorical-Kahler advisory packet; all standing obligations remain open, and this is not a fresh sentinel or hard-state discharge."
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
        elif rid in ("t116-h-final-closure","t119-h-final-closure","t140-h-three-track"):
            n=int(rid[1:4]);path=f"apoly/theory{n}_"+("integration.py" if n==140 else "capstone.py")
            refs.append(self.exact_dict(path,p))
            scope="Exact ordered Work-receipt closure incidence or three-track partial frontier. Independently-verified publication status does not create a simultaneous filler or solve the categorical/Hodge/Lie frontier."
        elif rid=="t142-h-macro-04":
            source="theory142-relation-panel.json";operand=self.data(source)["macrofolds"][4];path="apoly/theory142_integration.py"
            refs += [self.s.ref(source,json_pointer="/macrofolds/4"),self.exact_dict(path,p,self.env(path,i=4,m=operand))]
            scope="EML lazy macrofold retains its five members and six ordered boundary edges. Residual-preserving grouping is neither a filled analytic descent diagram nor an equivalence."
        elif rid=="ATLAS:T127:lean:015":
            source="evidence/Theory127-formal-hostile-assurance-v1.json";name=self.data(source)["formal_statements"][15]
            require(name=="rectangular_trace_identity","formal statement slot changed")
            path="apoly/theory127_integration.py";refs += [self.s.ref(source,json_pointer="/formal_statements/15"),self.exact_dict(path,p,self.env(path,index=15,name=name))]
            lean="env-lean/EnvLean/Theory127Core.lean";text=self.s.text(lean)
            statement="theorem rectangular_trace_identity {R : Type*} [CommRing R] (t : R) :\n    t + (-1) = t - 1 := by ring"
            require(statement in text,"actual Lean statement changed");refs.append(self.s.ref(lean,line=32,end_line=33))
            extra["actual_formal_statement"]=statement
            scope="Actual formal declaration is t+(-1)=t-1 in a commutative ring, not a general rectangular trace theorem, Morita equivalence or geometric comparison. No Lean build replayed."
        elif rid in ("P6240","P6242"):
            source="theory149-interaction-calculus-panel.json";data=self.data(source)
            key=("requires","Descent","Localize") if rid=="P6240" else ("obstructs","BoundaryRelift","Receiver")
            hits=[r for r in data["relations"] if (r["relation"],r["left"],r["right"])==key];require(len(hits)==1,"interaction relation ambiguous");operand=hits[0]
            native="apoly/typed_interactions.py";calls=[n for n in ast.walk(self.tree(native)) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=="RuleRelation" and len(n.args)>=4 and tuple(ast.literal_eval(x) for x in n.args[:3])==key]
            require(len(calls)==1 and ast.literal_eval(calls[0].args[3])==operand["witness"] and operand["residual"] is None,"native relation witness differs")
            path="apoly/theory149_atlas.py";refs += [self.s.ref(source),self.s.ref(native,line=calls[0].lineno),self.exact_dict(path,p,self.env(path,relation=DeclaredFields(operand)),omit_id=True)]
            scope="Named Descent-requires-Localize or BoundaryRelift-obstructs-Receiver relationship. Native relate checks vocabulary/names and records a witness string; actual localized overlap or nonzero-boundary receiver proof is still due."
            extra["all_uninstantiated_slots"]=[{"slot":i,"sort":x} for i,x in enumerate(p["input_sorts"])]
        elif rid in ("t170-boundary-dilation-5","t170-normalized-client-square"):
            source="theory170-boundary-dilation-comparison-object.json";data=self.data(source);path="apoly/theory170_publication.py"
            if rid.endswith("-5"):
                operand=data["dilations"][4];env=self.env(path,i=5,dilation=operand);pointer="/dilations/4"
            else:
                hits=[(i,r) for i,r in enumerate(data["three_automata"]["observer_squares"]) if r["id"]=="normalized-client-square"]
                require(len(hits)==1,"observer square ambiguous");i,operand=hits[0];env=self.env(path,square=operand);pointer=f"/three_automata/observer_squares/{i}"
            refs += [self.s.ref(source,json_pointer=pointer),self.exact_dict(path,p,env)]
            scope="Occurrence-cube dilation retains choice-controller multiplicity and orientation-line residual; normalized-client automata square is metadata-exact with no-proof-transfer authority. Symbolic incidence descriptors do not supply inter-lane maps."
        elif rid in ("t225-benchmark-classical-hodge","t228-benchmark-categorical-kahler"):
            n=int(rid[1:4]);version={225:3,228:6}[n];source=f"benchmark-clients/manifest-v{version}.json";slug=rid.split("-benchmark-",1)[1]
            entries=[r for r in self.data(source)["clients"] if r["client_id"]==slug];require(len(entries)==1,"historical client ambiguous");entry=entries[0];operand=self.data(entry["path"])
            require(entry["digest"]==operand["digest"] and p["carrier"]==entry["path"],"historical client digest disagrees")
            path=f"apoly/theory{n}_publication.py";env=self.env(path,entry=entry,spec=operand,node=rid)
            if n==225:refs.append(self.exact_dict(path,p,env))
            else:
                env.update(slug="benchmark-"+slug,name=entry["client_id"],status="stable-hard-state-open",carrier=entry["path"],rank=5,lineage="theory228-benchmark")
                base={k:v for k,v in p.items() if k!="features"};refs.append(self.exact_dict(path,base,env))
                require(p["features"]==[[x["id"] for x in operand["hard_obligations"]]] and 'row["features"] = [features]' in self.s.text(path),"native nested features projection changed")
            refs += [self.s.ref(source),self.s.ref(entry["path"])]
            scope="Exact immutable v3/v6 standing client and original hard-obligation list. T228's extra feature nesting is preserved, not flattened into executable inputs. All native benchmark obligations remain open."
        elif rid=="T240-HALO-01":
            source="theory240-halo.json";data=self.data(source)
            index={r["id"]:{**r,"client":c["client"]} for c in data["clients"] for r in c.get("obligations",[])}
            operand=list(index.values())[0];path="apoly/theory240_publication.py"
            require(operand["id"]=="HODGE-CYCLE-CLASS-PASSAGE","halo order changed")
            refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,i=1,row=operand))]
            scope="Historical selected-collision-sublattice Hodge advance retains integral saturation, arbitrary codimension-two classes and extension debt. It is not a fresh halo run or a hard discharge."
        elif rid=="TOK-NEW-THEOREM-00005":
            path="apoly/toric_observer_kan_promoted_atlas.py";name="MonomialResponseIndexPacket";tree=self.tree(path)
            loops=[n for n in ast.walk(tree) if isinstance(n,ast.For) and isinstance(n.target,ast.Name) and n.target.id=="name" and isinstance(n.iter,ast.Tuple) and any(isinstance(e,ast.Constant) and e.value==name for e in n.iter.elts)]
            require(len(loops)==1 and ast.literal_eval(loops[0].iter)[4]==name,"theorem source order changed")
            calls=[n for n in ast.walk(loops[0]) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=="route"]
            require(len(calls)==1 and ast.literal_eval(calls[0].args[0])=="new-theorem" and ast.literal_eval(calls[0].args[1])=="score-free-independently-promoted" and ast.literal_eval(calls[0].args[2])==(2145,2146),"theorem route source differs")
            expected={"id":rid,"role":"new-theorem","status":"score-free-independently-promoted","works":[2145,2146],"evidence":"evidence/Toric-observer-Kan-independent-reconstruction-v1.json","witness":name,"nodes":["tok-P1033","tok-P1025"]}
            require(p==expected and self.c.nodes[p["nodes"][0]]["carrier"]==name,"exact theorem-address record differs")
            refs += [self.s.ref(path,line=loops[0].lineno),self.s.ref(p["evidence"]),self.s.ref("apoly/toric_observer_kan_promoted_grammar.py",line=76)]
            scope="Fifth native theorem-address route: full-rank square exponent response/index packet. General singular/stacky toric boundary ramification remains open; source promotion is not a fresh proof or an arbitrary rectangular receiver."
        else:raise ValueError("new individual source reading required: "+rid)
        claim={"native_record":p,"native_operand":operand,"operative_scope":scope,**extra}
        if row["collection"]=="higher_cells":claim["actual_boundary_roles"]=self.boundary(row,p)
        return complete(row,self.wrap(row,claim,refs,kernel="Theory260-individually-bound-source-tail"),"FourthTail")


def run(write=False):
    started=datetime.now(timezone.utc).isoformat();start=time.monotonic()
    ids={r["record_id"] for r in json.loads((ROOT/EXCEPTIONS).read_text())["records"]};rows=[r for r in selected() if r["record_id"] in ids]
    engine=FourthTail(rows);out=[];errors=[]
    for row in rows:
        try:out.append(engine.adjudicate(row))
        except ERRORS as error:errors.append({"record_id":row["record_id"],"reason":str(error)})
    pins={};snapshot(pins,engine.s)
    summary={"schema":"Theory260-individual-tail-v1","allocated":len(rows),"completed":len(out),"exceptions":errors,
        "by_collection":dict(Counter(r["collection"] for r in out)),"source_pins":pins,
        "input_exception_sha256":file_sha(ROOT/EXCEPTIONS),"started_utc":started,
        "finished_utc":datetime.now(timezone.utc).isoformat(),"script_elapsed_seconds":time.monotonic()-start,
        "mathematical_claims_verified":0,"fresh_mathematical_results":0,"automatic_promotions":0}
    if write:
        require(not errors,"cannot freeze unresolved tail")
        install(OUTPUT,gzip.compress("".join(json.dumps(r,sort_keys=True)+"\n" for r in out).encode(),mtime=0))
        summary.update(decision_records=OUTPUT,decision_records_sha256=file_sha(ROOT/OUTPUT),
            code_sha256=file_sha(ROOT/"apoly/theory260_bulk_tail.py"),argument_sha256=file_sha(ROOT/"theory260-bulk-tail.md"),
            code_pins={p:file_sha(ROOT/p) for p in ("apoly/theory260_bulk_tail.py","apoly/theory260_bulk_review.py","apoly/theory258_bulk_tail.py","apoly/theory258_bulk_native_memory.py","apoly/theory257_role_kernels.py","apoly/theory257_noncanonical_higher.py","apoly/theory257_canonical_declarations.py")},
            argument_pins={p:file_sha(ROOT/p) for p in ("theory258-bulk-tail.md","theory259-bulk-tail.md","theory260-bulk-tail.md")},main_adjudication_status="pending")
        install(SUMMARY,json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if k!="source_pins"},indent=2))


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");run(parser.parse_args().write)
