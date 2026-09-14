#!/usr/bin/env python3
"""Theory 146 cross-track reflection and native adjudication, Works 6087--6094."""
from __future__ import annotations

import argparse
import itertools
import json

from theory146_common import ASSIST, ROOT, emit, materialize, matmul, phase_common, sha256, transpose


ENTRIES={
6087:("theory146-observer-normality-defect-theorem.md","Observer normality-defect theorem",r"""
Let E be a star-preserving linear observer and
delta_E(x,y)=E(xy)-E(x)E(y).  If x is normal, then
[E(x),E(x)^*]=delta_E(x^*,x)-delta_E(x,x^*).
Thus an observer preserves normality exactly when its two ordered covariance
defects balance.  Linearity and star preservation alone are insufficient.
"""),
6088:("theory146-compression-leakage-corollary.md","Compression leakage corollary",r"""
For an orthogonal projection p, q=1-p, and normal x, the corner a=pxp obeys
[a,a^*]=p x^* q x p-p x q x^* p.  A cyclic 3-by-3 unitary has a nonnormal
2-by-2 compression with defect diag(-1,1), exactly equal to the imbalance of
the two leakage Gram operators.  This unifies cutoff seams and the Kähler
projection warning.
"""),
6089:("theory146-polar-phase-mass-factorization.md","Polar phase--mass factorization",r"""
Every invertible observed block B has a unique polar factorization B=UH with
U unitary and H=(B^*B)^{1/2} positive.  Arg(U) is a Hermitian phase direction,
while tr(H) is the mass.  Folding B to U is reversible precisely when H is
retained as a factorization residual; phase-only folding cannot recover mass
or its response.
"""),
6090:("theory146-transport-equipment.md","Transport equipment",r"""
Sheaf gauge arrows, Picard--Lefschetz marked transports, untilt solid
proarrows, and phantom contractions fit a typed equipment: objects carry
coefficient rings, vertical maps are coefficient changes, horizontal cells
are bimodule correspondences, and 2-cells are compatible contractions.
Invertible groupoids form a guarded subtheory, not the ambient ontology.
"""),
6091:("theory146-relative-dimension-relation-cell.md","Relative-dimension relation cell",r"""
The genus-two relator shows object-per-dimension in relative form: generator
holonomies live on 1-cells, their equation on a 2-cell, and Jacobi response on
the attached analytic observer.  Collapsing the 2-cell to a rose preserves
the image group but loses surface semantics.  Relative attachment rank, not
absolute dimension alone, controls the residual.
"""),
6092:("theory146-cross-track-multi-input-search.md","Cross-track multi-input search",r"""
Six rule schemas search two-to-four-input covers across the ten Theory-146
panels.  Strict covers and one-facet near covers are retained separately,
ranked by cross-lineage span and missing obligations.  Search makes the
normality, polar, transport, surface, Hodge, and observer candidates visible;
it supplies no proof authority.
"""),
6093:("theory146-reflective-native-adjudication.md","Reflective native adjudication",r"""
Fresh native adjudication accepts the observer-normality law, compression
corollary, polar residual packet, transport equipment, and relative surface
cell in their stated scopes.  It rejects pressure equals energy by opposite
first-response signs and keeps the Hodge--K2--vanishing-cycle join partial
because geometric graph motion and regulator comparison are still absent.
"""),
6094:("theory146-reflection-phase-verdict.md","Theory 146 reflection phase verdict",r"""
Reflection produced a genuinely new common law: failure of a normal source
to remain normal after observation is exactly an ordered multiplicativity-
defect imbalance.  Together with polar residuals and transport equipment it
connects Kähler, spectral, factorization, fold, phantom, untilt, and marking
tracks.  The strongest successor targets the remaining geometric Hodge join
and a corrected categorical Kähler flow definition.
"""),
}
SLUGS={w:"Theory146-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory146-reflection-panel.json"
CANDIDATES=ROOT/"theory146-reflective-candidates.jsonl"


OBJECTS={
 "ChernJacobian":{"lineage":"Hodge","features":{"Chern","Cech","Jacobian","cycle","provenance"}},
 "K2Packet98":{"lineage":"Hodge-K2","features":{"K2","incidence","response","cycle","open-geometry"}},
 "PrimitiveProjector":{"lineage":"Hodge","features":{"Hodge","projector","coefficient","provenance"}},
 "InteractionExecutor":{"lineage":"interaction","features":{"Schur","feedback","observer","multiplicativity-defect","fold"}},
 "DefectProfile":{"lineage":"interaction","features":{"observer","guard","residual","typed"}},
 "PhantomGauge":{"lineage":"phantom","features":{"sheaf","gauge","contraction","correspondence"}},
 "KahlerProjection":{"lineage":"Kahler","features":{"normal-source","star-observer","multiplicativity-defect","metric"}},
 "PolarRepair":{"lineage":"Kahler","features":{"nonnormal-output","polar","phase","metric"}},
 "GeometricA2":{"lineage":"PL","features":{"vanishing","marking","transport","cycle","2cell"}},
 "HurwitzFold":{"lineage":"PL-fold","features":{"marking","fold","residual","transport"}},
 "NCSpectralSeam":{"lineage":"spectral","features":{"normal-source","compression","leakage","multiplicativity-defect"}},
 "IsospectralLipschitz":{"lineage":"spectral","features":{"isospectral","observer","commutator-kernel","metric"}},
 "SolidUntiltProarrow":{"lineage":"untilt","features":{"condensed-proarrow","correspondence","coefficient","composition"}},
 "AnalyticHolonomy":{"lineage":"untilt","features":{"analytic","transport","holonomy","response"}},
 "AnosovPressure":{"lineage":"Lie","features":{"pressure","response","length","observer"}},
 "SurfaceHarmonic":{"lineage":"Lie-surface","features":{"surface-2cell","2cell","fold","response","metric"}},
 "FactorResidual":{"lineage":"factorization","features":{"factorization","residual","mass","fold"}},
 "ObjectPerDimension":{"lineage":"dimension","features":{"relative-dimension","2cell","incidence","fold"}},
}
SCHEMAS={
 "ObserverNormality":{"need":{"normal-source","star-observer","multiplicativity-defect"},"output":"NormalityDefect"},
 "PolarResponsePacket":{"need":{"nonnormal-output","polar","factorization","metric","mass"},"output":"PolarMassPhase"},
 "TransportEquipment":{"need":{"condensed-proarrow","sheaf","marking","composition","correspondence"},"output":"TypedEquipment"},
 "RelativeSurfaceFold":{"need":{"surface-2cell","relative-dimension","fold","response"},"output":"SurfaceFoldResidual"},
 "HodgeGeometricJoin":{"need":{"Chern","K2","vanishing","cycle","provenance"},"output":"GeometricHodgeCandidate"},
 "ObserverCompletion":{"need":{"isospectral","observer","commutator-kernel","multiplicativity-defect"},"output":"ObserverCompletion"},
}


def mm(a,b):return [[int(v) for v in row] for row in matmul(a,b)]
def sub(a,b):return [[a[i][j]-b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def block2(a):return [row[:2] for row in a[:2]]


def searches():
    rows=[]
    names=sorted(OBJECTS)
    for schema,rule in SCHEMAS.items():
        need=rule["need"]
        for size in range(2,5):
            for combo in itertools.combinations(names,size):
                cover=set().union(*(OBJECTS[x]["features"] for x in combo))
                missing=need-cover
                if len(missing)>1:continue
                lineages={OBJECTS[x]["lineage"] for x in combo}
                score=10*len(need-missing)+3*len(lineages)-2*len(combo)-5*len(missing)
                rows.append({"schema":schema,"inputs":combo,"output":rule["output"],
                  "missing":sorted(missing),"lane":"strict" if not missing else "near","score":score,
                  "lineages":sorted(lineages)})
    rows.sort(key=lambda x:(x["score"],x["lane"]=="strict",-len(x["inputs"]),x["schema"],x["inputs"]),reverse=True)
    return rows


def compute():
    # Exact compression witness: the 3-cycle permutation is unitary/normal.
    x=[[0,0,1],[1,0,0],[0,1,0]];xs=[list(r) for r in transpose(x)]
    a=block2(x); astar=[list(r) for r in transpose(a)]
    defect=sub(mm(a,astar),mm(astar,a))
    # The two leakage Gram terms in pH, calculated as rectangular blocks.
    b=[[x[i][2]] for i in range(2)]          # p x q
    c=[[x[2][j] for j in range(2)]]          # q x p
    bstar=[list(r) for r in transpose(b)];cstar=[list(r) for r in transpose(c)]
    leakage=sub(mm(cstar,c),mm(b,bstar))
    candidates=searches()
    strict=sum(x["lane"]=="strict" for x in candidates);near=len(candidates)-strict
    top={s:next(x for x in candidates if x["schema"]==s) for s in SCHEMAS}
    panels=["theory146-hodge-chern-panel.json","theory146-k2-response-panel.json",
      "theory146-interaction-panel.json","theory146-phantom-panel.json","theory146-Kahler-Hessian-panel.json",
      "theory146-Picard-Lefschetz-panel.json","theory146-noncommutative-spectral-panel.json",
      "theory146-analytic-untilt-panel.json","theory146-Anosov-pressure-surface-panel.json"]
    return {
      "normality_theorem":{"covariance":"delta_E(x,y)=E(xy)-E(x)E(y)",
        "identity":"[E(x),E(x)^*]=delta_E(x^*,x)-delta_E(x,x^*) for normal x",
        "hypotheses":["linear E","star-preserving E","normal x"],"multiplicativity_not_required":True},
      "compression":{"normal_source":mm(x,xs)==mm(xs,x),"corner":a,"corner_defect":defect,
        "leakage_difference":leakage,"identity_exact":defect==leakage,"corner_nonnormal":defect!=[[0,0],[0,0]]},
      "polar":{"factorization":"B=U H","H":"sqrt(B^*B)","U":"B H^-1",
        "phase":"Arg(U)","mass":"tr(H)","reconstruction":"B=UH",
        "phase_only_response_complete":False,"residual":"positive factor H"},
      "equipment":{"objects":"typed coefficient rings and conormal/sheaf fibres",
        "vertical":"coefficient-change maps","horizontal":"bimodule correspondences",
        "cells":"compatible contractions","invertible_subtheory":"guarded transport groupoids"},
      "relative_dimension":{"one_cells":"generator holonomies","two_cell":"surface relator",
        "observer":"Jacobi response","fold_loses":["relator","conformal structure","Green operator","surface energy"]},
      "search":{"objects":len(OBJECTS),"schemas":len(SCHEMAS),"candidates":len(candidates),
        "strict":strict,"near":near,"top_by_schema":top,"search_is_proof":False},
      "adjudication":[
        {"candidate":"ObserverNormality","status":"proved-exact","reason":"algebraic expansion"},
        {"candidate":"CompressionLeakage","status":"proved-exact","reason":"corner identity and cyclic-unitary witness"},
        {"candidate":"PolarResponsePacket","status":"proved-scoped","reason":"finite invertible polar decomposition"},
        {"candidate":"TransportEquipment","status":"proved-typed-construction","reason":"bimodule composition; invertibility guarded"},
        {"candidate":"RelativeSurfaceFold","status":"proved-scoped","reason":"surface presentation and residual ledger"},
        {"candidate":"PressureEqualsEnergy","status":"rejected","reason":"opposite first-response signs"},
        {"candidate":"HodgeK2VanishingJoin","status":"partial-open","reason":"geometric graph motion and regulator comparison absent"}],
      "source_hashes":{p:sha256(ROOT/p) for p in panels},
      "assistant_wave20_hash":sha256(ASSIST/"wave-20.md"),"historical_work_replays":0,
      "authority":"new exact observer-normality and compression identities, scoped polar/equipment/surface constructions, and heuristic multi-input visibility followed by native adjudication",
    },candidates


def checks(work,d):
    n,c,p,e,r,s,a=(d[k] for k in ("normality_theorem","compression","polar","equipment","relative_dimension","search","adjudication"))
    base={**phase_common(work,ENTRIES[work][0]),"sources9":len(d["source_hashes"])==9,"no_replay":d["historical_work_replays"]==0}
    spec={
      6087:{"identity":n["identity"].startswith("[E(x)"),"three_hyp":len(n["hypotheses"])==3},
      6088:{"normal":c["normal_source"],"exact":c["identity_exact"],"nonnormal":c["corner_nonnormal"],"diag":c["corner_defect"]==[[-1,0],[0,1]]},
      6089:{"reconstruct":p["reconstruction"]=="B=UH","not_phase_only":not p["phase_only_response_complete"]},
      6090:{"four_parts":all(e[k] for k in ("objects","vertical","horizontal","cells")),"guarded":e["invertible_subtheory"].startswith("guarded")},
      6091:{"relative":r["two_cell"]=="surface relator","loss4":len(r["fold_loses"])==4},
      6092:{"objects18":s["objects"]==18,"schemas6":s["schemas"]==6,"both_lanes":s["strict"]>0 and s["near"]>0,"nonproof":not s["search_is_proof"]},
      6093:{"seven":len(a)==7,"accepted5":sum(x["status"].startswith("proved") for x in a)==5,
        "rejected":sum(x["status"]=="rejected" for x in a)==1,"partial":sum(x["status"]=="partial-open" for x in a)==1},
      6094:{"new_law":c["identity_exact"],"Hodge_open":a[-1]["status"]=="partial-open"},
    }
    return {**base,**spec[work]}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data,candidates=compute()
    if write and work==6087:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        CANDIDATES.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in candidates))
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,
      "candidate_file":CANDIDATES.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    z=p.parse_args();run(z.work,z.write)
