#!/usr/bin/env python3
"""Append-only grammar and atlas integration, Works 5587--5591."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory143_common import ROOT, emit, load, materialize, phase_common


ENTRIES = {
  5587: ("theory143-proof-grammar-integration.md", "Theory 143 proof-grammar integration", """
Theory 143 appends 204 productions: 135 scoped Work records, 42 native
constructors or theorems, ten guarded search schemas, and seventeen open
construction rules. Native exactness, finite construction, obstruction, and
heuristic nomination remain distinct; every open rule names its missing
residual and is non-executable.
"""),
  5588: ("theory143-global-atlas-integration.md", "Theory 143 global-atlas integration", """
The append-only delta adds 207 nodes, 207 edges, 47 higher cells, 314 proof or
candidate routes, and seventeen residual signatures. It includes all 135
native Works, the 24-object reflection chart, five residual cycles, forty-two
promoted results, all relaxed candidates and hostile controls, while keeping
the Theory 142 collections as exact prefixes.
"""),
  5589: ("theory143-SQLite-spectral-query.md", "Theory 143 SQLite spectral query", """
A disposable in-memory SQLite reconstruction has the same semantic digest as
the canonical JSONL atlas. Queries recover the 135 Works, 24 reflected
objects, five cycle residuals, 42 promotions, 47 cycle candidates, seven
multi-input schemas, 56 hostile controls, and seventeen open fronts with no
unresolved higher-cell incidence. SQLite remains an adapter, not authority.
"""),
  5590: ("theory143-atlas-grammar-reconstruction.md", "Atlas and grammar reconstruction", """
Independent recursive reconstruction obtains 4,706 grammar productions and
global atlas counts 5,398 nodes, 6,605 edges, 4,315 higher cells, 138,036
routes, and 2,022 residual signatures. Parent order and bytes are preserved;
the spectral, reflective, negative, native, and open layers stay distinct.
"""),
  5591: ("theory143-relation-complex-integration-theorem.md", "Theory 143 relation-complex integration theorem", """
The lazy spectral atlas, residual-valued fold calculus, five cycle cells,
benchmark constructions, formal kernel, proof grammar, JSONL atlas, and
disposable relational view reconstruct as one typed extension. This is an
integrity and compositional-search theorem; it preserves every global
Kähler, classic-Hodge, regulator, varying-untilt, and universality obligation.
"""),
}
SLUGS = {w: "Theory143-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PARENT_GRAMMAR = "atlas-deltas/theory142/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory142/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory143"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
STORAGE = ROOT / "theory143-storage-query-panel.json"
PANEL = ROOT / "theory143-atlas-integration-panel.json"

PHASES = (
 "governance", "atlas-carrier", "atlas-weights", "atlas-fold",
 "spectral-block", "spectral-response", "spectral-higher", "spectral-search",
 "cycle-native", "Kahler-CP", "Kahler-complex", "Core-boundary",
 "Core-harmonic", "Hodge-order8", "Hodge-IVHS", "Hodge-Chow",
 "nearby-period", "Tate-comparison", "condensed", "Lie-spectrum",
 "Lie-boundary", "EML-fold", "global-reflection", "native-promotions",
 "three-benchmark", "assurance", "formal",
)

PROMOTIONS = (
 ("ConstructLazyTypedSpectralAtlas", ("Theory142Atlas",), "LazyTypedSpectralAtlas", 5457),
 ("SeparateEvidenceSemanticSpectrum", ("LazyTypedSpectralAtlas",), "SemanticSpectralSkeleton", 5458),
 ("ExtractSemanticTwoCore", ("SemanticSpectralSkeleton",), "SemanticTwoCore", 5459),
 ("DeclareLazyOperatorSchema", ("SemanticTwoCore",), "TypedLazyOperator", 5460),
 ("TypeAuthorityWeights", ("TypedLazyOperator",), "AuthorityWeightedOperator", 5462),
 ("DetectWeightSensitivity", ("AuthorityWeightedOperator",), "WeightPerturbationResidual", 5465),
 ("RetainLineageLeakage", ("TypedLazyOperator", "LineagePartition"), "LineageLeakage", 5468),
 ("RefineFoldByLeakage", ("LineageLeakage",), "AdaptiveSpectralFold", 5469),
 ("DecomposeOrthogonalFold", ("SelfAdjointOperator", "OrthogonalFold"), "FoldBlockTriple", 5472),
 ("CharacterizeExactSpectralFold", ("FoldBlockTriple",), "ExactFoldCriterion", 5473),
 ("ProveEquitableFold", ("WeightedGraph", "Partition"), "ExactGraphFold", 5474),
 ("ProveConnectionEquitableFold", ("ConnectionGraph", "Partition"), "ExactConnectionFold", 5475),
 ("ConstructFeshbachResponse", ("FoldBlockTriple", "SpectralParameter"), "FeshbachResponse", 5477),
 ("FactorResponseDeterminant", ("FeshbachResponse",), "ResponseDeterminantFactorization", 5478),
 ("AssociateNestedResponse", ("FeshbachResponse", "FeshbachResponse"), "NestedResponse", 5479),
 ("CalculatePendantSelfEnergy", ("PendantTree", "BoundaryVertex"), "BoundarySelfEnergy", 5480),
 ("SplitChainRetractHodge", ("ChainRetract", "HodgeLaplacian"), "HodgeRetractSplit", 5483),
 ("RetainMappingConeSpectrum", ("ChainMap",), "MappingConeResidual", 5484),
 ("ConstructResidualTwoCell", ("RelationCycle", "ResidualLabel"), "ResidualTwoCell", 5492),
 ("DetectFermatNodalResidual", ("SmoothMonodromy", "NodalMonodromy"), "NonzeroMonodromyResidual", 5493),
 ("DisproveLoewnerCompletePositivity", ("PhaseLoewnerKernel",), "NegativeCPCertificate", 5499),
 ("ProveLocalCPNoGo", ("PhaseLoewnerKernel",), "LocalCPObstruction", 5500),
 ("FactorIncidenceHilbert", ("QuiverHomCoordinates",), "IncidenceHilbertFactor", 5502),
 ("CompleteTwoChannelSquares", ("IncidenceHilbertFactor",), "TwoChannelSquareCompletion", 5505),
 ("ProveExponentialApartmentCore", ("FiniteExponentialApartment",), "RelativeInteriorCore", 5509),
 ("IdentifyCoreNormalFan", ("RelativeInteriorCore",), "CoreNormalFan", 5510),
 ("ProveCoreHessianKernel", ("FiniteExponentialApartment",), "CommonAnnihilatorKernel", 5513),
 ("ExtendFermatJetToOrder21", ("OrderSevenFermatJet",), "OrderTwentyOneFermatJet", 5521),
 ("ConstructRightInverseDeformation", ("SplitIVHSMap",), "MovingRightInverse", 5523),
 ("ConstructLocalHigherChowBoundary", ("NodalSurfaceChart",), "RelativeGraphBoundary", 5528),
 ("IdentifyLocalKLMResidue", ("RelativeGraphBoundary",), "LocalKLMResidue", 5529),
 ("ProvePeriodMonodromyCoefficient", ("NodalPeriod", "NearbyMonodromy"), "PeriodMonodromyCoefficient", 5533),
 ("MediateBranchByTate", ("LogBranchClass",), "TateRealizationCube", 5537),
 ("BaseChangeFiniteFreeCondensed", ("FiniteFreeGraphComplex", "CoefficientMap"), "CondensedBaseChange", 5542),
 ("ProveTwistedH0Centralizer", ("AdjointRoseComplex",), "CentralizerKernel", 5548),
 ("PromoteProjectiveAnosov", ("TwoSidedCone", "BoundaryMaps"), "ProjectiveAnosovRepresentation", 5554),
 ("CalculateEMLSchurResponse", ("EMLConstraintDAG",), "EMLImplicitResponse", 5558),
 ("FoldEMLTreeToDAG", ("EMLExpressionTree",), "SharedEMLDAG", 5559),
 ("ProveSchurResponseBaseChange", ("FeshbachResponse", "BaseChange"), "BaseChangedResponse", 5567),
 ("ProveResidualCellNaturality", ("ResidualTwoCell", "ChainMap"), "NaturalResidualCell", 5568),
 ("ProveA2RootCore", ("A2RootFan", "CoreNormalFan"), "A2RootCore", 5569),
 ("ProvePrefixResponseFold", ("BoundaryTransfer", "SharedEMLDAG"), "PrefixResponseFold", 5570),
)

META = (
 ("NominateBySlowMode", ("TypedLazyOperator", "SpectralMode"), "SpectralCandidate"),
 ("AblateWeightChoice", ("SpectralCandidate", "WeightPerturbationResidual"), "RobustCandidate"),
 ("RefineByLeakage", ("SpectralCandidate", "LineageLeakage"), "RefinedFoldCandidate"),
 ("AttachResidualCell", ("RelationCycle", "ResidualLabel"), "ResidualCellCandidate"),
 ("ComposeSchurResponses", ("FeshbachResponse", "FeshbachResponse"), "CompositeResponseCandidate"),
 ("CompareTateRealizations", ("TateRealizationCube", "CoefficientMap"), "ComparisonCandidate"),
 ("PairLocalChowPeriod", ("LocalKLMResidue", "NodalPeriod"), "RegulatorCandidate"),
 ("FoldSharedEMLDAG", ("SharedEMLDAG", "Partition"), "EMLFoldCandidate"),
 ("BaseChangeResidual", ("ResidualTwoCell", "CoefficientMap"), "ResidualBaseChangeCandidate"),
 ("SearchMultiInputChart", ("ResultObject", "ResultObject", "ResultObject"), "MultiInputCandidate"),
)

OPEN = (
 ("GlobalizeQ518Superconnection", ("TwoChannelSquareCompletion", "Superconnection"), "ComplexQ518", "mixed channel and complex-global positivity"),
 ("CancelAllKreinChannels", ("IncidenceHilbertFactor", "KreinResidual"), "PositiveComplexMass", "all negative channels"),
 ("GlobalizeQ624HarmonicCore", ("RelativeInteriorCore", "HarmonicMap"), "GlobalQ624", "apartment change and source hypotheses"),
 ("ContinueFermatFormalTower", ("OrderTwentyOneFermatJet",), "FormalFermatFamily", "all orders and convergence/algebraization"),
 ("ConstructGlobalFermatNodeCycle", ("RelativeGraphBoundary", "FermatFamily"), "GlobalHigherChowCycle", "outer cap and specialization"),
 ("ProveNonzeroGlobalRegulator", ("GlobalHigherChowCycle", "LocalKLMResidue"), "NonzeroRegulator", "global class and normalized pairing"),
 ("PassToArbitraryHodgeClasses", ("MovingRightInverse",), "ArbitraryHodgeClass", "arbitrary variety and arbitrary rational class"),
 ("GlobalizeFilteredNearbySquare", ("PeriodMonodromyCoefficient", "GlobalHigherChowCycle"), "GlobalFilteredComparison", "global family compatibility"),
 ("DescendAcrossVaryingUntilts", ("TateRealizationCube", "PerfectoidUntilts"), "VaryingUntiltDescent", "analytic descent and choices"),
 ("ClassifyDiscreteLieGroups", ("ProjectiveAnosovRepresentation",), "DiscreteLieClassification", "lattice and general discrete cases"),
 ("UniversalizeResponseResidual", ("AllResidualSorts",), "UniversalResidualFunctor", "typed cross-coefficient universal law"),
 ("FillCompositeBranchPolyCycle", ("ResidualTwoCell",), "CompositeBranchPolyEquality", "branch/operadic comparison"),
 ("FillRootNearbyCycle", ("ResidualTwoCell",), "RootNearbyEquality", "filtered monodromy comparison"),
 ("FillNormSpectralCycle", ("ResidualTwoCell",), "NormSpectralEquality", "observer comparison"),
 ("FillValuationCondensedCycle", ("ResidualTwoCell",), "ValuationCondensedEquality", "coefficient descent"),
 ("CloseClassicHodge", ("ArbitraryHodgeClass", "NonzeroRegulator"), "ClassicHodgeConjecture", "universal algebraic-cycle quantifier"),
 ("CloseEMLFeedbackTrace", ("EMLImplicitResponse", "FeedbackTrace"), "EMLTraceSemantics", "invertibility at exp(u)=1"),
)

GUARDS = [
 "carrier, coefficient, degree, law, rank, observer, domain, branch, scope, weight, connection, and authority retained",
 "spectral and reflective search nominate but do not prove",
 "folds retain leakage, fibre homology, and holonomy residuals",
 "fixed-instance and finite-order results do not gain universal quantifiers",
 "native receipt required for executable promotion",
]


def work_title(w):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{w}.md").read_text().splitlines()[0])


def receipts(works):
    out = {}
    for w in works:
        text = (ROOT / f"work-{w}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {w}")
        path = ROOT / match.group(1)
        row = json.loads(path.read_text())
        if row.get("work") != w or row.get("failures") != 0:
            raise ValueError(f"bad receipt {w}")
        out[w] = path
    return out


def grammar_rows():
    evidence = receipts(range(5452, 5587))
    rows = []
    for w in range(5452, 5587):
        phase = PHASES[(w - 5452) // 5]
        guards = GUARDS + [f"Work {w} scope retained"]
        rows.append({
            "name": f"T143RecordWork{w}", "arity": 1,
            "input_sorts": ["Theory142GlobalRelationAtlas" if w == 5452 else f"Theory143Work{w-1}"],
            "output_sort": f"Theory143Work{w}", "guards": guards,
            "guard": ", ".join(guards), "lane": f"theory143-{phase}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work object",
            "residual": "receipt is not a semantic rewrite",
            "evidence": str(evidence[w].relative_to(ROOT)), "extra_evidence": [],
            "work": w, "title": work_title(w),
        })
    for name, inputs, output, work in PROMOTIONS:
        rows.append({
            "name": f"T143{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": "theory143-native-promotion",
            "status": "native-exact-or-constructive-scoped", "semantic_executable": True,
            "rank_effect": "adds one native scoped operation, theorem, or obstruction",
            "residual": "scope and coefficient guards retained",
            "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [],
            "work": work, "title": name,
        })
    for name, inputs, output in META:
        guards = GUARDS + ["manual native adjudication pending"]
        rows.append({
            "name": f"T143{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": guards, "guard": ", ".join(guards),
            "lane": "theory143-meta-grammar", "status": "guarded-heuristic-schema",
            "semantic_executable": False, "rank_effect": "produces candidate only",
            "residual": "native checker obligation",
            "evidence": "theory143-reflective-candidates.jsonl", "extra_evidence": [],
            "work": 5563, "title": name,
        })
    for name, inputs, output, missing in OPEN:
        guards = GUARDS + ["construction absent"]
        rows.append({
            "name": f"T143Open{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": guards, "guard": ", ".join(guards),
            "lane": "theory143-successor-frontier", "status": "open-candidate-no-filler",
            "semantic_executable": False, "rank_effect": "retains unresolved adapter",
            "residual": missing, "evidence": "evidence/Theory143-full-assurance-v1.json",
            "extra_evidence": [], "work": 5581, "title": name,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows):
        row["id"] = f"P{len(parent)+i+1}"
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    delta = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta",
        "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(delta.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "delta_length": len(rows), "target_length": len(parent)+len(rows),
        "target_digest": digest_value(parent+rows),
    }
    path = DIRECTORY / "grammar-manifest.json"
    if write:
        delta.write_text(raw)
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, path


def additions():
    evidence = receipts(range(5452, 5587))
    reflection = load("theory143-reflection-panel.json")
    cycles = load("theory143-cycle-search-panel.json")
    hostile = load("theory143-hostile-results.json")

    nodes = [{"id": "t143-theory", "rank": 43, "lineage": "Theory143",
              "status": "assured-formal-scoped",
              "carrier": "lazy spectra, response folds, residual cells, benchmarks, and reflection"}]
    for w in range(5452, 5587):
        nodes.append({"id": f"t143-work-{w}", "rank": 1,
                      "lineage": f"Theory143-{PHASES[(w-5452)//5]}",
                      "status": "evidence-backed", "carrier": work_title(w)})
    for name, row in sorted(reflection["objects"].items()):
        nodes.append({"id": f"t143-object-{name}", "rank": len(row["features"]),
                      "lineage": row["lineage"], "status": "typed-result-object",
                      "carrier": ", ".join(row["features"])})
    for row in cycles["residual_basis"]:
        nodes.append({"id": f"t143-cycle-{row['id']}", "rank": row["support_size"],
                      "lineage": row["lineages"], "status": row["status"],
                      "carrier": row["residual"]})
    for i, (name, _inputs, output, _work) in enumerate(PROMOTIONS):
        nodes.append({"id": f"t143-result-{i:02d}", "rank": 1,
                      "lineage": "Theory143-native",
                      "status": "native-exact-or-constructive-scoped",
                      "carrier": output, "name": name})

    edges = [{"id": "t143-e-parent", "source": "t142-theory", "target": "t143-theory",
              "kind": "guarded-refinement", "strength": "native-independent-formal-assured-scoped",
              "lossy": False, "open_frontier": False, "reflects": True,
              "guards": GUARDS, "evidence": "evidence/Theory143-full-assurance-v1.json"}]
    for w in range(5452, 5587):
        edges.append({"id": f"t143-e-work-{w}", "source": "t143-theory",
                      "target": f"t143-work-{w}", "kind": "evidence-ingestion",
                      "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False,
                      "guards": ["scope retained", "authority retained"],
                      "evidence": str(evidence[w].relative_to(ROOT))})
    for name in sorted(reflection["objects"]):
        edges.append({"id": f"t143-e-object-{name}", "source": "t143-theory",
                      "target": f"t143-object-{name}", "kind": "result-object-chart",
                      "strength": "typed current result", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": "theory143-reflection-panel.json"})
    for row in cycles["residual_basis"]:
        edges.append({"id": f"t143-e-cycle-{row['id']}", "source": "t143-theory",
                      "target": f"t143-cycle-{row['id']}",
                      "kind": "residual-cycle-attachment", "strength": row["status"],
                      "lossy": row["status"] != "proved-nonzero",
                      "open_frontier": row["status"] != "proved-nonzero",
                      "reflects": True, "guards": GUARDS,
                      "evidence": "evidence/Theory143-local-relation-residual-completion-v1.json"})
    for i, (name, _inputs, _output, work) in enumerate(PROMOTIONS):
        edges.append({"id": f"t143-e-result-{i:02d}", "source": "t143-theory",
                      "target": f"t143-result-{i:02d}", "kind": "native-promotion",
                      "strength": "native-exact-or-constructive-scoped",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": GUARDS, "evidence": str(evidence[work].relative_to(ROOT)),
                      "name": name})

    cells = []
    for i, name in enumerate(PHASES):
        first = 5452 + 5*i
        cells.append({"id": f"t143-h-phase-{name}", "name": f"Theory143 {name} coherence",
                      "rank": 3, "status": "proved-scoped",
                      "incidence": [f"t143-e-work-{w}" for w in range(first, first+5)]})
    for row in cycles["residual_basis"]:
        cells.append({"id": f"t143-h-cycle-{row['id']}", "name": row["name"],
                      "rank": 2, "status": "residual-labelled-" + row["status"],
                      "incidence": [f"t143-e-cycle-{row['id']}"]})
    for row in reflection["schemas"]:
        cells.append({"id": f"t143-h-reflect-{row['id']}", "name": row["schema"],
                      "rank": row["arity"], "status": row["status"],
                      "incidence": [f"t143-e-object-{x}" for x in row["inputs"]]})
    for i in range(8):
        incidence = [f"t143-e-result-{j:02d}" for j in range(i, len(PROMOTIONS), 8)]
        cells.append({"id": f"t143-h-native-family-{i}",
                      "name": f"native theorem family {i}", "rank": len(incidence),
                      "status": "native-scoped-coherence", "incidence": incidence})

    routes = []
    for w in range(5452, 5587):
        routes.append({"id": f"T143-WORK-{w}", "role": "campaign receipt",
                       "status": "evidence-backed",
                       "evidence": str(evidence[w].relative_to(ROOT)),
                       "works": [w], "authority": "declared scope"})
    for name, inputs, output, work in PROMOTIONS:
        routes.append({"id": f"T143-PROMOTION-{name}",
                       "role": "proof grammar promotion",
                       "status": "native-exact-or-constructive-scoped",
                       "evidence": str(evidence[work].relative_to(ROOT)),
                       "route": [*inputs, output], "authority": "semantic-executable"})
    for name, inputs, output in META:
        routes.append({"id": f"T143-META-{name}", "role": "reflective schema",
                       "status": "heuristic-nonproof",
                       "evidence": "theory143-reflective-candidates.jsonl",
                       "route": [*inputs, output], "authority": "candidate-only"})
    for i, row in enumerate(cycles["search"]["candidates"]):
        routes.append({"id": f"T143-CYCLE-CANDIDATE-{i:02d}",
                       "role": "relaxed cycle candidate",
                       "status": "Pareto" if row in cycles["search"]["Pareto"] else "retained-relaxed",
                       "evidence": "theory143-cycle-search-panel.json",
                       "route": [row["source"], row["target"]],
                       "authority": "heuristic-nonproof"})
    for row in reflection["schemas"]:
        routes.append({"id": f"T143-REFLECT-{row['id']}",
                       "role": "multi-input reflective schema", "status": row["status"],
                       "evidence": "theory143-reflection-panel.json",
                       "route": [*row["inputs"], row["output"]],
                       "authority": "native receipt required" if row["status"] == "native-attack" else "open"})
    for i, (key, row) in enumerate(sorted(hostile.items())):
        routes.append({"id": f"T143-HOSTILE-{i:02d}", "role": "hostile control",
                       "status": "rejected", "evidence": "theory143-hostile-results.json",
                       "route": [key, row["first_separator"]],
                       "authority": "prospective-negative"})

    residuals = []
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({"id": f"T143-OPEN-ROUTE-{i:02d}", "role": "open frontier",
                       "status": "no-filler",
                       "evidence": "evidence/Theory143-full-assurance-v1.json",
                       "route": [*inputs, output], "authority": "open"})
        residuals.append({"id": f"T143-OPEN-{i:02d}", "carrier": "Theory143",
                          "observer": output, "kernel": name, "zero_means": missing,
                          "status": "open-frontier", "guards": GUARDS})
    return {"nodes": nodes, "edges": edges, "higher_cells": cells,
            "proof_routes": routes, "residual_signatures": residuals}


def write_atlas(write=False):
    parent = reconstruct(PARENT_ATLAS)
    new = additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory143-global-relation-atlas/v1",
        "work": 5588, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory143/grammar-manifest.json",
        "global_counts": counts, "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", []))
                            + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": [],
        "partially_resolved_parent_frontiers":
            [f"T142-OPEN-{i:02d}" for i in (1,2,3,5,6,7,8,9,10,12,15)],
        "aggregate_theorem":
            "lazy spectral response, residual cells, Core, Fermat, Chow-period, Tate, Lie, EML, and reflection advances",
        "authority":
            "append-only recursive typed atlas; native, formal, heuristic, negative, and open layers separated",
    })
    target = dict(overlay)
    target.update({k: parent[k] + v for k, v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start+i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {
            "parent_length": start, "delta_length": len(rows),
            "target_length": start+len(rows),
            "target_collection_digest": digest_value(parent[name]+rows),
        }
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                        "record_count": len(rows)}
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, path


def sqlite_report(atlas):
    connection = sqlite3.connect(":memory:")
    populate_sqlite(connection, atlas, (ROOT / "apoly/theory110_atlas.sql").read_text())
    counts = {table: connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
              for table in ("nodes", "edges", "higher_cells", "routes", "residual_signatures")}
    queries = {
        "Theory143_work_nodes": connection.execute(
            "SELECT COUNT(*) FROM nodes WHERE id LIKE 't143-work-%'").fetchone()[0],
        "objects": connection.execute(
            "SELECT COUNT(*) FROM nodes WHERE id LIKE 't143-object-%'").fetchone()[0],
        "cycles": connection.execute(
            "SELECT COUNT(*) FROM nodes WHERE id LIKE 't143-cycle-%'").fetchone()[0],
        "promotions": connection.execute(
            "SELECT COUNT(*) FROM routes WHERE id LIKE 'T143-PROMOTION-%'").fetchone()[0],
        "cycle_candidates": connection.execute(
            "SELECT COUNT(*) FROM routes WHERE id LIKE 'T143-CYCLE-CANDIDATE-%'").fetchone()[0],
        "reflective_schemas": connection.execute(
            "SELECT COUNT(*) FROM routes WHERE id LIKE 'T143-REFLECT-%'").fetchone()[0],
        "hostiles": connection.execute(
            "SELECT COUNT(*) FROM routes WHERE id LIKE 'T143-HOSTILE-%'").fetchone()[0],
        "open": connection.execute(
            "SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T143-OPEN-%'").fetchone()[0],
        "unresolved_incidence": connection.execute(
            "SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0],
    }
    semantic = connection.execute(
        "SELECT value FROM atlas_meta WHERE key='semantic_digest'").fetchone()[0]
    connection.close()
    return {"counts": counts, "queries": queries, "semantic_digest": semantic,
            "persistent_file": False}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 5587:
        parent, rows, manifest, path = write_grammar(write)
        target = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
        checks = {
            "parent4502": len(parent) == 4502, "delta204": len(rows) == 204,
            "records135": sum(x["name"].startswith("T143Record") for x in rows) == 135,
            "promotions42": sum(x["lane"] == "theory143-native-promotion" for x in rows) == 42,
            "meta10": sum(x["lane"] == "theory143-meta-grammar" for x in rows) == 10,
            "open17": sum(x["status"] == "open-candidate-no-filler" for x in rows) == 17,
            "reconstructs": target == parent+rows,
            "parent_immutable": target[:len(parent)] == parent,
        }
        body = {"document": ENTRIES[work][0], "manifest": str(path.relative_to(ROOT)),
                "counts": {"parent": len(parent), "delta": len(rows), "target": len(target)}}
    elif work == 5588:
        parent, target, new, manifest, path = write_atlas(write)
        atlas = reconstruct(str(path.relative_to(ROOT))) if write else target
        edge_ids = {edge["id"] for edge in atlas["edges"]}
        checks = {
            "reconstructs": atlas == target,
            "digest": digest_value(atlas) == manifest["target_semantic_digest"],
            "parent_immutable": all(atlas[k][:len(parent[k])] == parent[k] for k in new),
            "incidence": all(edge in edge_ids for cell in new["higher_cells"]
                             for edge in cell["incidence"]),
            "nodes207": len(new["nodes"]) == 207, "edges207": len(new["edges"]) == 207,
            "cells47": len(new["higher_cells"]) == 47,
            "routes314": len(new["proof_routes"]) == 314,
            "residual17": len(new["residual_signatures"]) == 17,
        }
        body = {"document": ENTRIES[work][0], "manifest": str(path.relative_to(ROOT)),
                "counts": {k: len(atlas[k]) for k in new},
                "new_counts": {k: len(v) for k, v in new.items()}}
    elif work == 5589:
        atlas = reconstruct("atlas-deltas/theory143/atlas/manifest.json")
        report = sqlite_report(atlas)
        if write:
            STORAGE.write_text(json.dumps(report, sort_keys=True, indent=2) + "\n")
        expected = {
            "nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
            "higher_cells": len(atlas["higher_cells"]),
            "routes": len(atlas["proof_routes"]),
            "residual_signatures": len(atlas["residual_signatures"]),
        }
        checks = {
            "counts": report["counts"] == expected,
            "digest": report["semantic_digest"] == digest_value(atlas),
            "works135": report["queries"]["Theory143_work_nodes"] == 135,
            "objects24": report["queries"]["objects"] == 24,
            "cycles5": report["queries"]["cycles"] == 5,
            "promotions42": report["queries"]["promotions"] == 42,
            "cycle_candidates47": report["queries"]["cycle_candidates"] == 47,
            "reflect7": report["queries"]["reflective_schemas"] == 7,
            "hostiles56": report["queries"]["hostiles"] == 56,
            "open17": report["queries"]["open"] == 17,
            "resolved": report["queries"]["unresolved_incidence"] == 0,
            "no_file": not report["persistent_file"] and not (ROOT / "atlas.sqlite").exists(),
        }
        body = {"document": ENTRIES[work][0], "panel": STORAGE.name, "result": report}
    else:
        grammar = reconstruct_grammar("atlas-deltas/theory143/grammar-manifest.json")
        atlas = reconstruct("atlas-deltas/theory143/atlas/manifest.json")
        report = sqlite_report(atlas)
        result = {
            "grammar": len(grammar),
            "atlas_counts": {k: len(atlas[k]) for k in
                             ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
            "SQLite": report, "native_promotions": len(PROMOTIONS),
            "open_gates": [x[3] for x in OPEN], "historical_replays": 0,
            "complex_global_Kahler": False, "classic_Hodge": False,
            "varying_untilts": False,
        }
        if write and work == 5591:
            PANEL.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
        checks = {
            "grammar4706": len(grammar) == 4706,
            "counts": result["atlas_counts"] == {
                "nodes": 5398, "edges": 6605, "higher_cells": 4315,
                "proof_routes": 138036, "residual_signatures": 2022},
            "SQLite": report["semantic_digest"] == digest_value(atlas),
            "resolved": report["queries"]["unresolved_incidence"] == 0,
            "promotions42": result["native_promotions"] == 42,
            "open17": len(result["open_gates"]) == 17,
            "no_replay": result["historical_replays"] == 0,
            "stops": not result["complex_global_Kahler"]
                     and not result["classic_Hodge"] and not result["varying_untilts"],
        }
        body = {"document": ENTRIES[work][0],
                "panel": PANEL.name if work == 5591 else STORAGE.name,
                "result": result}
    body["authority"] = "append-only grammar and atlas, disposable query view, and scoped reconstruction"
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, ENTRIES[work][0]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)

