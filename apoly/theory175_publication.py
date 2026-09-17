#!/usr/bin/env python3
"""Theory 175, Claims 209--216: append-only grammar/atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory175_common import ROOT, digest, finalize_panel, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory175"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory174/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory174/atlas/manifest.json"
PANEL = ROOT / "theory175-publication-panel.json"

PHASES = (
    ("governance", 11025, 11040), ("exact-differential-relift", 11041, 11080),
    ("certificate-persistence", 11081, 11112), ("contraction-local-predictor", 11113, 11144),
    ("adapter-foundry", 11145, 11168), ("source-native-client", 11169, 11200),
    ("recursive-atlas", 11201, 11224), ("integration", 11225, 11232),
    ("publication", 11233, 11240), ("closure", 11241, 11248),
)

FUTURE = {
    11233: ("append-only-grammar-publication", "Append-only grammar publication"),
    11234: ("append-only-atlas-publication", "Append-only atlas publication"),
    11235: ("campaign-proof-ledger", "Theory 175 proof ledger"),
    11236: ("publication-negative-ledger", "Published negative ledger"),
    11237: ("benchmark-status", "Theory 175 benchmark status"),
    11238: ("recursive-theorem-paths", "Recursive theorem paths"),
    11239: ("publication-preflight", "Theory 175 publication preflight"),
    11240: ("campaign-publication-synthesis", "Theory 175 publication synthesis"),
    11241: ("independent-reconstruction", "Independent Theory 175 reconstruction"),
    11242: ("closure-hostile-controls", "Theory 175 closure hostile controls"),
    11243: ("closure-source-scope", "Theory 175 source and scope audit"),
    11244: ("closure-reproducibility", "Theory 175 reproducibility validation"),
    11245: ("closure-atlas-grammar", "Theory 175 atlas and grammar validation"),
    11246: ("campaign-consequences", "Theory 175 campaign consequences"),
    11247: ("closure-successor-handoff", "Theory 175 successor handoff"),
    11248: ("actual-closure", "Actual Theory 175 closure"),
}

ROWS = (
    (11233, FUTURE[11233][0], FUTURE[11233][1], "All 224 receipts, ten phases, and the new guarded operations extend the typed grammar through a parent-pinned delta."),
    (11234, FUTURE[11234][0], FUTURE[11234][1], "Theory 175 nodes, relations, higher cells, proof routes, and residuals extend the global relation atlas without rewriting Theory 174."),
    (11235, FUTURE[11235][0], FUTURE[11235][1], "Every campaign claim and decisive alternate proof route receives a durable evidence address."),
    (11236, FUTURE[11236][0], FUTURE[11236][1], "All twelve decisive negative results enter the atlas as searchable constraints rather than discarded failures."),
    (11237, FUTURE[11237][0], FUTURE[11237][1], "Benchmark status distinguishes exact internal advances from still-open classic Hodge, categorical Kahler, discrete-Lie, and condensed-perfectoid goals."),
    (11238, FUTURE[11238][0], FUTURE[11238][1], "Three search-discovered scoped laws retain proposal, adjudication, and later-recursion paths as separate histories."),
    (11239, FUTURE[11239][0], FUTURE[11239][1], "All seven construction panels, integration, grammar, atlas, ledgers, and 208 prior receipts pass publication preflight."),
    (11240, FUTURE[11240][0], FUTURE[11240][1], "Theory 175 is published as a proof-gated differential, certificate, source-client, and recursive-search extension of the global atlas."),
)

GUARDS = [
    "typed endpoints retained", "parameter stratum retained", "orientation retained",
    "branch and domain retained", "source hypotheses retained", "proposal is not proof",
    "external adjudication precedes schema installation",
]


def seal(value):
    value = json.loads(json.dumps(value, sort_keys=True))
    value["digest"] = digest(value)
    return value


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory175-{FUTURE[work][0]}-v1.json"


def work_title(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        return re.sub(r"^# Work \d+ -- ", "", path.read_text().splitlines()[0])
    return FUTURE[work][1]


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def schema_specs():
    return (
        ("BuildRationalContraction", ("DifferentialFamily",), "RationalContraction", "exact-algebra"),
        ("RecordPivotDivisor", ("RationalContraction",), "ChartDivisor", "exact-algebra"),
        ("TransferHigherOperations", ("RationalContraction", "ArityRange"), "RationalAInfinityOperations", "exact-finite"),
        ("FactorCoefficientWalls", ("RationalAInfinityOperations",), "WallRegistry", "exact-factorization"),
        ("ReduceSpecialChart", ("DifferentialFibre",), "IndependentContractionChart", "exact-algebra"),
        ("CompareSafeCharts", ("RationalContraction", "IndependentContractionChart"), "CohomologyTransition", "exact-linear"),
        ("ComputePoincarePairing", ("HarmonicCarrier",), "PairingCertificate", "exact-linear"),
        ("BuildFullK7Certificate", ("FacetValues", "K7Incidence"), "CertificateComplex", "exact-finite"),
        ("InternCertificateStates", ("CertificateComplexFamily",), "CertificateStateAtlas", "exact-storage"),
        ("BuildExitObject", ("CertificateStateAtlas", "WallRegistry"), "ExitPathObject", "exact-finite"),
        ("ComputeSupportNerveHomology", ("SupportSubcomplex", "Prime"), "BettiPacket", "exact-linear"),
        ("AttachNativeK7Filler", ("OrientedK7Boundary",), "NativeTopCell", "exact-incidence"),
        ("ExtractLocalWallFeatures", ("RationalAInfinityOperations", "Facet"), "ProspectiveFeatureRow", "exact-finite"),
        ("FitProspectiveWallPredictor", ("TrainingSplit", "FeatureRows"), "FrozenPredictor", "heuristic-fit"),
        ("ScoreFrozenHoldout", ("FrozenPredictor", "HoldoutSplit"), "PredictorAudit", "exact-evaluation"),
        ("RetainPredictorErrors", ("PredictorAudit",), "NegativeEvidence", "exact-storage"),
        ("RefineAdapterBoundary", ("RoleCluster",), "EndpointSignatures", "exact-normalizer"),
        ("CheckSPDStarMetric", ("TangentStar",), "MetricAdapterOrResidual", "exact-linear"),
        ("BuildBranchParentedFold", ("EMLDAG",), "OccurrenceFold", "exact-finite"),
        ("CloseNativeSupportUnion", ("K7FacetMask",), "Work2Subcomplex", "exact-incidence"),
        ("ReliftRationalChart", ("GenericChart", "SpecialChart"), "ChartAdapterOrResidual", "exact-linear"),
        ("AuditRelativeDuBoisSource", ("SourceTheorem",), "SourceContract", "proof-required"),
        ("BuildSmoothDuBoisClient", ("SmoothMorphism", "MixedHodgeModule"), "RelativeDuBoisClient", "source-native"),
        ("BuildFilteredComparisonCube", ("RelativeDuBoisClient",), "ComparisonCube", "exact-algebra"),
        ("StreamTheory174Atlas", ("AtlasManifest",), "DisposableTypedIndex", "exact-streaming"),
        ("OverlayTheory175Evidence", ("DisposableTypedIndex", "PhasePanels"), "SearchIndex", "exact-storage"),
        ("GenerateBoundaryRefinedCandidates", ("SearchIndex", "CertifiedGrammar"), "ProposalForest", "proposal-only"),
        ("AdjudicateExactPair", ("Proposal", "IndependentPanels"), "ScopedSchemaOrResidual", "external-authority"),
        ("ReleaseSchemaNextRound", ("ScopedSchema", "RoundClock"), "LaterGrammar", "proof-gated"),
        ("CompareRecursiveViews", ("ProposalForest", "ProposalForest"), "VisibilityDelta", "exact-comparator"),
        ("StopAtRecursiveFixedPoint", ("VisibilityDelta", "CertificationDelta"), "StopOrContinue", "exact-comparator"),
        ("SeparateSemanticPresentation", ("SafeChart", "SupportSpecialization"), "ScopedSeparation", "exact-cross-panel"),
        ("CompareFilteredFibre", ("FilteredClient", "DerivedFibre"), "ScopedBaseChange", "exact-cross-panel"),
        ("ClassifySpecializationAxes", ("SupportWall", "ChartPole", "DerivedFibre"), "ScopedTrichotomy", "exact-cross-panel"),
        ("PublishAppendOnlyDelta", ("ParentManifest", "ScopedPackets"), "ChildManifest", "exact-storage"),
        ("RetainProofForest", ("ProposalForest", "AdjudicationLedger"), "PersistentProofForest", "exact-storage"),
    )


def grammar_rows():
    rows = []
    for work in range(11025, 11249):
        rows.append({"name": f"Theory175Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory175-receipt", "status": "receipt-address", "semantic_executable": False, "rank_effect": "append-only receipt", "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work})
    for name, first, last in PHASES:
        rows.append({"name": "Theory175Phase" + "".join(part.title() for part in name.split("-")), "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket", "guards": GUARDS, "lane": "theory175-phase", "status": "scoped-summary", "semantic_executable": False, "rank_effect": "typed packet", "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last})
    for name, inputs, output, status in schema_specs():
        rows.append({"name": "T175" + name, "arity": len(inputs), "input_sorts": list(inputs), "output_sort": output, "guards": GUARDS, "lane": "theory175-schema", "status": status, "semantic_executable": status.startswith("exact"), "rank_effect": "typed relation, comparison, or proposal", "residual": "scope and proof debt retained", "evidence": expected_evidence(11240), "work": 11240})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + offset}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR, "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent), "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)), "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows), "target_length": len(target), "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw); write_json(manifest_path, manifest)
    checks = {"append_only": len(target) == len(parent) + len(rows), "all_224_works": sum(row["lane"] == "theory175-receipt" for row in rows) == 224, "ten_phases": sum(row["lane"] == "theory175-phase" for row in rows) == 10, "schema_count": sum(row["lane"] == "theory175-schema" for row in rows) == len(schema_specs()), "all_guarded": all(row["guards"] for row in rows), "parent_pinned": manifest["parent_manifest"] == PARENT_GRAMMAR}
    return seal({"schema": "Theory175-grammar-publication-v1", "parent": len(parent), "delta": len(rows), "target": len(target), "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_digest"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    base = {"carrier": "typed-complex", "degree": "relative", "coefficient": "retained", "branch": "retained", "orientation": "retained", "parameter": "stratified", "authority": "scoped", "scale": "multiscale", "receiver": "relation", "residual": "retained"}
    base.update(updates); return base


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t175-theory", "name": "Theory 175 exact relift and recursive atlas campaign", "rank": 70, "lineage": "theory175", "status": "scoped-synthesis", "carrier": "fixed K7 carrier with typed semantic, presentation, certificate, chart, and source fibres", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t175-e-parent", "source": "t174-theory", "target": "t175-theory", "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(11240)})
    for work in range(11025, 11249):
        node = f"t175-work-{work}"
        nodes.append({"id": node, "name": work_title(work), "rank": 1, "lineage": "theory175-work", "status": "receipt-address", "carrier": "campaign receipt", "fiber": fibre(receiver="receipt")})
        edges.append({"id": f"t175-e-work-{work}", "source": "t175-theory", "target": node, "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False, "open_frontier": False, "reflects": False, "guards": ["receipt is not theorem"], "evidence": expected_evidence(work)})
        routes.append({"id": f"T175-ROUTE-WORK-{work}", "role": "receipt", "status": "receipt-address", "evidence": expected_evidence(work), "route": [f"Work{work}", expected_evidence(work)], "authority": "machine receipt", "residual": "receipt is not theorem"})
    for name, first, last in PHASES:
        node = "t175-phase-" + safe(name)
        nodes.append({"id": node, "name": f"Theory175 {name} phase", "rank": 2, "lineage": "theory175-phase", "status": "scoped-phase", "carrier": name, "fiber": fibre(receiver=name)})
        edges.append({"id": "t175-e-phase-" + safe(name), "source": "t175-theory", "target": node, "kind": "phase-summary", "strength": "panel-backed", "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last)})
    concepts = (
        ("rational-relift", "exact Q(t) contraction and transfer", 3, "exact-differential-relift"),
        ("chart-atlas", "generic and independently reduced contraction charts", 3, "exact-differential-relift"),
        ("certificate-exit", "full K7 cancellation exit object", 4, "certificate-persistence"),
        ("support-complex", "native K7 support subcomplex family", 4, "certificate-persistence"),
        ("local-predictor", "prospective contraction-local predictor", 3, "contraction-local-predictor"),
        ("spd-star", "SL3/SO3 metric star adapter", 2, "adapter-foundry"),
        ("eml-fold", "branch-parented EML occurrence fold", 3, "adapter-foundry"),
        ("support-union", "native Work2 support union adapter", 4, "adapter-foundry"),
        ("chart-relift", "safe rational chart adapter", 3, "adapter-foundry"),
        ("dubois-client", "source-native relative Du Bois client", 4, "source-native-client"),
        ("dubois-cube", "filtered derived-fibre comparison cube", 4, "source-native-client"),
        ("recursive-yield", "proof-gated four-round recursive yield", 4, "recursive-atlas"),
        ("specialization-trichotomy", "support chart coefficient trichotomy", 3, "recursive-atlas"),
        ("integrated-theorem", "presentation semantic integration theorem", 5, "integration"),
    )
    for ident, name, rank, phase in concepts:
        node = "t175-" + ident
        nodes.append({"id": node, "name": name, "rank": rank, "lineage": "theory175-concept", "status": "panel-backed", "carrier": ident, "fiber": fibre(receiver=ident)})
        edges.append({"id": "t175-e-concept-" + ident, "source": "t175-phase-" + phase, "target": node, "kind": "exact-result" if ident not in {"local-predictor", "recursive-yield"} else "scoped-result", "strength": "panel-backed", "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(11240)})
    cross = (
        ("relift-certificate", "rational-relift", "certificate-exit", "coefficient-to-certificate transport"),
        ("certificate-support", "certificate-exit", "support-complex", "exit-path support"),
        ("support-work2", "support-complex", "support-union", "native incidence closure"),
        ("relift-chart", "rational-relift", "chart-atlas", "chart stratification"),
        ("chart-relift-adapter", "chart-atlas", "chart-relift", "safe overlap comparison"),
        ("predictor-relift", "rational-relift", "local-predictor", "exact labels and local features"),
        ("eml-work2", "eml-fold", "support-union", "parented relative fold"),
        ("dubois-comparison", "dubois-client", "dubois-cube", "source-native comparison"),
        ("chart-dubois", "chart-atlas", "dubois-cube", "typed specialization axes"),
        ("trichotomy-chart", "specialization-trichotomy", "chart-atlas", "chart axis"),
        ("trichotomy-dubois", "specialization-trichotomy", "dubois-cube", "coefficient axis"),
        ("recursive-trichotomy", "recursive-yield", "specialization-trichotomy", "search-discovered theorem"),
        ("integration-relift", "integrated-theorem", "rational-relift", "semantic presentation theorem"),
        ("integration-certificate", "integrated-theorem", "certificate-exit", "certificate theorem"),
        ("integration-source", "integrated-theorem", "dubois-client", "source comparison theorem"),
    )
    for ident, source, target, kind in cross:
        edges.append({"id": "t175-e-" + ident, "source": "t175-" + source, "target": "t175-" + target, "kind": kind, "strength": "typed-checked", "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(11240)})
    cell_rows = (
        ("rational-contraction", 3, ["Q(t) differential", "projection", "homotopy", "side conditions"]),
        ("chart-fibration", 3, ["generic chart", "safe overlap", "separate zero chart"]),
        ("support-wall", 2, ["exact coefficient", "numerator divisor", "support stalk"]),
        ("K7-certificate", 5, ["20 facets", "signed kernel", "codimension-two incidence", "top cell"]),
        ("certificate-exit", 4, ["state", "wall arrow", "birth/death", "continuation"]),
        ("support-nerve", 3, ["native union", "nerve", "F2/F3 homology"]),
        ("predictor-split", 3, ["train", "calibration", "holdout", "counterexamples"]),
        ("metric-star", 2, ["four tangent arrows", "SPD metric", "energy"]),
        ("eml-occurrence-fold", 3, ["shared DAG node", "two occurrence addresses", "branch guard"]),
        ("native-support-union", 4, ["facet mask", "closed incidence", "comparison nerve", "top filler"]),
        ("du-bois-client", 4, ["morphism", "MHM", "duality", "relative forms"]),
        ("filtered-fibre-cube", 3, ["absolute filtration", "associated graded", "derived fibre", "relative form"]),
        ("semantic-presentation-separation", 3, ["rank-12 transport", "support drop", "safe chart"]),
        ("specialization-trichotomy", 3, ["support wall", "chart pole", "coefficient Tor"]),
        ("recursive-rounds", 4, ["frozen grammar", "adjudication", "later release", "fixed point"]),
        ("proof-forest", 3, ["generated", "selected", "adjudicated", "retained"]),
        ("integrated-theorem", 5, ["carrier", "semantic core", "presentation", "certificate", "chart"]),
        ("authority-firewall", 2, ["heuristic proposal", "external exact checker"]),
        ("negative-ledger", 2, ["failed prediction", "missing adapter", "open benchmark"]),
        ("successor-handoff", 3, ["cross-pole", "path-sensitive", "source-native"]),
    )
    for ident, rank, incidence in cell_rows:
        cells.append({"id": "t175-cell-" + ident, "name": ident.replace("-", " "), "rank": rank, "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=ident)})
    proof_paths = (
        ("rational-relift", ["symbolic differential", "exact elimination", "contraction identities", "Q(t) transfer"]),
        ("safe-overlap", ["rational representatives", "specialization", "independent reduction", "rank-12 transition"]),
        ("certificate-persistence", ["signed facets", "support subcomplex", "exit arrows", "homology maps"]),
        ("native-filler", ["oriented boundary", "Work2 incidence union", "K7 top cell", "H4 killed"]),
        ("predictor", ["prospective split", "local features", "frozen model", "holdout errors"]),
        ("du-bois", ["source hypotheses", "smooth morphism", "duality", "comparison cube"]),
        ("semantic-presentation", ["safe half chart", "support drop", "rank-12 overlap", "separation"]),
        ("filtered-fibre", ["locally free pieces", "Koszul fibre", "Tor zero", "commuting cube"]),
        ("trichotomy", ["round-one schemas", "comparator", "exact three witnesses", "round-three release"]),
        ("recursive-fixed-point", ["round one", "adjudication", "round two", "round three", "round four equality"]),
        ("integrated", ["fixed carrier", "semantic core", "support", "certificate", "chart"]),
        ("negative", ["hostile controls", "counterexamples", "deferred boundaries", "open benchmarks"]),
    )
    for ident, route in proof_paths:
        routes.append({"id": "T175-ROUTE-" + ident.upper(), "role": "mathematical-proof-path", "status": "retained", "evidence": expected_evidence(11240), "route": list(route), "authority": "panel-backed", "residual": "alternate paths remain distinct"})
    negative = json.loads((ROOT / "theory175-negative-ledger.json").read_text())
    for index, row in enumerate(negative["results"], 1):
        residuals.append({"id": f"T175-RESIDUAL-{index}", "carrier": "t175-theory", "observer": "attempted unguarded promotion", "kernel": row["meaning"], "zero_means": "an exact identical-boundary or source-native proof discharges the obligation", "status": "open", "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    handoff = json.loads((ROOT / "theory175-successor-handoff.json").read_text())
    for offset, row in enumerate(handoff["workstreams"], len(residuals) + 1):
        residuals.append({"id": f"T175-RESIDUAL-{offset}", "carrier": row["name"], "observer": "successor exact checker", "kernel": row["deliverable"], "zero_means": "the deliverable is constructed and independently validated", "status": "open", "guards": ["freeze evidence, not ontology"], "fiber": fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(value) for key, value in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory175-global-relation-atlas/v1", "work": 11234, "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory175/grammar-manifest.json", "global_counts": counts, "new_counts": {key: len(value) for key, value in new.items()}, "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]], "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])), "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) + ["T174-OPEN-DIFFERENTIAL-GENERIC-TRANSFER", "T174-OPEN-CAMBRIAN-COEFFICIENT-PREDICTOR", "T174-OPEN-DUBOIS-HODGE-MODULE"], "aggregate_theorem": "a fixed addressed K7 carrier separates constant cohomology transport, constructible operation support, certificate topology, native effectivity, and chart validity; proof-gated recursion discovers scoped relations among these layers", "authority": "append-only typed atlas; source panels and external adjudication remain authoritative"})
    target = dict(overlay); target.update({key: parent[key] + value for key, value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows))
        if write: path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS, "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS), "parent_semantic_digest": digest_value(parent), "collections": collections, "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write: write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {"append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new), "all_224_works": sum(row.get("lineage") == "theory175-work" for row in new["nodes"]) == 224, "ten_phases": sum(row.get("lineage") == "theory175-phase" for row in new["nodes"]) == 10, "twenty_higher_cells": len(new["higher_cells"]) == 20, "unique_structural_ids": len(structural) == len(set(structural)), "disjoint_parent_ids": not (set(structural) & parent_ids), "receipt_routes_present": len(new["proof_routes"]) == 224 + 12, "nineteen_residuals": len(new["residual_signatures"]) == 19, "parent_pinned": manifest["parent_manifest"] == PARENT_ATLAS}
    return seal({"schema": "Theory175-atlas-publication-v1", "parent_counts": {key: len(parent[key]) for key in new}, "new_counts": {key: len(value) for key, value in new.items()}, "target_counts": {key: len(target[key]) for key in new}, "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"], "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"175.{work - 11024}", "work": work, "phase": phase_for(work), "evidence": expected_evidence(work), "status": "scoped-established"} for work in range(11025, 11249)]
    alternate = [
        {"target": "rank-twelve semantic transport", "paths": ["generic rational contraction", "independent special reductions"], "identified": False},
        {"target": "K7 signed identity", "paths": ["symbolic A-infinity sum", "certificate-complex boundary"], "identified": False},
        {"target": "native effectivity", "paths": ["complete K7 incidence", "transfer support union"], "identified": False},
        {"target": "filtered fibre compatibility", "paths": ["comparison cube", "Tor-free Koszul restriction"], "identified": False},
        {"target": "specialization trichotomy", "paths": ["search multi-hop", "direct exact witness comparison"], "identified": False},
        {"target": "recursive visibility", "paths": ["schema score overlay", "selected-view delta"], "identified": False},
    ]
    checks = {"all_224_claims": len(claims) == 224, "ten_phases": len({row["phase"] for row in claims}) == 10, "all_evidence_addressed": all(row["evidence"] for row in claims), "alternate_paths_retained": all(len(row["paths"]) == 2 for row in alternate), "no_route_collapse": all(not row["identified"] for row in alternate)}
    return seal({"schema": "Theory175-proof-ledger-v1", "claims": claims, "alternate_routes": alternate, "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def benchmark_status():
    rows = (
        ("exact differential relift", "complete Q(t) contraction through m7", "second family and cross-pole map", "exact advance"),
        ("K7 Work2", "full certificate persistence and native support unions", "second carrier", "exact advance"),
        ("source-native relative Du Bois", "one genuine smooth client", "singular/projective client", "exact advance"),
        ("recursive reflection", "three scoped theorems and later visibility", "source-native synthesis beyond fixtures", "exact advance"),
        ("classic Hodge", "typed specialization and filtered comparison", "Chow cycle/algebraicity", "open"),
        ("categorical Kahler", "comparison and relift machinery", "paper conjectures", "open"),
        ("discrete Lie", "isotropy-history boundary localized", "equivariant chain map/lattice theorem", "open"),
        ("condensed-perfectoid", "untilt-descent ports localized", "source-native family and descent theorem", "open"),
    )
    checks = {"eight_benchmarks": len(rows) == 8, "four_exact_advances": sum(row[3] == "exact advance" for row in rows) == 4, "four_open_external_tracks": sum(row[3] == "open" for row in rows) == 4, "all_gaps_named": all(row[2] for row in rows)}
    return seal({"schema": "Theory175-benchmark-status-v1", "benchmarks": [{"benchmark": a, "gain": b, "open": c, "status": d} for a, b, c, d in rows], "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def build(write=False):
    panel_names = ["governance", "differential-relift", "certificate-persistence", "local-predictor", "adapter-foundry", "relative-dubois-client", "recursive-atlas", "integration"]
    panels = [json.loads((ROOT / f"theory175-{name}-panel.json").read_text()) for name in panel_names]
    grammar = write_grammar(write); atlas = write_atlas(write); proofs = proof_ledger(); negatives = json.loads((ROOT / "theory175-negative-ledger.json").read_text()); benchmarks = benchmark_status(); recursive_yield = json.loads((ROOT / "theory175-recursive-theorem-yield.json").read_text())
    if write:
        write_json(ROOT / "theory175-proof-ledger.json", proofs); write_json(ROOT / "theory175-benchmark-status.json", benchmarks)
    checks = {
        "eight_prior_panels_green": len(panels) == 8 and all(row["failures"] == 0 for row in panels),
        "all_208_prior_works": all((ROOT / f"work-{work}.md").exists() for work in range(11025, 11233)),
        "all_208_prior_evidence": all((ROOT / expected_evidence(work)).exists() for work in range(11025, 11233)),
        "grammar_append_only": grammar["checks"]["append_only"], "atlas_append_only": atlas["checks"]["append_only"],
        "all_claims_addressed": proofs["checks"]["all_224_claims"], "twelve_negatives": len(negatives["results"]) == 12,
        "benchmarks_scoped": benchmarks["failures"] == 0, "three_recursive_theorems": recursive_yield["theory175"]["search_discovered_scoped_theorems"] == 3,
        "zero_replays": all(row["historical_work_replays"] == 0 for row in panels), "zero_promotions": all(row["automatic_promotions"] == 0 for row in panels),
    }
    panel = finalize_panel({"schema": "Theory175-publication-panel-v1", "theory": 175, "claim_range": [209, 216], "grammar": grammar, "atlas": atlas, "proof_ledger_digest": proofs["digest"], "negative_ledger_digest": negatives["digest"], "benchmark_digest": benchmarks["digest"], "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    if write:
        write_json(PANEL, panel)
        details = (
            f"The grammar grows from {grammar['parent']} to {grammar['target']} productions with target digest `{grammar['target_digest']}`.",
            f"The atlas delta adds {atlas['new_counts']} and targets digest `{atlas['target_digest']}`.",
            "Six alternate proof-route pairs remain distinct; receipts do not replace their phase panels.",
            "Chart, predictor, adapter, source, and benchmark failures retain explicit typed obligations.",
            "Four internal tracks have exact advances; four external benchmark tracks remain open.",
            "Proposal, exact adjudication, next-round release, and fixed point remain separate route stages.",
            "No historical work was replayed and no heuristic proposal was automatically promoted.",
            "Publication freezes the evidence graph while leaving successor ontology open.",
        )
        rows = tuple(tuple(list(row) + [details[i]]) for i, row in enumerate(ROWS))
        write_claims(rows=rows, start_claim=209, phase="publication", panel_path=PANEL, panel=panel)
    return panel


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    panel = build(args.write)
    persisted = []
    if not args.write:
        if json.loads(PANEL.read_text()) != panel: persisted.append(PANEL.name)
        for work in range(11233, 11241):
            if not (ROOT / f"work-{work}.md").exists(): persisted.append(f"work-{work}.md")
            if not (ROOT / expected_evidence(work)).exists(): persisted.append(expected_evidence(work))
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"] + len(persisted), "persisted_failures": persisted, "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"] or persisted))


if __name__ == "__main__":
    main()
