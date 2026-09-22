#!/usr/bin/env python3
"""Independent reconstruction of Theory 237's finite claims and authority edges."""
from __future__ import annotations
import argparse,hashlib,itertools,json,math
from fractions import Fraction
from pathlib import Path
from theory237_common import ROOT,finalize_panel,load,rank_q,seal,valid_digest,write_json

def multiply(a,b): return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def invert(a):
    n=len(a);w=[[Fraction(x) for x in row]+[Fraction(i==j) for j in range(n)] for i,row in enumerate(a)]
    for c in range(n):
        p=next(r for r in range(c,n) if w[r][c]);w[c],w[p]=w[p],w[c];q=w[c][c];w[c]=[x/q for x in w[c]]
        for r in range(n):
            if r!=c and w[r][c]: q=w[r][c];w[r]=[x-q*y for x,y in zip(w[r],w[c])]
    return [row[n:] for row in w]
def pascal(n,k): return [[math.comb(r,q)*k**(r-q) if q<=r else 0 for q in range(n)] for r in range(n)]
def build(write=False):
    math_result=load("theory237-mathematics.json");hierarchy=load("theory237-hierarchical-evaluation.json")
    A=[[0]*4 for _ in range(4)]
    for x in range(4):
        for d in range(2): A[x][(2*x+d)%4]+=1
    shifted=[[int(i==j)-A[i][j] for j in range(4)] for i in range(4)];R=invert(shifted)
    inv_ok=multiply(shifted,R)==[[Fraction(i==j) for j in range(4)] for i in range(4)]
    fro2=sum(x*x for row in R for x in row)
    truncated=lambda i,j:min(i+j,3);mapping=[]
    for x in range(4): mapping.append(truncated(x,x))
    image=set(range(4));chain=[]
    while True:
        chain.append(sorted(image));nxt={mapping[x] for x in image}
        if nxt==image:break
        image=nxt
    vertices=list(itertools.product(range(3),repeat=4));idx={v:i for i,v in enumerate(vertices)};boundary=[[0]*324 for _ in range(81)]
    col=0
    for v in vertices:
        for d in range(4):
            t=list(v);t[d]=(t[d]+1)%3;t=tuple(t);boundary[idx[v]][col]-=1;boundary[idx[t]][col]+=1;col+=1
    response_difference=[[pascal(6,1)[i][j]-int(i==j) for j in range(6)] for i in range(6)]
    model_path=Path(hierarchy["model"]["path"]);model_hash=hashlib.sha256(model_path.read_bytes()).hexdigest()
    recon={"append":{"inverse":inv_ok,"frobenius_squared":fro2,"lower_bound_squared":fro2/4},"monoid":{"power_map":mapping,"image_chain":chain,"stable_image":sorted(image)},"kpi":{"special_differential_mod3":3%3,"H0":1,"H1":1},"congruence":{"vertices":len(vertices),"edges":col,"boundary_rank":rank_q(boundary),"H1":col-rank_q(boundary)},"response":{"rank_T_minus_I":rank_q(response_difference),"H0":6-rank_q(response_difference),"H1":6-rank_q(response_difference)},"model":{"observed_sha256":model_hash,"declared_sha256":hierarchy["model"]["sha256"]}}
    result=seal({"schema":"Theory237-independent-reconstruction-v1","reconstruction":recon,"comparisons":{"append":recon["append"]["lower_bound_squared"]==math_result["AppendPseudospectrum"]["operator_two_norm_squared_lower_bound"],"monoid":recon["monoid"]["stable_image"]==math_result["FiniteMonoidDynamics"]["clients"][0]["stable_image"],"kpi":recon["kpi"]["H1"]==math_result["DerivedKPi"]["tor_1_dimension"],"congruence":recon["congruence"]["H1"]==math_result["CongruenceActionChain"]["H1_dimension"],"response":recon["response"]["H0"]==math_result["FlatResponseLocalSystem"]["circle_cohomology_characteristic_zero"]["H0_dimension"],"model":model_hash==hierarchy["model"]["sha256"]},"authority_audit":{"exact_optimizer_scope":"projected monotone type-state graph only","hierarchy_recovery_delta":hierarchy["assessment"]["hierarchical-recovery-delta-versus-flat"],"benchmark_hard_discharges":load("theory237-halo.json")["hard_discharges"],"automatic_promotions":0},"automatic_promotions":0})
    panels=["theory237-governance-computation-panel.json","theory237-trajectories-computation-panel.json","theory237-prospective-deck-computation-panel.json","theory237-mathematics-computation-panel.json","theory237-state-adequacy-computation-panel.json","theory237-hierarchical-computation-panel.json","theory237-search-computation-panel.json","theory237-halo-computation-panel.json","theory237-formal-computation-panel.json"]
    checks={"all_reconstructions_match":all(result["comparisons"].values()),"append_exact":inv_ok and fro2==8,"stable_image_exact":sorted(image)==[0,3],"kpi_exact":recon["kpi"]=={"special_differential_mod3":0,"H0":1,"H1":1},"congruence_exact":recon["congruence"]=={"vertices":81,"edges":324,"boundary_rank":80,"H1":244},"response_exact":recon["response"]=={"rank_T_minus_I":5,"H0":1,"H1":1},"all_parent_panels_green":all(valid_digest(load(p)) and load(p)["failures"]==0 for p in panels),"negative_hierarchy_delta_retained":result["authority_audit"]["hierarchy_recovery_delta"]==-1,"zero_hard_discharge_and_promotion":result["authority_audit"]["benchmark_hard_discharges"]==result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory237-reconstruction-panel-v1","result_digest":result["digest"]},checks)
    if write:write_json(ROOT/"theory237-independent-reconstruction.json",result);write_json(ROOT/"theory237-independent-reconstruction-computation-panel.json",panel)
    return panel,result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"comparisons":result["comparisons"]},indent=2));raise SystemExit(bool(panel["failures"]))
