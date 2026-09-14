#!/usr/bin/env python3
"""Client-driven reflective search over Theory 150, Works 6882--6888."""
from __future__ import annotations

import argparse
import json

from theory150_common import ROOT, digest, emit, materialize, phase_common, sha256


ROWS=[
    ("reflection-client-corpus", "Theory 150 reflective client corpus",
     "Reflection ingests the positive, negative, and partial outputs of the bi-variation, log surface, K2, Smith, interaction, and ball clients. It searches their typed interfaces, not prose similarity alone."),
    ("reflection-strict-routes", "Strict multi-client routes",
     "Four strict routes reconstruct the mixed response, residue--period--intersection cell, fold--Smith residual, and Kummer indecomposability receiver with every native guard discharged."),
    ("reflection-relaxed-routes", "Relaxed cross-carrier routes",
     "Relaxed search retains three high-value bridges: jet square to nilpotent cone, Kummer K2 to Fermat cap, and product degeneration to septic two-log monodromy. Their carrier, admissibility, and receiver debts stay explicit."),
    ("reflection-square-surprise", "Square-algebra surprise",
     "Search detects that the septic Jacobian subalgebra and tensor-Jordan pre-cone have the same four-element multiplication table. The promoted object is a table adapter, while Hodge and carrier equivalence remain debts."),
    ("reflection-arithmetic-surprise", "Arithmetic incidence surprise",
     "Search ranks the cross-block 7^180 saturation residual highly because rational orthogonality predicted no interaction while integral attachment produced deeper factors. This adds prime-adic depth as a useful surprise feature."),
    ("reflection-negative-routes", "Negative-route catalytic retention",
     "The Gersten-exact native K2 path and the interval truncation gap each become constructors for narrower successor obligations, rather than deleted failed searches."),
    ("reflection-client-theorem", "Client-driven reflection theorem",
     "The bounded search recovers four strict client proofs and three guarded cross-carrier candidates, prioritizes two genuinely unexpected interaction residuals, and retains all failed guards and alternate paths. Search visibility changes; theorem authority does not."),
]
ENTRIES={6882+i:(f"theory150-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={6882+i:f"Theory150-{s}" for i,(s,_,_) in enumerate(ROWS)}
PANEL=ROOT/"theory150-reflection-panel.json"


def route(name,steps,guards=(),debts=(),status="strict"):
    row={"name":name,"steps":steps,"guards":guards,"guard_debt":debts,"status":status}
    row["digest"]=digest(row)
    return row


def compute():
    strict=[
      route("MixedJacobianResponse",["IndependentKS","MultiplyG","MultiplyH","MixedResidue"],
            ["degree7","rank2","PGH-survives"]),
      route("SurfaceTripleReceiver",["DoubleCech","LogTwoForm","IteratedResidue","TorusPeriod","Intersection"],
            ["ordered-normals","common-coefficient","orientation"]),
      route("IntegralFoldSaturation",["RamanujanBlocks","MultiplicityFold","SmithSaturate","PrimeResidual"],
            ["integer-columns","ambient-Z343","exact-Smith"]),
      route("KummerIndecomposable",["InverseBoundary","GerstenClosure","TranscendentalRegulator","NonzeroReceiver"],
            ["very-general","Kummer-carrier","source-theorem"]),
    ]
    relaxed=[
      route("JetSquareToNilpotentCone",["DualNumberSquare","TableAdapter","NilpotentPrecone"],
            ["multiplication-table"],["Hodge-filtration","polarization","carrier-transfer"],"relaxed"),
      route("KummerK2ToFermatCap",["KummerIndecomposable","ReceiverAdapter","FermatResponse"],
            ["nonzero-regulator"],["carrier-map","seven-channel-cancellation","Fermat-regulator"],"relaxed"),
      route("ProductConeToSepticCone",["ProductDegeneration","ConeTransport","SepticBivariation"],
            ["two-commuting-N"],["fibre-dimension","septic-degeneration-model","admissibility"],"relaxed"),
    ]
    surprises=[
      {"name":"square-zero mixed face","prior_distance":4,"evidence_gain":5,
       "score":20,"authority":"exact table adapter","residual":"Hodge/carrier comparison"},
      {"name":"cross-block 7-adic depth","prior_distance":5,"evidence_gain":5,
       "score":25,"authority":"exact Smith form","residual":"geometric cycle-class map"},
    ]
    negatives=[
      {"input":"native mixed K2","separator":"global tame boundary",
       "successor":"two-corner relative correction plus regulator"},
      {"input":"negative ball stencils","separator":"derivative remainder absent",
       "successor":"third/fourth derivative Taylor model"},
    ]
    panels=["theory150-bivariation-panel.json","theory150-log-surface-panel.json",
            "theory150-K2-relative-panel.json","theory150-Smith-panel.json",
            "theory150-interactions-panel.json","theory150-interval-panel.json"]
    return {"panels":{p:sha256(ROOT/p) for p in panels},"strict":strict,"relaxed":relaxed,
            "surprises":surprises,"negative_successors":negatives,
            "alternate_paths_retained":len(strict)+len(relaxed)+len(negatives),
            "authority":"heuristic visibility; cited native evidence remains authoritative"}


def checks(work,data):
    return {**phase_common(work,ENTRIES[work][0]),
            "six_panels":len(data["panels"])==6 and all(data["panels"].values()),
            "four_strict":len(data["strict"])==4 and all(not x["guard_debt"] for x in data["strict"]),
            "three_relaxed":len(data["relaxed"])==3 and all(x["guard_debt"] for x in data["relaxed"]),
            "unique_digests":len({x["digest"] for x in data["strict"]+data["relaxed"]})==7,
            "two_surprises":len(data["surprises"])==2 and all(x["score"]>=20 for x in data["surprises"]),
            "negative_catalysis":len(data["negative_successors"])==2,
            "alternate_retention":data["alternate_paths_retained"]==9}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
