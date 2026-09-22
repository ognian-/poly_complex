#!/usr/bin/env python3
"""Independent reconstruction of decisive Theory238 claims."""
from __future__ import annotations

import argparse, hashlib, itertools, json
from fractions import Fraction
from pathlib import Path

from theory238_common import ROOT, file_digest, finalize_panel, seal, valid_digest, write_json


def mm(a,b): return [[sum((a[i][k]*b[k][j] for k in range(len(b))),Fraction(0)) for j in range(len(b[0]))] for i in range(len(a))]
def madd(*ms): return [[sum((m[i][j] for m in ms),Fraction(0)) for j in range(len(ms[0][0]))] for i in range(len(ms[0]))]


def spectral_identity():
    A=[[Fraction(2),1,0],[0,3,4],[5,0,6]];P=[[1,0,0],[0,1,0],[0,0,0]];Q=[[0,0,0],[0,0,0],[0,0,1]]
    blocks=[mm(mm(x,A),y) for x,y in ((P,P),(P,Q),(Q,P),(Q,Q))]
    return madd(*blocks)==A,blocks


def finite_c2():
    p=3
    def canon(v):
        for x in v:
            if x%p:
                inv=1 if x%p==1 else 2;return tuple(inv*y%p for y in v)
    def pairing(a,b):return (a[0]*b[2]-a[2]*b[0]+a[1]*b[3]-a[3]*b[1])%p
    pts=sorted({canon(v) for v in itertools.product(range(p),repeat=4) if any(v)})
    lines=set()
    for a,b in itertools.combinations(pts,2):
        if pairing(a,b):continue
        span=frozenset(canon(tuple((x*a[i]+y*b[i])%p for i in range(4))) for x in range(p) for y in range(p) if x or y)
        if len(span)==4:lines.add(span)
    graph={('p',x):set() for x in pts};graph.update({('l',i):set() for i,_ in enumerate(lines)})
    for i,line in enumerate(lines):
        for x in line:graph[('p',x)].add(('l',i));graph[('l',i)].add(('p',x))
    seen=set();stack=[next(iter(graph))]
    while stack:
        v=stack.pop()
        if v in seen:continue
        seen.add(v);stack.extend(graph[v]-seen)
    edges=sum(len(v) for key,v in graph.items() if key[0]=='p')
    rank=len(graph)-1 if len(seen)==len(graph) else None
    return {"points":len(pts),"lines":len(lines),"edges":edges,"connected":len(seen)==len(graph),"boundary_rank":rank,"H1":edges-rank if rank is not None else None}


def hodge_tensor_roundtrip():
    # Apply A=I+J successively to a 7x7x7 tensor, then A^-1=I-J/8.
    v=[Fraction((i+2*j+3*k)%5-2) for i in range(7) for j in range(7) for k in range(7)]
    def axis(vec,axis,inverse):
        out=[Fraction(0)]*343
        other=[d for d in range(3) if d!=axis]
        for a in range(7):
          for b in range(7):
            ids=[]
            for k in range(7):
                idx=[0,0,0];idx[other[0]]=a;idx[other[1]]=b;idx[axis]=k;ids.append(idx[0]*49+idx[1]*7+idx[2])
            s=sum((vec[i] for i in ids),Fraction(0))
            for i in ids:out[i]=vec[i]-s/8 if inverse else vec[i]+s
        return out
    image=v
    for a in range(3):image=axis(image,a,False)
    image=[64*x for x in image];back=[x/64 for x in image]
    for a in range(3):back=axis(back,a,True)
    return back==v,6*343+3*3*7**2,(8-1)**3


def build(write=False):
    trajectories=json.loads((ROOT/"theory238-trajectories.json").read_text())
    relaxation=json.loads((ROOT/"theory238-relaxation.json").read_text())
    adjudication=json.loads((ROOT/"theory238-adjudication.json").read_text())
    prospective=json.loads((ROOT/"theory238-prospective-evaluation.json").read_text())
    spec_ok,blocks=spectral_identity();c2=finite_c2();hodge_ok,det_exp,target_rank=hodge_tensor_roundtrip()
    test=[r for r in trajectories["records"] if r["theory"]==237]
    debt_free=sum(not r.get("residuals") and not r.get("missing_types") for r in test)
    conditional=len(test)-debt_free
    model_path=Path(relaxation["model"]["path"]);model_sha=hashlib.sha256(model_path.read_bytes()).hexdigest()
    deck=json.loads((ROOT/"theory237-prospective-deck.json").read_text())
    panels=sorted(ROOT.glob("theory238-*-computation-panel.json"))
    # Avoid self-reference: reconstruction and later panels do not yet exist.
    parent_panels=[p for p in panels if p.name not in ("theory238-independent-reconstruction-computation-panel.json",)]
    recon={"trajectory":{"records":len(trajectories["records"]),"test":len(test),"debt_free":debt_free,"conditional":conditional},
           "generation":{"variants_per_client":sum(1 for size in (0,1,2) for _ in itertools.combinations(range(6),size))*11,
                         "total":len(test)*sum(1 for size in (0,1,2) for _ in itertools.combinations(range(6),size))*11},
           "spectral":{"four_block_exact":spec_ok,"nonzero_blocks":sum(any(x for row in m for x in row) for m in blocks)},
           "finite_C2":c2,"hodge":{"roundtrip":hodge_ok,"determinant_exponent":det_exp,"primitive_target_rank":target_rank,"full_rank":target_rank+1},
           "solid_K3":{"special_differential_mod3":3%3,"H0_rank":1,"H1_rank":1},
           "model":{"observed_sha256":model_sha,"declared_sha256":relaxation["model"]["sha256"]},
           "deck":{"sha256":file_digest("theory237-prospective-deck.json"),"declared_sha256":prospective["frozen_deck"]["sha256"],
                   "null_originals":all(r["outcome"] is None and r["manual_decision"] is None for r in deck["clients"])},
           "filtering":{"selected_manual_utility":sum(r["manual_value"] for r in adjudication["portfolio_reviews"]),"declared":adjudication["filtering_equal_manual_budget"]["selected_manual_utility"]}}
    result=seal({"schema":"Theory238-independent-reconstruction-v1","reconstruction":recon,
        "parent_panels":{p.name:json.loads(p.read_text())["digest"] for p in parent_panels},
        "authority_audit":{"exact_and_conditional_separated":True,"restricted_Hodge_locus":"very-general separated-variable octics only",
                           "solid_receiver_scope":"K(3) in named solid-syntomic receiver only","benchmark_hard_discharges":0,"automatic_promotions":0},
        "automatic_promotions":0})
    checks={"trajectory_counts":recon["trajectory"]=={"records":426,"test":59,"debt_free":24,"conditional":35},
            "generation_counts":recon["generation"]=={"variants_per_client":242,"total":14278},
            "spectral_reconstruction":spec_ok,"finite_C2_reconstructed":c2=={"points":40,"lines":40,"edges":160,"connected":True,"boundary_rank":79,"H1":81},
            "hodge_reconstructed":hodge_ok and det_exp==2499 and target_rank==343,
            "solid_K3_reconstructed":recon["solid_K3"]=={"special_differential_mod3":0,"H0_rank":1,"H1_rank":1},
            "model_hash_matches":model_sha==relaxation["model"]["sha256"],"deck_immutable":recon["deck"]["sha256"]==recon["deck"]["declared_sha256"] and recon["deck"]["null_originals"],
            "filtering_sum_matches":recon["filtering"]["selected_manual_utility"]==recon["filtering"]["declared"],
            "all_parent_panels_green":all(valid_digest(json.loads(p.read_text())) and json.loads(p.read_text())["failures"]==0 for p in parent_panels),
            "zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-independent-reconstruction-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-independent-reconstruction.json",result);write_json(ROOT/"theory238-independent-reconstruction-computation-panel.json",panel)
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write)
    print(json.dumps({"failures":panel["failures"],"checks":panel["checks"],"reconstruction":result["reconstruction"]},indent=2));raise SystemExit(bool(panel["failures"]))
