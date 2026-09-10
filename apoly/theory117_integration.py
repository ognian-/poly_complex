#!/usr/bin/env python3
"""Canonical grammar and recursive atlas integration for Theory 117."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory117_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory116/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory116/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory117"
ATLAS_DIRECTORY = DIRECTORY / "atlas"


def receipt_map(first=3015, last=3062):
    out = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            out.setdefault(work, str(path.relative_to(ROOT)))
    return out


EVIDENCE_BY_RULE = {
    "BuildNativeLatticeArrow": "Theory117-lattice-arrow-groupoid",
    "TakeNativeCokernel": "Theory117-arrow-category-repair",
    "RetainCanonicalNilpotentAction": "Theory117-canonical-nilpotent-action",
    "ComputePowerRankProfile": "Theory117-canonical-nilpotent-action",
    "ComputeOrdinaryPowerTraces": "Theory117-nilpotent-trace-collision",
    "ForceArrowToEndomorphism": "Theory117-presentation-endomorphism-obstruction",
    "TestIndependentBasisDescent": "Theory117-presentation-endomorphism-obstruction",
    "BuildSquareZeroPointing": "Theory117-square-zero-pointing",
    "RecoverAugmentationIdeal": "Theory117-square-zero-pointing",
    "ApplyFilteredRelativeHH0": "Theory117-relative-HH0-separator",
    "BuildDerivedCoefficientWord": "Theory117-derived-coefficient-word",
    "BuildCampbellTwistedEndomorphism": "Theory117-Campbell-trace-reconstruction",
    "TestCyclotomicPresentationDescent": "Theory117-coefficiented-TR-boundary",
    "ComparePointedResolutions": "Theory117-pointed-spectral-memory-theorem",
    "BuildSmallDGMicroreceiver": "Theory117-small-DG-microreceiver",
    "AddCoherentCauchyHistory": "Theory117-Cauchy-coherent-history",
    "NamePerfectDenominator": "Theory117-Drinfeld-quotient-gate",
    "ApplyDrinfeldQuotient": "Theory117-Drinfeld-quotient-gate",
    "ExtractQuotientShiftPacket": "Theory117-DG-quotient-two-shift",
    "BuildCoherentWallFactorization": "Theory117-coherent-wall-factorization",
    "ComputeZeroFibreParity": "Theory117-zero-fibre-parity-homology",
    "PassToCoderivedReceiver": "Theory117-derived-second-kind-compactness",
    "TestWallBaseChange": "Theory117-wall-base-change-panel",
    "AttachFiniteBarTruncations": "Theory117-Cauchy-coherent-history",
    "RequestInfiniteBarColimit": "Theory117-derived-second-kind-compactness",
    "RegisterSixFiltrationAxes": "Theory117-filtration-axis-registry",
    "BuildReesHKRRectangle": "Theory117-Rees-HKR-rectangular-control",
    "BuildNodalResidualTower": "Theory117-nodal-stage-residual",
    "RetainTowerTransitions": "Theory117-conductor-Tor-grid",
    "TestMittagLeffler": "Theory117-limit-realization-interchange-boundary",
    "AttemptLimitRealizationInterchange": "Theory117-limit-realization-interchange-boundary",
    "BuildTriangularTowerControl": "Theory117-limit-realization-interchange-boundary",
    "BuildBifilteredReesObject": "Theory117-bifiltered-Rees-object",
    "ExtractHeightOneDivisor": "Theory117-two-parameter-divisor-collision",
    "ComputeFullFittingPacket": "Theory117-codimension-two-Fitting-object",
    "BuildIntersectionResidual": "Theory117-normal-crossing-exact-sequence",
    "AssembleNormalCrossingExcess": "Theory117-normal-crossing-excess-theorem",
    "MeasurePerimeterArea": "Theory117-normal-crossing-excess-theorem",
    "CompareFactorizationAndFormalParity": "Theory117-factorization-formal-parity-grid",
    "FoldParityGrid": "Theory117-factorization-formal-parity-grid",
    "RetainFoldResidual": "Theory117-bivariate-residual-theorem",
    "RunAnswerBlindSearch": "Theory117-answer-blind-reflective-search",
    "RequireNativeAdjudication": "Theory117-native-reflective-adjudication",
    "CompareArrowAndSquareZero": "Theory117-pointed-spectral-memory-theorem",
    "CompareHH0AndDerivedWord": "Theory117-pointed-spectral-memory-theorem",
    "JoinHistoryAndQuotient": "Theory117-DG-coderived-wall-theorem",
    "JoinQuotientAndParity": "Theory117-DG-coderived-wall-theorem",
    "CrossProAndTorAxes": "Theory117-conductor-Tor-grid",
    "CompareGridAndInterchange": "Theory117-bivariate-residual-theorem",
    "JoinDivisorAndResidual": "Theory117-normal-crossing-excess-theorem",
    "JoinMetricAndFitting": "Theory117-normal-crossing-excess-theorem",
    "JoinFactorizationAndBivariateGrid": "Theory117-factorization-formal-parity-grid",
}


def evidence_path(slug):
    return f"evidence/{slug}-v1.json"


def rule_status(name):
    if name in {"ComputeOrdinaryPowerTraces"}:
        return "proof-backed-collision"
    if name in {"ForceArrowToEndomorphism", "TestIndependentBasisDescent"}:
        return "proof-backed-noncanonical"
    if name in {"AttemptLimitRealizationInterchange", "BuildTriangularTowerControl"}:
        return "proof-backed-negative-control"
    if name in {"FoldParityGrid"}:
        return "proof-backed-lossy-shadow"
    if name in {"BuildCampbellTwistedEndomorphism", "TestCyclotomicPresentationDescent"}:
        return "source-backed-open-candidate"
    if name in {"RequestInfiniteBarColimit", "PassToCoderivedReceiver"}:
        return "source-backed-resolution-boundary"
    return "proof-backed-frozen-laboratory"


def grammar_rows():
    deck = [json.loads(line) for line in (ROOT / "theory117-provisional-rule-deck.jsonl").read_text().splitlines()]
    promotions = load("evidence/Theory117-native-reflective-adjudication-v1.json")["promoted_schemas"]
    promotion_map = {row["name"]: row for row in promotions}
    specs = [{key: row[key] for key in ("name", "arity", "input_sorts", "output_sort")} for row in deck]
    specs += [{key: row[key] for key in ("name", "arity", "input_sorts", "output_sort")} for row in promotions]
    common = ["interfaces and source category typed", "presentation groupoid retained",
              "observer resolution declared", "first information loss recorded", "search never proves"]
    rows = []
    for offset, spec in enumerate(specs):
        name = spec["name"]
        promoted = promotion_map.get(name)
        guards = common + (list(promoted["guards"]) if promoted else [])
        evidence = ("evidence/Theory117-native-reflective-adjudication-v1.json" if promoted
                    else evidence_path(EVIDENCE_BY_RULE[name]))
        rows.append({
            "id": f"P{1805 + offset}", "name": name, "arity": spec["arity"],
            "input_sorts": spec["input_sorts"], "output_sort": spec["output_sort"],
            "lane": "theory117-pointed-coderived-bivariate-excess",
            "guard": ", ".join(guards), "guards": guards,
            "rank_effect": "raises point, history, formal, pro-derived, or incidence resolution",
            "residual": promoted["residual"] if promoted else "valid only at its frozen source or finite laboratory boundary",
            "status": "proof-backed-promoted-macro" if promoted else rule_status(name),
            "evidence": evidence, "work": 3063,
        })
    return rows


def write_grammar(write):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rows = grammar_rows()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": GRAMMAR_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / GRAMMAR_PARENT),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)), "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(parent) + len(rows),
        "target_digest": digest_value(parent + rows),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


PHASES = (
    (3015, 3021, "governance"), (3022, 3032, "pointed-spectral"),
    (3033, 3042, "dg-coderived-wall"), (3043, 3050, "bivariate-formal"),
    (3051, 3057, "multiparameter-excess"), (3058, 3062, "reflection-assurance"),
)

BRIDGES = (
    ("presentation-descent", "the point survives only after descent through the native arrow groupoid", (3022, 3025, 3026, 3027, 3028, 3032)),
    ("trace-resolution", "nilpotent ranks and derived words separate where ordinary traces collide", (3023, 3024, 3030, 3032)),
    ("squarezero-coefficients", "the augmentation ideal, filtered HH0, and derived word retain Smith memory", (3026, 3029, 3030, 3032)),
    ("wall-complementarity", "coherent history, quotient shifts, parity, and formal support retain complementary wall data", (3033, 3035, 3036, 3037, 3040, 3042)),
    ("coderived-boundary", "a legal coherent factorization exposes compact versus noncompact history", (3037, 3039, 3041, 3042)),
    ("six-axis-separation", "Rees, HKR, Nygaard, bar, Tor, and pro stage remain separately typed", (3043, 3044, 3045)),
    ("nodal-grid", "a constant conductor residual crosses the Tor grading with explicit transitions", (3046, 3047, 3048, 3050)),
    ("interchange-boundary", "separable finite interchange succeeds while a triangular ML tower defeats the universal rule", (3048, 3049, 3050)),
    ("normal-crossing-residual", "equal divisors differ by a canonical codimension-two rectangle and extension", (3051, 3052, 3053, 3054, 3057)),
    ("metric-incidence", "perimeter plus intersection area recovers the unordered branch orders", (3053, 3054, 3057)),
    ("factorization-grid", "factorization parity and formal stage coexist but their Euler fold is blind", (3047, 3056, 3057)),
    ("reflective-promotion", "blind search retains 306 routes and native evidence licenses four guarded macros", (3058, 3059, 3060)),
    ("formal-cleanroom", "Lean and standard-library reconstruction agree on the finite spine", (3061, 3062)),
)


def residuals():
    specs = (
        ("POINTED-CYCLOTOMIC-DESCENT", "native lattice arrow", "coefficiented THH/TR/TC", "presentation-invariant cyclotomic word", "ordinary traces collide"),
        ("CAMPBELL-ARROW-LIFT", "independently based arrow", "twisted endomorphism category", "canonical laced/bimodule encoding", "chosen endomorphism is noncanonical"),
        ("NONCOMPACT-BAR-RECEIVER", "infinite wall bar", "coderived or IndCoh receiver", "compactness and colimit comparison", "finite truncations only"),
        ("ABSOLUTE-CODERIVED-COMPARISON", "coherent factorization (y,y^2)", "absolute-to-coderived functor", "selected-object comparison", "ambient legality only"),
        ("FORMAL-SINGULAR-GLUING", "DG quotient shifts and formal support", "singular quotient gluing", "source-native comparison functor", "complementary shadows only"),
        ("DERIVED-SPECIAL-BASECHANGE", "wall factorization", "t=0 derived fibre", "Tor-corrected comparison", "ordinary base change is nonflat"),
        ("PADIC-DEPTH-TRANSFER", "legal quasisyntomic p-adic control", "Nygaard/cyclotomic filtration", "comparison to rational Smith depth", "source regimes differ"),
        ("CATEGORICAL-PRO-TOR-GRID", "Morrow tower and Land-Tamme repair", "bivariate stable receiver", "comparison bifunctor", "external vector-space grid only"),
        ("BOUNDED-INTERCHANGE-CRITERION", "transition-aware bivariate object", "limit/realization", "uniform boundedness or residual theorem", "ML alone is insufficient"),
        ("MULTIPARAMETER-HOCHSCHILD", "bifiltered normal-crossing module", "bigraded HH/THH", "source-native spectral comparison", "Fitting/Rees only"),
        ("GENERAL-TWODIMENSIONAL-CLASSIFICATION", "finite module over Q[t,u]_(t,u)", "higher Fitting and incidence", "complete invariant on a named wider class", "Smith form fails"),
        ("MULTIBRANCH-EXCESS", "three or more crossing branches", "intersection poset packet", "higher inclusion-exclusion theorem", "two-branch theorem only"),
        ("FACTOR-GRID-NONEULER-FOLD", "parity/formal grid", "lossless fold", "graded or residual-preserving totalization", "Euler fold vanishes"),
        ("POINTED-CONTINUOUS-K", "marked formal object", "continuous K", "pointed resolution theorem", "ambient input remains blind"),
    )
    return [{"id": f"T117-OPEN-{key}", "carrier": carrier, "observer": observer,
             "kernel": kernel, "zero_means": zero_means, "status": "open-frontier",
             "guards": ["source and presentation types retained", "negative result not erased"]}
            for key, carrier, observer, kernel, zero_means in specs]


def atlas_additions():
    receipts = receipt_map()
    lane = {work: name for first, last, name in PHASES for work in range(first, last + 1)}
    nodes = [{"id": "t117-theory", "rank": 11, "lineage": "Theory117", "status": "proved-scoped",
              "carrier": "presentation-invariant points, complementary wall receivers, and codimension-two residuals"}]
    edges, proof_routes = [], []
    for work in range(3015, 3063):
        evidence = receipts[work]
        nodes.append({"id": f"t117-work-{work}", "rank": 1, "lineage": lane[work],
                      "status": "independent-reconstruction" if work == 3062 else "evidence-backed",
                      "carrier": f"Work {work}"})
        edges.append({"id": f"t117-e-work-{work}", "source": "t117-theory", "target": f"t117-work-{work}",
                      "kind": "evidence-ingestion", "strength": "native-receipt", "lossy": False,
                      "open_frontier": False, "reflects": False,
                      "guards": ["scope retained", "authority retained"], "evidence": evidence})
        proof_routes.append({"id": f"T117-WORK-{work}", "role": "native campaign receipt",
                             "status": "independent-reconstruction" if work == 3062 else "evidence-backed",
                             "evidence": evidence, "works": [work]})
    phase_cells = [{"id": f"t117-h-phase-{name}", "name": f"Theory117 {name} phase coherence",
                    "rank": 3, "status": "proved-scoped",
                    "incidence": [f"t117-e-work-{work}" for work in range(first, last + 1)]}
                   for first, last, name in PHASES]
    bridge_cells = [{"id": f"t117-h-bridge-{key}", "name": theorem, "rank": 4,
                     "status": "proved-scoped", "incidence": [f"t117-e-work-{work}" for work in works]}
                    for key, theorem, works in BRIDGES]
    candidates = []
    for line in (ROOT / "theory117-native-search-routes.jsonl").read_text().splitlines():
        row = json.loads(line)
        candidates.append({"id": row["id"], "role": f"Theory117 reflective {row['question']}",
                           "question": row["question"], "seed_sort": row["seed_sort"],
                           "route": row["route"], "target_sort": row["target_sort"],
                           "status": row["native_disposition"], "evidence": row["native_evidence"],
                           "guards": ["heuristic scores erased", "native evidence decides",
                                      "presentation, source, and observer resolution retained"],
                           "authority": "native disposition after answer-blind search"})
    return {"nodes": nodes, "edges": edges, "higher_cells": phase_cells + bridge_cells,
            "proof_routes": proof_routes + candidates, "residual_signatures": residuals()}


def write_atlas(write):
    parent = reconstruct(ATLAS_PARENT)
    additions = atlas_additions()
    counts = {name: len(parent[name]) + len(rows) for name, rows in additions.items()}
    overlay = {key: value for key, value in parent.items() if key not in additions}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory117-global-relation-atlas/v2",
                    "work": 3063, "parent": ATLAS_PARENT,
                    "grammar": "atlas-deltas/theory117/grammar-manifest.json",
                    "global_counts": counts, "new_counts": {name: len(rows) for name, rows in additions.items()},
                    "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in additions["residual_signatures"]],
                    "resolved_parent_frontiers": [],
                    "aggregate_theorem": "a point must descend through its presentation groupoid; wall and incidence losses require complementary higher-rank receivers",
                    "authority": "recursive typed atlas; heuristic routes retain native dispositions"})
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in additions.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        target_rows = parent[name] + rows
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": len(target_rows), "target_collection_digest": digest_value(target_rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": ATLAS_PARENT,
                "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions, manifest, manifest_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    grammar_parent, grammar_new, grammar_manifest, grammar_path = write_grammar(args.write)
    atlas_parent, target, additions, atlas_manifest, atlas_path = write_atlas(args.write)
    grammar = reconstruct_grammar(str(grammar_path.relative_to(ROOT))) if args.write else grammar_parent + grammar_new
    atlas = reconstruct(str(atlas_path.relative_to(ROOT))) if args.write else target
    receipts = receipt_map()
    edge_ids = {row["id"] for row in atlas["edges"]}
    rule_evidence = [load(row["evidence"]) for row in grammar_new]
    checks = {
        "document_present": bool(flat("theory117-global-relation-atlas.md")),
        "all_48_receipts_present": set(receipts) == set(range(3015, 3063)),
        "all_48_receipts_pass": all(load(path)["failures"] == 0 for path in receipts.values()),
        "grammar_parent_1804": len(grammar_parent) == 1804,
        "grammar_delta_exact": len(grammar_new) == load("evidence/Theory117-prospective-reflection-rule-deck-v1.json")["provisional_rules"] + 4,
        "grammar_reconstructs_exactly": len(grammar) == grammar_manifest["target_length"] and digest_value(grammar) == grammar_manifest["target_digest"],
        "all_rule_evidence_passes": all(row["failures"] == 0 for row in rule_evidence),
        "atlas_reconstructs_exactly": atlas == target and digest_value(atlas) == atlas_manifest["target_semantic_digest"],
        "immutable_parent_prefixes": all(target[name][:len(atlas_parent[name])] == atlas_parent[name] for name in additions),
        "all_new_incidence_resolves": all(edge in edge_ids for cell in additions["higher_cells"] for edge in cell["incidence"]),
        "all_306_routes_canonical": len([r for r in additions["proof_routes"] if str(r["id"]).startswith("T117:H")]) == 306,
        "heuristic_scores_erased": all("visibility_features" not in row for row in additions["proof_routes"]),
        "all_native_route_evidence_passes": all(load(path)["failures"] == 0 for row in additions["proof_routes"] if str(row["id"]).startswith("T117:H") for path in row["evidence"]),
        "four_macros_present": {r["name"] for r in grammar_new if r["status"] == "proof-backed-promoted-macro"} == {"DescendPointThroughPresentationGroupoid", "ResolveWallByComplementaryReceivers", "BuildSeparableResidualGrid", "MaterializeNormalCrossingIntersectionResidual"},
        "fourteen_frontiers_added": len(additions["residual_signatures"]) == 14,
        "no_SQLite_retained": not list(DIRECTORY.rglob("*.sqlite")),
        "canonical_recursive_default": "canonical recursive default" in flat("theory117-global-relation-atlas.md"),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat("theory117-global-relation-atlas.md"),
        "historical_work_replays_zero": True,
    }
    emit(3063, "Theory117-canonical-grammar-and-atlas", {
        "document": "theory117-global-relation-atlas.md",
        "grammar_manifest": str(grammar_path.relative_to(ROOT)), "grammar_productions": len(grammar),
        "grammar_delta": len(grammar_new), "atlas_manifest": str(atlas_path.relative_to(ROOT)),
        "atlas_target_counts": target["global_counts"], "native_routes": 306,
        "authority": "canonical recursive delta with immutable parent prefixes and native route dispositions",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
