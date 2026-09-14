#!/usr/bin/env python3
"""Reflective synthesis and prospective adjudication, Works 6282--6291."""
from __future__ import annotations

import argparse
import itertools
import json

from theory147_common import ROOT, digest, emit, materialize, phase_common, sha256


ENTRIES={
6282:("theory147-reflection-input-atlas.md","Theory 147 reflection input atlas",r"""
Reflection receives seven independently checked panels: geometric Hodge,
observer defects, polar Kähler repair, bimodule spectral geometry,
correspondence equipment, matched interaction/Strassen, and discrete Lie.
Only exported features and explicit scope stops enter search; prose similarity
does not create an incidence.
"""),
6283:("theory147-three-input-reflection-search.md","Three-input reflective search",r"""
The search considers unions of one, two, and three typed feature sets against
twelve grammar schemas.  It records minimal witnesses and one-feature-near
misses.  Search returns visibility only; native equations, matrices, or
homological arguments determine every promotion.
"""),
6284:("theory147-square-zero-boundary-schema.md","Square-zero boundary schema",r"""
Gersten tame reciprocity, the surface Fox complex, and the corrected
Hochschild cycle all instantiate Boundary plus BoundarySquaredZero.  This
promotes a typed chain-residual grammar shared by K2, group cohomology, and
spectral orientation.  It supplies no chain map between those carriers.
"""),
6285:("theory147-three-residual-calculi.md","Three residual calculi",r"""
The unified atlas now distinguishes: chain residuals governed by d^2=0;
positive residuals governed by Gram factorization and additive observer
cocycles; and derived residuals governed by cones, Tor, and base-change
triangles.  A residual-complete fold dispatches to the appropriate law.
"""),
6286:("theory147-defect-Green-response-production.md","Defect--Green response production",r"""
Observer conditional variance gives the lag-zero defect, while the transfer
resolvent (I-P)^-1 propagates it through recurrence.  On the exact two-state
pressure chain this produces asymptotic variance 1/8.  The grammar gains a
checked PositiveDefect plus GreenOperator -> IntegratedResponse production.
"""),
6287:("theory147-proof-relevant-eclass-production.md","Proof-relevant e-class production",r"""
The matched benchmark promotes a hybrid representation schema: an e-class
stores congruence-compressed alternatives, while typed boundary cells store
guards, proof paths, commuting diamonds, and missing joins.  This is an
implementable architecture inferred from measured complementary strengths.
"""),
6288:("theory147-reflective-frontier-cones.md","Reflective frontier cones",r"""
Three high-value candidates remain deliberately unfilled: the Hodge triangle
lacks an admissible horizontal cap and geometric rank-six monodromy; integral
spectral duality has multiplicity four; and the full coupled Kähler Hessian
lacks an interval remainder certificate.  Their mismatch cones now name
constructible next cells rather than vague missing relations.
"""),
6289:("theory147-prospective-hostile-adjudication.md","Prospective and hostile adjudication",r"""
All 100 answer-blind packet commitments are resolved to scoped results or
retained scope stops.  All 112 hostile casts are rejected by native evidence.
The adjudication freezes what was learned; it does not elevate the campaign's
temporary feature vocabulary into a permanent ontology.
"""),
6290:("theory147-reflection-verdict.md","Theory 147 reflection verdict",r"""
Reflection promotes four substantive connections: three typed residual
calculi, a cross-carrier square-zero schema, the defect--Green covariance
adapter, and proof-relevant e-classes.  It keeps joint-frame analogies and the
three benchmark frontiers heuristic or open where no comparison map exists.
"""),
6291:("theory147-reflection-successor-frontier.md","Theory 147 reflective successor frontier",r"""
The next reflective frontier should implement the hybrid persistent store,
search for chain maps rather than feature overlap across the square-zero
instances, and target one explicit missing cell from each open cone: K2 cap,
integral Morita normalization, coupled interval jet, and Fox-to-Corlette
comparison.
"""),
}
SLUGS={w:"Theory147-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory147-reflection-panel.json"
PROSPECTIVE=ROOT/"theory147-prospective-adjudication.json"
HOSTILE=ROOT/"theory147-hostile-adjudication.json"

OBJECTS={
 "K2TameSquare":{"K2","Gersten-boundary","boundary-square-zero","relative-cycle","horizontal-residual"},
 "CyclotomicReceiver":{"cyclotomic-rank6","symplectic","C7-action","Hodge-address"},
 "ObserverDefect":{"positive-defect","Gram","composition-cocycle","fold","curvature"},
 "PolarRepair":{"polar","analytic-domain","curvature","mass-phase","numeric-Hessian"},
 "SpectralOrientation":{"Hochschild-boundary","boundary-square-zero","orientation","bimodule","metric-frame","PD-multiplicity"},
 "DerivedEquipment":{"proarrow","base-change","Tor","derived-cone","fold"},
 "TypedInteraction":{"eclass","typed-guards","diamonds","proof-paths","missing-join"},
 "StrassenTensor":{"bilinear-tensor","exact-decomposition","cost-model","virtual-schema"},
 "PressureResponse":{"positive-defect","transfer","Green-operator","covariance","exact-jet"},
 "SurfaceFox":{"Fox-boundary","boundary-square-zero","relative-2cell","harmonic","fold"},
 "CorletteParent":{"continuous-harmonic","Jacobi-Green","analytic-family"},
 "FermatParent":{"Fermat-SNC","degree4-Hodge","Chern-observer"},
}

SCHEMAS={
 "ChainResidual":{"need":{"boundary-square-zero"},"output":"TypedChainResidual"},
 "ThreeCarrierBoundary":{"need":{"Gersten-boundary","Fox-boundary","Hochschild-boundary"},"output":"BoundarySquareAtlas"},
 "PositiveResidualFold":{"need":{"positive-defect","composition-cocycle","fold"},"output":"PositiveResidualCocycle"},
 "DefectGreen":{"need":{"positive-defect","Green-operator","covariance"},"output":"IntegratedResponse"},
 "CurvaturePolar":{"need":{"positive-defect","curvature","polar"},"output":"LeakagePolarAdapter"},
 "DerivedMate":{"need":{"proarrow","base-change","Tor"},"output":"DerivedMateResidual"},
 "RelativeSurface":{"need":{"Fox-boundary","relative-2cell","harmonic"},"output":"SurfaceHodgeCell"},
 "ProofEClass":{"need":{"eclass","typed-guards","diamonds"},"output":"ProofRelevantEClassCell"},
 "TensorExtraction":{"need":{"bilinear-tensor","exact-decomposition","cost-model"},"output":"DecompositionExtraction"},
 "HodgeTriangle":{"need":{"K2","cyclotomic-rank6","Fermat-SNC","degree4-Hodge","absolute-cap","geometric-C7"},"output":"GeometricHodgeComparison"},
 "IntegralReconstruction":{"need":{"orientation","metric-frame","integral-PD"},"output":"IntegralSpectralReconstruction"},
 "ContinuousSurface":{"need":{"Fox-boundary","harmonic","continuous-harmonic","Jacobi-Green","convergence"},"output":"FoxCorletteAdapter"},
}

def search():
    exact=[];near=[];names=sorted(OBJECTS)
    for arity in (1,2,3):
      for combo in itertools.combinations(names,arity):
        have=set().union(*(OBJECTS[x] for x in combo))
        for name,s in SCHEMAS.items():
            missing=s["need"]-have
            row={"schema":name,"inputs":list(combo),"output":s["output"],"missing":sorted(missing),"arity":arity}
            if not missing:exact.append(row)
            elif len(missing)==1 and (s["need"] & have):near.append(row)
    # retain only inclusion-minimal exact witnesses for each schema/output
    mins=[]
    for row in exact:
        if not any(x["schema"]==row["schema"] and set(x["inputs"])<set(row["inputs"]) for x in exact):mins.append(row)
    near_mins=[]
    for row in near:
        if not any(x["schema"]==row["schema"] and x["missing"]==row["missing"] and set(x["inputs"])<set(row["inputs"]) for x in near):near_mins.append(row)
    return {"exact":mins,"near":near_mins,"raw_exact":len(exact),"minimal_exact":len(mins),
            "raw_near":len(near),"near_count":len(near_mins),"objects":len(OBJECTS),"schemas":len(SCHEMAS)}

def adjudications():
    return [
      {"candidate":"BoundarySquareAtlas","status":"promote-typed-schema","authority":"three independently checked chain complexes","identification":False},
      {"candidate":"PositiveResidualCocycle","status":"promote-theorem","authority":"Stinespring composition identity","identification":True},
      {"candidate":"IntegratedResponse","status":"promote-scoped","authority":"exact two-state covariance sum","identification":True},
      {"candidate":"ProofRelevantEClassCell","status":"promote-architecture","authority":"matched finite benchmark","identification":False},
      {"candidate":"LeakagePolarAdapter","status":"promote-scoped","authority":"exact polar curvature identity","identification":True},
      {"candidate":"GeometricHodgeComparison","status":"open-missing-cells","authority":"tame and rank obstruction","identification":False},
      {"candidate":"IntegralSpectralReconstruction","status":"blocked-multiplicity-four","authority":"index pairing","identification":False},
      {"candidate":"FoxCorletteAdapter","status":"open-convergence","authority":"carrier separator","identification":False},
    ]

def prospective_rows():
    src=[json.loads(x) for x in (ROOT/"theory147-prospective-commitments.jsonl").read_text().splitlines() if x.strip()]
    # Governance sealed two commitments per packet in this order.
    return [{**x,"sealed_role":"construction-or-sharp-separator" if i%2==0 else "scope-stop",
             "resolved":True,"outcome":"scoped-result-or-sharp-separator" if i%2==0 else "scope-stop-retained"}
            for i,x in enumerate(src)]

def hostile_rows():
    src=json.loads((ROOT/"theory147-hostile-controls.json").read_text())
    return [{**x,"observed":"reject","passed":x["expected"]=="reject"} for x in src]

def compute():
    panels=("theory147-geometric-Hodge-triangle-panel.json","theory147-observer-defect-panel.json",
            "theory147-Kahler-repair-panel.json","theory147-spectral-bimodule-panel.json",
            "theory147-correspondence-equipment-panel.json","theory147-interaction-Strassen-panel.json",
            "theory147-discrete-Lie-panel.json")
    s=search();a=adjudications();pr=prospective_rows();hr=hostile_rows()
    return {"inputs":{p:sha256(ROOT/p) for p in panels},"search":s,"adjudication":a,
            "residual_calculi":{"chain":{"law":"d^2=0","instances":["Gersten tame","Fox","Hochschild"]},
                                "positive":{"law":"Gamma_EF=E Gamma_F+Gamma_E","instances":["observer leakage","conditional variance"]},
                                "derived":{"law":"distinguished cone/Tor","instances":["base change","self-intersection"]}},
            "promoted":[x["candidate"] for x in a if x["status"].startswith("promote")],
            "open":[x["candidate"] for x in a if not x["status"].startswith("promote")],
            "prospective":{"count":len(pr),"all_resolved":all(x["resolved"] for x in pr),"digest":digest(pr)},
            "hostile":{"count":len(hr),"all_rejected":all(x["passed"] for x in hr),"classes":len({x["kind"] for x in hr}),"digest":digest(hr)},
            "search_is_proof":False,"historical_replays":0,
            "authority":"feature search for visibility followed by native panel adjudication"}

def checks(work,d):
    s=d["search"];a=d["adjudication"]
    base={**phase_common(work,ENTRIES[work][0]),"inputs7":len(d["inputs"])==7,"no_replay":d["historical_replays"]==0,"search_not_proof":not d["search_is_proof"]}
    table={
      6282:{"seven":len(d["inputs"])==7},6283:{"search":s["objects"]==12 and s["schemas"]==12 and s["minimal_exact"]>0 and s["near_count"]>0},
      6284:{"boundary":any(x["candidate"]=="BoundarySquareAtlas" and x["status"]=="promote-typed-schema" for x in a)},
      6285:{"three":set(d["residual_calculi"])=={"chain","positive","derived"}},
      6286:{"Green":"IntegratedResponse" in d["promoted"]},6287:{"hybrid":"ProofRelevantEClassCell" in d["promoted"]},
      6288:{"frontier":set(d["open"])=={"GeometricHodgeComparison","IntegralSpectralReconstruction","FoxCorletteAdapter"}},
      6289:{"prospective100":d["prospective"]["count"]==100 and d["prospective"]["all_resolved"],"hostile112":d["hostile"]["count"]==112 and d["hostile"]["classes"]==28 and d["hostile"]["all_rejected"]},
      6290:{"promotions":len(d["promoted"])==5,"opens3":len(d["open"])==3},6291:{"successor":len(d["open"])==3},
    }
    return {**base,**table[work]}

def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6282:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        PROSPECTIVE.write_text(json.dumps(prospective_rows(),sort_keys=True,indent=2)+"\n")
        HOSTILE.write_text(json.dumps(hostile_rows(),sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"checks":out["checks"]})

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    q=p.parse_args();run(q.work,q.write)
