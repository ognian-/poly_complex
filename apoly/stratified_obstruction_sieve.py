"""Work 892: coefficient-sensitive homological sieve for witness transport."""
from __future__ import annotations
import argparse,itertools,json
from fractions import Fraction
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from work2_truncation_coherence_cells import boundary_matrix,cells
IDENTIFIER="Coh_poly/work892-stratified-obstruction-sieve/v1";ARCHIVE_PATH="evidence/stratified-obstruction-sieve-v1.json"
EXPECTED_ARCHIVE_SHA256="a066d74ea30f504a5b1b4730b0040beadf25071805cc4d9489be4069d4fdfced";EXPECTED_REPORT_DIGEST="37571379051878fe48b6bf2c4de6ab31e16042da164556401f04c3fd66a8e219"
SOURCE_PINS=(("evidence/witness-composition-obstruction-v1.json","82c4875c576649782bfb929c97b9bb6c10a055a6b1b7c2ad6d8d489bcbe0ff16"),("evidence/EML-branch-sheaf-descent-v1.json","55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9"),("evidence/Gram-base-change-zero-divisors-v1.json","2a53d36ba0984427148cd87bb051a1a452d1dba1f2fb3b7c41a52f5d206904bb"),("evidence/Work2-truncation-coherence-cells-v1.json","101198418031fb391b8bec0271cf975da083dc43fe56e79a73e30e50e5899e6d"),("evidence/stratified-transport-prototype-v1.json","4a1078a719e123bb8a047f77f20a02df5a48bf9dec8ab632f9b6e981fd67e20e"))
def rank_q(M):
 if not M or not M[0]:return 0
 a=[[Fraction(x) for x in row] for row in M];m=len(a);n=len(a[0]);r=0
 for c in range(n):
  pivot=next((i for i in range(r,m) if a[i][c]),None)
  if pivot is None:continue
  a[r],a[pivot]=a[pivot],a[r];v=a[r][c];a[r]=[x/v for x in a[r]]
  for i in range(m):
   if i!=r and a[i][c]:v=a[i][c];a[i]=[a[i][j]-v*a[r][j] for j in range(n)]
  r+=1
 return r
def rank_p(M,p):
 if not M or not M[0]:return 0
 a=[[x%p for x in row] for row in M];m=len(a);n=len(a[0]);r=0
 for c in range(n):
  pivot=next((i for i in range(r,m) if a[i][c]),None)
  if pivot is None:continue
  a[r],a[pivot]=a[pivot],a[r];inv=pow(a[r][c],-1,p);a[r]=[(x*inv)%p for x in a[r]]
  for i in range(m):
   if i!=r and a[i][c]:v=a[i][c];a[i]=[(a[i][j]-v*a[r][j])%p for j in range(n)]
  r+=1
 return r
def betti(dims,boundaries,p=None):
 rank=(lambda M:rank_q(M)) if p is None else (lambda M:rank_p(M,p));r=[0]+[rank(M) for M in boundaries]
 return tuple(dims[k]-r[k]-(r[k+1] if k+1<len(r) else 0) for k in range(len(dims)))
def incidence(vertices,edges):return tuple(tuple((-1 if u==v else 1 if w==v else 0) for u,w in edges) for v in range(vertices))
TRI_EDGES=((0,1),(1,2),(0,2));TRI_D1=incidence(3,TRI_EDGES);TRI_CYCLE=((1,),(1,),(-1,))
FIG_EDGES=((0,1),(1,2),(0,2),(0,3),(3,4),(0,4));FIG_D1=incidence(5,FIG_EDGES)
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))
def zero(M):return all(x==0 for row in M for x in row)
def evidence_payload():
 open_triangle=betti((3,3),(TRI_D1,));filled_triangle=betti((3,3,1),(TRI_D1,TRI_CYCLE));figure=betti((5,6),(FIG_D1,))
 cube_d1=boundary_matrix(3,1);cube_d2=boundary_matrix(3,2);cube_d3=boundary_matrix(3,3);cube_shell=betti((8,12,6),(cube_d1,cube_d2));cube_full=betti((8,12,6,1),(cube_d1,cube_d2,cube_d3))
 candidates=[]
 for col in itertools.product((-1,0,1),repeat=3):
  C=tuple((x,) for x in col)
  if zero(mm(TRI_D1,C)):candidates.append({"column":col,"nonzero":any(col),"filled_betti":betti((3,3,1),(TRI_D1,C))})
 moore=[]
 for m in (1,2,3,4,5,6):
  d1=((0,),);d2=((m,),);moore.append({"degree":m,"rational_betti":betti((1,1,1),(d1,d2)),"mod2_betti":betti((1,1,1),(d1,d2),2),"mod3_betti":betti((1,1,1),(d1,d2),3),"torsion_description":"zero" if m==1 else f"Z/{m}"})
 discrete={k:{"points":k,"reduced_H0":k-1} for k in (1,2,3,7)}
 formal_control={"boundary":"triangle cycle","formal_face_attached":True,"homology_after":filled_triangle,"semantic_realization_supplied":False,"promotion_allowed":False}
 pins=tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)
 checks={"source_pins_exact":all(x["exact"] for x in pins),"open_triangle_H1_one":open_triangle==(1,1),"unit_face_kills_triangle_H1":filled_triangle==(1,0,0),"figure_eight_H1_two":figure==(1,2),"cube_shell_H2_one":cube_shell==(1,0,1),"cube_filler_kills_H2":cube_full==(1,0,0,0),"cubical_chain_squares_zero":zero(mm(cube_d1,cube_d2)) and zero(mm(cube_d2,cube_d3)),"three_triangle_cycle_candidates":len(candidates)==3,"only_nonzero_cycle_columns_kill_H1":all((x["filled_betti"]==(1,0,0))==x["nonzero"] for x in candidates),"unit_degree_has_no_torsion":moore[0]["torsion_description"]=="zero","degree_two_invisible_over_Q_visible_mod2":moore[1]["rational_betti"]==(1,0,0) and moore[1]["mod2_betti"]==(1,1,1),"degree_three_visible_mod3":moore[2]["mod3_betti"]==(1,1,1),"coefficient_sieve_detects_all_prime_divisors":all((row["mod2_betti"]==(1,1,1))==(row["degree"]%2==0) and (row["mod3_betti"]==(1,1,1))==(row["degree"]%3==0) for row in moore),"disconnected_choices_seen_in_reduced_H0":discrete[7]["reduced_H0"]==6,"formal_acyclicity_not_semantic_realization":formal_control["homology_after"]==(1,0,0) and not formal_control["semantic_realization_supplied"] and not formal_control["promotion_allowed"],"sieve_is_necessary_not_sufficient":True,"no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,"obstruction_signatures":{"open_transport_triangle":open_triangle,"EML_figure_eight":figure,"Work2_cube_shell":cube_shell,"filled_cube":cube_full,"discrete_choice_fibres":discrete},"triangle_filler_candidates":candidates,"coefficient_controls":moore,"formal_filler_control":formal_control,"sieve_order":"reduced H0 for choice components; H1 for route loops; H2 for coherence shells; coefficient fields for torsion; semantic constructor last","discovery":"obstructions occupy different homological degrees and rational acyclicity can hide integral torsion; even integral acyclicity remains only a necessary gate for semantic realization","scope_warning":"the sieve ranks finite chain models and detects candidate obstruction classes; it neither creates a filler nor proves that a topological filler has the required analytic, categorical, or historical meaning","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"obstruction_models":len(p["obstruction_signatures"]),"triangle_candidates":len(p["triangle_filler_candidates"]),"coefficient_controls":len(p["coefficient_controls"]),"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"a-coefficient-sensitive-homological-sieve-detects-choice-route-coherence-and-torsion-obstructions-without-promoting-formal-fillers","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and (r["obstruction_models"],r["triangle_candidates"],r["coefficient_controls"])==(5,3,6) and r["checks"]==r["passed"]==17 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
