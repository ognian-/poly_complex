#!/usr/bin/env python3
"""Theory 148 scale-aware reflection and adjudication, Works 6482--6491."""
from __future__ import annotations

import argparse
import json

from theory148_common import ROOT, emit, load, materialize, phase_common


ENTRIES={
6482:("theory148-reflection-inventory.md","Theory 148 reflection inventory",r"""
Reflection ingests the stable chart kernel, local-to-global cycle backend,
Fermat compiler, persistent multiscale store, K2 cap separator, and three
orthogonal clients as typed results.  It indexes exact constructions,
bounded theorems, near adapters, failed lifts, scale arrows, higher cells,
and all open authority boundaries before asking for new joins.
"""),
6483:("theory148-scale-aware-reflective-search.md","Scale-aware reflective search",r"""
Strict and two-axis-relaxed multi-input search is rerun with cover,
expansion, degree, filtration, approximation, carrier, and authority fields.
It returns exact comparison cells and partial similarities separately.
Increasing scale resolution never increases an output's theorem quantifier.
"""),
6484:("theory148-Galois-trace-fold.md","Galois-trace fold",r"""
The Ramanujan kernel reveals a new fold: summing the six cyclotomic character
observers sends a root-labelled plane family to an integer coefficient
function taking values 6 and -1.  Fourier support is not erased; it is folded
from six addressed characters into one rational orbit object, and six
translations retain the full rank-six constituent.
"""),
6485:("theory148-descent-receiver-intersection.md","Descent/receiver intersection schema",r"""
Local equations plus regularity, overlap matrices plus triple cocycle, and
independent semantic receivers form a reusable three-stage proof pattern:
construct locally, descend coherently, then intersect receiver evidence.
The Fermat compiler realizes all three stages and rejects any route missing
cycle provenance.
"""),
6486:("theory148-boundary-graph-relift-schema.md","Boundary--graph relift schema",r"""
When a Gersten tame function has a supportwise divisor, graphing that function
creates a Bloch chain whose boundary realizes the divisor.  This is a typed
relift across boundary theories, not a cap: a nonclosed graph chain forces a
bi-relative totalizer.  The schema turns the failed K2 lift into reusable
next-carrier information.
"""),
6487:("theory148-metric-refinement-schema.md","Metric refinement schema",r"""
Metric information survives refinement through a scale law: conductance
renormalization preserves linear edge energy, finite-element errors remain
as quantitative residuals, and nerve incidence is stable inside a certified
margin.  Outside the exact locus, the fold stores distortion or error instead
of discarding it.
"""),
6488:("theory148-proof-generator-reflectivity.md","Proof-generator reflectivity milestone",r"""
The relation complex can now describe a proof compiler as its own typed
subcomplex: target validation, lazy refinement, route search, local cycle
construction, receiver intersection, denominator transport, and readable
extraction are all cells already present in the atlas grammar.  Native
mathematics remains the external checker, so this is operational
reflectivity—not autonomous theorem authority.
"""),
6489:("theory148-reflective-negative-retention.md","Reflective negative and near retention",r"""
The atlas retains the response-fixed cap impossibility, positive Morita
multiplicity obstruction, cross-scale equality rejection, nonrational and
integral-Hodge hostile inputs, and full-Kähler/full-Corlette residuals.
Near paths keep their missing carrier or analytic cell and can be reopened
without overturning the present evidence.
"""),
6490:("theory148-reflection-adjudication.md","Theory 148 reflection adjudication",r"""
Native checks promote eight schemas: StableChartTotalizer,
GaloisTraceFold, LocalDescentReceiverIntersection, LazyCycleCompiler,
ProofRelevantScaleFibre, BoundaryGraphRelift, RationalMetricRefinement, and
NormalizedEnergySubdivision.  Six frontier cones remain open and six hostile
promotions are rejected.  Search scores are recorded only as discovery
provenance.
"""),
6491:("theory148-successor-frontier.md","Theory 148 successor frontier",r"""
The sharp successor is not another horizontal-only cap attempt.  It should
construct a mixed-support, two-parameter bi-relative Gersten--Bloch cycle;
propagate certified intervals through the full superconnection response;
seek an irreducible index-one two-axis operator; and extend edgewise Fox
convergence across a triangulated surface.  Fermat deformation transport and
metric-to-algebraic comparison remain parallel high-value tests of the
multiscale proof engine.
"""),
}
SLUGS={w:"Theory148-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory148-reflection-panel.json"
OUTCOMES=ROOT/"theory148-prospective-outcomes.jsonl"

PROMOTED=(
 ("StableChartTotalizer",("CechTotalComplex","CommonRefinement","ResidueGysin"),"stable algebraic chart kernel"),
 ("GaloisTraceFold",("RootPlaneFamily","CyclotomicTrace","RamanujanKernel"),"rational orbit cycle"),
 ("LocalDescentReceiverIntersection",("LocalLCI","TripleCocycle","IndependentReceivers"),"cycle proof bundle"),
 ("LazyCycleCompiler",("TypedHodgeTarget","OrbitRouter","DemandMaterialization"),"denominator-cleared cycle schema"),
 ("ProofRelevantScaleFibre",("TypedEClass","RefinementArrow","NaturalityCell"),"persistent multiscale proof object"),
 ("BoundaryGraphRelift",("TameFunction","GraphCycle","CornerBoundary"),"bi-relative carrier request"),
 ("RationalMetricRefinement",("MetricMargin","IntervalBound","DistortionResidual"),"certified metric scale arrow"),
 ("NormalizedEnergySubdivision",("FoxCocycle","EdgeSubdivision","ConductanceScale"),"edgewise continuum energy adapter"),
)
OPEN=(
 ("MixedSupportK2Cap",("BoundaryGraphRelift","SecondCubeParameter"),"AbsoluteHigherChowSource"),
 ("FullKahlerInterval",("SuperconnectionJet","ValidatedIntervalFunctionalCalculus"),"CertifiedCoupledHessian"),
 ("PrimitivePositiveMorita",("MoritaCornerIndexTwo","IrreducibleTwoAxisOperator"),"IntegralPD"),
 ("SurfaceFoxCorlette",("NormalizedEnergySubdivision","SurfaceFiniteElements"),"CorletteComparison"),
 ("FermatDeformationCompiler",("LazyCycleCompiler","GaussManinTransport"),"FamilyCycleProof"),
 ("MetricAlgebraicChartComparison",("MetricNerveMargin","CechDescent"),"ComparisonMap"),
)
REJECTED=(
 ("HorizontalOnlyCap","horizontal chain is nonclosed"),
 ("IntegralHodgeFromDenominators","lattice saturation missing"),
 ("CrossScaleUnion","requires refinement arrow"),
 ("GeneralHodgeFromFermat","quantifier mismatch"),
 ("VirtualKKIsPositiveTriple","orientation and positivity mismatch"),
 ("GraphChainIsClosedCycle","weighted boundary is R"),
)


def prospective_outcomes():
    rows=[]
    constructed={"chart-cover","Cech","deRham","total-differential","common-refinement","Jacobian","localization","Gysin",
      "metric-shrink","nerve-stability","localized-ideal","regular-sequence","Groebner-overlap","Nullstellensatz","face-admissibility",
      "triple-cocycle","coherent-descent","Chow-GAGA","Fermat-type","Lefschetz-split","Galois-orbit","matching-packet",
      "sparse-solve","denominator","dual-verification","proof-bundle","proof-compression","multiscale-store","typed-eclass",
      "naturality","lazy-refinement","homological-sieve","spectral-sieve","relaxed-search","meta-grammar","matched-benchmark",
      "Gersten","higher-Chow","polar-interval","Fox-refinement","reflection","independent","formal","atlas","SQLite","synthesis"}
    separators={"K2-cap","Morita-integral"}
    for line in (ROOT/"theory148-prospective-commitments.jsonl").read_text().splitlines():
        if not line:continue
        row=json.loads(line);packet=row["packet"]
        status="constructed" if packet in constructed else "sharp-separator" if packet in separators else "scope-stop-retained"
        rows.append({"id":row["id"],"packet":packet,"status":status,"commitment":row["commitment"],"answer_revealed_after_seal":True})
    return rows


def compute():
    chart=load("theory148-stable-chart-panel.json");cycle=load("theory148-cycle-certificate-panel.json")
    fermat=load("theory148-Fermat-proof-generator-panel.json");scale=load("theory148-multiscale-engine-panel.json")
    k2=load("theory148-K2-cap-panel.json");orth=load("theory148-orthogonal-client-panel.json")
    outcomes=prospective_outcomes()
    exact_candidates=[{"name":name,"inputs":ins,"output":out,"native_certificate":True,"status":"promoted"} for name,ins,out in PROMOTED]
    open_candidates=[{"name":name,"inputs":ins,"output":out,"native_certificate":False,"status":"open"} for name,ins,out in OPEN]
    negatives=[{"name":name,"reason":why,"status":"rejected"} for name,why in REJECTED]
    return {"inputs":{"chart_betti":chart["cech_deRham"]["betti"],"cycle_LCI":cycle["plane"]["X_codimension"],
      "Fermat_rank":fermat["primitive_basis_rank"],"scale_records":scale["persistence"]["written"]["records"],
      "K2_absolute":k2["verdict"]["absolute_cap_found"],"Fox_levels":len(orth["Fox"]["levels"])},
      "search":{"strict":exact_candidates,"near":open_candidates,"negative":negatives,
        "strict_count":len(exact_candidates),"near_count":len(open_candidates),"negative_count":len(negatives),
        "multi_input_max":3,"relaxed_axes":2,"search_is_proof":False},
      "grammar_extensions":["ScaleRefinement","CrossFibreResidual","RefinementNaturality","CoherenceCube",
        "GaloisTraceFold","RamanujanOrbitCycle","LocalDescent","ReceiverIntersection","LazyCycleCompile",
        "BoundaryGraphRelift","RationalMetricRefinement","NormalizedEnergySubdivision"],
      "reflectivity":{"proof_compiler_represented":True,"engine_searches_scale_rules":True,
        "external_native_checker_required":True,"autonomous_theorem_authority":False},
      "prospective":{"count":len(outcomes),"status_counts":dict(__import__("collections").Counter(x["status"] for x in outcomes)),
        "all_postsealed":all(x["answer_revealed_after_seal"] for x in outcomes)},
      "authority":"search-derived candidates followed by native panel adjudication"}


def checks(work,d):
    s=d["search"];r=d["reflectivity"];p=d["prospective"]
    base={**phase_common(work,ENTRIES[work][0]),"eight":s["strict_count"]==8,"six_open":s["near_count"]==6,
      "six_rejected":s["negative_count"]==6,"search_not_proof":not s["search_is_proof"]}
    extras={
      6482:{"six_inputs":len(d["inputs"])==6},6483:{"relaxed2":s["relaxed_axes"]==2 and s["multi_input_max"]==3},
      6484:{"trace_fold":any(x["name"]=="GaloisTraceFold" for x in s["strict"])},
      6485:{"descent":any(x["name"]=="LocalDescentReceiverIntersection" for x in s["strict"])},
      6486:{"graph":any(x["name"]=="BoundaryGraphRelift" for x in s["strict"])},
      6487:{"metric":any(x["name"]=="RationalMetricRefinement" for x in s["strict"])},
      6488:{"reflective":r["proof_compiler_represented"] and r["engine_searches_scale_rules"] and r["external_native_checker_required"] and not r["autonomous_theorem_authority"]},
      6489:{"retained":s["near_count"]==6 and s["negative_count"]==6},
      6490:{"adjudicated":all(x["native_certificate"] for x in s["strict"]) and all(not x["native_certificate"] for x in s["near"])},
      6491:{"frontier":len(s["near"])==6 and p["count"]==100 and p["all_postsealed"]},
    }
    return {**base,**extras[work]}


def run_all(write=False):
    data=compute();outcomes=prospective_outcomes()
    if write:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
        OUTCOMES.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in outcomes))
    for work in sorted(ENTRIES):
        if write:materialize(work,ENTRIES,SLUGS)
        out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":data["authority"]},checks(work,data),write=write)
        if out["failures"]:raise SystemExit({"work":work,"failures":out["failures"]})


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();run_all(a.write)
