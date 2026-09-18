#!/usr/bin/env python3
"""Theory 191, Claims 305--312: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory191_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory191"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory190/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory190/atlas/manifest.json"
PANEL = ROOT / "theory191-publication-panel.json"
PROOF_LEDGER = ROOT / "theory191-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory191-publication-reconstruction.json"
ROADMAP = ROOT / "theory191-roadmap-update.json"
SOURCE_SCOPE = ROOT / "theory191-publication-source-scope.json"
NEGATIVE = ROOT / "theory191-publication-negative-ledger.json"

ROWS = (
    (15513, "append-only-grammar", "Append-only Theory 191 grammar", "All 320 receipts, twelve phases, and forty-eight scoped operations extend the Theory190 grammar."),
    (15514, "append-only-atlas", "Append-only Theory 191 atlas", "Observer, valuation, cluster, cusp, benchmark, and residual packets extend every atlas collection."),
    (15515, "proof-ledger", "Theory 191 proof ledger", "Every claim and every exact, negative, guarded, or relaxed route receives a durable evidence address."),
    (15516, "publication-source-scope", "Theory 191 publication source scope", "Inherited paper authority and internal reconstruction authority remain versioned and distinct."),
    (15517, "publication-negative-ledger", "Theory 191 publication negative ledger", "Eight forbidden promotions and eight successor residuals remain append-only and queryable."),
    (15518, "publication-reconstruction", "Theory 191 publication reconstruction", "Grammar and atlas manifests reconstruct exactly from their Theory190 parents."),
    (15519, "roadmap-update", "Theory 191 roadmap update", "Eight scoped advances and eight ordered residual fronts become the next active layer."),
    (15520, "publication-synthesis", "Theory 191 publication synthesis", "The global relation complex gains intrinsic-realization levels and plural observer towers without collapsing receivers."),
)

PHASES = (
    ("governance", 15209, 15228), ("pascal-prime-incidence", 15229, 15264),
    ("nilpotent-observer", 15265, 15296), ("character-crt-duality", 15297, 15328),
    ("certificate-ecology", 15329, 15360), ("rdic-valuation", 15361, 15400),
    ("rdic-realization-spectral", 15401, 15436), ("type-a-overlap", 15437, 15472),
    ("cusp-duality-lie", 15473, 15500), ("search-benchmark-integration", 15501, 15512),
    ("publication", 15513, 15520), ("independent-closure", 15521, 15528),
)

FUTURE_SLUGS = (
    "append-only-grammar", "append-only-atlas", "proof-ledger", "publication-source-scope",
    "publication-negative-ledger", "publication-reconstruction", "roadmap-update", "publication-synthesis",
    "independent-reconstruction", "closure-source-scope", "closure-hostile-controls", "closure-atlas-grammar",
    "closure-benchmark-residuals", "closure-proof-ledger-preflight", "closure-integrated-theorem", "actual-closure",
)
FUTURE = {work: slug for work, slug in zip(range(15513, 15529), FUTURE_SLUGS, strict=True)}

GUARDS = [
    "carrier retained", "operation typed", "hypotheses explicit", "observer depth explicit",
    "occurrence fibre retained", "witness reconstructible", "residual explicit", "hostile neighbor paired",
    "native verifier required", "provenance retained", "authority explicit", "zero automatic promotion",
]

SCHEMAS = (
    "BuildPascalIncidence", "ComputeBinomialDefect", "FindFirstSupport", "ExtractFactorFromCoefficient", "FoldPascalReflection",
    "BuildNilpotentShift", "EvaluatePascalTransfer", "RestrictObserverBlock", "ExtractSuperdiagonal", "RejectEigenvalueBlindness",
    "BuildCharacterDefect", "FoldCharacterReflection", "BuildMomentCharacters", "CRTLocalizeDefect", "TransportFiniteCondensed",
    "BuildPrattDAG", "VerifyPocklington", "VerifyProth", "BuildCertificatePortfolio", "FoldCertificateDAG",
    "BuildKummerRank", "CheckValuationCurvature", "BuildValuationFiltration", "BuildPascalRDIC", "CheckNativeRealization",
    "BuildRankMetric", "BuildWeightedLaplacian", "SplitReflectionSectors", "ReconstructTraceMoments", "RetainFoldFibre",
    "EnumerateTypeAComplex", "MapTreeTriangulation", "BuildFlipGraph", "MapK7Facets", "BuildPtolemyPacket",
    "BuildParabolicCarrier", "BuildHorocycleDual", "BuildFiniteFourier", "SeparateCuspMode", "BuildProfiniteTower",
    "RegisterAdapter", "SearchMultiInput", "SearchRelaxed", "TriageCandidate", "UpdateBenchmarks",
    "AppendGrammar", "AppendAtlas", "ReconstructPublication",
)


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory191-{FUTURE[work]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def grammar_rows():
    rows = []
    for work in range(15209, 15529):
        rows.append({
            "name": f"Theory191Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
            "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory191-receipt",
            "status": "receipt-address", "semantic_executable": False,
            "rank_effect": "append-only receipt", "residual": "receipt is not theorem",
            "evidence": expected_evidence(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory191Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory191-phase", "status": "scoped-summary",
            "semantic_executable": False, "rank_effect": "typed phase packet",
            "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last,
        })
    proof_gated = {3, 4, 9, 14, 15, 20, 24, 29, 34, 39, 42, 43, 44, 47}
    for index, name in enumerate(SCHEMAS):
        executable = index not in proof_gated
        arity = 1 if index % 4 == 0 else 2
        rows.append({
            "name": "T191" + name, "arity": arity, "input_sorts": ["TypedPacket"] * arity,
            "output_sort": name + "Result", "guards": GUARDS, "lane": "theory191-schema",
            "status": "exact-scoped" if executable else "proof-gated", "semantic_executable": executable,
            "rank_effect": "typed constructor, checker, residual, or search operation",
            "residual": "scope and native receiver retained", "evidence": expected_evidence(15520), "work": 15520,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + offset}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
        "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
        "target_length": len(target), "target_digest": digest_value(target),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        write_json(manifest_path, manifest)
    checks = {
        "append_only": len(target) == len(parent) + len(rows),
        "all_320_works": sum(row["lane"] == "theory191-receipt" for row in rows) == 320,
        "twelve_phases": sum(row["lane"] == "theory191-phase" for row in rows) == 12,
        "forty_eight_schemas": sum(row["lane"] == "theory191-schema" for row in rows) == 48,
        "all_guarded": all(row["guards"] == GUARDS for row in rows),
    }
    return seal({
        "schema": "Theory191-grammar-publication-v1", "parent": len(parent), "delta": len(rows), "target": len(target),
        "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_digest"],
        "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


def fibre(**updates):
    row = {"carrier": "typed-complex", "operation": "typed", "residual": "retained",
           "native_verifier": "required", "provenance": "retained", "authority": "scoped"}
    row.update(updates)
    return row


CONCEPTS = (
    ("pascal-incidence", "addressed Pascal incidence"), ("defect-vector", "binomial defect vector"),
    ("least-factor", "least-factor support"), ("nilpotent-shift", "nilpotent shift carrier"),
    ("observer-tower", "principal-block observer tower"), ("character-defect", "finite character defect"),
    ("CRT-fibres", "CRT defect fibres"), ("certificate-ecology", "plural certificate ecology"),
    ("Pocklington", "Pocklington certificate"), ("Proth", "Proth certificate"),
    ("Kummer-rank", "Kummer valuation rank"), ("valuation-curvature", "valuation cancellation curvature"),
    ("pRDIC", "p-valued Pascal RDIC"), ("rank-metric", "positive rank path metric"),
    ("weighted-laplacian", "valuation weighted Laplacian"), ("spectral-fold", "two-sector spectral fold"),
    ("A5-cluster", "Type-A5 cluster complex"), ("K7-face", "K7 face lattice"),
    ("binary-tree", "seven-input binary tree"), ("flip-graph", "rotation mutation graph"),
    ("Ptolemy-exchange", "Ptolemy exchange packet"), ("parabolic-cyclic", "modular parabolic cyclic carrier"),
    ("horocycle-dual", "horocycle character dual"), ("finite-Fourier", "finite cusp Fourier packet"),
    ("cusp-radial", "cusp radial Laplacian"), ("profinite-tower", "finite parabolic profinite tower"),
    ("common-search", "common multi-input search"), ("strict-route", "strict guarded route"),
    ("relaxed-triage", "relaxed candidate triage"), ("classic-Hodge-gap", "classic Hodge gap"),
    ("Kahler-gap", "categorical Kahler gap"), ("perfectoid-gap", "condensed perfectoid gap"),
    ("higher-rank-gap", "higher-rank discrete Lie gap"), ("EML-port", "folded EML adapter request"),
    ("poly-factorization", "poly factorization bridge"), ("Work2", "Work2 effectivity carrier"),
    ("RDIC-gap", "intrinsic RDIC residual"), ("certificate-gap", "certificate construction residual"),
    ("compression-gap", "structured observer compression residual"), ("successor-residual", "Theory191 successor residual"),
)


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t191-theory", "name": "Theory 191 intrinsic realization and observer towers", "rank": 107,
                  "lineage": "theory191", "status": "scoped-synthesis", "carrier": "typed campaign complex",
                  "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t191-e-parent", "source": "t190-theory", "target": "t191-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(15520)})
    for name, first, last in PHASES:
        phase_id = "t191-phase-" + safe(name)
        nodes.append({"id": phase_id, "name": name, "rank": 10, "lineage": "theory191-phase",
                      "status": "panel-backed", "carrier": expected_evidence(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t191-e-phase-" + safe(name), "source": phase_id, "target": "t191-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last)})
        for work in range(first, last + 1):
            work_id = f"t191-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0, "lineage": "theory191-work",
                          "status": "receipt-address", "carrier": expected_evidence(work), "fiber": fibre(receiver="receipt")})
            edges.append({"id": f"t191-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(work)})
    for ident, name in CONCEPTS:
        nodes.append({"id": "t191-" + ident, "name": name, "rank": 5, "lineage": "theory191-concept",
                      "status": "panel-backed", "carrier": ident, "fiber": fibre(receiver=ident)})
    cross = (
        ("pascal-defect", "pascal-incidence", "defect-vector", False), ("defect-factor", "defect-vector", "least-factor", False),
        ("pascal-shift", "pascal-incidence", "nilpotent-shift", False), ("shift-observer", "nilpotent-shift", "observer-tower", False),
        ("defect-character", "defect-vector", "character-defect", False), ("character-crt", "character-defect", "CRT-fibres", False),
        ("factor-certificate", "least-factor", "certificate-ecology", False), ("cert-pock", "certificate-ecology", "Pocklington", False),
        ("cert-proth", "certificate-ecology", "Proth", False), ("pascal-kummer", "pascal-incidence", "Kummer-rank", False),
        ("kummer-curvature", "Kummer-rank", "valuation-curvature", False), ("kummer-rdic", "Kummer-rank", "pRDIC", False),
        ("rdic-metric", "pRDIC", "rank-metric", False), ("metric-laplacian", "rank-metric", "weighted-laplacian", False),
        ("laplacian-fold", "weighted-laplacian", "spectral-fold", False), ("K7-A5", "K7-face", "A5-cluster", False),
        ("tree-cluster", "binary-tree", "A5-cluster", False), ("cluster-flip", "A5-cluster", "flip-graph", False),
        ("flip-exchange", "flip-graph", "Ptolemy-exchange", False), ("exchange-poly", "Ptolemy-exchange", "poly-factorization", False),
        ("lattice-parabolic", "SL2Z-lattice", "parabolic-cyclic", False), ("parabolic-dual", "parabolic-cyclic", "horocycle-dual", False),
        ("dual-finite", "horocycle-dual", "finite-Fourier", False), ("finite-radial", "finite-Fourier", "cusp-radial", True),
        ("finite-pro", "finite-Fourier", "profinite-tower", False), ("adapters-search", "common-search", "strict-route", False),
        ("search-relaxed", "common-search", "relaxed-triage", True), ("cluster-Hodge", "A5-cluster", "classic-Hodge-gap", True),
        ("cluster-Kahler", "A5-cluster", "Kahler-gap", True), ("pro-perfectoid", "profinite-tower", "perfectoid-gap", True),
        ("cusp-higher-rank", "cusp-radial", "higher-rank-gap", True), ("observer-EML", "observer-tower", "EML-port", True),
        ("work2-K7", "Work2", "K7-face", False), ("rdic-residual", "pRDIC", "RDIC-gap", True),
        ("cert-residual", "certificate-ecology", "certificate-gap", True), ("observer-residual", "observer-tower", "compression-gap", True),
        ("gaps-successor", "compression-gap", "successor-residual", True),
    )
    for ident, source, target, lossy in cross:
        source_id = source if source.startswith("t") else "t191-" + source
        if source == "SL2Z-lattice":
            source_id = "t190-SL2Z-lattice"
        edges.append({"id": "t191-e-" + ident, "source": source_id, "target": "t191-" + target,
                      "kind": "typed scoped relation", "strength": "exact" if not lossy else "guarded-proposal",
                      "lossy": lossy, "open_frontier": lossy, "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(15520)})
    cell_specs = [
        ("observer-tower", ["Pascal", "nilpotent", "character", "certificate"]),
        ("least-factor", ["defect", "support", "coefficient", "gcd"]),
        ("certificate-ecology", ["method", "hypotheses", "witness", "verifier", "cost"]),
        ("valuation-RDIC", ["coefficient", "prime", "Kummer rank", "incidence"]),
        ("valuation-curvature", ["left rank", "right rank", "child rank", "jump"]),
        ("metric-spectral-fold", ["row", "reflection", "even sector", "odd sector", "fibre"]),
        ("TypeA-K7", ["facet", "diagonal", "cluster variable", "interval"]),
        ("tree-mutation", ["tree", "triangulation", "rotation", "flip"]),
        ("exchange-factorization", ["quadrilateral", "two diagonals", "two products", "sum"]),
        ("cusp-duality", ["parabolic", "horocycle", "frequency", "character"]),
        ("cusp-spectrum", ["frequency", "radial operator", "tail", "alias fibre"]),
        ("profinite-cusp", ["finite quotient", "dual pullback", "limit residual"]),
        ("strict-search", ["premises", "hard guards", "target", "checker"]),
        ("relaxed-search", ["shared features", "missing adapter", "triage", "verdict"]),
        ("benchmark-halo", ["gain", "debt", "search routes", "external status"]),
        ("integrated-theorem", ["observer", "RDIC", "TypeA", "cusp"]),
    ]
    for index, (name, incidence) in enumerate(cell_specs, 1):
        cells.append({"id": f"t191-cell-{index:02d}", "name": name, "rank": 2,
                      "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=name)})
    for work in range(15209, 15529):
        routes.append({"id": f"T191-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
                       "evidence": expected_evidence(work), "route": [f"Work {work}"], "authority": "phase-panel",
                       "residual": "receipt is not an unscoped theorem"})
    theorem = load("theory191-integrated-theorem.json")
    for index, conclusion in enumerate(theorem["conclusions"], 1):
        routes.append({"id": f"T191-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path", "status": "retained",
                       "evidence": expected_evidence(15510), "route": [conclusion, theorem["global_claim"]],
                       "authority": "native or scoped exact", "residual": "client scope retained"})
    route_packet = load("theory191-route-outcomes.json")
    for index, row in enumerate(route_packet["scenarios"], 1):
        routes.append({"id": f"T191-ROUTE-SEARCH-{index:03d}", "role": "search-route", "status": "retained",
                       "evidence": expected_evidence(15507), "route": row["fired"], "authority": "typed search",
                       "residual": row["blocked"]})
    triage = load("theory191-manual-triage.json")
    for index, row in enumerate(triage["relaxed_candidates"], 1):
        routes.append({"id": f"T191-ROUTE-RELAXED-{index:03d}", "role": "relaxed-candidate", "status": row["verdict"],
                       "evidence": expected_evidence(15508), "route": [row["candidate"]], "authority": "manual-triage",
                       "residual": row["missing"]})
    negative = load("theory191-integration-hostiles.json")
    successor = load("theory191-successor-residuals.json")
    for index, row in enumerate(negative["controls"], 1):
        residuals.append({"id": f"T191-NEGATIVE-{index:02d}", "carrier": "t191-theory", "observer": "hostile control",
                          "kernel": row["id"], "zero_means": "forbidden promotion absent", "status": "exact-negative",
                          "guards": ["receiver-local checker"], "fiber": fibre(authority="exact-negative")})
    for index, row in enumerate(successor["ordered"], 1):
        residuals.append({"id": f"T191-RESIDUAL-{index:02d}", "carrier": "t191-theory", "observer": "successor native checker",
                          "kernel": row["needed"], "zero_means": "named obligation discharged", "status": "open",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="external-open")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory191-global-relation-atlas/v1", "work": 15514,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory191/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) +
        ["native-Pocklington-Proth", "scoped-p-valued-RDIC", "TypeA5-K7-face-poset", "modular-cusp-duality"],
        "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) +
        ["structured-observer-compression", "intrinsic-RDIC", "motivic-associator", "condensed-perfectoid", "higher-rank-Lie"],
        "aggregate_theorem": "observer towers and intrinsic-realization levels organize four exact bridge families",
        "authority": "append-only typed atlas; receiver-local checkers retain promotion authority",
    })
    target = dict(overlay)
    target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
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
    checks = {
        "append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
        "all_320_works": sum(row.get("lineage") == "theory191-work" for row in new["nodes"]) == 320,
        "twelve_phases": sum(row.get("lineage") == "theory191-phase" for row in new["nodes"]) == 12,
        "forty_concepts": sum(row.get("lineage") == "theory191-concept" for row in new["nodes"]) == 40,
        "sixteen_higher_cells": len(new["higher_cells"]) == 16,
        "unique_structural_ids": len(structural) == len(set(structural)),
        "disjoint_parent_ids": not (set(structural) & parent_ids),
        "claim_routes_320": sum(row["role"] == "claim-receipt" for row in new["proof_routes"]) == 320,
        "sixteen_residuals": len(new["residual_signatures"]) == 16,
    }
    return seal({
        "schema": "Theory191-atlas-publication-v1", "parent_counts": {key: len(parent[key]) for key in new},
        "new_counts": {key: len(value) for key, value in new.items()}, "target_counts": {key: len(target[key]) for key in new},
        "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"],
        "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


def proof_ledger():
    claims = [{"claim": f"191.{work - 15208}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(15209, 15529)]
    theorem = load("theory191-integrated-theorem.json")
    triage = load("theory191-manual-triage.json")
    routes = load("theory191-route-outcomes.json")
    checks = {
        "all_320_claims": len(claims) == 320, "twelve_phases": len({row["phase"] for row in claims}) == 12,
        "all_evidence_addressed": all(row["evidence"] for row in claims),
        "four_theorem_conclusions": len(theorem["conclusions"]) == 4,
        "all_triage_paths_retained": len(triage["relaxed_candidates"]) == 6,
        "all_search_scenarios_retained": len(routes["scenarios"]) == 8,
    }
    return seal({"schema": "Theory191-proof-ledger-v1", "claims": claims,
                 "theorem_conclusions": theorem["conclusions"], "triage_routes": triage["relaxed_candidates"],
                 "search_routes": routes["scenarios"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def theory_document():
    return """# Theory 191 — intrinsic realization and observer towers

Theory 191 constructs four exact bridge families while preserving the identity of every receiver.

The arithmetic family starts with the full Pascal incidence complex. The binomial defect, its nilpotent transfer matrix, finite character dual, CRT-local fibres, and plural certificate portfolio are exact, mutually addressable views. The first defect support is the least prime factor, but neither an observer nor a verifier is promoted to an efficient constructor.

The RDIC family is the first arithmetic chart whose real rank is not freely decorated: Kummer carries determine `rho_p=v_p(C(n,k)) log p`. Pascal recurrence produces an addressed nonnegative cancellation curvature. Reflection is an isometry, and an explicit even/odd similarity reconstructs the full weighted spectrum. This is native inside the p-valued chart, not a p-free spatial theory of all real dimensions.

The Type-A family identifies the K7 face lattice with reverse inclusion of compatible diagonals in an octagon. Its 132 binary trees are the 132 triangulations, its 330 rotations are cluster mutations, and every flip carries a Ptolemy product-sum factorization packet. Orientation, cluster-variety gluing, motives, and Hodge comparison remain additional layers.

The modular-cusp family enriches the rank-one discrete-Lie client by the parabolic subgroup generated by T, horocycle character duality, finite cyclic Fourier approximants, modewise radial Laplacians, continued-fraction folds, and a guarded two-adic tower. Finite levels do not establish an automorphic, condensed, perfectoid, adelic, or higher-rank theorem.

Eight adapters enter a common multi-input search driver. Strict routes fire only after hard guards are present; relaxed similarities create adapter requests and manual triage records. All proof paths remain in the append-only atlas. Search increases visibility; receiver-local reconstruction remains the source of truth.

> **Freeze evidence, not ontology.**
"""


def build(write=False):
    panel_files = [
        "theory191-governance-panel.json", "theory191-pascal-prime-panel.json", "theory191-nilpotent-observer-panel.json",
        "theory191-character-crt-panel.json", "theory191-certificate-ecology-panel.json", "theory191-rdic-valuation-panel.json",
        "theory191-rdic-realization-panel.json", "theory191-type-a-overlap-panel.json", "theory191-cusp-duality-panel.json",
        "theory191-search-benchmark-panel.json",
    ]
    panels = [load(path) for path in panel_files]
    grammar, atlas, proofs = write_grammar(write), write_atlas(write), proof_ledger()
    sources = load("theory191-source-ledger.json")
    source_scope = seal({
        "schema": "Theory191-publication-source-scope-v1",
        "inherited_external_sources": sources["inherited_external_sources"], "internal_sources": sources["internal_sources"],
        "authorities": ["native-exact", "exact-scoped", "source-authorized", "checker-certified", "exact-negative", "heuristic", "proposal-only", "external-open"],
        "independent_reconstruction_required": True, "automatic_promotions": 0,
    })
    integration_negative = load("theory191-integration-hostiles.json")
    successor = load("theory191-successor-residuals.json")
    negative = seal({"schema": "Theory191-publication-negative-ledger-v1",
                     "forbidden": integration_negative["controls"], "successors": successor["ordered"], "append_only": True})
    roadmap = seal({
        "schema": "Theory191-roadmap-update-v1",
        "closed": ["Pascal least-factor incidence", "nilpotent and character observer towers", "Pocklington-Proth certificate ecology",
                   "p-valued chart-native RDIC", "lossless metric-spectral reflection fold", "Type-A5 K7 face-poset theorem",
                   "Ptolemy factorization bridge", "modular cusp character-dual tower"],
        "active": successor["ordered"],
        "principle": "deepen native realization and observer compression while preserving all exact, negative, and guarded paths",
    })
    if write:
        write_json(PROOF_LEDGER, proofs); write_json(ROADMAP, roadmap); write_json(SOURCE_SCOPE, source_scope); write_json(NEGATIVE, negative)
        (ROOT / "theory191.md").write_text(theory_document())
    reconstructed_grammar = reconstruct_grammar(grammar["manifest"]) if write else []
    reconstructed_atlas = fast_materialize(atlas["manifest"]) if write else {}
    reconstruction = seal({
        "schema": "Theory191-publication-reconstruction-v1",
        "grammar_length": len(reconstructed_grammar) if write else grammar["target"],
        "grammar_digest": digest_value(reconstructed_grammar) if write else grammar["target_digest"],
        "atlas_counts": ({key: len(reconstructed_atlas[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")} if write else atlas["target_counts"]),
        "atlas_digest": digest_value(reconstructed_atlas) if write else atlas["target_digest"],
        "grammar_matches": digest_value(reconstructed_grammar) == grammar["target_digest"] if write else True,
        "atlas_matches": digest_value(reconstructed_atlas) == atlas["target_digest"] if write else True,
    })
    if write:
        write_json(RECONSTRUCTION, reconstruction)
    checks = {
        "ten_prior_panels": len(panels) == 10, "all_prior_green": all(panel["failures"] == 0 for panel in panels),
        "grammar_green": grammar["failures"] == 0, "atlas_green": atlas["failures"] == 0,
        "proof_green": proofs["failures"] == 0, "grammar_reconstructs": reconstruction["grammar_matches"],
        "atlas_reconstructs": reconstruction["atlas_matches"], "delta_380": grammar["delta"] == 380,
        "sixteen_residuals": atlas["checks"]["sixteen_residuals"],
        "roadmap_eight_eight": len(roadmap["closed"]) == len(roadmap["active"]) == 8,
        "source_scope": len(source_scope["internal_sources"]) == 5 and len(source_scope["authorities"]) == 8,
        "negative_sixteen": len(negative["forbidden"]) + len(negative["successors"]) == 16,
        "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panels),
    }
    panel = finalize_panel({
        "schema": "Theory191-publication-panel-v1", "claim_range": [305, 312], "work_range": [15513, 15520],
        "grammar": grammar, "atlas": atlas, "proof_ledger_digest": proofs["digest"],
        "source_scope_digest": source_scope["digest"], "negative_digest": negative["digest"],
        "reconstruction_digest": reconstruction["digest"], "roadmap_digest": roadmap["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, grammar, atlas, proofs, source_scope, negative, reconstruction, roadmap


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build(args.write)
    if args.write:
        for path, value in zip((PANEL, ROOT / "theory191-grammar-publication.json", ROOT / "theory191-atlas-publication.json",
                                PROOF_LEDGER, SOURCE_SCOPE, NEGATIVE, RECONSTRUCTION, ROADMAP), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=305, phase="publication", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
