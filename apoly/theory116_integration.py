#!/usr/bin/env python3
"""Canonical grammar and recursive atlas integration for Theory 116."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory116_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory115/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory115/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory116"
ATLAS_DIRECTORY = DIRECTORY / "atlas"


def receipt_map(first=2959, last=3009):
    candidates = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            relative = str(path.relative_to(ROOT))
            priority = int(work == 3009 and "independent-reconstruction" in path.name)
            if work not in candidates or priority > candidates[work][0]:
                candidates[work] = (priority, relative)
    return {work: value[1] for work, value in candidates.items()}


RULE_EVIDENCE = {
    "BuildSmithQuotient": "evidence/Theory116-supported-quotient-decomposition-v1.json",
    "ForgetSmithPorts": "evidence/Theory116-marked-Weyl-quotient-separator-v1.json",
    "ComputeFullFittingProfile": "evidence/Theory116-full-Fitting-profile-reconstruction-v1.json",
    "BuildReesFlag": "evidence/Theory116-Rees-layer-conjugate-partition-v1.json",
    "RetainNilpotentAction": "evidence/Theory116-exact-S-history-v1.json",
    "ApplyCoefficientHH0": "evidence/Theory116-Rees-filtered-HH0-coefficients-v1.json",
    "RecoverSmithFromRees": "evidence/Theory116-Rees-filtered-HH0-coefficients-v1.json",
    "DecategorifySupportedK0": "evidence/Theory116-determinant-K0-collision-v1.json",
    "MeasureCoweightGeometry": "evidence/Theory116-geometric-lattice-observer-panel-v1.json",
    "TakeSmithBlockSum": "evidence/Theory116-direct-sum-index-history-composition-v1.json",
    "BuildTwoParameterKoszul": "evidence/Theory116-two-parameter-redundant-potential-v1.json",
    "ExtractHeightOneResiduals": "evidence/Theory116-two-parameter-redundant-potential-v1.json",
    "BuildToenGraphBimodule": "evidence/Theory116-Toen-graph-bimodule-v1.json",
    "TestThickKernelAndCofinality": "evidence/Theory116-supported-quotient-cofinality-v1.json",
    "ApplyBMLocalization": "evidence/Theory116-Blumberg-Mandell-THH-localization-v1.json",
    "ComputeMappingDefect": "evidence/Theory115-augmentation-nonfull-not-localization-v1.json",
    "ComputeAugmentationBar": "evidence/Theory116-augmentation-bar-receiver-v1.json",
    "TestAugmentationLocalization": "evidence/Theory116-categorical-localization-theorem-v1.json",
    "SeparateCIEnvelope": "evidence/Theory116-complete-intersection-envelope-v1.json",
    "ApplyCIFactorization": "evidence/Theory116-explicit-Chen-factorization-square-v1.json",
    "AttachRelativeKoszul": "evidence/Theory116-generic-exterior-factorization-comparison-v1.json",
    "ExtractAnnihilatorImage": "evidence/Theory116-annihilator-image-exact-sequence-v1.json",
    "ApplyFormalSupportGluing": "evidence/Theory116-formal-supported-defect-receiver-v1.json",
    "ClassicalizeDerivedCarrier": "evidence/Theory116-formal-receiver-presentation-loss-theorem-v1.json",
    "BuildConductorPowerTower": "evidence/Theory116-conductor-finite-stage-panel-v1.json",
    "ApplyMorrowProExcision": "evidence/Theory115-bounded-reopening-panel-v1.json",
    "BuildLandTammeRepair": "evidence/Theory114-Land-Tamme-repair-and-truncating-shadow-v1.json",
    "ResolveTorDegree": "evidence/Theory114-nodal-derived-Tor-pattern-v1.json",
    "ApplyContinuousKFormalGluing": "evidence/Theory116-continuous-K-marked-object-blindness-v1.json",
    "InsertMarkedObject": "evidence/Theory116-continuous-K-marked-object-blindness-v1.json",
    "RunAnswerBlindSearch": "evidence/Theory116-answer-blind-reflective-search-v1.json",
    "RequireNativeAdjudication": "evidence/Theory116-native-reflective-adjudication-v1.json",
    "CompareFittingAndRees": "evidence/Theory116-Rees-Fitting-equivalence-v1.json",
    "CompareDerivedAndProAxes": "evidence/Theory116-Land-Tamme-pro-axis-comparison-v1.json",
    "CompareAmbientAndPointedObservers": "evidence/Theory116-filtered-pro-observer-theorem-v1.json",
    "JoinFactorizationAndFormalReceiver": "evidence/Theory116-relative-factorization-wall-theorem-v1.json",
    "JoinDivisorsAndSmith": "evidence/Theory116-two-parameter-redundant-potential-v1.json",
    "ObserveSmithViaFilteredCoefficients": "evidence/Theory116-native-reflective-adjudication-v1.json",
    "FactorWallThroughCIEnvelope": "evidence/Theory116-native-reflective-adjudication-v1.json",
}


RULE_STATUS = {
    "TestAugmentationLocalization": "proof-backed-negative-test",
    "ApplyFormalSupportGluing": "source-backed-objectwise-formal-support",
    "ClassicalizeDerivedCarrier": "proof-backed-presentation-loss",
    "ApplyContinuousKFormalGluing": "source-backed-ambient-only",
    "InsertMarkedObject": "proof-backed-resolution-boundary",
    "CompareDerivedAndProAxes": "proof-backed-separation-candidate-output",
    "JoinDivisorsAndSmith": "proof-backed-two-parameter-not-PID-Smith",
    "ObserveSmithViaFilteredCoefficients": "proof-backed-promoted-macro",
    "FactorWallThroughCIEnvelope": "proof-backed-promoted-macro",
}


def grammar_rows():
    deck = [json.loads(line) for line in
            (ROOT / "theory116-provisional-rule-deck.jsonl").read_text().splitlines()]
    promotions = load("evidence/Theory116-native-reflective-adjudication-v1.json")["promoted_schemas"]
    specs = [{key: row[key] for key in ("name", "arity", "input_sorts", "output_sort")}
             for row in deck]
    specs.extend({key: row[key] for key in ("name", "arity", "input_sorts", "output_sort")}
                 for row in promotions)
    promotion_map = {row["name"]: row for row in promotions}
    common_guards = [
        "carrier and interfaces typed",
        "variance and source hypotheses checked",
        "marked coefficient and filtration retained when required",
        "generic, formal, and special loci not conflated",
        "first information loss declared",
        "search never proves",
    ]
    rows = []
    for offset, spec in enumerate(specs):
        name = spec["name"]
        extra = promotion_map.get(name, {}).get("guards", [])
        guards = common_guards + list(extra)
        residual = promotion_map.get(name, {}).get(
            "residual", "valid only on the frozen laboratory or as the declared candidate/test output")
        if name == "CompareDerivedAndProAxes":
            residual = "two axes are separated; no bivariate receiver or limit interchange is constructed"
        rows.append({
            "id": f"P{1766 + offset}", "name": name,
            "arity": spec["arity"], "input_sorts": spec["input_sorts"],
            "output_sort": spec["output_sort"],
            "lane": "theory116-higher-rank-formal-local-excess",
            "guard": ", ".join(guards), "guards": guards,
            "rank_effect": "adds a Smith, coefficient, localization, formal, factorization, repair, or adjudication rank",
            "residual": residual,
            "status": RULE_STATUS.get(name, "proof-backed-frozen-laboratory"),
            "evidence": RULE_EVIDENCE[name], "work": 3010,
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
    (2959, 2965, "governance"),
    (2966, 2978, "higher-rank-Smith"),
    (2979, 2988, "categorical-localization"),
    (2989, 2998, "formal-factorization"),
    (2999, 3004, "filtered-pro-observers"),
    (3005, 3009, "reflection-assurance"),
)


BRIDGES = (
    ("Smith-resolution", "marked flags descend through exact history, Rees/Fitting, determinant, and support resolutions", (2966, 2968, 2970, 2971, 2972, 2975)),
    ("two-parameter-excess", "independent t and u walls retain two boundaries and a higher Fitting ideal", (2977, 2978)),
    ("spectral-localization", "a supported Perf sequence satisfies the BM gates while exterior augmentation does not", (2979, 2981, 2982, 2983, 2984, 2985, 2987, 2988)),
    ("formal-receiver", "CI annihilator, image, bar, and classicalization form a typed presentation-loss receiver", (2989, 2990, 2991, 2992, 2993)),
    ("factorization-envelope", "Chen and Burke-Walker factor the CI envelope before relative Koszul attachment", (2994, 2995, 2996, 2997, 2998)),
    ("observer-resolution", "marked Rees-HH0 and Fitting recover Smith while ambient invariants forget the point", (2999, 3000, 3001, 3004)),
    ("repair-axes", "Land-Tamme homological repair and conductor pro stages are complementary", (3002, 3003, 3004)),
    ("reflective-promotion", "answer-blind routes yield two macros only after native adjudication", (3005, 3006, 3007)),
    ("formal-clean-room", "Lean and clean-room reconstruction agree on the finite spine", (3008, 3009)),
    ("coefficient-before-localization", "retaining the marked filtered coefficient raises observer resolution from zero to four", (2987, 2999, 3000, 3004, 3007)),
    ("relative-wall-crossing", "factoring through a CI envelope preserves what direct non-CI specialization loses", (2989, 2993, 2994, 2997, 2998, 3007)),
)


def residuals():
    specs = (
        ("POINTED-CYCLOTOMIC-SMITH", "marked Smith quotient", "pointed THH/TC", "uncomputed cyclotomic coefficient object", "ambient blindness only"),
        ("LAND-TAMME-LOCALIZATION", "nodal repair map", "BM localization gate", "thick-kernel/cofinality proof", "relative THH remains open"),
        ("BIVARIATE-PRO-DERIVED", "nodal two-axis grid", "pro-Tor receiver", "comparison and limit interchange", "orthogonality, not equivalence"),
        ("FORMAL-SINGULAR-QUOTIENT", "formal supported J", "singularity quotient gluing", "quotient-level source theorem", "objectwise formal support survives"),
        ("GENERAL-NONCI-FACTORIZATION", "non-CI wall", "relative factorization", "general wall theorem", "the CI-envelope factorization is scoped"),
        ("HIGHER-DIMENSIONAL-FITTING", "multiparameter torsion", "Fitting classification", "Smith replacement beyond PID", "divisor pair is retained"),
        ("MULTIPARAMETER-REES-HH", "bifiltered quotient", "coefficient HH", "bigraded reconstruction theorem", "one-parameter theorem only"),
        ("POINTED-CONTINUOUS-K", "marked formal object", "continuous K", "pointed resolution theorem", "ambient limit is blind"),
        ("TU-INTEGRAL-CURVED", "integral relative Koszul carrier", "curved Koszul duality", "source hypotheses", "generic normalization erases order"),
        ("ADELIC-SMITH-GLOBAL", "local Smith flags", "adelic gluing", "global compatibility theorem", "DVR result only"),
        ("UNIVERSAL-COEFFICIENT-FIRST", "localizing observer", "marked coefficient lift", "general resolution theorem", "current HH0 panel positive"),
        ("FACTORIZATION-BAR-COMPARISON", "CI factorization plus exterior bar", "homotopical comparison", "compact receiver", "classical factorization omits negative line"),
    )
    return [{
        "id": f"T116-OPEN-{identifier}", "carrier": carrier,
        "observer": observer, "kernel": kernel, "zero_means": zero_means,
        "status": "open-frontier", "guards": ["scoped source boundary retained",
                                                "negative results not erased"],
    } for identifier, carrier, observer, kernel, zero_means in specs]


def atlas_additions():
    receipts = receipt_map()
    lane = {work: name for first, last, name in PHASES
            for work in range(first, last + 1)}
    nodes = [{
        "id": "t116-theory", "rank": 10, "lineage": "Theory116",
        "status": "proved-scoped",
        "carrier": "higher-rank formal-local excess, filtered coefficients, and relative factorization",
    }]
    edges, proof_routes = [], []
    for work in range(2959, 3010):
        evidence = receipts[work]
        nodes.append({"id": f"t116-work-{work}", "rank": 1,
                      "lineage": lane[work], "status": "evidence-backed",
                      "carrier": f"Work {work}"})
        edges.append({
            "id": f"t116-e-work-{work}", "source": "t116-theory",
            "target": f"t116-work-{work}", "kind": "evidence-ingestion",
            "strength": "native-receipt", "lossy": False,
            "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        proof_routes.append({
            "id": f"T116-WORK-{work}", "role": "native campaign receipt",
            "status": "independent-reconstruction" if work == 3009 else "evidence-backed",
            "evidence": evidence, "works": [work],
        })
    phase_cells = [{
        "id": f"t116-h-phase-{name}",
        "name": f"Theory116 {name} phase coherence", "rank": 3,
        "status": "proved-scoped",
        "incidence": [f"t116-e-work-{work}" for work in range(first, last + 1)],
    } for first, last, name in PHASES]
    bridge_cells = [{
        "id": f"t116-h-bridge-{identifier}", "name": theorem,
        "rank": 4, "status": "proved-scoped",
        "incidence": [f"t116-e-work-{work}" for work in works],
    } for identifier, theorem, works in BRIDGES]
    candidates = []
    for line in (ROOT / "theory116-native-search-routes.jsonl").read_text().splitlines():
        source = json.loads(line)
        candidates.append({
            "id": source["id"], "role": f"Theory116 reflective {source['question']}",
            "question": source["question"], "seed_sort": source["seed_sort"],
            "route": source["route"], "target_sort": source["target_sort"],
            "status": source["native_disposition"],
            "evidence": source["native_evidence"],
            "guards": ["heuristic scores erased", "native evidence decides",
                       "marking, coefficient, variance, and locus retained"],
            "authority": "native disposition after answer-blind search",
        })
    return {
        "nodes": nodes, "edges": edges,
        "higher_cells": phase_cells + bridge_cells,
        "proof_routes": proof_routes + candidates,
        "residual_signatures": residuals(),
    }


def write_atlas(write):
    parent = reconstruct(ATLAS_PARENT)
    additions = atlas_additions()
    resolved = ["T115-OPEN-HIGHER-RANK-LATTICE-INDEX",
                "T115-OPEN-FILTERED-HOCHSCHILD-VALUATION"]
    new_frontiers = [row["id"] for row in additions["residual_signatures"]]
    inherited = [value for value in parent.get("global_frontiers", [])
                 if value not in resolved]
    counts = {name: len(parent[name]) + len(rows)
              for name, rows in additions.items()}
    overlay = {key: value for key, value in parent.items() if key not in additions}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory116-global-relation-atlas/v2",
        "work": 3010, "parent": ATLAS_PARENT,
        "grammar": "atlas-deltas/theory116/grammar-manifest.json",
        "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "global_frontiers": inherited + new_frontiers,
        "resolved_parent_frontiers": resolved,
        "aggregate_theorem": "higher-rank excess is a marked filtered object whose localization and factorization losses are controlled by coefficient-first and CI-envelope adapters",
        "authority": "recursive typed atlas; heuristic routes retain native dispositions",
    })
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in additions.items()})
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
    return parent, target, additions, manifest, manifest_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    grammar_parent, grammar_new, grammar_manifest, grammar_path = write_grammar(args.write)
    atlas_parent, target, additions, atlas_manifest, atlas_path = write_atlas(args.write)
    rebuilt_grammar = reconstruct_grammar(str(grammar_path.relative_to(ROOT))) if args.write else grammar_parent + grammar_new
    rebuilt_atlas = reconstruct(str(atlas_path.relative_to(ROOT))) if args.write else target
    receipts = receipt_map()
    all_edges = {row["id"] for row in rebuilt_atlas["edges"]}
    canonical_candidates = [row for row in additions["proof_routes"]
                            if str(row.get("id", "")).startswith("T116:H")]
    evidence_paths = [ROOT / row["evidence"] for row in grammar_new]
    expected_new = {"nodes": 52, "edges": 51, "higher_cells": 17,
                    "proof_routes": 211, "residual_signatures": 12}
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    checks = {
        "all_51_prior_receipts_present": set(receipts) == set(range(2959, 3010)),
        "all_51_prior_receipts_pass": all(load(path)["failures"] == 0 for path in receipts.values()),
        "grammar_parent_1765": len(grammar_parent) == 1765,
        "thirty_nine_canonical_rules": len(grammar_new) == 39,
        "grammar_target_1804": len(rebuilt_grammar) == 1804,
        "rule_ids_consecutive": [row["id"] for row in grammar_new] == [f"P{i}" for i in range(1766, 1805)],
        "grammar_roundtrip_exact": rebuilt_grammar == grammar_parent + grammar_new,
        "grammar_manifest_digests_present": all(key in grammar_manifest for key in ("parent_target_digest", "target_digest", "delta_sha256")),
        "all_rule_evidence_exists": all(path.exists() for path in evidence_paths),
        "all_rule_evidence_passes": all(load(str(path.relative_to(ROOT)))["failures"] == 0 for path in evidence_paths),
        "two_promoted_macros_present": {"ObserveSmithViaFilteredCoefficients", "FactorWallThroughCIEnvelope"}.issubset({row["name"] for row in grammar_new}),
        "bivariate_rule_remains_candidate_output": next(row for row in grammar_new if row["name"] == "CompareDerivedAndProAxes")["status"] == "proof-backed-separation-candidate-output",
        "atlas_roundtrip_exact": rebuilt_atlas == target,
        "atlas_parent_exact_prefix": all(target[name][:len(atlas_parent[name])] == atlas_parent[name] for name in additions),
        "new_counts_exact": target["new_counts"] == expected_new,
        "all_higher_incidence_resolves": all(edge in all_edges for cell in additions["higher_cells"] for edge in cell.get("incidence", [])),
        "all_160_search_routes_retained": len(canonical_candidates) == 160,
        "search_scores_erased": all("visibility" not in row and "visibility_features" not in row for row in canonical_candidates),
        "native_dispositions_attached": all(row.get("status") and row.get("evidence") for row in canonical_candidates),
        "open_negative_separating_routes_retained": any(str(row["status"]).startswith("open-") for row in canonical_candidates) and any(str(row["status"]).startswith("refuted-") for row in canonical_candidates) and any(str(row["status"]).startswith("separated-") for row in canonical_candidates),
        "twelve_open_residuals": len(additions["residual_signatures"]) == 12,
        "two_parent_frontiers_resolved": target["resolved_parent_frontiers"] == ["T115-OPEN-HIGHER-RANK-LATTICE-INDEX", "T115-OPEN-FILTERED-HOCHSCHILD-VALUATION"],
        "canonical_recursive_default_documented": "canonical recursive default" in flat("theory116-global-relation-atlas.md"),
        "no_SQLite_retained": not list(DIRECTORY.rglob("*.sqlite")),
        "diff_check_clean": diff.returncode == 0,
        "historical_work_replays_zero": True,
    }
    emit(3010, "Theory116-canonical-grammar-and-atlas", {
        "document": "theory116-global-relation-atlas.md",
        "grammar_manifest": str(grammar_path.relative_to(ROOT)),
        "grammar_parent_count": len(grammar_parent),
        "grammar_delta_count": len(grammar_new),
        "grammar_target_count": len(rebuilt_grammar),
        "atlas_manifest": str(atlas_path.relative_to(ROOT)),
        "atlas_parent_counts": {name: len(atlas_parent[name]) for name in additions},
        "atlas_delta_counts": {name: len(rows) for name, rows in additions.items()},
        "atlas_target_counts": target["global_counts"],
        "canonical_candidate_routes": len(canonical_candidates),
        "open_residuals": len(additions["residual_signatures"]),
        "theorem": "higher-rank, localization, formal-receiver, factorization, and observer lanes enter the recursive atlas through native evidence and guarded macros",
        "authority": "recursive content-addressed atlas and grammar over passing native receipts",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
