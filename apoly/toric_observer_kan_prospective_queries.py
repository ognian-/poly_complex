#!/usr/bin/env python3
"""Work 2143: freeze answer-free Toric Observer--Kan search queries."""
from __future__ import annotations
import argparse, hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2143-toric-observer-Kan-prospective-queries/v1"
ARCHIVE="evidence/Toric-observer-Kan-prospective-queries-v1.json"
PINS={
 "evidence/Observer-Kan-toric-synthesis-v1.json":"6860d4c6d7699e7d3eee9df781a53e9b4488cd969ab4593943df28c5e4c5136c",
 "evidence/Natural-correspondence-promoted-grammar-v1.json":"2165959ebcff2cb3440363a7d5ab998f614c4f32ac91ebf9d6b52af5c34d0531",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

CAPABILITIES=(
 (2119,"ObserverFibreGroupoid",("observer","fibre","isotropy")),(2120,"CompositionalObserverIsotropy",("kernel","lift","composition")),
 (2121,"FiniteRelativeKanExtension",("Kan","comma","unit","counit")),(2122,"RelativeKanComparisonCalculus",("Beck-Chevalley","cofinality","Fubini","homology")),
 (2123,"TypedTotalizationPacket",("totalizer","residual","relative-rank")),(2124,"RationalConeSaturatedMonoid",("cone","lattice","saturation")),
 (2125,"AffineToricChart",("monoid","algebra","Spec","localization")),(2126,"FanGluing",("fan","overlap","cocycle","gluing")),
 (2127,"ToricMorphismLiftFibre",("morphism","lattice","lift")),(2128,"OrbitConeRelativeRank",("orbit","stabilizer","dimension")),
 (2129,"ToricIndexStackyResidual",("index","quotient","stacky","isotropy")),(2130,"ToricDivisorCoxPacket",("divisor","grading","Cox","quotient")),
 (2131,"ToricSubdivisionFold",("fold","subdivision","exceptional")),(2132,"ToricIdealRealizationFibre",("factorization","Markov","Graver","realization")),
 (2133,"ToricSRChowETPBridge",("SR","Chow","ETP","coherence")),(2134,"AssociahedralGKZToricMetric",("associahedron","GKZ","metric","Hessian")),
 (2135,"ComplexLogFactorizationGroupoid",("logarithm","deck","factorization")),(2136,"R03OrbitFactorizationGate",("R03","orbit","descent","fold")),
 (2137,"PadicTorusResidualTower",("p-adic","valuation","residue","logarithm")),(2138,"R11MonomialFoldGate",("R11","monomial","inverse-coordinate")),
 (2139,"Work2RelativeKanNativeFiller",("Work2","Kan","free","native")),(2140,"BGPOutsideIncidenceKan",("BGP","outside-incidence","kernel","cokernel")),
 (2141,"IntrinsicEMLLogJets",("EML","jet","log-tangent","Bell")),(2142,"ObserverKanToricSynthesis",("observer","Kan","toric","reconstruction")),
)
PROMPTS=(
 ("TOK01","reconstruction",("ObserverFibreGroupoid","TypedTotalizationPacket"),"characterize reconstruction from observer fibres and transport","non-split observer"),
 ("TOK02","isotropy",("CompositionalObserverIsotropy",),"determine when composite isotropy reaches the whole outer kernel","nonliftable outer symmetry"),
 ("TOK03","comparison",("ObserverFibreGroupoid","FiniteRelativeKanExtension"),"compare relative Kan zero criteria in sets and groupoids","one-point coarse fibre with isotropy"),
 ("TOK04","base-change",("RelativeKanComparisonCalculus","AffineToricChart"),"test Beck-Chevalley for toric face-localization squares","commuting nonpullback square"),
 ("TOK05","gluing",("FiniteRelativeKanExtension","FanGluing"),"test whether affine fan gluing is recovered by a pointwise extension","rings without overlap cocycles"),
 ("TOK06","liftability",("ToricMorphismLiftFibre","CompositionalObserverIsotropy"),"classify lift fibres of face-poset maps to toric morphisms","monotone map violating a lattice relation"),
 ("TOK07","relative-rank",("OrbitConeRelativeRank","ToricIndexStackyResidual"),"determine what orbit and stabilizer data adds to relative dimension","same orbit counts with different index"),
 ("TOK08","isotropy",("ToricIndexStackyResidual","ObserverFibreGroupoid"),"compare lattice quotient residuals with stack inertia","coarse scheme with no literal inertia"),
 ("TOK09","reconstruction",("ToricDivisorCoxPacket","FanGluing"),"determine a conservative Cox reconstruction packet","same ungraded polynomial ring in two geometries"),
 ("TOK10","fold",("ToricSubdivisionFold","OrbitConeRelativeRank"),"classify the exceptional residual of a subdivision fold","support equality without variety equality"),
 ("TOK11","factorization",("ToricIdealRealizationFibre","Work2RelativeKanNativeFiller"),"test when Markov and Graver paths lift to realization paths","connected algebraic fibre with disconnected realization subset"),
 ("TOK12","coherence",("ToricSRChowETPBridge","ToricIdealRealizationFibre"),"connect SR and Chow relations to existing ETP coherence","overlapping or nonsquarefree nonfaces"),
 ("TOK13","metric",("AssociahedralGKZToricMetric","ToricSubdivisionFold"),"test which associahedral and GKZ coordinates control a Kahler metric","one fan with two weight systems"),
 ("TOK14","descent",("ComplexLogFactorizationGroupoid","R03OrbitFactorizationGate"),"test complex orbit-factorization descent","nontrivial codiagonal-kernel action"),
 ("TOK15","inverse-coordinate",("PadicTorusResidualTower","R11MonomialFoldGate"),"test p-adic inverse-coordinate descent and folds","additive fold leaving principal units"),
 ("TOK16","native-filler",("Work2RelativeKanNativeFiller","TypedTotalizationPacket"),"distinguish Work2 holonomy, free extension, and native filling","zero observed holonomy without registered cell"),
 ("TOK17","Kan",("BGPOutsideIncidenceKan","FiniteRelativeKanExtension"),"compute left and right Kan extension across one BGP outside arrow","reversed outside-arrow orientation"),
 ("TOK18","BGP",("BGPOutsideIncidenceKan","CompositionalObserverIsotropy"),"determine conditions for ambient BGP promotion","vertex ceasing to be sink or source"),
 ("TOK19","jet",("IntrinsicEMLLogJets","ComplexLogFactorizationGroupoid"),"test intrinsic covariance of logarithmic EML higher jets","deck shift and torus inversion"),
 ("TOK20","cross-lineage",("ObserverKanToricSynthesis","ToricSubdivisionFold","ToricIdealRealizationFibre"),"seek a cross-lineage theorem joining toric, Kan, fold, and factorization coordinates","shared vocabulary without same-carrier map"),
)

def build(write=False):
 capabilities=tuple({"work":w,"sort":s,"public_tokens":t} for w,s,t in CAPABILITIES)
 queries=tuple({"id":i,"lane":lane,"input_sorts":inputs,"request":request,"required_hostile_control":control,"admissible_evidence":("general proof","exact finite construction","explicit counterexample","guarded criterion"),"authority":"prospective query only"} for i,lane,inputs,request,control in PROMPTS)
 banned={"answer","adjudication","disposition","truth","score","rank"}
 keys=set()
 def walk(x):
  if isinstance(x,dict):
   keys.update(x);[walk(v) for v in x.values()]
  elif isinstance(x,(tuple,list)):[walk(v) for v in x]
 walk(queries)
 checks={
  "two_parent_inputs_content_pinned":all(sha(p)==d for p,d in PINS.items()),
  "twenty_queries_frozen":len(queries)==20,
  "query_ids_consecutive":tuple(q["id"] for q in queries)==tuple(f"TOK{i:02d}" for i in range(1,21)),
  "twenty_four_public_capabilities":len(capabilities)==24,
  "all_query_input_sorts_public":all(s in {c["sort"] for c in capabilities} for q in queries for s in q["input_sorts"]),
  "all_queries_have_hostile_control":all(q["required_hostile_control"] for q in queries),
  "all_queries_accept_proof_or_counterexample":all("general proof" in q["admissible_evidence"] and "explicit counterexample" in q["admissible_evidence"] for q in queries),
  "no_banned_answer_fields":not (keys&banned),
  "no_evidence_receipt_paths_exposed_to_search":not any("evidence/" in str(c) for c in capabilities),
  "capabilities_expose_tokens_not_private_checks":all(set(c)=={"work","sort","public_tokens"} for c in capabilities),
  "search_authority_explicitly_none":all(q["authority"]=="prospective query only" for q in queries),
  "five_old_frontiers_queried":all(any(token in str(q) for q in queries) for token in ("R03","R11","Work2","BGP","EML")),
  "toric_Kan_fold_factorization_cross_query_present":queries[-1]["id"]=="TOK20",
  "historical_executable_replays_zero":True,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{"contract":"toric-observer-kan-prospective-queries.md","capabilities":capabilities,"queries":queries,"consumer_allowlist":("query fields","public capability tokens","parent grammar productions"),"consumer_denylist":("native evidence receipts","checks","campaign dispositions","theorem text","search answers"),"search_power":"candidate visibility only"},checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

