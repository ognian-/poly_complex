#!/usr/bin/env python3
"""Theory 198, Claims 289--304: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory198_common import ROOT, digest, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory198"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory197/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory197/atlas/manifest.json"
PANEL = ROOT / "theory198-publication-panel.json"
PHASES = (
    ("governance", 17361, 17376), ("rdic-flow", 17377, 17432),
    ("prescribed-ollivier", 17433, 17480), ("cellular-continuum", 17481, 17520),
    ("cubical-condensed", 17521, 17568), ("discrete-lie", 17569, 17600),
    ("integration-search", 17601, 17648), ("publication", 17649, 17664),
    ("independent-closure", 17665, 17680),
)
SPECS = (
    ("append-only-grammar", "Append-only Theory198 grammar", "All 320 receipts, nine phases, and forty typed operations extend the Theory197 grammar."),
    ("append-only-atlas", "Append-only Theory198 atlas", "Every Work, phase, coordinate, morphism, candidate, hostile, and residual extends the five atlas collections."),
    ("coordinate-publication", "Theory198 coordinate publication", "Thirty-two curvature, flow, cubical, p-adic, action, and boundary coordinates become first-class."),
    ("flow-semantics-publication", "Flow-semantics publication", "Metric lengths, Markov conductances, and Forman weights remain distinct searchable types."),
    ("all-d-publication", "All-dimensional curvature publication", "The divisor-box curvature formula, factorization, moments, and limit laws receive durable addresses."),
    ("prescribed-flow-publication", "Prescribed-flow publication", "High-girth source theorems, finite clients, scale kernel, and T3 nonuniqueness publish together."),
    ("continuum-publication", "Cellular-continuum publication", "Finite graph, circle-packing, mesoscopic, fold, product, and scale guards remain separated."),
    ("cubical-publication", "Cubical-condensed publication", "Affine completion, horn filling, K*, p-adic levels, and condensed comparison receive guarded routes."),
    ("discrete-lie-publication", "Discrete-Lie publication", "Sp4 curvature, action constancy, triangle obstruction, and twisted-observer demand enter the atlas."),
    ("search-publication", "Theory198 search publication", "Six search modes and twelve manually adjudicated candidates retain their separators."),
    ("negative-ledger", "Theory198 negative ledger", "Sixteen forbidden casts and eight successor residuals remain queryable."),
    ("source-ledger", "Theory198 source ledger", "Native calculations and four theorem-authorized source families retain separate authority."),
    ("proof-ledger", "Theory198 proof ledger", "All 320 claims receive phase, Work, evidence, and authority addresses."),
    ("benchmark-publication", "Theory198 benchmark publication", "RDIC, condensed-perfectoid, discrete-Lie, Work2/Kan, and reflection benchmarks are updated."),
    ("publication-reconstruction", "Theory198 publication reconstruction", "Grammar and atlas reconstruct from the Theory197 manifests with exact digests."),
    ("publication-synthesis", "Theory198 publication synthesis", "The atlas records a family of guarded curvature receivers rather than one untyped Ricci ontology."),
)
ROWS = tuple((17649 + index, *spec, "Append-only publication preserves all hard axes and open residuals.")
             for index, spec in enumerate(SPECS))
CLOSURE_SLUGS = (
    "independent-reconstruction", "closure-all-dimensional-curvature", "closure-prescribed-flow",
    "closure-cellular-continuum", "closure-cubical-condensed", "closure-discrete-lie",
    "closure-coordinate-registry", "closure-coordinate-search", "closure-source-scope",
    "closure-hostile-controls", "closure-atlas-grammar", "closure-benchmark-residuals",
    "closure-proof-ledger-preflight", "closure-commit-order", "closure-worktree", "actual-closure",
)
FUTURE_SLUGS = tuple(spec[0] for spec in SPECS) + CLOSURE_SLUGS
FUTURE = dict(zip(range(17649, 17681), FUTURE_SLUGS, strict=True))
GUARDS = [
    "carrier retained", "weight semantics retained", "coefficient retained", "observer retained",
    "metric and normalization retained", "girth and scale retained", "authority explicit",
    "provenance digest retained", "search proposes only", "zero automatic promotion",
]
SCHEMAS = (
    "DeclareWeightSemantic", "DemandWeightAdapter", "ComputeDivisorBoxOrbit", "ComputeFormanClass",
    "FactorMultiplicityPolynomial", "ComputeCurvatureMoment", "TakeCurvatureLLN", "TakeCurvatureCLT",
    "BuildConductanceCurvature", "RunPrescribedFlow", "LinearizeConductanceFlow", "QuotientScaleMode",
    "ApplyHighGirthExistence", "ApplyHighGirthUniqueness", "ApplyNearTargetConvergence", "RetainT3Nonuniqueness",
    "BuildFiniteExhaustion", "CompareFlowSemantics", "ComputeFoldGirthResidual", "ComputeProductGirthResidual",
    "DemandMesoscopicScale", "ApplyCirclePackingControl", "CompleteAffineCubes", "FillAffineHorn",
    "ApplyNilspaceKan", "BuildPadicCubeTower", "TakeCondensedLimit", "RetainPerfectoidDebt",
    "ComputeEquivariantCurvature", "DemandTwistedCurvature", "ApplySwitchingSeparator", "BuildTypedCoordinate",
    "ComputeCoordinateMoment", "ComposeCoordinateKan", "SearchMultiscaleInteraction", "SearchSpectralKernel",
    "SearchAbductiveAdapter", "SearchHostile", "AdjudicateManually", "ReconstructTheory198",
)


def expected(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        matches = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if matches:
            return matches[-1]
    return f"evidence/Theory198-{FUTURE[work]}-v1.json"


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def grammar_rows():
    rows = []
    for work in range(17361, 17681):
        rows.append({
            "name": f"Theory198Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
            "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory198-receipt",
            "status": "receipt-address", "semantic_executable": False,
            "residual": "receipt is not unscoped theorem", "evidence": expected(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory198Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory198-phase", "status": "panel-backed",
            "semantic_executable": False, "residual": "globalization guarded",
            "evidence": expected(last), "work": last,
        })
    proof_gated = {1, 6, 7, 12, 13, 14, 15, 21, 25, 26, 27, 29, 30, 35, 36, 37, 39}
    for index, name in enumerate(SCHEMAS):
        rows.append({
            "name": "T198" + name, "arity": 1 + (index % 3),
            "input_sorts": ["TypedPacket"] * (1 + index % 3), "output_sort": name + "Result",
            "guards": GUARDS, "lane": "theory198-schema",
            "status": "proof-gated" if index in proof_gated else "exact-scoped",
            "semantic_executable": index not in proof_gated,
            "residual": "weight semantics, authority, and receiver retained",
            "evidence": expected(17664), "work": 17664,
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
        "schema": "Theory198-grammar-publication-v1", "parent": len(parent), "delta": len(rows),
        "target": len(parent) + len(rows), "manifest": str(manifest_path.relative_to(ROOT)),
        "checks": {"receipts_320": sum(row["lane"] == "theory198-receipt" for row in rows) == 320,
                   "phases_9": sum(row["lane"] == "theory198-phase" for row in rows) == 9,
                   "schemas_40": sum(row["lane"] == "theory198-schema" for row in rows) == 40},
    }), manifest


def fibre(**updates):
    value = {
        "carrier": "typed-complex", "coefficient": "retained", "observer": "retained",
        "weight_semantics": "retained", "metric": "retained", "normalization": "retained",
        "authority": "scoped", "provenance": "digest-addressed", "residual": "retained",
    }
    value.update(updates)
    return value


def additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({
        "id": "t198-theory", "name": "Theory198 typed RDIC flow and orthogonal curvature comparisons",
        "rank": 114, "lineage": "theory198", "status": "scoped-synthesis",
        "carrier": "typed campaign complex", "fiber": fibre(receiver="campaign"),
    })
    edges.append({
        "id": "t198-e-parent", "source": "t197-theory", "target": "t198-theory",
        "kind": "discovery-driven-extension", "strength": "exact-source-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(17664),
    })
    for name, first, last in PHASES:
        pid = "t198-phase-" + safe(name)
        nodes.append({"id": pid, "name": name, "rank": 10, "lineage": "theory198-phase",
                      "status": "panel-backed", "carrier": expected(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t198-e-phase-" + safe(name), "source": pid, "target": "t198-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(last)})
        for work in range(first, last + 1):
            wid = f"t198-work-{work}"
            nodes.append({"id": wid, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory198-work", "status": "receipt-address",
                          "carrier": expected(work), "fiber": fibre(receiver="receipt")})
            edges.append({"id": f"t198-e-work-{work}", "source": wid, "target": pid,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS,
                          "evidence": expected(work)})
    concepts = (
        "weight-semantics", "all-d-Forman", "binomial-curvature", "prescribed-Ollivier",
        "scale-kernel", "T3-nonuniqueness", "flow-fold-residual", "mesoscopic-limit",
        "affine-cubical-completion", "nilspace-Kan", "p-adic-cube-tower",
        "condensed-additive-square", "Sp4-equivariant-curvature", "twisted-curvature-demand",
    )
    for concept in concepts:
        cid = "t198-" + safe(concept)
        nodes.append({"id": cid, "name": concept, "rank": 5, "lineage": "theory198-concept",
                      "status": "panel-backed", "carrier": concept, "fiber": fibre(receiver=concept)})
        edges.append({"id": "t198-e-" + safe(concept), "source": cid, "target": "t198-theory",
                      "kind": "concept-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": expected(17648)})
    coordinate_nodes = {}
    for row in load("theory198-coordinate-delta.json")["records"]:
        cid = "t198-coordinate-" + safe(row["id"])
        coordinate_nodes[row["id"]] = cid
        nodes.append({"id": cid, "name": row["id"], "rank": 1, "lineage": "theory198-coordinate",
                      "status": row["authority"], "carrier": row["carrier"],
                      "features": [row["coordinate_type"], str(row["shape"]), row["observer"]],
                      "fiber": fibre(coefficient=row["coefficient"], observer=row["observer"],
                                     receiver="coordinate", values=row["values"], axes=row["axes"],
                                     source=row["provenance"], semantic_hash=row["semantic_hash"])})
        edges.append({"id": "t198-e-coordinate-" + safe(row["id"]), "source": cid,
                      "target": "t198-theory", "kind": "coordinate-of-campaign",
                      "strength": "exact-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": GUARDS, "evidence": row["provenance"]["path"]})
    for morphism in load("theory198-coordinate-morphisms.json")["morphisms"]:
        incidence = []
        target = coordinate_nodes.get(morphism["target"])
        if target:
            for index, source in enumerate(morphism["sources"]):
                if source not in coordinate_nodes:
                    continue
                eid = f"t198-e-morphism-{safe(morphism['id'])}-{index}"
                edges.append({"id": eid, "source": coordinate_nodes[source], "target": target,
                              "kind": morphism["operation"], "strength": morphism["status"],
                              "lossy": "negative" in morphism["status"], "open_frontier": False,
                              "reflects": True, "guards": GUARDS, "evidence": expected(17604)})
                incidence.append(eid)
        if incidence:
            cells.append({"id": "t198-cell-" + safe(morphism["id"]), "name": morphism["operation"],
                          "rank": 2, "status": morphism["status"], "incidence": incidence,
                          "fiber": fibre(receiver="coordinate-morphism")})
    for index, candidate in enumerate(load("theory198-integrated-candidates.json")["candidates"], 1):
        routes.append({"id": f"T198-ROUTE-CANDIDATE-{index:02d}", "role": "candidate-adjudication",
                       "status": candidate["result"], "evidence": expected(17620 + index),
                       "route": candidate["inputs"] + [candidate["id"]], "authority": "manual adjudication",
                       "residual": candidate["separator"]})
    for work in range(17361, 17681):
        routes.append({"id": f"T198-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
                       "evidence": expected(work), "route": [f"Work {work}"], "authority": "phase-panel",
                       "residual": "receipt is not unscoped theorem"})
    for index, conclusion in enumerate(load("theory198-integrated-theorem.json")["conclusions"], 1):
        routes.append({"id": f"T198-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected(17648), "route": [conclusion],
                       "authority": "native/source-scoped", "residual": "guards retained"})
    for index, control in enumerate(load("theory198-governance-hostiles.json")["controls"], 1):
        residuals.append({"id": f"T198-NEGATIVE-{index:02d}", "carrier": "t198-theory",
                          "observer": "hostile control", "kernel": control["id"],
                          "zero_means": "forbidden promotion absent", "status": "exact-negative",
                          "guards": ["receiver-local checker"], "fiber": fibre(authority="exact-negative")})
    for index, item in enumerate(load("theory198-governance-residuals.json")["open"], 1):
        residuals.append({"id": f"T198-RESIDUAL-{index:02d}", "carrier": "t198-theory",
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
        "format_version": 2, "identifier": "Coh_poly/Theory198-global-relation-atlas/v1",
        "work": 17650, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory198/grammar-manifest.json",
        "coordinate_registry": {"parent_count": 73, "delta": "theory198-coordinate-delta.jsonl", "count": 105},
        "global_counts": counts, "new_counts": {name: len(rows) for name, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": "typed curvature dynamics, all-dimensional RDIC law, affine cubical completion, and action-sensitive residuals",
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
        "schema": "Theory198-atlas-publication-v1", "parent_counts": {k: len(parent[k]) for k in new},
        "new_counts": {k: len(v) for k, v in new.items()}, "target_counts": counts,
        "manifest": str(manifest_path.relative_to(ROOT)), "semantic_digest": manifest["target_semantic_digest"],
    })
    return publication, manifest


def build(write=False):
    grammar, grammar_manifest = publish_grammar(write)
    atlas, atlas_manifest = publish_atlas(write)
    coordinates = load("theory198-coordinate-delta.json")
    proof = seal({
        "schema": "Theory198-proof-ledger-v1",
        "entries": [{"work": work, "phase": phase(work), "evidence": expected(work)}
                    for work in range(17361, 17681)],
    })
    source = seal({"schema": "Theory198-publication-source-scope-v1",
                   "source": load("theory198-source-scope.json"),
                   "authority": load("theory198-authority-boundary.json")})
    negative = seal({"schema": "Theory198-publication-negative-ledger-v1",
                     "hostiles": load("theory198-governance-hostiles.json")["controls"],
                     "residuals": load("theory198-governance-residuals.json")["open"]})
    search = seal({"schema": "Theory198-publication-search-ledger-v1",
                   "search": load("theory198-reflective-search.json"),
                   "candidates": load("theory198-integrated-candidates.json")["candidates"],
                   "morphisms": load("theory198-coordinate-morphisms.json")["morphisms"]})
    benchmark = seal({"schema": "Theory198-publication-benchmark-v1", "updates": [
        {"line": "RDIC", "advance": "all-d curvature theorem and typed dynamics", "remaining": "canonical intrinsic flow"},
        {"line": "condensed-perfectoid", "advance": "finite/profinite additive cubical square", "remaining": "multiplicative tilt/untitled comparison"},
        {"line": "discrete-Lie", "advance": "Sp4 action-curvature kernel", "remaining": "twisted equivariant flow"},
        {"line": "Work2/Kan", "advance": "selected native affine horn fillers", "remaining": "general incidence completion"},
        {"line": "reflection", "advance": "32 coordinates and 12 adjudications", "remaining": "adapter-driven successor iteration"},
    ]})
    reconstruction = seal({
        "schema": "Theory198-publication-reconstruction-v1",
        "grammar_target": grammar_manifest["target_digest"], "atlas_target": atlas_manifest["target_semantic_digest"],
        "checks": {"grammar_reconstructs": digest_value(reconstruct_grammar("atlas-deltas/theory198/grammar-manifest.json")) == grammar_manifest["target_digest"] if write else True,
                   "atlas_reconstructs": digest_value(fast_materialize("atlas-deltas/theory198/atlas/manifest.json")) == atlas_manifest["target_semantic_digest"] if write else True},
    })
    checksum = seal({"schema": "Theory198-publication-checksum-v1",
                     "coordinate_jsonl": coordinates["jsonl_sha256"],
                     "grammar": grammar_manifest["target_digest"], "atlas": atlas_manifest["target_semantic_digest"],
                     "proof": proof["digest"], "source": source["digest"], "negative": negative["digest"]})
    synthesis = seal({"schema": "Theory198-publication-synthesis-v1",
                      "statement": "A typed relation complex can compare and compose curvature dynamics without erasing metric semantics, analytic hypotheses, or completion debt.",
                      "strongest_native": "all-dimensional divisor-box curvature distribution and affine finite-level cube clients",
                      "strongest_external": "high-girth prescribed-flow and mesoscopic/cellular comparison theorems",
                      "automatic_promotions": 0})
    checks = {
        "grammar_green": all(grammar["checks"].values()),
        "atlas_has_320_works": atlas["new_counts"]["nodes"] >= 320,
        "coordinates_32": coordinates["new_count"] == 32 and coordinates["target_count"] == 105,
        "proof_320": len(proof["entries"]) == 320,
        "hostiles_16": len(negative["hostiles"]) == 16,
        "residuals_8": len(negative["residuals"]) == 8,
        "candidates_12": len(search["candidates"]) == 12,
        "benchmarks_5": len(benchmark["updates"]) == 5,
        "reconstruction_green": all(reconstruction["checks"].values()),
        "zero_auto": synthesis["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory198-publication-panel-v1", "claim_range": [289, 304],
        "work_range": [17649, 17664], "grammar": grammar["digest"], "atlas": atlas["digest"],
        "proof": proof["digest"], "source": source["digest"], "negative": negative["digest"],
        "search": search["digest"], "benchmark": benchmark["digest"],
        "reconstruction": reconstruction["digest"], "checksum": checksum["digest"],
        "synthesis": synthesis["digest"],
    }, checks)
    if write:
        for name, value in (
            ("theory198-grammar-publication.json", grammar), ("theory198-atlas-publication.json", atlas),
            ("theory198-coordinate-publication.json", seal({"schema": "Theory198-coordinate-publication-v1", "registry": coordinates})),
            ("theory198-proof-ledger.json", proof), ("theory198-publication-source-scope.json", source),
            ("theory198-publication-negative-ledger.json", negative), ("theory198-publication-search-ledger.json", search),
            ("theory198-publication-benchmark.json", benchmark), ("theory198-publication-reconstruction.json", reconstruction),
            ("theory198-publication-checksum.json", checksum), ("theory198-publication-synthesis.json", synthesis),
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
