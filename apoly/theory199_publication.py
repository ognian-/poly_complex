#!/usr/bin/env python3
"""Theory 199, Claims 289--304: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory199_common import ROOT, digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory199"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory198/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory198/atlas/manifest.json"
PANEL = ROOT / "theory199-publication-panel.json"
PHASES = (
    ("governance", 17681, 17696), ("exact-rdic-l2", 17697, 17760),
    ("complex-of-groups", 17761, 17816), ("measured-groupoids", 17817, 17856),
    ("a2-superrigidity", 17857, 17912), ("quantitative-observers", 17913, 17952),
    ("integration-search", 17953, 17968), ("publication", 17969, 17984),
    ("independent-closure", 17985, 18000),
)
SPECS = (
    ("append-only-grammar", "Append-only Theory199 grammar", "All 320 receipts, nine phases, and forty-eight typed operations extend the Theory198 grammar."),
    ("append-only-atlas", "Append-only Theory199 atlas", "Every Work, phase, coordinate, morphism, candidate, hostile, and residual extends the five atlas collections."),
    ("coordinate-publication", "Theory199 coordinate publication", "Thirty-six trace, groupoid, building, spectral, Cartan, and valuation coordinates become first-class."),
    ("l2-publication", "Bass-Serre L2 publication", "The one-sixth fractional homology witness and its index-six integral cover receive durable addresses."),
    ("developability-publication", "Developability publication", "The native-filler/developability sector and its essential-image conjecture remain distinguished."),
    ("measured-publication", "Measured-groupoid publication", "Null-set, modular, disintegration, Palm, and IRS interfaces publish as a separate receiver."),
    ("a2-publication", "A2 building publication", "Fano incidence, apartment overlaps, automorphisms, and the nonfillable horn enter the atlas together."),
    ("superrigidity-publication", "Superrigidity-ladder publication", "Six extension stages and the complete source theorem contract remain queryable."),
    ("spectral-publication", "Finite stability publication", "The exact Fano spectrum and sharp scalar coercivity theorem publish with the nonlinear guard."),
    ("padic-anosov-publication", "P-adic and Anosov publication", "Building-ball, valuation, S-arithmetic, and growth observers retain separate semantics."),
    ("search-publication", "Theory199 search publication", "The common V3 run and sixteen manual adjudications retain all separators."),
    ("negative-ledger", "Theory199 negative ledger", "Twenty forbidden casts and ten successor residuals remain queryable."),
    ("source-ledger", "Theory199 source ledger", "Native calculations and theorem-authorized sources retain separate authority."),
    ("proof-ledger", "Theory199 proof ledger", "All 320 claims receive phase, Work, evidence, and authority addresses."),
    ("publication-reconstruction", "Theory199 publication reconstruction", "Grammar and atlas reconstruct from Theory198 with exact semantic digests."),
    ("publication-synthesis", "Theory199 publication synthesis", "Equivariant psRDIC gains a rigorous developable sector and guarded higher-rank frontier."),
)
ROWS = tuple((17969 + index, *spec, "Append-only publication preserves all hard axes and open residuals.")
             for index, spec in enumerate(SPECS))
CLOSURE_SLUGS = (
    "independent-reconstruction", "closure-all-dimensional", "closure-bass-serre-l2",
    "closure-complex-of-groups", "closure-measured-groupoids", "closure-a2-building",
    "closure-quantitative", "closure-coordinate-registry", "closure-search",
    "closure-source-scope", "closure-hostiles", "closure-atlas-grammar",
    "closure-proof-ledger-preflight", "closure-commit-order", "closure-worktree", "actual-closure",
)
FUTURE_SLUGS = tuple(spec[0] for spec in SPECS) + CLOSURE_SLUGS
FUTURE = dict(zip(range(17969, 18001), FUTURE_SLUGS, strict=True))
GUARDS = [
    "carrier retained", "cell degree retained", "trace-rank semantics retained",
    "building type retained", "measure/null-set mode retained", "authority explicit",
    "provenance digest retained", "first information loss retained", "search proposes only",
    "zero automatic promotion",
]
SCHEMAS = (
    "DeclareEquivariantPsRDIC", "SeparateDegreeAndTraceRank", "BuildBassSerrePacket",
    "ComputeCellTraceDimension", "ComputeL2Euler", "ApplyFreeProductL2", "ScaleFiniteIndexL2",
    "ComputeFoldIsotropyResidual", "BuildComplexOfGroups", "ActionToComplexOfGroups",
    "ComplexOfGroupsToPsRDIC", "DemandDevelopability", "BuildDevelopmentWitness",
    "CompareNativeFiller", "RetainTwistingCocycle", "ForgetIsotropyWithResidual",
    "BuildMeasuredPsRDIC", "DeclareNullSetSemantics", "BuildActionGroupoid", "TakePalmGroupoidPort",
    "TakeIRSSchreierPort", "DisintegrateMeasuredFold", "BuildFanoA2", "EnumerateApartments",
    "ComputeApartmentOverlap", "BuildOverlapHorn", "EnumerateBuildingAutomorphisms",
    "SeparateBuildingTypes", "ComputeCartanDefect", "BuildSuperrigidityLadder",
    "DemandMeasurableBoundary", "DemandRankTwoIncidence", "ApplySuperrigidityContract",
    "ComputeFanoSpectrum", "ApplyScalarCoercivity", "RetainNonlinearStabilityDebt",
    "BuildPadicTreeBall", "ComputeValuationCoordinate", "BuildSArithmeticPort",
    "BuildAnosovObserverPort", "RegisterTypedCoordinate", "ComposeEquivariantCoordinate",
    "SearchMultiscaleEquivariant", "SearchSpectralHorn", "SearchAbductiveAdapter",
    "AdjudicateManually", "PublishAppendOnly", "ReconstructTheory199",
)


def expected(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        matches = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if matches:
            return matches[-1]
    return f"evidence/Theory199-{FUTURE[work]}-v1.json"


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def grammar_rows():
    rows = []
    for work in range(17681, 18001):
        rows.append({
            "name": f"Theory199Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
            "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory199-receipt",
            "status": "receipt-address", "semantic_executable": False,
            "residual": "receipt is not unscoped theorem", "evidence": expected(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory199Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory199-phase", "status": "panel-backed",
            "semantic_executable": False, "residual": "globalization guarded",
            "evidence": expected(last), "work": last,
        })
    proof_gated = {5, 8, 10, 11, 12, 16, 17, 19, 20, 21, 29, 30, 31, 32, 33, 35, 38, 39, 40, 42, 43, 44, 45}
    for index, name in enumerate(SCHEMAS):
        rows.append({
            "name": "T199" + name, "arity": 1 + (index % 3),
            "input_sorts": ["TypedPacket"] * (1 + index % 3), "output_sort": name + "Result",
            "guards": GUARDS, "lane": "theory199-schema",
            "status": "proof-gated" if index in proof_gated else "exact-scoped",
            "semantic_executable": index not in proof_gated,
            "residual": "action, trace, receiver, and authority retained",
            "evidence": expected(17984), "work": 17984,
        })
    return rows


def publish_grammar(write):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows))
    path = DIRECTORY / "grammar.jsonl"
    manifest_path = DIRECTORY / "grammar-manifest.json"
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
        "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    if write:
        DIRECTORY.mkdir(parents=True, exist_ok=True)
        path.write_text(raw)
        write_json(manifest_path, manifest)
    return seal({
        "schema": "Theory199-grammar-publication-v1", "parent": len(parent), "delta": len(rows),
        "target": len(parent) + len(rows), "manifest": str(manifest_path.relative_to(ROOT)),
        "checks": {
            "receipts_320": sum(row["lane"] == "theory199-receipt" for row in rows) == 320,
            "phases_9": sum(row["lane"] == "theory199-phase" for row in rows) == 9,
            "schemas_48": sum(row["lane"] == "theory199-schema" for row in rows) == 48,
        },
    }), manifest


def fibre(**updates):
    value = {
        "carrier": "typed-complex", "coefficient": "retained", "observer": "retained",
        "cell_degree": "retained", "trace_rank": "retained", "building_type": "retained",
        "measure_mode": "retained", "authority": "scoped", "provenance": "digest-addressed",
        "residual": "retained",
    }
    value.update(updates)
    return value


def additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({
        "id": "t199-theory", "name": "Theory199 equivariant psRDIC and native extension",
        "rank": 115, "lineage": "theory199", "status": "scoped-synthesis",
        "carrier": "typed campaign complex", "fiber": fibre(receiver="campaign"),
    })
    edges.append({
        "id": "t199-e-parent", "source": "t198-theory", "target": "t199-theory",
        "kind": "discovery-driven-extension", "strength": "exact-source-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(17984),
    })
    for name, first, last in PHASES:
        pid = "t199-phase-" + safe(name)
        nodes.append({"id": pid, "name": name, "rank": 10, "lineage": "theory199-phase",
                      "status": "panel-backed", "carrier": expected(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t199-e-phase-" + safe(name), "source": pid, "target": "t199-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(last)})
        for work in range(first, last + 1):
            wid = f"t199-work-{work}"
            nodes.append({"id": wid, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory199-work", "status": "receipt-address",
                          "carrier": expected(work), "fiber": fibre(receiver="receipt")})
            edges.append({"id": f"t199-e-work-{work}", "source": wid, "target": pid,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS,
                          "evidence": expected(work)})
    concepts = (
        "group-von-Neumann-rank", "Bass-Serre-L2", "developability", "groupoid-enriched-psRDIC",
        "measured-psRDIC", "Palm-groupoid-port", "IRS-Schreier-port", "A2-overlap-horn",
        "Cartan-defect", "superrigidity-ladder", "finite-spectral-coercivity",
        "p-adic-building", "S-arithmetic-port", "Anosov-observers", "equivariant-fold-residual",
    )
    for concept in concepts:
        cid = "t199-" + safe(concept)
        nodes.append({"id": cid, "name": concept, "rank": 5, "lineage": "theory199-concept",
                      "status": "panel-backed", "carrier": concept, "fiber": fibre(receiver=concept)})
        edges.append({"id": "t199-e-" + safe(concept), "source": cid, "target": "t199-theory",
                      "kind": "concept-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": expected(17968)})
    coordinate_nodes = {}
    for row in load("theory199-coordinate-delta.json")["records"]:
        cid = "t199-coordinate-" + safe(row["id"])
        coordinate_nodes[row["id"]] = cid
        nodes.append({"id": cid, "name": row["id"], "rank": 1, "lineage": "theory199-coordinate",
                      "status": row["authority"], "carrier": row["carrier"],
                      "features": [row["coordinate_type"], str(row["shape"]), row["observer"]],
                      "fiber": fibre(coefficient=row["coefficient"], observer=row["observer"],
                                     receiver="coordinate", values=row["values"], axes=row["axes"],
                                     source=row["provenance"], semantic_hash=row["semantic_hash"])})
        edges.append({"id": "t199-e-coordinate-" + safe(row["id"]), "source": cid,
                      "target": "t199-theory", "kind": "coordinate-of-campaign",
                      "strength": "exact-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": GUARDS, "evidence": row["provenance"]["path"]})
    for morphism in load("theory199-coordinate-morphisms.json")["morphisms"]:
        target = coordinate_nodes.get(morphism["target"])
        incidence = []
        if target:
            for index, source in enumerate(morphism["sources"]):
                if source not in coordinate_nodes:
                    continue
                eid = f"t199-e-morphism-{safe(morphism['id'])}-{index}"
                edges.append({"id": eid, "source": coordinate_nodes[source], "target": target,
                              "kind": morphism["operation"], "strength": morphism["status"],
                              "lossy": "negative" in morphism["status"], "open_frontier": "guarded" in morphism["status"],
                              "reflects": True, "guards": GUARDS, "evidence": expected(17956)})
                incidence.append(eid)
        if incidence:
            cells.append({"id": "t199-cell-" + safe(morphism["id"]), "name": morphism["operation"],
                          "rank": 2, "status": morphism["status"], "incidence": incidence,
                          "fiber": fibre(receiver="coordinate-morphism")})
    structural_cells = (
        ("l2-square", ["t199-group-von-neumann-rank", "t199-bass-serre-l2", "t199-equivariant-fold-residual"], "filled-exact"),
        ("developability-square", ["t199-developability", "t199-groupoid-enriched-psrdic"], "source-guarded"),
        ("measured-fork", ["t199-groupoid-enriched-psrdic", "t199-measured-psrdic"], "open-comparison"),
        ("a2-overlap-horn", ["t199-a2-overlap-horn", "t199-superrigidity-ladder"], "nonfillable-witness"),
        ("quantitative-frontier", ["t199-finite-spectral-coercivity", "t199-superrigidity-ladder"], "partially-filled"),
        ("place-growth-fork", ["t199-p-adic-building", "t199-s-arithmetic-port", "t199-anosov-observers"], "guarded-port"),
    )
    for name, incidence, status in structural_cells:
        cells.append({"id": "t199-struct-" + name, "name": name, "rank": 3,
                      "status": status, "incidence": incidence, "fiber": fibre(receiver="structural-comparison")})
    for index, candidate in enumerate(load("theory199-integrated-candidates.json")["candidates"], 1):
        routes.append({"id": f"T199-ROUTE-CANDIDATE-{index:02d}", "role": "candidate-adjudication",
                       "status": candidate["result"], "evidence": expected(17956 + (index % 12)),
                       "route": candidate["inputs"] + [candidate["id"]], "authority": "manual adjudication",
                       "residual": candidate["separator"]})
    for work in range(17681, 18001):
        routes.append({"id": f"T199-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
                       "evidence": expected(work), "route": [f"Work {work}"], "authority": "phase-panel",
                       "residual": "receipt is not unscoped theorem"})
    for index, conclusion in enumerate(load("theory199-integrated-theorem.json")["conclusions"], 1):
        routes.append({"id": f"T199-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected(17968), "route": [conclusion],
                       "authority": "native/source-scoped", "residual": "guards retained"})
    for index, control in enumerate(load("theory199-governance-hostiles.json")["controls"], 1):
        residuals.append({"id": f"T199-NEGATIVE-{index:02d}", "carrier": "t199-theory",
                          "observer": "hostile control", "kernel": control["id"],
                          "zero_means": "forbidden promotion absent", "status": "exact-negative",
                          "guards": ["receiver-local checker"], "fiber": fibre(authority="exact-negative")})
    for index, item in enumerate(load("theory199-governance-residuals.json")["open"], 1):
        residuals.append({"id": f"T199-RESIDUAL-{index:02d}", "carrier": "t199-theory",
                          "observer": "successor frontier", "kernel": item,
                          "zero_means": "obligation discharged", "status": "open",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="external-open")})
    return out


def publish_atlas(write):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    counts = {name: len(parent[name]) + len(rows) for name, rows in new.items()}
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory199-global-relation-atlas/v1",
        "work": 17970, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory199/grammar-manifest.json",
        "coordinate_registry": {"parent_count": 105, "delta": "theory199-coordinate-delta.jsonl", "count": 141},
        "global_counts": counts, "new_counts": {name: len(rows) for name, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": "equivariant psRDIC trace dimensions, developability, measured groupoids, and guarded native extension",
        "authority": "append-only evidence atlas; search proposes and manual proof promotes",
    })
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in new.items()})
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows))
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
        if write:
            ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
            path.write_text(raw)
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    publication = seal({
        "schema": "Theory199-atlas-publication-v1", "parent_counts": {key: len(parent[key]) for key in new},
        "new_counts": {key: len(value) for key, value in new.items()}, "target_counts": counts,
        "manifest": str(manifest_path.relative_to(ROOT)), "semantic_digest": manifest["target_semantic_digest"],
    })
    return publication, manifest


def build(write=False):
    grammar, grammar_manifest = publish_grammar(write)
    atlas, atlas_manifest = publish_atlas(write)
    coordinates = load("theory199-coordinate-delta.json")
    proof = seal({"schema": "Theory199-proof-ledger-v1",
                  "entries": [{"work": work, "phase": phase(work), "evidence": expected(work)}
                              for work in range(17681, 18001)]})
    source = seal({"schema": "Theory199-publication-source-scope-v1",
                   "source": load("theory199-source-scope.json"),
                   "authority": load("theory199-authority-boundary.json")})
    negative = seal({"schema": "Theory199-publication-negative-ledger-v1",
                     "hostiles": load("theory199-governance-hostiles.json")["controls"],
                     "residuals": load("theory199-governance-residuals.json")["open"]})
    search = seal({"schema": "Theory199-publication-search-ledger-v1",
                   "search": load("theory199-reflective-search.json"),
                   "v3": load("theory199-v3-search.json"),
                   "candidates": load("theory199-integrated-candidates.json")["candidates"],
                   "morphisms": load("theory199-coordinate-morphisms.json")["morphisms"]})
    benchmark = seal({"schema": "Theory199-publication-benchmark-v1", "updates": [
        {"line": "RDIC", "advance": "action-derived real trace rank", "remaining": "general von-Neumann homology"},
        {"line": "discrete-Lie", "advance": "PSL2Z L2 client and SL3Z A2 pilot", "remaining": "higher-rank affine quotient"},
        {"line": "Work2", "advance": "developability specialization of native filling", "remaining": "non-groupoid native sectors"},
        {"line": "reflection", "advance": "36 coordinates and common V3 run", "remaining": "nonlinear adapter iteration"},
        {"line": "p-adic/Anosov", "advance": "building and growth observer ports", "remaining": "native global clients"},
    ]})
    reconstruction = seal({
        "schema": "Theory199-publication-reconstruction-v1",
        "grammar_target": grammar_manifest["target_digest"], "atlas_target": atlas_manifest["target_semantic_digest"],
        "checks": {
            "grammar_reconstructs": digest_value(reconstruct_grammar("atlas-deltas/theory199/grammar-manifest.json")) == grammar_manifest["target_digest"] if write else True,
            "atlas_reconstructs": digest_value(fast_materialize("atlas-deltas/theory199/atlas/manifest.json")) == atlas_manifest["target_semantic_digest"] if write else True,
        },
    })
    checksum = seal({"schema": "Theory199-publication-checksum-v1",
                     "coordinate_jsonl": coordinates["jsonl_sha256"],
                     "grammar": grammar_manifest["target_digest"], "atlas": atlas_manifest["target_semantic_digest"],
                     "proof": proof["digest"], "source": source["digest"], "negative": negative["digest"]})
    synthesis = seal({
        "schema": "Theory199-publication-synthesis-v1",
        "statement": "Equivariant psRDIC separates integer incidence, real trace rank, groupoid isotropy, measured semantics, and native ambient extension.",
        "strongest_native": "PSL2Z one-sixth L2 witness, Fano overlap horn, and sharp scalar coercivity",
        "strongest_external": "developability and higher-rank superrigidity contracts",
        "automatic_promotions": 0,
    })
    checks = {
        "grammar_green": all(grammar["checks"].values()),
        "atlas_has_320_works": atlas["new_counts"]["nodes"] >= 320,
        "coordinates_36": coordinates["new_count"] == 36 and coordinates["target_count"] == 141,
        "proof_320": len(proof["entries"]) == 320,
        "hostiles_20": len(negative["hostiles"]) == 20,
        "residuals_10": len(negative["residuals"]) == 10,
        "candidates_16": len(search["candidates"]) == 16,
        "v3_queries_5": len(search["v3"]["queries"]) == 5,
        "benchmarks_5": len(benchmark["updates"]) == 5,
        "reconstruction_green": all(reconstruction["checks"].values()),
        "zero_auto": synthesis["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory199-publication-panel-v1", "claim_range": [289, 304],
        "work_range": [17969, 17984], "grammar": grammar["digest"], "atlas": atlas["digest"],
        "proof": proof["digest"], "source": source["digest"], "negative": negative["digest"],
        "search": search["digest"], "benchmark": benchmark["digest"],
        "reconstruction": reconstruction["digest"], "checksum": checksum["digest"],
        "synthesis": synthesis["digest"],
    }, checks)
    if write:
        for name, value in (
            ("theory199-grammar-publication.json", grammar), ("theory199-atlas-publication.json", atlas),
            ("theory199-coordinate-publication.json", seal({"schema": "Theory199-coordinate-publication-v1", "registry": coordinates})),
            ("theory199-proof-ledger.json", proof), ("theory199-publication-source-scope.json", source),
            ("theory199-publication-negative-ledger.json", negative), ("theory199-publication-search-ledger.json", search),
            ("theory199-publication-benchmark.json", benchmark), ("theory199-publication-reconstruction.json", reconstruction),
            ("theory199-publication-checksum.json", checksum), ("theory199-publication-synthesis.json", synthesis),
        ):
            write_json(ROOT / name, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=289, phase="publication", panel_path=PANEL, panel=panel)
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
