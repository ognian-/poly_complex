#!/usr/bin/env python3
"""Publish and independently reconstruct the Theory223 grammar/atlas delta."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory223_campaign import PHASE_NAMES, PHASES
from theory223_checkers import build as build_checkers
from theory223_common import (FIRST_WORK, LAST_WORK, ROOT, canonical, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)

PARENT_GRAMMAR = "atlas-deltas/theory222/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory222/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory223"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/MarkovMemory223.lean",
    "env-lean/EnvLean/MobiusMultiplicity223.lean",
    "env-lean/EnvLean/ResidualNormalForm223.lean",
    "env-lean/EnvLean/IncrementalAuthority223.lean",
    "env-lean/EnvLean/Theory223Kernel.lean",
)
GUARDS = (
    "carrier and coefficient retained", "grading and orientation retained",
    "occurrence, branch, and multiplicity retained", "dependent incidence retained",
    "residual family retained", "native-realization debt retained",
    "authority retained", "search proposes only",
)
SCHEMAS = (
    ("ComputeGramAdjoint", 2, "AdjointCap", "markov_memory", "rational-exact"),
    ("FactorLowRankCorrection", 1, "BoundaryMemory", "markov_memory", "rank-certified"),
    ("CompareAdjacentMemory", 2, "DegreeIndexedBoundaryState", "markov_memory", "staged"),
    ("KrewerasInterval", 1, "NCIntervalFactor", "mobius", "all-n-exact"),
    ("CutPointedComplementBlock", 1, "OrderedTernaryForest", "mobius", "all-n-exact"),
    ("LagrangeInvertForest", 1, "AllNMultiplicity", "mobius", "all-n-exact"),
    ("TestJoinGramPositivity", 1, "PositivityChamber", "mobius", "all-n-exact"),
    ("BuildShadedHistory", 2, "ShadedHistory2Complex", "annular", "bounded-exact"),
    ("NormalizeAnnularHistory", 1, "AddressedNormalForm", "annular", "bounded-exact"),
    ("CompleteFiniteDagger", 2, "FiniteDaggerFragment", "tube_analytic", "finite-exact"),
    ("ExtractIncidenceSpectrum", 1, "FiniteSpectralDistribution", "tube_analytic", "finite-exact"),
    ("ReviewDemandInterface", 1, "ReviewedOrDebtInterface", "interfaces", "demand-driven"),
    ("UnifyDependentInterfaces", 2, "TypedSubstitution", "interfaces", "guarded-exact"),
    ("InferJointLatentObjects", 2, "PrincipalInterfaces", "diagrams", "guarded-exact"),
    ("ValidateOperationalDiagram", 1, "DiagramResidual", "diagrams", "executable-exact"),
    ("NormalizeResidualAST", 1, "ResidualNormalForm", "residual", "family-exact"),
    ("ResynthesizeAffectedCharts", 2, "PersistentSynthesisState", "incremental", "content-addressed"),
    ("EmitThreeAutomataEvent", 2, "CEGISEvent", "meta", "checked-event"),
    ("AntiUnifyCheckedTraces", 2, "MetaRuleCandidate", "meta", "manual-staged"),
    ("AssignRuleAuthority", 1, "StrictStagedProposalRule", "meta", "manual-scoped"),
    ("SearchExpressionLevel", 2, "ParetoPortfolio", "search", "proposal-only"),
    ("SearchAdapterLevel", 2, "AdapterProposal", "search", "proposal-only"),
    ("SearchGrammarLevel", 2, "RuleSchemaProposal", "search", "proposal-only"),
    ("CalibrateMaskedRoute", 2, "CalibrationPacket", "calibration", "calibration"),
    ("RunTemporalHoldout", 2, "TemporalPacket", "calibration", "calibration"),
    ("RunHostileControl", 2, "NegativeContract", "calibration", "exact-rejection"),
    ("SearchBlindThreeLineage", 3, "ProposalPortfolio", "search", "proposal-only"),
    ("AdjudicateConstruction", 1, "TypedOutcome", "adjudication", "manual-scoped"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def expected(work):
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", (ROOT / f"work-{work}.md").read_text())
    if not matches or not (ROOT / matches[-1]).exists():
        raise PublicationError(f"missing Work/evidence address {work}")
    return matches[-1]


def phase_bounds():
    for name in PHASE_NAMES:
        claim, first, _topics = PHASES[name]
        yield name, claim, first, first + 31


def completeness():
    panels, receipts = [], []
    for name, _claim, first, last in phase_bounds():
        path = f"theory223-{name}-phase-panel.json"
        panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        panels.append({"phase": name, "path": path, "digest": panel["digest"],
                       "sha256": file_digest(path), "works": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work)
            receipt = load(evidence)
            if receipt.get("work") != work or receipt.get("phase") != name:
                raise PublicationError(f"receipt mismatch {work}")
            if receipt.get("panel_digest") != panel["digest"] or not all(receipt["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": receipt["document"]})
    return seal({"schema": "Theory223-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
        "automatic_promotions": 0})


def parent_pins():
    return seal({"schema": "Theory223-parent-pins-v1", "pins": {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory222_closure_sha256": file_digest("theory222-closure-panel.json"),
        "Theory222_closure_digest": load("theory222-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory223-campaign-contract.json"),
        "campaign_contract_digest": load("theory223-campaign-contract.json")["digest"],
    }})


def assurance():
    panel, result = build_checkers(False)
    lean = load("theory223-lean-build-receipt.json")
    rebuilt = load("theory223-independent-reconstruction.json")
    checks = {
        "checker_panel_reconstructed": canonical(panel) == canonical(load("theory223-checkers-computation-panel.json")),
        "checker_result_reconstructed": canonical(result) == canonical(load("theory223-checkers.json")),
        "lean_receipt_valid": valid_digest(lean),
        "reconstruction_valid": valid_digest(rebuilt),
        "all_fifty_reconstruction_checks": len(rebuilt["checks"]) == 50 and all(rebuilt["checks"].values()),
        "five_source_hashes_current": len(lean["sources"]) == 5 and all(
            row["sha256"] == file_digest(row["path"]) for row in lean["sources"]),
        "two_hundred_two_declarations": lean["declaration_count"] == 202,
        "no_unexpected_axioms": not lean["unexpected_axioms"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    if not all(checks.values()):
        raise PublicationError(f"assurance mismatch: {checks}")
    return seal({"schema": "Theory223-publication-assurance-v1", "checks": checks,
                 "checker_digest": result["digest"], "Lean_digest": lean["digest"],
                 "reconstruction_digest": rebuilt["digest"], "historical_work_replays": 0,
                 "automatic_promotions": 0}), lean


def ranking_packet(synthesis):
    return seal({"schema": "Theory223-successor-ranking-v1", "parent": synthesis["digest"],
        "candidates": synthesis["successor_ranking"],
        "primary_recommendation": synthesis["successor_ranking"][0]["frontier"],
        "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0})


def grammar_bundle(pins):
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory223Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory223-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work})
        rows.append({"name": "Theory223Phase" + name.title().replace("_", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory223-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last})
    for name, arity, output, module, status in SCHEMAS:
        rows.append({"name": "T223" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory223-construction-schema", "status": status,
            "semantic_executable": True, "executor": f"apoly/theory223_{module}.py",
            "residual": "manual theorem promotion required", "evidence": "theory223-synthesis.json",
            "work": LAST_WORK})
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    p = pins["pins"]
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": p["grammar_manifest_sha256"], "parent_length": len(parent),
        "parent_target_digest": p["grammar_target_digest"],
        "delta_path": "atlas-deltas/theory223/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows)}
    return parent, rows, raw, manifest


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "shape": "retained", "residual_family": "retained",
        "occurrence": "retained", "native_debt": "retained", "authority": "scoped",
        "registry_version": "Theory223-v1", **updates}


def atlas_additions(lean, synthesis, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({"id": "t223-theory", "name": "Theory223 boundary memory and Construction Engine v2",
        "rank": 139, "lineage": "theory223", "status": "exact-formal-manual-open-separated",
        "carrier": "boundary memory, Möbius multiplicity, annular history, dependent construction search",
        "features": ["degree-growing memory", "all-n multiplicity", "finite dagger spectrum",
                     "dependent diagrams", "incremental three-automata search"],
        "fiber": fibre(receiver="campaign-synthesis")})
    edges.append({"id": "t223-e-parent", "source": "t222-theory", "target": "t223-theory",
        "kind": "construction-engine-v2-extension", "strength": "append-only", "lossy": False,
        "open_frontier": True, "reflects": True, "guards": list(GUARDS),
        "evidence": expected(LAST_WORK)})
    for name, _claim, _first, last in phase_bounds():
        node = "t223-phase-" + name
        nodes.append({"id": node, "name": f"Theory223 {name}", "rank": 10,
            "lineage": "theory223-phase", "status": "panel-backed",
            "carrier": f"theory223-{name}-phase-panel.json", "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t223-e-phase-" + name, "source": node, "target": "t223-theory",
            "kind": "phase-to-synthesis", "strength": "validated", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
    clients = (
        ("markov-memory", "Degree-indexed Markov boundary memory", "symbolic-and-rational-exact"),
        ("mobius", "All-n Möbius multiplicity and positivity", "combinatorial-all-n"),
        ("annular", "Shaded addressed annular history", "bounded-exact"),
        ("tube-analytic", "Finite dagger and incidence spectrum", "finite-exact"),
        ("interfaces", "Demand-driven dependent interfaces", "guarded-operational"),
        ("diagrams", "Joint latent and operational diagrams", "guarded-operational"),
        ("residual", "Executable residual normal forms", "family-exact"),
        ("incremental", "Persistent affected-chart resynthesis", "content-addressed"),
        ("meta", "Three-automata CEGIS meta-grammar", "strict-staged-proposal"),
        ("search", "Multilevel Construction Engine v2", "proposal-only"),
        ("calibration", "Four-axis calibration", "calibration"),
        ("adjudication", "Forty-five manual outcomes", "manual-scoped"),
        ("benchmarks", "Nine benchmark halos", "manual-scoped"),
        ("checkers", "Independent exact/formal assurance", "exact-checker"),
        ("synthesis", "Theory223 guarded synthesis", "mixed-authority"),
    )
    for slug, name, status in clients:
        node = "t223-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 7, "lineage": "theory223-client",
            "status": status, "carrier": f"theory223-{slug}.json",
            "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t223-e-client-" + slug, "source": node, "target": "t223-theory",
            "kind": "client-in-campaign", "strength": status, "lossy": False,
            "open_frontier": True, "reflects": True, "guards": list(GUARDS),
            "evidence": f"theory223-{slug}.json"})
    benchmarks = load("theory223-benchmarks.json")["halos"]
    for index, row in enumerate(benchmarks, 1):
        slug, node = safe(row["benchmark"]), "t223-benchmark-" + safe(row["benchmark"])
        nodes.append({"id": node, "name": row["benchmark"], "rank": 5,
            "lineage": "theory223-benchmark", "status": row["authority"],
            "carrier": "theory223-benchmarks.json", "features": [row["advance"], row["new_input"]],
            "fiber": fibre(receiver="benchmark-halo", missing=row["remaining"])})
        edges.append({"id": f"t223-e-benchmark-{index}", "source": node,
            "target": "t223-client-benchmarks", "kind": "lane-in-halo", "strength": row["advance"],
            "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS),
            "evidence": "theory223-benchmarks.json"})
    markov, mobius = load("theory223-markov-memory.json"), load("theory223-mobius.json")
    annular, tube = load("theory223-annular.json"), load("theory223-tube-analytic.json")
    interfaces = load("theory223-interfaces.json")
    calibration, adjudication = load("theory223-calibration.json"), load("theory223-adjudication.json")
    n6 = mobius["closed_multiplicity_theorem"]["direct_rows"][-1]["closed_formula_counts"]
    coordinates = (
        ("MarkovCorrectionRanksByDegree", [0, 0, 0, 1, 8], "markov-memory", "exact-degree-profile"),
        ("MarkovJointMemoryRanks", [0, 0, 0, 6, 45], "markov-memory", "exact-degree-profile"),
        ("MarkovColumnSupports", [0, 0, 0, 2, 17], "markov-memory", "exact-degree-profile"),
        ("MobiusMultiplicityN6", [n6[str(i)] for i in range(1, 7)], "mobius", "all-n-theorem-instance"),
        ("DegreeFiveGramExponents", [273, 572, 112, 20, 2], "mobius", "all-n-theorem-instance"),
        ("AnnularCellProfile", [annular["cells"]["zero_states"], annular["cells"]["one_occurrences"], annular["cells"]["two_relations"]], "annular", "bounded-exact"),
        ("AnnularSCCProfile", [annular["strong_components"]["cap_only_count"], annular["strong_components"]["bidirectional_count"], annular["strong_components"]["underlying_weak_count"]], "annular", "bounded-exact"),
        ("IncidenceLaplacianProfile", [tube["incidence_spectral_distribution"][key] for key in ("states", "incidence_columns", "boundary_rank", "zero_multiplicity", "trace")], "tube-analytic", "finite-exact"),
        ("InterfaceReviewProfile", [interfaces["review_action_histogram"][key] for key in ("reuse-reviewed", "queue-explicit-contract-review", "blocked-request-missing-contract")], "interfaces", "exact-index"),
        ("CalibrationProfile", [calibration["separate_metrics"][key] for key in ("recovery", "temporal", "hostile_rejection", "blind_visibility")], "calibration", "calibration"),
        ("AdjudicationOutcomeProfile", adjudication["outcome_histogram"], "adjudication", "manual-scoped"),
        ("LeanDeclarationCount", lean["declaration_count"], "formal", "kernel-checked"),
    )
    for name, values, client, authority in coordinates:
        node = "t223-coordinate-" + safe(name)
        evidence = f"theory223-{client}.json" if client != "formal" else "theory223-lean-build-receipt.json"
        nodes.append({"id": node, "name": name, "rank": 1, "lineage": "theory223-coordinate",
            "status": authority, "carrier": evidence, "features": [values],
            "fiber": fibre(receiver="typed-coordinate", authority=authority, values=values)})
        edges.append({"id": "t223-e-coordinate-" + safe(name), "source": node,
            "target": "t223-theory", "kind": "coordinate-in-registry", "strength": "typed-addressed",
            "lossy": False, "open_frontier": False, "reflects": True, "guards": list(GUARDS),
            "evidence": evidence})
    for relative in MODULE_PATHS:
        slug, module = Path(relative).stem.lower(), "EnvLean." + Path(relative).stem
        node = "t223-formal-" + slug
        count = sum(row["module"] == module for row in lean["declarations"])
        nodes.append({"id": node, "name": module, "rank": 2, "lineage": "theory223-formal",
            "status": "kernel-checked", "carrier": relative,
            "features": [f"{count} exported declarations"],
            "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                           source_sha256=file_digest(relative))})
        edges.append({"id": "t223-e-formal-" + slug, "source": node, "target": "t223-theory",
            "kind": "formal-module-of-campaign", "strength": "kernel-checked-build", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS),
            "evidence": "theory223-lean-build-receipt.json"})
    cell_rows = (
        ("memory", "cross-degree boundary-memory obstruction", ["t223-client-markov-memory"]),
        ("forest", "Kreweras pointed-forest proof", ["t223-client-mobius"]),
        ("annular", "shaded history relation complex", ["t223-client-annular", "t223-cell-memory"]),
        ("dagger", "finite dagger spectral receiver", ["t223-client-tube-analytic", "t223-cell-annular"]),
        ("interfaces", "dependent interface and latent square", ["t223-client-interfaces", "t223-client-diagrams"]),
        ("residual", "operational diagram residual calculus", ["t223-client-residual", "t223-cell-interfaces"]),
        ("incremental", "affected-chart dependency complex", ["t223-client-incremental", "t223-cell-residual"]),
        ("CEGIS", "occurrence-history-prospective automata", ["t223-client-meta", "t223-cell-incremental"]),
        ("search", "three-level construction synthesis", ["t223-client-search", "t223-cell-CEGIS"]),
        ("calibration", "masked-temporal-hostile-blind calibration", ["t223-client-calibration", "t223-cell-search"]),
        ("adjudication", "manual portfolio adjudication", ["t223-client-adjudication", "t223-cell-calibration"]),
        ("formal", "selective kernel and exact reconstruction", ["t223-client-checkers", "t223-formal-markovmemory223", "t223-formal-mobiusmultiplicity223"]),
        ("unified", "Theory223 unified synthesis", ["t223-cell-memory", "t223-cell-forest", "t223-cell-dagger", "t223-cell-adjudication", "t223-cell-formal", "t223-client-synthesis"]),
    )
    for index, (slug, name, incidence) in enumerate(cell_rows):
        cells.append({"id": "t223-cell-" + slug, "name": name, "rank": 16 + min(index, 8),
            "status": "guarded-cross-chart", "incidence": incidence,
            "fiber": fibre(receiver=slug, authority="mixed-guarded")})
    for name, _arity, output, module, status in SCHEMAS:
        routes.append({"id": "T223-SCHEMA-" + safe(name).upper(), "role": "construction-schema",
            "status": status, "evidence": f"apoly/theory223_{module}.py", "route": [name, output],
            "authority": status, "residual": "manual promotion required"})
    for index, row in enumerate(adjudication["adjudications"], 1):
        routes.append({"id": f"T223-ADJ-{index:03d}", "role": "manual-adjudication",
            "status": row["outcome"], "evidence": "theory223-adjudication.json",
            "route": [row["candidate"], row["checker"]], "authority": "manual-scoped",
            "residual": row["missing"]})
    for index, row in enumerate(adjudication["discovery_ledger"], 1):
        routes.append({"id": f"T223-DISCOVERY-{index:02d}", "role": "cross-client-discovery",
            "status": row["outcome"], "evidence": "theory223-adjudication.json",
            "route": [row["candidate"], row["interpretation"]], "authority": row["checker"],
            "residual": row["missing"]})
    for index, row in enumerate(calibration["masked_recovery"], 1):
        routes.append({"id": f"T223-CAL-{index:02d}", "role": "masked-calibration",
            "status": "passed" if row["recovered"] else "failed", "evidence": "theory223-calibration.json",
            "route": [row["name"], row["best"]["output"]] + row["best"]["rules"], "authority": "calibration",
            "residual": "recovery does not establish novelty"})
    for row in ranking["candidates"]:
        routes.append({"id": f"T223-SUCCESSOR-{row['rank']:02d}", "role": "ranked-manual-successor",
            "status": "open", "evidence": "theory223-successor-ranking.json", "route": [row["frontier"]],
            "authority": "manual synthesis", "residual": row["aim"]})
        residuals.append({"id": f"T223-RESIDUAL-{row['rank']:02d}", "carrier": "t223-theory",
            "observer": "construction/native debt", "kernel": row["frontier"],
            "zero_means": row["aim"] + " is discharged", "status": "open", "guards": list(GUARDS),
            "fiber": fibre(authority="proposal")})
    for index, row in enumerate(benchmarks, 1):
        residuals.append({"id": f"T223-RESIDUAL-BENCHMARK-{index}", "carrier": "t223-theory",
            "observer": "benchmark native debt", "kernel": row["remaining"],
            "zero_means": row["benchmark"] + " reaches its named receiver", "status": "open",
            "guards": list(GUARDS), "fiber": fibre(authority="conditional", advance=row["advance"])})
    residuals.extend((
        {"id": "T223-RESIDUAL-MEMORY-TRANSITIONS", "carrier": "t223-theory",
         "observer": "cross-degree state coherence", "kernel": "incidence-compatible transition maps",
         "zero_means": "the degree-indexed boundary-state functor is constructed", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="staged")},
        {"id": "T223-RESIDUAL-PLANAR-TRACE", "carrier": "t223-theory",
         "observer": "standard-invariant completion debt", "kernel": annular["not_constructed"],
         "zero_means": "the guarded history precursor has a native positive planar receiver", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="open")},
        {"id": "T223-RESIDUAL-SUPPORT-SEVENTEEN", "carrier": "t223-theory",
         "observer": "support-growth law", "kernel": "canonical history map and next-degree support census",
         "zero_means": "the 2-to-17 coincidence has a structural theorem", "status": "conditional-conjecture",
         "guards": list(GUARDS), "fiber": fibre(authority="conditional")},
        {"id": "T223-RESIDUAL-ANALYTIC-L2", "carrier": "t223-theory",
         "observer": "analytic completion debt", "kernel": tube["tube_completion_ladder"][2:],
         "zero_means": "a trace-compatible closed infinite operator receiver exists", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="open")},
    ))
    return out


def atlas_bundle(lean, synthesis, ranking, pins):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(lean, synthesis, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({"format_version": 2,
        "identifier": "Coh_poly/Theory223-boundary-memory-construction-engine-v2-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory223/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", []))
                            + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": synthesis["aggregate_theorem"],
        "authority": "kernel, exact, bounded, manual, conditional, analogy, proposal, and open remain separate"})
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
            "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory223/atlas/{name}.jsonl",
            "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    p = pins["pins"]
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": p["atlas_manifest_sha256"],
        "parent_semantic_digest": p["atlas_target_digest"], "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target)}
    return parent, new, target, raws, manifest


def validate_atlas(parent, new, target):
    for name in COLLECTIONS:
        parent_ids = {row["id"] for row in parent[name]}
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or parent_ids.intersection(ids):
            raise PublicationError(f"atlas ID collision: {name}")
    node_ids = {row["id"] for row in target["nodes"]}
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {
        row["id"] for row in target["higher_cells"]}
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in new["edges"]):
        raise PublicationError("dangling atlas edge")
    if any(item not in relation_ids for row in new["higher_cells"] for item in row["incidence"]):
        raise PublicationError("dangling higher incidence")
    if any(row["carrier"] not in node_ids for row in new["residual_signatures"]):
        raise PublicationError("dangling residual carrier")
    if target["global_counts"] != {name: len(target[name]) for name in COLLECTIONS}:
        raise PublicationError("atlas count mismatch")


def install(outputs):
    for path, data in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.read_bytes() != data:
            raise PublicationError(f"immutable output differs: {path.relative_to(ROOT)}")
        if not path.exists():
            path.write_bytes(data)


def synthesis_document(panel, synthesis, ranking, atlas_manifest):
    results = "\n".join(f"{index}. **{row['name']}** — {row['statement']} ({row['authority']})."
                         for index, row in enumerate(synthesis["mathematical_results"], 1))
    capabilities = "\n".join(
        f"- **{row['capability']}** — operational on {row['clients']} independent clients."
        for row in synthesis["engine_v2_capabilities"])
    successors = "\n".join(f"{row['rank']}. **{row['frontier']}** — {row['aim']}."
                            for row in ranking["candidates"])
    counts = atlas_manifest["top_level_overlay"]["global_counts"]
    calibration, adjudication = synthesis["calibration"], synthesis["adjudication"]
    return f"""# Theory 223: Boundary Memory and Construction Engine v2

Theory223 converts the previous Markov obstruction into a constructive, degree-sensitive result,
closes the type-A Möbius multiplicity problem, constructs a guarded annular precursor, and makes
the global construction search operational at expression, adapter, and grammar levels. The rule
remains **freeze evidence, not ontology**.

## Aggregate theorem

{synthesis['aggregate_theorem']}

## Mathematical results

{results}

## Engine v2

{capabilities}

Calibration separately records {calibration['recovery']} masked recoveries,
{calibration['temporal']} temporal recoveries, {calibration['hostile_rejection']} hostile
rejections, and {calibration['blind_visibility']} blind three-lineage proposals. All
{adjudication['count']} retained candidates were manually adjudicated; no score or automaton
promoted a theorem.

## Global atlas

The append-only atlas now contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures. Exact numerical fingerprints are first-class
typed coordinates; open transition, planar-trace, support-growth, and analytic debts remain
searchable residuals.

## Successor frontier

{successors}

## Closure

Publication panel: `{panel['digest']}`. The 640-work ledger, 20 phase panels, fresh exact
reconstruction, 202-declaration Lean export, grammar reconstruction, and atlas reconstruction pass.
The finite history complex is not called a tube algebra; the incidence spectrum is not called an
L2 invariant; conditional benchmark paths remain conditional.
"""


def build(write=False):
    synthesis = load("theory223-synthesis.json")
    pins, complete = parent_pins(), completeness()
    assurance_packet, lean = assurance()
    ranking = ranking_packet(synthesis)
    _parent_grammar, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(
        lean, synthesis, ranking, pins)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    formula = load("theory223-mobius.json")["closed_multiplicity_theorem"]["formula"]
    checks = {
        "parent_pins_valid": valid_digest(pins),
        "campaign_complete": complete["receipt_count"] == 640 and complete["phase_count"] == 20,
        "formal_assurance": all(assurance_packet["checks"].values()),
        "twenty_eight_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == len(SCHEMAS) == 28,
        "twelve_typed_coordinates": sum(row.get("lineage") == "theory223-coordinate" for row in atlas_new["nodes"]) == 12,
        "thirteen_cross_chart_cells": len(atlas_new["higher_cells"]) == 13,
        "atlas_referential_integrity": True,
        "degree_growth_retained": load("theory223-markov-memory.json")["degree_four_specialization"]["combined_image_rank"] == 45,
        "all_n_formula_retained": "4n/(3n-m)" in formula,
        "forty_five_adjudications": load("theory223-adjudication.json")["manual_count"] == 45,
        "five_successors_retained": len(ranking["candidates"]) == 5,
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-publication-panel-v1", "theory": 223,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "assurance_digest": assurance_packet["digest"], "ranking_digest": ranking["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory223-parent-pins.json": json_bytes(pins),
        ROOT / "theory223-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory223-publication-assurance.json": json_bytes(assurance_packet),
        ROOT / "theory223-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory223-closure-panel.json": json_bytes(panel),
        ROOT / "theory-223.md": synthesis_document(panel, synthesis, ranking, atlas_manifest).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        grammar = reconstruct_grammar("atlas-deltas/theory223/grammar-manifest.json")
        atlas = fast_materialize("atlas-deltas/theory223/atlas/manifest.json")
        if digest_value(grammar) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(atlas) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
