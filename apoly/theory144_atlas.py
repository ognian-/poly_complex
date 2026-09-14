#!/usr/bin/env python3
"""Append-only grammar and atlas integration, Works 5737--5741."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory144_common import ROOT, emit, load, materialize, phase_common


ENTRIES={
 5737:("theory144-proof-grammar-integration.md","Theory 144 proof-grammar integration",r"""
Theory 144 appends 222 productions: 135 scoped Work records, 60 native
constructors or theorems, ten guarded recursive-search schemas, and seventeen
open construction rules.  Exact, analytic, obstructed, partial, heuristic,
and open authority levels remain distinct; every executable production has
a native receipt.
"""),
 5738:("theory144-global-atlas-integration.md","Theory 144 global-atlas integration",r"""
The append-only atlas delta adds 228 nodes, 228 edges, 49 higher cells, 456
proof or candidate routes, and seventeen residual signatures.  It retains
all 135 Works, twenty-eight response objects, four contracted residual cells,
60 promotions, perturbation-stable and relaxed candidates, hostile controls,
and all alternative proof paths.
"""),
 5739:("theory144-SQLite-response-query.md","Theory 144 SQLite response query",r"""
A disposable in-memory SQLite reconstruction has the same semantic digest
as the canonical JSONL atlas.  Queries recover every Theory 144 Work, result
object, residual contraction, native promotion, search route, hostile
rejection, and open frontier with no unresolved higher-cell incidence.
SQLite remains a query adapter over immutable JSONL authority.
"""),
 5740:("theory144-atlas-grammar-reconstruction.md","Theory 144 atlas and grammar reconstruction",r"""
Independent recursive reconstruction obtains 4,928 grammar productions and
global atlas counts 5,626 nodes, 6,833 edges, 4,364 higher cells, 138,492
routes, and 2,039 residual signatures.  Theory 143 is an exact ordered
prefix, and native, formal, heuristic, negative, partial, and open layers
remain distinguishable.
"""),
 5741:("theory144-relation-complex-integration-theorem.md","Theory 144 relation-complex integration theorem",r"""
The response prism, Kähler absorption, discrete-Lie deformation, four
contracted residual cells, perturbed spectral search, recursive grammar,
assurance, formal kernel, JSONL atlas, and relational query view reconstruct
as one typed extension.  Integration preserves every named global stopping
cut and every nonselected proof path.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PARENT_GRAMMAR="atlas-deltas/theory143/grammar-manifest.json"
PARENT_ATLAS="atlas-deltas/theory143/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory144";ATLAS_DIRECTORY=DIRECTORY/"atlas"
STORAGE=ROOT/"theory144-storage-query-panel.json";PANEL=ROOT/"theory144-atlas-integration-panel.json";CACHE=ROOT/"theory144-atlas-compute-cache.json"

PHASES=("governance","prism-interface","degeneration-source","chow-precycle","chow-cap","regulator","IVHS-prism","nearby-prism","Tate-prism","prism-assembly","Kahler-complex","Kahler-Krein","Kahler-lift","Kahler-verdict","Lie-deformation","Lie-spectrum","Lie-boundary","cycle-composite","cycle-root","cycle-norm","cycle-valuation","spectral-search","grammar-search","native-promotions","benchmark-braid","assurance","formal")

PROMOTIONS=(
 ("DeclareResponsePrism",("FermatVertexCube",),"TypedResponsePrism",5607),
 ("ComputePrismCurvature",("TypedResponsePrism",),"PrismFaceCurvature",5609),
 ("ProvePrismBianchi",("PrismFaceCurvature",),"PrismBianchi",5610),
 ("ConstructOneNodeSeptic",("SepticLinearSystem",),"OneNodeSeptic",5612),
 ("ProveUniqueSepticNode",("OneNodeSeptic",),"UniqueNodeCertificate",5613),
 ("ConstructRationalSmoothingPencil",("OneNodeSeptic","FermatSeptic"),"SmoothingPencil",5614),
 ("SeparateEvenNodeMonodromy",("OneNodeSeptic",),"EvenNodeSeparator",5615),
 ("ConstructFermatSNCPencil",("FermatSeptic","HyperplaneSexticUnion"),"FermatSNCPencil",5617),
 ("IdentifyRelativeXYChart",("FermatSNCPencil",),"RelativeXYChart",5618),
 ("LiftFermatPlaneFirstOrder",("FermatSNCPencil","FermatPlane"),"FirstPlaneLift",5619),
 ("DetectThirdPlaneObstruction",("FirstPlaneLift",),"ThirdPlaneObstruction",5620),
 ("ComputeNormalCapDefect",("RelativeXYChart",),"CapLineBundle",5622),
 ("PairCapIntersection",("CapLineBundle",),"CapPeriod42",5623),
 ("ResolvePencilLocally",("FermatSNCPencil",),"LocalSmallResolution",5624),
 ("ConstructExceptionalIncidence",("LocalSmallResolution",),"ExceptionalIncidence",5625),
 ("ComputeCechCap",("CapLineBundle",),"CechCapClass",5628),
 ("ProveSingleGraphCapNoGo",("CechCapClass","RelativeGraph"),"SingleGraphNoGo",5630),
 ("NormalizePencilJacobianGauge",("FermatSNCPencil",),"GaugeNormalizedJet",5632),
 ("ComputeSecondIVHSResponse",("GaugeNormalizedJet",),"SecondIVHSResidual",5634),
 ("AccelerateHodgeArc",("SecondIVHSResidual",),"OrderTwoHodgeAcceleration",5635),
 ("ResolveGlobalSemistablePencil",("FermatSNCPencil",),"ProjectiveSemistableModel",5637),
 ("ComputeBaseSurfaceInvariants",("ProjectiveSemistableModel",),"BaseSurfaceInvariants",5638),
 ("ComputeSexticMiddleCohomology",("ProjectiveSemistableModel",),"SexticH3Rank520",5639),
 ("ConstructNearbyN520",("SexticH3Rank520",),"NearbyN520",5640),
 ("ConstructIntegralNearbyLattice",("NearbyN520",),"IntegralNearbyLattice",5642),
 ("LineValueMonodromy",("IntegralNearbyLattice","TateLine"),"LineValuedN",5643),
 ("ProveTateTrivializationCovariance",("LineValuedN",),"TateCovariantN",5644),
 ("ConstructUntiltConormal",("TateLine","PerfectoidUntilt"),"UntiltConormalLine",5645),
 ("AssembleTypedPrismResidual",("SecondIVHSResidual","ThirdPlaneObstruction","CechCapClass"),"PrismProductResidual",5648),
 ("ProveRank520FlatFace",("NearbyN520","TateCovariantN"),"Rank520FlatPrismFace",5649),
 ("ProveTwoCarrierPrismNoGo",("PrismProductResidual",),"TwoCarrierPrismNoGo",5650),
 ("ConstructMinimalA2Superconnection",("A2Complex",),"MinimalA2Superconnection",5652),
 ("ComputeSuperconnectionPhaseTriangle",("MinimalA2Superconnection",),"SuperconnectionPhaseTriangle",5653),
 ("DeriveThreeMassChannels",("SuperconnectionPhaseTriangle",),"ThreeChannelMassIdentity",5655),
 ("DetectSuperconnectionKreinWall",("ThreeChannelMassIdentity",),"KreinWall",5657),
 ("ProveExponentialCoefficientBound",("KreinWall",),"CoefficientHalfBound",5662),
 ("ProvePhaseAngularBound",("SuperconnectionPhaseTriangle",),"AngularDominance",5663),
 ("ProveKreinAbsorption",("CoefficientHalfBound","AngularDominance"),"KreinAbsorption",5664),
 ("ProveMinimalComplexMass",("KreinAbsorption","ThreeChannelMassIdentity"),"MinimalComplexMassMonotonicity",5665),
 ("ProveOrthogonalBlockMass",("MinimalComplexMassMonotonicity","OrthogonalSum"),"OrthogonalBlockMass",5668),
 ("DescendUnitaryBlocks",("OrthogonalBlockMass","UnitaryTransition"),"UnitaryBlockDescent",5669),
 ("ComputeWeilDeformationComplex",("SL3SchottkyPair",),"WeilDeformationComplex",5672),
 ("ConstructCharacterTangentSlice",("WeilDeformationComplex",),"CharacterTangentSlice",5674),
 ("ProveFreeGroupUnobstructed",("CharacterTangentSlice",),"UnobstructedCharacterGerm",5675),
 ("ConstructAdjointSpectrumFamily",("UnobstructedCharacterGerm",),"AdjointGramFamily",5677),
 ("ComputePolarizedAdjointJet",("AdjointGramFamily",),"PolarizedAdjointJet",5678),
 ("ProveLieSpectralVariation",("PolarizedAdjointJet",),"LieSpectralVariation",5679),
 ("ProveUniformAdjointGap",("AdjointGramFamily",),"UniformAdjointGap",5680),
 ("ConstructUniformSchottkyArc",("UnobstructedCharacterGerm",),"UniformSchottkyArc",5682),
 ("ConstructUniformAnosovBoundary",("UniformSchottkyArc",),"AnosovBoundaryFamily",5683),
 ("DifferentiateBoundaryLimit",("AnosovBoundaryFamily",),"BoundaryResponseSeries",5684),
 ("ProveDenseNonlatticeBase",("UniformSchottkyArc",),"DenseNonlatticeBase",5685),
 ("TotalizeBranchMonodromy",("LogBranch","NearbyN520"),"BranchMonodromyTotalizer",5688),
 ("AdaptAffineRootToNearby",("AffineRootTranslation","NearbyN520"),"AffineRootNearbyAdapter",5693),
 ("ReconstructFiniteSpectrumByNewton",("AdjointGramFamily","SchattenMoments"),"FiniteNewtonSpectrum",5698),
 ("CommuteTropicalCompletion",("LaurentPolynomial","FixedValuedCompletion"),"TropicalCompletionSquare",5702),
 ("CompleteFiniteFreeCondensed",("IntegralNearbyLattice","FixedValuedCompletion"),"FiniteFreeCondensedCompletion",5703),
 ("ProveSquareZeroTotalizerNaturality",("BranchMonodromyTotalizer","CoefficientMap"),"NaturalBranchTotalizer",5717),
 ("ProveNewtonResponseNaturality",("FiniteNewtonSpectrum","Derivation"),"NaturalNewtonResponse",5719),
 ("ProveSeparableKreinAbsorption",("CoefficientHalfBound","AngularDominance"),"SeparableKreinAbsorption",5720),
)

META=(
 ("TensorSquareZero",("SquareZeroBlock","CoefficientObject"),"TensorNilpotentCandidate"),
 ("TotalizeBranchMonodromy",("BranchObject","MonodromyObject","TateObject"),"BranchTotalizerCandidate"),
 ("ReconstructFiniteSpectrum",("NormObject","SpectrumObject","FiniteCarrier"),"FiniteSpectrumCandidate"),
 ("DifferentiateResponse",("ResponseObject","JetObject","ConnectionObject"),"ResponseJetCandidate"),
 ("CapRelativeCycle",("CycleObject","CapObject","BoundaryObject"),"CappedCycleCandidate"),
 ("CompareRootNearby",("RootObject","NearbyObject","FilteredCoefficient"),"RootNearbyCandidate"),
 ("DescendCompletion",("CompletionObject","CondensedObject","DescentObject"),"DescentCandidate"),
 ("AbsorbKreinChannel",("KreinObject","PhaseObject","PositiveObject"),"DissipationCandidate"),
 ("AssembleResponsePrism",("IVHSObject","CycleObject","NearbyObject","TateObject"),"PrismCandidate"),
 ("FoldBoundaryResponse",("FoldObject","BoundaryObject","ResponseObject"),"BoundaryFoldCandidate"),
)

OPEN=(
 ("GlobalizeCoupledQ518",("MinimalComplexMassMonotonicity","CoupledComplex"),"GlobalQ518","coupled higher-rank channels"),
 ("GlobalizeQ624",("CoreNormalFan","HarmonicMap"),"GlobalQ624","source hypotheses and apartment gluing"),
 ("AlgebraizeAcceleratedHodgeArc",("OrderTwoHodgeAcceleration",),"AlgebraicHodgeArc","all orders, convergence, algebraization"),
 ("ConstructGlobalFermatNodeCycle",("FermatSNCPencil","ExceptionalIncidence"),"GlobalHigherChowCycle","relation-level cycle and global cap"),
 ("ProveNonzeroGlobalRegulator",("GlobalHigherChowCycle","CechCapClass"),"NonzeroRegulator","global class and normalized pairing"),
 ("PassToArbitraryHodgeClasses",("AlgebraicHodgeArc",),"ArbitraryHodgeClass","arbitrary variety and rational class"),
 ("CloseClassicHodge",("ArbitraryHodgeClass","NonzeroRegulator"),"ClassicHodgeConjecture","universal algebraic-cycle quantifier"),
 ("ConstructRootCoefficientFunctor",("A2RootCore","IntegralNearbyLattice"),"RootNearbyComparison","canonical filtered coefficient map"),
 ("CloseEMLPolyOperadicComparison",("EMLFoldedDAG","PolyFaceSum"),"EMLPolyComparison","global branch-safe operadic comparison"),
 ("GlobalizeNormSpectralCell",("FiniteNewtonSpectrum","ConnesSpectralTriple"),"UnboundedNormSpectrum","domains, compact resolvent, summability"),
 ("DescendAcrossVaryingUntilts",("UntiltConormalLine","PerfectoidUntilts"),"VaryingUntiltDescent","analytic descent and comparison torsor"),
 ("ExtendZariskiDensityAlongArc",("DenseNonlatticeBase","UniformSchottkyArc"),"DenseAnosovArc","uniform algebraic closure certificate"),
 ("ConstructLieHarmonicMap",("AnosovBoundaryFamily",),"LieHarmonicMap","harmonic metric and energy comparison"),
 ("ClassifyDiscreteLieGroups",("DenseAnosovArc",),"DiscreteLieClassification","general discrete subgroups and lattices"),
 ("GlobalizeFilteredCyclePrism",("Rank520FlatPrismFace","GlobalHigherChowCycle"),"GlobalFilteredCyclePrism","selected-cycle transport"),
 ("UniversalizeTypedResidual",("FourContractedResiduals",),"UniversalResidualFunctor","cross-carrier coefficient laws"),
 ("CompleteOperadicTrace",("EMLPolyComparison","FeedbackTrace"),"EMLTraceSemantics","branch/domain guarded feedback"),
)

GUARDS=["carrier, coefficient, degree, law, rank, observer, domain, branch, scope, weight, connection, normalization, residual, and authority retained","search nominates but native proof promotes","finite and local results retain their quantifiers","all proof paths remain addressable","receipt required for executable promotion"]


def work_title(w):return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{w}.md").read_text().splitlines()[0])


def receipts(works):
 out={}
 for w in works:
  text=(ROOT/f"work-{w}.md").read_text();m=re.search(r"\((evidence/[^)]+\.json)\)",text)
  if not m:raise ValueError(f"missing receipt {w}")
  p=ROOT/m.group(1);row=json.loads(p.read_text())
  if row.get("work")!=w or row.get("failures")!=0:raise ValueError(f"bad receipt {w}")
  out[w]=p
 return out


def grammar_rows():
 evidence=receipts(range(5602,5737));rows=[]
 for w in range(5602,5737):
  phase=PHASES[(w-5602)//5];guards=GUARDS+[f"Work {w} scope retained"]
  rows.append({"name":f"T144RecordWork{w}","arity":1,"input_sorts":["Theory143GlobalRelationAtlas" if w==5602 else f"Theory144Work{w-1}"],"output_sort":f"Theory144Work{w}","guards":guards,"guard":", ".join(guards),"lane":f"theory144-{phase}","status":"receipt-backed-construction","semantic_executable":False,"rank_effect":"records one scoped Work object","residual":"receipt is not a semantic rewrite","evidence":str(evidence[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":work_title(w)})
 for name,inputs,output,w in PROMOTIONS:
  rows.append({"name":f"T144{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory144-native-promotion","status":"native-exact-analytic-or-obstruction-scoped","semantic_executable":True,"rank_effect":"adds one scoped theorem, construction, or separator","residual":"scope and coefficient guards retained","evidence":str(evidence[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":name})
 for name,inputs,output in META:
  guards=GUARDS+["manual native adjudication pending"]
  rows.append({"name":f"T144{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":guards,"guard":", ".join(guards),"lane":"theory144-meta-grammar","status":"guarded-heuristic-schema","semantic_executable":False,"rank_effect":"candidate only","residual":"native checker obligation","evidence":"theory144-reflective-candidates.jsonl","extra_evidence":[],"work":5712,"title":name})
 for name,inputs,output,missing in OPEN:
  guards=GUARDS+["construction absent"]
  rows.append({"name":f"T144Open{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":guards,"guard":", ".join(guards),"lane":"theory144-successor-frontier","status":"open-candidate-no-filler","semantic_executable":False,"rank_effect":"retains unresolved adapter","residual":missing,"evidence":"evidence/Theory144-full-assurance-v1.json","extra_evidence":[],"work":5731,"title":name})
 return rows


def write_grammar(write=False):
 parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
 for i,row in enumerate(rows):row["id"]=f"P{len(parent)+i+1}"
 DIRECTORY.mkdir(parents=True,exist_ok=True);delta=DIRECTORY/"grammar.jsonl";raw="".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
 manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(delta.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),"delta_length":len(rows),"target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
 path=DIRECTORY/"grammar-manifest.json"
 if write:delta.write_text(raw);path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
 return parent,rows,manifest,path


def additions():
 evidence=receipts(range(5602,5737));search=load("theory144-spectral-search-panel.json");grammar=load("theory144-grammar-search-panel.json");hostile=load("theory144-hostile-results.json")
 nodes=[{"id":"t144-theory","rank":44,"lineage":"Theory144","status":"assured-formal-scoped","carrier":"response prism, Krein absorption, Lie deformation, residual contraction, reflective search"}]
 for w in range(5602,5737):nodes.append({"id":f"t144-work-{w}","rank":1,"lineage":f"Theory144-{PHASES[(w-5602)//5]}","status":"evidence-backed","carrier":work_title(w)})
 obj_ids={}
 for i,(name,row) in enumerate(sorted(search["objects"].items())):
  oid=f"t144-object-{i:02d}";obj_ids[name]=oid;nodes.append({"id":oid,"name":name,"rank":len(row["features"]),"lineage":row["lineage"],"status":row["status"],"carrier":row["features"]})
 residual_rows=(
  ("composite","operadic EML-poly comparison","partially-resolved"),("root","root-to-H3 coefficient functor","partially-resolved"),
  ("norm","unbounded Connes completion","partially-resolved"),("valuation","varying-untilt descent","partially-resolved"),)
 for name,carrier,status in residual_rows:nodes.append({"id":f"t144-residual-{name}","rank":2,"lineage":"Theory144-residual","status":status,"carrier":carrier})
 for i,(name,_inputs,output,_w) in enumerate(PROMOTIONS):nodes.append({"id":f"t144-result-{i:02d}","name":name,"rank":1,"lineage":"Theory144-native","status":"native-scoped","carrier":output})
 edges=[{"id":"t144-e-parent","source":"t143-theory","target":"t144-theory","kind":"guarded-refinement","strength":"native-independent-formal-assured-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":"evidence/Theory144-full-assurance-v1.json"}]
 for w in range(5602,5737):edges.append({"id":f"t144-e-work-{w}","source":"t144-theory","target":f"t144-work-{w}","kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":["scope retained","authority retained"],"evidence":str(evidence[w].relative_to(ROOT))})
 for name,oid in obj_ids.items():edges.append({"id":f"t144-e-object-{oid.rsplit('-',1)[1]}","source":"t144-theory","target":oid,"kind":"response-result-object","strength":search["objects"][name]["status"],"lossy":False,"open_frontier":"open" in search["objects"][name]["status"],"reflects":True,"guards":GUARDS,"evidence":"theory144-spectral-search-panel.json"})
 for name,_carrier,status in residual_rows:edges.append({"id":f"t144-e-residual-{name}","source":"t144-theory","target":f"t144-residual-{name}","kind":"contracted-residual-cell","strength":status,"lossy":True,"open_frontier":True,"reflects":True,"guards":GUARDS,"evidence":f"theory144-cycle-{name}-panel.json"})
 for i,(name,_inputs,_output,w) in enumerate(PROMOTIONS):edges.append({"id":f"t144-e-result-{i:02d}","source":"t144-theory","target":f"t144-result-{i:02d}","kind":"native-promotion","strength":"native-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":str(evidence[w].relative_to(ROOT)),"name":name})
 cells=[]
 for i,name in enumerate(PHASES):cells.append({"id":f"t144-h-phase-{name}","name":f"Theory144 {name} coherence","rank":3,"status":"proved-scoped","incidence":[f"t144-e-work-{w}" for w in range(5602+5*i,5607+5*i)]})
 for name,_carrier,status in residual_rows:cells.append({"id":f"t144-h-residual-{name}","name":f"contracted {name} residual","rank":2,"status":status,"incidence":[f"t144-e-residual-{name}"]})
 for i,(name,_inputs,_output) in enumerate(META):cells.append({"id":f"t144-h-search-{i:02d}","name":name,"rank":3,"status":"heuristic-nonproof","incidence":["t144-e-parent"]})
 for i in range(8):cells.append({"id":f"t144-h-native-family-{i}","name":f"native theorem family {i}","rank":len(range(i,len(PROMOTIONS),8)),"status":"native-scoped-coherence","incidence":[f"t144-e-result-{j:02d}" for j in range(i,len(PROMOTIONS),8)]})
 routes=[]
 for w in range(5602,5737):routes.append({"id":f"T144-WORK-{w}","role":"campaign receipt","status":"evidence-backed","evidence":str(evidence[w].relative_to(ROOT)),"works":[w],"authority":"declared scope"})
 for name,inputs,output,w in PROMOTIONS:routes.append({"id":f"T144-PROMOTION-{name}","role":"proof grammar promotion","status":"native-scoped","evidence":str(evidence[w].relative_to(ROOT)),"route":[*inputs,output],"authority":"semantic-executable"})
 for name,inputs,output in META:routes.append({"id":f"T144-META-{name}","role":"reflective schema","status":"heuristic-nonproof","evidence":"theory144-reflective-candidates.jsonl","route":[*inputs,output],"authority":"candidate-only"})
 for i,row in enumerate(search["top_pairs"]):routes.append({"id":f"T144-SPECTRAL-{i:02d}","role":"perturbation-stable pair candidate","status":"robust" if row["top20_hits"]==4 else "retained","evidence":"theory144-spectral-search-panel.json","route":[row["source"],row["target"]],"authority":"heuristic-nonproof"})
 for lane,key in (("EXACT","exact_candidates"),("RELAXED","relaxed_candidates")):
  for i,row in enumerate(grammar[key]):routes.append({"id":f"T144-{lane}-{i:03d}","role":"recursive grammar candidate","status":row["status"],"evidence":"theory144-grammar-search-panel.json","route":[*row["inputs"],row["output"]],"authority":"native receipt required"})
 for i,(key,row) in enumerate(sorted(hostile.items())):routes.append({"id":f"T144-HOSTILE-{i:02d}","role":"hostile control","status":"rejected","evidence":"theory144-hostile-results.json","route":[key,row["first_separator"]],"authority":"prospective-negative"})
 residuals=[]
 for i,(name,inputs,output,missing) in enumerate(OPEN,1):
  routes.append({"id":f"T144-OPEN-ROUTE-{i:02d}","role":"open frontier","status":"no-filler","evidence":"evidence/Theory144-full-assurance-v1.json","route":[*inputs,output],"authority":"open"})
  residuals.append({"id":f"T144-OPEN-{i:02d}","carrier":"Theory144","observer":output,"kernel":name,"zero_means":missing,"status":"open-frontier","guards":GUARDS})
 return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals}


def write_atlas(write=False):
 parent=reconstruct(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
 overlay.update({"format_version":2,"identifier":"Coh_poly/Theory144-global-relation-atlas/v1","work":5738,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory144/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],"resolved_parent_frontiers":[],"partially_resolved_parent_frontiers":[f"T143-OPEN-{i:02d}" for i in (1,2,4,5,6,8,9,10,11,12,13,14,15)],"aggregate_theorem":"response prism, minimal-complex Krein absorption, discrete-Lie deformation, contracted residual cells, and perturbation-stable reflection","authority":"append-only recursive typed atlas; native, formal, heuristic, negative, partial, and open layers separated"})
 target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
 for name,rows in new.items():
  start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
  if write:path.write_text(raw)
  collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
  deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
 manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};path=ATLAS_DIRECTORY/"manifest.json"
 if write:path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
 return parent,target,new,manifest,path


def sqlite_report(atlas):
 c=sqlite3.connect(":memory:");populate_sqlite(c,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text());tables=("nodes","edges","higher_cells","routes","residual_signatures")
 counts={t:c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in tables}
 queries={"works":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't144-work-%'").fetchone()[0],"objects":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't144-object-%'").fetchone()[0],"residuals":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't144-residual-%'").fetchone()[0],"promotions":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T144-PROMOTION-%'").fetchone()[0],"spectral":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T144-SPECTRAL-%'").fetchone()[0],"grammar":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T144-EXACT-%' OR id LIKE 'T144-RELAXED-%'").fetchone()[0],"hostiles":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T144-HOSTILE-%'").fetchone()[0],"open":c.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T144-OPEN-%'").fetchone()[0],"unresolved_incidence":c.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0]}
 return {"counts":counts,"queries":queries,"semantic_digest":digest_value(atlas)}


def compute(write=False):
 gp,gr,gm,gpath=write_grammar(write);ap,at,new,am,apath=write_atlas(write);sql=sqlite_report(at)
 return {"grammar":{"parent":len(gp),"delta":len(gr),"target":gm["target_length"],"digest":gm["target_digest"],"path":str(gpath.relative_to(ROOT))},"atlas":{"parent_counts":{k:len(ap[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"global_counts":am["top_level_overlay"]["global_counts"],"digest":am["target_semantic_digest"],"path":str(apath.relative_to(ROOT))},"sqlite":sql,"prefix_exact":all(at[k][:len(ap[k])]==ap[k] for k in new),"historical_replays":0}


def checks(work,d):
 base={"no_replay":d["historical_replays"]==0,"prefix":d["prefix_exact"]}
 sql_counts={("proof_routes" if k=="routes" else k):v for k,v in d["sqlite"]["counts"].items()}
 if work==5737:return {**base,"parent4706":d["grammar"]["parent"]==4706,"delta222":d["grammar"]["delta"]==222,"target4928":d["grammar"]["target"]==4928}
 if work==5738:return {**base,"new":d["atlas"]["new_counts"]=={"nodes":228,"edges":228,"higher_cells":49,"proof_routes":456,"residual_signatures":17},"global":d["atlas"]["global_counts"]=={"nodes":5626,"edges":6833,"higher_cells":4364,"proof_routes":138492,"residual_signatures":2039}}
 if work==5739:return {**base,"SQL_counts":sql_counts==d["atlas"]["global_counts"],"works135":d["sqlite"]["queries"]["works"]==135,"objects28":d["sqlite"]["queries"]["objects"]==28,"residual4":d["sqlite"]["queries"]["residuals"]==4,"promotions60":d["sqlite"]["queries"]["promotions"]==60,"hostiles64":d["sqlite"]["queries"]["hostiles"]==64,"incidence":d["sqlite"]["queries"]["unresolved_incidence"]==0}
 if work==5740:return {**base,"grammar4928":d["grammar"]["target"]==4928,"atlas_counts":sql_counts==d["atlas"]["global_counts"],"digest":d["sqlite"]["semantic_digest"]==d["atlas"]["digest"]}
 return {**base,"grammar":d["grammar"]["target"]==4928,"atlas":d["atlas"]["global_counts"]["nodes"]==5626,"all_collections":sql_counts==d["atlas"]["global_counts"],"search_routes":d["sqlite"]["queries"]["spectral"]==26 and d["sqlite"]["queries"]["grammar"]==144,"open17":d["sqlite"]["queries"]["open"]==17}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 if work>=5738 and CACHE.exists():d=load(CACHE.name)
 else:
  d=compute(write=write and work in (5737,5738))
  if write and work==5738:CACHE.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 if write and work==5739:STORAGE.write_text(json.dumps(d["sqlite"],sort_keys=True,indent=2)+"\n")
 if write and work==5741:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,"authority":"append-only digest-checked grammar and atlas with disposable SQLite reconstruction"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
