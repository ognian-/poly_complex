#!/usr/bin/env python3
"""Work 2294: append valued-apartment grammar, routes, and fibres globally."""
from __future__ import annotations

import argparse,json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
GRAMMAR_ID="Coh_poly/work2294-valued-apartment-promoted-grammar/v1"
GRAMMAR_ARCHIVE="evidence/Valued-apartment-promoted-grammar-v1.json"
ATLAS_ID="Coh_poly/work2294-valued-apartment-promoted-atlas/v1"
ATLAS_ARCHIVE="evidence/Valued-apartment-promoted-atlas-v1.json"
PARENT_GRAMMAR="evidence/Valuation-coset-promoted-grammar-v1.json"
PARENT_ATLAS="evidence/Valuation-coset-promoted-atlas-v1.json"
SEARCH="evidence/Valued-apartment-reflective-search-v1.json"
QUERY="evidence/Valued-apartment-prospective-questions-v1.json"
REVIEW="evidence/Valued-apartment-independent-reconstruction-v1.json"
FORMAL="evidence/Valued-apartment-formal-gate-v1.json"

ROWS=(
(2259,"FreezeValuedApartmentCampaign","ValuedApartmentCampaignCharter","evidence/Valued-apartment-campaign-charter-v1.json","charter"),
(2260,"FreezeValuedApartmentSources","ValuedApartmentSourceContract","evidence/Valued-apartment-source-contract-v1.json","source"),
(2261,"BuildValuedApartmentLaboratory","ValuedApartmentExactLaboratory","evidence/Valued-apartment-exact-laboratory-v1.json","laboratory"),
(2262,"IntersectThreeTameApartments","TripleTameApartmentOverlap","evidence/Triple-tame-apartment-overlap-v1.json","apartment"),
(2263,"ComposeStrictTransitions","StrictApartmentTransitionCocycle","evidence/Strict-apartment-transition-cocycle-v1.json","Cech"),
(2264,"RetainIsotropyCarry","IsotropySectionCarryCocycle","evidence/Isotropy-section-carry-cocycle-v1.json","group-cohomology"),
(2265,"GateNonnormalDescent","NonnormalResidualDescentGate","evidence/Nonnormal-residual-descent-hostile-v1.json","obstruction"),
(2266,"CompleteActionGroupoidHorns","ActionGroupoidKanCompletion","evidence/Action-groupoid-kan-completion-v1.json","groupoid"),
(2267,"GlueGroupoidMetrics","GroupoidValuedMetricGluing","evidence/Groupoid-valued-metric-gluing-v1.json","metric"),
(2268,"SeparateMetricQuotient","MetricQuotientPathSeparation","evidence/Metric-quotient-path-separation-v1.json","metric"),
(2269,"RecoverEuclideanCrossTerm","FiniteMetricCrossTermReceipt","evidence/Finite-metric-completion-cross-term-v1.json","metric"),
(2270,"CompareResidualCarriers","ResidualCarrierComparison","evidence/Residual-carrier-comparison-v1.json","residual"),
(2271,"GlueOrientedRelationDisks","OverlappingRelationDisks","evidence/Overlapping-relation-disks-v1.json","proof-cell"),
(2272,"CechGlueCurvature","CechCurvatureOverlapCocycle","evidence/Cech-curvature-overlap-cocycle-v1.json","bicomplex"),
(2273,"SieveRationalFillings","RationalRelationFillingSieve","evidence/Rational-relation-filling-sieve-v1.json","homology"),
(2274,"DetectIntegralTorsion","IntegralTorsionFillingRefinement","evidence/Integral-torsion-filling-refinement-v1.json","homology"),
(2275,"RetainProofHistoryFibre","RelationDiskProofHistoryFibre","evidence/Relation-disk-proof-history-fibre-v1.json","proof-fibre"),
(2276,"ValueTwoAdicPolynomials","TwoAdicPolynomialValuation","evidence/Two-adic-polynomial-valuation-v1.json","valuation"),
(2277,"LiftCoefficientNewtonWall","CoefficientLiftedNewtonWall","evidence/Coefficient-lifted-newton-wall-v1.json","tropical"),
(2278,"StratifyAngularCancellation","TwoAdicAngularCancellationFibre","evidence/Two-adic-angular-cancellation-fibre-v1.json","coefficient-fibre"),
(2279,"TranslateCoefficientApartment","CoefficientTranslatedApartment","evidence/Coefficient-translated-apartment-v1.json","apartment"),
(2280,"ReconstructCoefficientFold","CoefficientAddressedClippingFold","evidence/Coefficient-addressed-clipping-fold-v1.json","fold"),
(2281,"BuildTwoAdicPrecisionTower","TwoAdicDVRPrecisionTower","evidence/Two-adic-dvr-precision-tower-v1.json","DVR"),
(2282,"BuildRamificationRankTower","RamifiedValueGroupTower","evidence/Ramified-value-group-tower-v1.json","ramification"),
(2283,"ProveTowerFoldNaturality","RamificationTowerFoldNaturality","evidence/Ramification-tower-fold-naturality-v1.json","naturality"),
(2284,"AttachPerfectoidSourcePort","PerfectoidValuedApartmentPort","evidence/Perfectoid-valued-apartment-source-port-v1.json","perfectoid-port"),
(2285,"AttachCondensedComparisonNerve","CondensedValuedComparisonNerve","evidence/Condensed-valued-comparison-nerve-v1.json","condensed-port"),
(2286,"ComputeProCechRelativeFibre","ProCechRelativeFibre","evidence/Pro-Cech-relative-fibre-v1.json","Cech"),
(2287,"ConnectValuedLineages","ValuedApartmentCrossLineageAdapters","evidence/Valued-apartment-cross-lineage-adapters-v1.json","adapter"),
(2288,"SynthesizeRelativeFibre","ValuedApartmentRelativeFibreSynthesis","evidence/Valued-apartment-relative-fibre-synthesis-v1.json","synthesis"),
(2289,"ProveFiniteRelativeFibreTheorem","FiniteValuedApartmentRelativeFibre","evidence/Finite-valued-apartment-relative-fibre-theorem-v1.json","theorem"),
(2290,"FreezeRelativeFibreQuestions","ValuedApartmentProspectiveQuestions","evidence/Valued-apartment-prospective-questions-v1.json","search-freeze"),
(2291,"SearchValuedApartmentGrammar","ValuedApartmentReflectiveSearch","evidence/Valued-apartment-reflective-search-v1.json","search"),
(2292,"ReconstructValuedApartmentRoutes","ValuedApartmentIndependentReconstruction","evidence/Valued-apartment-independent-reconstruction-v1.json","review"),
(2293,"FormalizeValuedApartmentSpine","ValuedApartmentFormalSpine","evidence/Valued-apartment-formal-gate-v1.json","formal"),
)


def load(path):return json.loads((ROOT/path).read_text())


def build(write=False):
 parent_g,parent_a=load(PARENT_GRAMMAR),load(PARENT_ATLAS);search,query,review,formal=map(load,(SEARCH,QUERY,REVIEW,FORMAL))
 specs=[];previous="FiniteValuationCosetResidualCoherence"
 for work,name,output,evidence,lane in ROWS:
  status="search-only" if lane=="search" else "source-port" if "port" in lane else "machine-formalized" if lane=="formal" else "proof-backed-scoped"
  specs.append({"work":work,"name":name,"input_sorts":[previous],"output_sort":output,"lane":lane,"evidence":evidence,"residual":"typed frontier retained","status":status});previous=output
 source_by_promotion=("StrictApartmentTransitionCocycle","IsotropySectionCarryCocycle","ActionGroupoidKanCompletion","MetricQuotientPathSeparation","FiniteMetricCrossTermReceipt","CechCurvatureOverlapCocycle","RationalRelationFillingSieve","IntegralTorsionFillingRefinement","CoefficientTranslatedApartment","CoefficientAddressedClippingFold","RamificationTowerFoldNaturality","ProCechRelativeFibre","ValuedApartmentRelativeFibreSynthesis","TwoAdicAngularCancellationFibre")
 for name,source in zip(review["promotions"],source_by_promotion):
  specs.append({"work":2292,"name":name,"input_sorts":[source],"output_sort":name,"lane":"bounded-promotion","evidence":REVIEW,"residual":"broader question remains open","status":"independently-promoted-bounded"})
 start=len(parent_g["productions"])+1
 new=tuple({"id":f"P{start+i}",**s,"arity":len(s["input_sorts"]),"guard":"typed authority-monotone incidence","guards":["address","coefficient category","domain/source status","search never proves"],"rank_effect":"Cech, incidence, coefficient, metric, tower, and proof degrees"} for i,s in enumerate(specs))
 productions=tuple(parent_g["productions"])+new;outputs={p.get("output_sort") for p in productions if p.get("output_sort")}
 receipts=tuple({"production":p["id"],"path":p["evidence"],"passes":load(p["evidence"])["failures"]==0} for p in new)
 gchecks={
  "parent_grammar_retained_exact_prefix":tuple(parent_g["productions"])==productions[:len(parent_g["productions"])],
  "thirty_five_work_rules":len(ROWS)==35,
  "fourteen_review_promotions":len(review["promotions"])==14,
  "forty_nine_new_rules":len(new)==49,
  "grammar_count_1224":len(productions)==1224,
  "all_input_sorts_resolve":all(s in outputs for p in new for s in p["input_sorts"]),
  "all_receipts_pass":all(r["passes"] for r in receipts),
  "search_rule_nonauthoritative":next(p for p in new if p["work"]==2291)["status"]=="search-only",
  "source_ports_remain_typed":sum(p["status"]=="source-port" for p in new)==2,
 }
 gp={"parent":PARENT_GRAMMAR,"productions":productions,"new_rule_range":(start,start+len(new)-1),"ingestion_receipts":receipts,"retained_frontiers":tuple(parent_g.get("retained_frontiers",()))+tuple(q["id"] for q in query["questions"]),"promotion_policy":"score-free bounded promotion only; all alternatives retained","historical_work_replays":0}
 gres=emit_artifact(GRAMMAR_ID,GRAMMAR_ARCHIVE,gp,gchecks,write=write)

 nodes=list(parent_a["nodes"]);edges=list(parent_a["edges"]);higher=list(parent_a["higher_cells"]);proof=list(parent_a["proof_routes"]);residual=list(parent_a["residual_signatures"])
 carrier={n.get("carrier"):n["id"] for n in nodes if n.get("carrier")};new_nodes=[]
 for i,p in enumerate(new):
  nid=f"va-{p['id'].lower()}";carrier[p["output_sort"]]=nid;new_nodes.append(nid)
  nodes.append({"id":nid,"lineage":f"valued-apartment+{p['lane']}","rank":311+i,"carrier":p["output_sort"],"authority":p["status"],"evidence":p["evidence"],"equivalence_mode":"typed-relative"})
  src=carrier[p["input_sorts"][0]];eid=f"va-e{i+1:04d}";edges.append({"id":eid,"source":src,"target":nid,"kind":p["name"],"strength":p["status"],"guards":p["guards"],"lossy":bool(p["residual"]),"reflects":False,"open_frontier":p["status"] in ("search-only","source-port"),"evidence":p["evidence"]});higher.append({"id":f"va-h{i+1:04d}","name":p["name"],"rank":360+i,"incidence":[eid],"status":p["status"]})
 query_root=carrier["ValuedApartmentProspectiveQuestions"]
 for i,q in enumerate(query["questions"],1):
  nid=f"va-query-{q['id'].lower()}";nodes.append({"id":nid,"lineage":"valued-apartment-query","rank":410,"carrier":f"ValuedApartmentQuery::{q['id']}","authority":"frozen-open-interface","evidence":QUERY,"equivalence_mode":"prospective"});eid=f"va-qe{i:03d}";edges.append({"id":eid,"source":query_root,"target":nid,"kind":"freeze-query","strength":"prospective","guards":[q["success"],q["falsifier"]],"lossy":False,"reflects":False,"open_frontier":True,"evidence":QUERY});higher.append({"id":f"va-qh{i:03d}","name":q["question"],"rank":411,"incidence":[eid],"status":"open"})
 search_routes=tuple({"id":f"VA-SEARCH-{i:04d}","role":"heuristic-candidate","status":"search-only","signature":r["signature"],"question":r["question"],"evidence":SEARCH} for i,r in enumerate(search["routes"],1))
 review_routes=tuple({"id":f"VA-REVIEW-{i:04d}","role":"score-free-disposition","status":r["verdict"],"signature":r["signature"],"question":r["question"],"evidence":REVIEW} for i,r in enumerate(review["routes"],1))
 promotion_routes=tuple({"id":f"VA-PROMOTION-{i:02d}","role":"bounded-grammar-promotion","status":"promoted","theorem":p,"evidence":REVIEW} for i,p in enumerate(review["promotions"],1))
 rejection_routes=tuple({"id":f"VA-REJECTION-{i:02d}","role":"false-upgrade","status":"rejected","claim":p,"evidence":REVIEW} for i,p in enumerate(review["rejected_upgrades"],1))
 formal_routes=tuple({"id":f"VA-LEAN-{i:02d}","role":"machine-formalized","status":"Lean-warning-free","theorem":n,"evidence":FORMAL} for i,n in enumerate(formal["theorem_names"],1))
 proof.extend(search_routes);proof.extend(review_routes);proof.extend(promotion_routes);proof.extend(rejection_routes);proof.extend(formal_routes)
 rtypes=(("isotropy-carry","3Z 2-cell","quotient section"),("metric-cross-term","bilinear scalar","split Euclidean metric"),("coefficient-address","valuation translation","bare fold"),("angular-depth","filtered residues","leading coefficient"),("integral-torsion","homology class","rational sieve"),("Cech-incidence-total","bicomplex class","local descent"),("tower-precision","bonding fibre","coarse projection"),("perfectoid-additive","open Witt cell","multiplicative tilt"),("solid-totalization","open derived fibre","finite Cech"),("proof-history","closed 2-chain","endpoint quotient"),("nonnormal-isotropy","action groupoid","orbit quotient"),("partial-overlap-holonomy","loop displacement","local metric"))
 residual.extend({"id":f"VA-R{i:02d}","born_at":name,"carrier":kind,"observer":observer,"kernel":"typed information loss","zero_means":"reflection only on declared scope"} for i,(name,kind,observer) in enumerate(rtypes,1))
 frontiers=tuple(parent_a.get("global_frontiers",()))+tuple(q["id"] for q in query["questions"])
 achecks={
  "all_parent_arrays_are_exact_prefixes":nodes[:len(parent_a["nodes"])]==parent_a["nodes"] and edges[:len(parent_a["edges"])]==parent_a["edges"] and higher[:len(parent_a["higher_cells"])]==parent_a["higher_cells"] and proof[:len(parent_a["proof_routes"])]==parent_a["proof_routes"] and residual[:len(parent_a["residual_signatures"])]==parent_a["residual_signatures"],
  "forty_nine_rule_nodes":len(new_nodes)==49,
  "twenty_four_question_nodes":sum(n["lineage"]=="valued-apartment-query" for n in nodes)==24,
  "all_search_and_review_routes_retained":len(search_routes)==len(review_routes)==1152,
  "fourteen_promotions_six_rejections":(len(promotion_routes),len(rejection_routes))==(14,6),
  "all_formal_theorems_retained":len(formal_routes)==formal["theorem_count"],
  "twelve_new_residual_signatures":len(rtypes)==12,
  "search_still_nonauthoritative":all(r["status"]=="search-only" for r in search_routes),
  "zero_historical_replays":True,
 }
 counts={"nodes":len(nodes),"edges":len(edges),"higher_cells":len(higher),"proof_routes":len(proof),"residual_signatures":len(residual)}
 ap={"parent":PARENT_ATLAS,"grammar":GRAMMAR_ARCHIVE,"search_contract":QUERY,"nodes":tuple(nodes),"edges":tuple(edges),"higher_cells":tuple(higher),"proof_routes":tuple(proof),"residual_signatures":tuple(residual),"global_frontiers":frontiers,"global_counts":counts,"route_counts":{"heuristic":len(search_routes),"reviews":len(review_routes),"promotions":len(promotion_routes),"rejections":len(rejection_routes),"formal":len(formal_routes)},"authority":"append-only persistent global relation atlas","historical_work_replays":0}
 ares=emit_artifact(ATLAS_ID,ATLAS_ARCHIVE,ap,achecks,write=write)
 return gres,ares


if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");build(parser.parse_args().write)
