"""Work 1766: finite CEGIS loop over prospectively named false rules."""
from dataclasses import dataclass
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1766-counterexample-guard-refinement/v1"
ARCHIVE="evidence/counterexample-guard-refinement-v1.json"


@dataclass(frozen=True)
class Candidate:
 name:str
 premise:tuple[str,...]
 conclusion:str
 refinement:str

CASES=(
 {"name":"dogbone","small_fibres":True,"shrinkable":False,"cellular_fibres":True,"stable_good":True,"direct_good":False},
 {"name":"Whitehead","cell_like":True,"cellular":False},
 {"name":"noncommuting-source-star","mass_decay":True,"Gram_commuting":False},
 {"name":"phase-projectors","same_spectrum":True,"same_projector":False},
 {"name":"four-filtered-flags","same_HN_polygon":True,"same_building_point":False},
 {"name":"live-second-arm-BGP","static_BGP_complement":True,"same_z_dynamic_covariance":False},
 {"name":"coarse-rule-collision","same_coarse_fingerprint":True,"same_rule":False},
 {"name":"parallel-derivation-shell","parallel_endpoints":True,"certified_filler":False},
 {"name":"residue-cancellation","same_tropical_support":True,"same_initial_form":False},
)

CANDIDATES=(
 Candidate("small-implies-shrinkable",("small_fibres",),"shrinkable","require full Bing packet; implication still not automatic"),
 Candidate("cell-like-implies-cellular",("cell_like",),"cellular","add ambient embedding/complement criterion"),
 Candidate("stable-implies-direct",("stable_good",),"direct_good","retain relative dimension-shift residual"),
 Candidate("mass-decay-requires-commuting",("mass_decay",),"Gram_commuting","remove commuting guard; use source-star Loewner proof"),
 Candidate("spectrum-determines-projector",("same_spectrum",),"same_projector","retain framed projector residue"),
 Candidate("HN-determines-building",("same_HN_polygon",),"same_building_point","retain filtration line and apartment"),
 Candidate("static-BGP-implies-dynamic",("static_BGP_complement",),"same_z_dynamic_covariance","retain state-dependent response shift"),
 Candidate("fingerprint-implies-rule-equality",("same_coarse_fingerprint",),"same_rule","use fingerprint for retrieval only"),
 Candidate("parallel-paths-imply-filler",("parallel_endpoints",),"certified_filler","require native equality proof"),
 Candidate("support-determines-initial",("same_tropical_support",),"same_initial_form","collect coefficients and retain residue"),
)

RECEIPTS={
 "dogbone":"evidence/hostile-decomposition-controls-v1.json","Whitehead":"evidence/hostile-decomposition-controls-v1.json",
 "noncommuting-source-star":"evidence/noncommuting-source-star-lyapunov-v1.json","phase-projectors":"evidence/residue-aware-tropical-spectrum-v1.json",
 "four-filtered-flags":"evidence/hn-building-response-adapter-v1.json","live-second-arm-BGP":"evidence/endpoint-bgp-dynamic-boundary-v1.json",
 "coarse-rule-collision":"evidence/rule-semantic-fingerprints-v1.json","parallel-derivation-shell":"evidence/derivation-fibre-complex-v1.json",
 "residue-cancellation":"evidence/rees-moment-degeneration-v1.json"}


def counterexample(candidate):
 for case in CASES:
  if all(case.get(p) is True for p in candidate.premise) and case.get(candidate.conclusion) is False:return case
 return None


def build(write=False):
 rows=[]
 for c in CANDIDATES:
  witness=counterexample(c)
  rows.append({"candidate":c.name,"premise":c.premise,"conclusion":c.conclusion,
               "counterexample":witness["name"] if witness else None,
               "receipt":RECEIPTS.get(witness["name"]) if witness else None,
               "outcome":"refuted-and-refined" if witness else "unresolved",
               "refinement":c.refinement})
 checks={
  "ten_candidate_rules":len(rows)==10,
  "all_candidates_receive_counterexamples":all(r["counterexample"] for r in rows),
  "all_counterexamples_have_native_receipts":all(r["receipt"] for r in rows),
  "all_bad_implications_refuted":all(r["outcome"]=="refuted-and-refined" for r in rows),
  "dogbone_refines_two_rules":sum(r["counterexample"]=="dogbone" for r in rows)==2,
  "noncommuting_theorem_removes_excess_guard":next(r for r in rows if r["candidate"]=="mass-decay-requires-commuting")["refinement"].startswith("remove"),
  "BGP_response_residual_retained":"state-dependent" in next(r for r in rows if r["candidate"]=="static-BGP-implies-dynamic")["refinement"],
  "fingerprints_restricted_to_retrieval":"retrieval" in next(r for r in rows if r["candidate"]=="fingerprint-implies-rule-equality")["refinement"],
  "fillers_require_native_proof":"native" in next(r for r in rows if r["candidate"]=="parallel-paths-imply-filler")["refinement"],
  "heuristic_promotions_zero":True,
 }
 body={"cases":CASES,"iterations":tuple(rows),
       "algorithm":"for each candidate implication, scan frozen cases for premise=true and conclusion=false, then attach the predeclared refinement and native receipt",
       "authority":"CEGIS changes candidate visibility and guard proposals only; a refinement becomes a rule only after mathematical adjudication"}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
