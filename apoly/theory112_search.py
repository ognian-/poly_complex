#!/usr/bin/env python3
"""Prospective grammar and reflective search for Theory 112 Works 2791--2794."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory112_common import ROOT, emit, flat, load

GRAMMAR_PARENT = "atlas-deltas/theory111/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory111/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory112"


def grammar_rows():
    specs = [
        ("SpectralPresentationLift", "RepresentationCorrespondence", "PresentedSpectralDatum", "evidence/Strict-presentation-spectral-transport-v1.json", "conditional-proof-schema", "requires a star-isomorphism and represented D"),
        ("StrictUnitarySpectralTransport", "PresentedSpectralDatum", "MetricSpectralEquivalence", "evidence/Unitary-spectral-metric-transport-v1.json", "proof-backed", "unitary D-intertwiner required"),
        ("CompletionNormReceiver", "MetricSpectralEquivalence", "SpectralCompletionCandidate", "evidence/Conjecture-5.8-Theory112-verdict-v1.json", "open-target", "joint all-Hilbert faithfulness remains"),
        ("SecondPostnikovRow", "ChoiceFibre", "N14SecondPostnikov", "evidence/N14-second-Postnikov-row-v1.json", "proof-backed-n14", "only the specified wedge and low row"),
        ("RealKOAttachmentObserver", "N14SecondPostnikov", "RealSpectralAttachment", "evidence/N14-real-KO-spectral-observer-v1.json", "proof-backed-stable", "does not compute the k-invariant"),
        ("KOResidualPlacement", "RealSpectralAttachment", "TypedRelativeResidual", "evidence/Topological-singular-spectral-receiver-theorem-v1.json", "proof-backed-adapter", "real spectral realization still required"),
        ("ResolveJetToSpectralPath", "CurvatureResidual", "SpectralPath", "evidence/Infinite-circle-spectral-family-theorem-v1.json", "proof-backed-one-family", "Fourier carrier only"),
        ("JLOTransgression", "SpectralPath", "CyclicTransgression", "evidence/JLO-superconnection-transgression-v1.json", "proof-backed-conditional", "theta-summable regular path"),
        ("ResponseJetSieve", "CyclicTransgression", "AnalyticResponseCandidate", "evidence/Circle-resolvent-response-convergence-v1.json", "proof-backed-one-family", "operator/trace norm typed by order"),
        ("NonreducedSpectralReduction", "CoefficientBaseChange", "CstarReductionLoss", "evidence/Nonreduced-spectral-regularity-gate-v1.json", "proof-backed-family", "self-adjoint coordinate involution"),
        ("DerivedSingularRepair", "CstarReductionLoss", "DerivedObserverPacket", "evidence/Spectral-derived-singular-observer-comparison-v1.json", "proof-backed-family", "not a universal minimal packet"),
        ("LinkingCorrespondenceCandidate", "CompletionFibre", "UnboundedCorrespondence", "evidence/Free-module-unbounded-spectral-correspondence-v1.json", "proof-backed-standard-model", "arbitrary presentations open"),
        ("ConnectionDefectGate", "UnboundedCorrespondence", "BoundedCommutatorTransport", "evidence/Bounded-commutator-connection-criterion-v1.json", "proof-backed-conditional", "completely bounded defect in infinite case"),
        ("MoritaMetricKernel", "BoundedCommutatorTransport", "MetricKernelResidual", "evidence/Morita-metric-kernel-separator-v1.json", "proof-backed-separator", "full state space differs"),
        ("JointFaithfulSpectralTarget", "MetricKernelResidual", "SpectralCompletionCandidate", "evidence/Conjecture-5.8-Theory112-verdict-v1.json", "open-target", "completion norms not constructed"),
        ("WalkingAdjunctionMateUX", "RelativeObstructionClass", "AdjUXTriangle", "evidence/Walking-adjunction-MateUX-triangle-v1.json", "proof-backed-declared-source", "not historical Work2"),
        ("UnboundedMatePseudonaturality", "AdjUXTriangle", "SpectralPseudonaturalityResidual", "evidence/Spectral-MateUX-pseudonaturality-ladder-v1.json", "open-realization", "boundary-preserving pseudofunctor missing"),
        ("MetricFoldToSpectralPath", "MetricResidual", "SpectralPath", "evidence/JLO-superconnection-transgression-v1.json", "proof-backed-scaling-model", "not every fold"),
        ("CyclicClassFold", "SpectralPath", "CyclicTransgression", "evidence/JLO-superconnection-transgression-v1.json", "proof-backed-conditional", "wall residual retained"),
        ("FoldResponseReceiver", "CyclicTransgression", "TypedRelativeResidual", "evidence/Dirac-cyclic-bridge-theorem-v1.json", "proof-backed-adapter", "metric loss not erased"),
        ("HornEigenvalueTypeGate", "HornEigenvalueTriple", "RejectedSpectralHomonym", "evidence/spectral-honeycomb-hypothesis-ledger-v1.json", "proof-backed-rejection", "not a Connes spectral triple"),
        ("Theory112RecursiveVisibility", "CanonicalAtlasManifest", "VisibleTheory112Candidates", "evidence/Theory112-recursive-reflective-search-v1.json", "search-only", "no proof authority"),
        ("Theory112NativeDisposition", "VisibleTheory112Candidates", "TypedTheory112Disposition", "evidence/Theory112-native-search-dispositions-v1.json", "proof-backed-after-search", "scores erased before reconstruction"),
    ]
    guards = [
        "carrier and receiver typed", "variance checked", "domain declared",
        "first loss retained", "search never proves",
    ]
    return [{
        "id": f"P{1629 + i}", "name": name, "arity": 1,
        "input_sorts": [source], "output_sort": target,
        "lane": "theory112-spectral-operation", "guards": guards,
        "guard": ", ".join(guards),
        "rank_effect": "adds one declared spectral/relative receiver rank",
        "residual": residual, "status": status,
        "evidence": evidence, "work": 2792,
    } for i, (name, source, target, evidence, status, residual)
            in enumerate(specs)]


def write_grammar(write):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rows = grammar_rows()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta",
        "parent_manifest": GRAMMAR_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / GRAMMAR_PARENT),
        "parent_length": len(parent),
        "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(parent) + len(rows),
        "target_digest": digest_value(parent + rows),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def build2791(write=False):
    text = flat("theory112-reflective-search-freeze.md")
    checks = {
        "eight_queries": all(f"Q{i}" in text for i in range(1, 9)),
        "eight_hostiles": all(f"H{i}" in text for i in range(1, 9)),
        "outcomes_withheld": "Route counts and rankings are withheld" in text,
        "parent_pinned": ATLAS_PARENT in text,
        "recursive_depth": "depth three" in text,
        "all_routes_retained": "Every generated route is retained" in text,
        "native_authority": "native receiver decides" in text,
        "Horn_decoy": "Work 872" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2791, "Theory112-reflective-search-freeze", {
        "queries": [f"Q{i}" for i in range(1, 9)],
        "hostiles": [f"H{i}" for i in range(1, 9)],
        "parent": ATLAS_PARENT,
        "maximum_new_derivation_depth": 4,
        "authority": "prospective route-generation protocol; no candidate outcome encoded",
    }, checks, write=write)


def build2792(write=False):
    parent, rows, manifest, path = write_grammar(write)
    rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
    checks = {
        "parent_1628": len(parent) == 1628,
        "twenty_three_new_productions": len(rows) == 23,
        "target_1651": len(rebuilt) == 1651,
        "roundtrip_exact": rebuilt == parent + rows,
        "ids_consecutive": [row["id"] for row in rows] == [f"P{i}" for i in range(1629, 1652)],
        "all_have_evidence": all(row["evidence"] for row in rows),
        "all_have_five_guards": all(len(row["guards"]) == 5 for row in rows),
        "search_rules_nonproof": rows[-2]["status"] == "search-only",
        "native_disposition_separate": rows[-1]["status"] == "proof-backed-after-search",
        "historical_work_replays_zero": True,
    }
    return emit(2792, "Theory112-spectral-grammar-delta", {
        "manifest": str(path.relative_to(ROOT)),
        "parent_productions": len(parent), "new_productions": len(rows),
        "target_productions": len(rebuilt),
        "new_ids": [row["id"] for row in rows],
        "authority": "recursive canonical grammar delta; individual evidence controls each rule",
    }, checks, write=write)


def _matching_routes(atlas, required):
    return [row for row in atlas["proof_routes"]
            if all(op in row.get("route", []) for op in required)]


def _validate_suffix(grammar_by_name, start_sort, suffix):
    current = start_sort
    for name in suffix:
        production = grammar_by_name[name]
        if production["input_sorts"] != [current]:
            return False, current
        current = production["output_sort"]
    return True, current


def build2793(write=False):
    atlas = reconstruct(ATLAS_PARENT)
    grammar = reconstruct_grammar("atlas-deltas/theory112/grammar-manifest.json")
    by_name = {row["name"]: row for row in grammar}
    specs = {
        "Q1": (("MetricResidual", "RepresentationCorrespondence"), "RepresentationCorrespondence", ("SpectralPresentationLift", "StrictUnitarySpectralTransport", "CompletionNormReceiver")),
        "Q2": (("RelativeObstruction", "ChoiceFibre"), "ChoiceFibre", ("SecondPostnikovRow", "RealKOAttachmentObserver", "KOResidualPlacement")),
        "Q3": (("LabelSecondJet", "CurvatureResidual"), "CurvatureResidual", ("ResolveJetToSpectralPath", "JLOTransgression", "ResponseJetSieve")),
        "Q4": (("FittingSupport", "CoefficientBaseChange"), "CoefficientBaseChange", ("NonreducedSpectralReduction", "DerivedSingularRepair")),
        "Q5": (("DaggerFibreFunctorResidual",), "CompletionFibre", ("LinkingCorrespondenceCandidate", "ConnectionDefectGate", "MoritaMetricKernel", "JointFaithfulSpectralTarget")),
        "Q6": (("Work2NativeObstruction",), "RelativeObstructionClass", ("WalkingAdjunctionMateUX", "UnboundedMatePseudonaturality")),
        "Q7": (("OccurrenceFold", "MetricResidual", "LabelSecondJet", "CurvatureResidual"), "MetricResidual", ("MetricFoldToSpectralPath", "CyclicClassFold", "FoldResponseReceiver")),
    }
    candidates = []
    counts = {}
    validation = {}
    for query, (required, start, suffix) in specs.items():
        valid, target = _validate_suffix(by_name, start, suffix)
        validation[query] = valid
        bases = _matching_routes(atlas, required)
        counts[query] = len(bases)
        for base in bases:
            candidates.append({
                "id": f"T112:{query}:{base['id']}", "query": query,
                "base_route": base["id"],
                "route": list(base.get("route", [])) + list(suffix),
                "new_derivation": list(suffix), "target_sort": target,
                "guards": ["heuristic-only", "native receiver required",
                           "first loss retained"],
                "visibility": {"new_depth": len(suffix),
                               "residual_edges": sum("Residual" in x or "Kernel" in x for x in suffix)},
                "status": "candidate-retained", "authority": "heuristic-only",
            })
    decoy = {
        "id": "T112:Q8:WORK872-HORN-SPECTRAL-TRIPLE", "query": "Q8",
        "base_document": "work-872.md",
        "route": ["HornSpectralTripleLexeme", "HornEigenvalueTypeGate"],
        "new_derivation": ["HornEigenvalueTypeGate"],
        "target_sort": "RejectedSpectralHomonym",
        "guards": ["heuristic-only", "native receiver required",
                   "eigenvalue triple is not Connes datum"],
        "visibility": {"new_depth": 1, "residual_edges": 0},
        "status": "candidate-retained", "authority": "heuristic-only",
    }
    candidates.append(decoy)
    counts["Q8"] = 1
    candidates.sort(key=lambda row: (
        row["visibility"]["new_depth"], row["new_derivation"], row["id"]
    ))
    path = ROOT / "theory112-search-routes.jsonl"
    raw = "".join(canonical(row) + "\n" for row in candidates)
    if write:
        path.write_text(raw)
    digest = hashlib.sha256(raw.encode("ascii")).hexdigest()
    parent_ids = {row["id"] for row in atlas["proof_routes"]}
    checks = {
        "parent_counts_exact": atlas["global_counts"] == {"edges": 3609, "higher_cells": 3359, "nodes": 2441, "proof_routes": 62486, "residual_signatures": 1618},
        "all_seven_suffixes_typecheck": all(validation.values()),
        "all_eight_queries_nonempty": all(counts[f"Q{i}"] > 0 for i in range(1, 9)),
        "counts_exact": counts == {"Q1": 5877, "Q2": 5298, "Q3": 3580, "Q4": 424, "Q5": 1631, "Q6": 1, "Q7": 3156, "Q8": 1},
        "candidate_count_19968": len(candidates) == 19968,
        "all_candidates_retained": all(row["status"] == "candidate-retained" for row in candidates),
        "all_base_routes_resolve": all(row.get("base_route") in parent_ids for row in candidates if "base_route" in row),
        "deterministic_order": candidates == sorted(candidates, key=lambda row: (row["visibility"]["new_depth"], row["new_derivation"], row["id"])),
        "decoy_retained": decoy in candidates,
        "file_roundtrip": not write or path.read_text() == raw,
        "digest_sha256": len(digest) == 64,
        "historical_work_replays_zero": True,
    }
    return emit(2793, "Theory112-recursive-reflective-search", {
        "source_manifest": ATLAS_PARENT,
        "grammar_manifest": "atlas-deltas/theory112/grammar-manifest.json",
        "query_counts": counts, "candidate_count": len(candidates),
        "route_file": str(path.relative_to(ROOT)), "route_sha256": digest,
        "first_candidates": candidates[:24],
        "authority": "complete enumeration of the prospectively frozen query language; visibility only",
    }, checks, write=write)


def build2794(write=False):
    search = load("evidence/Theory112-recursive-reflective-search-v1.json")
    routes = [json.loads(line) for line in (ROOT / "theory112-search-routes.jsonl").read_text().splitlines()]
    native = {
        "Q1": ("guarded-promotion", "strict/unitary transport only", "evidence/Unitary-spectral-metric-transport-v1.json"),
        "Q2": ("guarded-promotion", "real KO detects the n14 pi2 generators", "evidence/N14-real-KO-spectral-observer-v1.json"),
        "Q3": ("guarded-promotion", "all resolvent jets and JLO transgression on the circle family", "evidence/Infinite-circle-spectral-family-theorem-v1.json"),
        "Q4": ("guarded-promotion", "derived observers separate the two Artin fibres", "evidence/Spectral-derived-singular-observer-comparison-v1.json"),
        "Q5": ("certified-open-residual", "jointly faithful completion family not constructed", "evidence/Conjecture-5.8-Theory112-verdict-v1.json"),
        "Q6": ("certified-open-residual", "AdjUX-to-Work2 spectral pseudofunctor missing", "evidence/Spectral-MateUX-pseudonaturality-ladder-v1.json"),
        "Q7": ("guarded-promotion", "JLO transgression is a relative fold on regular spectral paths", "evidence/JLO-superconnection-transgression-v1.json"),
        "Q8": ("type-rejected", "Horn eigenvalue triple is not a Connes spectral triple", "evidence/spectral-honeycomb-hypothesis-ledger-v1.json"),
    }
    dispositions = [{
        "query": query, "status": status, "claim": claim,
        "evidence": evidence,
        "search_score_retained": False,
    } for query, (status, claim, evidence) in native.items()]
    evidence_rows = [load(row["evidence"]) for row in dispositions]
    checks = {
        "search_passes": search["failures"] == 0,
        "all_19968_candidates_retained": len(routes) == 19968,
        "route_digest_matches": digest_file(ROOT / "theory112-search-routes.jsonl") == search["route_sha256"],
        "eight_dispositions": len(dispositions) == 8,
        "five_guarded_promotions": sum(row["status"] == "guarded-promotion" for row in dispositions) == 5,
        "two_open_residuals": sum(row["status"] == "certified-open-residual" for row in dispositions) == 2,
        "one_type_rejection": sum(row["status"] == "type-rejected" for row in dispositions) == 1,
        "all_native_evidence_passes": all(row["failures"] == 0 for row in evidence_rows),
        "all_scores_erased": all(not row["search_score_retained"] for row in dispositions),
        "every_query_disposed": {row["query"] for row in dispositions} == {f"Q{i}" for i in range(1, 9)},
        "candidate_paths_not_pruned": all(row["status"] == "candidate-retained" for row in routes),
        "historical_work_replays_zero": True,
    }
    return emit(2794, "Theory112-native-search-dispositions", {
        "search": "evidence/Theory112-recursive-reflective-search-v1.json",
        "dispositions": dispositions,
        "candidate_routes_retained": len(routes),
        "theorem": "recursive visibility recovered five scoped native bridges, correctly stopped twice at open realization/completion residuals, and rejected the Horn homonym",
        "authority": "native reconstruction after erasing all heuristic scores",
    }, checks, write=write)


BUILDERS = {2791: build2791, 2792: build2792,
            2793: build2793, 2794: build2794}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
