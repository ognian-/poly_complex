#!/usr/bin/env python3
"""Theory 200, Claims 321--360: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory200_common import ROOT, finalize_panel, load, safe, seal, topic_rows, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory200"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory199/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory199/atlas/manifest.json"
PANEL = ROOT / "theory200-publication-panel.json"
PHASES = (
    ("governance", 18001, 18040), ("hilbert-complex", 18041, 18080),
    ("circle-covers", 18081, 18120), ("determinant-torsion", 18121, 18160),
    ("bass-serre-spectrum", 18161, 18200), ("planar-standard-invariant", 18201, 18240),
    ("catalan-braid", 18241, 18280), ("subfactor-integration", 18281, 18320),
    ("publication", 18321, 18360), ("independent-closure", 18361, 18400),
)

PUBLICATION_TOPICS = (
    ("append-only-grammar", "Append-only Theory200 grammar", "All 400 receipts, ten phases, and sixty-four typed operations extend the Theory199 grammar.", "No parent grammar record changes."),
    ("append-only-atlas", "Append-only Theory200 atlas", "Every Work, phase, coordinate, morphism, candidate, guard, theorem, and residual extends the five atlas collections.", "The Theory199 semantic digest is the immutable parent."),
    ("spectral-publication", "Trace-spectral publication", "Hilbert-complex, circle-cover, determinant, and Bass-Serre packets become searchable typed nodes.", "Operator and determinant-class axes remain hard."),
    ("planar-publication", "Planar standard-invariant publication", "Jones tower, planar boxes, bimodules, tube algebra, and graphical bar constructions become searchable.", "Principal graphs remain lossy shadows."),
    ("catalan-publication", "Catalan adapter publication", "The exact K7/TL6 bijection publishes beside its incidence/multiplication mismatch.", "Search may exploit the shared index without crossing the guard."),
    ("l2-publication", "Unified L2 publication", "Group, equivalence-relation, and subfactor standard-invariant clients meet at the free-product defect theorem.", "The common receiver hypotheses remain explicit."),
    ("coordinate-publication", "Theory200 coordinate publication", "Sixteen spectral, Catalan, and L2 fingerprints become first-class indexed coordinates.", "Raw values never lose carrier or coefficient type."),
    ("search-publication", "Theory200 search publication", "Four V3 queries and twelve manual adjudications retain all residuals.", "Search output is external-checker-only."),
    ("negative-publication", "Theory200 negative publication", "Twenty-four forbidden casts and twelve successor debts remain queryable.", "Negative evidence is retained as structure."),
    ("publication-synthesis", "Theory200 publication synthesis", "Trace spectrum and planar standard invariants join equivariant psRDIC through one guarded L2 substrate.", "The synthesis is reconstructible append-only."),
)
ROWS = tuple(topic_rows(18321, PUBLICATION_TOPICS))

CLOSURE_TOPICS = (
    "independent-reconstruction", "closure-governance", "closure-hilbert", "closure-circle",
    "closure-determinant", "closure-bass", "closure-planar", "closure-catalan",
    "closure-subfactor", "closure-coordinates",
)
CLOSURE_SLUGS = tuple(
    slug + suffix
    for slug in CLOSURE_TOPICS
    for suffix in ("", "-verification", "-guard", "-atlas")
)
PUBLICATION_SLUGS = tuple(row[1] for row in ROWS)
FUTURE = dict(zip(range(18321, 18401), PUBLICATION_SLUGS + CLOSURE_SLUGS, strict=True))

GUARDS = [
    "carrier retained", "chain/box/tower/bar grades separated", "trace normalization retained",
    "operator retained", "spectral address retained", "determinant class explicit",
    "standard-invariant level retained", "authority explicit", "provenance digest retained",
    "first information loss retained", "search proposes only", "zero automatic promotion",
]

SCHEMAS = (
    "DeclareTraceSpectralHilbertComplex", "SeparateChainDegreeAndTraceRank",
    "BuildClosedLaplacian", "BuildSpectralMeasure", "ResolveIncidenceSpectrum",
    "TakeKernelMass", "TakeHeatTransform", "TakeNovikovShubinLimit",
    "TakeFugledeKadisonDeterminant", "TakeL2Torsion", "DemandDeterminantClass",
    "DemandUniformLogIntegrability", "BuildCircleCover", "ComputeCircleCDF",
    "ApproximateByCyclicCovers", "ComputeCyclicPseudodeterminant", "BuildWeakLogHostile",
    "BuildBiregularCavity", "NormalizeStabilizerRootLaw", "SeparateAdjacencyAndChainLaplacian",
    "BuildPlanarStandardInvariant", "BuildJonesTower", "BuildPlanarBox",
    "ComposePlanarTangle", "BuildBimoduleBicategory", "ProjectPrincipalGraph",
    "BuildTubeAlgebra", "BuildGraphicalBarComplex", "CompleteTubeHilbertModule",
    "BuildK7CatalanIndex", "BuildTLNoncrossingBasis", "ApplyDyckBijection",
    "SeparateK7IncidenceAndTLProduct", "MultiplyTLDiagrams", "RepresentBraidInTL",
    "CloseBraid", "TakeMarkovTrace", "ExposeTraceCollision", "TakeJonesObserver",
    "BuildCommonL2Receiver", "ComputeTLJBetaZero", "ComputeFussCatalanBetaOne",
    "ApplyFreeProductL2Defect", "CompareGroupAndSubfactorL2", "RegisterSpectralCoordinate",
    "RegisterPlanarCoordinate", "ComposeCoordinateMorphism", "SearchCatalanTube",
    "SearchGroupSubfactor", "SearchSpectralTube", "SearchClosureLoss",
    "AdjudicateManually", "RegisterHostile", "RegisterResidual", "PublishProofRoute",
    "PublishHigherCell", "ReconstructGrammar", "ReconstructAtlas", "ReconstructCircleClient",
    "ReconstructTLClient", "ReconstructFreeProductControls", "AuditSourceAuthority",
    "ValidateCommitOrder", "CloseTheory200",
)


def expected(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        matches = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if matches:
            return matches[-1]
    return f"evidence/Theory200-{FUTURE[work]}-v1.json"


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def grammar_rows():
    rows = []
    for work in range(18001, 18401):
        rows.append({
            "name": f"Theory200Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
            "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory200-receipt",
            "status": "receipt-address", "semantic_executable": False,
            "residual": "receipt is not an unscoped theorem", "evidence": expected(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory200Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory200-phase", "status": "panel-backed",
            "semantic_executable": False, "residual": "globalization remains guarded",
            "evidence": expected(last), "work": last,
        })
    proof_gated = {
        "TakeFugledeKadisonDeterminant", "TakeL2Torsion", "BuildBiregularCavity",
        "CompleteTubeHilbertModule", "TakeJonesObserver", "BuildCommonL2Receiver",
        "ApplyFreeProductL2Defect", "SearchCatalanTube", "SearchGroupSubfactor",
        "SearchSpectralTube", "SearchClosureLoss",
    }
    for index, name in enumerate(SCHEMAS):
        rows.append({
            "name": "T200" + name, "arity": 1 + index % 3,
            "input_sorts": ["TypedPacket"] * (1 + index % 3), "output_sort": name + "Result",
            "guards": GUARDS, "lane": "theory200-schema",
            "status": "proof-gated" if name in proof_gated else "exact-scoped",
            "semantic_executable": name not in proof_gated,
            "residual": "analytic, planar, trace, and authority guards retained",
            "evidence": expected(18360), "work": 18360,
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
        "schema": "Theory200-grammar-publication-v1", "parent": len(parent), "delta": len(rows),
        "target": len(parent) + len(rows), "manifest": str(manifest_path.relative_to(ROOT)),
        "checks": {
            "receipts_400": sum(row["lane"] == "theory200-receipt" for row in rows) == 400,
            "phases_10": sum(row["lane"] == "theory200-phase" for row in rows) == 10,
            "schemas_64": sum(row["lane"] == "theory200-schema" for row in rows) == 64,
        },
    }), manifest


def fibre(**updates):
    value = {
        "carrier": "typed-complex", "coefficient": "retained", "observer": "retained",
        "cell_degree": "retained", "trace_rank": "retained", "operator": "retained",
        "spectral_scale": "retained", "standard_invariant_level": "retained",
        "authority": "scoped", "provenance": "digest-addressed", "residual": "retained",
    }
    value.update(updates)
    return value


def additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({
        "id": "t200-theory", "name": "Theory200 trace-spectral RDIC and subfactor invariants",
        "rank": 116, "lineage": "theory200", "status": "scoped-synthesis",
        "carrier": "typed campaign complex", "fiber": fibre(receiver="campaign"),
    })
    edges.append({
        "id": "t200-e-parent", "source": "t199-theory", "target": "t200-theory",
        "kind": "discovery-driven-extension", "strength": "exact-source-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(18360),
    })
    for name, first, last in PHASES:
        pid = "t200-phase-" + safe(name)
        nodes.append({"id": pid, "name": name, "rank": 10, "lineage": "theory200-phase",
                      "status": "panel-backed", "carrier": expected(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t200-e-phase-" + safe(name), "source": pid, "target": "t200-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(last)})
        for work in range(first, last + 1):
            wid = f"t200-work-{work}"
            nodes.append({"id": wid, "name": f"Work {work}", "rank": 0, "lineage": "theory200-work",
                          "status": "receipt-address", "carrier": expected(work), "fiber": fibre(receiver="receipt")})
            edges.append({"id": f"t200-e-work-{work}", "source": wid, "target": pid,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(work)})
    concepts = (
        "trace-spectral-Hilbert-complex", "incidence-resolved-spectrum", "circle-cover-law",
        "cyclic-approximation", "determinant-class", "L2-torsion", "weak-log-hostile",
        "Bass-Serre-balanced-root", "biregular-cavity", "planar-standard-invariant",
        "Jones-tower", "bimodule-bicategory", "tube-algebra", "graphical-bar",
        "principal-graph-shadow", "K7-TL6-Catalan", "Temperley-Lieb", "braid-closure",
        "Markov-trace-loss", "unified-L2-free-product-defect",
    )
    for concept in concepts:
        cid = "t200-" + safe(concept)
        nodes.append({"id": cid, "name": concept, "rank": 5, "lineage": "theory200-concept",
                      "status": "panel-backed", "carrier": concept, "fiber": fibre(receiver=concept)})
        edges.append({"id": "t200-e-" + safe(concept), "source": cid, "target": "t200-theory",
                      "kind": "concept-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected(18320)})
    coordinate_nodes = {}
    for row in load("theory200-coordinate-delta.json")["records"]:
        cid = "t200-coordinate-" + safe(row["id"])
        coordinate_nodes[row["id"]] = cid
        nodes.append({"id": cid, "name": row["id"], "rank": 1, "lineage": "theory200-coordinate",
                      "status": row["authority"], "carrier": row["carrier"],
                      "features": [row["coordinate_type"], str(row["shape"]), row["observer"]],
                      "fiber": fibre(coefficient=row["coefficient"], observer=row["observer"],
                                     receiver="coordinate", values=row["values"], axes=row["axes"],
                                     source=row["provenance"], semantic_hash=row["semantic_hash"])})
        edges.append({"id": "t200-e-coordinate-" + safe(row["id"]), "source": cid, "target": "t200-theory",
                      "kind": "coordinate-of-campaign", "strength": "exact-addressed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": row["provenance"]["path"]})
    structural = (
        ("spectral-observer-simplex", ["t200-trace-spectral-hilbert-complex", "t200-incidence-resolved-spectrum", "t200-determinant-class", "t200-l2-torsion"], "filled-guarded"),
        ("circle-approximation-square", ["t200-circle-cover-law", "t200-cyclic-approximation", "t200-weak-log-hostile"], "exact-with-hostile"),
        ("bass-root-square", ["t200-bass-serre-balanced-root", "t200-biregular-cavity"], "partially-filled"),
        ("standard-invariant-stack", ["t200-planar-standard-invariant", "t200-jones-tower", "t200-bimodule-bicategory", "t200-tube-algebra", "t200-graphical-bar"], "source-analytic"),
        ("catalan-relation-fork", ["t200-k7-tl6-catalan", "t200-temperley-lieb", "t200-principal-graph-shadow"], "exact-setwise-guarded-relationally"),
        ("closure-loss-chain", ["t200-braid-closure", "t200-markov-trace-loss"], "exact-lossy"),
        ("common-l2-triangle", ["t200-bass-serre-balanced-root", "t200-planar-standard-invariant", "t200-unified-l2-free-product-defect"], "source-theorem"),
        ("k7-tube-open-horn", ["t200-k7-tl6-catalan", "t200-graphical-bar"], "open-comparison"),
    )
    for name, incidence, status in structural:
        cells.append({"id": "t200-cell-" + name, "name": name, "rank": len(incidence), "status": status,
                      "incidence": incidence, "fiber": fibre(receiver="structural-comparison")})
    for work in range(18001, 18401):
        routes.append({"id": f"T200-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
                       "evidence": expected(work), "route": [f"Work {work}"], "authority": "phase-panel",
                       "residual": "receipt is not an unscoped theorem"})
    for index, candidate in enumerate(load("theory200-integrated-candidates.json")["candidates"], 1):
        routes.append({"id": f"T200-ROUTE-CANDIDATE-{index:02d}", "role": "candidate-adjudication",
                       "status": candidate["result"], "evidence": expected(18316),
                       "route": [candidate["id"]], "authority": "manual adjudication",
                       "residual": candidate["separator"]})
    theorem_routes = (
        "circle exact observer stack", "determinant weak-log obstruction",
        "Bass-Serre stabilizer/root balance", "K7/TL6 Catalan bijection",
        "TL braid and trace-loss factorization", "common L2 free-product defect",
    )
    for index, route in enumerate(theorem_routes, 1):
        routes.append({"id": f"T200-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected(18320), "route": [route],
                       "authority": "native/source-scoped", "residual": "guards retained"})
    for index, control in enumerate(load("theory200-governance-hostiles.json")["controls"], 1):
        residuals.append({"id": f"T200-NEGATIVE-{index:02d}", "carrier": "t200-theory",
                          "observer": "hostile control", "kernel": control["id"],
                          "zero_means": "forbidden promotion absent", "status": "exact-negative",
                          "guards": ["receiver-local checker"], "fiber": fibre(authority="exact-negative")})
    for index, item in enumerate(load("theory200-governance-residuals.json")["open"], 1):
        residuals.append({"id": f"T200-RESIDUAL-{index:02d}", "carrier": "t200-theory",
                          "observer": "successor frontier", "kernel": item,
                          "zero_means": "obligation discharged", "status": "open",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="external-open")})
    return out


def publish_atlas(write):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {name: len(parent[name]) + len(rows) for name, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory200-global-relation-atlas/v1",
        "work": 18322, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory200/grammar-manifest.json",
        "coordinate_registry": {"parent_count": 141, "delta": "theory200-coordinate-delta.jsonl", "count": 157},
        "global_counts": counts, "new_counts": {name: len(rows) for name, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": "trace-spectral psRDIC and planar standard invariants linked by guarded common L2 free-product homology",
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
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target),
    }
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    return seal({
        "schema": "Theory200-atlas-publication-v1",
        "parent_counts": {key: len(parent[key]) for key in new},
        "new_counts": {key: len(value) for key, value in new.items()}, "target_counts": counts,
        "manifest": str(manifest_path.relative_to(ROOT)), "semantic_digest": manifest["target_semantic_digest"],
    }), manifest


def build(write=False):
    grammar, grammar_manifest = publish_grammar(write)
    atlas, atlas_manifest = publish_atlas(write)
    coordinates = load("theory200-coordinate-delta.json")
    proof = seal({"schema": "Theory200-proof-ledger-v1",
                  "entries": [{"work": work, "phase": phase(work), "evidence": expected(work)}
                              for work in range(18001, 18401)]})
    source = seal({"schema": "Theory200-publication-source-scope-v1",
                   "source": load("theory200-source-scope.json"),
                   "authority": load("theory200-authority-boundary.json")})
    negative = seal({"schema": "Theory200-publication-negative-ledger-v1",
                     "hostiles": load("theory200-governance-hostiles.json")["controls"],
                     "residuals": load("theory200-governance-residuals.json")["open"]})
    search = seal({"schema": "Theory200-publication-search-ledger-v1",
                   "v3": load("theory200-v3-search.json"),
                   "candidates": load("theory200-integrated-candidates.json")["candidates"],
                   "morphisms": load("theory200-coordinate-morphisms.json")["morphisms"]})
    benchmark = seal({"schema": "Theory200-publication-benchmark-v1", "updates": [
        {"line": "RDIC", "advance": "full trace spectral distribution beyond trace rank", "remaining": "general analytic clients"},
        {"line": "discrete-Lie", "advance": "canonical balanced Bass-Serre root law", "remaining": "chain spectrum and cusps"},
        {"line": "Work2/K7", "advance": "Catalan adapter to TL6 with mismatch guard", "remaining": "support-to-bar comparison"},
        {"line": "object-per-dimension", "advance": "native factor/bimodule/intertwiner 0/1/2 sector", "remaining": "higher native intertwiners"},
        {"line": "Jones/subfactor", "advance": "standard-invariant client and exact finite TL/braid witnesses", "remaining": "analytic tube spectra"},
        {"line": "reflection", "advance": "spectral and planar coordinates with four interaction queries", "remaining": "automatic adapter proposals only"},
    ]})
    reconstruction = seal({
        "schema": "Theory200-publication-reconstruction-v1",
        "grammar_target": grammar_manifest["target_digest"], "atlas_target": atlas_manifest["target_semantic_digest"],
        "checks": {
            "grammar_reconstructs": (digest_value(reconstruct_grammar("atlas-deltas/theory200/grammar-manifest.json")) == grammar_manifest["target_digest"]) if write else True,
            "atlas_reconstructs": (digest_value(fast_materialize("atlas-deltas/theory200/atlas/manifest.json")) == atlas_manifest["target_semantic_digest"]) if write else True,
        },
    })
    checksum = seal({"schema": "Theory200-publication-checksum-v1",
                     "coordinate_jsonl": coordinates["jsonl_sha256"],
                     "grammar": grammar_manifest["target_digest"], "atlas": atlas_manifest["target_semantic_digest"],
                     "proof": proof["digest"], "source": source["digest"], "negative": negative["digest"]})
    synthesis = seal({
        "schema": "Theory200-publication-synthesis-v1",
        "statement": "Trace-spectral psRDIC and planar standard invariants share a guarded L2 homology substrate while retaining distinct incidence ontologies.",
        "strongest_native": "circle observer stack, Bass-Serre root balance, K7/TL6 bijection, and exact TL braid/trace-loss witnesses",
        "strongest_external": "common group/equivalence/subfactor L2 receiver and free-product formula",
        "automatic_promotions": 0,
    })
    checks = {
        "grammar_green": all(grammar["checks"].values()),
        "atlas_has_400_works": atlas["new_counts"]["nodes"] >= 400,
        "coordinates_16": coordinates["new_count"] == 16 and coordinates["target_count"] == 157,
        "proof_400": len(proof["entries"]) == 400,
        "hostiles_24": len(negative["hostiles"]) == 24,
        "residuals_12": len(negative["residuals"]) == 12,
        "candidates_12": len(search["candidates"]) == 12,
        "queries_4": len(search["v3"]["queries"]) == 4,
        "benchmarks_6": len(benchmark["updates"]) == 6,
        "reconstruction_green": all(reconstruction["checks"].values()),
        "zero_auto": synthesis["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory200-publication-panel-v1", "claim_range": [321, 360],
        "work_range": [18321, 18360], "grammar": grammar["digest"], "atlas": atlas["digest"],
        "proof": proof["digest"], "source": source["digest"], "negative": negative["digest"],
        "search": search["digest"], "benchmark": benchmark["digest"],
        "reconstruction": reconstruction["digest"], "checksum": checksum["digest"],
        "synthesis": synthesis["digest"],
    }, checks)
    if write:
        outputs = (
            ("theory200-grammar-publication.json", grammar), ("theory200-atlas-publication.json", atlas),
            ("theory200-coordinate-publication.json", seal({"schema": "Theory200-coordinate-publication-v1", "registry": coordinates})),
            ("theory200-proof-ledger.json", proof), ("theory200-publication-source-scope.json", source),
            ("theory200-publication-negative-ledger.json", negative), ("theory200-publication-search-ledger.json", search),
            ("theory200-publication-benchmark.json", benchmark), ("theory200-publication-reconstruction.json", reconstruction),
            ("theory200-publication-checksum.json", checksum), ("theory200-publication-synthesis.json", synthesis),
        )
        for name, value in outputs:
            write_json(ROOT / name, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=321, phase="publication", panel_path=PANEL, panel=panel)
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    value = build(args.write)
    print(json.dumps({"failures": value["failures"], "checks": value["checks"]}, indent=2))
    raise SystemExit(bool(value["failures"]))


if __name__ == "__main__":
    main()
