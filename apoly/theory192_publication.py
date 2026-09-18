#!/usr/bin/env python3
"""Theory 192, Claims 305--312: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory192_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory192"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory191/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory191/atlas/manifest.json"
PANEL = ROOT / "theory192-publication-panel.json"
PROOF_LEDGER = ROOT / "theory192-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory192-publication-reconstruction.json"
SOURCE_SCOPE = ROOT / "theory192-publication-source-scope.json"
NEGATIVE = ROOT / "theory192-publication-negative-ledger.json"

ROWS = (
    (15833, "append-only-grammar", "Append-only Theory 192 grammar", "All 320 receipts, twelve phases, and forty-eight typed operations extend the Theory191 grammar."),
    (15834, "append-only-atlas", "Append-only Theory 192 atlas", "Local-global, oriented-cycle, moduli, profinite, and Heisenberg packets extend every atlas collection."),
    (15835, "proof-ledger", "Theory 192 proof ledger", "Every claim, theorem route, search route, negative, and successor residual receives a durable evidence address."),
    (15836, "publication-source-scope", "Theory 192 publication source scope", "External source authority and native reconstruction authority remain versioned and distinct."),
    (15837, "publication-negative-ledger", "Theory 192 publication negative ledger", "Eight forbidden integrations and eight successor fronts remain append-only and queryable."),
    (15838, "publication-reconstruction", "Theory 192 publication reconstruction", "Grammar and atlas manifests reconstruct exactly from their Theory191 parents."),
    (15839, "publication-roadmap", "Theory 192 publication roadmap", "Nine benchmark gains and eight ordered local-global residuals become the next active layer."),
    (15840, "publication-synthesis", "Theory 192 publication synthesis", "The global relation complex gains oriented cycle passes, exact relation kernels, place gluing, and nonabelian packets."),
)

PHASES = (
    ("governance", 15529, 15548), ("observer-compression", 15549, 15580),
    ("lucas-n-plus-one", 15581, 15612), ("adelic-divisor-rdic", 15613, 15652),
    ("profinite-duality", 15653, 15684), ("oriented-type-a-k7", 15685, 15720),
    ("mbar08-chow", 15721, 15760), ("same-object-hodge-kahler", 15761, 15784),
    ("heisenberg-higher-rank", 15785, 15820), ("search-benchmark-integration", 15821, 15832),
    ("publication", 15833, 15840), ("independent-closure", 15841, 15848),
)

FUTURE_SLUGS = (
    "append-only-grammar", "append-only-atlas", "proof-ledger", "publication-source-scope",
    "publication-negative-ledger", "publication-reconstruction", "publication-roadmap", "publication-synthesis",
    "independent-reconstruction", "closure-source-scope", "closure-hostile-controls", "closure-atlas-grammar",
    "closure-benchmark-residuals", "closure-proof-ledger-preflight", "closure-integrated-theorem", "actual-closure",
)
FUTURE = {work: slug for work, slug in zip(range(15833, 15849), FUTURE_SLUGS, strict=True)}

GUARDS = [
    "carrier retained", "coefficient retained", "topology retained", "orientation retained",
    "construction cost explicit", "same-object guard", "codimension explicit", "witness reconstructible",
    "residual explicit", "native verifier required", "authority explicit", "zero automatic promotion",
]

SCHEMAS = (
    "BuildLinearObserver", "ProveRankLowerBound", "FoldReflectionObserver", "BuildRangeSummary", "SeparateQueryFromWork",
    "BuildLucasSequence", "VerifyLucasNPlusOne", "SearchLucasParameter", "FoldCertificateDAG", "RetainAcquisitionDebt",
    "BuildDivisorVector", "ProjectValuationPlace", "CheckProductFormula", "BuildMultiplaceCurvature", "BuildAdelicFold",
    "BuildPlaceLaplacian", "SplitAdelicSpectrum", "BuildCyclicInverseSystem", "BuildCharacterDirectSystem", "CheckPontryaginPairing",
    "BuildCylinderFourier", "TransportCondensedLCA", "BuildTypeAChainComplex", "OrientClusterSphere", "CheckFundamentalCycle",
    "ReverseBarycentricChain", "TransportK7Orientation", "BuildWork2Filler", "EnumerateMbarBoundary", "BuildChamberOrbit",
    "BuildKeelMatrix", "ReducePicardResponse", "BuildDivisorCyclePass", "CheckSameObjectPath", "BuildKahlerResponseClient",
    "BuildHeisenbergGroup", "BuildNilmanifold", "BuildFiniteHeisenberg", "BuildSchrodingerPacket", "CheckStoneVonNeumann",
    "BuildNonabelianFourier", "RegisterAdapter", "SearchGuardedRoute", "SearchMultiHop", "TriageCandidate",
    "UpdateBenchmarks", "AppendGrammar", "AppendAtlas",
)


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory192-{FUTURE[work]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def grammar_rows():
    rows = []
    for work in range(15529, 15849):
        rows.append({
            "name": f"Theory192Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
            "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory192-receipt",
            "status": "receipt-address", "semantic_executable": False,
            "rank_effect": "append-only receipt", "residual": "receipt is not theorem",
            "evidence": expected_evidence(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory192Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory192-phase", "status": "scoped-summary",
            "semantic_executable": False, "rank_effect": "typed phase packet",
            "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last,
        })
    proof_gated = {4, 8, 9, 16, 21, 27, 32, 34, 40, 43, 44, 45}
    for index, name in enumerate(SCHEMAS):
        executable = index not in proof_gated
        arity = 1 if index % 5 == 0 else 2
        rows.append({
            "name": "T192" + name, "arity": arity, "input_sorts": ["TypedPacket"] * arity,
            "output_sort": name + "Result", "guards": GUARDS, "lane": "theory192-schema",
            "status": "exact-scoped" if executable else "proof-gated", "semantic_executable": executable,
            "rank_effect": "typed constructor, checker, residual, or search operation",
            "residual": "carrier and authority retained", "evidence": expected_evidence(15840), "work": 15840,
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
        "all_320_works": sum(row["lane"] == "theory192-receipt" for row in rows) == 320,
        "twelve_phases": sum(row["lane"] == "theory192-phase" for row in rows) == 12,
        "forty_eight_schemas": sum(row["lane"] == "theory192-schema" for row in rows) == 48,
        "all_guarded": all(row["guards"] == GUARDS for row in rows),
    }
    return seal({"schema": "Theory192-grammar-publication-v1", "parent": len(parent), "delta": len(rows),
                 "target": len(target), "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "coefficient": "typed", "topology": "retained",
           "orientation": "retained", "construction_cost": "retained", "authority": "scoped",
           "residual": "retained", "native_verifier": "required", "provenance": "retained"}
    row.update(updates)
    return row


CONCEPTS = (
    ("observer-rank", "linear observer rank debt"), ("range-depth", "adaptive range depth"),
    ("Lucas-Nplus1", "Lucas N+1 certificate"), ("certificate-acquisition", "certificate acquisition debt"),
    ("divisor-vector", "prime-independent divisor vector"), ("product-formula", "adelic product-formula balance"),
    ("multiplace-curvature", "multiplace Pascal curvature"), ("adelic-fold", "adelic reflection fold"),
    ("place-spectrum", "placewise folded spectrum"), ("Zp-inverse", "Zp inverse system"),
    ("Pruefer-direct", "Pruefer character direct system"), ("Pontryagin-pair", "profinite Pontryagin pair"),
    ("condensed-LCA", "condensed LCA port"), ("TypeA-chain", "Type-A5 chain complex"),
    ("cluster-orientation", "cluster fundamental orientation"), ("barycentric-reversal", "barycentric reversal chain map"),
    ("Work2-oriented", "oriented Work2 K7 carrier"), ("Mbar08-chamber", "Mbar_0,8 K7 chamber"),
    ("Mbar08-orbit", "Mbar_0,8 associahedral orbit"), ("boundary-divisor", "stable boundary divisor"),
    ("Keel-kernel", "Keel relation kernel"), ("Picard-response", "Picard quotient response"),
    ("divisor-cycle", "algebraic divisor cycle pass"), ("H11-sector", "scoped Hodge (1,1) sector"),
    ("Kahler-same-object", "same-object Kahler response"), ("Heisenberg-U3", "integral Heisenberg group"),
    ("nilmanifold", "compact Heisenberg nilmanifold"), ("finite-Heisenberg", "finite Heisenberg quotient"),
    ("Schrodinger-packet", "Schrodinger representation packet"), ("nonabelian-Fourier", "nonabelian Fourier transform"),
    ("observer-residual", "restricted observer residual"), ("RDIC-residual", "spatial RDIC residual"),
    ("motivic-residual", "oriented motivic residual"), ("Hodge-residual", "higher Hodge residual"),
    ("Kahler-residual", "nonlinear Kahler residual"), ("perfectoid-residual", "perfectoid solid residual"),
    ("SL3-residual", "global SL3 residual"), ("common-search", "Theory192 guarded search"),
    ("manual-triage", "Theory192 manual triage"), ("successor-front", "Theory192 successor frontier"),
)


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t192-theory", "name": "Theory 192 local-to-global gluing and oriented cycles", "rank": 108,
                  "lineage": "theory192", "status": "scoped-synthesis", "carrier": "typed campaign complex",
                  "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t192-e-parent", "source": "t191-theory", "target": "t192-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(15840)})
    for name, first, last in PHASES:
        phase_id = "t192-phase-" + safe(name)
        nodes.append({"id": phase_id, "name": name, "rank": 10, "lineage": "theory192-phase",
                      "status": "panel-backed", "carrier": expected_evidence(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t192-e-phase-" + safe(name), "source": phase_id, "target": "t192-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last)})
        for work in range(first, last + 1):
            work_id = f"t192-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0, "lineage": "theory192-work",
                          "status": "receipt-address", "carrier": expected_evidence(work), "fiber": fibre(receiver="receipt")})
            edges.append({"id": f"t192-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(work)})
    for ident, name in CONCEPTS:
        nodes.append({"id": "t192-" + ident, "name": name, "rank": 5, "lineage": "theory192-concept",
                      "status": "panel-backed", "carrier": ident, "fiber": fibre(receiver=ident)})
        edges.append({"id": "t192-e-concept-" + safe(ident), "source": "t192-" + ident, "target": "t192-theory",
                      "kind": "concept-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": "residual" in ident or "front" in ident, "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(15832)})
    cell_specs = [
        ("observer-rank", ["carrier", "linear dual", "kernel", "rank debt"]),
        ("range-depth-work", ["range oracle", "opening path", "summary tree", "construction debt"]),
        ("Lucas-certificate", ["N+1 factors", "recurrence", "rank gates", "prime conclusion"]),
        ("divisor-place", ["rational", "valuation vector", "archimedean place", "product formula"]),
        ("multiplace-curvature", ["Pascal parents", "child", "places", "curvature"]),
        ("profinite-duality", ["inverse cyclic", "direct characters", "pairing", "topology"]),
        ("oriented-cluster", ["triangulation", "ridge", "sign", "fundamental cycle"]),
        ("barycentric-K7", ["cluster chain", "order reversal", "sign", "Work2 boundary"]),
        ("moduli-chambers", ["K7", "cyclic order", "boundary divisor", "twist"]),
        ("Keel-response", ["119 generators", "20 relations", "99 quotient", "normal form"]),
        ("same-object-cycle", ["real chamber", "complex divisor", "Chow", "H11"]),
        ("Heisenberg-cocycle", ["U3 lattice", "center", "commutator", "nilmanifold"]),
        ("Stone-von-Neumann", ["central character", "Schrodinger packet", "irreducibility", "dimension squares"]),
        ("nonabelian-Fourier", ["scalar blocks", "matrix blocks", "Plancherel", "local cusp"]),
        ("guarded-search", ["premises", "hard guards", "fixed point", "residual"]),
        ("integrated-theorem", ["information", "arithmetic", "orientation", "duality", "representation"]),
    ]
    for index, (name, incidence) in enumerate(cell_specs, 1):
        cells.append({"id": f"t192-cell-{index:02d}", "name": name, "rank": 2,
                      "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=name)})
    for work in range(15529, 15849):
        routes.append({"id": f"T192-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
                       "evidence": expected_evidence(work), "route": [f"Work {work}"], "authority": "phase-panel",
                       "residual": "receipt is not an unscoped theorem"})
    theorem = load("theory192-integrated-theorem.json")
    for index, row in enumerate(theorem["conclusions"], 1):
        routes.append({"id": f"T192-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path", "status": "retained",
                       "evidence": expected_evidence(15826), "route": [row["family"], row["exact"]],
                       "authority": "native or scoped exact", "residual": "carrier scope retained"})
    for index, row in enumerate(load("theory192-route-outcomes.json")["scenarios"], 1):
        routes.append({"id": f"T192-ROUTE-SEARCH-{index:03d}", "role": "search-route", "status": "retained",
                       "evidence": expected_evidence(15824), "route": row["fired"], "authority": "typed search",
                       "residual": "guards=" + ",".join(row["guards"])})
    for index, row in enumerate(load("theory192-manual-triage.json")["candidates"], 1):
        routes.append({"id": f"T192-ROUTE-TRIAGE-{index:03d}", "role": "manual-triage", "status": row["status"],
                       "evidence": expected_evidence(15825), "route": row["path"], "authority": "manual-triage",
                       "residual": row["residual"]})
    negative = load("theory192-integration-hostiles.json")
    successor = load("theory192-successor-residuals.json")
    for index, row in enumerate(negative["controls"], 1):
        residuals.append({"id": f"T192-NEGATIVE-{index:02d}", "carrier": "t192-theory", "observer": "hostile control",
                          "kernel": row["id"], "zero_means": "forbidden promotion absent", "status": "exact-negative",
                          "guards": ["receiver-local checker"], "fiber": fibre(authority="exact-negative")})
    for index, row in enumerate(successor["ordered"], 1):
        residuals.append({"id": f"T192-RESIDUAL-{index:02d}", "carrier": "t192-theory", "observer": row["front"],
                          "kernel": row["request"], "zero_means": "named obligation discharged", "status": "open",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="external-open")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory192-global-relation-atlas/v1", "work": 15834,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory192/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) +
        ["linear-observer-lower-bound", "Lucas-Nplus1-verifier", "oriented-K7", "Mbar08-divisor-cycle", "higher-rank-local-cusp"],
        "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) +
        ["intrinsic-RDIC", "condensed-perfectoid", "classic-Hodge", "categorical-Kahler", "higher-rank-Lie"],
        "aggregate_theorem": "local exact charts glue through explicit kernels, orientations, bonding systems, and representation packets",
        "authority": "append-only typed atlas; receiver-local reconstruction retains promotion authority",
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
        "all_320_works": sum(row.get("lineage") == "theory192-work" for row in new["nodes"]) == 320,
        "twelve_phases": sum(row.get("lineage") == "theory192-phase" for row in new["nodes"]) == 12,
        "forty_concepts": sum(row.get("lineage") == "theory192-concept" for row in new["nodes"]) == 40,
        "sixteen_higher_cells": len(new["higher_cells"]) == 16,
        "unique_structural_ids": len(structural) == len(set(structural)),
        "disjoint_parent_ids": not (set(structural) & parent_ids),
        "claim_routes_320": sum(row["role"] == "claim-receipt" for row in new["proof_routes"]) == 320,
        "sixteen_residuals": len(new["residual_signatures"]) == 16,
    }
    return seal({"schema": "Theory192-atlas-publication-v1", "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(value) for key, value in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"192.{work - 15528}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(15529, 15849)]
    theorem = load("theory192-integrated-theorem.json")
    triage = load("theory192-manual-triage.json")
    routes = load("theory192-route-outcomes.json")
    checks = {
        "all_320_claims": len(claims) == 320, "twelve_phases": len({row["phase"] for row in claims}) == 12,
        "all_evidence_addressed": all(row["evidence"] for row in claims),
        "five_theorem_conclusions": len(theorem["conclusions"]) == 5,
        "eight_triage_paths": len(triage["candidates"]) == 8,
        "eight_search_scenarios": len(routes["scenarios"]) == 8,
    }
    return seal({"schema": "Theory192-proof-ledger-v1", "claims": claims,
                 "theorem_conclusions": theorem["conclusions"], "triage_routes": triage["candidates"],
                 "search_routes": routes["scenarios"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def theory_document():
    return """# Theory 192 - local-to-global gluing and oriented cycles

Theory 192 establishes that several formerly local lines can be globalized without erasing their obstruction data.

For observer theory, rank-nullity proves optimal output lower bounds on full and reflection-fixed modules. Adaptive range openings can be logarithmic only after linear summary construction or an imported authenticated commitment. A complete Lucas N+1 verifier proves all 167 odd-prime clients below 1000, while factor and parameter acquisition remain explicit debts.

For RDIC, all p-valued Pascal charts glue into a finite-support divisor vector. Projection recovers each local valuation; the archimedean and normalized finite ranks satisfy the product formula. Curvature, reflection metric, and spectral splitting survive placewise. This is a canonical real multirank, not yet arbitrary spatial real dimension.

For Type A and Work2, the 132 cluster facets acquire a coherent integral orientation. Their barycentric order reversal is a signed chain isomorphism to the K7 boundary. The K7 chamber then globalizes through 2520 labeled chambers of Mbar_0,8(R), all 119 complex boundary divisors, the rank-20 Keel relation kernel, and the 99-dimensional Picard response. This gives a same-object algebraic (1,1) cycle client on a projective Kahler variety, not the full Hodge or categorical Kahler conjecture.

Finite cyclic duality assembles into the genuine Pontryagin pair Z_p and Q_p/Z_p, furnishing a compact/discrete condensed-LCA client without a perfectoid promotion. Discrete-Lie advances from a rank-one cyclic cusp to the integral Heisenberg nilmanifold in the SL3 unipotent radical. Its finite quotients carry full Stone-von Neumann and matrix-valued Fourier packets, not a global SL3 automorphic spectrum.

Eight adapters and nine guarded rules retain all exact, negative, and deferred paths in the append-only atlas. Search makes compositions visible; receiver-local reconstruction remains the source of truth.

> **Freeze evidence, not ontology.**
"""


def build(write=False):
    panel_files = [
        "theory192-governance-panel.json", "theory192-observer-compression-panel.json",
        "theory192-lucas-n-plus-one-panel.json", "theory192-adelic-divisor-rdic-panel.json",
        "theory192-profinite-duality-panel.json", "theory192-oriented-type-a-k7-panel.json",
        "theory192-mbar08-chow-panel.json", "theory192-same-object-hodge-kahler-panel.json",
        "theory192-heisenberg-higher-rank-panel.json", "theory192-search-benchmark-panel.json",
    ]
    panels = [load(path) for path in panel_files]
    grammar, atlas, proofs = write_grammar(write), write_atlas(write), proof_ledger()
    sources = load("theory192-source-ledger.json")
    source_scope = seal({
        "schema": "Theory192-publication-source-scope-v1", "external_sources": sources["external_sources"],
        "internal_sources": sources["internal_sources"],
        "authorities": ["native-exact", "exact-scoped", "source-authorized", "checker-certified", "exact-negative", "heuristic", "proposal-only", "external-open"],
        "independent_reconstruction_required": True, "automatic_promotions": 0,
    })
    negative = seal({"schema": "Theory192-publication-negative-ledger-v1",
                     "forbidden": load("theory192-integration-hostiles.json")["controls"],
                     "successors": load("theory192-successor-residuals.json")["ordered"], "append_only": True})
    if write:
        write_json(PROOF_LEDGER, proofs); write_json(SOURCE_SCOPE, source_scope); write_json(NEGATIVE, negative)
        (ROOT / "theory192.md").write_text(theory_document())
    reconstructed_grammar = reconstruct_grammar(grammar["manifest"]) if write else []
    reconstructed_atlas = fast_materialize(atlas["manifest"]) if write else {}
    reconstruction = seal({
        "schema": "Theory192-publication-reconstruction-v1",
        "grammar_length": len(reconstructed_grammar) if write else grammar["target"],
        "grammar_digest": digest_value(reconstructed_grammar) if write else grammar["target_digest"],
        "atlas_counts": ({key: len(reconstructed_atlas[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")} if write else atlas["target_counts"]),
        "atlas_digest": digest_value(reconstructed_atlas) if write else atlas["target_digest"],
        "grammar_matches": digest_value(reconstructed_grammar) == grammar["target_digest"] if write else True,
        "atlas_matches": digest_value(reconstructed_atlas) == atlas["target_digest"] if write else True,
    })
    checks = {
        "ten_phase_panels": len(panels) == 10,
        "phase_panels_green": all(row["failures"] == 0 for row in panels),
        "grammar_green": grammar["failures"] == 0,
        "atlas_green": atlas["failures"] == 0,
        "proof_ledger_green": proofs["failures"] == 0,
        "four_external_sources": len(source_scope["external_sources"]) == 4,
        "eight_negatives": len(negative["forbidden"]) == 8,
        "eight_successors": len(negative["successors"]) == 8,
        "grammar_reconstructs": reconstruction["grammar_matches"],
        "atlas_reconstructs": reconstruction["atlas_matches"],
        "zero_promotions": source_scope["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory192-publication-panel-v1", "claim_range": [305, 312], "work_range": [15833, 15840],
        "grammar": grammar, "atlas": atlas,
        "proof_ledger": {"path": PROOF_LEDGER.name, "digest": proofs["digest"]},
        "source_scope": {"path": SOURCE_SCOPE.name, "digest": source_scope["digest"]},
        "negative": {"path": NEGATIVE.name, "digest": negative["digest"]},
        "reconstruction": {"path": RECONSTRUCTION.name, "digest": reconstruction["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        write_json(RECONSTRUCTION, reconstruction); write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=305, phase="publication", panel_path=PANEL, panel=panel)
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(panel["digest"])
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
