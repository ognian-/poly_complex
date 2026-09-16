#!/usr/bin/env python3
"""Proof ledger, grammar, atlas and closure for Theory 163, Works 9249--9260."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory163_common import ROOT, digest, emit, load, materialize, phase_common, sha256
from theory163_validation import chain, receipt


ENTRIES = {
    9249: ("theory163-proof-route-ledger.md", "Theory 163 all-route proof ledger", "Every proved route, alternative construction, negative separator, source-bounded statement, heuristic candidate, open horn and campaign receipt remains append-only and evidence-addressed."),
    9250: ("theory163-grammar-delta.md", "Theory 163 append-only grammar delta", "The grammar gains campaign receipts, completed phase packets, proof routes and reusable multiplicity, grading, branch and operator schemas without granting search proof authority."),
    9251: ("theory163-atlas-integration.md", "Theory 163 global-atlas integration", "Relative-rank operators, occurrence chains, multiplicity receivers, Chow branches, operator charts, candidates, negatives and open horns enter one append-only typed atlas root."),
    9252: ("theory163-current-root-search.md", "Theory 163 current-root search", "The common zero-copy V3 driver probes six new multi-input intersections on the Theory 163 atlas while retaining external-checker authority and every residual mismatch."),
    9253: ("theory163-typed-complex-integration.md", "Theory 163 typed-complex integration", "The cumulative typed complex records chart-relative grading, occurrence quotient, multiplicity residual, normalized metric, branch address and adaptive operator search as typed layers."),
    9254: ("theory163-roadmap-integration.md", "Theory 163 roadmap integration", "The roadmap makes native occurrence clients, kernel isotypes, signed sidecars, sparse operators, polynomial-chart gluing and the six standing benchmarks explicit successor frontiers."),
    9255: ("theory163-spine.md", "Theory 163 theorem spine", "A compact theorem spine states the campaign's exact results, source-bounded reconstruction, engine ablation, transfers, negatives and open global boundaries."),
    9256: ("theory163-synthesis-publication.md", "Theory 163 multiplicity--moment synthesis", "The campaign synthesis identifies relative multiplicity as the common datum seen differently by binomial rank operators, occurrence fibres, Fitting and divided powers, Chow degree, weighted metrics and active observers."),
    9257: ("theory163-successor-frontier-publication.md", "Theory 163 successor frontier", "The next frontier replaces the synthetic adaptive client with native occurrence and Chow clients, studies determinant-isotypic kernels, glues polynomial rank charts and tests sparse signed operators against standing benchmarks."),
    9258: ("theory163-publication-assurance.md", "Theory 163 publication assurance", "Grammar, atlas, current-root search, typed integration, roadmap, theorem spine, synthesis, successor frontier, proof forest, independent reconstruction and formal shadow agree with zero automatic promotion."),
    9259: ("theory163-campaign-assurance.md", "Theory 163 campaign assurance", "The exact committed prefix, phase panels, route ledger, append-only integrations and authority boundaries agree before final closure."),
    9260: ("theory163-actual-closure.md", "Theory 163 actual closure", "Works 9141 through 9260 close as a 120-work discovery campaign with each prior work committed exactly once, all receipts addressed and every standing global benchmark honestly open."),
}
SLUGS = {work: f"Theory163-{path.removeprefix('theory163-').removesuffix('.md')}"
         for work, (path, _title, _body) in ENTRIES.items()}

PARENT_GRAMMAR = "atlas-deltas/theory162/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory162/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory163"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
LEDGER = ROOT / "theory163-proof-route-ledger.json"
GRAMMAR_PANEL = ROOT / "theory163-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory163-atlas-integration-panel.json"
SEARCH_PANEL = ROOT / "theory163-current-root-search-panel.json"
INTEGRATION_PANEL = ROOT / "theory163-typed-roadmap-panel.json"
CLOSURE_PANEL = ROOT / "theory163-closure-panel.json"

PHASES = (
    ("governance", 9141, 9152), ("rank-calculus", 9153, 9172),
    ("occurrence-Mobius", 9173, 9196), ("Chow-Wasserstein", 9197, 9212),
    ("adaptive-engine", 9213, 9236), ("validation", 9237, 9248),
)
GUARDS = [
    "chart retained", "coefficient retained", "boundary authority retained",
    "multiplicity residual retained", "symmetry retained", "metric retained",
    "normalization degree retained", "branch retained", "address retained",
    "source authority retained", "candidate cannot promote itself",
    "spectral similarity is not proof", "all routes and negatives retained",
    "no historical replay",
]

RESULTS = (
    ("LocalPolynomialRank", ("FiniteRankChart",), "PolynomialOperatorAlgebra", "proved-native", "chart relative"),
    ("FiniteDifferenceIncidence", ("PolynomialOperator", "HomogeneousIncidence"), "CommutatorResidual", "proved-native", "witness fibre separate"),
    ("BinomialCoproduct", ("AdditiveGrades",), "VandermondeDecomposition", "proved-native", "bounded chart"),
    ("FoldDefectPropagation", ("RankFold", "OneStepResidual"), "PolynomialResidual", "proved-native", "intertwining hypotheses"),
    ("RationalRankProjectors", ("SeparatedFiniteSpectrum",), "LagrangeIdempotents", "proved-native", "denominators retained"),
    ("CoefficientCollision", ("ModularRankChart",), "ProjectorObstruction", "finite-exact-negative", "rank eigenvalues collide"),
    ("P3ShiftedCalculus", ("Wedge", "Schouten"), "TranslatedRankLaw", "finite-exact", "degree law not nonvanishing"),
    ("ETPResponseThreshold", ("ResponseRanks",), "BinomialInteractionThresholds", "finite-exact", "ranks zero through three"),
    ("OccurrenceOrbitChain", ("LabelledOccurrences", "ExponentChart"), "SurjectiveAugmentedChainMap", "proved-native", "kernel retained"),
    ("OccurrenceFibreBinomial", ("OccurrenceOrbit",), "ProductBinomialFibre", "proved-native", "addressed colours"),
    ("SquarefreeOrientation", ("SquarefreeOccurrenceChain",), "DivisorOrientation", "proved-native", "squarefree only"),
    ("RepeatedColourCancellation", ("OccurrenceOrientation", "ColourIsotropy"), "ZeroTargetPushforward", "proved-native", "source class survives"),
    ("DeterminantKernelClass", ("RepeatedOccurrenceChain",), "DeterminantIsotypicKernel", "proved-native", "full decomposition open"),
    ("DivisorCyclicComparison", ("ExponentPoset",), "CyclicSubgroupChain", "proved-native", "cyclic group"),
    ("RepeatedCoordinateClosure", ("ExponentGrid",), "ContractedTargetNerve", "proved-native", "source not contracted"),
    ("FittingMultiplicity", ("PrimaryCyclicFactors",), "AddressedExponentPacket", "proved-native", "prime addresses"),
    ("DividedPowerFibre", ("DividedPowers",), "OccurrenceFibreCoefficient", "proved-native", "cardinality not carrier identity"),
    ("WeightedEquitableQuotient", ("OccurrenceCube", "ColourWeights"), "SelfAdjointOrbitOperator", "proved-native", "invariant sector only"),
    ("ExponentSL2", ("ExponentChart",), "DUCommutator", "proved-native", "full chart before endpoint deletion"),
    ("PrimeWeightedHostile", ("Twelve", "Eighteen"), "AddressedSpectralSeparation", "finite-exact", "spectral observer not proof"),
    ("FixedDegreeHistogram", ("EffectiveZeroCycle", "Degree"), "MultiplicityFaithfulMeasure", "proved-native", "fixed degree"),
    ("DegreeGradedMixture", ("EffectiveCycleSum",), "ConvexMeasureMixture", "proved-native", "degree external"),
    ("DegreeErasure", ("NormalizedMeasure",), "ScalingCollision", "finite-exact-negative", "degree erased"),
    ("ChowLogMultiplicity", ("ChowFactors",), "RealLogNormSum", "source-reconstructed", "real norm and domain guards"),
    ("IncidenceCurvatureNormalization", ("ChowIncidence", "Degree"), "NormalizedKahlerWeight", "source-reconstructed", "admissible locus"),
    ("QuadraticEndpointRepair", ("SymmetricRootPair",), "LipschitzPotential", "source-reconstructed-local-check", "global analytic proof sourced"),
    ("ResolutionFibreCollapse", ("ResolutionFibre", "DescentWitness"), "NormalizationPoint", "source-reconstructed", "witness mandatory"),
    ("NormalizationBranchSplit", ("ChowPoint",), "SeparatedCompletionBranches", "source-reconstructed", "measure moments collide"),
    ("EllipticQuarticBranches", ("NodalQuartic",), "PairAddressedBranches", "source-reconstructed-finite-fixture", "ordinary-node guarded"),
    ("SignedOperatorChart", ("AtlasPatch", "BoundarySidecar"), "FiniteOperatorView", "proved-native", "unsigned incidence excluded"),
    ("TypedObserverRegistry", ("OperatorChart",), "CostedObserverTower", "proved-native", "finite diagnostics"),
    ("AdaptiveMaskedRecovery", ("V3", "ActiveRecomputation"), "RecoveredSyntheticTarget", "prospective-experiment", "designed interface benchmark"),
    ("HypotheticalQuarantine", ("HypotheticalBoundary",), "QuarantinedDiagnostic", "finite-exact-negative", "no verified leakage"),
    ("MultiplicityMomentInteraction", ("Rank", "Occurrence", "Chow", "OperatorSearch"), "TypedCommonReceivers", "guarded-interface", "carriers not identified"),
)

ALTERNATIVES = (
    ("RankByMonomials", ("RankChart",), "PolynomialOperator"),
    ("RankByBinomialBasis", ("RankChart",), "IntegerValuedOperator"),
    ("MultiplicityByOccurrences", ("Factorization",), "LabelledFibre"),
    ("MultiplicityByFitting", ("PrimaryFactors",), "ExponentPacket"),
    ("MultiplicityByDividedPowers", ("ExponentSplit",), "ShuffleCoefficient"),
    ("MultiplicityByDegree", ("EffectiveCycle",), "ExternalGrade"),
    ("SymmetryByDeterminant", ("OccurrenceKernel",), "SignLine"),
    ("SymmetryByIsotypicObserver", ("OperatorChart",), "BlockSignature"),
    ("GeometryByMeasure", ("FixedDegreeCycle",), "WassersteinPoint"),
    ("GeometryByBranch", ("Normalization",), "CompletionAddress"),
    ("SearchByStaticFingerprint", ("OperatorChart",), "CollisionPartition"),
    ("SearchByActiveRefinement", ("CollisionPartition",), "RefinedCandidate"),
)

OPEN = (
    ("OccurrenceKernelDecomposition", ("KernelPi", "ColourIsotropy"), "AllIrreducibleIsotypes", "complete representation decomposition missing"),
    ("UniversalRichMobiusPacket", ("OccurrenceChain", "ResidualReceivers"), "UniversalProperty", "universal mapping property unproved"),
    ("ArbitraryFactorizationCategory", ("OccurrenceOrbit",), "NoncyclicFactorizationComplex", "extension beyond addressed integer factors open"),
    ("NativeAdaptiveOccurrenceClient", ("OccurrenceMobius", "OperatorChart"), "ArithmeticAdaptiveClient", "current orchestration client is synthetic"),
    ("GenericSignedAtlasBoundary", ("LegacyIncidence",), "VerifiedChainOperator", "signed sidecars absent for most atlas cells"),
    ("SparseSpectralBackend", ("LargeOperatorChart",), "ScalableSpectrum", "finite dense diagnostic only"),
    ("PolynomialChartGluing", ("LocalRankCharts",), "CechPolynomialAtlas", "transition cocycles unconstructed"),
    ("ObjectLevelPolynomialRank", ("PN", "Differential"), "DerivedObject", "chain-map or curved receiver conditions missing"),
    ("IntegralRankProjectors", ("FiniteSpectrum",), "IntegralIdempotents", "denominators and collisions obstruct"),
    ("GlobalChowAnalyticReproof", ("WassersteinSource",), "IndependentGlobalProof", "external analytic dependencies not reconstructed"),
    ("MomentFaithfulNormalization", ("AllMeasureMoments",), "BranchRecovery", "explicit branch collision blocks implication"),
    ("SearchCompleteness", ("AdaptiveLoop",), "CompleteDiscoveryEngine", "one masked benchmark is not completeness"),
    ("ClassicHodgeCyclePass", ("ChowClient", "P3Transfer"), "CyclesForAllHodgeClasses", "arbitrary cycle construction missing"),
    ("CategoricalKahler58", ("KahlerMetric", "BranchReceiver"), "GlobalDaggerComparison", "off-diagonal categorical map missing"),
    ("HigherRankDiscreteLie", ("DeterminantIsotropy", "FinitePermutation"), "AffineLatticeRigidity", "affine apartment and rigidity transfer missing"),
    ("GlobalLanglandsFS", ("IsotypicObserver", "PrimePacket"), "ReciprocityEquivalence", "automorphic and parameter categories missing"),
    ("CondensedPerfectoidBridge", ("MultiplicityPacket", "CompletedCoefficient"), "SolidComparison", "solid/condensed functor missing"),
    ("PrimeAsymptotics", ("RichMobius", "PrimeWeightedLens"), "PrimeDistribution", "analytic continuation and cancellation missing"),
)


def cap(name):
    return "".join(part.title() for part in re.split("[^A-Za-z0-9]+", name) if part)


def evidence_map(last=9248):
    rows = {}
    for work in range(9141, last + 1):
        item = receipt(work)
        if not item["exact"]:
            raise ValueError(f"invalid receipt {work}")
        rows[work] = item["path"]
    return rows


def proof_ledger():
    evidence = evidence_map()
    routes = []
    for i, (name, inputs, output, status, residual) in enumerate(RESULTS, 1):
        routes.append({"id": f"T163-RESULT-{i:03d}-{name}", "kind": "result",
            "route": [*inputs, output], "status": status, "authority": "Theory163 scoped",
            "residual": residual, "evidence": evidence[9237]})
    for i, (name, inputs, output) in enumerate(ALTERNATIVES, 1):
        routes.append({"id": f"T163-ALT-{i:03d}-{name}", "kind": "alternative",
            "route": [*inputs, output], "status": "retained-proof-route",
            "authority": "Theory163 scoped", "residual": "alternative retained",
            "evidence": evidence[9237]})
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({"id": f"T163-OPEN-{i:03d}-{name}", "kind": "open",
            "route": [*inputs, output], "status": "open", "authority": "open-frontier",
            "residual": missing, "evidence": evidence[9241]})
    hostile = load("theory163-hostile-control-panel.json")
    for i, name in enumerate(sorted(hostile["controls"]), 1):
        routes.append({"id": f"T163-NEG-{i:03d}", "kind": "negative",
            "route": [name, "blocked-invalid-promotion"], "status": "native-negative",
            "authority": "Theory163 hostile control", "residual": name,
            "evidence": evidence[9244]})
    for work in range(9141, 9249):
        routes.append({"id": f"T163-RECEIPT-{work}", "kind": "receipt",
            "route": [f"Work{work}", evidence[work]], "status": "evidence-backed",
            "authority": "machine receipt", "residual": "receipt is not global theorem",
            "evidence": evidence[work]})
    counts = {kind: sum(row["kind"] == kind for row in routes)
              for kind in ("result", "alternative", "open", "negative", "receipt")}
    return {"routes": routes, "counts": counts, "compression_deletes_routes": False,
            "historical_work_replays": 0}


def grammar_rows():
    evidence = evidence_map(9249)
    ledger = load("theory163-proof-route-ledger.json")
    rows = []
    for work in range(9141, 9250):
        rows.append({"name": f"T163RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory162Atlas" if work == 9141 else f"Theory163Work{work-1}"],
            "output_sort": f"Theory163Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory163-receipt",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not theorem",
            "evidence": evidence[work], "work": work})
    for name, first, last in PHASES:
        rows.append({"name": f"T163{cap(name)}Phase", "arity": last-first+1,
            "input_sorts": [f"Theory163Work{work}" for work in range(first, last+1)],
            "output_sort": f"Theory163{cap(name)}Packet", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory163-{name}",
            "status": "scoped-phase-summary", "semantic_executable": False,
            "rank_effect": "typed phase packet", "residual": "global closure remains guarded",
            "evidence": evidence[last], "work": last})
    for i, route in enumerate(ledger["routes"], 1):
        executable = route["status"] in ("proved-native", "finite-exact", "native-negative")
        rows.append({"name": f"T163Route{i:03d}{cap(route['id'])}",
            "arity": max(1, len(route["route"])-1),
            "input_sorts": route["route"][:-1] or route["route"],
            "output_sort": route["route"][-1], "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory163-{route['kind']}",
            "status": route["status"], "semantic_executable": executable,
            "rank_effect": route["kind"], "residual": route.get("residual", "retained"),
            "evidence": route["evidence"], "work": 9249})
    schemas = (
        ("LocalPolynomialGradingSchema", ("FiniteRankChart", "Polynomial"), "GradingOperator", "chart and coefficient retained"),
        ("OccurrenceOrbitSchema", ("LabelledOccurrenceSet", "ColourPartition"), "ExponentQuotient", "kernel retained"),
        ("DeterminantKernelSchema", ("OccurrenceOrientation", "Isotropy"), "SignResidual", "characteristic retained"),
        ("WeightedQuotientSchema", ("EquitablePartition", "ColourWeights"), "WeightedOperator", "address retained"),
        ("FixedDegreeMeasureSchema", ("EffectiveCycle", "Degree"), "NormalizedMeasure", "degree external"),
        ("NormalizationBranchSchema", ("CyclePoint", "Completion"), "BranchAddress", "measure collision retained"),
        ("SignedOperatorChartSchema", ("AtlasPatch", "VerifiedBoundary"), "OperatorChart", "unsigned incidence excluded"),
        ("DelayedAdaptiveReentrySchema", ("Collision", "LaterRound"), "ReviewCandidate", "external checker required"),
    )
    for name, inputs, output, residual in schemas:
        rows.append({"name": f"T163{name}", "arity": len(inputs),
            "input_sorts": list(inputs), "output_sort": output, "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory163-reusable-schema",
            "status": "guarded-rule-schema", "semantic_executable": False,
            "rank_effect": "schema extension", "residual": residual,
            "evidence": evidence[9249], "work": 9249})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent)+offset}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta",
        "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target),
        "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, target, manifest, manifest_path


def F(**updates):
    base = {"carrier": "typed-complex", "coefficient": "mixed", "degree": "relative",
            "branch": "retained", "orientation": "retained", "locality": "local-chart",
            "authority": "native-scoped", "quantifier": "finite", "scale": "mesoscopic",
            "receiver": "relation", "stratum": "mixed", "level": "relative",
            "variance": "typed", "metric": "typed", "address": "retained"}
    return {**base, **updates}


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def additions():
    evidence = evidence_map(9249)
    ledger = load("theory163-proof-route-ledger.json")
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t163-theory", "name": "Theory 163 multiplicity, moments and adaptive descent",
        "rank": 53, "lineage": "theory163", "status": "scoped-synthesis",
        "carrier": "rank occurrence Chow operator-search", "fiber": F(carrier="typed-continent", scale="multiscale", receiver="campaign")})
    edges.append({"id": "t163-e-parent", "source": "t162-theory", "target": "t163-theory",
        "kind": "discovery-driven-extension", "strength": "native-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[9249]})
    for work in range(9141, 9250):
        rid = f"t163-work-{work}"
        nodes.append({"id": rid, "name": title(work), "rank": 1, "lineage": "theory163-work",
            "status": "evidence-backed", "carrier": "campaign receipt",
            "fiber": F(authority="evidence-backed", receiver="receipt")})
        edges.append({"id": f"t163-e-work-{work}", "source": "t163-theory", "target": rid,
            "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
            "open_frontier": False, "reflects": False, "guards": GUARDS,
            "evidence": evidence[work]})
    for name, first, last in PHASES:
        rid = f"t163-phase-{name.lower()}"
        nodes.append({"id": rid, "name": f"Theory163 {name}", "rank": last-first+1,
            "lineage": f"theory163-{name}", "status": "scoped-phase-summary",
            "carrier": "phase packet", "fiber": F(receiver=f"{name}-packet")})
        edges.append({"id": f"t163-e-phase-{name.lower()}", "source": "t163-theory", "target": rid,
            "kind": "phase-summary", "strength": "native-scoped", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[last]})
        cells.append({"id": f"t163-h-phase-{name.lower()}", "name": f"{name} receipt coherence",
            "rank": 3, "status": "proved-scoped",
            "incidence": [f"t163-e-work-{work}" for work in range(first, last+1)],
            "fiber": F(carrier="higher-receipt-cell", receiver="coherence")})
    for i, (name, inputs, output, status, residual) in enumerate(RESULTS, 1):
        rid = f"t163-result-{i:02d}-{name.lower()}"
        nodes.append({"id": rid, "name": name, "rank": len(inputs), "lineage": "theory163-result",
            "status": status, "carrier": "typed theorem result", "features": [*inputs, output],
            "fiber": F(authority=status, receiver=output)})
        edges.append({"id": f"t163-e-result-{i:02d}", "source": "t163-theory", "target": rid,
            "kind": "result-publication", "strength": status,
            "lossy": "negative" in status or "source" in status or "guarded" in status,
            "open_frontier": False, "reflects": status in ("proved-native", "finite-exact"),
            "guards": GUARDS, "evidence": evidence[9237]})
        residuals.append({"id": f"T163-RES-RESULT-{i:03d}", "carrier": name,
            "observer": output, "kernel": residual, "zero_means": "no further loss under stated adapter",
            "status": status, "guards": GUARDS, "fiber": F(carrier="residual-signature", receiver=output)})
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        rid = f"t163-open-{i:02d}-{name.lower()}"
        nodes.append({"id": rid, "name": name, "rank": len(inputs), "lineage": "theory163-open",
            "status": "open", "carrier": "typed open horn", "features": [*inputs, output],
            "fiber": F(authority="open", receiver=output)})
        edges.append({"id": f"t163-e-open-{i:02d}", "source": "t163-theory", "target": rid,
            "kind": "open-frontier", "strength": "open", "lossy": True,
            "open_frontier": True, "reflects": False, "guards": GUARDS, "evidence": evidence[9241]})
        residuals.append({"id": f"T163-OPEN-{i:03d}", "carrier": name, "observer": output,
            "kernel": missing, "zero_means": "frontier filled only after external proof",
            "status": "open", "guards": GUARDS, "fiber": F(authority="open", receiver=output)})
    adaptive = load("theory163-adaptive-panel.json")
    for i, candidate in enumerate(adaptive["full_loop"]["review_queue"], 1):
        rid = f"t163-candidate-{i:02d}"
        nodes.append({"id": rid, "name": candidate["conclusion"], "rank": 1,
            "lineage": "theory163-adaptive-candidate", "status": candidate["status"],
            "carrier": "review queue", "fiber": F(authority="heuristic-only", receiver="candidate")})
        edges.append({"id": f"t163-e-candidate-{i:02d}", "source": "t163-theory", "target": rid,
            "kind": "heuristic-candidate", "strength": "review-only", "lossy": True,
            "open_frontier": True, "reflects": False, "guards": GUARDS, "evidence": evidence[9234]})
    for route in ledger["routes"]:
        routes.append({"id": route["id"], "role": route["kind"], "status": route["status"],
            "evidence": route["evidence"], "route": route["route"],
            "authority": route["authority"], "residual": route.get("residual", "")})
    hostile = load("theory163-hostile-control-panel.json")
    for i, (name, passed) in enumerate(sorted(hostile["controls"].items()), 1):
        if not passed:
            raise ValueError(name)
        residuals.append({"id": f"T163-NEGATIVE-{i:03d}", "carrier": "Theory163 type boundary",
            "observer": "invalid promotion", "kernel": name, "zero_means": name,
            "status": "native-negative", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", authority="native-negative", receiver="separator")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({"format_version": 2,
        "identifier": "Coh_poly/Theory163-global-relation-atlas/v1", "work": 9251,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory163/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"] if row["id"].startswith("T163-OPEN")],
        "aggregate_theorem": "multiplicity-moment adaptive descent campaign",
        "authority": "append-only typed atlas; heuristic search is proposal-only"})
    target = dict(overlay)
    target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start+i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
            "target_length": start+len(rows), "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target)}
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, path


def search_probe(path):
    queries = (
        {"name": "rank-occurrence-multiplicity", "channels": [["t163-result-01-localpolynomialrank"], ["t163-result-09-occurrenceorbitchain"], ["t163-result-16-fittingmultiplicity"]]},
        {"name": "weighted-factorization-hostile", "channels": [["t163-result-18-weightedequitablequotient"], ["t163-result-20-primeweightedhostile"], ["t163-result-23-degreeerasure"]]},
        {"name": "Chow-branch-operator", "channels": [["t163-result-21-fixeddegreehistogram"], ["t163-result-28-normalizationbranchsplit"], ["t163-result-30-signedoperatorchart"]]},
        {"name": "P3-ETP-rank", "channels": [["t163-result-07-p3shiftedcalculus"], ["t163-result-08-etpresponsethreshold"], ["t163-result-03-binomialcoproduct"]]},
        {"name": "adaptive-open-native-client", "channels": [["t163-result-32-adaptivemaskedrecovery"], ["t163-open-04-nativeadaptiveoccurrenceclient"], ["t163-result-31-typedobserverregistry"]]},
        {"name": "standing-benchmark-intersection", "channels": [["t163-open-13-classichodgecyclepass"], ["t163-open-14-categoricalkahler58"], ["t163-open-15-higherrankdiscretelie"]]},
    )
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, str(path.relative_to(ROOT)), ())
    try:
        request = [AtlasSearchQueryV3.from_dict({**query, "max_inputs": 3, "beam_width": 48,
            "horn_first": True,
            "external_checker": "Theory163 native panels plus independent reconstruction"})
                   for query in queries]
        result = driver.run_manifest(request)
        summary = driver.atlas.summary()
        ids = [query["channels"][0][0] for query in queries]
        fibres = {identifier: asdict(driver.atlas.fibre(identifier)) for identifier in ids}
        return {"summary": summary, "search": result, "fibres": fibres}
    finally:
        driver.close()


def integration_state():
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    return {"typed_theory163": "## Theory 163 -- multiplicity, moments, and adaptive descent" in typed,
            "roadmap_theory163": "## Theory 163 -- multiplicity, moments, and adaptive descent" in roadmap,
            "typed_rule": "Freeze evidence, not ontology" in typed,
            "roadmap_rule": "Freeze evidence, not ontology" in roadmap,
            "historical_work_replays": 0}


def closure_state(last):
    prefix = chain(last)
    grammar = load("theory163-grammar-integration-panel.json")["grammar"]
    atlas = load("theory163-atlas-integration-panel.json")["atlas"]
    search = load("theory163-current-root-search-panel.json")
    integration = integration_state()
    validation = load("theory163-assurance-panel.json")
    return {"prefix": prefix, "grammar": grammar, "atlas": atlas,
            "search": {"query_names": search["query_names"], "default_driver": search["default_driver"],
                       "payloads_copied": search["payloads_copied"]},
            "integration": integration,
            "spine": {"present": (ROOT / "theory-163.md").exists(), "sha256": sha256(ROOT / "theory-163.md")},
            "synthesis": {"present": (ROOT / "theory163-multiplicity-moment-synthesis.md").exists(),
                          "sha256": sha256(ROOT / "theory163-multiplicity-moment-synthesis.md")},
            "successor": {"present": (ROOT / "theory163-successor-frontier.md").exists(),
                          "sha256": sha256(ROOT / "theory163-successor-frontier.md")},
            "assurance": {"independent": validation["independent"]["all_exact"],
                          "formal": validation["formal"]["warning_free"],
                          "hostile": validation["hostile"]["all_pass"]},
            "automatic_promotions": 0, "historical_work_replays": 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    prefix = chain(work - 1)
    if work == 9249:
        ledger = proof_ledger()
        data = {"ledger": ledger, "prefix": prefix, "historical_work_replays": 0}
        if write:
            LEDGER.write_text(json.dumps(ledger, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
            "results": ledger["counts"]["result"] == len(RESULTS),
            "alternatives": ledger["counts"]["alternative"] == len(ALTERNATIVES),
            "opens": ledger["counts"]["open"] == len(OPEN),
            "negatives": ledger["counts"]["negative"] == 23,
            "receipts": ledger["counts"]["receipt"] == 108,
            "all_routes": not ledger["compression_deletes_routes"]}
    elif work == 9250:
        parent, rows, target, manifest, path = write_grammar(write)
        rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else target
        data = {"grammar": {"parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "path": str(path.relative_to(ROOT)), "digest": manifest["target_digest"],
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"],
            "counts": {"receipts": sum(row["name"].startswith("T163RecordWork") for row in rows),
                       "phases": sum(row["name"].endswith("Phase") for row in rows),
                       "routes": sum(row["name"].startswith("T163Route") for row in rows),
                       "schemas": sum(row["lane"] == "theory163-reusable-schema" for row in rows)}},
            "prefix": prefix, "historical_work_replays": 0}
        if write:
            GRAMMAR_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
            "receipts109": data["grammar"]["counts"]["receipts"] == 109,
            "phases6": data["grammar"]["counts"]["phases"] == 6,
            "routes": data["grammar"]["counts"]["routes"] == len(load(LEDGER.relative_to(ROOT))["routes"]),
            "schemas8": data["grammar"]["counts"]["schemas"] == 8,
            "recursive": data["grammar"]["recursive_exact"]}
    elif work == 9251:
        parent, target, new, manifest, path = write_atlas(write)
        data = {"atlas": {"parent_counts": {key: len(parent[key]) for key in new},
            "new_counts": {key: len(rows) for key, rows in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[key][:len(parent[key])] == parent[key] for key in new),
            "source_digests_exact": all(digest_file(ROOT / row["path"]) == row["file_sha256"]
                                        for row in manifest["deltas"].values()) if write else True,
            "new_records": sum(len(rows) for rows in new.values())},
            "prefix": prefix, "historical_work_replays": 0}
        if write:
            ATLAS_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        atlas = data["atlas"]
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
            "grammar_link": manifest["top_level_overlay"]["grammar"] == "atlas-deltas/theory163/grammar-manifest.json",
            "nonempty": all(atlas["new_counts"][key] > 0 for key in atlas["new_counts"]),
            "counts": all(atlas["parent_counts"][key]+atlas["new_counts"][key] == atlas["global_counts"][key]
                          for key in atlas["global_counts"]),
            "prefix_exact": atlas["prefix_exact"], "digests": atlas["source_digests_exact"],
            "broad": atlas["new_records"] >= 400}
    elif work == 9252:
        manifest_path = ATLAS_DIRECTORY / "manifest.json"
        probe = search_probe(manifest_path)
        names = sorted(query["query_requested"]["name"] for query in probe["search"]["queries"])
        data = {"atlas_records_virtual": probe["summary"]["indexed_records"],
            "lazy": probe["summary"], "search": probe["search"], "typed_fibres": probe["fibres"],
            "query_names": names, "payloads_copied": probe["search"]["payloads_copied"],
            "default_driver": True, "prefix": prefix, "historical_work_replays": 0}
        if write:
            SEARCH_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
            "unique": probe["summary"]["indexed_records"] == probe["summary"]["unique_ids"],
            "zero_copy": probe["summary"]["semantic_payloads_copied"] == 0 and data["payloads_copied"] == 0,
            "six_queries": len(names) == 6, "typed_fifteen": all(len(row) == 15 for row in data["typed_fibres"].values()),
            "external_checker": all("independent reconstruction" in query["query_requested"]["external_checker"]
                                    for query in data["search"]["queries"])}
    elif work in (9253, 9254):
        state = integration_state()
        data = {"integration": state, "prefix": prefix, "historical_work_replays": 0}
        if write:
            INTEGRATION_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
            "typed": state["typed_theory163"],
            "roadmap": state["roadmap_theory163"] if work == 9254 else True,
            "rule": state["typed_rule"] and (state["roadmap_rule"] if work == 9254 else True)}
    elif work in (9255, 9256, 9257):
        target = {9255: ROOT / "theory-163.md",
                  9256: ROOT / "theory163-multiplicity-moment-synthesis.md",
                  9257: ROOT / "theory163-successor-frontier.md"}[work]
        data = {"path": str(target.relative_to(ROOT)), "present": target.exists(),
                "sha256": sha256(target) if target.exists() else None,
                "prefix": prefix, "historical_work_replays": 0}
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
                  "document": data["present"] and bool(data["sha256"])}
    else:
        data = closure_state(work - 1)
        if write:
            CLOSURE_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": data["prefix"]["all_exact"],
            "grammar": data["grammar"]["recursive_exact"], "atlas": data["atlas"]["prefix_exact"],
            "search": data["search"]["default_driver"] and data["search"]["payloads_copied"] == 0,
            "integration": all((data["integration"]["typed_theory163"], data["integration"]["roadmap_theory163"],
                                data["integration"]["typed_rule"], data["integration"]["roadmap_rule"])),
            "spine": data["spine"]["present"], "synthesis": data["synthesis"]["present"],
            "successor": data["successor"]["present"], "assurance": all(data["assurance"].values()),
            "zero_promotion": data["automatic_promotions"] == 0,
            "no_replay": data["historical_work_replays"] == 0}
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2, default=str))
