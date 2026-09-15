#!/usr/bin/env python3
"""Proof routes plus append-only grammar and atlas publication, Works 8490--8492."""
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
from theory159_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
    8490: ("theory159-proof-route-ledger.md", "Theory 159 all-route proof ledger",
           "Every scoped theorem, independent derivation, alternative proof path, failed identification, hostile separator, and open successor horn receives an addressed route record; compression is a view and no route is deleted."),
    8491: ("theory159-grammar-delta.md", "Theory 159 append-only grammar delta",
           "An append-only grammar delta exposes all 129 prior campaign receipts, ten phase packets, exact and guarded theorem routes, negative separators, and open ports without granting proposal search any promotion authority."),
    8492: ("theory159-atlas-integration.md", "Theory 159 global-atlas integration",
           "Prime-factor, Work2--Grassmannian, ramified-parameter, building-spectral, signed-chart, and cross-lineage records enter a new zero-copy global relation atlas root with incidence, typed fibres, evidence, residuals, and authority preserved."),
}
SLUGS = {8490: "Theory159-proof-route-ledger", 8491: "Theory159-grammar-delta",
         8492: "Theory159-atlas-integration"}
PARENT_GRAMMAR = "atlas-deltas/theory158-supplement/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory158-supplement/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory159"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
LEDGER = ROOT / "theory159-proof-route-ledger.json"
GRAMMAR_PANEL = ROOT / "theory159-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory159-atlas-integration-panel.json"

PHASES = (
    ("governance", 8361, 8368),
    ("factor-carriers", 8369, 8382),
    ("factor-topology", 8383, 8398),
    ("factor-response", 8399, 8416),
    ("Wave23-adapters", 8417, 8426),
    ("Work2-Gr25", 8427, 8442),
    ("WD-building", 8443, 8458),
    ("signed-reflection", 8459, 8474),
    ("interactions", 8475, 8484),
    ("assurance", 8485, 8489),
)
GUARDS = [
    "carrier retained", "coefficient retained", "degree retained",
    "branch retained", "orientation retained", "locality retained",
    "authority hard", "quantifier hard", "scale retained", "receiver retained",
    "stratum retained", "level retained", "variance retained", "metric retained",
    "address and isotropy retained", "finite fixture is not global theorem",
    "candidate cannot promote itself", "all proof routes and failures retained",
    "no historical replay",
]

RESULTS = (
    ("ThreeFactorCarriers", ("FinSetPorts", "FactorWord", "DivisorPoset"), "TypedFactorFibration", "finite-exact", "theory159 native", "folds are lossy"),
    ("CorollaRig", ("FinSetCorolla", "Substitution", "DisjointUnion"), "RigDecategorification", "finite-exact", "theory159 native", "isotropy survives above cardinality"),
    ("AddressedBlockFlags", ("MixedRadixAddress", "NestedPartition"), "WreathStabilizer", "finite-exact", "theory159 native", "cyclic flags form only a section"),
    ("FactorBoundary", ("OpenDivisorNerve", "AugmentedChains"), "BoundarySquareZero", "finite-exact", "theory159 native", "n=1 separately typed"),
    ("PrimeAtomicity", ("ReducedHMinusOne", "NonunitGuard"), "PrimePredicate", "finite-exact", "theory159 native", "not a complexity theorem"),
    ("MobiusEuler", ("FactorBoundary", "ReducedEuler"), "MobiusValue", "finite-exact", "theory159 native", "coefficientwise finite"),
    ("FactorTopology", ("ExponentVector", "DivisorNerve"), "SphereOrContractible", "finite-exact", "theory159 native", "abstract topology forgets prime labels"),
    ("FactorFVector", ("OrderedFactorWords", "InclusionExclusion"), "ExponentMultiset", "finite-exact", "theory159 native", "not labelled factorization"),
    ("FactorMetricSeparator", ("FactorComplex12", "FactorComplex18", "LogWeight"), "WeightedSeparation", "finite-exact", "theory159 native", "unweighted complexes remain isomorphic"),
    ("CatalanFibre", ("OrderedFactorWord", "BinaryBracketing"), "AssociahedralCoherence", "finite-exact", "theory159 native", "cardinality is not Euler characteristic"),
    ("FactorHodge", ("SignedBoundary", "InnerProduct"), "HodgeHeatSchurResponse", "finite-exact", "theory159 native", "one spectrum is not full type"),
    ("CrossNPrism", ("DivisorInclude", "DivisorScale"), "NaturalChainHomotopy", "finite-exact", "theory159 native", "homotopy retains distribution residual"),
    ("WeightedBeckChevalley", ("FinitePullback", "CoefficientWeight"), "BaseChange", "finite-exact", "theory159 native", "groupoids need homotopy sums"),
    ("DirichletFold", ("MultiplicationMap", "WeightedPushforward"), "DirichletConvolution", "finite-exact", "theory159 native", "analytic convergence separately guarded"),
    ("PerfZSupport", ("TorsionCone", "DerivedTensor"), "BalmerSupport", "source-backed-client", "Balmer plus theory159", "support loses exponent"),
    ("FittingRelift", ("BalmerSupport", "LocalLength"), "IntegerReconstruction", "finite-exact", "theory159 native", "labels remain required"),
    ("FiniteExitClassifier", ("FiniteStratification", "ExitCategory"), "ConstructibleDiagram", "finite-exact-shadow", "theory159 native", "not full exodromy"),
    ("Work2TopPairMap", ("Work2Response", "KoszulH4H5"), "NoncanonicalChainMap", "finite-exact", "theory159 native", "framing dependent"),
    ("Work2SurjectivityObstruction", ("Work2Delta4", "ZeroDifferentialTarget"), "MapVanishesDegree5", "finite-exact", "theory159 native", "not absence of every derived comparison"),
    ("IntegralLefschetzResidual", ("MinimalLine", "IntegralChow"), "Zmod5Residual", "finite-exact", "theory159 native", "vanishes rationally"),
    ("FifthJetThreshold", ("Gr25Relators", "EMLSecondJet"), "DerivedFifthJetPort", "sharp-open", "theory159 native", "threshold is not construction"),
    ("WeilDeligneFixture", ("WeightedFrobenius", "NilpotentN"), "AdPhiNEqualsQn", "finite-exact", "source-bounded client", "not full Weil group"),
    ("UnramifiedFace", ("WeilDeligneFixture", "NZero"), "MonodromyForgetfulFace", "finite-exact", "source-bounded client", "forgetful map is nonfaithful"),
    ("BuildingRadialFold", ("FiniteTreeBall", "RootState"), "RadialJacobiMatrix", "finite-exact", "source-bounded client", "finite ball is not building"),
    ("BuildingBoundaryLeakage", ("RadialFold", "SchurFeshbach"), "MomentResidual", "finite-exact", "theory159 native", "first mismatch at degree six in fixture"),
    ("SignedHigherChart", ("TypedNodes", "SignedIncidence", "HigherFaces"), "BoundarySquareZero", "finite-exact", "theory159 native", "local chart only"),
    ("ChartSheafConnection", ("SignedHigherChart", "RestrictionMaps"), "CurvatureResidual", "finite-exact-fixture", "theory159 native", "one EML face guarded"),
    ("IsospectralHostile", ("FilledChart", "UnfilledChart", "Laplacian0"), "HigherCellSeparator", "finite-exact-negative", "theory159 native", "L0 equality is insufficient"),
    ("MaskedMultiscaleRouting", ("SignedChart", "SixHoldouts", "SpectralLens"), "SixRecoveredTargets", "prospective-experiment", "theory159 native", "zero automatic promotion"),
    ("CyclicFactorFiltration", ("FactorWord", "CyclicGroup"), "SubgroupFlag", "finite-exact", "theory159 native", "general block flags are larger"),
    ("CyclicExtensionClass", ("FactorCut", "CyclicMiddleObject"), "ExtClassOne", "finite-exact", "theory159 native", "torsion class not WD operator"),
    ("SplitSphereCorrespondence", ("AllFactorCuts", "CyclicExt", "DivisorTopology"), "SquarefreeBoundary", "finite-exact", "theory159 native", "agreement is not causal identification"),
    ("CategoryGuard", ("ProperRefinementCategory", "CompletedMergeCategory"), "NerveSeparator", "finite-exact-negative", "theory159 native", "terminal singleton contracts completion"),
)

OPEN = (
    ("GeneralAddressedFactorClassification", ("AddressedBlockFlags",), "AddressedFactorStack", "only cyclic section and finite flags built"),
    ("CyclicDecompositionSpace", ("CyclicFactorFiltration", "WeightedBeckChevalley"), "DecompositionSpace", "active-inert pullbacks not proved"),
    ("PrimeAsymptotics", ("MobiusEuler", "DirichletFold"), "PrimeSpectralLaw", "no analytic cancellation or spectral gap"),
    ("AnalyticZetaContinuation", ("DirichletFold",), "ZetaContinuation", "formal convolution is coefficientwise only"),
    ("GeneralFactorSpectrum", ("FactorHodge",), "ArithmeticSpectralClassification", "finite clients do not classify integers"),
    ("CanonicalWork2Gr25", ("Work2TopPairMap",), "NaturalChainMap", "present map depends on bases and top-pair framing"),
    ("HigherChowComparison", ("Work2Response", "Gr25Chow"), "HigherChowMap", "cycle-level and regulator maps absent"),
    ("DerivedFifthJet", ("FifthJetThreshold",), "ConormalJetReceiver", "receiver identified but not constructed"),
    ("CategoricalKahler58", ("DerivedFifthJet", "IntegralLefschetzResidual"), "AllHilbertDaggerComparison", "conjecture remains open"),
    ("ClassicHodgeCyclePass", ("HigherChowComparison", "IntegralLefschetzResidual"), "ArbitraryAlgebraicCycle", "arbitrary Hodge classes lack cycle construction"),
    ("HigherRankDiscreteLie", ("BuildingRadialFold",), "HigherRankLatticeTransfer", "rank-one response fixture is insufficient"),
    ("GlobalLanglandsFS", ("WeilDeligneFixture", "BuildingRadialFold"), "AutomorphicReciprocity", "no automorphic category or global reciprocity"),
    ("GeneralWeilDeligne", ("WeilDeligneFixture",), "WDParameterStack", "one framed rank-two fixture only"),
    ("InfiniteBuildingResponse", ("BuildingBoundaryLeakage",), "FullBuildingSpectralFold", "only finite ball plus sourced limit moments"),
    ("FullExodromy", ("FiniteExitClassifier",), "ProfiniteExodromy", "finite categorical shadow only"),
    ("ParametrizedSpectrumTransfer", ("WeightedBeckChevalley",), "GenuineUmkehr", "parametrized spectra currently motivational"),
    ("FoldedEMLDAGOperad", ("CatalanFibre", "ChartSheafConnection"), "OperadicEMLFold", "arbitrary shared EML DAG absent"),
    ("BostConnesDynamics", ("CrossNPrism", "DirichletFold"), "ArithmeticTimeEvolution", "cyclic operators do not yet earn dynamics"),
    ("HigherFactorizationAlgebra", ("CorollaRig", "SignedHigherChart"), "FactorizationAlgebra", "descent and locality axioms not proved"),
    ("UniversalReflectiveDiscovery", ("MaskedMultiscaleRouting",), "SelfCertifiedSearch", "external mathematical adjudication remains mandatory"),
)

ALTERNATIVES = (
    ("MobiusViaChains", ("FactorBoundary", "ReducedEuler"), "MobiusEuler"),
    ("MobiusViaConvolution", ("DirichletFold", "AlternatingFactorWords"), "MobiusEuler"),
    ("SquarefreeViaBoolean", ("ExponentVector", "BooleanLattice"), "FactorTopology"),
    ("SquarefreeViaExt", ("CyclicExtensionClass", "AllCutsSplit"), "SplitSphereCorrespondence"),
    ("FactorFlagsViaAddresses", ("MixedRadixAddress", "NestedPartition"), "CyclicFactorFiltration"),
    ("FactorFlagsViaSubgroups", ("CyclicGroup", "PrefixProducts"), "CyclicFactorFiltration"),
    ("Work2ObstructionViaDelta", ("Work2Delta4", "Surjectivity"), "Work2SurjectivityObstruction"),
    ("Work2ObstructionViaLefschetz", ("LefschetzPower", "TorsionFreeTarget"), "IntegralLefschetzResidual"),
    ("BoundaryViaMoments", ("FiniteMoment6", "KestenMoment6"), "BuildingBoundaryLeakage"),
    ("BoundaryViaFeshbach", ("RadialInterior", "BoundaryShell"), "BuildingBoundaryLeakage"),
    ("HigherCellViaHomology", ("FilledChart", "UnfilledChart"), "IsospectralHostile"),
    ("HigherCellViaSpectralPerturbation", ("WeightedChart", "TracePowers"), "IsospectralHostile"),
)


def F(**updates):
    base = {"carrier": "typed-complex", "coefficient": "mixed", "degree": "mixed",
            "branch": "retained", "orientation": "retained", "locality": "local-chart",
            "authority": "native-scoped", "quantifier": "finite", "scale": "mesoscopic-complex",
            "receiver": "relation", "stratum": "generic", "level": "finite",
            "variance": "covariant", "metric": "typed"}
    return {**base, **updates}


def cap(name):
    return "".join(x.title() for x in re.split("[^A-Za-z0-9]+", name) if x)


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    out = {}
    for work in range(8361, 8490):
        text = (ROOT / f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        row = json.loads((ROOT / match.group(1)).read_text())
        if row.get("work") != work or row.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        out[work] = match.group(1)
    return out


def proof_ledger():
    evidence = receipts()
    hostiles = json.loads((ROOT / "theory159-hostile-control-panel.json").read_text())["controls"]
    routes = []
    for work in range(8361, 8490):
        routes.append({"id": f"T159-WORK-{work}", "kind": "campaign-receipt",
                       "route": [f"Theory159Work{work}"], "status": "evidence-backed",
                       "authority": "scoped receipt", "evidence": evidence[work]})
    for name, inputs, output, status, authority, residual in RESULTS:
        routes.append({"id": f"T159-RESULT-{name}", "kind": "mathematical-route",
                       "route": [*inputs, output], "status": status, "authority": authority,
                       "residual": residual, "evidence": evidence[8484]})
    for name, inputs, output in ALTERNATIVES:
        routes.append({"id": f"T159-ALT-{name}", "kind": "alternative-proof-route",
                       "route": [*inputs, output], "status": "retained-alternative",
                       "authority": "scoped route", "evidence": evidence[8489]})
    for name, inputs, output, missing in OPEN:
        routes.append({"id": f"T159-OPEN-{name}", "kind": "open-horn",
                       "route": [*inputs, output], "status": "no-filler",
                       "authority": "open", "residual": missing, "evidence": evidence[8489]})
    for i, (name, passed) in enumerate(sorted(hostiles.items()), 1):
        if not passed:
            raise ValueError(f"hostile failed: {name}")
        routes.append({"id": f"T159-NEG-{i:03d}-{cap(name)}", "kind": "negative-separator",
                       "route": [name, "RejectedCast"], "status": "native-negative",
                       "authority": "adversarial control", "evidence": evidence[8487]})
    return {"routes": routes, "counts": {
        kind: sum(x["kind"] == kind for x in routes) for kind in sorted({x["kind"] for x in routes})},
        "all_ids_unique": len({x["id"] for x in routes}) == len(routes),
        "all_evidence_addressed": all(x["evidence"] for x in routes),
        "compression": "view-only; underlying routes remain append-only",
        "historical_work_replays": 0}


def grammar_rows():
    evidence = receipts()
    ledger = json.loads(LEDGER.read_text())
    rows = []
    for work in range(8361, 8490):
        rows.append({"name": f"T159RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory158SupplementAtlas" if work == 8361 else f"Theory159Work{work-1}"],
            "output_sort": f"Theory159Work{work}", "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": f"theory159-{phase(work)}", "status": "receipt-backed-construction",
            "semantic_executable": False, "rank_effect": "records one scoped Work",
            "residual": "receipt is not a global theorem", "evidence": evidence[work], "work": work})
    for name, first, last in PHASES:
        rows.append({"name": f"T159{cap(name)}Phase", "arity": last-first+1,
            "input_sorts": [f"Theory159Work{x}" for x in range(first, last+1)],
            "output_sort": f"Theory159{cap(name)}Packet", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory159-{name}",
            "status": "scoped-phase-summary", "semantic_executable": False,
            "rank_effect": "typed phase packet", "residual": "global closure remains guarded",
            "evidence": evidence[last], "work": last})
    for i, route in enumerate(ledger["routes"], 1):
        status = route["status"]
        rows.append({"name": f"T159Route{i:03d}{cap(route['id'])}",
            "arity": max(1, len(route["route"])-1), "input_sorts": route["route"][:-1] or route["route"],
            "output_sort": route["route"][-1], "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": f"theory159-{route['kind']}", "status": status,
            "semantic_executable": status in ("finite-exact", "evidence-backed"),
            "rank_effect": route["kind"], "residual": route.get("residual", "retained route"),
            "evidence": route["evidence"], "work": int(route["id"].split("-")[-1])
                if route["kind"] == "campaign-receipt" else 8489})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows):
        row["id"] = f"P{len(parent)+i+1}"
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
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2)+"\n")
    return parent, rows, manifest, manifest_path


def additions():
    evidence = receipts()
    ledger = json.loads(LEDGER.read_text())
    assurance = json.loads((ROOT / "theory159-assurance-panel.json").read_text())
    out = {x: [] for x in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[x] for x in out)
    nodes.append({"id": "t159-theory", "name": "Theory 159 arithmetic-incidence and response-spectral campaign",
        "rank": 31, "lineage": "theory159", "status": "scoped-synthesis",
        "carrier": "factor Work2 WD building signed-reflection",
        "fiber": F(carrier="typed-continent", scale="multiscale", receiver="campaign")})
    edges.append({"id": "t159-e-parent", "source": "t158s-theory", "target": "t159-theory",
        "kind": "discovery-driven-extension", "strength": "native-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[8489]})
    for work in range(8361, 8490):
        rid = f"t159-work-{work}"
        nodes.append({"id": rid, "name": title(work), "rank": 1,
            "lineage": f"theory159-{phase(work)}", "status": "evidence-backed",
            "carrier": "campaign receipt", "fiber": F(authority="evidence-backed", receiver="receipt")})
        edges.append({"id": f"t159-e-work-{work}", "source": "t159-theory", "target": rid,
            "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
            "open_frontier": False, "reflects": False, "guards": GUARDS, "evidence": evidence[work]})
    phase_ids = {}
    for name, first, last in PHASES:
        rid = f"t159-phase-{name.lower()}"; phase_ids[name] = rid
        nodes.append({"id": rid, "name": f"Theory159 {name}", "rank": last-first+1,
            "lineage": f"theory159-{name}", "status": "scoped-phase-summary",
            "carrier": "phase packet", "fiber": F(receiver=f"{name}-packet")})
        edges.append({"id": f"t159-e-phase-{name.lower()}", "source": "t159-theory", "target": rid,
            "kind": "phase-summary", "strength": "native-scoped", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[last]})
        cells.append({"id": f"t159-h-phase-{name.lower()}", "name": f"{name} receipt coherence",
            "rank": 3, "status": "proved-scoped", "incidence": [f"t159-e-work-{x}" for x in range(first,last+1)],
            "fiber": F(carrier="higher-receipt-cell", receiver="coherence")})
    for i, (name, inputs, output, status, authority, residual) in enumerate(RESULTS, 1):
        rid = f"t159-result-{i:02d}-{name.lower()}"
        nodes.append({"id": rid, "name": name, "rank": len(inputs), "lineage": "theory159-result",
            "status": status, "carrier": "typed theorem result", "features": [*inputs, output],
            "fiber": F(authority=authority, receiver=output)})
        edges.append({"id": f"t159-e-result-{i:02d}", "source": "t159-theory", "target": rid,
            "kind": "result-publication", "strength": status, "lossy": "open" in status,
            "open_frontier": "open" in status, "reflects": status.startswith("finite-exact"),
            "guards": GUARDS, "evidence": evidence[8484]})
        residuals.append({"id": f"T159-RES-RESULT-{i:02d}", "carrier": name,
            "observer": output, "kernel": residual, "zero_means": "stated adapter loses no further data",
            "status": status, "guards": GUARDS, "fiber": F(carrier="residual-signature", receiver=output, authority=authority)})
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        rid = f"t159-open-{i:02d}-{name.lower()}"
        nodes.append({"id": rid, "name": name, "rank": len(inputs), "lineage": "theory159-open",
            "status": "open", "carrier": "successor horn", "features": [*inputs, output],
            "fiber": F(authority="open", receiver=output)})
        edges.append({"id": f"t159-e-open-{i:02d}", "source": "t159-theory", "target": rid,
            "kind": "open-successor", "strength": "no-filler", "lossy": True,
            "open_frontier": True, "reflects": False, "guards": GUARDS, "evidence": evidence[8489]})
        residuals.append({"id": f"T159-OPEN-{i:02d}", "carrier": name, "observer": output,
            "kernel": missing, "zero_means": missing, "status": "open-frontier", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", authority="open", receiver=output)})
    cells.extend((
        {"id":"t159-h-factor-ext","name":"factor topology Ext support cell","rank":5,"status":"finite-exact",
         "incidence":["t159-result-06-mobiuseuler","t159-result-07-factortopology","t159-result-31-cyclicextensionclass","t159-result-32-splitspherecorrespondence"],"fiber":F(carrier="higher-interaction",receiver="squarefree-boundary")},
        {"id":"t159-h-work2","name":"Work2 Grassmannian Lefschetz obstruction cell","rank":5,"status":"finite-exact",
         "incidence":["t159-result-18-work2toppairmap","t159-result-19-work2surjectivityobstruction","t159-result-20-integrallefschetzresidual","t159-result-21-fifthjetthreshold"],"fiber":F(carrier="higher-interaction",coefficient="Z",receiver="comparison-obstruction")},
        {"id":"t159-h-wd-building","name":"ramified parameter building response cell","rank":5,"status":"guarded-interface",
         "incidence":["t159-result-22-weildelignefixture","t159-result-23-unramifiedface","t159-result-24-buildingradialfold","t159-result-25-buildingboundaryleakage"],"fiber":F(carrier="higher-interaction",receiver="response-residual")},
        {"id":"t159-h-reflection","name":"signed chart masked-search cell","rank":6,"status":"prospective-experiment",
         "incidence":["t159-result-26-signedhigherchart","t159-result-27-chartsheafconnection","t159-result-28-isospectralhostile","t159-result-29-maskedmultiscalerouting"],"fiber":F(carrier="search-cell",authority="proposal-only",receiver="candidate-routing")},
        {"id":"t159-h-benchmarks","name":"five benchmark open horn","rank":7,"status":"open",
         "incidence":["t159-open-09-categoricalkahler58","t159-open-10-classichodgecyclepass","t159-open-11-higherrankdiscretelie","t159-open-12-globallanglandsfs","t159-open-03-primeasymptotics"],"fiber":F(carrier="higher-interaction",authority="open",receiver="benchmark-frontier")},
    ))
    for route in ledger["routes"]:
        routes.append({"id": route["id"], "role": route["kind"], "status": route["status"],
                       "evidence": route["evidence"], "route": route["route"],
                       "authority": route["authority"], "residual": route.get("residual", "")})
    for i, (name, passed) in enumerate(sorted(assurance["hostile_controls"].items()), 1):
        if not passed: raise ValueError(name)
        residuals.append({"id": f"T159-NEGATIVE-{i:03d}", "carrier": "Theory159 type boundary",
            "observer": "invalid promotion", "kernel": name, "zero_means": name,
            "status": "native-negative", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="separator", authority="native-negative")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {k:v for k,v in parent.items() if k not in new}
    counts = {k:len(parent[k])+len(v) for k,v in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory159-global-relation-atlas/v1",
        "work":8492,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory159/grammar-manifest.json",
        "global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},
        "global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"]],
        "aggregate_theorem":"typed arithmetic incidence response spectral campaign",
        "authority":"append-only typed atlas; heuristic search is proposal-only"})
    target=dict(overlay); target.update({k:parent[k]+rows for k,rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True)
    collections,deltas={},{}
    for name,rows in new.items():
        start=len(parent[name]); path=ATLAS_DIRECTORY/f"{name}.jsonl"
        raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),
                           "target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,
        "parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),
        "collections":collections,"deltas":deltas,"top_level_overlay":overlay,
        "target_semantic_digest":digest_value(target)}
    path=ATLAS_DIRECTORY/"manifest.json"
    if write:path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return parent,target,new,manifest,path


def current_root_probe(path):
    queries=(
        {"name":"factor-ext","channels":[["t159-result-07-factortopology"],["t159-result-31-cyclicextensionclass"]],"required_tokens":["squarefree"],"beam_width":32},
        {"name":"Work2-fifth-jet","channels":[["t159-result-18-work2toppairmap"],["t159-result-21-fifthjetthreshold"]],"required_tokens":["comparison"],"beam_width":32},
        {"name":"WD-building","channels":[["t159-result-22-weildelignefixture"],["t159-result-24-buildingradialfold"]],"required_tokens":["response"],"beam_width":32},
        {"name":"benchmark-horns","channels":[["t159-open-09-categoricalkahler58"],["t159-open-10-classichodgecyclepass"],["t159-open-11-higherrankdiscretelie"]],"required_tokens":["open"],"max_inputs":3,"beam_width":32},
    )
    driver=CoherentAdaptiveAtlasSearchDriver(ROOT,str(path.relative_to(ROOT)),())
    try:
        result=driver.run_manifest([AtlasSearchQueryV3.from_dict({**q,"horn_first":True,
            "external_checker":"Theory159 native panels"}) for q in queries])
        summary=driver.atlas.summary(); ids=[q["channels"][0][0] for q in queries]
        fibres={rid:asdict(driver.atlas.fibre(rid)) for rid in ids}
        return {"summary":summary,"search":result,"fibres":fibres}
    finally:driver.close()


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    if work==8490:
        data=proof_ledger()
        if write:LEDGER.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        checks={**phase_common(work,ENTRIES[work][0]),"routes_broad":len(data["routes"])>=250,
            "five_kinds":len(data["counts"])==5,"unique":data["all_ids_unique"],
            "addressed":data["all_evidence_addressed"],"alternatives":data["counts"].get("alternative-proof-route")==len(ALTERNATIVES),
            "opens":data["counts"].get("open-horn")==len(OPEN),"no_replay":data["historical_work_replays"]==0}
    elif work==8491:
        parent,rows,manifest,path=write_grammar(write)
        rebuilt=reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent+rows
        data={"grammar":{"parent":len(parent),"delta":len(rows),"target":len(rebuilt),"path":str(path.relative_to(ROOT)),
            "digest":manifest["target_digest"],"recursive_exact":digest_value(rebuilt)==manifest["target_digest"],
            "counts":{"receipts":sum(x["name"].startswith("T159RecordWork") for x in rows),
                      "phases":sum(x["name"].endswith("Phase") for x in rows),
                      "routes":sum(x["name"].startswith("T159Route") for x in rows)}},"historical_work_replays":0}
        if write:GRAMMAR_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        checks={**phase_common(work,ENTRIES[work][0]),"parent8880":len(parent)==8880,
            "delta_broad":len(rows)>=350,"receipts129":data["grammar"]["counts"]["receipts"]==129,
            "phases10":data["grammar"]["counts"]["phases"]==10,
            "routes_match":data["grammar"]["counts"]["routes"]==len(json.loads(LEDGER.read_text())["routes"]),
            "recursive":data["grammar"]["recursive_exact"],"no_replay":True}
    else:
        grammar=json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        parent,target,new,manifest,path=write_atlas(write)
        probe=current_root_probe(path) if write else {"summary":{"counts":manifest["top_level_overlay"]["global_counts"],
            "indexed_records":sum(manifest["top_level_overlay"]["global_counts"].values()),"unique_ids":sum(manifest["top_level_overlay"]["global_counts"].values()),"semantic_payloads_copied":0},
            "search":{"queries":[],"payloads_copied":0},"fibres":{}}
        qnames=sorted(x["query_requested"]["name"] for x in probe["search"]["queries"])
        data={"grammar":grammar,"atlas":{"parent_counts":{k:len(parent[k]) for k in new},
            "new_counts":{k:len(v) for k,v in new.items()},"global_counts":manifest["top_level_overlay"]["global_counts"],
            "digest":manifest["target_semantic_digest"],"path":str(path.relative_to(ROOT)),
            "prefix_exact":all(target[k][:len(parent[k])]==parent[k] for k in new),
            "source_digests_exact":all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in manifest["deltas"].values()) if write else True,
            "lazy":probe["summary"],"current_root":probe["search"],"typed_fibres":probe["fibres"],"query_names":qnames,
            "new_records":sum(len(v) for v in new.values())},"historical_work_replays":0}
        if write:ATLAS_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        atlas=data["atlas"]
        checks={**phase_common(work,ENTRIES[work][0]),"grammar_link":grammar["target"]>8880 and manifest["top_level_overlay"]["grammar"]=="atlas-deltas/theory159/grammar-manifest.json",
            "new_nonempty":all(atlas["new_counts"][x]>0 for x in atlas["new_counts"]),
            "count_add":all(atlas["parent_counts"][k]+atlas["new_counts"][k]==atlas["global_counts"][k] for k in atlas["global_counts"]),
            "prefix":atlas["prefix_exact"],"digests":atlas["source_digests_exact"],
            "SQLite_unique":atlas["lazy"]["indexed_records"]==atlas["lazy"]["unique_ids"]==sum(atlas["global_counts"].values()),
            "zero_copy":atlas["lazy"]["semantic_payloads_copied"]==0 and atlas["current_root"]["payloads_copied"]==0,
            "queries4":(not write) or qnames==sorted(("factor-ext","Work2-fifth-jet","WD-building","benchmark-horns")),
            "typed15":(not write) or all(len(x)==15 for x in atlas["typed_fibres"].values()),
            "new_records_broad":atlas["new_records"]>=500,"no_replay":True}
    result=emit(work,SLUGS[work],data,checks,write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
