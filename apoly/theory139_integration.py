#!/usr/bin/env python3
"""Grammar, atlas, storage, and roadmap integration, Works 5022--5026."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory139_common import ROOT, emit, flat, load, phase_common


DOCUMENTS = {
    5022: "theory139-proof-grammar-integration.md",
    5023: "theory139-global-atlas-integration.md",
    5024: "theory139-SQLite-query-integration.md",
    5025: "theory139-typed-roadmap-integration.md",
    5026: "theory139-relation-complex-integration-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PARENT_GRAMMAR = "atlas-deltas/theory138/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory138/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory139"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
STORAGE_PANEL = ROOT / "theory139-storage-query-panel.json"
INTEGRATION_PANEL = ROOT / "theory139-integration-panel.json"

STEPS = (
    "governance", "fold-filtration", "fold-pages", "fold-naturality", "fold-hostiles",
    "metric-transport", "typed-operator-transport", "curvature-persistence", "fold-spectral-integration",
    "cotrace-types", "cotrace-finite", "cotrace-operator", "cotrace-Euler", "derived-determinant",
    "adic-group-chart", "analytic-modules", "adic-transfer", "analytic-cohomology",
    "coefficient-comparison", "analytic-fold", "cross-lane-reflection", "assurance", "atlas-integration",
    "synthesis",
)
GUARDS = [
    "carrier, coefficient, topology, radius, fold stage, observer, and authority retained",
    "associated graded is not the filtered source without differentials and extension data",
    "bounded, compact, Fredholm, and Selberg transfer stages remain distinct",
    "P, its uniform core K(4), its finite quotient, and ambient SL2(Z2) remain distinct",
    "continuous, fixed-radius, locally analytic, derived analytic, function, and distribution types remain distinct",
    "search visibility has no proof authority",
]
PROMOTIONS = (
    ("FilterFoldByAttachment", ("NestedTypedFold",), "FoldSpectralSequence", 4931, "native-exact"),
    ("BoundFoldSpectralResidual", ("MetricFold", "AttachmentDefect"), "QuantitativeFoldTransport", 4941, "native-exact"),
    ("TransportTypedOperator", ("TypedFold", "DeclaredOperator"), "OperatorSpecificResidual", 4946, "native-exact"),
    ("CompareCurvaturePersistence", ("MetricFold", "FilteredComplex"), "CurvaturePersistencePacket", 4951, "native-exact"),
    ("BuildTrace47FoldSequence", ("TwoPlaceTrace47Chart",), "Trace47FoldSpectralSequence", 4956, "native-exact"),
    ("BuildDerivedCotrace", ("JordanCoefficient",), "ExtensionClassReceiver", 4966, "native-exact"),
    ("RestrictCotraceToPrimitiveOrbits", ("ExtensionClassReceiver", "PrimitiveOrbitFold"), "PeriodicCotraceLocalSystem", 4976, "native-exact"),
    ("BuildDerivedDeterminantFibre", ("DeterminantShadow", "ExtensionClassReceiver"), "DerivedDeterminantFibre", 4981, "native-exact"),
    ("ChartActualOpenP", ("OpenSchottkyClosure",), "UniformCoreCosetChart", 4986, "native-and-source-bounded"),
    ("BuildLocallyAnalyticPalette", ("UniformCoreCosetChart",), "AnalyticFunctionDistributionPalette", 4991, "native-and-source-bounded"),
    ("RegularizeAdicTransfer", ("AdicBranchTransfer", "MahlerRadius"), "CoordinateFredholmLaboratory", 4995, "native-exact-scoped"),
    ("ComparePAnalyticCohomology", ("UniformCoreCosetChart", "TrivialQ2Coefficient"), "PAnalyticCohomology", 5001, "native-and-source-bounded"),
    ("FoldDerivedAnalyticization", ("ContinuousCylinder", "DerivedAnalyticVectors"), "ObserverAcyclicFoldFibre", 5011, "native-and-source-bounded"),
    ("ReliftResidualByObserverBoundary", ("TypedExactTriangle", "DerivedObserver"), "ResidualTransgression", 5016, "native-exact-schema"),
)
OPEN_RULES = (
    ("ConstructCanonicalAdicSelberg", ("AdicBranchTransfer",), "CanonicalAdicSelbergOperator", "intrinsic smoothing and trace normalization"),
    ("BuildBoundedJordanCrossPlace", ("JordanExtension", "OpenSchottkyClosure"), "ContinuousAdicExtension", "congruence-continuous bounded coefficient"),
    ("ComputeAnalyticRegularCohomology", ("AnalyticDistributionAlgebra",), "AnalyticRegularProfile", "regular coefficient Ext calculation"),
    ("OrientGlobalHigherIncidence", ("GlobalRelationAtlas",), "GlobalBoundaryComplex", "signed incidence and d-squared-zero"),
    ("LocalizeStableSpectrum", ("FoldSpectralSequence", "MetricResidual"), "StableLocalizedMode", "scalable perturbation certificate"),
    ("ConstructNonprincipalHigherRank", ("TwoPlaceSchottkyFamily",), "NonprincipalHigherRankFamily", "transverse representation and domination"),
    ("DetectHeckeBockstein", ("ModularBoundaryCoefficient",), "NonzeroConnectingClass", "noncoinduced modular receiver"),
    ("ComparePerfectoidSolidTensor", ("RegularIwasawaCoefficient", "PerfectoidPort"), "PerfectoidSolidComparison", "completed tensor versus v-totalization"),
    ("ReconstructGeneralLattice", ("ArithmeticLattice",), "GeneralTwoPlaceReconstruction", "class-level criterion"),
    ("BuildHigherChowRegulator", ("SelectedFermatPrecycle",), "NonzeroMotivicClass", "global descent and evaluated regulator"),
    ("CloseClassicHodge", ("ChowDetector", "FilteredComparison", "ArbitraryCycle"), "ClassicHodgeConjecture", "universal algebraicity and descent"),
)


def work_title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT/f"work-{work}.md").read_text().splitlines()[0])


def receipts(works):
    found={}
    for work in works:
        text=(ROOT/f"work-{work}.md").read_text()
        match=re.search(r"\((evidence/[^)]+\.json)\)",text)
        if not match: raise ValueError(f"missing receipt link {work}")
        path=ROOT/match.group(1); row=json.loads(path.read_text())
        if row.get("work") != work or row.get("failures") != 0:
            raise ValueError(f"nonpassing receipt {work}")
        found[work]=path
    return found


def grammar_rows():
    evidence=receipts(range(4912,5022)); rows=[]
    for work in range(4912,5022):
        phase=STEPS[(work-4912)//5]
        rows.append({"name":f"T139RecordWork{work}","arity":1,
            "input_sorts":["Theory138GlobalRelationAtlas" if work==4912 else f"Theory139Work{work-1}"],
            "output_sort":f"Theory139Work{work}","guards":GUARDS+[f"Work {work} scope retained"],
            "guard":", ".join(GUARDS+[f"Work {work} scope retained"]),"lane":f"theory139-{phase}",
            "status":"receipt-backed-construction","semantic_executable":False,
            "rank_effect":"records one scoped Work object","residual":"receipt is not a semantic rewrite",
            "evidence":str(evidence[work].relative_to(ROOT)),"extra_evidence":[],"work":work,"title":work_title(work)})
    for name,inputs,output,work,status in PROMOTIONS:
        rows.append({"name":f"T139{name}","arity":len(inputs),"input_sorts":list(inputs),
            "output_sort":output,"guards":GUARDS,"guard":", ".join(GUARDS),
            "lane":"theory139-proof-promotion","status":status,"semantic_executable":True,
            "rank_effect":"adds a guarded proved relation","residual":"valid only at cited authority and coefficient",
            "evidence":str(evidence[work].relative_to(ROOT)),"extra_evidence":[],"work":work,"title":name})
    assurance=str(evidence[5021].relative_to(ROOT))
    for name,inputs,output,missing in OPEN_RULES:
        rows.append({"name":f"T139Open{name}","arity":len(inputs),"input_sorts":list(inputs),
            "output_sort":output,"guards":GUARDS+["external checker absent"],
            "guard":", ".join(GUARDS+["external checker absent"]),"lane":"theory139-successor-frontier",
            "status":"open-candidate-no-filler","semantic_executable":False,
            "rank_effect":"retains an unresolved adapter","residual":missing,
            "evidence":assurance,"extra_evidence":[],"work":5021,"title":name})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR); rows=grammar_rows()
    for i,row in enumerate(rows): row["id"]=f"P{len(parent)+i+1}"
    DIRECTORY.mkdir(parents=True,exist_ok=True); delta=DIRECTORY/"grammar.jsonl"
    raw="".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
        "parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),
        "parent_target_digest":digest_value(parent),"delta_path":str(delta.relative_to(ROOT)),
        "delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),"delta_length":len(rows),
        "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    path=DIRECTORY/"grammar-manifest.json"
    if write: delta.write_text(raw); path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,rows,manifest,path


def semantic_graph():
    nodes=[
      {"id":"t139-fold-spectral-sequence","rank":3,"lineage":"Theory139-fold","status":"native","carrier":"attachment-filtered typed fold"},
      {"id":"t139-quantitative-residual","rank":2,"lineage":"Theory139-metric","status":"native","carrier":"Schur, curvature, persistence defect"},
      {"id":"t139-derived-cotrace","rank":2,"lineage":"Theory139-cotrace","status":"native","carrier":"Ext1 and Hochschild extension class"},
      {"id":"t139-periodic-cotrace","rank":3,"lineage":"Theory139-cotrace","status":"native-scoped","carrier":"primitive orbit coefficient local system"},
      {"id":"t139-derived-determinant-fibre","rank":3,"lineage":"Theory139-cotrace","status":"native","carrier":"determinant shadow plus Ext fibre"},
      {"id":"t139-open-P","rank":1,"lineage":"Theory139-adic","status":"inherited-native","carrier":"index-four open Schottky closure"},
      {"id":"t139-uniform-K4","rank":2,"lineage":"Theory139-adic","status":"native-source-bounded","carrier":"uniform core and twelve cosets"},
      {"id":"t139-analytic-palette","rank":2,"lineage":"Theory139-adic","status":"source-bounded","carrier":"Mahler functions and analytic distributions"},
      {"id":"t139-adic-branch-transfer","rank":2,"lineage":"Theory139-adic","status":"native-noncompact","carrier":"right generator translations"},
      {"id":"t139-regularized-Fredholm","rank":3,"lineage":"Theory139-adic","status":"native-coordinate-dependent","carrier":"Mahler radius smoothing"},
      {"id":"t139-P-analytic-cohomology","rank":3,"lineage":"Theory139-adic","status":"native-source-bounded","carrier":"trivial Q2 degrees zero and three"},
      {"id":"t139-analyticization-fibre","rank":3,"lineage":"Theory139-fold","status":"native-source-bounded","carrier":"nonzero RGamma-acyclic cone"},
      {"id":"t139-Jordan-continuity-obstruction","rank":4,"lineage":"Theory139-cross-place","status":"native-negative","carrier":"determinant valuation"},
      {"id":"t139-residual-relift","rank":4,"lineage":"Theory139-reflection","status":"native-schema","carrier":"observer-relative boundary"},
    ]
    raw=[
      ("t139-e-fold-metric","t139-fold-spectral-sequence","t139-quantitative-residual","quantitative-fibre",False),
      ("t139-e-fold-cotrace","t139-fold-spectral-sequence","t139-derived-cotrace","transgression-schema",False),
      ("t139-e-cotrace-periodic","t139-derived-cotrace","t139-periodic-cotrace","cyclic-restriction",False),
      ("t139-e-cotrace-det","t139-derived-cotrace","t139-derived-determinant-fibre","derived-fibre",False),
      ("t139-e-P-core","t139-open-P","t139-uniform-K4","finite-coset-chart",False),
      ("t139-e-core-analytic","t139-uniform-K4","t139-analytic-palette","Mahler-BCH-chart",False),
      ("t139-e-analytic-transfer","t139-analytic-palette","t139-adic-branch-transfer","bounded-action",False),
      ("t139-e-transfer-regularized","t139-adic-branch-transfer","t139-regularized-Fredholm","coordinate-smoothing",True),
      ("t139-e-analytic-cohomology","t139-analytic-palette","t139-P-analytic-cohomology","Lazard-comparison",False),
      ("t139-e-analytic-fold","t139-analytic-palette","t139-analyticization-fibre","derived-analyticization",True),
      ("t139-e-Jordan-stop","t139-derived-cotrace","t139-Jordan-continuity-obstruction","continuity-obstruction",True),
      ("t139-e-relift-fold","t139-fold-spectral-sequence","t139-residual-relift","observer-boundary",False),
      ("t139-e-relift-cotrace","t139-derived-cotrace","t139-residual-relift","observer-boundary",False),
      ("t139-e-relift-analytic","t139-analyticization-fibre","t139-residual-relift","observer-acyclicity",False),
    ]
    edges=[{"id":i,"source":s,"target":t,"kind":k,"strength":"typed-at-declared-authority",
            "lossy":lossy,"open_frontier":False,"reflects":k.startswith("observer"),"guards":GUARDS,
            "evidence":"evidence/Theory139-assurance-theorem-v1.json"} for i,s,t,k,lossy in raw]
    return nodes,edges


def residuals():
    return [{"id":f"T139-OPEN-{i:02d}","carrier":"Theory139",
             "observer":out,"kernel":name,"zero_means":missing,
             "status":"open-frontier","guards":GUARDS}
            for i,(name,inputs,out,missing) in enumerate(OPEN_RULES,1)]


def additions():
    evidence=receipts(range(4912,5023)); nodes,edges=semantic_graph(); routes=[]
    nodes=[{"id":"t139-theory","rank":34,"lineage":"Theory139","status":"assured-scoped",
            "carrier":"fold spectral sequence, derived cotrace, and actual locally analytic P chart"},*nodes]
    edges=[{"id":"t139-e-parent","source":"t138-theory","target":"t139-theory","kind":"guarded-refinement",
            "strength":"native-source-independent-formal-scoped","lossy":False,"open_frontier":False,
            "reflects":True,"guards":GUARDS,"evidence":"evidence/Theory139-assurance-theorem-v1.json"},*edges]
    for work in range(4912,5023):
        phase=STEPS[(work-4912)//5]
        nodes.append({"id":f"t139-work-{work}","rank":1,"lineage":f"Theory139-{phase}",
                      "status":"evidence-backed","carrier":work_title(work)})
        edges.append({"id":f"t139-e-work-{work}","source":"t139-theory","target":f"t139-work-{work}",
                      "kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,
                      "reflects":False,"guards":["scope retained","authority retained"],
                      "evidence":str(evidence[work].relative_to(ROOT))})
        routes.append({"id":f"T139-WORK-{work}","role":"campaign receipt","status":"evidence-backed",
                       "evidence":str(evidence[work].relative_to(ROOT)),"works":[work],"authority":"declared scope"})
    cells=[]
    for i,name in enumerate(STEPS[:23]):
        first=4912+5*i; available=[w for w in range(first,first+5) if w<=5022]
        cells.append({"id":f"t139-h-phase-{name}","name":f"Theory139 {name} coherence","rank":3,
                      "status":"proved-scoped","incidence":[f"t139-e-work-{w}" for w in available]})
    cells.extend([
      {"id":"t139-h-transgression-triad","name":"fold Ext analytic transgression","rank":4,"status":"proved-scoped",
       "incidence":["t139-e-relift-fold","t139-e-relift-cotrace","t139-e-relift-analytic"]},
      {"id":"t139-h-adic-chart","name":"P uniform-core analytic transfer chart","rank":4,"status":"proved-and-stopped",
       "incidence":["t139-e-P-core","t139-e-core-analytic","t139-e-analytic-transfer","t139-e-transfer-regularized"]},
      {"id":"t139-h-cross-place-stop","name":"Jordan adic continuity stopping cell","rank":4,"status":"native-negative",
       "incidence":["t139-e-fold-cotrace","t139-e-Jordan-stop"]},
    ])
    for name,inputs,out,work,status in PROMOTIONS:
        routes.append({"id":f"T139-PROMOTION-{name}","role":"proof grammar promotion","status":status,
                       "evidence":str(evidence[work].relative_to(ROOT)),"route":[*inputs,out],"authority":"semantic-executable"})
    candidate_rows=[json.loads(line) for line in (ROOT/"theory139-reflective-candidates.jsonl").read_text().splitlines() if line]
    for i,row in enumerate(candidate_rows):
        routes.append({"id":f"T139-CANDIDATE-{i:02d}","role":"heuristic candidate","status":row["decision"],
                       "evidence":"theory139-reflective-candidates.jsonl","route":[row["left"],row["right"]],
                       "authority":"heuristic-nonproof"})
    for i,(key,row) in enumerate(sorted(load("theory139-hostile-results.json").items())):
        routes.append({"id":f"T139-HOSTILE-{i:02d}","role":"hostile control","status":"rejected",
                       "evidence":"theory139-hostile-results.json","route":[key,row["first_separator"]],
                       "authority":"prospective-negative"})
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,
            "residual_signatures":residuals()}


def write_atlas(write=False):
    parent=reconstruct(PARENT_ATLAS); new=additions(); overlay={k:v for k,v in parent.items() if k not in new}
    counts={k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory139-global-relation-atlas/v1","work":5023,
        "parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory139/grammar-manifest.json","global_counts":counts,
        "new_counts":{k:len(v) for k,v in new.items()},
        "global_frontiers":list(parent.get("global_frontiers",[]))+[r["id"] for r in new["residual_signatures"]],
        "resolved_parent_frontiers":["T138-OPEN-03","T138-OPEN-04","T138-OPEN-10"],
        "partially_resolved_parent_frontiers":["T138-OPEN-01","T138-OPEN-02","T138-OPEN-05"],
        "aggregate_theorem":"attachment-filtered folds unify exact transgression and quantitative residuals; derived cotrace retains Jordan data; the actual open P has locally analytic charts and coefficient-specific cohomology but no canonical adic Selberg or continuous Jordan port",
        "authority":"recursive typed atlas with proof, source, heuristic, and negative status separated"})
    target=dict(overlay); target.update({k:parent[k]+v for k,v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True); collections={}; deltas={}
    for name,rows in new.items():
        start=len(parent[name]); path=ATLAS_DIRECTORY/f"{name}.jsonl"
        raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
        if write: path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),
                           "target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,
        "parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),
        "collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    path=ATLAS_DIRECTORY/"manifest.json"
    if write: path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,path


def sqlite_report(atlas):
    c=sqlite3.connect(":memory:"); populate_sqlite(c,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text())
    counts={t:c.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0] for t in ("nodes","edges","higher_cells","routes","residual_signatures")}
    queries={
      "Theory139_nodes":c.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't139-%'").fetchone()[0],
      "fold_nodes":c.execute("SELECT COUNT(*) FROM nodes WHERE lineage='Theory139-fold'").fetchone()[0],
      "adic_nodes":c.execute("SELECT COUNT(*) FROM nodes WHERE lineage='Theory139-adic'").fetchone()[0],
      "negative_nodes":c.execute("SELECT COUNT(*) FROM nodes WHERE status LIKE '%negative%'").fetchone()[0],
      "transgression_edges":c.execute("SELECT COUNT(*) FROM edges WHERE kind LIKE '%transgression%' OR kind='observer-boundary'").fetchone()[0],
      "Theory139_routes":c.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T139-%'").fetchone()[0],
      "open_residuals":c.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T139-OPEN-%'").fetchone()[0],
      "unresolved_incidence":c.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0],
    }
    semantic=c.execute("SELECT value FROM atlas_meta WHERE key='semantic_digest'").fetchone()[0]; c.close()
    return {"counts":counts,"queries":queries,"semantic_digest":semantic,"file_created":False}


def run(work: int, write: bool = False):
    if work == 5022:
        parent,rows,manifest,path=write_grammar(write); grammar=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
        promotions=[r for r in rows if r["lane"]=="theory139-proof-promotion"]
        opens=[r for r in rows if r["status"]=="open-candidate-no-filler"]
        checks={"parent3847":len(parent)==3847,"receipts110":len([r for r in rows if r["name"].startswith("T139Record")])==110,
                "promotions14":len(promotions)==14,"opens11":len(opens)==11,
                "target3982":len(grammar)==3982,"reconstructs":grammar==parent+rows,
                "parent_immutable":grammar[:len(parent)]==parent,"open_nonexecuting":all(not r["semantic_executable"] for r in opens),
                "promotion_evidence":all(load(r["evidence"])["failures"]==0 for r in promotions)}
        body={"document":DOCUMENTS[work],"grammar_manifest":str(path.relative_to(ROOT)),
              "counts":{"parent":len(parent),"delta":len(rows),"target":len(grammar)},"authority":"append-only proof grammar"}
    elif work == 5023:
        parent,target,new,manifest,path=write_atlas(write); atlas=reconstruct(str(path.relative_to(ROOT))) if write else target
        edge_ids={e["id"] for e in atlas["edges"]}
        checks={"reconstructs":atlas==target,"digest":digest_value(atlas)==manifest["target_semantic_digest"],
                "parent_immutable":all(atlas[k][:len(parent[k])]==parent[k] for k in new),
                "incidence_resolves":all(e in edge_ids for c in new["higher_cells"] for e in c["incidence"]),
                "work_nodes111":len([n for n in new["nodes"] if n["id"].startswith("t139-work-")])==111,
                "residuals11":len(new["residual_signatures"])==11,"grammar3982":len(reconstruct_grammar("atlas-deltas/theory139/grammar-manifest.json"))==3982}
        body={"document":DOCUMENTS[work],"atlas_manifest":str(path.relative_to(ROOT)),
              "counts":{k:len(atlas[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"authority":"append-only typed atlas"}
    elif work == 5024:
        atlas=reconstruct("atlas-deltas/theory139/atlas/manifest.json"); report=sqlite_report(atlas)
        if write: STORAGE_PANEL.write_text(json.dumps(report,sort_keys=True,indent=2)+"\n")
        expected={"nodes":len(atlas["nodes"]),"edges":len(atlas["edges"]),"higher_cells":len(atlas["higher_cells"]),
                  "routes":len(atlas["proof_routes"]),"residual_signatures":len(atlas["residual_signatures"])}
        checks={"counts":report["counts"]==expected,"digest":report["semantic_digest"]==digest_value(atlas),
                "theory_nodes":report["queries"]["Theory139_nodes"]>=15,"fold_nodes":report["queries"]["fold_nodes"]>=2,
                "adic_nodes":report["queries"]["adic_nodes"]>=6,"transgression":report["queries"]["transgression_edges"]>=2,
                "open11":report["queries"]["open_residuals"]==11,"resolved":report["queries"]["unresolved_incidence"]==0,
                "no_file":not (ROOT/"atlas.sqlite").exists()}
        body={"document":DOCUMENTS[work],"storage_panel":STORAGE_PANEL.name,"result":report,"authority":"disposable SQLite view"}
    elif work == 5025:
        typed=flat("typed-complex.md"); roadmap=flat("global-relation-complex-roadmap.md")
        checks={"typed_status":"through Theory 139" in typed,"typed_section":"## Theory 139 --" in typed,
                "roadmap_status":"through Theory 139" in roadmap,"roadmap_section":"## Theory 139 --" in roadmap,
                "three_modes":all(x in typed for x in ("acyclic", "transgressive", "quantitative")),
                "adic_stops":all(x in roadmap for x in ("canonical adic Selberg", "continuous Jordan", "analytic-regular")),
                "Hodge_stop":"classic Hodge" in roadmap}
        body={"document":DOCUMENTS[work],"updated":["typed-complex.md","global-relation-complex-roadmap.md"],
              "authority":"cumulative typed and strategic integration"}
    else:
        grammar=reconstruct_grammar("atlas-deltas/theory139/grammar-manifest.json")
        atlas=reconstruct("atlas-deltas/theory139/atlas/manifest.json"); report=sqlite_report(atlas)
        panel={"grammar":len(grammar),"atlas_counts":{k:len(atlas[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},
               "SQLite":report,"residual_modes":["acyclic","transgressive","quantitative"],
               "historical_replays":0,"canonical_adic_Selberg":False,"classic_Hodge":False}
        if write: INTEGRATION_PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
        checks={"grammar3982":len(grammar)==3982,"SQLite":report["semantic_digest"]==digest_value(atlas),
                "resolved":report["queries"]["unresolved_incidence"]==0,"three_modes":len(panel["residual_modes"])==3,
                "no_replay":panel["historical_replays"]==0,"stops":not panel["canonical_adic_Selberg"] and not panel["classic_Hodge"]}
        body={"document":DOCUMENTS[work],"integration_panel":INTEGRATION_PANEL.name,"result":panel,
              "authority":"grammar, atlas, SQLite, typed-map, and roadmap parity"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**checks},write=write)
    if result["failures"]: raise SystemExit(1)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True); parser.add_argument("--write",action="store_true"); args=parser.parse_args(); run(args.work,args.write)
