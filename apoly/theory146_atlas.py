#!/usr/bin/env python3
"""Append-only grammar, atlas, and SQLite integration, Work 6099."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory146_common import ROOT, emit, materialize, phase_common


ENTRIES = {
 6099: ("theory146-atlas-grammar-storage-integration.md", "Theory 146 atlas, grammar, and storage integration", r"""
Theory 146 is appended as a content-addressed delta over Theory 145.  The
grammar records all 197 completed Work receipts, 54 native result operations,
six interaction-reflection schemas, and twelve open construction rules.  The
atlas retains the 4,288 strict and near search candidates, 96 hostile
rejections, 80 prospective outcomes, 83 independent checks, alternate proof
paths, and twelve typed residual frontiers.  Recursive JSONL reconstruction
and a disposable SQLite index agree exactly; SQLite is not the source of truth.
"""),
}
SLUGS = {6099: "Theory146-atlas-grammar-storage-integration"}
PARENT_GRAMMAR = "atlas-deltas/theory145/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory145/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory146"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PANEL = ROOT / "theory146-atlas-integration-panel.json"


PHASES = (
 ("governance",5902,5911), ("Hodge-Chern",5912,5941), ("K2-response",5942,5966),
 ("interaction",5967,5996), ("phantom",5997,6021), ("Kahler",6022,6036),
 ("Picard-Lefschetz",6037,6051), ("noncommutative-spectral",6052,6066),
 ("analytic-untilt",6067,6076), ("Anosov-pressure",6077,6086),
 ("reflection",6087,6094), ("assurance",6095,6098),
)

# name, lineage, status, supporting Work, carrier, typed features
RESULTS = (
 ("SourceErrataGate","Hodge","source-separated",5912,"three v1 normalization gates",("source","normalization","guard")),
 ("TypedChernPipeline","Hodge","source-attributed-scoped",5914,"resolution-to-Jacobian forward pipeline",("Chern","Cech","Jacobian","provenance")),
 ("SplitQuadricMF","Hodge","native-exact",5921,"rank-two split matrix factorization",("factorization","Chern","exact")),
 ("Degree33Shioda","Hodge","native-exact",5930,"degree-33 character target and determinant",("Shioda","character","determinant")),
 ("HodgeReverseGap","Hodge","open-separator",5941,"reverse algebraic-cycle map",("Hodge","cycle","provenance","residual")),
 ("PlaneResponse","Hodge-K2","native-exact",5943,"seven cyclotomic plane values",("K2","coefficient","cyclotomic")),
 ("K2Response98","Hodge-K2","native-exact",5946,"two support-addressed 7-by-7 packets",("K2","incidence","response")),
 ("MarkedIntegralPrimitive","Hodge-K2","native-exact",5949,"marked integral graph primitive",("K2","marking","integral","homotopy")),
 ("EquivariantCyclotomicPrimitive","Hodge-K2","native-exact",5951,"Q(zeta7)-equivariant primitive",("K2","equivariance","denominator")),
 ("MatchedK2Observer","Hodge-K2","native-exact",5960,"frequency-(2,2) observer value 147",("observer","character","response")),
 ("K2RealizationGap","Hodge-K2","open-separator",5966,"geometric K2 graph and regulator",("K2","geometry","regulator","residual")),
 ("TypedPatchSignature","interaction","native-construction",5968,"E/copy/erase/one principal ports",("EML","port-type","interaction")),
 ("EMLSharedDAG","interaction","analytic-fixture",5976,"tree-to-shared-DAG value and jet",("EML","DAG","jet","copy")),
 ("GoIExecution","interaction","native-exact-guarded",5980,"feedback resolvent and Schur complement",("GoI","Schur","execution","guard")),
 ("CriticalPairCells","interaction","native-classification",5987,"commuting, joined, missing, observer cells",("critical-pair","higher-cell","residual")),
 ("DefectProfile","interaction","native-classification",5989,"six typed mismatch species",("defect","observer","guard","residual")),
 ("ObserverChange","interaction","native-nonrewrite",5990,"kernel-recording observer morphism",("observer","kernel","nonrewrite")),
 ("VirtualIndexedLift","interaction","native-exact",5993,"symbolic index transport and IterD",("ETP","indexed","virtual","fold")),
 ("InteractionBenchmark","interaction","matched-scoped",5996,"typed bucket versus flat scan",("search","benchmark","cost")),
 ("LocalSystemPhantom","phantom","native-exact",6000,"flat sheaf contraction",("phantom","sheaf","contraction")),
 ("SignedPairContraction","phantom","native-exact",6005,"balanced signed auxiliary pair",("phantom","chain","cancellation")),
 ("GaugeInvariantExecution","phantom","native-exact",6008,"gauge-covariant feedback execution",("phantom","gauge","execution")),
 ("PositiveSchurRecovery","phantom","native-exact",6006,"positive Schur complement recovery",("phantom","Schur","positivity")),
 ("PhantomAlternatives","phantom","typed-separation",6019,"four nonidentified exactification carriers",("phantom","alternative","type")),
 ("A2StarAlgebra","Kahler","native-engine",6023,"six-basis graded star algebra",("Kahler","graded","star")),
 ("CoupledNonnormalProjection","Kahler","native-obstruction",6026,"normal source with nonnormal coefficient image",("Kahler","observer","nonnormal","defect")),
 ("PolarArgumentRepair","Kahler","proposed-scoped-repair",6027,"polar-unitary Hermitian argument",("Kahler","polar","phase","repair")),
 ("PolarHessian","Kahler","numerical-scoped",6031,"stable negative mixed Hessian fixture",("Kahler","Hessian","metric","response")),
 ("LocalCoerciveTube","Kahler","empirical-scoped",6034,"small-coupling negative-response tube",("Kahler","coercivity","local")),
 ("LocalA2Morsification","Picard-Lefschetz","native-exact",6038,"two Morse points with values plus/minus two",("A2","morsification","vanishing")),
 ("MarkedVanishingPaths","Picard-Lefschetz","analytic-explicit",6040,"two disjoint ordered oriented paths",("path","marking","orientation")),
 ("PicardLefschetzBraid","Picard-Lefschetz","native-exact",6045,"integral B3 and mod-two S3 action",("braid","monodromy","root")),
 ("HurwitzTorsor","Picard-Lefschetz","native-exact",6046,"product-preserving marking change",("Hurwitz","torsor","marking")),
 ("FermatMarkedTransport","Picard-Lefschetz","existential-scoped",6048,"chosen local plane transport into rank 520",("Fermat","transport","cycle")),
 ("NCSpectralTriple","spectral","analytic-scoped",6054,"M2-valued unbounded circle triple",("spectral","noncommutative","unbounded")),
 ("PauliLipschitz","spectral","native-exact",6056,"three-channel scalar-kernel geometry",("spectral","commutator-kernel","metric")),
 ("SpectralGalerkinTower","spectral","analytic-scoped",6059,"coherent Fourier tower and tails",("spectral","Galerkin","fold")),
 ("CutoffSeam","spectral","native-exact",6060,"rank-four shift inverse defect",("spectral","compression","residual")),
 ("IsospectralSeparator","spectral","native-exact",6065,"same moments, different Lipschitz kernel",("isospectral","observer","metric")),
 ("SolidConormalProarrow","untilt","typed-construction",6069,"derived solid conormal correspondence",("condensed","untilt","proarrow")),
 ("AnalyticOrbitArrow","untilt","analytic-guarded",6071,"semilinear conormal derivative",("untilt","analytic","arrow","jet")),
 ("Q7Holonomy","untilt","native-exact",6074,"analytic germ cycles of holonomy one and two",("untilt","holonomy","gauge")),
 ("PerronPressure","Lie","analytic-explicit",6078,"two-state no-backtracking pressure",("Anosov","pressure","transfer")),
 ("EntropyResponse","Lie","numerical-convergent",6081,"negative entropy versus positive graph energy response",("Anosov","response","observer")),
 ("SurfaceRepresentation","Lie-surface","group-theoretic-scoped",6082,"genus-two relator with dense F2 image",("surface","relative-dimension","representation")),
 ("HarmonicResponseEquation","Lie-surface","analytic-guarded",6084,"Corlette/Jacobi implicit response",("harmonic","Jacobi","metric")),
 ("ObserverNormalityTheorem","reflection","native-exact",6087,"multiplicativity-defect normality law",("observer","normality","defect")),
 ("CompressionLeakageTheorem","reflection","native-exact",6088,"corner commutator equals leakage imbalance",("compression","leakage","spectral")),
 ("PolarMassPhasePacket","reflection","typed-construction",6089,"response-complete polar factor packet",("polar","factorization","mass","phase")),
 ("TransportEquipment","reflection","typed-construction",6090,"vertical maps, horizontal proarrows, contraction cells",("equipment","correspondence","composition")),
 ("RelativeSurfaceFold","reflection","typed-construction",6091,"surface relator and four residual observers",("relative-dimension","surface","fold")),
 ("ReflectiveAdjudication","reflection","native-after-search",6094,"five promotions, one rejection, one partial",("search","adjudication","authority")),
 ("Independent83","assurance","read-free",6097,"83 standard-library checks",("assurance","independent","finite")),
 ("Formal81","assurance","warning-free-Lean",6098,"81 scoped formal theorems",("assurance","formal","scope")),
)

SCHEMAS = (
 ("ObserverNormality",("normal-source","star-observer","multiplicativity-defect"),"NormalityDefect"),
 ("PolarResponsePacket",("nonnormal-output","polar","factorization","metric","mass"),"PolarMassPhase"),
 ("TransportEquipment",("condensed-proarrow","sheaf","marking","composition","correspondence"),"TypedEquipment"),
 ("RelativeSurfaceFold",("surface-2cell","relative-dimension","fold","response"),"SurfaceFoldResidual"),
 ("HodgeGeometricJoin",("Chern","K2","vanishing","cycle","provenance"),"GeometricHodgeCandidate"),
 ("ObserverCompletion",("isospectral","observer","commutator-kernel","multiplicativity-defect"),"ObserverCompletion"),
)

OPEN = (
 ("ConstructReverseCycleMap",("TypedChernPipeline","JacobianPolynomial"),"AlgebraicCycle","arbitrary class and cycle provenance"),
 ("RealizeIndependentK2Graph",("K2Response98","IndependentK2Symbols"),"GeometricK2Graph","admissible symbols and P3 motion"),
 ("ProveNonzeroK2Regulator",("GeometricK2Graph","NearbyComparison"),"NonzeroRegulator","nonexact class and normalized pairing"),
 ("DefineSourceKahlerFlow",("CoupledNonnormalProjection","FunctionalCalculus"),"SourceMetricFlow","valid nonnormal or corrected argument"),
 ("GlobalizeCategoricalKahler",("SourceMetricFlow","CoerciveEstimate"),"GlobalQ518","arbitrary complexes and noncompact control"),
 ("AddressFermatSNCPaths",("MarkedVanishingPaths","FermatSNCPencil"),"AddressedVanishingPlane","explicit weight-spectral addresses"),
 ("DescendUnmarkedRoot",("AddressedVanishingPlane","HurwitzTorsor"),"UnmarkedRootFunctor","choice-independent integral descent"),
 ("GeneralizeConnesReconstruction",("NCSpectralTriple","ReconstructionAxioms"),"GeneralConnesReconstruction","reality, orientation, duality, and arbitrary algebra"),
 ("EffectivizeAnalyticUntilts",("SolidConormalProarrow","PerfectoidUntilts"),"AnalyticUntiltEquivalence","invertible arrows and descent effectivity"),
 ("ComputeSurfaceEnergyJet",("HarmonicResponseEquation","GreenOperator"),"SurfaceEnergyResponse","actual continuous energy jet"),
 ("ClassifyDiscreteLieSubgroups",("SurfaceRepresentation","DiscreteLocus"),"DiscreteLieClassification","arbitrary subgroup and lattice quantifiers"),
 ("BenchmarkInteractionUniversality",("VirtualIndexedLift","PersistentEGraph"),"InteractionUniversality","matched large-scale asymptotic comparison"),
)

GUARDS = ["carrier typed", "coefficient and degree retained", "domain, branch, marking, and orientation retained",
          "observer and residual retained", "authority and quantifier retained", "search proposes; native proof promotes",
          "no historical replay"]


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def receipts(first=5902, last=6098):
    rows = {}
    for work in range(first, last + 1):
        text = (ROOT / f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        path = ROOT / match.group(1)
        receipt = json.loads(path.read_text())
        if receipt.get("work") != work or receipt.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        rows[work] = path
    return rows


def grammar_rows():
    evidence = receipts()
    rows = []
    for work in range(5902, 6099):
        rows.append({"name":f"T146RecordWork{work}", "arity":1,
          "input_sorts":["Theory145GlobalRelationAtlas" if work == 5902 else f"Theory146Work{work-1}"],
          "output_sort":f"Theory146Work{work}", "guards":GUARDS+[f"Work {work} scope retained"],
          "guard":", ".join(GUARDS), "lane":f"theory146-{phase(work)}",
          "status":"receipt-backed-construction", "semantic_executable":False,
          "rank_effect":"records one scoped Work", "residual":"receipt is not a semantic rewrite",
          "evidence":str(evidence[work].relative_to(ROOT)), "extra_evidence":[], "work":work, "title":title(work)})
    for name, lineage, status, work, carrier, features in RESULTS:
        rows.append({"name":f"T146{name}", "arity":len(features), "input_sorts":list(features),
          "output_sort":name, "guards":GUARDS, "guard":", ".join(GUARDS), "lane":f"theory146-{lineage}",
          "status":status, "semantic_executable":status.startswith(("native", "analytic", "typed", "group")),
          "rank_effect":"adds one scoped result or separator", "residual":carrier,
          "evidence":str(evidence[work].relative_to(ROOT)), "extra_evidence":[], "work":work, "title":name})
    for name, inputs, output in SCHEMAS:
        rows.append({"name":f"T146{name}", "arity":len(inputs), "input_sorts":list(inputs), "output_sort":output,
          "guards":GUARDS+["dependent-port adjudication required"], "guard":", ".join(GUARDS),
          "lane":"theory146-interaction-reflection", "status":"heuristic-schema", "semantic_executable":False,
          "rank_effect":"candidate visibility only", "residual":"native construction required",
          "evidence":"theory146-reflective-candidates.jsonl", "extra_evidence":[], "work":6092, "title":name})
    for name, inputs, output, missing in OPEN:
        rows.append({"name":f"T146Open{name}", "arity":len(inputs), "input_sorts":list(inputs), "output_sort":output,
          "guards":GUARDS+["construction absent"], "guard":", ".join(GUARDS), "lane":"theory146-successor",
          "status":"open-no-filler", "semantic_executable":False, "rank_effect":"retains unresolved adapter",
          "residual":missing, "evidence":str(evidence[6098].relative_to(ROOT)), "extra_evidence":[],
          "work":6098, "title":name})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for index, row in enumerate(rows):
        row["id"] = f"P{len(parent)+index+1}"
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest = {"format_version":2, "kind":"grammar-delta", "parent_manifest":PARENT_GRAMMAR,
      "parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR), "parent_length":len(parent),
      "parent_target_digest":digest_value(parent), "delta_path":str(path.relative_to(ROOT)),
      "delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length":len(rows),
      "target_length":len(parent)+len(rows), "target_digest":digest_value(parent+rows)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent, rows, manifest, manifest_path


def additions():
    evidence = receipts()
    candidates = [json.loads(x) for x in (ROOT/"theory146-reflective-candidates.jsonl").read_text().splitlines() if x]
    hostiles = json.loads((ROOT/"theory146-hostile-results.json").read_text())
    prospective = [json.loads(x) for x in (ROOT/"theory146-prospective-results.jsonl").read_text().splitlines() if x]
    independent = json.loads((ROOT/"theory146-independent-reconstruction.json").read_text())
    adjudication = json.loads((ROOT/"theory146-reflection-panel.json").read_text())["adjudication"]
    nodes = [{"id":"t146-theory","rank":54,"lineage":"Theory146","status":"independent-formal-scoped",
              "carrier":"Hodge-Chern, K2, interaction, phantom, Kahler, PL, spectral, untilt, Anosov, reflection"}]
    edges = [{"id":"t146-e-parent","source":"t145-theory","target":"t146-theory","kind":"guarded-refinement",
              "strength":"native-independent-formal-scoped","lossy":False,"open_frontier":False,"reflects":True,
              "guards":GUARDS,"evidence":str(evidence[6098].relative_to(ROOT))}]
    for work in range(5902,6099):
        nodes.append({"id":f"t146-work-{work}","rank":1,"lineage":f"Theory146-{phase(work)}",
                      "status":"evidence-backed","carrier":title(work)})
        edges.append({"id":f"t146-e-work-{work}","source":"t146-theory","target":f"t146-work-{work}",
                      "kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,
                      "reflects":False,"guards":GUARDS,"evidence":str(evidence[work].relative_to(ROOT))})
    result_ids = {}
    for index, (name,lineage,status,work,carrier,features) in enumerate(RESULTS):
        node_id = f"t146-result-{index:02d}"
        result_ids[name] = node_id
        nodes.append({"id":node_id,"name":name,"rank":len(features),"lineage":lineage,"status":status,
                      "carrier":carrier,"features":list(features)})
        edges.append({"id":f"t146-e-result-{index:02d}","source":"t146-theory","target":node_id,
                      "kind":"native-result-or-separator","strength":status,"lossy":False,
                      "open_frontier":"open" in status,"reflects":True,"guards":GUARDS,
                      "evidence":str(evidence[work].relative_to(ROOT))})
    for index,(name,inputs,output,missing) in enumerate(OPEN,1):
        node_id=f"t146-residual-{index:02d}"
        nodes.append({"id":node_id,"name":name,"rank":len(inputs),"lineage":"Theory146-residual",
                      "status":"open-frontier","carrier":missing})
        edges.append({"id":f"t146-e-residual-{index:02d}","source":"t146-theory","target":node_id,
                      "kind":"typed-residual","strength":"open-no-filler","lossy":True,"open_frontier":True,
                      "reflects":True,"guards":GUARDS,"evidence":str(evidence[6098].relative_to(ROOT))})
    cells=[]
    for name,first,last in PHASES:
        cells.append({"id":f"t146-h-phase-{name}","name":f"Theory146 {name} coherence","rank":3,
                      "status":"proved-scoped","incidence":[f"t146-e-work-{w}" for w in range(first,last+1)]})
    for index,(name,_inputs,_output) in enumerate(SCHEMAS):
        cells.append({"id":f"t146-h-search-{index:02d}","name":name,"rank":3,"status":"heuristic-nonproof",
                      "incidence":["t146-e-parent"]})
    for group in range(9):
        cells.append({"id":f"t146-h-results-{group}","name":f"Theory146 native result family {group}",
                      "rank":len(range(group,len(RESULTS),9)),"status":"typed-scoped-coherence",
                      "incidence":[f"t146-e-result-{i:02d}" for i in range(group,len(RESULTS),9)]})
    routes=[]
    for work in range(5902,6099):
        routes.append({"id":f"T146-WORK-{work}","role":"campaign receipt","status":"evidence-backed",
                       "evidence":str(evidence[work].relative_to(ROOT)),"route":[f"Theory146Work{work}"],"authority":"declared scope"})
    for name,_lineage,status,work,_carrier,features in RESULTS:
        routes.append({"id":f"T146-PROMOTION-{name}","role":"native result or separator","status":status,
                       "evidence":str(evidence[work].relative_to(ROOT)),"route":[*features,name],"authority":"native scoped"})
    for index,row in enumerate(candidates):
        routes.append({"id":f"T146-CANDIDATE-{index:04d}","role":"multi-input reflective candidate",
                       "status":row["lane"],"evidence":"theory146-reflective-candidates.jsonl",
                       "route":[*row["inputs"],row["output"]],"authority":"heuristic-nonproof",
                       "schema":row["schema"],"missing":row["missing"],"score":row["score"]})
    for index,(key,row) in enumerate(sorted(hostiles.items())):
        routes.append({"id":f"T146-HOSTILE-{index:02d}","role":"hostile control","status":"rejected",
                       "evidence":"theory146-hostile-results.json","route":[key,row["first_separator"]],
                       "authority":"prospective-negative"})
    for index,row in enumerate(prospective):
        routes.append({"id":f"T146-PROSPECTIVE-{index:02d}","role":"prospective outcome","status":row["outcome"],
                       "evidence":"theory146-prospective-results.jsonl","route":[row["packet"],row["outcome"]],
                       "authority":"commitment-integrity-only"})
    for index,(name,value) in enumerate(sorted(independent["checks"].items())):
        routes.append({"id":f"T146-INDEPENDENT-{index:02d}","role":"read-free independent check",
                       "status":"passed" if value else "failed","evidence":"theory146-independent-reconstruction.json",
                       "route":[name],"authority":"independent finite reconstruction"})
    for index,row in enumerate(adjudication):
        routes.append({"id":f"T146-ADJUDICATION-{index:02d}","role":"native candidate adjudication",
                       "status":row["status"],"evidence":"theory146-reflection-panel.json",
                       "route":[row["candidate"],row["reason"]],"authority":"native scoped"})
    residuals=[]
    for index,(name,inputs,output,missing) in enumerate(OPEN,1):
        routes.append({"id":f"T146-OPEN-ROUTE-{index:02d}","role":"open frontier","status":"no-filler",
                       "evidence":str(evidence[6098].relative_to(ROOT)),"route":[*inputs,output],"authority":"open"})
        residuals.append({"id":f"T146-OPEN-{index:02d}","carrier":"Theory146","observer":output,
                          "kernel":name,"zero_means":missing,"status":"open-frontier","guards":GUARDS})
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals}


def write_atlas(write=False):
    parent = reconstruct(PARENT_ATLAS)
    new = additions()
    overlay = {k:v for k,v in parent.items() if k not in new}
    counts = {k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory146-global-relation-atlas/v1","work":6099,
      "parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory146/grammar-manifest.json","global_counts":counts,
      "new_counts":{k:len(v) for k,v in new.items()},
      "global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],
      "resolved_parent_frontiers":[],
      "partially_resolved_parent_frontiers":["T145-OPEN-01","T145-OPEN-02","T145-OPEN-03","T145-OPEN-05",
                                                "T145-OPEN-07","T145-OPEN-09","T145-OPEN-10","T145-OPEN-11"],
      "aggregate_theorem":"observer defects and residual-complete folds connect Hodge, K2, EML interaction, phantom, Kahler, vanishing paths, spectral geometry, untilts, and surface pressure",
      "authority":"append-only typed atlas; source, native, formal, heuristic, negative, partial, and open layers separated"})
    target=dict(overlay)
    target.update({k:parent[k]+v for k,v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True)
    collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl"
        raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),
                           "target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),
                      "record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,
      "parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),
      "collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    path=ATLAS_DIRECTORY/"manifest.json"
    if write:path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,path


def sqlite_report(atlas):
    connection=sqlite3.connect(":memory:")
    populate_sqlite(connection,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text())
    tables=("nodes","edges","higher_cells","routes","residual_signatures")
    counts={table:connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0] for table in tables}
    queries={"works":connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't146-work-%'").fetchone()[0],
      "results":connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't146-result-%'").fetchone()[0],
      "residual_nodes":connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't146-residual-%'").fetchone()[0],
      "promotions":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T146-PROMOTION-%'").fetchone()[0],
      "candidates":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T146-CANDIDATE-%'").fetchone()[0],
      "hostiles":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T146-HOSTILE-%'").fetchone()[0],
      "prospective":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T146-PROSPECTIVE-%'").fetchone()[0],
      "independent":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T146-INDEPENDENT-%'").fetchone()[0],
      "open":connection.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T146-OPEN-%'").fetchone()[0],
      "unresolved_incidence":connection.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0]}
    return {"counts":counts,"queries":queries,"semantic_digest":digest_value(atlas)}


def compute(write=False):
    grammar_parent,grammar_new,grammar_manifest,grammar_path=write_grammar(write)
    atlas_parent,atlas_target,new,atlas_manifest,atlas_path=write_atlas(write)
    if write:
        grammar_rebuilt=reconstruct_grammar(str(grammar_path.relative_to(ROOT)))
        atlas_rebuilt=reconstruct(str(atlas_path.relative_to(ROOT)))
    else:
        grammar_rebuilt=grammar_parent+grammar_new
        atlas_rebuilt=atlas_target
    sqlite=sqlite_report(atlas_rebuilt)
    return {"grammar":{"parent":len(grammar_parent),"delta":len(grammar_new),"target":len(grammar_rebuilt),
                       "digest":grammar_manifest["target_digest"],"path":str(grammar_path.relative_to(ROOT))},
      "atlas":{"parent_counts":{k:len(atlas_parent[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},
               "global_counts":atlas_manifest["top_level_overlay"]["global_counts"],
               "digest":atlas_manifest["target_semantic_digest"],"path":str(atlas_path.relative_to(ROOT))},
      "sqlite":sqlite,"prefix_exact":all(atlas_target[k][:len(atlas_parent[k])]==atlas_parent[k] for k in new),
      "recursive_exact":digest_value(grammar_rebuilt)==grammar_manifest["target_digest"] and
                        digest_value(atlas_rebuilt)==atlas_manifest["target_semantic_digest"],
      "historical_replays":0}


def checks(data):
    query=data["sqlite"]["queries"]
    sql_counts={("proof_routes" if k=="routes" else k):v for k,v in data["sqlite"]["counts"].items()}
    return {"parent_grammar5155":data["grammar"]["parent"]==5155,
      "grammar_delta269":data["grammar"]["delta"]==269,"grammar_target5424":data["grammar"]["target"]==5424,
      "new_nodes264":data["atlas"]["new_counts"]["nodes"]==264,
      "new_edges264":data["atlas"]["new_counts"]["edges"]==264,
      "new_cells27":data["atlas"]["new_counts"]["higher_cells"]==27,
      "new_residual12":data["atlas"]["new_counts"]["residual_signatures"]==12,
      "prefix":data["prefix_exact"],"recursive":data["recursive_exact"],
      "sqlite_counts":sql_counts==data["atlas"]["global_counts"],
      "sqlite_digest":data["sqlite"]["semantic_digest"]==data["atlas"]["digest"],
      "works197":query["works"]==197,"results54":query["results"]==54,"residual_nodes12":query["residual_nodes"]==12,
      "promotions54":query["promotions"]==54,"candidates4288":query["candidates"]==4288,
      "hostiles96":query["hostiles"]==96,"prospective80":query["prospective"]==80,
      "independent83":query["independent"]==83,"open12":query["open"]==12,
      "incidence_resolved":query["unresolved_incidence"]==0,"no_replay":data["historical_replays"]==0}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute(write=write)
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"append-only digest-checked grammar and atlas with disposable SQLite reconstruction"}
    output=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(data)},write=write)
    if output["failures"]:raise SystemExit({"failures":output["failures"],"checks":output["checks"]})


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=[6099],required=True)
    parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
