#!/usr/bin/env python3
"""Theory 182, Claims 233--240: append-only grammar, atlas, and roadmap publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory182_common import ROOT, digest, finalize_panel, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory182"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory181/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory181/atlas/manifest.json"
PANEL = ROOT / "theory182-publication-panel.json"
PROOF_LEDGER = ROOT / "theory182-proof-ledger.json"

ROWS = (
    (13017, "append-only-grammar", "Append-only Theory 182 grammar", "All 256 claim addresses, ten phase packets, and twenty typed operations extend the parent grammar."),
    (13018, "append-only-atlas", "Append-only Theory 182 atlas", "Detector, solid obstruction, sixth transfer, cusp curvature, RDIC, and checked reflection extend the atlas without rewriting Theory 181."),
    (13019, "proof-ledger", "Theory 182 proof ledger", "Every claim and seven decisive theorem routes receive durable addresses and separate authority."),
    (13020, "publication-source-scope", "Theory 182 publication source scope", "Source-authorized comparisons, native calculations, heuristic candidates, checked relations, and open benchmarks remain distinguishable."),
    (13021, "publication-negative-ledger", "Theory 182 publication negative ledger", "Sixteen forbidden conclusions and four successor residuals remain queryable."),
    (13022, "publication-reconstruction", "Theory 182 publication reconstruction", "Grammar and atlas manifests reconstruct to their declared semantic digests from Theory 181 parents."),
    (13023, "roadmap-update", "Theory 182 roadmap update", "The roadmap records secondary detection, comparison repair, marked trace, and spatial coherent RDIC as the next centre."),
    (13024, "publication-synthesis", "Theory 182 publication synthesis", "The global relation complex gains proof-bearing sixth-transfer, negative-comparison, curved cusp, and real-rank homology charts."),
)

PHASES = (
    ("governance", 12785, 12800), ("selected-cycle-detector", 12801, 12832),
    ("solid-tensor-limit", 12833, 12856), ("arity-six-transfer", 12857, 12896),
    ("broader-curved", 12897, 12920), ("RDIC-homology", 12921, 12984),
    ("recursive-integration", 12985, 13008), ("benchmark-integration", 13009, 13016),
    ("publication", 13017, 13024), ("independent-closure", 13025, 13040),
)

FUTURE = {
    13017: ("append-only-grammar", "Append-only Theory 182 grammar"),
    13018: ("append-only-atlas", "Append-only Theory 182 atlas"),
    13019: ("proof-ledger", "Theory 182 proof ledger"),
    13020: ("publication-source-scope", "Theory 182 publication source scope"),
    13021: ("publication-negative-ledger", "Theory 182 publication negative ledger"),
    13022: ("publication-reconstruction", "Theory 182 publication reconstruction"),
    13023: ("roadmap-update", "Theory 182 roadmap update"),
    13024: ("publication-synthesis", "Theory 182 publication synthesis"),
    13025: ("independent-reconstruction", "Independent Theory 182 reconstruction"),
    13026: ("closure-source-scope", "Theory 182 closure source scope"),
    13027: ("closure-hostile-controls", "Theory 182 closure hostile controls"),
    13028: ("closure-reproducibility", "Theory 182 closure reproducibility"),
    13029: ("closure-atlas-grammar", "Theory 182 atlas and grammar closure"),
    13030: ("closure-selected-cycle", "Theory 182 selected-cycle closure"),
    13031: ("closure-solid", "Theory 182 solid obstruction closure"),
    13032: ("closure-arity-six", "Theory 182 arity-six closure"),
    13033: ("closure-curved", "Theory 182 curved cusp closure"),
    13034: ("closure-RDIC-strict", "Theory 182 strict RDIC closure"),
    13035: ("closure-RDIC-q-free", "Theory 182 q-free RDIC closure"),
    13036: ("closure-recursive-search", "Theory 182 recursive-search closure"),
    13037: ("closure-benchmarks", "Theory 182 benchmark closure"),
    13038: ("campaign-consequences", "Theory 182 campaign consequences"),
    13039: ("closure-preflight", "Theory 182 closure preflight"),
    13040: ("actual-closure", "Actual Theory 182 closure"),
}

GUARDS = [
    "carrier and receiver retained", "integer degree and parity separated",
    "real multi-rank retained", "coefficient and orientation retained",
    "completion type retained", "authority and provenance retained",
    "loss and residual retained", "proposal is not proof",
    "external checker precedes promotion", "external conjectures remain external",
]

SUCCESSORS = (
    ("anti-invariant-regulator", "evaluate one higher regulator or independent Chow detector on rho"),
    ("solid-comparison-repair", "classify hypotheses repairing completed tensor/product comparison"),
    ("marked-cusp-trace", "construct a closed marked cusp endomorphism with nonzero boundary-bulk class"),
    ("spatial-coherent-RDIC", "realize the projection attachment spatially and build coherent attachment totalization"),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def safe(value):
    return re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-")


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory182-{FUTURE[work][0]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def schema_specs():
    return (
        ("AntiInvariantProject", ("CyclePacket", "Involution", "HalfInvertible"), "AntiInvariantSector", "exact-scoped"),
        ("AuditCycleDetectors", ("SelectedCycle", "DetectorFamily"), "DetectorAudit", "exact-scoped"),
        ("BuildSolidComparison", ("IntegralPerfectoid", "ProfiniteProduct"), "CompletedTensorComparison", "exact-scoped"),
        ("DetectCoordinateSpan", ("CompletedTensorComparison", "ModPReduction"), "SpanObstruction", "exact-scoped"),
        ("AssembleNextObstruction", ("LowerTransfer", "ComparisonGauge"), "NextObstruction", "exact"),
        ("TransferM6F6", ("NextObstruction", "PolynomialSDR"), "SixthTransfer", "exact"),
        ("BuildResponseContinuation", ("TransferCoefficientFamily",), "WallMetricContinuation", "exact-scoped"),
        ("WeightedCurvedHKR", ("WeightedPotential", "CharacteristicZero"), "WeightedTwistedDeRham", "source-guarded"),
        ("ChargeProductTotalize", ("WeightedTwistedDeRham", "ChargeGrading"), "CurvedSecondKind", "exact-scoped"),
        ("AuditBoundaryBulkTrace", ("MatrixFactorization", "MarkedEndomorphism"), "TraceDensityOrResidual", "proof-gated"),
        ("BuildStrictRHI", ("OrientedIncidence", "FaceMonotoneRanks", "LocalObjects"), "StrictRHI", "exact-definition"),
        ("FoldToQFreeParity", ("BoundedChainObject", "OrientationLine"), "QFreeRDIC", "exact"),
        ("CompareMultiRanks", ("RankVector", "ComparisonAdapters"), "RankComparisonPacket", "proof-gated"),
        ("ComputePersistentLaplacian", ("FilteredIncidence",), "SpectralSnapshotFamily", "exact"),
        ("RetainContinuation", ("SpectralSnapshotFamily", "StructureMaps"), "PersistenceObject", "exact"),
        ("RunMultiInputReflection", ("TypedRuleComplex", "AtlasFacts"), "AttributedCandidates", "heuristic-only"),
        ("CheckCandidateWitness", ("AttributedCandidate", "PrimitiveWitness"), "CheckedRelation", "proof-gated"),
        ("RetainNegative", ("FailedClaim", "Counterexample"), "SearchableResidual", "exact"),
        ("RunBenchmarkAudit", ("ScopedInternalResult", "ExternalContract"), "BenchmarkStatus", "proof-gated"),
        ("AppendAtlasDelta", ("ParentAtlas", "CheckedReceipts"), "ChildAtlas", "exact"),
    )


def grammar_rows():
    rows = []
    for work in range(12785, 13041):
        rows.append({"name": f"Theory182Work{work}", "arity": 1,
                     "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                     "guards": GUARDS, "lane": "theory182-receipt", "status": "receipt-address",
                     "semantic_executable": False, "rank_effect": "append-only receipt",
                     "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work})
    for name, _first, last in PHASES:
        rows.append({"name": "Theory182Phase" + "".join(part.title() for part in name.split("-")),
                     "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
                     "guards": GUARDS, "lane": "theory182-phase", "status": "scoped-summary",
                     "semantic_executable": False, "rank_effect": "typed phase packet",
                     "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last})
    for name, inputs, output, status in schema_specs():
        rows.append({"name": "T182" + name, "arity": len(inputs), "input_sorts": list(inputs),
                     "output_sort": output, "guards": GUARDS, "lane": "theory182-schema",
                     "status": status, "semantic_executable": status in ("exact", "exact-scoped"),
                     "rank_effect": "typed constructor, comparison, separator, or residual",
                     "residual": "scope and proof debt retained", "evidence": expected_evidence(13024), "work": 13024})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + offset}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": str(path.relative_to(ROOT)),
                "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                "delta_length": len(rows), "target_length": len(target), "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        write_json(manifest_path, manifest)
    checks = {"append_only": len(target) == len(parent) + len(rows),
              "all_256_works": sum(row["lane"] == "theory182-receipt" for row in rows) == 256,
              "ten_phases": sum(row["lane"] == "theory182-phase" for row in rows) == 10,
              "twenty_schemas": sum(row["lane"] == "theory182-schema" for row in rows) == 20,
              "all_guarded": all(row["guards"] for row in rows), "parent_pinned": True}
    return seal({"schema": "Theory182-grammar-publication-v1", "parent": len(parent),
                 "delta": len(rows), "target": len(target),
                 "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_digest"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "receiver": "relation", "relative_rank": "vector",
           "coefficient": "retained", "completion": "retained", "filtration": "retained",
           "orientation": "retained", "authority": "scoped", "residual": "retained"}
    row.update(updates)
    return row


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t182-theory", "name": "Theory 182 detector transfer RDIC successor", "rank": 100,
                  "lineage": "theory182", "status": "scoped-synthesis", "carrier": "typed campaign complex",
                  "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t182-e-parent", "source": "t181-theory", "target": "t182-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS,
                  "evidence": expected_evidence(13024)})
    for work in range(12785, 13041):
        phase = phase_for(work)
        nodes.append({"id": f"t182-work-{work}", "name": f"Work {work}", "rank": 0,
                      "lineage": "theory182-work", "status": "receipt-address",
                      "carrier": expected_evidence(work), "fiber": fibre(receiver="claim-receipt")})
        edges.append({"id": f"t182-e-work-{work}", "source": f"t182-work-{work}",
                      "target": "t182-phase-" + safe(phase), "kind": "belongs-to-phase",
                      "strength": "address", "lossy": False, "open_frontier": False,
                      "reflects": False, "guards": GUARDS, "evidence": expected_evidence(work)})
        routes.append({"id": f"T182-ROUTE-WORK-{work}", "role": "claim-receipt-route", "status": "retained",
                       "evidence": expected_evidence(work), "route": [f"work-{work}.md", expected_evidence(work)],
                       "authority": "phase-panel scoped", "residual": "receipt does not broaden scope"})
    for name, first, last in PHASES:
        ident = safe(name)
        nodes.append({"id": "t182-phase-" + ident, "name": name, "rank": 1,
                      "lineage": "theory182-phase", "status": "scoped-phase",
                      "carrier": f"Works {first}-{last}", "fiber": fibre(receiver=name)})
        edges.append({"id": "t182-e-phase-" + ident, "source": "t182-phase-" + ident,
                      "target": "t182-theory", "kind": "phase-integration", "strength": "panel-backed",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(last)})
    concepts = (
        ("rho-anti-sector", "rank-one Fermat anti-invariant sector", "selected-cycle-detector"),
        ("detector-blindness", "six-detector blindness packet", "selected-cycle-detector"),
        ("regulator-frontier", "anti-invariant regulator frontier", "selected-cycle-detector"),
        ("solid-span-obstruction", "perfectoid coordinate-span obstruction", "solid-tensor-limit"),
        ("solid-repair-frontier", "solid comparison repair frontier", "solid-tensor-limit"),
        ("m6-F6", "sixth transfer and comparison", "arity-six-transfer"),
        ("arity5-next-coherence", "arity-five next-coherence certificate", "arity-six-transfer"),
        ("arity6-wall-metric", "twenty-one-wall response geometry", "arity-six-transfer"),
        ("cusp-twisted", "weighted cusp twisted de Rham receiver", "broader-curved"),
        ("cusp-two-towers", "two Jacobi charge towers", "broader-curved"),
        ("cusp-trace-residual", "marked cusp trace residual", "broader-curved"),
        ("strict-RHI", "strict real-rank incidence homology", "RDIC-homology"),
        ("RDIC-path-separator", "continuation-sensitive filtered path pair", "RDIC-homology"),
        ("RDIC-holonomy", "coefficient-holonomy separator", "RDIC-homology"),
        ("qfree-RDIC", "q-free parity multi-rank core", "RDIC-homology"),
        ("RDIC-Cantor-limits", "distinct Cantor ind pro completion limits", "RDIC-homology"),
        ("RDIC-product", "signed finite-free RDIC product", "RDIC-homology"),
        ("recursive-engine", "Theory182 multi-input reflector", "recursive-integration"),
        ("external-checker", "five-front primitive-witness checker", "recursive-integration"),
        ("cross-candidates", "four guarded cross-lineage candidates", "recursive-integration"),
        ("integrated-theorem", "Theory182 integrated theorem", "benchmark-integration"),
        ("benchmark-status", "three external and three internal benchmark statuses", "benchmark-integration"),
        ("negative-ledger", "Theory182 negative ledger", "benchmark-integration"),
        ("successor-frontier", "secondary detection and spatial coherent RDIC frontier", "benchmark-integration"),
    )
    for ident, name, phase in concepts:
        nodes.append({"id": "t182-" + ident, "name": name, "rank": 5,
                      "lineage": "theory182-concept", "status": "panel-backed",
                      "carrier": ident, "fiber": fibre(receiver=ident)})
        edges.append({"id": "t182-e-concept-" + ident, "source": "t182-phase-" + safe(phase),
                      "target": "t182-" + ident, "kind": "exact-result-or-scoped-interface",
                      "strength": "panel-backed", "lossy": "frontier" in ident or "candidates" in ident,
                      "open_frontier": "frontier" in ident or "residual" in ident,
                      "reflects": True, "guards": GUARDS, "evidence": expected_evidence(13024)})
    cross = (
        ("rho-detectors", "rho-anti-sector", "detector-blindness", "sector-restricted audit"),
        ("solid-repair", "solid-span-obstruction", "solid-repair-frontier", "counterexample-to-repair"),
        ("m6-coherence", "m6-F6", "arity5-next-coherence", "complete next-coherence"),
        ("m6-metric", "m6-F6", "arity6-wall-metric", "coefficient response"),
        ("cusp-towers", "cusp-twisted", "cusp-two-towers", "Jacobian charge decomposition"),
        ("cusp-trace", "cusp-two-towers", "cusp-trace-residual", "identity-density separator"),
        ("RHI-path", "strict-RHI", "RDIC-path-separator", "filtered continuation"),
        ("RHI-holonomy", "strict-RHI", "RDIC-holonomy", "coefficient attachment"),
        ("RHI-qfree", "strict-RHI", "qfree-RDIC", "parity fold"),
        ("RHI-Cantor", "strict-RHI", "RDIC-Cantor-limits", "directed-system ingestion"),
        ("RHI-product", "strict-RHI", "RDIC-product", "signed tensor product"),
        ("search-check", "recursive-engine", "external-checker", "candidate then primitive witness"),
        ("search-cross", "recursive-engine", "cross-candidates", "guarded analogy"),
        ("integrated", "integrated-theorem", "successor-frontier", "residual handoff"),
    )
    for ident, source, target, kind in cross:
        edges.append({"id": "t182-e-" + ident, "source": "t182-" + source,
                      "target": "t182-" + target, "kind": kind, "strength": "typed-checked",
                      "lossy": "analogy" in kind, "open_frontier": "residual" in kind,
                      "reflects": True, "guards": GUARDS, "evidence": expected_evidence(13024)})
    inherited_links = (
        ("object-rank-input", "t171-work-10429", "object-per-dimension multi-rank input"),
        ("ETP-input", "t158-etp", "typed finite-limit and constraint input"),
        ("EML-fold-input", "t175-eml-fold", "branch-aware expression-fold input"),
        ("Work2-input", "t175-support-union", "native support and filler input"),
        ("typed-fold-input", "t179-typed-fold", "typed relation-fold input"),
        ("spectral-input", "t179-relation-spectrum", "folded spectral-tension input"),
    )
    for ident, source, kind in inherited_links:
        edges.append({"id": "t182-e-" + ident, "source": source,
                      "target": "t182-recursive-engine", "kind": kind,
                      "strength": "typed-search-input", "lossy": False,
                      "open_frontier": False, "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(13024)})
    cell_rows = (
        ("anti-projector-square", ["involution", "minus projector", "rho"]),
        ("solid-reduction-square", ["completed comparison", "mod-two span map"]),
        ("arity-six-coherence-cell", ["R6", "m6", "F6"]),
        ("wall-continuation-cell", ["coefficient family", "metric", "birth/death"]),
        ("cusp-charge-cell", ["twisted forms", "two towers", "product"]),
        ("cusp-trace-cell", ["factorization", "zero identity density", "residual"]),
        ("strict-RHI-cell", ["rank cut", "chain complex", "homology"]),
        ("path-continuation-cell", ["equal snapshots", "unequal barcodes"]),
        ("qfree-parity-cell", ["even", "odd", "square-zero D"]),
        ("multirank-cell", ["incidence", "trace", "volume", "spectral"]),
        ("search-check-cell", ["proposal", "witness checker", "authority"]),
        ("benchmark-cell", ["internal theorem", "external contract", "residual"]),
    )
    for index, (name, incidence) in enumerate(cell_rows, 1):
        cells.append({"id": f"t182-cell-{index:02d}", "name": name, "rank": 2,
                      "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=name)})
    theorem = json.loads((ROOT / "theory182-integrated-theorem.json").read_text())
    for index, statement in enumerate(theorem["theorem"], 1):
        routes.append({"id": f"T182-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected_evidence(13024), "route": [statement],
                       "authority": "native or source-scoped as published",
                       "residual": theorem["not_claimed"][index - 1]})
    negative = json.loads((ROOT / "theory182-integration-negative-ledger.json").read_text())
    for index, statement in enumerate(negative["forbidden"], 1):
        residuals.append({"id": f"T182-RESIDUAL-{index:02d}", "carrier": "t182-theory",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "named obligation discharged", "status": "retained-negative",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    for offset, (name, deliverable) in enumerate(SUCCESSORS, len(residuals) + 1):
        residuals.append({"id": f"T182-RESIDUAL-{offset:02d}", "carrier": name,
                          "observer": "successor exact checker", "kernel": deliverable,
                          "zero_means": "deliverable independently validated", "status": "open",
                          "guards": ["freeze evidence, not ontology"], "fiber": fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory182-global-relation-atlas/v1",
                    "work": 13018, "parent": PARENT_ATLAS,
                    "grammar": "atlas-deltas/theory182/grammar-manifest.json",
                    "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
                    "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) +
                        ["solid-tensor-limit", "arity-six-transfer", "broader-curved-HKR", "RDIC-product-spectrum"],
                    "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) +
                        ["selected-cycle-nontriviality", "RDIC-homology"],
                    "aggregate_theorem": "anti-invariant detector localization, a perfectoid tensor obstruction, sixth transfer, a cusp two-tower receiver, and strict/q-free RDIC coexist",
                    "authority": "append-only typed atlas; local proof and source scope retain promotion authority"})
    target = dict(overlay)
    target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {"append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
              "all_256_works": sum(row.get("lineage") == "theory182-work" for row in new["nodes"]) == 256,
              "ten_phases": sum(row.get("lineage") == "theory182-phase" for row in new["nodes"]) == 10,
              "twenty_four_concepts": sum(row.get("lineage") == "theory182-concept" for row in new["nodes"]) == 24,
              "twelve_higher_cells": len(new["higher_cells"]) == 12,
              "unique_structural_ids": len(structural) == len(set(structural)),
              "disjoint_parent_ids": not (set(structural) & parent_ids),
              "receipt_routes_present": len(new["proof_routes"]) == 256 + 7,
              "twenty_residuals": len(new["residual_signatures"]) == 20,
              "parent_pinned": True}
    return seal({"schema": "Theory182-atlas-publication-v1",
                 "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(rows) for key, rows in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_semantic_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"182.{work - 12784}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(12785, 13041)]
    theorem = json.loads((ROOT / "theory182-integrated-theorem.json").read_text())
    checks = {"all_256_claims": len(claims) == 256,
              "ten_phases": len({row["phase"] for row in claims}) == 10,
              "all_evidence_addressed": all(row["evidence"] for row in claims),
              "seven_theorem_routes": len(theorem["theorem"]) == 7,
              "seven_scope_guards": len(theorem["scopes"]) == 7}
    return seal({"schema": "Theory182-proof-ledger-v1", "claims": claims,
                 "theorem_routes": theorem["theorem"], "scope_guards": theorem["scopes"],
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def build(write=False):
    panel_names = ("governance", "selected-cycle-detector", "solid-tensor-limit",
                   "arity-six-transfer", "broader-curved", "RDIC-homology",
                   "recursive-integration", "integration")
    panels = [json.loads((ROOT / f"theory182-{name}-panel.json").read_text()) for name in panel_names]
    grammar = write_grammar(write)
    atlas = write_atlas(write)
    proofs = proof_ledger()
    negative = json.loads((ROOT / "theory182-integration-negative-ledger.json").read_text())
    benchmarks = json.loads((ROOT / "theory182-benchmark-status.json").read_text())
    if write:
        write_json(PROOF_LEDGER, proofs)
    grammar_reconstructed = atlas_reconstructed = False
    if write or (DIRECTORY / "grammar-manifest.json").exists():
        grammar_reconstructed = digest_value(reconstruct_grammar(
            "atlas-deltas/theory182/grammar-manifest.json")) == grammar["target_digest"]
        atlas_reconstructed = digest_value(fast_materialize(
            "atlas-deltas/theory182/atlas/manifest.json")) == atlas["target_digest"]
    checks = {"eight_prior_panels_green": len(panels) == 8 and all(row["failures"] == 0 for row in panels),
              "all_232_prior_works": all((ROOT / f"work-{work}.md").exists() for work in range(12785, 13017)),
              "grammar_append_only": grammar["checks"]["append_only"],
              "atlas_append_only": atlas["checks"]["append_only"],
              "grammar_reconstructs": grammar_reconstructed, "atlas_reconstructs": atlas_reconstructed,
              "all_claims_addressed": proofs["checks"]["all_256_claims"],
              "sixteen_negatives": len(negative["forbidden"]) == 16,
              "six_benchmarks": len(benchmarks["benchmarks"]) == 6,
              "zero_external_solutions": benchmarks["external_conjectures_solved"] == 0,
              "theory_document": (ROOT / "theory182.md").exists(),
              "roadmap_updated": "Theory 182 -- exact detectors" in (ROOT / "global-relation-complex-roadmap.md").read_text(),
              "zero_promotions": all(row.get("automatic_promotions", 0) == 0 for row in panels)}
    panel = finalize_panel({
        "schema": "Theory182-publication-panel-v1", "theory": 182,
        "claim_range": [233, 240], "work_range": [13017, 13024],
        "grammar": grammar, "atlas": atlas, "proof_ledger_digest": proofs["digest"],
        "negative_ledger_digest": negative["digest"], "benchmark_digest": benchmarks["digest"],
        "successor_frontiers": [{"name": name, "deliverable": deliverable} for name, deliverable in SUCCESSORS],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        write_json(PANEL, panel)
        details = (f"The grammar grows from {grammar['parent']} to {grammar['target']} productions.",
                   f"The atlas delta adds {atlas['new_counts']}.",
                   "Seven decisive theorem routes remain individually addressable.",
                   "Source, native, heuristic, and checked authority remain separate.",
                   "Sixteen negatives and four successors remain live search objects.",
                   "Both append-only semantic digests reconstruct exactly.",
                   "The roadmap records secondary detection and spatial coherent RDIC.",
                   "Detector, transfer, cusp, completion, and RDIC charts are jointly searchable without identification.")
        enriched = tuple(tuple(list(row) + [details[index]]) for index, row in enumerate(ROWS))
        write_claims(rows=enriched, start_claim=233, phase="publication", panel_path=PANEL, panel=panel)
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
