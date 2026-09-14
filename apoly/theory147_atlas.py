#!/usr/bin/env python3
"""Append-only grammar, atlas, and SQLite integration, Works 6296--6297."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory147_common import ROOT, emit, materialize, phase_common


ENTRIES = {
 6296: ("theory147-atlas-grammar-delta.md", "Theory 147 atlas and grammar delta", r"""
Theory 147 is appended as a content-addressed delta over Theory 146.  The
grammar records 194 completed Work receipts, 62 typed results and separators,
12 reflective schemas, and 12 open constructions.  The atlas retains native
proof routes, exact and near reflective witnesses, prospective and hostile
outcomes, independent checks, formal shadows, higher coherences, and typed
residuals.  Search visibility and mathematical authority remain separate.
"""),
 6297: ("theory147-SQLite-projection-parity.md", "Theory 147 SQLite projection parity", r"""
The recursively reconstructed JSONL atlas and its disposable in-memory SQLite
projection have exactly equal collection counts and semantic digest.  Indexed
queries recover every Theory 147 Work, result, search witness, negative
control, independent check, formal theorem, and open residual.  JSONL remains
the append-only source of truth; SQLite is the default query adapter.
"""),
}
SLUGS = {w: "Theory147-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PARENT_GRAMMAR = "atlas-deltas/theory146/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory146/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory147"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PANEL = ROOT / "theory147-atlas-integration-panel.json"

PHASES = (
 ("governance",6102,6111), ("geometric-Hodge",6112,6141),
 ("observer-defect",6142,6171), ("Kahler-polar",6172,6191),
 ("spectral-bimodule",6192,6206), ("equipment",6207,6231),
 ("interaction-Strassen",6232,6261), ("discrete-Lie",6262,6281),
 ("reflection",6282,6291), ("assurance",6292,6295),
)

# name, lineage, status, supporting Work, carrier, typed features
RESULTS = (
 ("ToricMilnorK2Symbols","Hodge-K2","native-exact",6117,"Milnor symbols on seven toric edges",("K2","toric-divisor","valuation")),
 ("VerticalTameResponse","Hodge-K2","native-exact",6118,"vertical tame symbols recover the cyclotomic response",("tame-boundary","cyclotomic","response")),
 ("HorizontalTameResidual","Hodge-K2","native-obstruction",6119,"reciprocity forces a nonzero horizontal boundary",("K2","horizontal-residual","reciprocity")),
 ("TameReciprocitySquare","Hodge-K2","native-exact",6120,"vertical and horizontal boundary close",("boundary-square-zero","Gersten","K2")),
 ("LocalizationGysinAdapter","Hodge-K2","typed-scoped",6125,"relative K2 boundary to degree-three Deligne target",("localization","Gysin","relative-cycle")),
 ("RankSixCyclotomicReceiver","Hodge-PL","native-exact",6133,"six-dimensional integral C7 module",("cyclotomic-rank6","C7-action","integral")),
 ("CyclotomicSymplecticForm","Hodge-PL","native-exact",6134,"unimodular invariant alternating form",("symplectic","monodromy","C7-action")),
 ("CoupledTripleA2Chart","Hodge-PL","typed-construction",6136,"three symplectic planes realize rank six",("A2","rank6","object-per-dimension")),
 ("GeometricHodgeTriangle","Hodge","partial-sharp",6140,"relative K2 and rank-six receiver with missing absolute cap",("Hodge","K2","vanishing","residual")),
 ("ObserverDefectBikernel","observer","native-exact",6142,"Gamma_E(a,b)=E(a*b)-E(a)*E(b)",("observer","bikernel","multiplicativity-defect")),
 ("StinespringGramFactor","observer","native-exact",6144,"UCP defect is a positive Gram kernel",("Stinespring","positive-defect","Gram")),
 ("CompressionLeakageFactor","observer","native-exact",6146,"corner defect factors through the complement",("compression","leakage","factorization")),
 ("ObservedCurvatureIdentity","observer","native-exact",6148,"output commutator is a difference of two positive defects",("curvature","positive-defect","observer")),
 ("MultiplicativeDomainGate","observer","native-criterion",6153,"two diagonal defects characterize multiplicative-domain membership",("multiplicative-domain","guard","observer")),
 ("DefectCompositionCocycle","observer","native-exact",6155,"defect of a composite splits functorially",("composition-cocycle","observer","fold")),
 ("NestedCompressionSplitting","observer","native-exact",6156,"nested observers retain shell defects",("nested-fold","relative-observer","positive-defect")),
 ("NoncommutativeTotalVariance","observer","native-exact",6158,"conditional variance is additive over observer towers",("variance","positive-defect","composition")),
 ("SchurSelfEnergyResidual","observer","native-exact",6164,"Schur correction is a complementary residual",("Schur","resolvent","residual")),
 ("DefectCotrace","observer","typed-construction",6167,"observer defect has a dual backward port",("cotrace","reverse-mode","observer")),
 ("AnalyticPolarDomain","Kahler","analytic-scoped",6174,"invertible coefficient matrices admit a local polar chart",("polar","analytic-domain","guard")),
 ("PolarSylvesterJet","Kahler","native-exact",6175,"mass and phase jets solve a Sylvester equation",("polar","jet","Sylvester")),
 ("PolarMassPhaseFactorization","Kahler","native-exact",6180,"positive mass and unitary phase jointly recover the input",("factorization","mass","phase")),
 ("PolarCurvatureFactor","Kahler-observer","native-exact",6181,"nonnormal curvature factors through polar mass",("polar","curvature","observer-defect")),
 ("LeakagePolarAdapter","Kahler-observer","native-exact",6182,"compression leakage transports to polar curvature",("leakage","polar","adapter")),
 ("ExactPhaseHessian","Kahler","native-exact",6184,"shear fixture has positive phase Hessian one quarter",("Hessian","metric","polar")),
 ("CertifiedPolarTube","Kahler","analytic-certified",6185,"explicit coercive neighborhood for the shear fixture",("coercivity","interval-bound","metric")),
 ("CoupledHessianSeparator","Kahler","open-separator",6189,"numerical coupled Hessian lacks a uniform remainder proof",("Hessian","numeric","certificate-residual")),
 ("TwoAxisBimoduleTriple","spectral","analytic-scoped",6192,"M2 circle left-right bimodule model",("spectral-triple","bimodule","two-axis")),
 ("SpectralOrderFirstReality","spectral","native-exact",6195,"order-zero, first-order, and reality signs",("order-zero","first-order","reality")),
 ("SpectralLipschitzKernel","spectral","native-exact",6197,"two Pauli axes force scalar kernel",("Lipschitz-kernel","metric","spectral")),
 ("FiberFrameLaplacian","spectral","native-exact",6198,"internal frame spectrum 0,4,4,8",("Laplacian","frame","spectral")),
 ("CorrectedSpectralOrientation","spectral","native-exact",6203,"Morita correction closes and represents identity",("Hochschild-boundary","orientation","boundary-square-zero")),
 ("PoincareMultiplicityFour","spectral","native-obstruction",6204,"integral index matrix has multiplicity four",("Poincare-duality","index","integrality-residual")),
 ("CorrespondenceEquipment","equipment","typed-construction",6207,"objects, vertical arrows, proarrows, and two-cells",("equipment","correspondence","object-per-dimension")),
 ("EquipmentMateCalculus","equipment","native-scoped",6212,"companions and conjoints transport two-cells",("mate","companion","conjoint")),
 ("DerivedBeckChevalleyCell","equipment","native-scoped",6213,"base-change comparison is a typed two-cell",("Beck-Chevalley","base-change","derived")),
 ("TransverseBaseChange","equipment","native-exact",6214,"transverse fixture has zero higher Tor",("transverse","Tor","base-change")),
 ("ExcessSelfIntersection","equipment","native-exact",6215,"self-intersection retains Tor in degree one",("excess","Tor","self-intersection")),
 ("TorBaseChangeResidual","equipment","native-exact",6216,"cone/Tor measures the failed ordinary mate",("derived-cone","Tor","residual")),
 ("ObserverStinespringProarrow","equipment-observer","typed-construction",6224,"UCP observers act by Stinespring correspondences",("observer","Stinespring","proarrow")),
 ("EMLRelationProarrow","equipment-EML","typed-construction",6225,"an EML gate is a guarded analytic relation",("EML","relation","proarrow")),
 ("ETPHomomorphismPromotion","equipment-ETP","typed-construction",6226,"ETP operations lift beyond magma arity",("ETP","multi-operation","homomorphism")),
 ("EquipmentFoldContraction","equipment-fold","native-scoped",6228,"fold composes proarrows while retaining mates",("fold","contraction","equipment")),
 ("NativeUnionFindEGraph","interaction","native-implementation",6235,"congruence-compressed scalar alternatives",("egraph","congruence","search")),
 ("ProofRelevantTypedReducer","interaction","native-implementation",6237,"typed terms retain guards and proof routes",("typed-reducer","proof-path","guard")),
 ("EightRedexCube","interaction","native-exact",6239,"256 terms, 1792 diamonds, and 40320 paths",("interaction-cube","higher-cell","proof-path")),
 ("SearchComplementarity","interaction","matched-scoped",6248,"egraph and typed search agree on eight queries",("search","benchmark","eclass")),
 ("MatmulCoefficientTensor","factorization","native-exact",6250,"2x2 multiplication as a trilinear tensor",("tensor","matmul","factorization")),
 ("StrassenRankSeven","factorization","native-exact",6251,"exact seven-term tensor decomposition",("Strassen","tensor-rank","decomposition")),
 ("ExactPressureResponse","Lie-dynamics","analytic-exact",6262,"two-state pressure chart and entropy response",("pressure","transfer","jet")),
 ("PressureDefectVariance","Lie-observer","native-exact",6268,"positive defect propagated by the Green resolvent",("positive-defect","Green-operator","covariance")),
 ("SurfaceFoxComplex","Lie-surface","native-exact",6269,"genus-two adjoint Fox cochain complex",("Fox-boundary","relative-2cell","boundary-square-zero")),
 ("SurfaceDiscreteHarmonicClass","Lie-surface","native-exact",6274,"closed and coclosed deformation cocycle",("harmonic","cohomology","energy")),
 ("SurfaceRoseFold","Lie-fold","native-exact",6276,"fold loses one unit of marked surface energy",("fold","relative-dimension","metric-residual")),
 ("BoundarySquareAtlas","reflection","promoted-schema",6284,"Gersten, Hochschild, and Fox square-zero instances",("boundary-square-zero","cross-carrier","schema")),
 ("ThreeResidualCalculi","reflection","promoted-schema",6285,"chain, positive, and derived residual laws",("residual-calculus","typed-dispatch","fold")),
 ("DefectGreenProduction","reflection","promoted-scoped",6286,"defect plus resolvent yields integrated response",("positive-defect","Green-operator","response")),
 ("ProofRelevantEClass","reflection","promoted-architecture",6287,"congruence classes with typed higher proof cells",("eclass","proof-path","higher-cell")),
 ("ReflectionAdjudication","reflection","native-after-search",6290,"five promotions and three open cones",("search","adjudication","authority")),
 ("Independent62","assurance","read-free",6293,"62 independent finite checks",("assurance","independent","finite")),
 ("Formal80","assurance","warning-free-Lean",6294,"80 scoped theorem shadows",("assurance","formal","scope")),
 ("ProspectiveHostileClosure","assurance","prospective-negative",6295,"100 outcomes and 112 hostile rejections",("assurance","prospective","negative-control")),
)

SCHEMAS = (
 ("ChainResidual",("boundary-square-zero",),"TypedChainResidual"),
 ("ThreeCarrierBoundary",("Gersten-boundary","Fox-boundary","Hochschild-boundary"),"BoundarySquareAtlas"),
 ("PositiveResidualFold",("positive-defect","composition-cocycle","fold"),"PositiveResidualCocycle"),
 ("DefectGreen",("positive-defect","Green-operator","covariance"),"IntegratedResponse"),
 ("CurvaturePolar",("positive-defect","curvature","polar"),"LeakagePolarAdapter"),
 ("DerivedMate",("proarrow","base-change","Tor"),"DerivedMateResidual"),
 ("RelativeSurface",("Fox-boundary","relative-2cell","harmonic"),"SurfaceHodgeCell"),
 ("ProofEClass",("eclass","typed-guards","diamonds"),"ProofRelevantEClassCell"),
 ("TensorExtraction",("bilinear-tensor","exact-decomposition","cost-model"),"DecompositionExtraction"),
 ("HodgeTriangle",("K2","cyclotomic-rank6","degree4-Hodge","absolute-cap","geometric-C7"),"GeometricHodgeComparison"),
 ("IntegralReconstruction",("orientation","metric-frame","integral-PD"),"IntegralSpectralReconstruction"),
 ("ContinuousSurface",("Fox-boundary","harmonic","continuous-harmonic","Jacobi-Green","convergence"),"FoxCorletteAdapter"),
)

OPEN = (
 ("ConstructAbsoluteHigherChowCap",("ToricMilnorK2Symbols","HorizontalBoundaryKiller"),"AbsoluteHigherChowClass","admissible cap killing the horizontal tame boundary"),
 ("RealizeGeometricFermatC7",("RankSixCyclotomicReceiver","FermatSNCPencil"),"GeometricC7Monodromy","geometric rank-six addressed monodromy"),
 ("ProveClassicHodgeBridge",("AbsoluteHigherChowClass","ForwardChernObserver"),"ClassicHodgeBridge","reverse cycle construction for arbitrary Hodge class"),
 ("DefineSourceKahlerFlow",("PolarMassPhaseFactorization","SourceSuperconnection"),"SourceKahlerFlow","proof that repaired polar flow matches source theory"),
 ("CertifyCoupledHessian",("CoupledHessianSeparator","IntervalRemainder"),"CoupledHessianCertificate","uniform analytic remainder on the coupled fixture"),
 ("NormalizeIntegralSpectralPD",("CorrectedSpectralOrientation","MoritaFundamentalClass"),"IntegralSpectralPD","primitive integral index pairing"),
 ("GeneralizeConnesReconstruction",("TwoAxisBimoduleTriple","ReconstructionAxioms"),"GeneralConnesReconstruction","arbitrary algebra and full reconstruction hypotheses"),
 ("EffectivizeArbitraryUntilts",("CorrespondenceEquipment","PerfectoidUntilts"),"AnalyticUntiltEffectivity","invertible comparison arrows and descent"),
 ("ProveInteractionUniversality",("ProofRelevantEClass","LargeMatchedBenchmarks"),"InteractionUniversality","asymptotic and semantic comparison across grammars"),
 ("CertifyIEEEStrassen",("StrassenRankSeven","FloatingErrorModel"),"IEEEStrassenEquivalence","hardware-specific stable extraction certificate"),
 ("ConstructFoxCorletteAdapter",("SurfaceDiscreteHarmonicClass","ContinuousCorletteJet"),"FoxCorletteComparison","convergence and energy normalization"),
 ("ClassifyDiscreteLieSubgroups",("ExactPressureResponse","DiscreteLocus"),"DiscreteLieClassification","arbitrary subgroup and lattice quantifiers"),
)

GUARDS = ["carrier and interface typed", "coefficient, degree, and relative dimension retained",
          "domain, branch, marking, and orientation retained", "observer, residual, and metric retained",
          "authority and quantifier retained", "search proposes; native proof promotes",
          "no historical replay"]


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def receipts(first=6102, last=6295):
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
    evidence = receipts(); rows = []
    for work in range(6102, 6296):
        rows.append({"name":f"T147RecordWork{work}", "arity":1,
          "input_sorts":["Theory146GlobalRelationAtlas" if work == 6102 else f"Theory147Work{work-1}"],
          "output_sort":f"Theory147Work{work}", "guards":GUARDS+[f"Work {work} scope retained"],
          "guard":", ".join(GUARDS), "lane":f"theory147-{phase(work)}",
          "status":"receipt-backed-construction", "semantic_executable":False,
          "rank_effect":"records one scoped Work", "residual":"receipt is not a semantic rewrite",
          "evidence":str(evidence[work].relative_to(ROOT)), "extra_evidence":[], "work":work, "title":title(work)})
    for name, lineage, status, work, carrier, features in RESULTS:
        rows.append({"name":f"T147{name}", "arity":len(features), "input_sorts":list(features),
          "output_sort":name, "guards":GUARDS, "guard":", ".join(GUARDS), "lane":f"theory147-{lineage}",
          "status":status, "semantic_executable":status.startswith(("native", "analytic", "typed")),
          "rank_effect":"adds one scoped result or separator", "residual":carrier,
          "evidence":str(evidence[work].relative_to(ROOT)), "extra_evidence":[], "work":work, "title":name})
    for name, inputs, output in SCHEMAS:
        rows.append({"name":f"T147{name}", "arity":len(inputs), "input_sorts":list(inputs), "output_sort":output,
          "guards":GUARDS+["native adjudication required"], "guard":", ".join(GUARDS),
          "lane":"theory147-reflection", "status":"heuristic-schema", "semantic_executable":False,
          "rank_effect":"candidate visibility only", "residual":"native comparison map required",
          "evidence":"theory147-reflection-panel.json", "extra_evidence":[], "work":6283, "title":name})
    for name, inputs, output, missing in OPEN:
        rows.append({"name":f"T147Open{name}", "arity":len(inputs), "input_sorts":list(inputs), "output_sort":output,
          "guards":GUARDS+["construction absent"], "guard":", ".join(GUARDS), "lane":"theory147-successor",
          "status":"open-no-filler", "semantic_executable":False, "rank_effect":"retains unresolved adapter",
          "residual":missing, "evidence":str(evidence[6295].relative_to(ROOT)), "extra_evidence":[],
          "work":6295, "title":name})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = grammar_rows()
    for index, row in enumerate(rows): row["id"] = f"P{len(parent)+index+1}"
    DIRECTORY.mkdir(parents=True, exist_ok=True); path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest = {"format_version":2, "kind":"grammar-delta", "parent_manifest":PARENT_GRAMMAR,
      "parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR), "parent_length":len(parent),
      "parent_target_digest":digest_value(parent), "delta_path":str(path.relative_to(ROOT)),
      "delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length":len(rows),
      "target_length":len(parent)+len(rows), "target_digest":digest_value(parent+rows)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw); manifest_path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent, rows, manifest, manifest_path


def additions():
    evidence=receipts(); reflection=json.loads((ROOT/"theory147-reflection-panel.json").read_text())
    prospective=json.loads((ROOT/"theory147-prospective-adjudication.json").read_text())
    hostiles=json.loads((ROOT/"theory147-hostile-adjudication.json").read_text())
    independent=json.loads((ROOT/"theory147-independent-reconstruction.json").read_text())
    formal=json.loads((ROOT/"theory147-formal-panel.json").read_text())
    nodes=[{"id":"t147-theory","rank":62,"lineage":"Theory147","status":"independent-formal-scoped",
            "carrier":"Hodge-K2-PL, observer defects, polar Kahler, spectral bimodule, equipment, interaction-Strassen, discrete Lie, reflection"}]
    edges=[{"id":"t147-e-parent","source":"t146-theory","target":"t147-theory","kind":"guarded-refinement",
            "strength":"native-independent-formal-scoped","lossy":False,"open_frontier":False,"reflects":True,
            "guards":GUARDS,"evidence":str(evidence[6294].relative_to(ROOT))}]
    for work in range(6102,6296):
        nodes.append({"id":f"t147-work-{work}","rank":1,"lineage":f"Theory147-{phase(work)}",
                      "status":"evidence-backed","carrier":title(work)})
        edges.append({"id":f"t147-e-work-{work}","source":"t147-theory","target":f"t147-work-{work}",
                      "kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,
                      "reflects":False,"guards":GUARDS,"evidence":str(evidence[work].relative_to(ROOT))})
    for index,(name,lineage,status,work,carrier,features) in enumerate(RESULTS):
        node=f"t147-result-{index:02d}"
        nodes.append({"id":node,"name":name,"rank":len(features),"lineage":lineage,"status":status,
                      "carrier":carrier,"features":list(features)})
        edges.append({"id":f"t147-e-result-{index:02d}","source":"t147-theory","target":node,
                      "kind":"native-result-or-separator","strength":status,"lossy":False,
                      "open_frontier":"open" in status,"reflects":True,"guards":GUARDS,
                      "evidence":str(evidence[work].relative_to(ROOT))})
    for index,(name,inputs,output,missing) in enumerate(OPEN,1):
        node=f"t147-residual-{index:02d}"
        nodes.append({"id":node,"name":name,"rank":len(inputs),"lineage":"Theory147-residual",
                      "status":"open-frontier","carrier":missing})
        edges.append({"id":f"t147-e-residual-{index:02d}","source":"t147-theory","target":node,
                      "kind":"typed-residual","strength":"open-no-filler","lossy":True,"open_frontier":True,
                      "reflects":True,"guards":GUARDS,"evidence":str(evidence[6295].relative_to(ROOT))})
    cells=[]
    for name,first,last in PHASES:
        cells.append({"id":f"t147-h-phase-{name}","name":f"Theory147 {name} coherence","rank":3,
                      "status":"proved-scoped","incidence":[f"t147-e-work-{w}" for w in range(first,last+1)]})
    for index,(name,_inputs,_output) in enumerate(SCHEMAS):
        cells.append({"id":f"t147-h-search-{index:02d}","name":name,"rank":3,"status":"heuristic-nonproof",
                      "incidence":["t147-e-parent"]})
    for group in range(10):
        cells.append({"id":f"t147-h-results-{group:02d}","name":f"Theory147 result family {group}",
                      "rank":len(range(group,len(RESULTS),10)),"status":"typed-scoped-coherence",
                      "incidence":[f"t147-e-result-{i:02d}" for i in range(group,len(RESULTS),10)]})
    routes=[]
    for work in range(6102,6296):
        routes.append({"id":f"T147-WORK-{work}","role":"campaign receipt","status":"evidence-backed",
                       "evidence":str(evidence[work].relative_to(ROOT)),"route":[f"Theory147Work{work}"],"authority":"declared scope"})
    for name,_lineage,status,work,_carrier,features in RESULTS:
        routes.append({"id":f"T147-PROMOTION-{name}","role":"native result or separator","status":status,
                       "evidence":str(evidence[work].relative_to(ROOT)),"route":[*features,name],"authority":"native scoped"})
    for lane in ("exact","near"):
        for index,row in enumerate(reflection["search"][lane]):
            routes.append({"id":f"T147-SEARCH-{lane.upper()}-{index:02d}","role":"minimal reflective witness",
                           "status":lane,"evidence":"theory147-reflection-panel.json",
                           "route":[*row["inputs"],row["output"]],"authority":"heuristic-nonproof",
                           "schema":row["schema"],"missing":row["missing"]})
    for index,row in enumerate(hostiles):
        routes.append({"id":f"T147-HOSTILE-{index:03d}","role":"hostile control","status":"rejected",
                       "evidence":"theory147-hostile-adjudication.json","route":[row["kind"],row["facet"]],
                       "authority":"prospective-negative"})
    for index,row in enumerate(prospective):
        routes.append({"id":f"T147-PROSPECTIVE-{index:03d}","role":"prospective outcome","status":row["outcome"],
                       "evidence":"theory147-prospective-adjudication.json","route":[row["packet"],row["outcome"]],
                       "authority":"commitment-integrity-only"})
    for index,(name,value) in enumerate(sorted(independent["checks"].items())):
        routes.append({"id":f"T147-INDEPENDENT-{index:02d}","role":"read-free independent check",
                       "status":"passed" if value else "failed","evidence":"theory147-independent-reconstruction.json",
                       "route":[name],"authority":"independent finite reconstruction"})
    for index,name in enumerate(formal["theorems"]):
        routes.append({"id":f"T147-FORMAL-{index:02d}","role":"warning-free formal shadow","status":"passed",
                       "evidence":"theory147-formal-panel.json","route":[name],"authority":"Lean scoped shadow"})
    for index,row in enumerate(reflection["adjudication"]):
        routes.append({"id":f"T147-ADJUDICATION-{index:02d}","role":"native candidate adjudication",
                       "status":row["status"],"evidence":"theory147-reflection-panel.json",
                       "route":[row["candidate"],row["authority"]],"authority":"native scoped"})
    residuals=[]
    for index,(name,inputs,output,missing) in enumerate(OPEN,1):
        routes.append({"id":f"T147-OPEN-ROUTE-{index:02d}","role":"open frontier","status":"no-filler",
                       "evidence":str(evidence[6295].relative_to(ROOT)),"route":[*inputs,output],"authority":"open"})
        residuals.append({"id":f"T147-OPEN-{index:02d}","carrier":"Theory147","observer":output,
                          "kernel":name,"zero_means":missing,"status":"open-frontier","guards":GUARDS})
    return {"nodes":nodes,"edges":edges,"higher_cells":cells,"proof_routes":routes,"residual_signatures":residuals}


def write_atlas(write=False):
    parent=reconstruct(PARENT_ATLAS); new=additions(); overlay={k:v for k,v in parent.items() if k not in new}
    counts={k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory147-global-relation-atlas/v1","work":6296,
      "parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory147/grammar-manifest.json","global_counts":counts,
      "new_counts":{k:len(v) for k,v in new.items()},
      "global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],
      "resolved_parent_frontiers":[],
      "partially_resolved_parent_frontiers":["T146-OPEN-01","T146-OPEN-02","T146-OPEN-04","T146-OPEN-05","T146-OPEN-08","T146-OPEN-10","T146-OPEN-11","T146-OPEN-12"],
      "aggregate_theorem":"three residual calculi and a correspondence equipment connect Hodge-K2, observer leakage, polar metrics, spectral orientation, EML-ETP-fold interaction, tensor factorization, and discrete Lie response",
      "authority":"append-only typed atlas; native, analytic, formal, heuristic, negative, partial, and open layers separated"})
    target=dict(overlay); target.update({k:parent[k]+v for k,v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True); collections={}; deltas={}
    for name,rows in new.items():
        start=len(parent[name]); path=ATLAS_DIRECTORY/f"{name}.jsonl"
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
    q={"works":connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't147-work-%'").fetchone()[0],
       "results":connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't147-result-%'").fetchone()[0],
       "residual_nodes":connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't147-residual-%'").fetchone()[0],
       "search":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T147-SEARCH-%'").fetchone()[0],
       "hostiles":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T147-HOSTILE-%'").fetchone()[0],
       "prospective":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T147-PROSPECTIVE-%'").fetchone()[0],
       "independent":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T147-INDEPENDENT-%'").fetchone()[0],
       "formal":connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T147-FORMAL-%'").fetchone()[0],
       "open":connection.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T147-OPEN-%'").fetchone()[0],
       "unresolved_incidence":connection.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0]}
    return {"counts":counts,"queries":q,"semantic_digest":digest_value(atlas)}


def compute(write=False):
    gp,gn,gm,gpath=write_grammar(write); ap,at,new,am,apath=write_atlas(write)
    if write:
        grammar=reconstruct_grammar(str(gpath.relative_to(ROOT))); atlas=reconstruct(str(apath.relative_to(ROOT)))
    else:
        grammar=gp+gn; atlas=at
    sql=sqlite_report(atlas)
    return {"grammar":{"parent":len(gp),"delta":len(gn),"target":len(grammar),"digest":gm["target_digest"],"path":str(gpath.relative_to(ROOT))},
      "atlas":{"parent_counts":{k:len(ap[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},
               "global_counts":am["top_level_overlay"]["global_counts"],"digest":am["target_semantic_digest"],"path":str(apath.relative_to(ROOT))},
      "sqlite":sql,"prefix_exact":all(at[k][:len(ap[k])]==ap[k] for k in new),
      "recursive_exact":digest_value(grammar)==gm["target_digest"] and digest_value(atlas)==am["target_semantic_digest"],
      "historical_replays":0}


def load_attested_panel():
    """Reuse the full reconstruction/SQLite run frozen by Work 6296."""
    data=json.loads(PANEL.read_text())
    grammar=json.loads((DIRECTORY/"grammar-manifest.json").read_text())
    atlas=json.loads((ATLAS_DIRECTORY/"manifest.json").read_text())
    delta_files_exact=(digest_file(ROOT/grammar["delta_path"])==grammar["delta_sha256"] and
        all(digest_file(ROOT/row["path"])==row["file_sha256"] for row in atlas["deltas"].values()))
    data["panel_attestation"]={
      "grammar_manifest_matches":data["grammar"]["digest"]==grammar["target_digest"],
      "atlas_manifest_matches":data["atlas"]["digest"]==atlas["target_semantic_digest"],
      "delta_files_exact":delta_files_exact,
    }
    return data


def checks(work,data):
    q=data["sqlite"]["queries"]; sql_counts={("proof_routes" if k=="routes" else k):v for k,v in data["sqlite"]["counts"].items()}
    common={**phase_common(work,ENTRIES[work][0]),"parent_grammar5424":data["grammar"]["parent"]==5424,
      "grammar_delta280":data["grammar"]["delta"]==280,"grammar_target5704":data["grammar"]["target"]==5704,
      "new_nodes269":data["atlas"]["new_counts"]["nodes"]==269,"new_edges269":data["atlas"]["new_counts"]["edges"]==269,
      "new_cells32":data["atlas"]["new_counts"]["higher_cells"]==32,
      "new_routes651":data["atlas"]["new_counts"]["proof_routes"]==651,
      "new_residual12":data["atlas"]["new_counts"]["residual_signatures"]==12,
      "prefix":data["prefix_exact"],"recursive":data["recursive_exact"],"no_replay":data["historical_replays"]==0}
    if work==6297:
        common.update({"sqlite_counts":sql_counts==data["atlas"]["global_counts"],
          "sqlite_digest":data["sqlite"]["semantic_digest"]==data["atlas"]["digest"],
          "works194":q["works"]==194,"results62":q["results"]==62,"search21":q["search"]==21,
          "hostiles112":q["hostiles"]==112,"prospective100":q["prospective"]==100,
          "independent62":q["independent"]==62,"formal80":q["formal"]==80,
          "open12":q["open"]==12,"incidence_resolved":q["unresolved_incidence"]==0,
          "panel_attested":all(data.get("panel_attestation",{}).values())})
    return common


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=load_attested_panel() if work==6297 and PANEL.exists() else compute(write=write)
    if write and work==6296:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"append-only digest-checked grammar and atlas with disposable SQLite projection"}
    out=emit(work,SLUGS[work],body,checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"checks":out["checks"]})


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
