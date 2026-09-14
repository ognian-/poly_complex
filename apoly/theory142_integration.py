#!/usr/bin/env python3
"""Grammar, atlas, SQLite, typed-map, and roadmap integration, Works 5437--5441."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory142_common import ROOT, emit, flat, load, phase_common, scaffold
from theory142_relation import chart


ENTRIES={
5437:("theory142-proof-grammar-integration.md","Proof-grammar integration",r"""
Theory 142 appends 193 productions to the proof grammar: 135 scoped Work
records, 32 native theorem rules, eleven guarded reflective schemas, and
fifteen open construction rules.  The three reflected local-system theorems
enter only as native-exact productions.  Parent productions are byte- and
order-preserved, and every open rule names its residual rather than producing
an executable conclusion.
"""),
5438:("theory142-global-atlas-integration.md","Global-atlas integration",r"""
An append-only Theory-142 delta adds the campaign root, 135 Work objects, the
42-object enriched relation chart, its 72 edges and 26 coherence cells,
twenty-seven phase cells, five lazy macrofold overlays, 297 proof routes, and
fifteen residual signatures.  Every incidence points to an existing parent
or new edge, and reconstruction leaves all Theory-141 collections immutable.
"""),
5439:("theory142-SQLite-query-integration.md","SQLite query integration",r"""
The canonical JSONL atlas reconstructs into a disposable in-memory SQLite
view with identical semantic digest and collection counts.  Queries recover
all Theory-142 Works, reflective candidates, hostile controls, native
promotions, macrofolds, and open residuals.  No persistent database becomes
the source of truth; SQLite remains a replaceable query adapter.
"""),
5440:("theory142-typed-map-roadmap-integration.md","Typed-map and roadmap integration",r"""
The cumulative typed-complex map and global roadmap now record the
divided-difference mass theorem, all-norm minimum boundary, associated-bundle
refold, Fermat reverse section, actual nearby carrier, EML branch cohomology,
signed spectra, residual-valued macrofolds, and reflective local-system
theorems.  Their fixed-instance, degree-zero, coefficient, and global
quantifier stops remain explicit.
"""),
5441:("theory142-relation-complex-integration-theorem.md","Relation-complex integration theorem",r"""
The Theory-142 grammar, atlas, disposable relational view, typed map, and
roadmap reconstruct consistently.  Native mathematics, heuristic candidates,
hostile negatives, relative folds, and open ports occupy distinct authority
layers while remaining mutually searchable.  This is a substantive growth
of the global relation complex, not a claim that all residuals share one
ontology or that any benchmark is globally solved.
"""),
}
SLUGS={w:"Theory142-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PARENT_GRAMMAR="atlas-deltas/theory141/grammar-manifest.json";PARENT_ATLAS="atlas-deltas/theory141/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory142";ATLAS_DIRECTORY=DIRECTORY/"atlas"
STORAGE=ROOT/"theory142-storage-query-panel.json";PANEL=ROOT/"theory142-integration-panel.json"

PHASES=("governance","mass-kernel","mass-global","nonarch-Core","nonarch-minimum","nonarch-path","nonarch-growth",
 "Lie-refold","Lie-density","Lie-boundary","root-mass","Fermat-jet","regulator","nearby","tame-Chow","reverse-Hodge","Hodge-status",
 "EML-cover","EML-cohomology","condensed-branch","relation-cycle","typed-spectrum","lazy-macrofold","meta-reflection","native-reflection","assurance","integration-prep")

PROMOTIONS=(
 ("DeriveCosineDividedDifference",("PhaseSpectrum",),"PositiveMassKernel",5309),
 ("ProveA3BoundedMiddle",("PositiveMassKernel","A3Quiver"),"A3MassDecay",5311),
 ("FactorPhaseDirichletEnergy",("FiniteHermitianQuiver",),"WeightedPhaseEnergy",5312),
 ("ProveUnequalChargeMassDecay",("WeightedPhaseEnergy",),"DegreeZeroMassDecay",5313),
 ("CloseDegreeZeroQ518",("FiniteDegreeZeroHermitianQuiver",),"MassMonotonicity",5316),
 ("CompleteD2NormCarrier",("DiagonalNormBuilding",),"AllNormCAT0Carrier",5326),
 ("ExtendPotentialConvexly",("DenseDiagonalPotential","AllNormCAT0Carrier"),"ExtendedConvexPotential",5327),
 ("TransferAllNormCoercivity",("ExtendedConvexPotential",),"BoundedAllNormSublevels",5328),
 ("AttainAllNormMinimum",("BoundedAllNormSublevels",),"AllNormMinimizer",5329),
 ("ConstructPathSupremumNorm",("ProductBoundedPathSemigroup",),"CommonNonexpansiveNorm",5334),
 ("CharacterizeCommonNonexpansiveness",("FiniteQuiverRepresentation",),"PathBoundednessEquivalence",5335),
 ("ReduceStrongComponentsToWords",("PathBoundednessEquivalence",),"CycleWordCriterion",5338),
 ("ConstructAssociatedNormBundle",("HolonomyRepresentation",),"NormBundle",5342),
 ("IdentifyEquivariantSections",("NormBundle",),"EquivariantNormMap",5343),
 ("RefoldWithHolonomy",("EquivariantNormMap","RelativeFold"),"HolonomyCompatibleRefold",5346),
 ("CertifySL3LieClosure",("ExplicitSchottkyPair",),"SL3LieClosure",5348),
 ("ProveNonprincipalZariskiDensity",("SL3LieClosure",),"ZariskiDenseSchottky",5349),
 ("ConstructSchottkyBoundaryMap",("ZariskiDenseSchottky",),"TransverseBoundaryMaps",5353),
 ("IdentifyMassRootCarrier",("PositiveMassKernel","RootDecomposition"),"WeightedRootEnergy",5358),
 ("ExtendFermatIncidenceOrder7",("OrderSixIncidenceJet",),"OrderSevenIncidenceJet",5364),
 ("BuildActualUnipotentNearby",("SemistableEllipticFamily",),"NonzeroNearbyN",5376),
 ("ComputeNodeTameBoundary",("NodeK2Symbol",),"ClosedTameBoundary",5379),
 ("ConstructFermatReverseSection",("FermatRationalHodgeClass",),"RationalPlaneCycle",5386),
 ("ProjectFermatRelations",("RationalPlaneCycle",),"FermatRelationKernel",5388),
 ("FoldEMLBranchesRelatively",("EMLSharedDAG","BranchSheets"),"BranchRelativeFold",5396),
 ("DetectBranchH1",("EMLIncidenceGraph",),"IntegralBranchObstruction",5398),
 ("FillLocalRelationCycles",("TypedRelationChart",),"EnrichedHigherCells",5411),
 ("DetectSignedHolonomy",("SignedLocalSystem",),"MagneticZeroModeCriterion",5414),
 ("ComposeNestedMacrofolds",("ResidualMacrofold","ResidualMacrofold"),"ResidualMacrofold",5418),
 ("SolveAffineFoldSections",("AffineLocalSystem",),"TwistedH1Obstruction",5427),
 ("RetainCyclicContractionResidual",("GraphFold",),"InternalH1Residual",5428),
 ("IdentifyTwistedDirichletKernel",("UnitaryGraphLocalSystem",),"HolonomyInvariantKernel",5429),
)

META=(
 ("ComposeResidualRules",("TypedRule","TypedRule"),"CompositeTypedRule"),
 ("SpecializeResidualRule",("TypedRule","Scope"),"ScopedTypedRule"),
 ("DualizeResidualRule",("TypedRule",),"DualTypedRule"),
 ("RelativizeResidualRule",("TypedRule","Subcarrier"),"RelativeTypedRule"),
 ("ChangeResidualCoefficients",("TypedRule","CoefficientMap"),"CoefficientChangedRule"),
 ("AffineLocalSystemFoldCandidate",("BranchCocycle","HolonomyBundle"),"AffineFoldCandidate"),
 ("TwistedDirichletCandidate",("PositiveKernel","Holonomy"),"TwistedEnergyCandidate"),
 ("CycleContractionCandidate",("Fold","IncidenceCycle"),"CycleResidualCandidate"),
 ("FermatRegulatorCandidate",("FermatRelationKernel","RegulatorReceiver"),"KLMCalculationRequest"),
 ("BundleMinimumCandidate",("AllNormMinimizer","NormBundle"),"BundleMinimumRequest"),
 ("TameNearbyBranchCandidate",("ClosedTameBoundary","IntegralBranchObstruction"),"NearbyBranchRequest"),
)

OPEN=(
 ("ExtendQ518Complex",("MassMonotonicity","Superconnection"),"ComplexQ518","complete-positive rectangular factorization"),
 ("ConstructAllNormCore",("AllNormCAT0Carrier",),"AllNormCore","source-compatible boundary Core"),
 ("ProveMinimumHarmonicEquivalence",("AllNormMinimizer",),"Q624","diagonal attainment or boundary Core"),
 ("DecideProductBoundedness",("CycleWordCriterion",),"EffectiveJointCriterion","radius-one product boundedness algorithm"),
 ("EvaluateKLMCoefficient",("OrderSevenIncidenceJet","KLMCalculationRequest"),"NonzeroRegulator","normalized moving graphs and regularized current"),
 ("ContinueFermatTower",("OrderSevenIncidenceJet",),"FormalFermatFamily","order-eight mixed correction"),
 ("BridgeTameNearbyToFermat",("ClosedTameBoundary","FermatRelationKernel"),"FermatNearbyClass","geometric degeneration adapter"),
 ("GeneralizeReverseHodge",("FermatRationalHodgeClass",),"ArbitraryHodgeClass","deformation and arbitrary-variety constructor"),
 ("ComparePerfectoidBranchPeriods",("IntegralBranchObstruction","PerfectoidUntilts"),"AnalyticBranch","untilt period comparison"),
 ("FillRemainingRelationCycles",("EnrichedHigherCells",),"LocallyClosedRelationChart","five independent chart cycles"),
 ("MinimizeBundleSections",("AllNormMinimizer","NormBundle"),"HarmonicNormSection","bundle coercivity and uniqueness"),
 ("CompareNearbyAndBranch",("NonzeroNearbyN","IntegralBranchObstruction"),"NearbyBranchAdapter","coefficient and filtration map"),
 ("GlobalizeCategoricalKahler",("ComplexQ518","Q624"),"CategoricalKahler","source-wide global interfaces"),
 ("CloseClassicHodge",("ArbitraryHodgeClass",),"ClassicHodgeConjecture","universal algebraic-cycle quantifier"),
 ("UniversalizeResidualTransport",("AllResidualSorts",),"UniversalResidualFunctor","cross-coefficient universal law"),
)

GUARDS=["carrier, coefficient, law, rank, observer, domain, branch, scope, and authority retained",
 "fixed-instance results do not acquire universal quantifiers","search and spectra are not proof",
 "relative folds retain residual fibres","native receipt required for executable promotion"]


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
 ev=receipts(range(5302,5437));rows=[]
 for w in range(5302,5437):
  phase=PHASES[(w-5302)//5]
  rows.append({"name":f"T142RecordWork{w}","arity":1,
   "input_sorts":["Theory141GlobalRelationAtlas" if w==5302 else f"Theory142Work{w-1}"],
   "output_sort":f"Theory142Work{w}","guards":GUARDS+[f"Work {w} scope retained"],
   "guard":", ".join(GUARDS+[f"Work {w} scope retained"]),"lane":f"theory142-{phase}",
   "status":"receipt-backed-construction","semantic_executable":False,"rank_effect":"records one scoped Work object",
   "residual":"receipt is not a semantic rewrite","evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":work_title(w)})
 for name,inputs,out,w in PROMOTIONS:
  rows.append({"name":f"T142{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":out,
   "guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory142-native-promotion","status":"native-exact-scoped",
   "semantic_executable":True,"rank_effect":"adds one proved scoped relation","residual":"scope and coefficient guards retained",
   "evidence":str(ev[w].relative_to(ROOT)),"extra_evidence":[],"work":w,"title":name})
 for name,inputs,out in META:
  rows.append({"name":f"T142{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":out,
   "guards":GUARDS+["manual native adjudication pending"],"guard":", ".join(GUARDS+["manual native adjudication pending"]),
   "lane":"theory142-meta-grammar","status":"guarded-heuristic-schema","semantic_executable":False,
   "rank_effect":"produces candidate only","residual":"native checker obligation","evidence":"theory142-reflective-candidates.jsonl",
   "extra_evidence":[],"work":5423,"title":name})
 for name,inputs,out,missing in OPEN:
  rows.append({"name":f"T142Open{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":out,
   "guards":GUARDS+["construction absent"],"guard":", ".join(GUARDS+["construction absent"]),"lane":"theory142-successor-frontier",
   "status":"open-candidate-no-filler","semantic_executable":False,"rank_effect":"retains unresolved adapter",
   "residual":missing,"evidence":"evidence/Theory142-full-assurance-v1.json","extra_evidence":[],"work":5436,"title":name})
 return rows


def write_grammar(write=False):
 parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
 for i,r in enumerate(rows):r["id"]=f"P{len(parent)+i+1}"
 DIRECTORY.mkdir(parents=True,exist_ok=True);delta=DIRECTORY/"grammar.jsonl"
 raw="".join(canonical({"ordinal":len(parent)+i,"payload":r})+"\n" for i,r in enumerate(rows))
 manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
  "parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),
  "parent_target_digest":digest_value(parent),"delta_path":str(delta.relative_to(ROOT)),
  "delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),"delta_length":len(rows),
  "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)};path=DIRECTORY/"grammar-manifest.json"
 if write:delta.write_text(raw);path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
 return parent,rows,manifest,path


def additions():
 ev=receipts(range(5302,5437));nodes0,edges0,_cells0,_old=chart();rp=load("theory142-relation-panel.json")
 nodes=[{"id":"t142-theory","rank":42,"lineage":"Theory142","status":"assured-scoped",
  "carrier":"residual transport, three benchmark braid, branch local systems, and reflective graph geometry"}]
 for name,row in nodes0.items():nodes.append({"id":f"t142-{name}","rank":len(row["features"]),"lineage":row["domain"],
  "status":"typed-frontier-object","carrier":", ".join(row["features"])})
 for w in range(5302,5437):nodes.append({"id":f"t142-work-{w}","rank":1,"lineage":f"Theory142-{PHASES[(w-5302)//5]}",
  "status":"evidence-backed","carrier":work_title(w)})
 edges=[{"id":"t142-e-parent","source":"t141-theory","target":"t142-theory","kind":"guarded-refinement",
  "strength":"native-independent-assured-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,
  "evidence":"evidence/Theory142-full-assurance-v1.json"}]
 for e in edges0:edges.append({"id":f"t142-e-rel-{e['id']}","source":f"t142-{e['source']}","target":f"t142-{e['target']}",
  "kind":e["law"],"strength":e["status"],"lossy":not e["status"].startswith("exact"),"open_frontier":e["status"]=="open",
  "reflects":True,"guards":GUARDS,"evidence":"evidence/Theory142-native-relation-edge-promotions-v1.json"})
 for w in range(5302,5437):edges.append({"id":f"t142-e-work-{w}","source":"t142-theory","target":f"t142-work-{w}",
  "kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,
  "guards":["scope retained","authority retained"],"evidence":str(ev[w].relative_to(ROOT))})
 cells=[]
 for i,name in enumerate(PHASES):
  first=5302+5*i;cells.append({"id":f"t142-h-phase-{name}","name":f"Theory142 {name} coherence","rank":3,
   "status":"proved-scoped","incidence":[f"t142-e-work-{w}" for w in range(first,first+5)]})
 for i,c in enumerate(rp["cells"]):cells.append({"id":f"t142-h-rel-{i:02d}","name":c["name"],"rank":len(c["cycle"]),
  "status":c["status"],"incidence":[f"t142-e-rel-{x}" for x in c["incidence"]]})
 for i,m in enumerate(rp["macrofolds"]):cells.append({"id":f"t142-h-macro-{i:02d}","name":m["name"],"rank":m["member_count"],
  "status":"residual-preserving-lazy-macrofold","incidence":[f"t142-e-rel-{x}" for x in m["boundary_edges"]]})
 routes=[]
 for w in range(5302,5437):routes.append({"id":f"T142-WORK-{w}","role":"campaign receipt","status":"evidence-backed",
  "evidence":str(ev[w].relative_to(ROOT)),"works":[w],"authority":"declared scope"})
 for name,inputs,out,w in PROMOTIONS:routes.append({"id":f"T142-PROMOTION-{name}","role":"proof grammar promotion",
  "status":"native-exact-scoped","evidence":str(ev[w].relative_to(ROOT)),"route":[*inputs,out],"authority":"semantic-executable"})
 for name,inputs,out in META:routes.append({"id":f"T142-META-{name}","role":"reflective schema","status":"heuristic-nonproof",
  "evidence":"theory142-reflective-candidates.jsonl","route":[*inputs,out],"authority":"candidate-only"})
 for i,row in enumerate(load("theory142-reflection-panel.json")["candidates"]):routes.append({"id":f"T142-CANDIDATE-{i:03d}",
  "role":"heuristic candidate","status":"Pareto" if row["Pareto"] else "retained-relaxed","evidence":"theory142-reflective-candidates.jsonl",
  "route":row["inputs"],"authority":"heuristic-nonproof"})
 for i,(key,row) in enumerate(sorted(load("theory142-hostile-results.json").items())):routes.append({"id":f"T142-HOSTILE-{i:02d}",
  "role":"hostile control","status":"rejected","evidence":"theory142-hostile-results.json","route":[key,row["first_separator"]],
  "authority":"prospective-negative"})
 for i,m in enumerate(rp["macrofolds"]):routes.append({"id":f"T142-MACRO-{i:02d}","role":"lazy residual macrofold",
  "status":"guarded-composite","evidence":"evidence/Theory142-residual-valued-macrofold-v1.json","route":m["predicate"]["members"],"authority":"typed overlay"})
 residual=[]
 for i,(name,inputs,out,missing) in enumerate(OPEN,1):
  routes.append({"id":f"T142-OPEN-ROUTE-{i:02d}","role":"open frontier","status":"no-filler",
   "evidence":"evidence/Theory142-full-assurance-v1.json","route":[*inputs,out],"authority":"open"})
  residual.append({"id":f"T142-OPEN-{i:02d}","carrier":"Theory142","observer":out,"kernel":name,
   "zero_means":missing,"status":"open-frontier","guards":GUARDS})
 for i,p in enumerate(load("theory142-reflection-panel.json")["promotions"]):routes.append({"id":f"T142-ADJ-{i:02d}",
  "role":"manual native adjudication","status":p["status"],"evidence":str(ev[5427+i].relative_to(ROOT)),
  "route":[p["rule"],p["residual"]],"authority":"native-scoped"})
 return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residual}


def write_atlas(write=False):
 parent=reconstruct(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new}
 counts={k:len(parent[k])+len(v) for k,v in new.items()};overlay.update({"format_version":2,
  "identifier":"Coh_poly/Theory142-global-relation-atlas/v1","work":5438,"parent":PARENT_ATLAS,
  "grammar":"atlas-deltas/theory142/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},
  "global_frontiers":list(parent.get("global_frontiers",[]))+[r["id"] for r in new["residual_signatures"]],
  "resolved_parent_frontiers":["T141-OPEN-01","T141-OPEN-02","T141-OPEN-04","T141-OPEN-07","T141-OPEN-09","T141-OPEN-10"],
  "partially_resolved_parent_frontiers":["T141-OPEN-03","T141-OPEN-05","T141-OPEN-06","T141-OPEN-08","T141-OPEN-11"],
  "aggregate_theorem":"mass, all-norm, holonomy, Fermat, nearby, branch, spectral, and local-system advances with typed residuals",
  "authority":"append-only recursive typed atlas; proof, heuristic, negative, relative, and open layers separated"})
 target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True)
 collections={};deltas={}
 for name,rows in new.items():
  start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":r})+"\n" for i,r in enumerate(rows))
  if write:path.write_text(raw)
  collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),
   "target_collection_digest":digest_value(parent[name]+rows)}
  deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
 manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),
  "parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,
  "target_semantic_digest":digest_value(target)};path=ATLAS_DIRECTORY/"manifest.json"
 if write:path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
 return parent,target,new,manifest,path


def sqlite_report(atlas):
 c=sqlite3.connect(":memory:");populate_sqlite(c,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text())
 counts={t:c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("nodes","edges","higher_cells","routes","residual_signatures")}
 q={"Theory142_work_nodes":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't142-work-%'").fetchone()[0],
  "candidates":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T142-CANDIDATE-%'").fetchone()[0],
  "hostiles":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T142-HOSTILE-%'").fetchone()[0],
  "promotions":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T142-PROMOTION-%'").fetchone()[0],
  "macros":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T142-MACRO-%'").fetchone()[0],
  "open":c.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T142-OPEN-%'").fetchone()[0],
  "unresolved_incidence":c.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0]}
 semantic=c.execute("SELECT value FROM atlas_meta WHERE key='semantic_digest'").fetchone()[0];c.close()
 return {"counts":counts,"queries":q,"semantic_digest":semantic,"persistent_file":False}


def run(work:int,write:bool=False):
 if write:scaffold(ENTRIES,SLUGS)
 if work==5437:
  parent,rows,m,path=write_grammar(write);g=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
  checks={"parent4309":len(parent)==4309,"delta193":len(rows)==193,"records135":sum(x["name"].startswith("T142Record") for x in rows)==135,
   "promotions32":sum(x["lane"]=="theory142-native-promotion" for x in rows)==32,"meta11":sum(x["lane"]=="theory142-meta-grammar" for x in rows)==11,
   "open15":sum(x["status"]=="open-candidate-no-filler" for x in rows)==15,"reconstructs":g==parent+rows,"parent_immutable":g[:len(parent)]==parent}
  body={"document":ENTRIES[work][0],"manifest":str(path.relative_to(ROOT)),"counts":{"parent":len(parent),"delta":len(rows),"target":len(g)}}
 elif work==5438:
  parent,target,new,m,path=write_atlas(write);a=reconstruct(str(path.relative_to(ROOT))) if write else target;edgeids={e["id"] for e in a["edges"]}
  checks={"reconstructs":a==target,"digest":digest_value(a)==m["target_semantic_digest"],"parent_immutable":all(a[k][:len(parent[k])]==parent[k] for k in new),
   "incidence":all(e in edgeids for c in new["higher_cells"] for e in c["incidence"]),"nodes178":len(new["nodes"])==178,
   "edges208":len(new["edges"])==208,"cells58":len(new["higher_cells"])==58,"routes297":len(new["proof_routes"])==297,"residual15":len(new["residual_signatures"])==15}
  body={"document":ENTRIES[work][0],"manifest":str(path.relative_to(ROOT)),"counts":{k:len(a[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()}}
 elif work==5439:
  a=reconstruct("atlas-deltas/theory142/atlas/manifest.json");rep=sqlite_report(a)
  if write:STORAGE.write_text(json.dumps(rep,sort_keys=True,indent=2)+"\n")
  expected={"nodes":len(a["nodes"]),"edges":len(a["edges"]),"higher_cells":len(a["higher_cells"]),"routes":len(a["proof_routes"]),"residual_signatures":len(a["residual_signatures"])}
  checks={"counts":rep["counts"]==expected,"digest":rep["semantic_digest"]==digest_value(a),"works135":rep["queries"]["Theory142_work_nodes"]==135,
   "candidates48":rep["queries"]["candidates"]==48,"hostiles48":rep["queries"]["hostiles"]==48,"promotions32":rep["queries"]["promotions"]==32,
   "macros5":rep["queries"]["macros"]==5,"open15":rep["queries"]["open"]==15,"resolved":rep["queries"]["unresolved_incidence"]==0,
   "no_file":not rep["persistent_file"] and not (ROOT/"atlas.sqlite").exists()}
  body={"document":ENTRIES[work][0],"panel":STORAGE.name,"result":rep}
 elif work==5440:
  typed=flat("typed-complex.md");road=flat("global-relation-complex-roadmap.md")
  checks={"typed_status":"through Theory 142" in typed,"typed_section":"## Theory 142 --" in typed,
   "road_status":"through Theory 142" in road,"road_section":"## Theory 142 --" in road,
   "discoveries":all(x in typed for x in ("divided-difference","reverse section","branch cohomology","local-system")),
   "frontiers":all(x in road for x in ("complete-positive","regularized KLM","boundary Core","five independent"))}
  body={"document":ENTRIES[work][0],"updated":["typed-complex.md","global-relation-complex-roadmap.md"]}
 else:
  g=reconstruct_grammar("atlas-deltas/theory142/grammar-manifest.json");a=reconstruct("atlas-deltas/theory142/atlas/manifest.json");sql=sqlite_report(a)
  p={"grammar":len(g),"atlas_counts":{k:len(a[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},
   "SQLite":sql,"native_promotions":len(PROMOTIONS),"reflective_promotions":3,"open_gates":[x[3] for x in OPEN],
   "historical_replays":0,"complex_global_Kahler":False,"classic_Hodge":False}
  if write:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
  checks={"grammar4502":len(g)==4502,"SQLite":sql["semantic_digest"]==digest_value(a),"resolved":sql["queries"]["unresolved_incidence"]==0,
   "promotions32":p["native_promotions"]==32,"three_reflective":p["reflective_promotions"]==3,"open15":len(p["open_gates"])==15,
   "no_replay":p["historical_replays"]==0,"stops":not p["complex_global_Kahler"] and not p["classic_Hodge"]}
  body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":p}
 body["authority"]="append-only grammar and atlas, disposable query view, and cumulative typed integration"
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
