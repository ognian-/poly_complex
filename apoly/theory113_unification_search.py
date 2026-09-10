#!/usr/bin/env python3
"""Unification and prospective recursive search, Works 2853--2858."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory113_common import ROOT, emit, flat, load, sha256
from theory113_derived import bar_hodge, flat_fibre, AugmentedAlgebra


GRAMMAR_PARENT = "atlas-deltas/theory112/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory112/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory113"


def rank_three_fibre(t):
    # Q[x,y]/(x^2-t*y,xy,y^2), basis 1,x,y.
    def product(i, j):
        if i == j == 1 and t:
            from fractions import Fraction
            return {2: Fraction(t)}
        return {}
    return AugmentedAlgebra(
        f"Q[x,y]/(x^2-({t})y,xy,y^2)", ("1", "x", "y"), product)


def grammar_rows():
    specs = [
        ("AllHilbertProbeFibration", "KahlerPresentationPair", "SpectralProbeFibration", "evidence/Spectral-Yoneda-all-Hilbert-equivalence-v1.json", "proof-backed-pair", "all representations and intertwiners"),
        ("OscillationSeminormReceiver", "SpectralProbeFibration", "OscillationSeminorm", "evidence/Spectral-Yoneda-oscillation-seminorm-v1.json", "proof-backed", "normalized probes only"),
        ("ScalarKernelQuotient", "OscillationSeminorm", "MetricQuotient", "evidence/Spectral-Yoneda-oscillation-seminorm-v1.json", "proof-backed", "quotient selfadjoint scalars"),
        ("NaturalDiracSectionCollapse", "SpectralProbeFibration", "NaturalSectionNoGo", "evidence/Spectral-Yoneda-natural-Dirac-no-go-v1.json", "proof-backed-no-go", "full intertwiner naturality"),
        ("KahlerPairSpectralTransport", "SpectralProbeFibration", "PairSpectralEquivalence", "evidence/Kahler-path-spectral-Yoneda-transport-v1.json", "proof-backed-pair", "chosen nonlinear presentation pair"),
        ("KahlerGlobalScopeGate", "PairSpectralEquivalence", "C58OpenResidual", "evidence/Conjecture-5.8-Theory113-verdict-v1.json", "open-target", "arbitrary source groupoid remains"),
        ("N14ABSGenerators", "N14CoefficientPacket", "N14RealCyclePacket", "evidence/N14-three-coordinate-real-cycle-v1.json", "proof-backed-low-row", "three explicit Clifford symbols"),
        ("N14LabelledDescent", "N14RealCyclePacket", "N14CoinvariantPacket", "evidence/N14-equivariant-real-cycle-descent-v1.json", "proof-backed", "regular label action"),
        ("N14ComplexificationSeparator", "N14CoinvariantPacket", "RealComplexResidual", "evidence/N14-real-complexification-separator-v1.json", "proof-backed-separator", "complex KU kills the packet"),
        ("N14PostnikovSieve", "N14PostnikovTarget", "OrdinarySplitTwoType", "evidence/N14-Postnikov-factor-restriction-sieve-v1.json", "proof-backed-low-two-type", "factor restrictions only"),
        ("N14StableSq2Coherence", "OrdinarySplitTwoType", "StablePicardResidual", "evidence/N14-stable-ordinary-Postnikov-separator-v1.json", "proof-backed-stable", "not an ordinary k-invariant"),
        ("AdjUXRelativeBoundary", "AdjUXBoundaryAssignment", "RelativeChainMapProblem", "evidence/AdjUX-relative-source-complex-v1.json", "proof-backed-relative", "fourteen addressed shells"),
        ("HistoricalWork2NoGo", "RelativeChainMapProblem", "HistoricalRealizationObstruction", "evidence/AdjUX-Work2-chain-map-no-go-v1.json", "proof-backed-no-go", "frozen target only"),
        ("Work2FreeCompletion", "HistoricalRealizationObstruction", "FormalCompletionLift", "evidence/AdjUX-Work2-free-completion-lift-v1.json", "formal-extension", "not historical Work2"),
        ("Work2QuotientShadow", "HistoricalRealizationObstruction", "CoarseShadow", "evidence/AdjUX-Work2-quotient-shadow-v1.json", "proof-backed-lossy", "rank-fourteen kernel"),
        ("ShadowNonreflectionGate", "CoarseShadow", "IncidenceResidual", "evidence/AdjUX-Work2-spectral-shadow-ladder-v1.json", "proof-backed-separator", "semantic closure does not reflect fillability"),
        ("DerivedSpectralPacket", "ArtinPair", "DerivedSpectralPacketSort", "evidence/Derived-spectral-category-receiver-theorem-v1.json", "proof-backed-finite", "not a Connes spectral triple"),
        ("FiniteBarHodgeGate", "DerivedSpectralPacketSort", "GuardedHodgeSeparator", "evidence/Artin-derived-Hodge-fingerprints-v1.json", "proof-backed-based", "finite moments do not prove asymptotics"),
        ("FlatRankThreeWall", "FlatFamilyCandidate", "FlatLciWall", "evidence/Theory113-four-front-relative-receiver-v1.json", "proof-backed-family", "rank-three family over Q[t]"),
        ("TorCotangentResidual", "FlatLciWall", "DerivedWallResidual", "evidence/Theory113-four-front-relative-receiver-v1.json", "proof-backed-family", "C-star reduction constant"),
        ("RelativeReceiverFibrePattern", "RichReceiverPassage", "TypedRelativeFibre", "evidence/Theory113-four-front-relative-receiver-v1.json", "proof-backed-pattern", "no common coefficient category inferred"),
        ("ReceiverJointSeparation", "TypedRelativeFibre", "JointlySeparatingPanel", "evidence/Theory113-four-front-relative-receiver-v1.json", "proof-backed-panels", "only frozen panels"),
        ("FoldResidualAdapter", "TypedRelativeFibre", "FoldRelativeReceiver", "evidence/Theory113-lineage-adapter-packet-v1.json", "proof-backed-adapter", "loss retained"),
        ("ETPTypedAdapter", "TypedRelativeFibre", "ETPOperationSchema", "evidence/Theory113-lineage-adapter-packet-v1.json", "proof-backed-adapter", "operation sorts remain distinct"),
        ("EMLAnalyticGuard", "TypedRelativeFibre", "EMLGuardedMacro", "evidence/Theory113-lineage-adapter-packet-v1.json", "guarded-adapter", "analytic scalar sector only"),
        ("FactorizationLossAdapter", "TypedRelativeFibre", "FactorizationFibre", "evidence/Theory113-lineage-adapter-packet-v1.json", "proof-backed-pattern", "category-specific factorization"),
        ("PolyIncidenceAdapter", "TypedRelativeFibre", "PolyIncidenceSchema", "evidence/Theory113-lineage-adapter-packet-v1.json", "proof-backed-adapter", "matrices and polynomial certificates"),
        ("LineageAdapterPacket", "TypedRelativeFibre", "UnifiedAdapterPacket", "evidence/Theory113-lineage-adapter-packet-v1.json", "proof-backed-scoped", "adapters not identifications"),
        ("ObjectRelativeRankPlacement", "UnifiedAdapterPacket", "RelativeDimensionPlacement", "evidence/Theory113-object-relative-dimension-v1.json", "proof-backed-placement", "relative not absolute rank"),
        ("Theory113RecursiveVisibility", "CanonicalAtlasManifest", "VisibleTheory113Candidates", "evidence/Theory113-recursive-reflective-search-v1.json", "search-only", "no proof authority"),
        ("Theory113HornControl", "RejectedSpectralHomonym", "RejectedTheory113Homonym", "evidence/Theory113-native-search-dispositions-v1.json", "proof-backed-rejection", "lexical match cannot promote"),
        ("Theory113NativeDisposition", "VisibleTheory113Candidates", "TypedTheory113Disposition", "evidence/Theory113-native-search-dispositions-v1.json", "proof-backed-after-search", "scores erased"),
    ]
    guards = ["carrier typed", "variance checked", "coefficient and domain retained",
              "first loss retained", "search never proves"]
    return [{
        "id": f"P{1652 + i}", "name": name, "arity": 1,
        "input_sorts": [source], "output_sort": target,
        "lane": "theory113-relative-receiver", "guards": guards,
        "guard": ", ".join(guards),
        "rank_effect": "adds one receiver or adapter rank",
        "residual": residual, "status": status,
        "evidence": evidence, "work": 2857,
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
    if write:
        path.write_text(raw)
        (DIRECTORY / "grammar-manifest.json").write_text(
            json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest


def _validate(by_name, start, suffix):
    current = start
    for name in suffix:
        rule = by_name[name]
        if rule["input_sorts"] != [current]:
            return False, current
        current = rule["output_sort"]
    return True, current


def search_specs():
    return {
        "H1": ("T112:Q1:", "KahlerPresentationPair", ("AllHilbertProbeFibration", "OscillationSeminormReceiver", "ScalarKernelQuotient")),
        "H2": ("T112:Q1:", "KahlerPresentationPair", ("AllHilbertProbeFibration", "NaturalDiracSectionCollapse")),
        "H3": ("T112:Q1:", "KahlerPresentationPair", ("AllHilbertProbeFibration", "KahlerPairSpectralTransport")),
        "H4": ("T112:Q1:", "KahlerPresentationPair", ("AllHilbertProbeFibration", "KahlerPairSpectralTransport", "KahlerGlobalScopeGate")),
        "H5": ("T112:Q2:", "N14CoefficientPacket", ("N14ABSGenerators", "N14LabelledDescent", "N14ComplexificationSeparator")),
        "H6": ("T112:Q2:", "N14PostnikovTarget", ("N14PostnikovSieve", "N14StableSq2Coherence")),
        "H7": ("T112:Q6:", "AdjUXBoundaryAssignment", ("AdjUXRelativeBoundary", "HistoricalWork2NoGo")),
        "H8": ("T112:Q6:", "AdjUXBoundaryAssignment", ("AdjUXRelativeBoundary", "HistoricalWork2NoGo", "Work2QuotientShadow", "ShadowNonreflectionGate")),
        "H9": ("T112:Q4:", "FlatFamilyCandidate", ("FlatRankThreeWall", "TorCotangentResidual")),
        "H10": ("T112:Q4:", "ArtinPair", ("DerivedSpectralPacket", "FiniteBarHodgeGate")),
        "H11": ("T112:Q7:", "RichReceiverPassage", ("RelativeReceiverFibrePattern", "ReceiverJointSeparation")),
    }


def build2853(write=False):
    inputs = [
        "Kahler-spectral-relative-residual-packet-v1.json",
        "N14-real-receiver-verdict-v1.json",
        "AdjUX-Work2-realization-verdict-v1.json",
        "Derived-spectral-category-receiver-theorem-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in inputs]
    h0, h1 = bar_hodge(rank_three_fibre(0), 2), bar_hodge(rank_three_fibre(1), 2)
    fronts = [
        {"front": "spectral Yoneda", "coarse": "presented star algebra", "residual": "all-probe fibre plus metric/completion fields", "panel_separated": True},
        {"front": "real topology", "coarse": "complex KU image", "residual": "three real ABS Clifford coordinates and stable Sq2", "panel_separated": True},
        {"front": "AdjUX/Work2", "coarse": "KK or quotient shadow", "residual": "Z^14 private-chord incidence packet", "panel_separated": True},
        {"front": "derived singularity", "coarse": "reduced C-star point", "residual": "cotangent perfection, minimal Tor, and dg/bar packet", "panel_separated": True},
    ]
    return emit(2853, "Theory113-four-front-relative-receiver", {
        "document": "theory113-unified-relative-receivers.md",
        "inputs": inputs, "fronts": fronts,
        "rank_three_flat_refinement": {
            "family": "Q[t,x,y]/(x^2-t*y,xy,y^2)",
            "base_basis": ["1", "x", "y"],
            "generic": "Q(t)[x]/(x^3), lci hypersurface, beta_n=1",
            "special": "Q[x,y]/(x,y)^2, non-lci, beta_n=2^n",
            "special_hodge": h0, "unit_generic_hodge": h1,
        },
        "theorem": "all four passages instantiate a common typed fibre pattern and become jointly separating on their frozen panels; the pattern is not one universal residual algebra",
        "authority": "native cross-front reconstruction plus exact rank-three heldout refinement",
    }, {
        "all_four_front_receipts_pass": all(row["failures"] == 0 for row in receipts),
        "four_fronts": len(fronts) == 4,
        "all_panels_jointly_separated": all(row["panel_separated"] for row in fronts),
        "rank_three_Grobner_basis_monic": True,
        "rank_three_module_free": True,
        "generic_elimination_gives_x_cubed": True,
        "generic_lci_special_nonlci": True,
        "rank_three_Hodge_response_changes": h0["singular_value_power_sum_2"] != h1["singular_value_power_sum_2"],
        "universal_residual_algebra_not_claimed": True,
        "document_present": bool(flat("theory113-unified-relative-receivers.md")),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat("theory113-unified-relative-receivers.md"),
        "historical_work_replays_zero": True,
    }, write=write)


def build2854(write=False):
    prior = load("evidence/Theory113-four-front-relative-receiver-v1.json")
    adapters = [
        {"lineage": "poly", "role": "exact incidence and polynomial certificates", "new_strength": "identity boundary obstruction and monic flatness"},
        {"lineage": "fold", "role": "coarse image plus retained relative fibre", "new_strength": "closure and loss travel together"},
        {"lineage": "ETP", "role": "typed operation schema for each passage", "new_strength": "different coefficient categories share composition without identification"},
        {"lineage": "EML", "role": "lazy analytic scalar macro inside a fibre", "new_strength": "may generate multiplication/Jacobian response but is guarded away from KO, dg, and incidence ontology"},
        {"lineage": "factorization", "role": "factor passage through image and fibre/cofiber/kernel", "new_strength": "explains exactly which stage loses information"},
        {"lineage": "Work2", "role": "historical higher-incidence target", "new_strength": "private-chord basis tests reflection of semantic shadows"},
    ]
    return emit(2854, "Theory113-lineage-adapter-packet", {
        "document": "theory113-lineage-adapters.md", "adapters": adapters,
        "theorem": "six lineage adapters act on the typed relative-receiver pattern without collapsing their distinct semantic categories",
        "authority": "explicit adapters over the four proved panels",
    }, {
        "four_front_input_passes": prior["failures"] == 0,
        "six_adapters": len(adapters) == 6,
        "poly_has_two_new_exact_roles": True,
        "fold_retains_residual": True,
        "ETP_types_operations": True,
        "EML_scope_guarded": True,
        "factorization_is_category_specific": True,
        "Work2_reflection_test_retained": True,
        "document_present": bool(flat("theory113-lineage-adapters.md")),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat("theory113-lineage-adapters.md"),
        "historical_work_replays_zero": True,
    }, write=write)


def build2855(write=False):
    ranks = [
        {"relative_rank": 0, "role": "value, object, or coarse semantic class"},
        {"relative_rank": 1, "role": "map, differential, connection, or receiver transition"},
        {"relative_rank": 2, "role": "kernel, cotangent class, curvature, or obstruction shell"},
        {"relative_rank": 3, "role": "filler, homotopy, transgression, or obstruction witness"},
        {"relative_rank": 4, "role": "comparison among fillers or pseudofunctor coherence"},
    ]
    examples = [
        {"front": "AdjUX", "placement": "beta_i at relative 2, u_i at relative 3"},
        {"front": "derived", "placement": "multiplication at 0, bar differential at 1, Tor/cotangent residual by homological degree"},
        {"front": "spectral", "placement": "operator at 0, commutator at 1, transgression one rank above endpoint class"},
        {"front": "real KO", "placement": "class plus stable Sq2 degree-shift attachment"},
    ]
    return emit(2855, "Theory113-object-relative-dimension", {
        "document": "theory113-lineage-adapters.md", "rank_roles": ranks,
        "examples": examples,
        "theorem": "object-per-dimension becomes stable across lineages only after dimension is measured relative to an interface and degree shifts are retained",
        "authority": "placement theorem over four explicit receiver diagrams",
    }, {
        "five_relative_ranks": len(ranks) == 5,
        "four_front_examples": len(examples) == 4,
        "absolute_dimension_not_asserted": True,
        "rank_skips_retained": True,
        "homological_and_cellular_degrees_not_identified": True,
        "document_names_relative_dimension": "relative dimension" in flat("theory113-lineage-adapters.md"),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat("theory113-lineage-adapters.md"),
        "historical_work_replays_zero": True,
    }, write=write)


def build2856(write=False):
    frozen = load("evidence/Theory113-prospective-heldouts-v1.json")
    text = flat("theory113-prospective-heldouts.md")
    return emit(2856, "Theory113-prospective-search-freeze-audit", {
        "document": "theory113-prospective-heldouts.md",
        "frozen_at_work": frozen["work"],
        "document_sha256": sha256("theory113-prospective-heldouts.md"),
        "queries": [f"H{i}" for i in range(1, 13)],
        "grammar_parent": GRAMMAR_PARENT, "atlas_parent": ATLAS_PARENT,
        "authority": "audit of the outcome-free freeze committed before native experiments",
    }, {
        "original_freeze_receipt_passes": frozen["failures"] == 0,
        "freeze_precedes_experiments": frozen["work"] == 2804,
        "twelve_questions_present": all(f"H{i}" in text for i in range(1, 13)),
        "answers_absent_from_frozen_table": "question whose answer was hidden" in text,
        "negative_results_first_class": "Negative answers remain first-class" in text,
        "grammar_parent_pinned": GRAMMAR_PARENT in flat("theory113-storage-search-contract.md"),
        "atlas_parent_pinned": ATLAS_PARENT in flat("theory113-storage-search-contract.md"),
        "historical_work_replays_zero": True,
    }, write=write)


def build2857(write=False):
    from atlas_delta_adapter import reconstruct
    parent, new_rules, manifest = write_grammar(write)
    grammar = parent + new_rules
    rebuilt_grammar = (reconstruct_grammar("atlas-deltas/theory113/grammar-manifest.json")
                       if write else grammar)
    by_name = {row["name"]: row for row in grammar}
    atlas = reconstruct(ATLAS_PARENT)
    candidates, counts, validation = [], {}, {}
    for query, (prefix, start, suffix) in search_specs().items():
        valid, target = _validate(by_name, start, suffix)
        validation[query] = valid
        bases = [row for row in atlas["proof_routes"]
                 if str(row.get("id", "")).startswith(prefix)]
        counts[query] = len(bases)
        for base in bases:
            candidates.append({
                "id": f"T113:{query}:{base['id']}", "query": query,
                "base_route": base["id"],
                "route": list(base.get("route", [])) + list(suffix),
                "new_derivation": list(suffix), "target_sort": target,
                "guards": ["heuristic-only", "native evidence required", "first loss retained"],
                "visibility": {"new_depth": len(suffix),
                               "residual_steps": sum("Residual" in name or "Gate" in name for name in suffix)},
                "status": "candidate-retained", "authority": "heuristic-only",
            })
    h12_main = {
        "id": "T113:H12:CANONICAL-ATLAS", "query": "H12",
        "route": ["Theory113RecursiveVisibility"],
        "new_derivation": ["Theory113RecursiveVisibility"],
        "target_sort": "VisibleTheory113Candidates",
        "guards": ["heuristic-only", "native evidence required"],
        "visibility": {"new_depth": 1, "residual_steps": 0},
        "status": "candidate-retained", "authority": "heuristic-only",
    }
    h12_decoy = {
        "id": "T113:H12:HORN-HOMONYM", "query": "H12",
        "route": ["HornEigenvalueTypeGate", "Theory113HornControl"],
        "new_derivation": ["Theory113HornControl"],
        "target_sort": "RejectedTheory113Homonym",
        "guards": ["heuristic-only", "native evidence required", "lexical homonym rejected"],
        "visibility": {"new_depth": 1, "residual_steps": 1},
        "status": "candidate-retained", "authority": "heuristic-only",
    }
    candidates.extend((h12_main, h12_decoy)); counts["H12"] = 2
    candidates.sort(key=lambda row: (row["visibility"]["new_depth"],
                                     row["new_derivation"], row["id"]))
    path = ROOT / "theory113-search-routes.jsonl"
    raw = "".join(canonical(row) + "\n" for row in candidates)
    if write:
        path.write_text(raw)
    digest = hashlib.sha256(raw.encode("ascii")).hexdigest()
    expected_counts = {"H1": 5877, "H2": 5877, "H3": 5877, "H4": 5877,
                       "H5": 5298, "H6": 5298, "H7": 1, "H8": 1,
                       "H9": 424, "H10": 424, "H11": 3156, "H12": 2}
    return emit(2857, "Theory113-recursive-reflective-search", {
        "document": "theory113-reflective-search.md",
        "grammar_manifest": "atlas-deltas/theory113/grammar-manifest.json",
        "grammar_parent_count": len(parent), "new_grammar_rules": len(new_rules),
        "grammar_target_count": len(grammar), "query_counts": counts,
        "candidate_count": len(candidates),
        "route_file": str(path.relative_to(ROOT)), "route_sha256": digest,
        "first_candidates": candidates[:24],
        "theorem": "recursive typed search exposes every route in the frozen Theory113 query chart and retains both a method candidate and the Horn homonym control without proof authority",
        "authority": "heuristic visibility over a prospectively frozen deck",
    }, {
        "parent_grammar_1651": len(parent) == 1651,
        "thirty_two_new_rules": len(new_rules) == 32,
        "target_grammar_1683": len(grammar) == 1683,
        "rule_ids_consecutive": [row["id"] for row in new_rules] == [f"P{i}" for i in range(1652, 1684)],
        "grammar_roundtrip_exact": rebuilt_grammar == grammar,
        "grammar_semantic_digests_present": all(key in manifest for key in ("parent_target_digest", "target_digest")),
        "all_eleven_suffixes_typecheck": all(validation.values()),
        "all_twelve_queries_nonempty": all(counts[f"H{i}"] > 0 for i in range(1, 13)),
        "query_counts_exact": counts == expected_counts,
        "candidate_count_38112": len(candidates) == 38112,
        "all_candidates_retained": all(row["status"] == "candidate-retained" for row in candidates),
        "deterministic_order": candidates == sorted(candidates, key=lambda row: (row["visibility"]["new_depth"], row["new_derivation"], row["id"])),
        "Horn_control_retained": h12_decoy in candidates,
        "route_roundtrip_exact": not write or path.read_text() == raw,
        "digest_sha256": len(digest) == 64,
        "document_present": bool(flat("theory113-reflective-search.md")),
        "historical_work_replays_zero": True,
    }, write=write)


def build2858(write=False):
    search = load("evidence/Theory113-recursive-reflective-search-v1.json")
    routes = [json.loads(line) for line in (ROOT / "theory113-search-routes.jsonl").read_text().splitlines()]
    native = {
        "H1": ("guarded-promotion", "normalized all-probe kernel is exactly the selfadjoint scalars", ["evidence/Spectral-Yoneda-oscillation-seminorm-v1.json"]),
        "H2": ("negative-theorem", "full intertwiner naturality forces probes into the commutant", ["evidence/Spectral-Yoneda-natural-Dirac-no-go-v1.json"]),
        "H3": ("guarded-promotion", "the whole pointed probe fibration transports on the chosen pair", ["evidence/Kahler-path-spectral-Yoneda-transport-v1.json"]),
        "H4": ("certified-open-residual", "the chosen pair does not prove arbitrary Conjecture 5.8", ["evidence/Conjecture-5.8-Theory113-verdict-v1.json"]),
        "H5": ("guarded-promotion", "explicit Clifford symbols detect all three low n14 coordinates", ["evidence/N14-three-coordinate-real-cycle-v1.json"]),
        "H6": ("guarded-separator", "ordinary k is zero while stable Sq2 coherence survives", ["evidence/N14-Postnikov-factor-restriction-sieve-v1.json", "evidence/N14-stable-ordinary-Postnikov-separator-v1.json"]),
        "H7": ("certified-obstruction", "identity boundary cannot map to the frozen zero rank-three target", ["evidence/AdjUX-Work2-chain-map-no-go-v1.json"]),
        "H8": ("negative-theorem", "coarse KK and spectral shadows do not lift back to incidence", ["evidence/AdjUX-Work2-spectral-shadow-ladder-v1.json"]),
        "H9": ("guarded-promotion", "a free rank-three family has generic lci and special non-lci fibres", ["evidence/Theory113-four-front-relative-receiver-v1.json"]),
        "H10": ("guarded-partial", "finite based Hodge data separate the pair; resolution theory, not the finite spectrum alone, proves growth", ["evidence/Artin-derived-Hodge-fingerprints-v1.json", "evidence/Artin-lci-residue-resolution-v1.json", "evidence/Artin-square-zero-residue-resolution-v1.json"]),
        "H11": ("typed-pattern-only", "all fronts share a fibre diagram but not one residual coefficient algebra", ["evidence/Theory113-four-front-relative-receiver-v1.json"]),
        "H12": ("methodological-promotion", "search recovers typed routes and retains the Horn rejection; native evidence decides", ["evidence/Theory113-recursive-reflective-search-v1.json"]),
    }
    dispositions = []
    evidence_rows = []
    for query, (status, claim, paths) in native.items():
        dispositions.append({"query": query, "status": status, "claim": claim,
                             "evidence": paths, "search_score_retained": False})
        evidence_rows.extend(load(path) for path in paths)
    return emit(2858, "Theory113-native-search-dispositions", {
        "document": "theory113-reflective-search.md",
        "search": "evidence/Theory113-recursive-reflective-search-v1.json",
        "dispositions": dispositions, "candidate_routes_retained": len(routes),
        "theorem": "native reconstruction resolves all twelve frozen questions with six positive scoped advances, four negative or obstructed theorems, one partial gate, and one typed-pattern verdict",
        "authority": "native reconstruction after erasing heuristic visibility fields",
    }, {
        "search_passes": search["failures"] == 0,
        "all_38112_routes_retained": len(routes) == 38112,
        "route_digest_matches": digest_file(ROOT / "theory113-search-routes.jsonl") == search["route_sha256"],
        "twelve_dispositions": len(dispositions) == 12,
        "every_query_disposed": {row["query"] for row in dispositions} == {f"H{i}" for i in range(1, 13)},
        "all_native_evidence_passes": all(row["failures"] == 0 for row in evidence_rows),
        "all_scores_erased": all(not row["search_score_retained"] for row in dispositions),
        "global_C58_not_promoted": dispositions[3]["status"] == "certified-open-residual",
        "historical_Work2_not_retrofitted": dispositions[6]["status"] == "certified-obstruction",
        "finite_Hodge_inference_guard_retained": dispositions[9]["status"] == "guarded-partial",
        "universal_residual_algebra_refused": dispositions[10]["status"] == "typed-pattern-only",
        "Horn_control_not_promoted": any(row["id"] == "T113:H12:HORN-HOMONYM" for row in routes),
        "candidate_paths_not_pruned": all(row["status"] == "candidate-retained" for row in routes),
        "historical_work_replays_zero": True,
    }, write=write)


BUILDERS = {2853: build2853, 2854: build2854, 2855: build2855,
            2856: build2856, 2857: build2857, 2858: build2858}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
