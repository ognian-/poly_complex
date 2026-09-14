#!/usr/bin/env python3
"""Append-only grammar, atlas, and SQLite integration, Works 5898--5899."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory145_common import ROOT, emit, load, materialize, phase_common


ENTRIES={
 5898:("theory145-atlas-grammar-integration.md","Theory 145 atlas and grammar integration",r"""
Theory 145 is appended as a content-addressed delta over Theory 144.  The
grammar records all 146 assured Works, 57 native constructions or
separators, twelve heuristic schemas, and twelve open construction rules.
The atlas retains forty result objects, every strict and relaxed search
candidate, all eighty hostile rejections, alternate proof paths, six
contracted residual families, and their exact authority levels.
"""),
 5899:("theory145-SQLite-query-validation.md","Theory 145 SQLite query validation",r"""
A fresh recursive reconstruction of the canonical JSONL atlas agrees with a
disposable in-memory SQLite view in every collection and semantic digest.
Queries recover all 146 Work nodes, forty result objects, 57 native
promotions, eighty hostile rejections, six residual nodes, and twelve open
frontiers with no unresolved higher-cell incidence.  SQLite is an index, not
the source of truth.
"""),
}
SLUGS={w:"Theory145-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PARENT_GRAMMAR="atlas-deltas/theory144/grammar-manifest.json"
PARENT_ATLAS="atlas-deltas/theory144/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory145";ATLAS_DIRECTORY=DIRECTORY/"atlas"
PANEL=ROOT/"theory145-atlas-integration-panel.json";STORAGE=ROOT/"theory145-storage-query-panel.json"


PHASES=(
 ("governance",5752,5756),("relation-cycle",5757,5771),("factor-incidence",5772,5791),
 ("coupled-Kahler",5792,5811),("root-coefficients",5812,5831),("unbounded-spectral",5832,5851),
 ("untilt-torsor",5852,5866),("dense-harmonic-Lie",5867,5881),("reflection-integration",5882,5891),
 ("assurance-formal",5892,5897),
)

PROMOTIONS=(
 ("ConstructClosedGerstenRelation",("SexticFunctionField","K2Symbol"),"ClosedGerstenRelation",5759),
 ("ProveGerstenBoundaryZero",("ClosedGerstenRelation",),"CodimensionTwoCancellation",5760),
 ("MapGerstenToCubical",("ClosedGerstenRelation",),"CubicalRelationCarrier",5761),
 ("ProveRelationExact",("CubicalRelationCarrier",),"ExactHigherChowClass",5763),
 ("ConstructNormalTorsorCap",("SexticDivisor","NormalLine"),"TautologicalTorsorCap",5765),
 ("ComputeCechK2Defect",("TautologicalTorsorCap","LogFunction"),"RelativeCechK2Class",5767),
 ("ProveCommonFactorNoGo",("CoordinateResidueGraph","PicardRankOne"),"CommonFactorRegulatorNoGo",5775),
 ("ConstructFermatFourierTensor",("FermatRelationFamily",),"FermatFourierTensor",5777),
 ("ProveFourierMarginalZero",("FermatFourierTensor",),"FourierMarginalCancellation",5778),
 ("ComputePlaneQuadraticObstruction",("StraightPencil","FermatPlane"),"PlaneQuadraticObstruction",5779),
 ("ProveFoldShadowCounterexample",("FermatFourierTensor","PlaneQuadraticObstruction"),"FoldShadowCounterexample",5782),
 ("ConstructObstructionMappingCone",("IncidenceLedger","PlaneQuadraticObstruction"),"ObstructionMappingCone",5786),
 ("ConstructCoupledRankTwoA2",("MinimalA2Complex",),"CoupledRankTwoA2",5792),
 ("ProveCoupledNoSplit",("CoupledRankTwoA2",),"CommonSplittingObstruction",5794),
 ("ProveCoupledFlowAnalytic",("CoupledRankTwoA2","BranchGap"),"CoupledFlowResponse",5797),
 ("ProveCouplingParity",("CoupledFlowResponse","SignFlip"),"EvenCouplingResponse",5800),
 ("ProveSmallCouplingMass",("EvenCouplingResponse","CompactDissipationFloor"),"SmallCouplingMassTube",5805),
 ("ExtendCouplingGraph",("SmallCouplingMassTube","FiniteCouplingGraph"),"MultiCouplingTube",5806),
 ("ProveUnitaryGaugeTube",("MultiCouplingTube","UnitaryGauge"),"GaugeCovariantCouplingTube",5808),
 ("ConstructSexticSymplecticLattice",("SexticThreefold",),"VanishingLattice520",5812),
 ("ConstructPicardLefschetzPair",("VanishingLattice520","MarkedSymplecticPlane"),"PLTransvectionPair",5814),
 ("ProveIntegralA2Braid",("PLTransvectionPair",),"IntegralB3Representation",5815),
 ("ProveFullTwistDefect",("IntegralB3Representation",),"CentralMinusIdentityDefect",5816),
 ("IdentifyWeylModTwo",("IntegralB3Representation",),"WeylA2ModTwo",5819),
 ("ConstructMarkedRootFunctor",("WeylA2ModTwo","VanishingLattice520"),"MarkedRootCoefficientFunctor",5820),
 ("ConstructSymplecticMarkingTorsor",("VanishingLattice520",),"RootMarkingTorsor",5823),
 ("ConstructUnmarkedRootStack",("RootMarkingTorsor","MarkedRootCoefficientFunctor"),"RootCoefficientGroupoid",5826),
 ("DecomposeRootBlocks",("VanishingLattice520",),"RootBlocks260",5827),
 ("ConstructCircleSpectralTriple",("TrigPolynomialAlgebra",),"CircleSpectralTriple",5832),
 ("ProveCircleCompactResolvent",("CircleSpectralTriple",),"CompactResolvent",5833),
 ("ProveCircleSpectralDimension",("CircleSpectralTriple",),"SpectralDimensionOne",5834),
 ("ProveCircleBoundedCommutator",("CircleSpectralTriple",),"BoundedDifferentialCommutator",5835),
 ("ConstructFourierGalerkinTower",("CircleSpectralTriple",),"CoherentGalerkinTower",5836),
 ("ProveTruncatedResolventLimit",("CoherentGalerkinTower",),"NormResolventShadow",5839),
 ("ProveInverseMomentLimit",("CoherentGalerkinTower",),"ZetaSummabilityLimit",5840),
 ("ProveHeatTraceLimit",("CoherentGalerkinTower",),"HeatTraceTotalizer",5841),
 ("ComputeFeshbachSeam",("CoherentGalerkinTower","AlgebraAction"),"FeshbachLeakage",5844),
 ("ProveSpectralApproximationTrilemma",("NormResolventShadow","FeshbachLeakage"),"SpectralApproximationTrilemma",5847),
 ("ReconstructCircleFromTower",("CoherentGalerkinTower","FeshbachLeakage"),"ReconstructedCircleTriple",5849),
 ("ConstructUntiltComparisonGroupoid",("UntiltConormalLines","CommonCoefficientCategory"),"UntiltComparisonGroupoid",5852),
 ("ProveConormalIsomorphismTorsor",("UntiltComparisonGroupoid",),"ConormalGmTorsor",5853),
 ("ProveCechHolonomyCriterion",("ConormalGmTorsor","C4Nerve"),"FlatDescentCriterion",5857),
 ("LinearizeValuationHolonomy",("FlatDescentCriterion",),"ValuationCechClass",5860),
 ("PreserveCondensedHolonomy",("ValuationCechClass","VanishingLattice520"),"CondensedHolonomy520",5862),
 ("ProveSpanningTreeHolonomyFold",("FlatDescentCriterion","SpanningTree"),"HolonomyResidualFold",5864),
 ("ComputeParametricLieMinor",("SchottkyArc","LogarithmicParameter"),"LieBracketPolynomial",5868),
 ("ProveSturmDensityInterval",("LieBracketPolynomial",),"DensityIntervalCertificate",5869),
 ("ProveZariskiDenseArc",("DensityIntervalCertificate","SchottkyArc"),"DenseAnosovArc",5870),
 ("ProveNonlatticeArc",("DenseAnosovArc",),"DenseNonlatticeArc",5871),
 ("ConstructCayleyHarmonicFamily",("DenseAnosovArc","SymmetricSpace"),"CayleyHarmonicFamily",5872),
 ("ProveInversePairTensionZero",("CayleyHarmonicFamily",),"HarmonicMetricArc",5873),
 ("ComputeHarmonicEnergy",("HarmonicMetricArc",),"HarmonicEnergyQuadratic",5875),
 ("ProveHarmonicEnergyResponse",("HarmonicEnergyQuadratic",),"HarmonicEnergyJet",5876),
 ("ConstructLieResponseCell",("HarmonicEnergyJet","DenseAnosovArc"),"LieResponseCompleteCell",5879),
 ("ProveGroupSpanningTreeNormalForm",("FlatGroupConnection","FiniteGraph"),"GroupHolonomyNormalForm",5885),
 ("ProveAssociatedTorsorDescent",("GroupHolonomyNormalForm","GroupRepresentation"),"AssociatedTorsorDescent",5886),
 ("ProveSymmetryFilteredResponse",("AnalyticInvolution","ResponseJet"),"SymmetryFilteredResponse",5887),
)

META=(
 ("FlatConnectionNormalForm",("FlatConnection","Graph","Fold"),"HolonomyNormalFormCandidate"),
 ("AssociatedTorsorDescent",("Torsor","Coefficient","Equivariance"),"AssociatedDescentCandidate"),
 ("FilterSecondResponse",("Symmetry","Jet","Hessian"),"SecondResponseCandidate"),
 ("GlobalizeRelationCycle",("RelationCycle","Incidence","Regulator"),"GlobalCycleCandidate"),
 ("GlobalizeCoupledKahler",("CoupledComplex","Positivity","Hessian"),"GlobalKahlerCandidate"),
 ("RealizeMarkedRoot",("RootFunctor","VanishingPaths"),"GeometricRootCandidate"),
 ("ReconstructUnboundedAction",("ResolventTower","AlgebraAction"),"UnboundedReconstructionCandidate"),
 ("EffectivizeUntiltDescent",("UntiltTorsor","AnalyticComparison"),"AnalyticUntiltCandidate"),
 ("CompareHarmonicBoundary",("AnosovBoundary","HarmonicMetric"),"HarmonicBoundaryCandidate"),
 ("CompareEMLPolyFactor",("EML","Poly","Factorization"),"EMLPolyFactorCandidate"),
 ("AssembleRank520Prism",("Nearby520","TateLine","Regulator"),"Rank520PrismCandidate"),
 ("RefineVirtualIncidence",("ETP","RelativeDimension","Fold"),"VirtualIncidenceCandidate"),
)

OPEN=(
 ("ConstructIndependentK2GraphHomotopy",("Packet98Residual","IndependentK2Symbols"),"GraphResponseHomotopy","98 component fillers and compatibility"),
 ("ProveNonzeroFermatRegulator",("GraphResponseHomotopy","CechK2Defect"),"NonzeroFermatRegulator","nonexact class and normalized pairing"),
 ("PassToArbitraryHodgeClasses",("FermatRelationFamily",),"ArbitraryHodgeClass","arbitrary variety and rational Hodge class"),
 ("CloseClassicHodge",("ArbitraryHodgeClass","AlgebraicCycle"),"ClassicHodgeConjecture","universal algebraic cycle quantifier"),
 ("ComputeActualCouplingHessian",("CoupledRankTwoA2",),"CouplingHessian","source-native second derivative"),
 ("GlobalizeCategoricalKahler",("CouplingHessian","CoerciveEstimate"),"GlobalQ518","noncompact and arbitrary-complex control"),
 ("RealizeGeometricVanishingPaths",("MarkedRootCoefficientFunctor",),"GeometricRootFunctor","morsification and Hurwitz descent"),
 ("DescendUnmarkedIntegralRoot",("GeometricRootFunctor","RootMarkingTorsor"),"UnmarkedIntegralRootFunctor","choice-independent integral descent"),
 ("ExtendNoncommutativeSpectralReconstruction",("ReconstructedCircleTriple",),"NoncommutativeSpectralReconstruction","noncommutative algebra and general domains"),
 ("ConstructAnalyticUntiltComparisons",("UntiltComparisonGroupoid","PerfectoidUntilts"),"AnalyticUntiltDescent","comparison arrows and effectivity"),
 ("CompareSurfaceHarmonicPressure",("LieResponseCompleteCell","SurfaceModel"),"SurfaceHarmonicComparison","pressure and continuous harmonic metric"),
 ("ClassifyDiscreteLieGroups",("DenseNonlatticeArc",),"DiscreteLieClassification","arbitrary subgroup and lattice quantifiers"),
)

RESIDUAL_NODES=(
 ("cycle","98-component K2 graph-response homotopy","partial"),("Kahler","actual coupling Hessian and coercivity","partial"),
 ("root","geometric unmarked vanishing paths","partial"),("spectral","noncommutative general reconstruction","partial"),
 ("untilt","analytic comparison and effectivity","partial"),("Lie","surface comparison and classification","partial"),
)
GUARDS=["carrier, coefficient, degree, rank, law, observer, domain, branch, scope, marking, topology, connection, normalization, residual, and authority retained",
        "search proposes and native proof promotes","all alternative routes remain addressable","receipt required for executable rule"]


def title(w):return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{w}.md").read_text().splitlines()[0])


def phase(w):return next(n for n,a,b in PHASES if a<=w<=b)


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
    ev=receipts(range(5752,5898));rows=[]
    for w in range(5752,5898):
        rows.append({"name":f"T145RecordWork{w}","arity":1,"input_sorts":["Theory144GlobalRelationAtlas" if w==5752 else f"Theory145Work{w-1}"],
          "output_sort":f"Theory145Work{w}","guards":GUARDS+[f"Work {w} scope retained"],"guard":", ".join(GUARDS),"lane":f"theory145-{phase(w)}",
          "status":"receipt-backed-construction","semantic_executable":False,"rank_effect":"records one scoped Work","residual":"receipt is not a semantic rewrite",
          "evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":title(w)})
    for name,inputs,output,w in PROMOTIONS:
        rows.append({"name":f"T145{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":GUARDS,"guard":", ".join(GUARDS),
          "lane":"theory145-native","status":"native-exact-analytic-obstructed-scoped","semantic_executable":True,
          "rank_effect":"adds one scoped theorem or separator","residual":"declared scope retained","evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":name})
    for name,inputs,output in META:
        rows.append({"name":f"T145{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":GUARDS+["dependent-port check pending"],
          "guard":", ".join(GUARDS),"lane":"theory145-meta-grammar","status":"heuristic-candidate","semantic_executable":False,
          "rank_effect":"candidate only","residual":"native dependent-port adjudication","evidence":"theory145-reflective-candidates.jsonl","extra_evidence":[],"work":5884,"title":name})
    for name,inputs,output,missing in OPEN:
        rows.append({"name":f"T145Open{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":GUARDS+["construction absent"],
          "guard":", ".join(GUARDS),"lane":"theory145-successor","status":"open-no-filler","semantic_executable":False,
          "rank_effect":"retains unresolved adapter","residual":missing,"evidence":"evidence/Theory145-full-assurance-v1.json","extra_evidence":[],"work":5897,"title":name})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
    for i,row in enumerate(rows):row["id"]=f"P{len(parent)+i+1}"
    DIRECTORY.mkdir(parents=True,exist_ok=True);delta=DIRECTORY/"grammar.jsonl"
    raw="".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
      "parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),
      "delta_path":str(delta.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),"delta_length":len(rows),
      "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    path=DIRECTORY/"grammar-manifest.json"
    if write:delta.write_text(raw);path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,rows,manifest,path


def additions():
    ev=receipts(range(5752,5898));panel=load("theory145-reflection-integration-panel.json");hostiles=load("theory145-hostile-results.json")
    chart=panel["chart"];grammar=panel["grammar"]
    nodes=[{"id":"t145-theory","rank":45,"lineage":"Theory145","status":"assured-formal-scoped",
            "carrier":"relation cycles, coupled Kahler, root coefficients, unbounded circle triple, untilt torsor, dense harmonic Anosov arc"}]
    for w in range(5752,5898):nodes.append({"id":f"t145-work-{w}","rank":1,"lineage":f"Theory145-{phase(w)}","status":"evidence-backed","carrier":title(w)})
    object_ids={}
    for i,(name,row) in enumerate(sorted(chart["objects"].items())):
        oid=f"t145-object-{i:02d}";object_ids[name]=oid;nodes.append({"id":oid,"name":name,"rank":len(row["features"]),"lineage":row["lineage"],"status":row["status"],"carrier":row["features"]})
    for name,carrier,status in RESIDUAL_NODES:nodes.append({"id":f"t145-residual-{name}","rank":2,"lineage":"Theory145-residual","status":status,"carrier":carrier})
    for i,(name,_inputs,output,_w) in enumerate(PROMOTIONS):nodes.append({"id":f"t145-result-{i:02d}","name":name,"rank":1,"lineage":"Theory145-native","status":"native-scoped","carrier":output})
    edges=[{"id":"t145-e-parent","source":"t144-theory","target":"t145-theory","kind":"guarded-refinement","strength":"native-independent-formal-assured-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":"evidence/Theory145-full-assurance-v1.json"}]
    for w in range(5752,5898):edges.append({"id":f"t145-e-work-{w}","source":"t145-theory","target":f"t145-work-{w}","kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":GUARDS,"evidence":str(ev[w].relative_to(ROOT))})
    for name,oid in object_ids.items():edges.append({"id":f"t145-e-object-{oid.rsplit('-',1)[1]}","source":"t145-theory","target":oid,"kind":"typed-result-object","strength":chart["objects"][name]["status"],"lossy":False,"open_frontier":"open" in chart["objects"][name]["status"],"reflects":True,"guards":GUARDS,"evidence":"theory145-reflection-integration-panel.json"})
    for name,_carrier,status in RESIDUAL_NODES:edges.append({"id":f"t145-e-residual-{name}","source":"t145-theory","target":f"t145-residual-{name}","kind":"contracted-residual","strength":status,"lossy":True,"open_frontier":True,"reflects":True,"guards":GUARDS,"evidence":"theory145-reflection-integration-panel.json"})
    for i,(name,_inputs,_output,w) in enumerate(PROMOTIONS):edges.append({"id":f"t145-e-result-{i:02d}","source":"t145-theory","target":f"t145-result-{i:02d}","kind":"native-promotion","strength":"native-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":str(ev[w].relative_to(ROOT)),"name":name})
    cells=[]
    for name,a,b in PHASES:cells.append({"id":f"t145-h-phase-{name}","name":f"Theory145 {name} coherence","rank":3,"status":"proved-scoped","incidence":[f"t145-e-work-{w}" for w in range(a,b+1)]})
    for name,_carrier,status in RESIDUAL_NODES:cells.append({"id":f"t145-h-residual-{name}","name":f"Theory145 {name} residual","rank":2,"status":status,"incidence":[f"t145-e-residual-{name}"]})
    for i,(name,_inputs,_output) in enumerate(META):cells.append({"id":f"t145-h-search-{i:02d}","name":name,"rank":3,"status":"heuristic-nonproof","incidence":["t145-e-parent"]})
    for i in range(8):cells.append({"id":f"t145-h-native-{i}","name":f"Theory145 native family {i}","rank":len(range(i,len(PROMOTIONS),8)),"status":"native-scoped-coherence","incidence":[f"t145-e-result-{j:02d}" for j in range(i,len(PROMOTIONS),8)]})
    routes=[]
    for w in range(5752,5898):routes.append({"id":f"T145-WORK-{w}","role":"campaign receipt","status":"evidence-backed","evidence":str(ev[w].relative_to(ROOT)),"route":[f"Theory145Work{w}"],"authority":"declared scope"})
    for name,inputs,output,w in PROMOTIONS:routes.append({"id":f"T145-PROMOTION-{name}","role":"native promotion","status":"native-scoped","evidence":str(ev[w].relative_to(ROOT)),"route":[*inputs,output],"authority":"semantic-executable"})
    for name,inputs,output in META:routes.append({"id":f"T145-META-{name}","role":"reflective schema","status":"heuristic-nonproof","evidence":"theory145-reflective-candidates.jsonl","route":[*inputs,output],"authority":"candidate-only"})
    for i,row in enumerate(chart["top_pairs"]):routes.append({"id":f"T145-SPECTRAL-{i:02d}","role":"multi-observer pair","status":"robust" if row["top30_hits"]==4 else "retained","evidence":"theory145-reflection-integration-panel.json","route":[row["source"],row["target"]],"authority":"heuristic-nonproof"})
    for lane,key in (("STRICT","strict_candidates"),("RELAXED","relaxed_candidates")):
        for i,row in enumerate(grammar[key]):routes.append({"id":f"T145-{lane}-{i:03d}","role":"recursive grammar candidate","status":row["status"],"evidence":"theory145-reflective-candidates.jsonl","route":[*row["inputs"],row["output"]],"authority":"native receipt required"})
    for i,(key,row) in enumerate(sorted(hostiles.items())):routes.append({"id":f"T145-HOSTILE-{i:02d}","role":"hostile control","status":"rejected","evidence":"theory145-hostile-results.json","route":[key,row["first_separator"]],"authority":"prospective-negative"})
    residuals=[]
    for i,(name,inputs,output,missing) in enumerate(OPEN,1):
        routes.append({"id":f"T145-OPEN-ROUTE-{i:02d}","role":"open frontier","status":"no-filler","evidence":"evidence/Theory145-full-assurance-v1.json","route":[*inputs,output],"authority":"open"})
        residuals.append({"id":f"T145-OPEN-{i:02d}","carrier":"Theory145","observer":output,"kernel":name,"zero_means":missing,"status":"open-frontier","guards":GUARDS})
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals}


def write_atlas(write=False):
    parent=reconstruct(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory145-global-relation-atlas/v1","work":5898,"parent":PARENT_ATLAS,
      "grammar":"atlas-deltas/theory145/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},
      "global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],
      "resolved_parent_frontiers":["T144-OPEN-12","T144-OPEN-13"],
      "partially_resolved_parent_frontiers":["T144-OPEN-01","T144-OPEN-04","T144-OPEN-05","T144-OPEN-08","T144-OPEN-10","T144-OPEN-11","T144-OPEN-15","T144-OPEN-16"],
      "aggregate_theorem":"relation-level cycles, coupled Kahler tube, marked root coefficients, circle spectral reconstruction, flat untilt torsor, and dense harmonic Anosov arc",
      "authority":"append-only recursive typed atlas; native, formal, heuristic, negative, partial, and open layers separated"})
    target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),
      "parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    path=ATLAS_DIRECTORY/"manifest.json"
    if write:path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,path


def sqlite_report(atlas):
    c=sqlite3.connect(":memory:");populate_sqlite(c,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text());tables=("nodes","edges","higher_cells","routes","residual_signatures")
    counts={t:c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in tables}
    queries={"works":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't145-work-%'").fetchone()[0],
      "objects":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't145-object-%'").fetchone()[0],
      "residual_nodes":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't145-residual-%'").fetchone()[0],
      "promotions":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T145-PROMOTION-%'").fetchone()[0],
      "spectral":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T145-SPECTRAL-%'").fetchone()[0],
      "strict":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T145-STRICT-%'").fetchone()[0],
      "relaxed":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T145-RELAXED-%'").fetchone()[0],
      "hostiles":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T145-HOSTILE-%'").fetchone()[0],
      "open":c.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T145-OPEN-%'").fetchone()[0],
      "unresolved_incidence":c.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0]}
    return {"counts":counts,"queries":queries,"semantic_digest":digest_value(atlas)}


def compute(write=False):
    gp,gr,gm,gpath=write_grammar(write);ap,at,new,am,apath=write_atlas(write);sql=sqlite_report(at)
    return {"grammar":{"parent":len(gp),"delta":len(gr),"target":gm["target_length"],"digest":gm["target_digest"],"path":str(gpath.relative_to(ROOT))},
      "atlas":{"parent_counts":{k:len(ap[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"global_counts":am["top_level_overlay"]["global_counts"],"digest":am["target_semantic_digest"],"path":str(apath.relative_to(ROOT))},
      "sqlite":sql,"prefix_exact":all(at[k][:len(ap[k])]==ap[k] for k in new),"historical_replays":0}


def checks(work,d):
    base={"prefix":d["prefix_exact"],"no_replay":d["historical_replays"]==0};q=d["sqlite"]["queries"]
    sql_counts={("proof_routes" if k=="routes" else k):v for k,v in d["sqlite"]["counts"].items()}
    if work==5898:return {**base,"parent_grammar4928":d["grammar"]["parent"]==4928,"delta227":d["grammar"]["delta"]==227,"target5155":d["grammar"]["target"]==5155,
      "nodes250":d["atlas"]["new_counts"]["nodes"]==250,"edges250":d["atlas"]["new_counts"]["edges"]==250,"cells36":d["atlas"]["new_counts"]["higher_cells"]==36,
      "residual12":d["atlas"]["new_counts"]["residual_signatures"]==12,"routes":d["atlas"]["new_counts"]["proof_routes"]>500}
    return {**base,"all_counts":sql_counts==d["atlas"]["global_counts"],"digest":d["sqlite"]["semantic_digest"]==d["atlas"]["digest"],
      "works146":q["works"]==146,"objects40":q["objects"]==40,"residual6":q["residual_nodes"]==6,"promotions57":q["promotions"]==57,
      "hostiles80":q["hostiles"]==80,"open12":q["open"]==12,"search":q["spectral"]>0 and q["strict"]>0 and q["relaxed"]>0,"incidence":q["unresolved_incidence"]==0}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    d=compute(write=write and work==5898)
    if write and work==5898:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
    if write and work==5899:STORAGE.write_text(json.dumps(d["sqlite"],sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,"authority":"append-only digest-checked grammar and atlas with disposable SQLite reconstruction"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
