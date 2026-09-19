#!/usr/bin/env python3
"""Theory 197, Claims 241--256: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory197_common import (
    ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json,
)


DIRECTORY = ROOT / "atlas-deltas/theory197"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory196/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory196/atlas/manifest.json"
PANEL = ROOT / "theory197-publication-panel.json"

SPECS = (
    ("append-only-grammar", "Append-only Theory197 grammar", "All 272 receipts, nine phases, and thirty-two demanded-adapter schemas extend the Theory196 grammar."),
    ("append-only-atlas", "Append-only Theory197 atlas", "Every Work, phase, coordinate, morphism, candidate route, hostile, and residual extends the five canonical atlas collections."),
    ("coordinate-publication", "Theory197 coordinate publication", "Twenty-nine typed coordinate objects become first-class indexed atlas nodes."),
    ("demanded-comparison-publication", "Demanded-comparison publication", "The common exterior fiber and genus-response line retain their realization guards and noncanonicity residuals."),
    ("equivariant-chow-publication", "Equivariant Chow publication", "The guarded S3-times-C2 algebraic packet is published without a full-Chow promotion."),
    ("rdic-curvature-publication", "RDIC curvature publication", "Four curvature observers, product correction, real CD dimension, and flow-sign test receive durable addresses."),
    ("weighted-carry-publication", "Weighted-carry publication", "The discounted-carry refinement of Kummer is published with its primality and complexity firewalls."),
    ("corpus-adapter-publication", "Corpus-adapter publication", "Corrected source packets and the JSON/JSONL-authoritative SQLite query projection receive separate roles."),
    ("proof-ledger", "Theory197 proof ledger", "All 272 claims and exact, negative, or prospective routes receive durable addresses."),
    ("publication-source-scope", "Theory197 publication source scope", "Native calculations, inherited evidence, and source-authorized external theorems remain separated."),
    ("publication-negative-ledger", "Theory197 publication negative ledger", "Twelve forbidden promotions and six successor residuals remain queryable."),
    ("publication-search-ledger", "Theory197 publication search ledger", "Coordinate, multiscale, spectral, abductive, and hostile-search results remain proposal-scoped."),
    ("benchmark-publication", "Theory197 benchmark publication", "Eight benchmark-line updates publish advances and remaining gaps together."),
    ("publication-reconstruction", "Theory197 publication reconstruction", "Grammar and atlas reconstruct exactly from their Theory196 manifests."),
    ("publication-checksum", "Theory197 publication checksum", "Coordinates, grammar, atlas, proof, source, and negative ledgers receive independent digests."),
    ("publication-synthesis", "Theory197 publication synthesis", "Demanded adapters convert selected coordinate coincidences into guarded mathematics while separators remain first-class."),
)
ROWS = tuple((17329 + index, *spec) for index, spec in enumerate(SPECS))
PHASES = (
    ("governance", 17089, 17104),
    ("coordinate-kan-realization", 17105, 17144),
    ("equivariant-chow", 17145, 17184),
    ("rdic-curvature", 17185, 17232),
    ("prime-carry", 17233, 17264),
    ("corpus-adapters", 17265, 17296),
    ("integration-search", 17297, 17328),
    ("publication", 17329, 17344),
    ("independent-closure", 17345, 17360),
)
CLOSURE_SLUGS = (
    "independent-reconstruction", "closure-common-fiber", "closure-equivariant-chow",
    "closure-rdic-curvature", "closure-weighted-carry", "closure-corpus-index",
    "closure-coordinate-registry", "closure-coordinate-search", "closure-source-scope",
    "closure-hostile-controls", "closure-atlas-grammar", "closure-benchmark-residuals",
    "closure-proof-ledger-preflight", "closure-commit-order", "closure-worktree", "actual-closure",
)
FUTURE_SLUGS = tuple(spec[0] for spec in SPECS) + CLOSURE_SLUGS
FUTURE = dict(zip(range(17329, 17361), FUTURE_SLUGS, strict=True))
GUARDS = [
    "carrier retained", "coefficient retained", "observer retained", "normalization retained",
    "domain and branch retained", "authority explicit", "provenance digest retained",
    "search proposes only", "zero automatic promotion",
]
SCHEMAS = (
    "BuildDemandedCoordinate", "ComputeLeftCoordinateKan", "ComputeRightCoordinateKan",
    "EmitMissingAdapter", "RetainComparisonCone", "DeriveResidueFiber", "CompareExteriorRealizations",
    "ApplyGenusResponse", "BuildEquivariantChowPacket", "AverageFiniteGroupCharacter",
    "SeparateTateAndNonTate", "ComputeFormanCurvature", "ComputeOllivierCurvature",
    "ComputeBakryEmeryCD", "TransportProductCurvature", "RetainAttachmentDegree",
    "ProbeNormalizedFormanFlow", "TypeRealCDDimension", "ComputeWeightedCarryDefect",
    "ForgetCarryPositions", "ApplyKummerValuation", "BuildFormalCubeSignature",
    "DemandCubicalCompletion", "BuildGMSwitchingHostile", "BuildCopulaOperadSchema",
    "ImportCorpusProjection", "SearchTypedCoordinate", "SearchMultiscaleInteraction",
    "SearchSpectralHostile", "SearchAbductiveAdapter", "AdjudicateCandidateManually",
    "ReconstructTheory197Publication",
)


def expected(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        links = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if links:
            return links[-1]
    return f"evidence/Theory197-{FUTURE[work]}-v1.json"


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def grammar_rows():
    rows = []
    for work in range(17089, 17361):
        rows.append({
            "name": f"Theory197Work{work}", "arity": 1,
            "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
            "guards": GUARDS, "lane": "theory197-receipt", "status": "receipt-address",
            "semantic_executable": False, "residual": "receipt is not theorem",
            "evidence": expected(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory197Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory197-phase", "status": "scoped-summary",
            "semantic_executable": False, "residual": "global extension guarded",
            "evidence": expected(last), "work": last,
        })
    proof_gated = {1, 2, 7, 8, 17, 22, 23, 24, 27, 28, 29, 31}
    for index, name in enumerate(SCHEMAS):
        arity = 1 if index % 3 == 0 else 2
        rows.append({
            "name": "T197" + name, "arity": arity, "input_sorts": ["TypedPacket"] * arity,
            "output_sort": name + "Result", "guards": GUARDS, "lane": "theory197-schema",
            "status": "proof-gated" if index in proof_gated else "exact-scoped",
            "semantic_executable": index not in proof_gated,
            "residual": "receiver, authority, and separator retained",
            "evidence": expected(17344), "work": 17344,
        })
    return rows


def publish_grammar(write):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows))
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    delta_path = DIRECTORY / "grammar.jsonl"
    manifest_path = DIRECTORY / "grammar-manifest.json"
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(delta_path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(parent) + len(rows),
        "target_digest": digest_value(parent + rows),
    }
    if write:
        delta_path.write_text(raw)
        write_json(manifest_path, manifest)
    checks = {
        "append_only": manifest["target_length"] == len(parent) + len(rows),
        "receipts_272": sum(row["lane"] == "theory197-receipt" for row in rows) == 272,
        "phases_9": sum(row["lane"] == "theory197-phase" for row in rows) == 9,
        "schemas_32": sum(row["lane"] == "theory197-schema" for row in rows) == 32,
        "guards": all(row["guards"] == GUARDS for row in rows),
    }
    return seal({
        "schema": "Theory197-grammar-publication-v1", "parent": len(parent), "delta": len(rows),
        "target": manifest["target_length"], "manifest": str(manifest_path.relative_to(ROOT)),
        "target_digest": manifest["target_digest"], "checks": checks,
        "failures": sum(not value for value in checks.values()),
    })


def fibre(**updates):
    value = {
        "carrier": "typed-complex", "coefficient": "retained", "observer": "retained",
        "normalization": "retained", "authority": "scoped", "residual": "retained",
        "provenance": "digest-addressed",
    }
    value.update(updates)
    return value


def additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({
        "id": "t197-theory", "name": "Theory197 demanded adapters, equivariant Chow, RDIC curvature, and corpus repair",
        "rank": 113, "lineage": "theory197", "status": "scoped-synthesis",
        "carrier": "typed campaign complex", "fiber": fibre(receiver="campaign"),
    })
    edges.append({
        "id": "t197-e-parent", "source": "t196-theory", "target": "t197-theory",
        "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(17344),
    })
    for name, first, last in PHASES:
        phase_id = "t197-phase-" + safe(name)
        nodes.append({
            "id": phase_id, "name": name, "rank": 10, "lineage": "theory197-phase",
            "status": "panel-backed", "carrier": expected(last), "fiber": fibre(receiver=name),
        })
        edges.append({
            "id": "t197-e-phase-" + safe(name), "source": phase_id, "target": "t197-theory",
            "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(last),
        })
        for work in range(first, last + 1):
            work_id = f"t197-work-{work}"
            nodes.append({
                "id": work_id, "name": f"Work {work}", "rank": 0, "lineage": "theory197-work",
                "status": "receipt-address", "carrier": expected(work), "fiber": fibre(receiver="receipt"),
            })
            edges.append({
                "id": f"t197-e-work-{work}", "source": work_id, "target": phase_id,
                "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(work),
            })
    concepts = (
        "coordinate-Kan-extension", "common-exterior-fiber", "blowup-genus-response",
        "equivariant-Chow-packet", "RDIC-curvature-observer", "real-CD-dimension",
        "weighted-carry-defect", "nilspace-Kan-adapter", "GM-spectral-hostile",
        "copula-operad-schema", "corpus-query-projection", "manual-adjudication",
    )
    for concept in concepts:
        concept_id = "t197-" + safe(concept)
        nodes.append({
            "id": concept_id, "name": concept, "rank": 5, "lineage": "theory197-concept",
            "status": "panel-backed", "carrier": concept, "fiber": fibre(receiver=concept),
        })
        edges.append({
            "id": "t197-e-" + safe(concept), "source": concept_id, "target": "t197-theory",
            "kind": "concept-to-synthesis", "strength": "panel-backed", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(17328),
        })
    coordinates = load("theory197-coordinate-delta.json")["records"]
    coordinate_nodes = {}
    for row in coordinates:
        node_id = "t197-coordinate-" + safe(row["id"])
        coordinate_nodes[row["id"]] = node_id
        nodes.append({
            "id": node_id, "name": row["id"], "rank": 1, "lineage": "theory197-coordinate",
            "status": row["authority"], "carrier": row["carrier"],
            "features": [row["coordinate_type"], str(row["shape"]), row["observer"]],
            "fiber": fibre(coefficient=row["coefficient"], receiver="coordinate", axes=row["axes"],
                             normalization=row["normalization"], observer=row["observer"],
                             values=row["values"], semantic_hash=row["semantic_hash"],
                             source=row["provenance"]),
        })
        edges.append({
            "id": "t197-e-coordinate-" + safe(row["id"]), "source": node_id, "target": "t197-theory",
            "kind": "coordinate-of-campaign", "strength": "exact-addressed", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS,
            "evidence": row["provenance"]["path"],
        })
    parent_coordinates = {
        row["id"]: "t196-coordinate-" + safe(row["id"])
        for row in load("theory196-coordinate-registry.json")["records"] + load("theory196-coordinate-delta.json")["records"]
    }
    all_coordinate_nodes = {**parent_coordinates, **coordinate_nodes}
    for morphism in load("theory197-coordinate-morphisms.json")["morphisms"]:
        incidences = []
        if morphism["target"] not in all_coordinate_nodes:
            continue
        for index, source in enumerate(morphism["sources"]):
            if source not in all_coordinate_nodes:
                continue
            edge_id = f"t197-e-morphism-{safe(morphism['id'])}-{index}"
            edges.append({
                "id": edge_id, "source": all_coordinate_nodes[source],
                "target": all_coordinate_nodes[morphism["target"]], "kind": morphism["operation"],
                "strength": morphism["status"], "lossy": "lossy" in morphism["status"] or "negative" in morphism["status"],
                "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(17300),
            })
            incidences.append(edge_id)
        if incidences:
            cells.append({
                "id": "t197-cell-morphism-" + safe(morphism["id"]), "name": morphism["operation"],
                "rank": 2, "status": morphism["status"], "incidence": incidences,
                "fiber": fibre(receiver="coordinate-morphism"),
            })
    for index, candidate in enumerate(load("theory197-integrated-candidates.json")["candidates"], 1):
        routes.append({
            "id": f"T197-ROUTE-CANDIDATE-{index:02d}", "role": "candidate-adjudication",
            "status": candidate["result"], "evidence": expected(17300 + index),
            "route": candidate["inputs"] + [candidate["id"]], "authority": "manual adjudication",
            "residual": candidate["separator"],
        })
    for work in range(17089, 17361):
        routes.append({
            "id": f"T197-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
            "evidence": expected(work), "route": [f"Work {work}"], "authority": "phase-panel",
            "residual": "receipt is not unscoped theorem",
        })
    for index, conclusion in enumerate(load("theory197-integrated-theorem.json")["conclusions"], 1):
        routes.append({
            "id": f"T197-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path",
            "status": "retained", "evidence": expected(17317), "route": [conclusion],
            "authority": "native/source-scoped", "residual": "guards retained",
        })
    for index, control in enumerate(load("theory197-governance-hostiles.json")["controls"], 1):
        residuals.append({
            "id": f"T197-NEGATIVE-{index:02d}", "carrier": "t197-theory",
            "observer": "hostile control", "kernel": control["id"],
            "zero_means": "forbidden promotion absent", "status": "exact-negative",
            "guards": ["receiver-local checker"], "fiber": fibre(authority="exact-negative"),
        })
    for item in load("theory197-roadmap-update.json")["priority"]:
        residuals.append({
            "id": f"T197-RESIDUAL-{item['rank']:02d}", "carrier": "t197-theory",
            "observer": item["front"], "kernel": item["request"],
            "zero_means": "obligation discharged", "status": "open",
            "guards": ["no automatic promotion"], "fiber": fibre(authority="external-open"),
        })
    return out


def publish_atlas(write):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(value) for key, value in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory197-global-relation-atlas/v1",
        "work": 17330, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory197/grammar-manifest.json",
        "coordinate_registry": {
            "base": "theory196-coordinate-objects.jsonl", "intermediate": "theory196-coordinate-delta.jsonl",
            "delta": "theory197-coordinate-delta.jsonl", "count": 73,
        },
        "global_counts": counts, "new_counts": {key: len(value) for key, value in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) + [
            "demanded common realization", "blow-up genus response", "weighted carry refinement",
        ],
        "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) + [
            "classic-Hodge", "categorical-Kahler", "condensed-perfectoid", "discrete-Lie", "RDIC", "Wave26-primes",
        ],
        "aggregate_theorem": "demanded adapters promote three coordinate candidates while curvature and switching hostiles refine observer boundaries",
        "authority": "append-only atlas and coordinate JSONL; search remains proposal-only",
    })
    target = dict(overlay)
    target.update({key: parent[key] + value for key, value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {
            "parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
            "record_count": len(rows),
        }
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": file_digest(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target),
    }
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    checks = {
        "append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
        "works_272": sum(row.get("lineage") == "theory197-work" for row in new["nodes"]) == 272,
        "phases_9": sum(row.get("lineage") == "theory197-phase" for row in new["nodes"]) == 9,
        "coordinates_29": sum(row.get("lineage") == "theory197-coordinate" for row in new["nodes"]) == 29,
        "residuals_18": len(new["residual_signatures"]) == 18,
    }
    return seal({
        "schema": "Theory197-atlas-publication-v1",
        "parent_counts": {key: len(parent[key]) for key in new},
        "new_counts": {key: len(value) for key, value in new.items()},
        "target_counts": {key: len(target[key]) for key in new},
        "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"],
        "checks": checks, "failures": sum(not value for value in checks.values()),
    })


def build(write=False):
    grammar = publish_grammar(write)
    atlas = publish_atlas(write)
    coordinates = load("theory197-coordinate-delta.json")["records"]
    claims = [
        {"claim": f"197.{work - 17088}", "work": work, "phase": phase(work), "evidence": expected(work)}
        for work in range(17089, 17361)
    ]
    proof = seal({
        "schema": "Theory197-proof-ledger-v1", "claims": claims,
        "conclusions": load("theory197-integrated-theorem.json")["conclusions"],
        "coordinate_morphisms": load("theory197-coordinate-morphisms.json")["morphisms"],
        "candidate_adjudications": load("theory197-integrated-candidates.json")["candidates"],
    })
    source_input = load("theory197-source-scope.json")
    source = seal({
        "schema": "Theory197-publication-source-scope-v1",
        **{key: value for key, value in source_input.items() if key not in ("schema", "digest")},
    })
    negative = seal({
        "schema": "Theory197-publication-negative-ledger-v1",
        "forbidden": load("theory197-governance-hostiles.json")["controls"],
        "successors": load("theory197-roadmap-update.json")["priority"],
    })
    coordinate_publication = seal({
        "schema": "Theory197-coordinate-publication-v1", "count": len(coordinates),
        "types": sorted({row["coordinate_type"] for row in coordinates}),
        "semantic_hashes": sorted(row["semantic_hash"] for row in coordinates),
        "jsonl": "theory197-coordinate-delta.jsonl", "first_class_atlas_nodes": True,
    })
    search = seal({
        "schema": "Theory197-publication-search-ledger-v1",
        "relation_spectrum": load("theory197-coordinate-relation-spectrum.json"),
        "candidates": load("theory197-integrated-candidates.json")["candidates"],
        "automatic_promotions": 0, "manual_adjudication_required": True,
    })
    benchmark_input = load("theory197-benchmark-update.json")
    benchmark = seal({
        "schema": "Theory197-publication-benchmark-v1",
        **{key: value for key, value in benchmark_input.items() if key not in ("schema", "digest")},
    })
    reconstruction = seal({
        "schema": "Theory197-publication-reconstruction-v1",
        "grammar": {"parent": PARENT_GRAMMAR, "manifest": grammar["manifest"], "target": grammar["target"], "digest": grammar["target_digest"]},
        "atlas": {"parent": PARENT_ATLAS, "manifest": atlas["manifest"], "target_counts": atlas["target_counts"], "digest": atlas["target_digest"]},
        "coordinates": {"count": len(coordinates), "digest": digest_value(coordinates)},
    })
    checksum = seal({
        "schema": "Theory197-publication-checksum-v1",
        "coordinate_jsonl": file_digest("theory197-coordinate-delta.jsonl"),
        "proof": proof["digest"], "source": source["digest"], "negative": negative["digest"],
        "grammar": grammar["target_digest"], "atlas": atlas["target_digest"],
    })
    synthesis = seal({
        "schema": "Theory197-publication-synthesis-v1",
        "promoted": ["common exterior fiber", "blow-up genus response", "weighted carry refinement"],
        "new_hostiles": ["nonlazy Ollivier observer blindness", "GM cospectral connectedness failure"],
        "query_layer": "typed coordinates plus disposable SQLite corpus projection",
        "governing_rule": "freeze evidence, not ontology",
    })
    checks = {
        "grammar_green": grammar["failures"] == 0, "atlas_green": atlas["failures"] == 0,
        "claims_272": len(claims) == 272, "coordinates_29": len(coordinates) == 29,
        "coordinate_unique": len({row["semantic_hash"] for row in coordinates}) == 29,
        "morphisms_8": len(proof["coordinate_morphisms"]) == 8,
        "candidates_8": len(proof["candidate_adjudications"]) == 8,
        "negatives_12": len(negative["forbidden"]) == 12,
        "successors_6": len(negative["successors"]) == 6,
        "benchmarks_8": len(benchmark["benchmarks"]) == 8,
        "zero_auto": search["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory197-publication-panel-v1", "claim_range": [241, 256],
        "work_range": [17329, 17344], "grammar": grammar, "atlas": atlas,
        "coordinates": {"path": "theory197-coordinate-publication.json", "digest": coordinate_publication["digest"]},
        "proof": {"path": "theory197-proof-ledger.json", "digest": proof["digest"]},
        "source": {"path": "theory197-publication-source-scope.json", "digest": source["digest"]},
        "negative": {"path": "theory197-publication-negative-ledger.json", "digest": negative["digest"]},
        "search": {"path": "theory197-publication-search-ledger.json", "digest": search["digest"]},
        "reconstruction": {"path": "theory197-publication-reconstruction.json", "digest": reconstruction["digest"]},
        "checksum": {"path": "theory197-publication-checksum.json", "digest": checksum["digest"]},
        "synthesis": {"path": "theory197-publication-synthesis.json", "digest": synthesis["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    values = {
        "theory197-proof-ledger.json": proof,
        "theory197-publication-source-scope.json": source,
        "theory197-publication-negative-ledger.json": negative,
        "theory197-coordinate-publication.json": coordinate_publication,
        "theory197-publication-search-ledger.json": search,
        "theory197-publication-benchmark.json": benchmark,
        "theory197-publication-reconstruction.json": reconstruction,
        "theory197-publication-checksum.json": checksum,
        "theory197-publication-synthesis.json": synthesis,
    }
    if write:
        for name, value in values.items():
            write_json(ROOT / name, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=241, phase="publication", panel_path=PANEL, panel=panel)
    return panel, values


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, _values = build(args.write)
    print(panel["digest"])
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
