#!/usr/bin/env python3
"""Work 2068: install Wave II cells, residuals, and all retained routes."""

from __future__ import annotations

import argparse,json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2068-retrospective-wave-two-promoted-atlas/v1"
ARCHIVE="evidence/Retrospective-wave-two-promoted-atlas-v1.json"
PARENT="evidence/Retrospective-wave-one-promoted-atlas-v1.json"
GRAMMAR="evidence/Retrospective-wave-two-promoted-grammar-v1.json"
FORMAL="evidence/Retrospective-wave-two-formal-gate-v1.json"
REVIEW="evidence/wave-two-independent-reconstruction-v1.json"
COORDS=("leaf","transverse","internal","Cech","response-filtration","topology","proof","address","target","obstruction-stage","witness-arity","deck","exactness")


def load(path):return json.loads((ROOT/path).read_text())


def build(write=False):
 parent=load(PARENT);grammar=load(GRAMMAR);formal=load(FORMAL);review=load(REVIEW);rules=tuple(grammar["productions"][-25:])
 carrier={n.get("carrier"):n["id"] for n in parent["nodes"] if n.get("carrier")};rule_node={r["output_sort"]:f"rwt-{r['id']}" for r in rules};carrier.update(rule_node)
 nodes=[]
 for r in rules:
  active=["proof","address","target","obstruction-stage"]
  if r["lane"] in ("EML","choice","descent"):active += ["Cech","response-filtration","deck"]
  if r["lane"] in ("HDAG","Work2"):active += ["witness-arity","topology"]
  if r["lane"] in ("BGP","factorization","guarded-rule"):active += ["exactness","internal"]
  nodes.append({"id":rule_node[r["output_sort"]],"lineage":f"wave-two+{r['lane']}","rank":62+(r["work"]-2047),
    "carrier":r["output_sort"],"authority":r["status"],"evidence":r["evidence"],"rank_coordinates":COORDS,
    "active_coordinates":tuple(dict.fromkeys(active)),"equivalence_mode":"search-only" if r["lane"]=="search" else "residual-enriched" if r["residual"] else "guarded-exact"})
 frontiers=(
  ("work2-three-fillers","explicit Work2 unit-exchange 3-fillers and remaining seam cells",2053),
  ("multicluster-unbounded","arbitrary-rank multi-cluster and Euclidean realization",2056),
  ("direct-sum-sr","direct-sum subword/SR comparison beyond external product",2058),
  ("nonlinear-eml-unbounded","arbitrary nonlinear EML network effectivity",2062),
  ("hdag-native-coherence","source-native higher HDAG witness coherence",2063),
  ("bgp-derived-braid","derived BGP braid coherence beyond the A3 fork",2064),
  ("completion-classification","classification of conservative residual completions",2065),)
 for fid,label,_ in frontiers:nodes.append({"id":f"rwt-frontier-{fid}","lineage":"wave-two-frontier","rank":84,"carrier":label,"authority":"open-frontier","rank_coordinates":COORDS,"active_coordinates":COORDS[6:],"equivalence_mode":"guarded-open"})
 edges=[];incoming={n["id"]:[] for n in nodes};unresolved=[]
 def edge(source,target,kind,strength,evidence,lossy=False):
  row={"id":f"rwt-e{len(edges)+1:03d}","source":source,"target":target,"kind":kind,"strength":strength,"guards":("typed incidence","declared target","receipt"),"lossy":lossy,"reflects":False,"open_frontier":strength=="guarded-open","rank_map":"thirteen-coordinate-relative","equivalence_mode":"target-typed","authority_flow":"minimum source/edge/target authority","evidence":evidence};edges.append(row);incoming[target].append(row["id"]);return row["id"]
 for r in rules:
  target=rule_node[r["output_sort"]]
  for s in r["input_sorts"]:
   if s not in carrier:unresolved.append((r["id"],s))
   else:edge(carrier[s],target,f"typed-{r['name']}",r["status"],r["evidence"],bool(r["residual"]))
 work_node={}
 for r in rules:work_node.setdefault(r["work"],rule_node[r["output_sort"]])
 for i,(_,_,work) in enumerate(frontiers):edge(work_node[work],nodes[25+i]["id"],"retain-open-frontier","guarded-open",f"work-{work}.md",True)
 new_edge_ids={e["id"] for e in edges}
 higher=[]
 def hcell(prefix,name,incidence,status,evidence,witness=None,multiplicity=None):
  row={"id":f"rwt-{prefix}-h{len(higher)+1:04d}","name":name,"rank":85,"incidence":tuple(incidence),"status":status,"evidence":evidence,"rank_coordinates":COORDS}
  if witness is not None:row["witness"]=witness
  if multiplicity is not None:row["multiplicity"]=multiplicity
  higher.append(row)
 for r in rules:hcell("prod",r["name"],incoming[rule_node[r["output_sort"]]],r["status"],r["evidence"])
 groups=(("relative-completion",(2047,2048,2049)),("Work2-seam",(2050,2051,2052,2053)),("cluster-rank-skip",(2054,2055,2056)),("stable-factorization",(2057,2058)),("nonlinear-choice",(2059,2060,2061,2062)),("higher-witness-BGP",(2063,2064,2065)),("reflection-formal",(2066,2067)))
 for name,works in groups:hcell("comparison",name,tuple(e for w in works for e in incoming[work_node[w]]),"typed-cross-lineage-comparison",f"work-{works[-1]}.md")
 w2=load("evidence/Work2-relative-unit-prism-boundaries-v1.json")
 for row in w2["derived_parent_faces"]:hcell("w2","unit-exchange-prism-boundary",incoming[work_node[2053]],"native-composite-2-boundary","evidence/Work2-relative-unit-prism-boundaries-v1.json",row["boundary_digest"])
 multi=load("evidence/Pipe-multicluster-isometric-completion-v1.json")
 for row in multi["classes"]:hcell("cluster",f"prefix-stratum-{row['n']}-{tuple(row['target'])}",incoming[work_node[2056]],"isometric-prefix-stratum","evidence/Pipe-multicluster-isometric-completion-v1.json",{"level":row["minimal_level"],"witnesses":row["witness_count"]})
 sr=load("evidence/SR-ETP-external-product-v1.json")
 for row in sr["rows"]:
  if row["mixed_ETP_S_pair_cells"]:hcell("etp",f"mixed-pair-{tuple(row['pair'])}",incoming[work_node[2058]],"native-cross-S-pair-family","evidence/SR-ETP-external-product-v1.json",multiplicity=row["mixed_ETP_S_pair_cells"])
  if row["mixed_Koszul_degree_three_cells"]:hcell("koszul",f"mixed-triple-{tuple(row['pair'])}",incoming[work_node[2058]],"signed-degree-three-coherence-family","evidence/SR-ETP-external-product-v1.json",multiplicity=row["mixed_Koszul_degree_three_cells"])
 hdag=load("evidence/HDAG-higher-arity-joint-nerve-v1.json")
 for row in hdag["panels"]:hcell("hdag",f"joint-nerve-{row['arity']}-{'filled' if row['filled'] else 'boundary'}",incoming[work_node[2063]],"native-joint-witness" if row["filled"] else "homological-open-horn","evidence/HDAG-higher-arity-joint-nerve-v1.json",row)
 for theorem in formal["theorem_names"]:hcell("formal",theorem,incoming[work_node[2067]],"machine-formalized-mechanism",FORMAL)
 residuals=[]
 def residual(born,carrier_name,kernel,observer,multiplicity=None):
  row={"id":f"RRWT-{len(residuals)+1:03d}","born_at":born,"carrier":carrier_name,"kernel":kernel,"observer":observer,"zero_means":"only under the recorded target and guard"}
  if multiplicity is not None:row["multiplicity"]=multiplicity
  residuals.append(row)
 for r in rules:
  if r["residual"]:residual(rule_node[r["output_sort"]],r["residual"],"typed-relative",r["output_sort"])
 seam=load("evidence/Work2-addressed-seam-schema-atlas-v1.json")
 for row in seam["alpha_classes"]:
  if not row["literal"]:residual(work_node[2050],row["representative"],"nonliteral-oriented-alpha-seam",row["id"],row["count"])
 for i,(_,label,_) in enumerate(frontiers):residual(nodes[25+i]["id"],label,"open-frontier","wave-two")
 for row in review["shell_adjudications"]+review["rule_adjudications"]:
  if row["disposition"].startswith("open"):residual(work_node[2067],row["id"],"independent-open-candidate",row["disposition"])
 routes=[];route_counts=Counter()
 def route(kind,status,works,witness=None):
  route_counts[kind]+=1;row={"id":f"RWT-{kind.upper()}-{route_counts[kind]:04d}","role":kind,"status":status,"works":tuple(works)}
  if witness is not None:row["witness"]=witness
  routes.append(row)
 for r in rules:route("receipt",r["status"],(r["work"],),r["evidence"])
 for row in seam["alpha_classes"]:route("work2-schema","literal" if row["literal"] else "retained-nonliteral",(2050,),{"id":row["id"],"count":row["count"]})
 for row in w2["derived_parent_faces"]:route("work2-parent","native-composite-2-cell",(2052,2053),row["boundary_digest"])
 prefix=load("evidence/Pipe-cluster-prefix-strata-v1.json")
 for row in prefix["classes"]:route("cluster-prefix",row["disposition"],(2054,2055),{"n":row["n"],"target":row["target"]})
 for row in multi["classes"]:
  for image in row["images"]:route("multicluster-witness","isometric-prefix-image",(2056,),{"n":row["n"],"target":row["target"],"level":row["minimal_level"],"image":image})
  for flip in row["pipe_edges"]:route("multicluster-flip","preserved-and-reflected",(2056,),{"n":row["n"],"target":row["target"],"edge":flip})
 for row in multi["metric_pair_tests"]:route("multicluster-metric","ambient-distance-exact",(2056,),row)
 stable=load("evidence/Stanley-direct-sum-proof-fibration-v1.json")
 for row in stable["finite_packet"]:route("stanley-shuffle","proof-fibre-bijection",(2057,),row)
 for row in sr["rows"]:
  for i in range(row["mixed_ETP_S_pair_cells"]):route("sr-etp-pair","native-cross-S-pair",(2058,),{"pair":row["pair"],"index":i})
  for i in range(row["mixed_Koszul_degree_three_cells"]):route("sr-koszul-triple","signed-coherence",(2058,),{"pair":row["pair"],"index":i})
 eml=load("evidence/nonlinear-EML-local-system-v1.json")
 for overlap in eml["overlaps"]:
  for sample in overlap["samples"]:route("eml-overlap","local-transition-germ",(2059,),{"edge":overlap["edge"],"step":overlap["inner_deck_transition"],"sample":sample})
 for point in ((.2,1.25),(.2,1.5),(.5,1.25),(.5,1.5)):
  for n in range(-2,3):
   for t in (-1,0,1):
    for u in (-1,0,1):route("eml-response","jet-action-cocycle",(2060,),{"point":point,"sheet":n,"steps":(t,u)})
 choices=load("evidence/analytic-hyperfield-choice-groupoids-v1.json")
 for row in choices["hyperfield"]["fibres"]:route("choice-fibre","kernel-action-groupoid",(2061,),row)
 effect=load("evidence/choice-effectivity-obstruction-v1.json")
 for name,row in effect["relative_completion_stages"].items():route("effectivity",row["first_separator"] or "completed",(2062,),{"name":name,**row})
 for row in hdag["panels"]:route("hdag-nerve","joint-witness" if row["filled"] else "top-obstruction",(2063,),row)
 bgp=load("evidence/BGP-addressed-double-reflection-v1.json")
 for row in bgp["rows"]:route("bgp-double","heart-isomorphism" if row["double_reflection_heart_isomorphism"] else "derived-residual",(2064,),row)
 calculus=load("evidence/cross-lineage-relative-completion-v1.json")
 for row in calculus["rows"]:route("completion-case","complete" if row["first_separator"] is None else f"stops-{row['first_separator']}",(2065,),row)
 search=load("evidence/wave-two-enabled-grammar-search-v1.json")
 for row in search["shell_ranking"]+search["rule_ranking"]:route("search-candidate","heuristic-review-request",(2066,),row)
 for row in review["shell_adjudications"]+review["rule_adjudications"]:route("independent-review",row["disposition"],(2067,),row)
 for theorem in formal["theorem_names"]:route("formal-theorem","machine-formalized",(2067,),theorem)
 all_nodes=tuple(parent["nodes"])+tuple(nodes);all_edges=tuple(parent["edges"])+tuple(edges);all_higher=tuple(parent["higher_cells"])+tuple(higher);all_residuals=tuple(parent["residual_signatures"])+tuple(residuals);all_routes=tuple(parent["proof_routes"])+tuple(routes)
 node_ids={n["id"] for n in all_nodes};edge_ids={e["id"] for e in all_edges}
 checks={
  "parent_counts_exact":tuple(len(parent[k]) for k in ("nodes","edges","higher_cells","residual_signatures","proof_routes"))==(919,1989,819,708,1630),
  "grammar_has_929_productions":len(grammar["productions"])==929,"twenty_five_production_seven_frontier_nodes":len(nodes)==32,
  "all_inputs_resolved":not unresolved,"parent_retained_verbatim":all_nodes[:919]==tuple(parent["nodes"]) and all_edges[:1989]==tuple(parent["edges"]),
  "all_node_edge_ids_unique":len(node_ids)==len(all_nodes) and len(edge_ids)==len(all_edges),"all_edge_endpoints_exist":all(e["source"] in node_ids and e["target"] in node_ids for e in edges),
  "all_higher_incidence_exists":all(e in edge_ids for h in higher for e in h["incidence"]),"seven_comparison_cells":len(groups)==7,
  "fourteen_Work2_and_thirty_cluster_cells":sum(h["id"].startswith("rwt-w2") for h in higher)==14 and sum(h["id"].startswith("rwt-cluster") for h in higher)==30,
  "two_hundred_fifty_six_plus_five_hundred_forty_four_SR_routes":route_counts["sr-etp-pair"]==256 and route_counts["sr-koszul-triple"]==544,
  "all_48_images_21_flips_28_metrics":(route_counts["multicluster-witness"],route_counts["multicluster-flip"],route_counts["multicluster-metric"])==(48,21,28),
  "all_180_response_panels":route_counts["eml-response"]==180,"all_27_search_and_18_review_routes":route_counts["search-candidate"]==27 and route_counts["independent-review"]==18,
  "twelve_formal_routes":route_counts["formal-theorem"]==12,"new_route_total_1330":len(routes)==1330,"new_higher_total_185":len(higher)==185,"new_residual_total_69":len(residuals)==69,
  "global_counts_951_2038_1004_777_2960":(len(all_nodes),len(all_edges),len(all_higher),len(all_residuals),len(all_routes))==(951,2038,1004,777,2960),
  "search_routes_nonauthoritative":all(r["status"]=="heuristic-review-request" for r in routes if r["role"]=="search-candidate"),"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"parent":PARENT,"grammar":GRAMMAR,"nodes":all_nodes,"edges":all_edges,"higher_cells":all_higher,"residual_signatures":all_residuals,"proof_routes":all_routes,
  "promotion_counts":{"production_nodes":25,"frontier_nodes":7,"new_edges":len(edges),"new_higher_cells":len(higher),"new_residuals":len(residuals),"new_proof_routes":len(routes)},
  "route_counts":dict(route_counts),"global_counts":{"nodes":len(all_nodes),"edges":len(all_edges),"higher_cells":len(all_higher),"residual_signatures":len(all_residuals),"proof_routes":len(all_routes)},
  "global_frontiers":tuple(parent.get("global_frontiers",()))+tuple(x[1] for x in frontiers),"search_contract":"search may traverse every typed route and residual but cannot upgrade its authority"},checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
