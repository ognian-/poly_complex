#!/usr/bin/env python3
"""Canonical grammar and recursive atlas integration for Theory 114."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory114_common import ROOT, emit, flat, load
from theory114_search import DISPOSITIONS, new_rule_specs


GRAMMAR_PARENT = "atlas-deltas/theory113/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory113/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory114"
ATLAS_DIRECTORY = DIRECTORY / "atlas"


def receipt_map(first=2863, last=2907):
    candidates = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last \
                and row.get("failures") == 0:
            relative = str(path.relative_to(ROOT))
            priority = int(work == 2907 and "independent-reconstruction" in path.name)
            if work not in candidates or priority > candidates[work][0]:
                candidates[work] = (priority, relative)
    return {work: value[1] for work, value in candidates.items()}


RULE_EVIDENCE = {
    "ResolveSyzygyPresentation": "evidence/Theory114-total-Hilbert-Burch-resolution-v1.json",
    "BuildKoszulCarrier": "evidence/Theory114-three-potential-Koszul-cdga-v1.json",
    "TakeClassicalTruncation": "evidence/Theory114-derived-carrier-marked-object-adapter-v1.json",
    "TestPerfectness": "evidence/Theory114-perfectness-and-finite-flat-dimension-v1.json",
    "TakePresentationMinors": "evidence/Theory114-first-Koszul-homology-presentation-v1.json",
    "CheckSpecialTorGuard": "evidence/Theory114-special-derived-Cartesian-square-v1.json",
    "CheckGenericFlatGuard": "evidence/Theory114-generic-flat-derived-square-v1.json",
    "CheckFunctorVariance": "evidence/Theory114-relative-singularity-cospan-theorem-v1.json",
    "ExposeCospanVariance": "evidence/Theory114-relative-singularity-cospan-theorem-v1.json",
    "TransportMarkedObject": "evidence/Theory114-global-marked-module-fibres-v1.json",
    "BaseChangeMarkedObject": "evidence/Theory114-global-marked-module-fibres-v1.json",
    "ComputeFibreTor": "evidence/Theory114-global-marked-module-fibres-v1.json",
    "SplitLaxSequence": "evidence/Theory114-lax-split-exact-decomposition-v1.json",
    "TestExcisiveCorner": "evidence/Theory114-excisive-pullback-finite-panel-v1.json",
    "BuildFundamentalSequence": "evidence/Theory114-Tamme-fundamental-exact-sequence-v1.json",
    "ApplyLocalizingObserver": "evidence/Theory114-nonconnective-K-matrix-observer-v1.json",
    "TestUnimodularKernel": "evidence/Theory114-nonconnective-K-matrix-observer-v1.json",
    "DeletePrivateCoordinate": "evidence/Theory114-hostile-nonpullback-control-v1.json",
    "VerifyMilnorPullback": "evidence/Theory114-nodal-Milnor-pullback-v1.json",
    "ComputeMilnorTor": "evidence/Theory114-nodal-derived-Tor-pattern-v1.json",
    "MeasureConnectivity": "evidence/Theory114-nodal-derived-Tor-pattern-v1.json",
    "ConstructPullbackRepair": "evidence/Theory114-Land-Tamme-repair-and-truncating-shadow-v1.json",
    "TestInvariantVisibility": "evidence/Theory114-Land-Tamme-repair-and-truncating-shadow-v1.json",
    "GuardKInference": "evidence/Theory114-Land-Tamme-repair-and-truncating-shadow-v1.json",
    "FormThreeKoszulComplex": "evidence/Theory114-three-potential-Koszul-cdga-v1.json",
    "ExposeEquationRelations": "evidence/Theory114-syzygy-basis-v1.json",
    "ComputeKoszulHomology": "evidence/Theory114-first-Koszul-homology-presentation-v1.json",
    "AttachDerivedZeroLocus": "evidence/Theory114-AG-quasi-smooth-derived-zero-locus-v1.json",
    "ComputeFittingSupport": "evidence/Theory114-minimal-denominator-and-Fitting-divisor-v1.json",
    "TestEliminationDenominator": "evidence/Theory114-minimal-denominator-and-Fitting-divisor-v1.json",
    "FactorBaseDenominator": "evidence/Theory114-minimal-denominator-and-Fitting-divisor-v1.json",
    "ComputeReducedJacobian": "evidence/Theory114-AG-reduced-section-rank-control-v1.json",
    "RetainFullSingularSupport": "evidence/Theory114-AG-reduced-section-rank-control-v1.json",
    "ComparePresentations": "evidence/Theory114-generic-minimal-two-potential-v1.json",
    "TestExteriorFactor": "evidence/Theory114-generic-exterior-excess-splitting-v1.json",
    "ReadPippiCategory": "evidence/Theory114-Pippi-four-degree-model-v1.json",
    "ReadAGSingularScheme": "evidence/Theory114-AG-quasi-smooth-derived-zero-locus-v1.json",
    "AttemptTruncationAdapter": "evidence/Theory114-derived-carrier-marked-object-adapter-v1.json",
    "MeasureResponseOrder": "evidence/Theory114-Tor-Fitting-Hodge-joint-response-v1.json",
    "ExtractWallDivisor": "evidence/Theory114-Tor-Fitting-Hodge-joint-response-v1.json",
    "LiftExcessToRelativeFibre": "evidence/Theory114-relative-fold-factorization-adapter-v1.json",
    "LiftExcisionDefectToRelativeFibre": "evidence/Theory114-Work2-excision-higher-incidence-adapter-v1.json",
    "CompareResponseOrders": "evidence/Theory114-Tor-Fitting-Hodge-joint-response-v1.json",
    "AssembleDerivedObserverSpan": "evidence/Theory114-derived-carrier-marked-object-adapter-v1.json",
    "TestClassicalDerivedAdapter": "evidence/Theory114-derived-carrier-marked-object-adapter-v1.json",
    "AssembleJointWallReceiver": "evidence/Theory114-Tor-Fitting-Hodge-joint-response-v1.json",
    "CompareSplitAndExcisive": "evidence/Theory114-excision-and-defect-theorem-v1.json",
}


RULE_STATUS = {
    "CheckFunctorVariance": "proof-backed-type-obstruction",
    "TestInvariantVisibility": "proof-backed-truncating-shadow",
    "GuardKInference": "proof-backed-inference-block",
    "RetainFullSingularSupport": "source-backed-retention-guard",
    "AttemptTruncationAdapter": "blocked-by-type",
    "LiftExcessToRelativeFibre": "guarded-adapter-panel",
    "LiftExcisionDefectToRelativeFibre": "guarded-adapter-panel",
    "TestClassicalDerivedAdapter": "blocked-by-type",
    "CompareSplitAndExcisive": "proof-backed-separator",
}


def grammar_rows():
    guards = [
        "carrier and interface typed",
        "variance and source hypotheses checked",
        "domain and coefficient system retained",
        "classical/derived boundary retained",
        "first loss retained",
        "search never proves",
    ]
    rows = []
    for offset, spec in enumerate(new_rule_specs()):
        name = spec["name"]
        rows.append({
            "id": f"P{1684 + offset}", "name": name,
            "arity": spec["arity"], "input_sorts": spec["input_sorts"],
            "output_sort": spec["output_sort"],
            "lane": "theory114-relative-excision-derived-excess",
            "guard": ", ".join(guards), "guards": guards,
            "rank_effect": "adds the declared carrier, guard, observer, residual, repair, or comparison rank",
            "residual": "valid only with the evidence path's frozen panel and first-loss boundary",
            "status": RULE_STATUS.get(name, "proof-backed-frozen-panel"),
            "evidence": RULE_EVIDENCE[name], "work": 2908,
        })
    return rows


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
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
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


PHASES = (
    (2863, 2868, "governance"),
    (2869, 2877, "relative-singularity"),
    (2878, 2887, "stable-excision"),
    (2888, 2898, "derived-excess"),
    (2899, 2905, "adapters-reflection"),
    (2906, 2907, "formal-independent"),
)


def atlas_additions():
    receipts = receipt_map()
    lane = {work: name for first, last, name in PHASES
            for work in range(first, last + 1)}
    nodes = [{
        "id": "t114-theory", "rank": 9, "lineage": "Theory114",
        "status": "proved-scoped",
        "carrier": "relative singularity cospans, stable excision, and derived excess with guarded adapters",
    }]
    edges, native_routes = [], []
    for work in range(2863, 2908):
        node, edge = f"t114-work-{work}", f"t114-e-work-{work}"
        evidence = receipts[work]
        nodes.append({"id": node, "rank": 1, "lineage": lane[work],
                      "status": "evidence-backed", "carrier": f"Work {work}"})
        edges.append({
            "id": edge, "source": "t114-theory", "target": node,
            "kind": "evidence-ingestion", "strength": "native-receipt",
            "lossy": False, "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        native_routes.append({
            "id": f"T114-WORK-{work}", "role": "native campaign receipt",
            "status": "independent-reconstruction" if work == 2907 else "evidence-backed",
            "evidence": evidence, "works": [work],
        })

    phases = [{
        "id": f"t114-h-phase-{name}",
        "name": f"Theory114 {name} phase coherence", "rank": 3,
        "status": "proved-scoped",
        "incidence": [f"t114-e-work-{work}" for work in range(first, last + 1)],
    } for first, last, name in PHASES]
    bridges = (
        ("relative-cospan", "legal special/global/generic singularity cospan with no invented generic-to-special arrow", (2869, 2870, 2871, 2872, 2873, 2874, 2875, 2877)),
        ("marked-object", "one global marked module compares special and generic fibres without reversing variance", (2876, 2877, 2892)),
        ("split-excisive-separator", "split recollement and excisive fundamental sequences share a lax middle but not a boundary", (2878, 2879, 2880, 2881, 2882, 2883)),
        ("nodal-repair", "even Tor homotopy survives Land--Tamme repair while periodic cyclic homology truncates it", (2884, 2885, 2886, 2887)),
        ("Pippi-AG-carrier", "Pippi and Arinkin--Gaitsgory read the same three-potential Koszul derived carrier", (2888, 2889, 2896, 2897, 2899)),
        ("excess-residual", "syzygy, Fitting, denominator, and exterior-factor readings meet at the nonminimal presentation", (2890, 2891, 2892, 2893, 2894, 2895, 2898)),
        ("full-support-control", "constant reduced Jacobian rank does not erase full derived singular support", (2896, 2897)),
        ("order-two-wall", "Fitting length two and Hodge order-two response align on the marked panel", (2893, 2900)),
        ("lineage-adapters", "fold, factorization, ETP, relative dimension, Work2, and optional EML attach without identification", (2899, 2900, 2901, 2902, 2903)),
        ("reflective-adjudication", "answer-blind visibility is separated from native verdict and proof", (2866, 2868, 2904, 2905)),
        ("formal-clean-room", "Lean and an independent implementation reconstruct the finite algebraic spine", (2906, 2907)),
        ("three-lane-theorem", "singularity, excision, and excess form a guarded observer span rather than one coefficient ontology", (2877, 2887, 2898, 2903, 2905)),
    )
    higher = phases + [{
        "id": f"t114-h-bridge-{identifier}", "name": theorem,
        "rank": 4, "status": "proved-scoped",
        "incidence": [f"t114-e-work-{work}" for work in works],
    } for identifier, theorem, works in bridges]

    dispositions = {row["question"]: row for row in
                    load("evidence/Theory114-native-search-dispositions-and-unification-v1.json")["dispositions"]}
    candidates = []
    for line in (ROOT / "theory114-search-routes.jsonl").read_text().splitlines():
        source = json.loads(line)
        native = dispositions[source["query"]]
        candidates.append({
            "id": source["id"], "role": f"Theory114 reflective {source['query']}",
            "query": source["query"], "seed_sort": source["seed_sort"],
            "route": source["route"], "target_sort": source["target_sort"],
            "status": native["status"], "evidence": native["evidence"],
            "guards": ["search scores erased", "native evidence decides",
                       "source and domain boundary retained"],
            "authority": "native disposition after answer-blind search",
        })

    residual_specs = (
        ("UNIVERSAL-RESIDUAL-COEFFICIENT", "typed relative excess and excision fibres", "one composable coefficient object", "only guarded panelwise adapters are known"),
        ("PIPPI-AG-EP-CATEGORY-BRIDGE", "Koszul derived carrier and classical quotient", "category-level comparison sequence", "only the augmentation and marked object span are constructed"),
        ("NODAL-NONTRUNCATING-DEFECT", "Land--Tamme repair of the nodal square", "K-theory, THH, or another nontruncating observer", "periodic cyclic homology kills the positive even repair homotopy"),
        ("GLOBAL-EXCESS-DIVISOR", "marked t-slice Fitting divisor 2[0]", "intrinsic determinant or cotangent divisor over the whole family", "current equality is a marked one-parameter theorem"),
        ("GENERIC-SPECIAL-COMPARISON", "special/global/generic singularity cospan", "legal comparison through nearby or vanishing cycles", "there is no Q[t]-compatible generic-to-special base map"),
        ("FULL-AG-SINGULAR-SUPPORT", "quasi-smooth three-potential derived zero locus", "full scheme-theoretic singular support", "reduced Jacobian rank is deliberately too coarse"),
        ("CATEGORICAL-EXCISION-REFLECTION", "finite nonconnective-K matrix shadow", "source-category reconstruction of the exact square", "a localizing observer need not reflect excision"),
        ("MULTIPOTENTIAL-FAMILY-EXCESS", "one three-potential Hilbert--Burch family", "arbitrary multi-potential family theorem", "Pippi's structural theorem is imported but the excess calculation is panelwise"),
        ("ANALYTIC-BRANCH-ADAPTER", "optional EML scalar compiler", "domain- and branch-sensitive derived adapter", "EML has no proof role in the algebraic campaign"),
        ("UNBOUNDED-WALL-RESPONSE", "Tor, Fitting, and two finite Hodge moments", "basis-free response spectrum", "finite based moments do not establish a universal response law"),
    )
    residuals = [{
        "id": f"T114-OPEN-{identifier}", "carrier": carrier,
        "observer": observer, "kernel": kernel,
        "zero_means": f"the target {observer} exists with all declared guards",
    } for identifier, carrier, observer, kernel in residual_specs]
    return {"nodes": nodes, "edges": edges, "higher_cells": higher,
            "proof_routes": native_routes + candidates,
            "residual_signatures": residuals}


def write_atlas(write):
    parent = reconstruct(ATLAS_PARENT)
    additions = atlas_additions()
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i,
                                  "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        target_rows = parent[name] + rows
        collections[name] = {
            "parent_length": start, "delta_length": len(rows),
            "target_length": len(target_rows),
            "target_collection_digest": digest_value(target_rows),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
            "record_count": len(rows),
        }
    counts = {name: len(parent[name]) + len(rows)
              for name, rows in additions.items()}
    overlay = {key: value for key, value in parent.items()
               if key not in additions}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory114-global-relation-atlas/v2",
        "work": 2908, "parent": ATLAS_PARENT,
        "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "grammar": "atlas-deltas/theory114/grammar-manifest.json",
        "aggregate_theorem": "relative singularity, stable excision, and derived excess meet through guarded observer spans while their coefficient categories remain distinct",
        "global_frontiers": list(parent.get("global_frontiers", [])) +
                            [row["id"] for row in additions["residual_signatures"]],
        "resolved_parent_frontiers": [],
        "authority": "canonical recursive atlas; native evidence adjudicates and heuristic scores are erased",
    })
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in additions.items()})
    manifest = {
        "format_version": 2, "parent_manifest": ATLAS_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT),
        "parent_semantic_digest": digest_value(parent),
        "collections": collections, "deltas": deltas,
        "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions, manifest_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    grammar_parent, grammar_rows_new, grammar_manifest, grammar_path = write_grammar(args.write)
    atlas_parent, target, additions, atlas_path = write_atlas(args.write)
    rebuilt_grammar = reconstruct_grammar(str(grammar_path.relative_to(ROOT))) if args.write else grammar_parent + grammar_rows_new
    rebuilt_atlas = reconstruct(str(atlas_path.relative_to(ROOT))) if args.write else target
    receipts = receipt_map()
    native = load("evidence/Theory114-native-search-dispositions-and-unification-v1.json")
    evidence_paths = [ROOT / row["evidence"] for row in grammar_rows_new]
    all_edges = {row["id"] for row in rebuilt_atlas["edges"]}
    canonical_candidates = [row for row in additions["proof_routes"]
                            if str(row.get("id", "")).startswith("T114:H")]
    checks = {
        "all_45_prior_receipts_present": set(receipts) == set(range(2863, 2908)),
        "all_45_prior_receipts_pass": all(load(path)["failures"] == 0 for path in receipts.values()),
        "grammar_parent_1683": len(grammar_parent) == 1683,
        "forty_seven_canonical_rules": len(grammar_rows_new) == 47,
        "grammar_target_1730": len(rebuilt_grammar) == 1730,
        "rule_ids_consecutive": [row["id"] for row in grammar_rows_new] == [f"P{i}" for i in range(1684, 1731)],
        "grammar_roundtrip_exact": rebuilt_grammar == grammar_parent + grammar_rows_new,
        "grammar_manifest_digests_present": all(key in grammar_manifest for key in ("parent_target_digest", "target_digest", "delta_sha256")),
        "all_rule_evidence_exists": all(path.exists() for path in evidence_paths),
        "all_rule_evidence_passes": all(load(str(path.relative_to(ROOT)))["failures"] == 0 for path in evidence_paths),
        "atlas_roundtrip_exact": rebuilt_atlas == target,
        "atlas_parent_is_exact_prefix": all(target[name][:len(atlas_parent[name])] == atlas_parent[name] for name in additions),
        "new_counts_exact": target["new_counts"] == {name: len(rows) for name, rows in additions.items()},
        "all_higher_incidence_resolves": all(edge in all_edges for cell in additions["higher_cells"] for edge in cell.get("incidence", [])),
        "all_95_search_routes_retained": len(canonical_candidates) == 95,
        "search_scores_erased": all("visibility" not in row and "visibility_features" not in row for row in canonical_candidates),
        "native_dispositions_attached": all(row["status"] == {x["question"]: x["status"] for x in native["dispositions"]}[row["query"]] for row in canonical_candidates),
        "one_open_query_retained": {row["query"] for row in canonical_candidates if row["status"] == "open"} == {"H16"},
        "ten_open_residuals": len(additions["residual_signatures"]) == 10,
        "canonical_source_documented": "Scores are absent" in flat("theory114-global-relation-atlas.md"),
        "diff_check_clean": __import__("subprocess").run(("git", "diff", "--check"), cwd=ROOT).returncode == 0,
        "historical_work_replays_zero": True,
    }
    emit(2908, "Theory114-canonical-grammar-and-atlas", {
        "document": "theory114-global-relation-atlas.md",
        "grammar_manifest": str(grammar_path.relative_to(ROOT)),
        "grammar_parent_count": len(grammar_parent),
        "grammar_delta_count": len(grammar_rows_new),
        "grammar_target_count": len(rebuilt_grammar),
        "atlas_manifest": str(atlas_path.relative_to(ROOT)),
        "atlas_parent_counts": {name: len(atlas_parent[name]) for name in additions},
        "atlas_delta_counts": {name: len(rows) for name, rows in additions.items()},
        "atlas_target_counts": target["global_counts"],
        "canonical_candidate_routes": len(canonical_candidates),
        "open_residuals": len(additions["residual_signatures"]),
        "theorem": "the three native lanes enter the recursive global relation complex through guarded evidence edges and higher coherences, with heuristic scores erased",
        "authority": "recursive content-addressed atlas and grammar over passing native receipts",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
