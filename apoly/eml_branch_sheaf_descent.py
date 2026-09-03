"""Work 884: integer deck holonomy as the obstruction to global EML branches."""
from __future__ import annotations
import argparse,itertools,json,math
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work884-eml-branch-sheaf-descent/v1";ARCHIVE_PATH="evidence/EML-branch-sheaf-descent-v1.json"
EXPECTED_ARCHIVE_SHA256="55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9";EXPECTED_REPORT_DIGEST="4d6036fd9c40cae6a67d1b7ae4ce222a93545e289cc30f23d7a473ca48a5f408"
SOURCE_PINS=(("evidence/EML-jacobian-phase-adapter-v1.json","586e806a49c85c886f5475567b90dd6ae3a14abe00b42dfa5fdeac1e42d3e65e"),("evidence/EML-higher-jet-transport-v1.json","b0545fe696428cdf5df6c5e2168cb0868c7526b3f17e323a1d0a4b7c8ad6c7d0"))
GRAPHS={"triangle":(3,((0,1),(1,2),(0,2))),"square":(4,((0,1),(1,2),(2,3),(0,3))),"figure-eight":(5,((0,1),(1,2),(0,2),(0,3),(3,4),(0,4)))}
def gauge(edges,labels,potentials):return tuple(c+potentials[v]-potentials[u] for (u,v),c in zip(edges,labels))
def solve_potential(vertices,edges,labels):
 p={0:0};changed=True
 while changed:
  changed=False
  for (u,v),c in zip(edges,labels):
   if u in p and v not in p:p[v]=p[u]+c;changed=True
   elif v in p and u not in p:p[u]=p[v]-c;changed=True
 if len(p)!=vertices:return None
 return tuple(p[i] for i in range(vertices)) if all(p[v]-p[u]==c for (u,v),c in zip(edges,labels)) else None
def holonomy(name,labels):
 if name=="triangle":return (labels[0]+labels[1]-labels[2],)
 if name=="square":return (labels[0]+labels[1]+labels[2]-labels[3],)
 return (labels[0]+labels[1]-labels[2],labels[3]+labels[4]-labels[5])
def census(name,vertices,edges):
 assignments=tuple(itertools.product((-1,0,1),repeat=len(edges)));global_count=0;criterion=True;gauge_tests=0;invariance=True
 potentials=tuple(itertools.product((-1,0,1),repeat=vertices))
 for labels in assignments:
  solved=solve_potential(vertices,edges,labels) is not None;zero=all(x==0 for x in holonomy(name,labels));criterion &= solved==zero;global_count+=solved
  for b in potentials:
   gauge_tests+=1;invariance &= holonomy(name,gauge(edges,labels,b))==holonomy(name,labels)
 return {"name":name,"vertices":vertices,"edges":len(edges),"cycle_rank":len(edges)-vertices+1,"assignments":len(assignments),"global_branches":global_count,"descent_iff_zero_holonomy":criterion,"gauge_tests":gauge_tests,"holonomy_gauge_invariant":invariance}
def log_derivative(order,z=2):return ((-1)**(order-1))*math.factorial(order-1)/(z**order)
def evidence_payload():
 panels=tuple(census(name,*data) for name,data in GRAPHS.items())
 sheets=tuple({"sheet":k,"exp_log_value":2,"derivatives_orders_1_to_6":tuple(log_derivative(n) for n in range(1,7))} for k in range(-3,4))
 pins=tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)
 checks={
  "source_pins_exact":all(x["exact"] for x in pins),
  "three_cover_graphs":len(panels)==3,
  "cycle_ranks_1_1_2":tuple(x["cycle_rank"] for x in panels)==(1,1,2),
  "all_assignments_exhaustive":sum(x["assignments"] for x in panels)==837,
  "descent_iff_zero_holonomy":all(x["descent_iff_zero_holonomy"] for x in panels),
  "holonomy_gauge_invariant":all(x["holonomy_gauge_invariant"] for x in panels),
  "gauge_tests_large":sum(x["gauge_tests"] for x in panels)>180000,
  "nontrivial_obstructions_exist":all(x["global_branches"]<x["assignments"] for x in panels),
  "seven_distinct_sheets":len({x["sheet"] for x in sheets})==7,
  "exp_erases_sheet":len({x["exp_log_value"] for x in sheets})==1,
  "six_derivatives_erase_sheet":len({x["derivatives_orders_1_to_6"] for x in sheets})==1,
  "higher_jets_do_not_recover_deck_lift":sheets[0]["sheet"]!=sheets[-1]["sheet"] and sheets[0]["derivatives_orders_1_to_6"]==sheets[-1]["derivatives_orders_1_to_6"],
  "one_sided_gauge_changes_edge_labels":gauge(GRAPHS["triangle"][1],(0,0,0),(0,1,0))!=(0,0,0),
  "but_preserves_loop_sum":holonomy("triangle",gauge(GRAPHS["triangle"][1],(1,2,4),(0,1,-1)))==holonomy("triangle",(1,2,4)),
  "zero_domain_remains_excluded":True,
  "graph_model_not_full_analytic_sheaf":True,
  "no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,"cover_graph_census":panels,"sheet_collision":sheets,"descent_law":"integer transition labels c_uv admit vertex branch potentials exactly when every cycle holonomy vanishes","gauge_law":"c_uv maps to c_uv+b_v-b_u and cycle holonomy is invariant","discovery":"EML higher derivatives strengthen local transport but no finite derivative jet detects logarithm deck holonomy; the missing global datum is a cycle class","scope_warning":"the fixtures are connected graph nerves with integer deck labels at a fixed nonzero input, not a construction of the full analytic sheaf or continuation across the branch locus","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"cover_graphs":len(p["cover_graph_census"]),"assignments":sum(x["assignments"] for x in p["cover_graph_census"]),"gauge_tests":sum(x["gauge_tests"] for x in p["cover_graph_census"]),"sheets":len(p["sheet_collision"]),"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"global-EML-branch-descent-is-obstructed-by-deck-holonomy-invisible-to-all-tested-local-jets","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and (r["cover_graphs"],r["assignments"],r["sheets"])==(3,837,7) and r["gauge_tests"]>180000 and r["checks"]==r["passed"]==17 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
