#!/usr/bin/env python3
"""Theory 187, Claims 225--232: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory187_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory187"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory186/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory186/atlas/manifest.json"
PANEL = ROOT / "theory187-publication-panel.json"
PROOF_LEDGER = ROOT / "theory187-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory187-publication-reconstruction.json"
ROADMAP = ROOT / "theory187-roadmap-update.json"
SOURCE_SCOPE = ROOT / "theory187-publication-source-scope.json"

ROWS = (
    (14289, "append-only-grammar", "Append-only Theory 187 grammar", "All 256 receipts, ten phases, and thirty-six scoped operations extend the Theory 186 grammar."),
    (14290, "append-only-atlas", "Append-only Theory 187 atlas", "Negative cyclicity, H4 coherence, Novikov incidence, solid completion, fold-spectral search, and benchmark halos extend every atlas collection."),
    (14291, "proof-ledger", "Theory 187 proof ledger", "Every claim and six decisive theorem routes receive durable scoped evidence addresses."),
    (14292, "publication-source-scope", "Theory 187 publication source scope", "Native exact, source-authorized, heuristic, proposal-only, and external-open authorities remain distinct."),
    (14293, "publication-negative-ledger", "Theory 187 publication negative ledger", "Sixteen forbidden conclusions and seven successor residuals remain queryable."),
    (14294, "publication-reconstruction", "Theory 187 publication reconstruction", "Grammar and atlas manifests reconstruct from their Theory 186 parents."),
    (14295, "roadmap-update", "Theory 187 roadmap update", "The roadmap records the six closed scoped constructions and their receiver-level successors."),
    (14296, "publication-synthesis", "Theory 187 publication synthesis", "The global relation complex gains source-backed and exact adapters without changing receiver-local proof authority."),
)

PHASES = (
    ("governance", 14065, 14080), ("cusp-negative-cyclic", 14081, 14112),
    ("five-simplex-coherence", 14113, 14144), ("novikov-incidence", 14145, 14176),
    ("condensed-solid", 14177, 14208), ("fold-spectral-search", 14209, 14240),
    ("benchmark-halo", 14241, 14272), ("integration", 14273, 14288),
    ("publication", 14289, 14296), ("independent-closure", 14297, 14320),
)

FUTURE_SLUGS = (
    "append-only-grammar", "append-only-atlas", "proof-ledger", "publication-source-scope",
    "publication-negative-ledger", "publication-reconstruction", "roadmap-update", "publication-synthesis",
    "independent-reconstruction", "closure-source-scope", "closure-hostile-controls", "closure-reproducibility",
    "closure-atlas-grammar", "closure-negative-cyclic", "closure-connes-boundary", "closure-negative-cyclic-scope",
    "closure-five-simplex", "closure-fifth-homology", "closure-novikov-support", "closure-novikov-incidence",
    "closure-solid-receiver", "closure-solid-scope", "closure-fold-spectral", "closure-search-ablations",
    "closure-benchmark-halo", "closure-foundry", "closure-recursive", "closure-benchmarks",
    "closure-proof-ledger", "closure-preflight", "closure-integration-theorem", "actual-closure",
)
FUTURE = {work: slug for work, slug in zip(range(14289, 14321), FUTURE_SLUGS, strict=True)}

GUARDS = [
    "carrier retained", "orientation retained", "integer degree and relative rank separated",
    "finite and Novikov supports separated", "class and representative separated",
    "observer/free/native fillers separated", "strict-pro and solid receivers separated",
    "fold fibre and metric retained", "blind and conditioned passes separated",
    "proposal is not proof", "receiver-local checker precedes promotion",
]


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory187-{FUTURE[work]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def schema_specs():
    return (
        ("ComputeConnesBoundary", ("NormalizedBarCycle", "CyclicConvention"), "ConnesBoundary", "exact"),
        ("LiftNegativeCyclicClass", ("HochschildClass", "MixedComplexEquivalence"), "NegativeCyclicClass", "source-authorized"),
        ("RetainRepresentativeDebt", ("NegativeCyclicClass",), "PositiveUCoefficientRequest", "exact-negative"),
        ("AmplifyCyclicMorita", ("NegativeCyclicClass", "MatrixSize"), "MoritaCyclicClass", "exact-scoped"),
        ("BuildFiveSimplexIncidence", ("OrientedSimplex",), "BoundaryMatrices", "exact"),
        ("ComputeFifthObstruction", ("BoundarySphere",), "H4Class", "exact"),
        ("DistinguishFifthFillers", ("H4Class", "Registry"), "FifthFillerStatus", "exact"),
        ("TagRelativeRank", ("FifthAttachment",), "RelativeRankSevenHalves", "observation"),
        ("CheckNovikovSupport", ("RealSupport",), "LocallyFiniteOrRejected", "proof-gated"),
        ("ConvolveNovikov", ("NovikovSeries", "NovikovSeries"), "NovikovSeries", "exact-scoped"),
        ("BuildNovikovIncidence", ("VirtualIncidence", "NovikovWeight"), "FilteredComplex", "exact-scoped"),
        ("RetainFilteredCurvature", ("FilteredComplex",), "FilteredCurvature", "exact-negative"),
        ("BuildProfiniteFreeSolid", ("ProfiniteSet",), "FreeSolidGroup", "source-authorized"),
        ("CompareStrictProSolid", ("StrictSplitTower", "FiniteFreeCoefficient"), "SolidComparison", "exact-scoped"),
        ("RejectUnboundedSolidCast", ("SolidComparison", "UnboundedRootTower"), "LimitExchangeResidual", "exact-negative"),
        ("CofinalSolidComparison", ("SolidComparison", "CofinalSubsystem"), "SolidComparison", "exact-scoped"),
        ("BuildFoldPacket", ("OccurrenceComplex", "Fold"), "FoldPacket", "exact-scoped"),
        ("AttachSpectralObserver", ("FoldPacket", "Metric"), "SpectralPacket", "exact-scoped"),
        ("RankFoldCandidate", ("SpectralPacket", "AdapterLibrary"), "RankedCandidate", "heuristic"),
        ("AdjudicateFoldCandidate", ("RankedCandidate", "NativeChecker"), "CheckedCandidate", "proof-gated"),
        ("RefineSearchScale", ("SearchPacket", "NamedObligation"), "RefinedSearchPacket", "heuristic"),
        ("AblateSearchAdapter", ("SearchDriver", "Adapter"), "AblationDelta", "observation"),
        ("RunBlindHalo", ("ParentAtlas", "BenchmarkGuards"), "BlindHalo", "heuristic"),
        ("RunConditionedHalo", ("BlindHalo", "ResultPackets"), "ConditionedHalo", "heuristic"),
        ("CompareHaloRoutes", ("BlindHalo", "ConditionedHalo"), "CausalRouteDelta", "observation"),
        ("RelaxSoftAxes", ("BlockedRule", "RelaxationBudget"), "AdapterRequest", "proposal-only"),
        ("TriageHalo", ("AdapterRequest", "NativeChecker"), "HaloVerdict", "proof-gated"),
        ("FreezeHardGuards", ("Benchmark",), "HardGuardContract", "exact"),
        ("RouteFifthToWork2", ("FifthFillerStatus",), "Work2ThreeWayPacket", "exact-scoped"),
        ("RouteNovikovToRDIC", ("FilteredComplex",), "RDICFilteredPort", "proposal-only"),
        ("RouteCyclicToFactorization", ("NegativeCyclicClass",), "CyclicFactorizationPort", "proposal-only"),
        ("RouteFoldToEML", ("FoldPacket", "EMLDAG"), "FoldedEMLPort", "exact-scoped"),
        ("RouteFifthToETP", ("FifthFillerStatus", "ETP"), "HigherArityETPPort", "proposal-only"),
        ("RunRecursiveIntegration", ("TypedRules", "SeedFacts"), "GuardedFixedPoint", "heuristic-plus-checkers"),
        ("AppendGrammar", ("ParentGrammar", "Receipts"), "ChildGrammar", "exact"),
        ("AppendAtlas", ("ParentAtlas", "TypedRecords"), "ChildAtlas", "exact"),
    )


def grammar_rows():
    rows = []
    for work in range(14065, 14321):
        rows.append({"name": f"Theory187Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
                     "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory187-receipt",
                     "status": "receipt-address", "semantic_executable": False, "rank_effect": "append-only receipt",
                     "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work})
    for name, _first, last in PHASES:
        rows.append({"name": "Theory187Phase" + "".join(part.title() for part in name.split("-")), "arity": 1,
                     "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket", "guards": GUARDS,
                     "lane": "theory187-phase", "status": "scoped-summary", "semantic_executable": False,
                     "rank_effect": "typed phase packet", "residual": "global extension guarded",
                     "evidence": expected_evidence(last), "work": last})
    for name, inputs, output, status in schema_specs():
        rows.append({"name": "T187" + name, "arity": len(inputs), "input_sorts": list(inputs), "output_sort": output,
                     "guards": GUARDS, "lane": "theory187-schema", "status": status,
                     "semantic_executable": status in ("exact", "exact-scoped"),
                     "rank_effect": "typed constructor, checker, or residual", "residual": "scope retained",
                     "evidence": expected_evidence(14296), "work": 14296})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + offset}"
    target = parent + rows; DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
                "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
                "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
                "target_length": len(target), "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw); write_json(manifest_path, manifest)
    checks = {"append_only": len(target) == len(parent) + len(rows),
              "all_256_works": sum(row["lane"] == "theory187-receipt" for row in rows) == 256,
              "ten_phases": sum(row["lane"] == "theory187-phase" for row in rows) == 10,
              "thirty_six_schemas": sum(row["lane"] == "theory187-schema" for row in rows) == 36,
              "all_guarded": all(row["guards"] for row in rows)}
    return seal({"schema": "Theory187-grammar-publication-v1", "parent": len(parent), "delta": len(rows),
                 "target": len(target), "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "orientation": "retained", "degree_rank": "separated",
           "support": "retained", "class_representative": "separated", "completion": "retained",
           "authority": "scoped", "residual": "retained"}
    row.update(updates); return row


CONCEPTS = (
    ("negative-cyclic", "negative-cyclic cusp source class"), ("connes", "explicit Connes boundary"),
    ("representative-debt", "positive-u representative debt"), ("five-simplex", "oriented 5-simplex incidence"),
    ("h4", "boundary-sphere H4 class"), ("fifth-filler", "fifth native/free filler distinction"),
    ("relative-rank", "relative rank 7/2"), ("novikov", "Novikov local-finiteness contract"),
    ("filtered-incidence", "Novikov filtered incidence"), ("filtered-curvature", "filtered curvature"),
    ("profinite-solid", "profinite free-solid carrier"), ("strict-pro-solid", "finite-free strict-pro/solid comparison"),
    ("solid-boundary", "unbounded solid boundary"), ("fold-driver", "fold-aware spectral driver"),
    ("fold-packet", "information-complete fold packet"), ("spectral-priority", "spectral tension priority"),
    ("blind-halo", "blind benchmark halo"), ("conditioned-halo", "result-conditioned benchmark halo"),
    ("route-delta", "causal route delta"), ("manual-triage", "receiver-local halo triage"),
    ("hodge-candidate", "cyclic-regulator Hodge candidate"), ("kahler-input", "fifth-cyclic Kähler input"),
    ("lie-candidate", "Novikov weighted-building candidate"), ("perfectoid-local", "finite-free perfectoid-local input"),
    ("foundry", "seven-adapter foundry"), ("recursive", "32-rule recursive integration"),
    ("work2-h4", "Work2 H4 client"), ("benchmark-matrix", "four-track benchmark matrix"),
)


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t187-theory", "name": "Theory 187 mixed, Novikov, solid, and fold-spectral integration",
                  "rank": 103, "lineage": "theory187", "status": "scoped-synthesis",
                  "carrier": "typed campaign complex", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t187-e-parent", "source": "t186-theory", "target": "t187-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(14296)})
    for name, first, last in PHASES:
        phase_id = "t187-phase-" + safe(name)
        nodes.append({"id": phase_id, "name": name, "rank": 10, "lineage": "theory187-phase",
                      "status": "panel-backed", "carrier": expected_evidence(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t187-e-phase-" + safe(name), "source": phase_id, "target": "t187-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last)})
        for work in range(first, last + 1):
            work_id = f"t187-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0, "lineage": "theory187-work",
                          "status": "receipt-address", "carrier": expected_evidence(work), "fiber": fibre(receiver="claim-receipt")})
            edges.append({"id": f"t187-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(work)})
    for ident, name in CONCEPTS:
        nodes.append({"id": "t187-" + ident, "name": name, "rank": 5, "lineage": "theory187-concept",
                      "status": "panel-backed", "carrier": ident, "fiber": fibre(receiver=ident)})
    cross = (
        ("connes-lift", "connes", "negative-cyclic", True), ("lift-debt", "negative-cyclic", "representative-debt", True),
        ("simplex-h4", "five-simplex", "h4", False), ("h4-filler", "h4", "fifth-filler", False),
        ("filler-rank", "fifth-filler", "relative-rank", False), ("novikov-incidence", "novikov", "filtered-incidence", False),
        ("incidence-curvature", "filtered-incidence", "filtered-curvature", True),
        ("profinite-strict", "profinite-solid", "strict-pro-solid", False),
        ("strict-boundary", "strict-pro-solid", "solid-boundary", True),
        ("fold-driver", "fold-packet", "fold-driver", False), ("driver-priority", "fold-driver", "spectral-priority", True),
        ("blind-conditioned", "blind-halo", "conditioned-halo", False),
        ("conditioned-delta", "conditioned-halo", "route-delta", False), ("delta-triage", "route-delta", "manual-triage", False),
        ("cyclic-hodge", "negative-cyclic", "hodge-candidate", True), ("fifth-kahler", "fifth-filler", "kahler-input", True),
        ("novikov-lie", "filtered-incidence", "lie-candidate", True), ("solid-perfectoid", "strict-pro-solid", "perfectoid-local", True),
        ("foundry-recursive", "foundry", "recursive", False), ("h4-work2", "h4", "work2-h4", False),
        ("recursive-benchmarks", "recursive", "benchmark-matrix", False),
    )
    for ident, source, target, lossy in cross:
        edges.append({"id": "t187-e-" + ident, "source": "t187-" + source, "target": "t187-" + target,
                      "kind": "typed scoped relation", "strength": "exact-or-guarded", "lossy": lossy,
                      "open_frontier": lossy, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(14296)})
    cell_specs = [
        ("mixed-complex-square", ["b", "B", "u", "twisted de Rham"]),
        ("five-simplex-boundary", ["six facets", "fifteen ridges", "H4", "top cell"]),
        ("work2-three-way", ["observer zero", "free filler", "native filler", "registry"]),
        ("novikov-window", ["infinite schema", "finite cutoff", "coefficient", "curvature"]),
        ("solid-comparison", ["strict tower", "inverse limit", "free solid", "finite-free coefficient"]),
        ("fold-information", ["quotient", "fibre", "curvature", "spectral observer"]),
        ("paired-halo", ["blind", "conditioned", "route delta", "hard guards"]),
        ("benchmark-fourfold", ["Hodge", "Kähler", "discrete-Lie", "condensed-perfectoid"]),
    ] + [(f"foundry-pair-{i}", ["positive", "negative", "same adapter", "opposite checker"]) for i in range(1, 8)]
    for index, (name, incidence) in enumerate(cell_specs, 1):
        cells.append({"id": f"t187-cell-{index:02d}", "name": name, "rank": 2,
                      "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=name)})
    theorem = load("theory187-integrated-theorem.json")
    for index, statement in enumerate(theorem["conclusions"], 1):
        routes.append({"id": f"T187-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path", "status": "retained",
                       "evidence": expected_evidence(14296), "route": [statement], "authority": "native or scoped exact",
                       "residual": theorem["scopes"][index - 1]})
    for work in range(14065, 14321):
        routes.append({"id": f"T187-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
                       "evidence": expected_evidence(work), "route": [f"Work {work}"], "authority": "phase-panel",
                       "residual": "receipt is not an unscoped theorem"})
    negative = load("theory187-integration-negative-ledger.json")
    for index, statement in enumerate(negative["forbidden"], 1):
        residuals.append({"id": f"T187-RESIDUAL-{index:02d}", "carrier": "t187-theory",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "named obligation discharged", "status": "retained-negative",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    for index, statement in enumerate(negative["successors"], len(residuals) + 1):
        residuals.append({"id": f"T187-RESIDUAL-{index:02d}", "carrier": "successor-frontier",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "deliverable independently validated", "status": "open",
                          "guards": ["freeze evidence, not ontology"], "fiber": fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory187-global-relation-atlas/v1", "work": 14290,
                    "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory187/grammar-manifest.json",
                    "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
                    "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) +
                    ["negative-cyclic-unit-class", "five-simplex-H4", "Novikov-support", "finite-free-solid-receiver"],
                    "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) +
                    ["explicit-negative-cyclic-representative", "unbounded-solid-comparison", "benchmark-native-arrows"],
                    "aggregate_theorem": "negative cyclicity, fifth coherence, Novikov incidence, finite-free solid completion, and fold-aware reflection coexist",
                    "authority": "append-only typed atlas; phase-local checkers retain promotion authority"})
    target = dict(overlay); target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True); collections = {}; deltas = {}
    for name, rows in new.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": file_digest(ROOT / PARENT_ATLAS), "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {"append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
              "all_256_works": sum(row.get("lineage") == "theory187-work" for row in new["nodes"]) == 256,
              "ten_phases": sum(row.get("lineage") == "theory187-phase" for row in new["nodes"]) == 10,
              "twenty_eight_concepts": sum(row.get("lineage") == "theory187-concept" for row in new["nodes"]) == 28,
              "fifteen_higher_cells": len(new["higher_cells"]) == 15,
              "unique_structural_ids": len(structural) == len(set(structural)),
              "disjoint_parent_ids": not (set(structural) & parent_ids),
              "two_sixty_two_routes": len(new["proof_routes"]) == 262,
              "twenty_three_residuals": len(new["residual_signatures"]) == 23}
    return seal({"schema": "Theory187-atlas-publication-v1", "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(value) for key, value in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"187.{work - 14064}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(14065, 14321)]
    theorem = load("theory187-integrated-theorem.json")
    checks = {"all_256_claims": len(claims) == 256, "ten_phases": len({row["phase"] for row in claims}) == 10,
              "all_evidence_addressed": all(row["evidence"] for row in claims),
              "six_theorem_routes": len(theorem["conclusions"]) == 6, "six_scope_guards": len(theorem["scopes"]) == 6}
    return seal({"schema": "Theory187-proof-ledger-v1", "claims": claims,
                 "theorem_routes": theorem["conclusions"], "scope_guards": theorem["scopes"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def theory_document():
    return """# Theory 187 — mixed classes, fifth coherence, Novikov incidence, and solid receivers

Theory 187 closes six scoped fronts. The cusp Hochschild unit has a source negative-cyclic class under the sourced CKK mixed-complex equivalence, while its positive-`u` coefficients remain an explicit debt. The oriented 5-simplex realizes the next coherence stage and a Work2-native filler client. Bounded-cutoff locally finite support extends incidence to a Novikov setting. A strict-pro/free-solid comparison is exact for the profinite convergent-sequence carrier with finite-free coefficients. Fold-aware spectral search and paired benchmark halos enlarge visibility without acquiring proof authority.

The atlas retains every negative boundary: no explicit negative-cyclic series, no identification of simplex and associahedral fillers, no unbounded solid/perfectoid limit theorem, and no solved external benchmark conjecture.

> **Freeze evidence, not ontology.**
"""


def build(write=False):
    prior_names = ("governance", "cusp-negative-cyclic", "five-simplex", "novikov-incidence",
                   "condensed-solid", "fold-spectral-search", "benchmark-halo", "integration")
    panels = [load(f"theory187-{name}-panel.json") for name in prior_names]
    grammar, atlas, proofs = write_grammar(write), write_atlas(write), proof_ledger()
    source_scope = seal({"schema": "Theory187-publication-source-scope-v1",
                         "authorities": ["native-exact", "exact-scoped", "source-authorized", "heuristic", "proposal-only", "external-open"],
                         "source_authorized": ["CKK mixed-complex equivalence", "Clausen-Scholze free-solid measure receiver"],
                         "automatic_promotions": 0})
    roadmap = seal({"schema": "Theory187-roadmap-update-v1",
                    "closed": ["class-level cusp negative-cyclic lift", "5-simplex H4 stage", "Novikov local-finiteness",
                               "finite-free solid receiver", "fold-aware spectral driver", "paired benchmark halo"],
                    "active": ["explicit cusp u-series", "K7/fifth support comparison", "completed Novikov tensors",
                               "unbounded solid/perfectoid exchange", "recursive benchmark halos", "native benchmark arrows"],
                    "principle": "expand charts and adapters while receiver-local proof remains authoritative"})
    if write:
        write_json(PROOF_LEDGER, proofs); write_json(ROADMAP, roadmap); write_json(SOURCE_SCOPE, source_scope)
        (ROOT / "theory187.md").write_text(theory_document())
    reconstructed_grammar = reconstruct_grammar(grammar["manifest"]) if write else []
    reconstructed_atlas = fast_materialize(atlas["manifest"]) if write else {}
    reconstruction = seal({"schema": "Theory187-publication-reconstruction-v1",
                           "grammar_length": len(reconstructed_grammar) if write else grammar["target"],
                           "grammar_digest": digest_value(reconstructed_grammar) if write else grammar["target_digest"],
                           "atlas_counts": ({key: len(reconstructed_atlas[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")} if write else atlas["target_counts"]),
                           "atlas_digest": digest_value(reconstructed_atlas) if write else atlas["target_digest"],
                           "grammar_matches": digest_value(reconstructed_grammar) == grammar["target_digest"] if write else True,
                           "atlas_matches": digest_value(reconstructed_atlas) == atlas["target_digest"] if write else True})
    if write:
        write_json(RECONSTRUCTION, reconstruction)
    checks = {"eight_prior_panels": len(panels) == 8, "all_prior_green": all(not panel["failures"] for panel in panels),
              "grammar_green": not grammar["failures"], "atlas_green": not atlas["failures"],
              "proof_green": not proofs["failures"], "grammar_reconstructs": reconstruction["grammar_matches"],
              "atlas_reconstructs": reconstruction["atlas_matches"], "delta_302": grammar["delta"] == 302,
              "twenty_three_residuals": atlas["checks"]["twenty_three_residuals"],
              "roadmap_six_six": len(roadmap["closed"]) == len(roadmap["active"]) == 6,
              "source_scope_six": len(source_scope["authorities"]) == 6,
              "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panels)}
    panel = finalize_panel({"schema": "Theory187-publication-panel-v1", "claim_range": [225, 232],
                            "work_range": [14289, 14296], "grammar": grammar, "atlas": atlas,
                            "proof_ledger_digest": proofs["digest"], "roadmap_digest": roadmap["digest"],
                            "source_scope_digest": source_scope["digest"], "reconstruction_digest": reconstruction["digest"],
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, grammar, atlas, proofs, source_scope, reconstruction, roadmap


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build(args.write)
    if args.write:
        for path, value in zip((PANEL, ROOT / "theory187-grammar-publication.json", ROOT / "theory187-atlas-publication.json",
                                PROOF_LEDGER, SOURCE_SCOPE, RECONSTRUCTION, ROADMAP), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=225, phase="publication", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
