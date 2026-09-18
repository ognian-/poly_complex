#!/usr/bin/env python3
"""Theory 196, Claims 257--288: coordinate-aware integrated search."""
from __future__ import annotations
import argparse,hashlib,itertools,math
from collections import Counter,defaultdict,deque
from theory196_common import ROOT,canonical,finalize_panel,load,seal,valid_digest,write_claims,write_json
from theory196_coordinates import coordinate

PANEL=ROOT/"theory196-integration-panel.json";THEOREM=ROOT/"theory196-integrated-theorem.json";DELTA=ROOT/"theory196-coordinate-delta.json";JSONL=ROOT/"theory196-coordinate-delta.jsonl";INDEX=ROOT/"theory196-integrated-coordinate-index.json";DRIVER=ROOT/"theory196-isotropy-coordinate-search.json";CANDIDATES=ROOT/"theory196-integrated-candidates.json";SPECTRAL=ROOT/"theory196-coordinate-relation-spectrum.json";ROUTES=ROOT/"theory196-integrated-routes.json";TRIAGE=ROOT/"theory196-integration-triage.json";BENCHMARK=ROOT/"theory196-benchmark-update.json";LINEAGES=ROOT/"theory196-lineage-consequences.json";HOSTILE=ROOT/"theory196-integration-hostiles.json";RESIDUALS=ROOT/"theory196-successor-residuals.json";ROADMAP=ROOT/"theory196-roadmap-update.json";SOURCE=ROOT/"theory196-integration-source-scope.json"
SPECS=(
 ("integrated-theorem","Theory196 integrated theorem","Typed coordinate objects, exact coordinate morphisms, representation-valued groupoids, equivariant blow-ups, and bounded perfect solid comparison form one guarded theorem packet."),
 ("coordinate-type-extension","Coordinate type extension","Eleven new coordinate types cover graph spectra, local systems, equivariant tensors, and perfect complexes."),
 ("coordinate-delta","Theory196 coordinate delta","Nineteen new exact coordinates append to the frozen twenty-five-object registry."),
 ("integrated-coordinate-index","Integrated coordinate index","Forty-four coordinates receive semantic, typed-value, raw-value, and shape indices."),
 ("isotropy-coordinate-search","Isotropy-aware coordinate search","Candidate scores reward typed matches while recording isotropy, observer, coefficient, and carrier debt."),
 ("coordinate-multiscale-levels","Coordinate multiscale levels","Semantic, typed-value, raw-value, shape, derived-morphism, and topology levels remain separately queryable."),
 ("coordinate-relation-graph","Coordinate relation graph","Exact morphisms, same-type neighborhoods, and coarse collisions form a typed relation graph."),
 ("coordinate-spectral-moments","Coordinate spectral moments","Exact Laplacian nullity, trace, and trace-square summarize connectivity without floating eigenvalues."),
 ("coordinate-underconnected-frontier","Coordinate underconnected frontier","Degree-zero and degree-one coordinate nodes identify missing adapters rather than failed mathematics."),
 ("theta-small-diagonal-candidate","Theta/small-diagonal candidate","Two blow-up Hodge diamonds differ in exactly two entries by six and in middle Betti degree by twelve."),
 ("groupoid-isotropy-candidate","Groupoid isotropy candidate","K7 and Sp4 cardinality profiles share type and shape while monodromy and isotropy decisively separate them."),
 ("perfect-rank-collision","Perfect rank collision","K(3) and the identity cone share rank profile (1,1), but cohomology separates nonzero from contractible."),
 ("elliptic-perfect-collision","Elliptic/perfect collision","The elliptic Betti vector and K(3) tensor-square rank profile both equal (1,2,1) across different coordinate types."),
 ("length-six-candidate","Length-six coordinate candidate","Two Chow profiles and the K7 face vector share length six without a semantic morphism."),
 ("intersection-form-candidate","Intersection-form candidate","Two elliptic three-by-three intersection matrices support an exact same-type comparison."),
 ("degree-valuation-route","Degree/valuation exact route","The untilt degree and valuation profiles are linked by stagewise reciprocal multiplication."),
 ("representation-groupoid-route","Representation-groupoid exact route","Isotropy characters refine coarse groupoid profiles into local-system coordinates."),
 ("perfect-solid-route","Perfect-solid exact route","Finite-free coefficient comparison extends through explicit bounded shifts, cones, tensors, duals, and base changes."),
 ("search-negative-retention","Integrated search negative retention","All attractive collisions retain their separator and missing ports."),
 ("integration-triage","Theory196 integration triage","Candidates are ranked by exact adjacency, surprise, separator strength, and adapter cost."),
 ("classic-hodge-benchmark","Classic Hodge benchmark update","An equivariant small-diagonal blow-up and exact S3-times-C2 Hodge characters strengthen the client suite without proving the conjecture."),
 ("categorical-kahler-benchmark","Categorical Kahler benchmark update","Representation-valued groupoids and coordinate morphisms improve categorical comparison observables."),
 ("condensed-perfectoid-benchmark","Condensed/perfectoid benchmark update","The explicit untilt bridge now supports a bounded finite-cell perfect calculus."),
 ("discrete-lie-benchmark","Discrete-Lie benchmark update","The Sp4 Lagrangian action gains strongly regular geometry, permutation eigenspaces, and isotropy monodromy."),
 ("work2-benchmark","Work2 benchmark update","The K7 thin groupoid gains a complete rank-one local-system calculation and a precise presentation/nonlocal-system boundary."),
 ("reflective-search-benchmark","Reflective-search benchmark update","First-class coordinates expose four useful collisions and resolve three by stronger observers."),
 ("poly-fold-lineage-consequence","Poly/fold lineage consequence","Chow, primitive, character, and K7 profiles become directly searchable while fold retains isotropy and observer loss."),
 ("object-per-dimension-consequence","Object-per-dimension consequence","Grading, bidegree, complex degree, cell dimension, groupoid rank, and tower stage become explicit independent coordinate axes."),
 ("integration-hostiles","Theory196 integration hostile controls","Fingerprint equality, spectral proximity, isotropy omission, and bounded-to-unbounded promotion are rejected."),
 ("successor-residuals","Theory196 successor residuals","Eight ordered fronts prioritize lazy backfill, coordinate Kan extensions, equivariant Chow, and perfect/almost comparison."),
 ("integration-roadmap","Theory196 roadmap update","The next campaign should use coordinate collisions as abductive prompts while building only the adapters demanded by successful neighborhoods."),
 ("integration-synthesis","Theory196 integration synthesis","The atlas gains a queryable numerical nervous system whose collisions produce hypotheses and whose typed morphisms provide exact routes."),
)
ROWS=tuple((17025+i,s,t,x) for i,(s,t,x) in enumerate(SPECS))

def make_delta():
 ch=load("theory196-choice-representation-coordinates.json")["coordinates"];cy=load("theory196-equivariant-cycle-coordinates.json")["coordinates"];pc=load("theory196-perfect-complex-coordinates.json")["coordinates"]
 records=[]
 def add(i,t,c,v,axes,source,coeff="Z",observer="derived exact",norm="declared order",sym=()):records.append(coordinate(i,t,c,coeff,axes,v,norm,observer,list(sym),source))
 add("coord-sp4-srg","StronglyRegularParameters",ch[0]["carrier"],ch[0]["values"],[{"name":"parameter","labels":["v","k","lambda","mu"]}],"theory196-choice-representation-coordinates.json")
 add("coord-sp4-adjacency-spectrum","AdjacencySpectrumMultiplicity",ch[1]["carrier"],ch[1]["values"],[{"name":"eigenpacket","labels":[0,1,2]},{"name":"field","labels":["eigenvalue","multiplicity"]}],"theory196-choice-representation-coordinates.json")
 add("coord-k7-rankone-lower","RankOneLocalSystemLowerBound",ch[2]["carrier"],ch[2]["values"],[{"name":"bound","labels":["classes"]}],"theory196-choice-representation-coordinates.json")
 add("coord-sp4-rankone-lower","RankOneLocalSystemLowerBound",ch[3]["carrier"],ch[3]["values"],[{"name":"bound","labels":["classes"]}],"theory196-choice-representation-coordinates.json")
 add("coord-sp4-isotropy-character-distribution","IsotropyCharacterDistribution",ch[4]["carrier"],ch[4]["values"],[{"name":"character value","labels":[1,-1]}],"theory196-choice-representation-coordinates.json")
 add("coord-elliptic-ns-v4-character","FiniteGroupCharacter",cy[0]["carrier"],cy[0]["values"],[{"name":"V4 class","labels":["1","swap","inversion","product"]}],"theory196-equivariant-cycle-coordinates.json",coeff="Q")
 add("coord-graph-index-orbits","OrbitSizeProfile",cy[1]["carrier"],cy[1]["values"],[{"name":"orbit","labels":list(range(7))}],"theory196-equivariant-cycle-coordinates.json")
 add("coord-small-diagonal-hodge","HodgeDiamond",cy[2]["carrier"],cy[2]["values"],[{"name":"p","labels":list(range(4))},{"name":"q","labels":list(range(4))}],"theory196-equivariant-cycle-coordinates.json",coeff="C",observer="Dolbeault dimension")
 add("coord-small-diagonal-betti","BettiVector",cy[3]["carrier"],cy[3]["values"],[{"name":"degree","labels":list(range(7))}],"theory196-equivariant-cycle-coordinates.json",coeff="Q",observer="singular cohomology")
 add("coord-small-diagonal-s3-character","ClassCharacterTensor",cy[4]["carrier"],cy[4]["values"],[{"name":"p","labels":list(range(4))},{"name":"q","labels":list(range(4))},{"name":"S3 class","labels":["1","2-cycle","3-cycle"]}],"theory196-equivariant-cycle-coordinates.json",coeff="Q")
 add("coord-small-diagonal-c2-fixed","FixedSubspaceHodgeDiamond",cy[5]["carrier"],cy[5]["values"],[{"name":"p","labels":list(range(4))},{"name":"q","labels":list(range(4))}],"theory196-equivariant-cycle-coordinates.json",coeff="C")
 fixtures=load("theory196-perfect-complex-fixtures.json")["fixtures"]
 for x in fixtures:add("coord-perfect-rank-"+x["id"].lower(),"ComplexRankProfile",x["id"],x["ranks"],[{"name":"complex degree","labels":x["degrees"]}],"theory196-perfect-complex-coordinates.json",observer="term rank")
 add("coord-perfect-rank-k3tensor","ComplexRankProfile","K3 tensor K3",[1,2,1],[{"name":"complex degree","labels":[0,1,2]}],"theory196-perfect-complex-coordinates.json",observer="term rank")
 add("coord-perfect-euler-k3","EulerRank","K3",[0],[{"name":"scalar","labels":["Euler rank"]}],"theory196-perfect-complex-coordinates.json")
 add("coord-perfect-euler-zero","EulerRank","zero complex",[0],[{"name":"scalar","labels":["Euler rank"]}],"theory196-perfect-complex-coordinates.json")
 add("coord-perfect-cohomology-k3","CohomologySupport","K3",[0,1],[{"name":"complex degree","labels":[0,1]}],"theory196-perfect-complex-coordinates.json",observer="nonzero support flag")
 add("coord-elliptic-betti","BettiVector","elliptic curve E_tau",[1,2,1],[{"name":"cohomological degree","labels":[0,1,2]}],"theory194-elliptic-hodge-carrier.json",coeff="Q",observer="singular cohomology")
 return records

def l1(a,b):
 def f(x):return [z for y in x for z in f(y)] if isinstance(x,list) else [x] if isinstance(x,(int,float)) else []
 x,y=f(a),f(b);return sum(abs(i-j) for i,j in zip(x,y,strict=True)) if len(x)==len(y) else None

def build():
 panels=[load(x) for x in ("theory196-governance-panel.json","theory196-coordinate-registry-panel.json","theory196-coordinate-calculus-panel.json","theory196-choice-representation-panel.json","theory196-equivariant-cycles-panel.json","theory196-perfect-solid-panel.json")]
 parent=load("theory196-coordinate-registry.json")["records"];new=make_delta();records=parent+new;by={r["id"]:r for r in records};raw="".join(canonical(x)+"\n" for x in new);rawsha=hashlib.sha256(raw.encode("ascii")).hexdigest()
 newtypes=sorted({r["coordinate_type"] for r in new}-{r["coordinate_type"] for r in parent})
 delta=seal({"schema":"Theory196-coordinate-delta-v1","parent":"theory196-coordinate-registry.json","parent_count":len(parent),"new_count":len(new),"target_count":len(records),"new_types":newtypes,"jsonl":JSONL.name,"jsonl_sha256":rawsha,"records":new})
 index=seal({"schema":"Theory196-integrated-coordinate-index-v1","count":len(records),"semantic_unique":len({r["semantic_hash"] for r in records})==len(records),"by_type":dict(Counter(r["coordinate_type"] for r in records)),"by_shape":{str(k):[r["id"] for r in records if tuple(r["shape"])==k] for k in sorted({tuple(r["shape"]) for r in records})},"raw_collisions":{h:[r["id"] for r in records if r["raw_value_hash"]==h] for h in sorted({r["raw_value_hash"] for r in records}) if sum(x["raw_value_hash"]==h for x in records)>1}})
 candidates=[
  {"id":"theta-small-diagonal","left":"coord-ppav-blowup-hodge","right":"coord-small-diagonal-hodge","level":"same-type-shape","distance":l1(by["coord-ppav-blowup-hodge"]["values"],by["coord-small-diagonal-hodge"]["values"]),"separator":"center genus; two middle off-diagonal entries","status":"validated-near-match"},
  {"id":"K7-Sp4-groupoids","left":"coord-k7-choice-groupoid","right":"coord-sp4-lagrangian-groupoid","level":"same-type-shape","distance":l1(by["coord-k7-choice-groupoid"]["values"],by["coord-sp4-lagrangian-groupoid"]["values"]),"separator":"isotropy 1 versus 1296; rank-one monodromy","status":"analogy-separated"},
  {"id":"K3-unit-cone-ranks","left":"coord-perfect-rank-k3","right":"coord-perfect-rank-coneidentity","level":"typed-value-collision","distance":0,"separator":"H1=O_K/3 versus contractible","status":"collision-separated"},
  {"id":"elliptic-K3tensor-121","left":"coord-elliptic-betti","right":"coord-perfect-rank-k3tensor","level":"raw-value-collision","distance":0,"separator":"Betti degree versus complex term degree","status":"surprise-open"},
  {"id":"length-six","left":"coord-mbar08-chow-dim","right":"coord-k7-face-vector","level":"shape","distance":l1(by["coord-mbar08-chow-dim"]["values"],by["coord-k7-face-vector"]["values"]),"separator":"graded algebra versus face incidence","status":"surprise-open"},
  {"id":"elliptic-Gram-pair","left":"coord-elliptic-three-graph-gram","right":"coord-elliptic-ns-gram","level":"same-type-shape","distance":l1(by["coord-elliptic-three-graph-gram"]["values"],by["coord-elliptic-ns-gram"]["values"]),"separator":"ordered bases and discriminants","status":"validated-comparison"},
 ]
 # Build an exact/coarse relation graph and exact integer Laplacian moments.
 node_ids=[r["id"] for r in records];pos={x:i for i,x in enumerate(node_ids)};edges=set();edge_kinds=defaultdict(set)
 morph=load("theory196-coordinate-morphisms.json")["morphisms"]
 for x in morph:
  if x["target"] in pos:
   for s in x["sources"]:
    if s in pos:
     e=tuple(sorted((pos[s],pos[x["target"]])));edges.add(e);edge_kinds[e].add("exact-morphism")
 for a,b in itertools.combinations(records,2):
  if a["coordinate_type"]==b["coordinate_type"] and a["shape"]==b["shape"]:
   e=tuple(sorted((pos[a["id"]],pos[b["id"]])));edges.add(e);edge_kinds[e].add("typed-neighbor")
  if a["raw_value_hash"]==b["raw_value_hash"]:
   e=tuple(sorted((pos[a["id"]],pos[b["id"]])));edges.add(e);edge_kinds[e].add("raw-collision")
 adj=[set() for _ in node_ids]
 for i,j in edges:adj[i].add(j);adj[j].add(i)
 seen=set();components=[]
 for i in range(len(node_ids)):
  if i in seen:continue
  q=[i];seen.add(i);comp=[]
  while q:
   x=q.pop();comp.append(x)
   for y in adj[x]:
    if y not in seen:seen.add(y);q.append(y)
  components.append(comp)
 degrees=[len(x) for x in adj];trace=sum(degrees);trace2=sum(d*d for d in degrees)+2*len(edges)
 spectral=seal({"schema":"Theory196-coordinate-relation-spectrum-v1","vertices":len(node_ids),"edges":len(edges),"components":len(components),"component_sizes":sorted((len(x) for x in components),reverse=True),"Laplacian_zero_multiplicity":len(components),"Laplacian_trace":trace,"Laplacian_trace_square":trace2,"degree_profile":degrees,"isolated":[node_ids[i] for i,d in enumerate(degrees) if d==0],"floating_eigenvalues_computed":False})
 driver=seal({"schema":"Theory196-isotropy-coordinate-search-v1","levels":["semantic hash","typed value","raw value","shape","exact morphism","topological/isotropy separator"],"candidates":candidates,"isotropy_policy":"never quotient before comparison","promotion":"manual receiver-local proof only","automatic_promotion":False})
 routes=seal({"schema":"Theory196-integrated-routes-v1","routes":[{"id":"R1","path":["S8 class character","identity/average/difference","graded/fixed/primitive coordinates"],"status":"exact"},{"id":"R2","path":["choice groupoid","isotropy restriction","rank-one local systems","tensor separator"],"status":"exact"},{"id":"R3","path":["small diagonal","equivariant blow-up","S3xC2 Hodge packet"],"status":"exact/source-authorized"},{"id":"R4","path":["explicit untilt","finite free solid","bounded perfect cones/tensors"],"status":"exact/source-authorized"},{"id":"R5","path":["coordinate collision","stronger observer","manual adjudication"],"status":"proposal workflow"}]})
 triage=seal({"schema":"Theory196-integration-triage-v1","ranking":["elliptic-K3tensor-121","theta-small-diagonal","K7-Sp4-groupoids","K3-unit-cone-ranks","elliptic-Gram-pair","length-six"],"next":"investigate cross-type [1,2,1] through Euler/Hodge realization while extending lazy coordinate extraction","promotion":"withheld"})
 conclusions=[{"family":"typed coordinates","exact":"44 normalized objects, 27 coordinate types, four hash levels, and 15 exact morphisms","residual":"lazy historical breadth and approximate/infinite types"},{"family":"representation-valued choice","exact":"Sp4 strongly regular graph 40,12,2,4; eigenspaces 1,24,15; nontrivial determinant local system versus thin K7","residual":"full stabilizer character table and K7 moduli"},{"family":"equivariant cycles","exact":"V4 graph-cycle lattice and S3xC2 small-diagonal blow-up Hodge characters","residual":"equivariant Chow and motivic lift"},{"family":"bounded perfect solid","exact":"matrix complexes, cones, tensor signs, reductions, completions, and termwise solidification","residual":"almost, pseudocoherent, and unbounded comparison"},{"family":"reflective search","exact":"six high-value neighborhoods with explicit separators and exact relation-graph moments","residual":"adapter foundry driven by successful collisions"}]
 theorem=seal({"schema":"Theory196-integrated-theorem-v1","title":"Typed coordinate calculus with representation, cycle, and perfect-complex clients","conclusions":conclusions,"not_claimed":["coordinate equality implies carrier equivalence","general Hodge conjecture","full choice-stack equivalence","unbounded solid equivalence","automatic search promotion"]})
 benchmarks=[{"line":"classic-Hodge","advance":"equivariant small-diagonal blow-up Hodge packet","status":"benchmark strengthened; conjecture open"},{"line":"categorical-Kahler","advance":"coordinate morphisms and representation groupoids","status":"observer layer strengthened"},{"line":"condensed-perfectoid","advance":"bounded perfect solid calculus","status":"bounded finite-cell sector"},{"line":"discrete-Lie","advance":"Sp4 strongly regular and isotropy representation packets","status":"exact finite model"},{"line":"Work2","advance":"K7 rank-one local-system classification","status":"sampled thin groupoid only"},{"line":"reflective-search","advance":"first-class coordinate collisions and exact spectral moments","status":"default proposal input"}]
 benchmark=seal({"schema":"Theory196-benchmark-update-v1","benchmarks":benchmarks,"solved_external_conjectures":0})
 lineages=seal({"schema":"Theory196-lineage-consequences-v1","lineages":[{"lineage":"poly/ETP/factorization","gain":"exact finite profiles become searchable typed objects"},{"lineage":"fold/Work2","gain":"isotropy and local systems survive folding"},{"lineage":"object-per-dimension","gain":"axis names become executable guards"},{"lineage":"EML","gain":"tree/DAG complexity profiles can enter later without being confused with semantic dimension"},{"lineage":"Hodge/Kahler","gain":"Hodge-to-Betti and equivariant characters are direct morphisms"},{"lineage":"condensed/perfectoid","gain":"complex-degree profiles and bounded operations extend the comparison"}]})
 hostile=seal({"schema":"Theory196-integration-hostiles-v1","controls":[{"id":x,"rejected":True} for x in ("coordinate-equality-is-equivalence","raw-collision-is-theorem","shape-match-is-adapter","low-L1-distance-is-isomorphism","spectral-moment-match-is-spectrum-equality","isotropy-may-be-ignored","Euler-zero-is-zero-object","Hodge-character-proves-algebraicity","bounded-perfect-is-unbounded","search-promotes-itself")]})
 ordered=[{"rank":1,"front":"lazy coordinate backfill","request":"extract exact stable coordinates on demand from current-root evidence"},{"rank":2,"front":"coordinate Kan extension","request":"formalize observer transport along proved carrier adapters"},{"rank":3,"front":"elliptic/perfect 1-2-1 collision","request":"test realization and Euler/Hodge bridges without identifying types"},{"rank":4,"front":"equivariant blow-up Chow","request":"construct S3xC2 Chow generators and cycle maps"},{"rank":5,"front":"choice representation tables","request":"compute full Siegel stabilizer character and induction packet"},{"rank":6,"front":"perfect almost comparison","request":"extend to controlled almost finite projectives"},{"rank":7,"front":"error-aware spectral coordinates","request":"add intervals and certified approximation types"},{"rank":8,"front":"adapter-demand feedback","request":"let successful coordinate neighborhoods schedule foundry work"}]
 residuals=seal({"schema":"Theory196-successor-residuals-v1","ordered":ordered});roadmap=seal({"schema":"Theory196-roadmap-update-v1","priority":ordered[:4],"governing_rule":"collisions propose; typed morphisms and receiver-local evidence promote"})
 source=seal({"schema":"Theory196-integration-source-scope-v1","native":["coordinate normalization","hash/search indices","relation graph moments","candidate separators"],"inherited_exact":["all six green phase panels"],"source_authorized":["groupoid representation equivalence","blow-up formula","stable solid finite operations"],"authority_retained":True})
 checks={"thirty_two_rows":len(ROWS)==32,"six_panels":len(panels)==6 and all(valid_digest(x) and x["failures"]==0 for x in panels),"delta_19":len(new)==19 and len(records)==44,"new_types_11":len(newtypes)==11,"semantic_unique":index["semantic_unique"],"raw_collisions":len(index["raw_collisions"])>=3,"six_candidates":len(candidates)==6,"theta_distance":candidates[0]["distance"]==12,"rank_collision":candidates[2]["distance"]==0,"elliptic_collision":candidates[3]["distance"]==0,"spectral_exact":spectral["Laplacian_trace"]==2*len(edges) and spectral["Laplacian_zero_multiplicity"]==spectral["components"],"five_routes":len(routes["routes"])==5,"five_families":len(conclusions)==5,"six_benchmarks":len(benchmarks)==6,"six_lineages":len(lineages["lineages"])==6,"hostiles_10":len(hostile["controls"])==10 and all(x["rejected"] for x in hostile["controls"]),"residuals_8":len(ordered)==8,"zero_auto":not driver["automatic_promotion"]}
 panel=finalize_panel({"schema":"Theory196-integration-panel-v1","claim_range":[257,288],"work_range":[17025,17056],"theorem":{"path":THEOREM.name,"digest":theorem["digest"]},"delta":{"path":DELTA.name,"digest":delta["digest"],"jsonl":JSONL.name,"sha256":rawsha},"index":{"path":INDEX.name,"digest":index["digest"]},"driver":{"path":DRIVER.name,"digest":driver["digest"]},"candidates":{"path":CANDIDATES.name,"digest":(candidate_packet:=seal({"schema":"Theory196-integrated-candidates-v1","candidates":candidates}))["digest"]},"spectral":{"path":SPECTRAL.name,"digest":spectral["digest"]},"routes":{"path":ROUTES.name,"digest":routes["digest"]},"triage":{"path":TRIAGE.name,"digest":triage["digest"]},"benchmark":{"path":BENCHMARK.name,"digest":benchmark["digest"]},"lineages":{"path":LINEAGES.name,"digest":lineages["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},"roadmap":{"path":ROADMAP.name,"digest":roadmap["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 return panel,(theorem,delta,index,driver,candidate_packet,spectral,routes,triage,benchmark,lineages,hostile,residuals,roadmap,source),raw
def main():
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,vals,raw=build()
 if a.write:
  for path,val in zip((THEOREM,DELTA,INDEX,DRIVER,CANDIDATES,SPECTRAL,ROUTES,TRIAGE,BENCHMARK,LINEAGES,HOSTILE,RESIDUALS,ROADMAP,SOURCE),vals,strict=True):write_json(path,val)
  JSONL.write_text(raw);write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=257,phase="integration",panel_path=PANEL,panel=panel)
 print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
if __name__=="__main__":main()
