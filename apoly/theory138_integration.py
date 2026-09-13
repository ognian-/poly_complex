#!/usr/bin/env python3
"""Grammar, atlas, roadmap, synthesis, and capstone, Works 4907--4911."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory138_assurance import hostile_results, prospective_results, run_lean
from theory138_common import ROOT, emit, flat, load, phase_common
from theory138_independent import compute as independent_compute, serial


ENTRIES={
  4907:("theory138-grammar-integration.md","Theory 138 proof-only grammar integration",r"""
The Theory-137 grammar is extended by 115 receipt constructors, twelve
semantic productions backed by native, independent, formal, or source-bounded
proof, and eight explicitly nonexecuting residual requests.  The ten spectral
search Works remain visibility records and are not promoted as semantic
productions.  The parent 3,712 productions remain an exact prefix, yielding
3,847 productions with every executable addition pointing to passing evidence.
"""),
  4908:("theory138-atlas-and-SQLite-integration.md","Theory 138 atlas and SQLite integration",r"""
Canonical append-only JSONL deltas add typed fold objects, eight distinct
spectral observers, the two-place Schottky family, principal higher-rank lift,
nonunitary transfer, regular/coinduced coefficient bifurcation, proof paths,
negative controls, and open residuals to the global atlas.  Every higher
incidence resolves.  A disposable in-memory SQLite reconstruction has exact
collection counts and answers typed fold/spectral/discrete-Lie queries without
creating a database file; canonical manifests remain source of truth.
"""),
  4909:("theory138-roadmap-and-typed-integration.md","Theory 138 typed-complex and roadmap integration",r"""
The cumulative typed-complex map and long-range roadmap now record fold as a
typed quotient-plus-fibre operation, the noncanonical multispectral portfolio,
one real/p-adic deformation with constant closure, the principal Sym2 lift,
Jordan-sensitive nonunitary operator layer, and the regular-Iwasawa duality
bifurcation.  They retain global boundary, stability, nonprincipal rank,
cotrace, general cohomology/lattice, perfectoid, and classic-Hodge boundaries.
"""),
  4910:("theory138-synthesis-and-successor-frontier.md","Theory 138 synthesis and successor frontier",r"""
Twelve grouped theorems state the campaign's fold, spectral, discrete-Lie,
transfer, and completed-coefficient gains with their exact losses.  The ranked
successor frontier prioritizes a fold spectral sequence with quantitative
residual transport, operator cotrace for Jordan extensions, and locally
analytic transfer on the open 2-adic closure, followed by nonprincipal higher
rank and scalable signed atlas boundaries.  The pre-capstone inventory accounts
for all 120 documents and 118 earlier receipts without replay.
"""),
  4911:("theory138-full-assurance.md","Theory 138 full campaign assurance",r"""
The capstone checks all 119 prior Theory-138 receipts, all 120 Work documents,
the standalone 74-check reconstruction, warning-free 143-statement Lean core,
32 hostile controls, 96 prospective hashes, eight heldouts, proof-only grammar
hash, atlas content hash, resolved incidence, and disposable SQLite parity.
All pass without historical replay.  Theory 138 closes with a reconstructive
fold calculus, typed spectral cartography, and a stronger shared discrete-Lie
carrier, not a canonical global spectrum or a proof of classic Hodge.
"""),
}
DOCUMENTS={work:row[0] for work,row in ENTRIES.items()}
SLUGS={work:"Theory138-"+path[10:-3] for work,path in DOCUMENTS.items()}

GRAMMAR_PARENT="atlas-deltas/theory137/grammar-manifest.json"
ATLAS_PARENT="atlas-deltas/theory137/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory138"
ATLAS_DIRECTORY=DIRECTORY/"atlas"
GRAMMAR_WORKS=range(4792,4907)
ATLAS_WORKS=range(4792,4908)

STEP_NAMES=(
 "governance-baseline","typed-fold-inventory","fold-algebra","fold-controls",
 "Schottky-chart-fold","relative-fold-totalization","scalar-spectra","Hodge-spectra",
 "sheaf-connection","hypergraph-incidence","p-curvature-magnetic","persistent-spectra",
 "prospective-validation","spectral-reflection","Schottky-tangent","rational-deformation",
 "higher-rank-lift","Anosov-guards","nonunitary-transfer","Selberg-normalization",
 "regular-solid-duality","spectral-surprise","assurance","integration",
)
PHASES=tuple((4792+5*i,4796+5*i,name) for i,name in enumerate(STEP_NAMES))

GUARDS=[
 "carrier, coefficient category, topology, rank, arity, orientation, action, fold stage, and authority retained",
 "a typed fold consists of quotient, fibre, attachment, affected incidence, and optional section",
 "raw graph, cellular Hodge, sheaf, hypergraph, nonlinear, curvature, magnetic, and persistent observers remain distinct",
 "unsigned global higher incidence is not a cellular boundary",
 "spectral ranking and heldout detection are visibility, never proof authority",
 "real, integral, 2-adic, analytic, continuous, profinite, and solid receivers remain separated",
 "principal Sym2 Anosov transport is not nonprincipal higher-rank rigidity",
 "a Fredholm determinant need not reconstruct a Jordan extension or a full trace formula",
 "coinduced functions, regular measures, coefficient concentration, finite cd, CM, and duality remain distinct",
 "selected Schottky and Fermat carriers do not imply general lattices, perfectoid comparison, or classic Hodge",
]

PROMOTIONS=(
 ("TypedPresentationFold",("Theory137GlobalRelationAtlas",),"TypedFoldWithFibre",4801,"native-exact"),
 ("ComposeNestedRelativeFolds",("TypedFoldWithFibre","TypedFoldWithFibre"),"CompositeFoldExactSequence",4811,"native-exact"),
 ("BuildSignedHodgeChart",("BoundaryReadyTypedChart",),"CellularHodgePortfolio",4831,"native-exact"),
 ("PushSheafThroughFold",("TypedFoldWithFibre","CellularSheaf"),"FibreRetainingSheafPushforward",4841,"native-exact"),
 ("RetainHyperedgeCointerface",("MultiInputOperation","RankSkipIncidence"),"CointerfacePreservingHypergraph",4841,"native-exact"),
 ("RouteMultispectralCandidates",("TypedFoldWithFibre","SpectralObserverPortfolio"),"GuardedVisibilityCandidates",4861,"heuristic-nonproof"),
 ("DeformSchottkyAcrossPlaces",("IntegralTrace47Pair",),"TwoPlaceRationalSchottkyFamily",4871,"native-exact"),
 ("LiftPrincipalSymmetricSquare",("TwoPlaceRationalSchottkyFamily",),"PrincipalSym2FlagFamily",4881,"native-and-source-bounded"),
 ("BuildNonunitarySchottkyTransfer",("SchottkyBergmanReceiver","FiniteNonunitaryCoefficient"),"NonunitaryTraceClassTransfer",4891,"native-and-source-bounded"),
 ("NormalizeSelbergRuelle",("TwistedPrimitiveFredholmProduct",),"SelbergRuelleShiftIdentity",4891,"native-exact-scoped"),
 ("ReliftRegularIwasawaByShapiro",("OpenSchottkyDuality","FiniteIndexFrobeniusPairing"),"AmbientRegularDegree3Concentration",4901,"native-and-source-bounded"),
 ("SeparateConcentrationFromDuality",("AmbientRegularDegree3Concentration","AmbientC2Obstruction"),"RegularIwasawaBifurcation",4901,"native-and-source-bounded"),
)

OPEN_RULES=(
 ("OrientGlobalHigherIncidence",("GlobalRelationAtlas",),"GlobalBoundaryComplex","signed coefficients and d-squared-zero proof"),
 ("ProveSpectralStabilityLocalization",("TypedSpectralPortfolio",),"StableLocalizedSpectralChart","perturbation and scaling theorem"),
 ("ConstructNonprincipalHigherRank",("TwoPlaceSchottkyFamily",),"NonprincipalHigherRankFamily","actual representation and domination proof"),
 ("RecoverJordanByCotrace",("NonunitaryTransfer","JordanResidual"),"ExtensionFaithfulOperatorInvariant","cotrace or derived determinant"),
 ("ResolveGeneralCompletedCohomology",("CompletedCoefficientClass",),"GeneralSolidCohomology","coefficient-class resolution"),
 ("ComparePerfectoidSolidTensor",("RegularIwasawaSolidCoefficient","PerfectoidPort"),"PerfectoidSolidComparison","derived tensor versus v-totalization"),
 ("ReconstructGeneralLatticeProfinite",("ArithmeticLattice",),"TwoPlaceReconstruction","class-level comparison theorem"),
 ("CloseClassicHodgeGates",("TargetChowDetector","Regulator","FilteredComparison"),"ClassicHodgeConjecture","arbitrary cycles, descent, and universality"),
)


def work_title(work):
    first=(ROOT/f"work-{work}.md").read_text().splitlines()[0]
    return re.sub(r"^# Work \d+ -- ","",first)


def receipts(works):
    wanted=set(works); result={}
    for path in sorted((ROOT/"evidence").glob("*.json")):
        try: row=json.loads(path.read_text())
        except Exception: continue
        work=row.get("work")
        if work in wanted and row.get("failures")==0:
            if work in result: raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work]=path
    return result


def grammar_rows():
    evidence=receipts(GRAMMAR_WORKS); rows=[]
    for work in GRAMMAR_WORKS:
        phase=STEP_NAMES[(work-4792)//5]
        visibility_only=4852<=work<=4861
        rows.append({"name":f"T138RecordWork{work}","arity":1,
          "input_sorts":["Theory137GlobalRelationAtlas" if work==4792 else f"Theory138Work{work-1}"],
          "output_sort":f"Theory138Work{work}","guards":GUARDS+[f"Work {work} declared scope retained"],
          "guard":", ".join(GUARDS+[f"Work {work} declared scope retained"]),
          "lane":f"theory138-{phase}",
          "status":"heuristic-visibility-nonexecuting" if visibility_only else "receipt-backed-construction",
          "semantic_executable":False,"rank_effect":"records one scoped Work object",
          "residual":"a receipt constructor is not itself a semantic rewrite",
          "evidence":str(evidence[work].relative_to(ROOT)),"extra_evidence":[],
          "work":work,"title":work_title(work)})
    for name,inputs,output,work,status in PROMOTIONS:
        semantic=status!="heuristic-nonproof"
        rows.append({"name":f"T138{name}","arity":len(inputs),"input_sorts":list(inputs),
          "output_sort":output,"guards":GUARDS,"guard":", ".join(GUARDS),
          "lane":"theory138-proof-promotion" if semantic else "theory138-search-visibility",
          "status":status,"semantic_executable":semantic,
          "rank_effect":"adds a proved typed relation" if semantic else "adds a nonexecuting visibility route",
          "residual":"valid only under the cited Work guards",
          "evidence":str(evidence[work].relative_to(ROOT)),"extra_evidence":[],
          "work":work,"title":name})
    assurance=str(evidence[4906].relative_to(ROOT))
    for name,inputs,output,missing in OPEN_RULES:
        rows.append({"name":f"T138Open{name}","arity":len(inputs),"input_sorts":list(inputs),
          "output_sort":output,"guards":GUARDS+["external checker absent"],
          "guard":", ".join(GUARDS+["external checker absent"]),
          "lane":"theory138-successor-frontier","status":"open-candidate-no-filler",
          "semantic_executable":False,"rank_effect":"retains an unresolved typed adapter",
          "residual":missing,"evidence":assurance,"extra_evidence":[],"work":4906,"title":name})
    return rows


def write_grammar(write=False):
    parent,rows=reconstruct_grammar(GRAMMAR_PARENT),grammar_rows()
    for offset,row in enumerate(rows): row["id"]=f"P{len(parent)+offset+1}"
    DIRECTORY.mkdir(parents=True,exist_ok=True); path=DIRECTORY/"grammar.jsonl"
    raw="".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":GRAMMAR_PARENT,
      "parent_manifest_sha256":digest_file(ROOT/GRAMMAR_PARENT),"parent_length":len(parent),
      "parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),
      "delta_sha256":hashlib.sha256(raw.encode()).hexdigest(),"delta_length":len(rows),
      "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    manifest_path=DIRECTORY/"grammar-manifest.json"
    if write:
        path.write_text(raw);manifest_path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,rows,manifest,manifest_path


def jsonl_rows(filename):
    return [json.loads(line) for line in (ROOT/filename).read_text().splitlines() if line]


def residuals():
    values=(
      ("global-signed-boundary","GlobalRelationAtlas","CellularHodge","orient arbitrary higher incidence"),
      ("spectral-stability","TypedSpectralPortfolio","LocalizedStableSpectrum","prove perturbation and scaling bounds"),
      ("fold-metric-transport","TypedFoldWithFibre","MetricResidual","quantify distortion outside exact/equitable folds"),
      ("nonprincipal-higher-rank","PrincipalSym2Family","HigherRankRigidity","construct a nonprincipal receiver"),
      ("Jordan-cotrace","NonunitaryTransfer","ExtensionFaithfulInvariant","retain off-diagonal extension data"),
      ("general-completed-cohomology","RegularAndCoinducedCoefficients","SolidCohomologyClass","resolve other coefficient classes"),
      ("Hecke-Bockstein","RegularMod2TopClass","NonzeroHeckeConnectingClass","find a coefficient with nonzero connecting map"),
      ("perfectoid-solid","RegularIwasawaCoefficient","PerfectoidComparison","compare completed tensor and v-totalization"),
      ("general-lattice","SelectedTrace47Carrier","LatticeReconstruction","generalize the two-place construction"),
      ("operator-padic-transfer","OpenSchottkyClosure","LocallyAnalyticTransfer","construct a p-adic analytic operator"),
      ("target-Chow-regulator","SelectedFermatPrecycle","NonzeroMotivicClass","descent and evaluated regulator pairing"),
      ("classic-Hodge","SelectedBenchmark","UniversalHodgeTheorem","arbitrary cycles, globalization, and universality"),
    )
    return [{"id":f"T138-OPEN-{i:02d}","carrier":carrier,"observer":observer,
             "kernel":name,"zero_means":missing,"status":"open-frontier","guards":GUARDS}
            for i,(name,carrier,observer,missing) in enumerate(values,1)]


def semantic_graph():
    nodes=[
      {"id":"t138-fold-source","rank":2,"lineage":"Theory138-fold","status":"native","carrier":"typed source presentation"},
      {"id":"t138-fold-quotient","rank":2,"lineage":"Theory138-fold","status":"native-lossy-shadow","carrier":"typed quotient"},
      {"id":"t138-fold-fibre","rank":2,"lineage":"Theory138-fold","status":"native-retained","carrier":"kernel/fibre and affected incidence"},
      {"id":"t138-fold-relift","rank":3,"lineage":"Theory138-fold","status":"native-reconstructive","carrier":"quotient plus fibre, attachment, section"},
      {"id":"t138-spectral-portfolio","rank":2,"lineage":"Theory138-spectral","status":"heuristic-observer-family","carrier":"typed noncanonical observer portfolio"},
    ]
    for observer in ("scalar","Hodge","sheaf","hypergraph","nonlinear-p","curvature","magnetic","persistent"):
        nodes.append({"id":f"t138-observer-{observer}","rank":1,"lineage":"Theory138-spectral",
                      "status":"finite-observer-search-only","carrier":observer})
    nodes.extend([
      {"id":"t138-integral-pair","rank":1,"lineage":"Theory138-discrete-Lie","status":"native","carrier":"trace-47 integral pair"},
      {"id":"t138-Schottky-family","rank":2,"lineage":"Theory138-discrete-Lie","status":"native","carrier":"rational two-place family"},
      {"id":"t138-Sym2-family","rank":3,"lineage":"Theory138-discrete-Lie","status":"native-source-bounded","carrier":"principal full-flag lift"},
      {"id":"t138-nonunitary-transfer","rank":3,"lineage":"Theory138-transfer","status":"native-source-bounded","carrier":"rank-two Jordan coefficient transfer"},
      {"id":"t138-coinduced-cylinder","rank":1,"lineage":"Theory138-solid","status":"inherited-native","carrier":"continuous function coefficient"},
      {"id":"t138-regular-Iwasawa","rank":1,"lineage":"Theory138-solid","status":"native","carrier":"completed regular measure coefficient"},
      {"id":"t138-open-P-duality","rank":3,"lineage":"Theory138-solid","status":"source-bounded","carrier":"open trace-47 closure"},
      {"id":"t138-ambient-concentration","rank":3,"lineage":"Theory138-solid","status":"native-source-bounded","carrier":"SL2(Z2) regular cohomology"},
      {"id":"t138-ambient-cd-obstruction","rank":4,"lineage":"Theory138-solid","status":"native-negative","carrier":"central C2 periodic cohomology"},
    ])
    edges=[
      ("t138-se-fold-quotient","t138-fold-source","t138-fold-quotient","typed-quotient",True),
      ("t138-se-fold-fibre","t138-fold-source","t138-fold-fibre","kernel-fibre",False),
      ("t138-se-fold-section","t138-fold-quotient","t138-fold-relift","section-relift",False),
      ("t138-se-fold-total","t138-fold-fibre","t138-fold-relift","relative-totalization",False),
    ]
    edges.extend((f"t138-se-observer-{observer}","t138-spectral-portfolio",f"t138-observer-{observer}","spectral-observer",True)
                 for observer in ("scalar","Hodge","sheaf","hypergraph","nonlinear-p","curvature","magnetic","persistent"))
    edges.extend([
      ("t138-se-pair-family","t138-integral-pair","t138-Schottky-family","rational-deformation",False),
      ("t138-se-family-Sym2","t138-Schottky-family","t138-Sym2-family","principal-functor",False),
      ("t138-se-family-transfer","t138-Schottky-family","t138-nonunitary-transfer","coefficient-transfer",False),
      ("t138-se-functions-regular","t138-coinduced-cylinder","t138-regular-Iwasawa","coefficient-separator",True),
      ("t138-se-regular-P","t138-regular-Iwasawa","t138-open-P-duality","open-subgroup-duality",False),
      ("t138-se-P-ambient","t138-open-P-duality","t138-ambient-concentration","Frobenius-Shapiro",False),
      ("t138-se-ambient-obstruction","t138-ambient-concentration","t138-ambient-cd-obstruction","duality-separator",False),
    ])
    edge_rows=[{"id":identifier,"source":source,"target":target,"kind":kind,
                "strength":"typed-native-source-bounded-as-labelled","lossy":lossy,
                "open_frontier":False,"reflects":kind in ("spectral-observer","duality-separator"),
                "guards":GUARDS,"evidence":"evidence/Theory138-assurance-theorem-v1.json"}
               for identifier,source,target,kind,lossy in edges]
    return nodes,edge_rows


def sidecars():
    result=[]
    files=(("theory138-heldout-results.jsonl","prospective-or-spectral-heldout"),
           ("theory138-spectral-candidates.jsonl","spectral-candidate"),
           ("theory138-spectral-heldouts.jsonl","spectral-heldout-contract"))
    for filename,role in files:
        for index,row in enumerate(jsonl_rows(filename)):
            result.append({"id":f"ATLAS:T138:{role}:{index:04d}","role":role,
              "status":row.get("status",row.get("authority","visible")),
              "authority":row.get("authority","heuristic-visibility-only"),"payload":row})
    for index,(name,row) in enumerate(sorted(load("theory138-hostile-results.json").items())):
        result.append({"id":f"ATLAS:T138:hostile:{index:03d}","role":"hostile falsifier",
          "status":"passing-negative-control","authority":row["authority"],"payload":{"name":name,**row}})
    formal=load("evidence/Theory138-formal-core-v1.json")
    for index,name in enumerate(formal["formal_statements"]):
        result.append({"id":f"ATLAS:T138:lean:{index:03d}","role":"formal statement",
          "status":"Lean-warning-free","authority":"formal-scoped","payload":{"name":name}})
    independent=load("theory138-independent-reconstruction.json")
    for index,(name,passed) in enumerate(sorted(independent["checks"].items())):
        result.append({"id":f"ATLAS:T138:independent:{index:03d}","role":"independent reconstruction",
          "status":"passing" if passed else "failed","authority":"independent-finite",
          "payload":{"name":name,"passed":passed}})
    for filename in sorted(ROOT.glob("theory138-*-panel.json")):
        result.append({"id":f"ATLAS:T138:panel:{filename.stem}","role":"native laboratory panel",
          "status":"stored-current-state","authority":"native-or-source-bounded-as-labelled",
          "payload":{"path":filename.name,"sha256":hashlib.sha256(filename.read_bytes()).hexdigest()}})
    return result


def additions():
    evidence=receipts(ATLAS_WORKS)
    step_by_work={work:name for first,last,name in PHASES for work in range(first,last+1)}
    semantic_nodes,semantic_edges=semantic_graph()
    nodes=[{"id":"t138-theory","rank":33,"lineage":"Theory138",
      "status":"native-source-independent-formal-negative-and-heuristic-scoped",
      "carrier":"typed folds, spectral portfolio, two-place deformation, principal higher rank, nonunitary transfer, and regular Iwasawa bifurcation"},*semantic_nodes]
    edges=[{"id":"t138-e-parent","source":"t137-theory","target":"t138-theory",
      "kind":"guarded-theory-refinement","strength":"native-source-independent-formal-scoped",
      "lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,
      "evidence":"evidence/Theory138-assurance-theorem-v1.json"},*semantic_edges]
    routes=[]
    for work in ATLAS_WORKS:
        receipt=str(evidence[work].relative_to(ROOT))
        nodes.append({"id":f"t138-work-{work}","rank":1,"lineage":step_by_work[work],
                      "status":"evidence-backed","carrier":work_title(work)})
        edges.append({"id":f"t138-e-work-{work}","source":"t138-theory","target":f"t138-work-{work}",
                      "kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,
                      "open_frontier":False,"reflects":False,"guards":["scope retained","authority retained"],
                      "evidence":receipt})
        routes.append({"id":f"T138-WORK-{work}","role":"campaign receipt","status":"evidence-backed",
                       "evidence":receipt,"works":[work],"authority":"receipt-backed at declared scope"})
    cells=[]
    for first,last,name in PHASES:
        available=[work for work in range(first,last+1) if work in ATLAS_WORKS]
        if available:
            cells.append({"id":f"t138-h-phase-{name}","name":f"Theory138 {name} step coherence",
                          "rank":3,"status":"proved-scoped",
                          "incidence":[f"t138-e-work-{work}" for work in available]})
    bridge_incidence=(
      ("fold-reconstruction",("t138-se-fold-quotient","t138-se-fold-fibre","t138-se-fold-section","t138-se-fold-total")),
      ("multispectral-portfolio",tuple(f"t138-se-observer-{x}" for x in ("scalar","Hodge","sheaf","hypergraph","nonlinear-p","curvature","magnetic","persistent"))),
      ("two-place-deformation",("t138-se-pair-family",)),
      ("principal-higher-rank",("t138-se-pair-family","t138-se-family-Sym2")),
      ("nonunitary-transfer",("t138-se-pair-family","t138-se-family-transfer")),
      ("coefficient-bifurcation",("t138-se-functions-regular","t138-se-regular-P")),
      ("regular-relift",("t138-se-regular-P","t138-se-P-ambient")),
      ("concentration-without-duality",("t138-se-P-ambient","t138-se-ambient-obstruction")),
    )
    cells.extend({"id":f"t138-h-bridge-{i:02d}","name":name,"rank":4,
                  "status":"proved-native-source-or-observer-scoped","incidence":list(incidence)}
                 for i,(name,incidence) in enumerate(bridge_incidence,1))
    routes.extend(sidecars())
    for name,inputs,output,work,status in PROMOTIONS:
        routes.append({"id":f"T138-PROMOTION-{name}","role":"proof-only grammar promotion",
                       "status":status,"evidence":str(evidence[work].relative_to(ROOT)),
                       "route":[*inputs,output],"authority":"semantic-executable" if status!="heuristic-nonproof" else "visibility-only"})
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,
            "residual_signatures":residuals()}


def write_atlas(write=False):
    parent,new=reconstruct(ATLAS_PARENT),additions()
    overlay={key:value for key,value in parent.items() if key not in new}
    counts={key:len(parent[key])+len(value) for key,value in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory138-global-relation-atlas/v1",
      "work":4908,"parent":ATLAS_PARENT,"grammar":"atlas-deltas/theory138/grammar-manifest.json",
      "global_counts":counts,"new_counts":{key:len(value) for key,value in new.items()},
      "global_frontiers":list(parent.get("global_frontiers",[]))+[row["id"] for row in new["residual_signatures"]],
      "resolved_parent_frontiers":[],
      "partially_resolved_parent_frontiers":["T137-OPEN-05","T137-OPEN-08","T137-OPEN-09","T137-OPEN-10"],
      "aggregate_theorem":"typed quotient-plus-fibre folds support a guarded multispectral portfolio; one rational trace-47 family varies real character with constant 2-adic closure, lifts principally to full flags, supports a nonunitary Fredholm product, and separates regular concentration from ambient solid duality",
      "authority":"recursive typed atlas; spectral visibility, source imports, finite proofs, negative separators, and open residuals remain distinct"})
    target=dict(overlay);target.update({key:parent[key]+value for key,value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl"
        raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),
                           "target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":ATLAS_PARENT,
      "parent_manifest_sha256":digest_file(ROOT/ATLAS_PARENT),"parent_semantic_digest":digest_value(parent),
      "collections":collections,"deltas":deltas,"top_level_overlay":overlay,
      "target_semantic_digest":digest_value(target)}
    path=ATLAS_DIRECTORY/"manifest.json"
    if write:path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,path


def sqlite_report(atlas):
    connection=sqlite3.connect(":memory:")
    populate_sqlite(connection,atlas,(ROOT/"apoly/theory110_atlas.sql").read_text())
    counts={table:connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            for table in ("nodes","edges","higher_cells","routes","residual_signatures")}
    queries={
      "Theory138_nodes":connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't138-%'").fetchone()[0],
      "spectral_nodes":connection.execute("SELECT COUNT(*) FROM nodes WHERE lineage='Theory138-spectral'").fetchone()[0],
      "spectral_observer_edges":connection.execute("SELECT COUNT(*) FROM edges WHERE kind='spectral-observer'").fetchone()[0],
      "fold_edges":connection.execute("SELECT COUNT(*) FROM edges WHERE source LIKE 't138-fold-%'").fetchone()[0],
      "campaign_routes":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T138-WORK-%'").fetchone()[0],
      "open_residuals":connection.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T138-OPEN-%'").fetchone()[0],
      "unresolved_incidence":connection.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0],
    }
    digest=connection.execute("SELECT value FROM atlas_meta WHERE key='semantic_digest'").fetchone()[0]
    connection.close();return {"counts":counts,"queries":queries,"semantic_digest":digest,"file_created":False}


def campaign_inventory(prior_last):
    works=list(range(4792,4912)); docs=[]
    for work in works:
        path=ROOT/f"work-{work}.md"
        docs.append({"work":work,"work_file":path.name,"exists":path.exists(),
                     "header_exact":path.exists() and path.read_text().startswith(f"# Work {work} -- ")})
    prior=receipts(range(4792,prior_last+1))
    return {"planned_range":[4792,4911],"planned_count":len(works),"work_files":docs,
            "all_work_files":all(row["exists"] and row["header_exact"] for row in docs),
            "prior_receipt_range":[4792,prior_last],"prior_receipts":len(prior),
            "prior_all_passing":len(prior)==prior_last-4792+1,"historical_replays":0}


def run(work,write=False):
    if work==4907:
        parent,rows,manifest,path=write_grammar(write)
        grammar=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
        promotions=[row for row in rows if row["name"].startswith("T138") and row["name"][4:] in {x[0] for x in PROMOTIONS}]
        semantic=[row for row in promotions if row["semantic_executable"]]
        visibility=[row for row in promotions if not row["semantic_executable"]]
        opens=[row for row in rows if row["status"]=="open-candidate-no-filler"]
        extras={"parent3712":len(parent)==3712,"work_rules115":len([r for r in rows if r["name"].startswith("T138RecordWork")])==115,
          "promotions12":len(promotions)==12,"semantic11":len(semantic)==11,"visibility1":len(visibility)==1,
          "open8":len(opens)==8,"target3847":len(grammar)==3847,
          "reconstructs":grammar==parent+rows and digest_value(grammar)==manifest["target_digest"],
          "parent_immutable":grammar[:len(parent)]==parent,
          "all_promotion_evidence":all((ROOT/row["evidence"]).exists() and load(row["evidence"])["failures"]==0 for row in promotions),
          "heuristic_not_executable":all(not row["semantic_executable"] for row in visibility+opens)}
        body={"document":DOCUMENTS[work],"grammar_manifest":str(path.relative_to(ROOT)),
              "grammar_counts":{"parent":len(parent),"delta":len(rows),"target":len(grammar)},
              "authority":"append-only proof-only grammar integration without historical replay"}
    elif work==4908:
        parent,target,new,manifest,path=write_atlas(write)
        atlas=reconstruct(str(path.relative_to(ROOT))) if write else target
        edge_ids={row["id"] for row in atlas["edges"]};report=sqlite_report(atlas)
        expected={"nodes":len(atlas["nodes"]),"edges":len(atlas["edges"]),"higher_cells":len(atlas["higher_cells"]),
                  "routes":len(atlas["proof_routes"]),"residual_signatures":len(atlas["residual_signatures"])}
        extras={"reconstructs":atlas==target and digest_value(atlas)==manifest["target_semantic_digest"],
          "parent_immutable":all(atlas[key][:len(parent[key])]==parent[key] for key in new),
          "incidence_resolves":all(edge in edge_ids for cell in new["higher_cells"] for edge in cell["incidence"]),
          "SQLite_exact":report["counts"]==expected and report["semantic_digest"]==digest_value(atlas),
          "eight_spectral_nodes":report["queries"]["spectral_observer_edges"]==8,
          "twelve_residuals":report["queries"]["open_residuals"]==12,
          "no_unresolved":report["queries"]["unresolved_incidence"]==0,
          "no_SQLite_file":not (ROOT/"atlas.sqlite").exists(),
          "grammar3847":len(reconstruct_grammar("atlas-deltas/theory138/grammar-manifest.json"))==3847}
        body={"document":DOCUMENTS[work],"atlas_manifest":str(path.relative_to(ROOT)),
              "atlas_counts":expected,"atlas_new_counts":{key:len(value) for key,value in new.items()},
              "SQLite_report":report,"authority":"append-only canonical atlas with disposable SQLite reconstruction"}
    elif work==4909:
        typed,roadmap=flat("typed-complex.md"),flat("global-relation-complex-roadmap.md")
        extras={"typed_status":"through Theory 138" in typed,"typed_section":"## Theory 138 --" in typed,
          "roadmap_status":"through Theory 138" in roadmap,"roadmap_section":"## Theory 138 --" in roadmap,
          "six_lanes":all(token in typed for token in ("quotient-plus-fibre","Hodge","hypergraph","Schottky","Jordan","Iwasawa")),
          "stops":all(token in roadmap.lower() for token in ("global signed boundary","nonprincipal","perfectoid","classic hodge"))}
        body={"document":DOCUMENTS[work],"updated":["typed-complex.md","global-relation-complex-roadmap.md"],
              "authority":"cumulative integration with explicit open gates"}
    elif work==4910:
        synthesis=flat("theory-138.md");frontier=(ROOT/"theory138-successor-frontier.md").read_text()
        sections=re.findall(r"## Theorem 138\.[A-L]",synthesis);ranks=re.findall(r"^## \d+\. ",frontier,re.MULTILINE)
        inventory=campaign_inventory(4909)
        if write:(ROOT/"theory138-campaign-inventory.json").write_text(json.dumps(inventory,sort_keys=True,indent=2)+"\n")
        extras={"twelve_theorems":len(sections)==12,"unique":len(sections)==len(set(sections)),
          "five_lanes":all(token in synthesis.lower() for token in ("fold","spectral","schottky","nonunitary","iwasawa")),
          "stops":all(token in synthesis.lower() for token in ("does not prove the classic hodge conjecture","nonprincipal","perfectoid")),
          "frontier_twelve":len(ranks)==12,"planned120":inventory["planned_count"]==120,
          "all_documents":inventory["all_work_files"],"prior118":inventory["prior_receipts"]==118 and inventory["prior_all_passing"],
          "no_replays":inventory["historical_replays"]==0}
        body={"document":DOCUMENTS[work],"synthesis":"theory-138.md","successor_frontier":"theory138-successor-frontier.md",
              "inventory":"theory138-campaign-inventory.json","authority":"twelve scoped grouped theorems and ranked residual frontier"}
    else:
        inventory=campaign_inventory(4910);independent=serial(independent_compute());formal=run_lean()
        hostiles=hostile_results();answers,heldouts=prospective_results()
        grammar=reconstruct_grammar("atlas-deltas/theory138/grammar-manifest.json")
        atlas=reconstruct("atlas-deltas/theory138/atlas/manifest.json");report=sqlite_report(atlas)
        expected={"nodes":len(atlas["nodes"]),"edges":len(atlas["edges"]),"higher_cells":len(atlas["higher_cells"]),
                  "routes":len(atlas["proof_routes"]),"residual_signatures":len(atlas["residual_signatures"])}
        capstone={"inventory":inventory,"independent":{"checks":independent["check_count"],"failures":independent["failures"]},
          "Lean":{"returncode":formal.returncode,"stdout":formal.stdout,"stderr":formal.stderr},
          "hostiles":len(hostiles),"hostiles_all_rejected":all(row["rejected"] for row in hostiles.values()),
          "prospective":len(answers),"prospective_all_hashes":all(row["mask_integrity"] for row in answers),
          "spectral_heldouts":len(heldouts),"spectral_heldouts_all_detected":all(row["detected"] for row in heldouts),
          "grammar":len(grammar),"atlas_counts":expected,"SQLite_report":report,
          "spectral_completeness":False,"classic_Hodge":False,"perfectoid_comparison":False,
          "historical_replays":0}
        if write:(ROOT/"theory138-capstone.json").write_text(json.dumps(capstone,sort_keys=True,indent=2)+"\n")
        extras={"prior119":inventory["prior_receipts"]==119 and inventory["prior_all_passing"],
          "planned120":inventory["planned_count"]==120 and inventory["all_work_files"],
          "independent":independent["failures"]==0 and independent["check_count"]==74,
          "Lean":formal.returncode==0 and not formal.stdout and not formal.stderr,
          "hostile32":len(hostiles)==32 and capstone["hostiles_all_rejected"],
          "prospective96":len(answers)==96 and capstone["prospective_all_hashes"],
          "heldout8":len(heldouts)==8 and capstone["spectral_heldouts_all_detected"],
          "grammar3847":len(grammar)==3847,"atlas_SQLite":report["counts"]==expected and report["queries"]["unresolved_incidence"]==0,
          "no_replays":capstone["historical_replays"]==0,
          "scope_open":not capstone["spectral_completeness"] and not capstone["classic_Hodge"] and not capstone["perfectoid_comparison"]}
        body={"document":DOCUMENTS[work],"capstone":"theory138-capstone.json","summary":capstone,
              "authority":"full current-state independent, formal, prospective, storage, and scope assurance"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**extras},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
