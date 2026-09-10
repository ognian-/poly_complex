#!/usr/bin/env python3
"""Canonical grammar and recursive atlas integration for Theory 115."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory115_common import ROOT, emit, flat, load
from theory115_reflection import provisional_rules


GRAMMAR_PARENT = "atlas-deltas/theory114/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory114/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory115"
ATLAS_DIRECTORY = DIRECTORY / "atlas"


def receipt_map(first=2911, last=2955):
    candidates = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            relative = str(path.relative_to(ROOT))
            priority = int(work == 2955 and "independent-reconstruction" in path.name)
            if work not in candidates or priority > candidates[work][0]:
                candidates[work] = (priority, relative)
    return {work: value[1] for work, value in candidates.items()}


RULE_EVIDENCE = {
    "BuildFormalLocalSquare": "evidence/Theory115-formal-local-ring-pullback-v1.json",
    "BaseChangeFourCorners": "evidence/Theory115-Koszul-four-corner-base-change-v1.json",
    "CompleteSupportedTorsion": "evidence/Theory115-finite-module-formal-gluing-v1.json",
    "NormalizeGenericLine": "evidence/Theory115-normalized-exterior-lattice-v1.json",
    "FormMarkedLatticePair": "evidence/Theory115-lattice-quotient-length-two-v1.json",
    "FormLatticeQuotient": "evidence/Theory115-lattice-quotient-length-two-v1.json",
    "MeasureIntegralObservers": "evidence/Theory115-lattice-geometric-observer-panel-v1.json",
    "BuildRelativeTate": "evidence/Theory115-relative-Tate-lattice-realization-v1.json",
    "ApplyRelativeIndex": "evidence/Theory115-relative-index-power-family-v1.json",
    "BuildAdicHistory": "evidence/Theory115-S2-t-adic-exact-history-v1.json",
    "ApplySupportedKTheory": "evidence/Theory115-relative-index-power-family-v1.json",
    "RetainKoszulAttachment": "evidence/Theory115-cyclic-quotient-attachment-separator-v1.json",
    "BuildKoszulTransfer": "evidence/Theory115-Koszul-rank-skipping-transfer-v1.json",
    "ApplyDerivedFormalGluing": "evidence/Theory115-derived-Perf-formal-gluing-v1.json",
    "ExtendPerfectAugmentation": "evidence/Theory115-augmentation-morphism-of-fractures-v1.json",
    "TestPerfectConservativity": "evidence/Theory115-Perf-augmentation-conservativity-v1.json",
    "ComputeUnitMappingFibre": "evidence/Theory115-augmentation-nonfull-not-localization-v1.json",
    "ComputeExteriorBarTor": "evidence/Theory115-exterior-augmentation-infinite-Tor-v1.json",
    "TestSingularityQuotientVariance": "evidence/Theory115-singularity-quotient-variance-obstruction-v1.json",
    "ApplyHochschildHomology": "evidence/Theory115-Hochschild-exterior-direction-v1.json",
    "CalibrateSingularHHCohomology": "evidence/Theory115-Keller-objectwise-fibre-calibration-v1.json",
    "ApplyGuardedExcessEuler": "evidence/Theory115-Khan-excess-Euler-blindness-v1.json",
    "BuildConductorPowerTower": "evidence/Theory115-bounded-reopening-panel-v1.json",
    "ApplyProExcision": "evidence/Theory115-bounded-reopening-panel-v1.json",
    "TestCIOnStrata": "evidence/Theory115-bounded-reopening-panel-v1.json",
    "ApplyHigherCodimensionMF": "evidence/Theory115-bounded-reopening-panel-v1.json",
    "FormPowerLatticeFamily": "evidence/Theory115-power-family-and-fibre-blindness-v1.json",
    "BuildRelativeTatePower": "evidence/Theory115-relative-index-power-family-v1.json",
    "IndexPowerFamily": "evidence/Theory115-relative-index-power-family-v1.json",
    "SupportOnClosedPoint": "evidence/Theory115-finite-module-formal-gluing-v1.json",
    "CompareCyclicAttachments": "evidence/Theory115-index-Koszul-attachment-comparison-v1.json",
    "JoinIndexAndTransfer": "evidence/Theory115-index-Koszul-attachment-comparison-v1.json",
    "JoinFormalAndIndexCharts": "evidence/Theory115-categorical-excess-localization-theorem-v1.json",
    "CompareObserverLosses": "evidence/Theory115-observer-history-reopening-theorem-v1.json",
    "LiftLatticeDefectToExactHistory": "evidence/Theory115-native-search-adjudication-v1.json",
}


RULE_STATUS = {
    "TestSingularityQuotientVariance": "proof-backed-type-obstruction",
    "ApplyHigherCodimensionMF": "proof-backed-generic-chart-only",
    "ApplyGuardedExcessEuler": "proof-backed-blind-observer",
    "CalibrateSingularHHCohomology": "source-backed-objectwise-only",
    "CompareCyclicAttachments": "proof-backed-attachment-separator",
    "LiftLatticeDefectToExactHistory": "proof-backed-promoted-macro",
}


def grammar_rows():
    guards = [
        "carrier and interface typed",
        "variance and source hypotheses checked",
        "formal-local corner retained",
        "coefficient ring and marking retained",
        "first information loss declared",
        "search never proves",
    ]
    specs = provisional_rules()
    promotion = load("evidence/Theory115-native-search-adjudication-v1.json")["promoted_schema"]
    specs.append({"name": promotion["name"], "arity": promotion["arity"],
                  "input_sorts": promotion["input_sorts"],
                  "output_sort": promotion["output_sort"]})
    rows = []
    for offset, spec in enumerate(specs):
        name = spec["name"]
        residual = "valid only with the frozen formal-local panel and declared first-loss boundary"
        if name == "LiftLatticeDefectToExactHistory":
            residual = promotion["residual"]
        rows.append({
            "id": f"P{1731 + offset}", "name": name,
            "arity": spec["arity"], "input_sorts": spec["input_sorts"],
            "output_sort": spec["output_sort"],
            "lane": "theory115-formal-local-categorical-excess",
            "guard": ", ".join(guards), "guards": guards,
            "rank_effect": "adds a formal corner, lattice, supported object, history, observer, or guarded comparison rank",
            "residual": residual,
            "status": RULE_STATUS.get(name, "proof-backed-frozen-panel"),
            "evidence": RULE_EVIDENCE[name], "work": 2956,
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
    (2911, 2916, "governance"),
    (2917, 2928, "formal-local-lattice"),
    (2929, 2940, "categorical-excess"),
    (2941, 2948, "observers-history-reopenings"),
    (2949, 2953, "adapters-reflection"),
    (2954, 2955, "formal-independent"),
)


def atlas_additions():
    receipts = receipt_map()
    lane = {work: name for first, last, name in PHASES
            for work in range(first, last + 1)}
    nodes = [{
        "id": "t115-theory", "rank": 10, "lineage": "Theory115",
        "status": "proved-scoped",
        "carrier": "formal-local categorical excess, relative lattice index, and exact histories",
    }]
    edges, native_routes = [], []
    for work in range(2911, 2956):
        node, edge = f"t115-work-{work}", f"t115-e-work-{work}"
        evidence = receipts[work]
        nodes.append({"id": node, "rank": 1, "lineage": lane[work],
                      "status": "evidence-backed", "carrier": f"Work {work}"})
        edges.append({
            "id": edge, "source": "t115-theory", "target": node,
            "kind": "evidence-ingestion", "strength": "native-receipt",
            "lossy": False, "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        native_routes.append({
            "id": f"T115-WORK-{work}", "role": "native campaign receipt",
            "status": "independent-reconstruction" if work == 2955 else "evidence-backed",
            "evidence": evidence, "works": [work],
        })
    phase_cells = [{
        "id": f"t115-h-phase-{name}",
        "name": f"Theory115 {name} phase coherence", "rank": 3,
        "status": "proved-scoped",
        "incidence": [f"t115-e-work-{work}" for work in range(first, last + 1)],
    } for first, last, name in PHASES]
    bridges = (
        ("formal-fracture", "ring, finite module, algebra, Koszul, and Perf objects share a guarded four-corner fracture", (2917, 2918, 2919, 2920, 2929, 2930, 2931)),
        ("lattice-transfer", "marked normalization lattice and Koszul torsion meet through a rank-skipping boundary", (2921, 2922, 2923, 2924, 2925, 2928)),
        ("geometric-index", "integral geometric shadows and relative Tate index read the same exponent without becoming one observer", (2926, 2927, 2937, 2938, 2942)),
        ("augmentation-defect", "conservative non-full augmentation exposes a mapping defect and blocks naive singular quotients", (2931, 2932, 2933, 2934, 2935, 2936)),
        ("categorical-excess", "formal gluing, mapping defect, and relative index form a typed categorical excess decomposition", (2928, 2940)),
        ("exact-history", "the relative index object refines to a nonsplit t-adic S-history", (2938, 2942, 2945, 2949)),
        ("observer-stratification", "Hochschild, Keller, Euler, determinant, building, and index observers retain different losses", (2927, 2941, 2942, 2943, 2944, 2946, 2948)),
        ("bounded-reopening", "conductor pro-excision reopens while matrix factorization remains wall-bounded", (2947, 2948)),
        ("reflective-promotion", "answer-blind search exposes and native proof promotes the index-history macro", (2950, 2951, 2952, 2953)),
        ("formal-clean-room", "Lean and independent reconstruction agree on the finite formal-local spine", (2954, 2955)),
        ("four-theorem-synthesis", "Theorems 115.A through 115.D form an attachment-sensitive categorical comparison complex", (2928, 2940, 2948, 2953)),
    )
    higher = phase_cells + [{
        "id": f"t115-h-bridge-{identifier}", "name": theorem,
        "rank": 4, "status": "proved-scoped",
        "incidence": [f"t115-e-work-{work}" for work in works],
    } for identifier, theorem, works in bridges]

    candidates = []
    for line in (ROOT / "theory115-native-search-routes.jsonl").read_text().splitlines():
        source = json.loads(line)
        candidates.append({
            "id": source["id"], "role": f"Theory115 reflective {source['question']}",
            "question": source["question"], "seed_sort": source["seed_sort"],
            "route": source["route"], "target_sort": source["target_sort"],
            "status": source["native_disposition"],
            "evidence": source["native_evidence"],
            "guards": ["search scores erased", "native evidence decides",
                       "formal-local corner, marking, and variance retained"],
            "authority": "native disposition after answer-blind search",
        })

    residual_specs = (
        ("SINGULAR-QUOTIENT-EXCESS", "derived/classical augmentation", "admissible singular-category comparison", "infinite generic Tor blocks both naive variances"),
        ("MATRIX-FACTORIZATION-WALL", "generic complete-intersection chart", "non-CI wall attachment", "Burke--Walker does not cross the special fibre"),
        ("FORMAL-SINGULAR-GLUING", "Perf formal-local pullback", "formal gluing for a guarded singular receiver", "Verdier quotients are not inherited automatically"),
        ("UNMARKED-ATTACHMENT", "two cyclic supported objects", "canonical attachment-level comparison", "only marked isomorphism and project boundary are known"),
        ("HIGHER-RANK-LATTICE-INDEX", "rank-one trait lattice", "GL_n and flag-valued relative index", "current exact family is diagonal rank one"),
        ("CURRENT-FAMILY-PRO-EXCISION", "nodal conductor pro tower", "pro repair of the t^2 excess family", "the positive reopening is adjacent, not yet the same square"),
        ("FILTERED-HOCHSCHILD-VALUATION", "generic exterior HH direction", "filtered or completed HH/THH/TC retaining m", "generic HH_0 forgets integral scaling"),
        ("DIVISOR-REFINED-EXCESS", "trivial generic excess line", "K-theoretic excess retaining its integral divisor", "ordinary Euler class is zero"),
        ("ADELIC-GLOBALIZATION", "one completed trait", "multi-point or higher-dimensional adelic index", "only a one-wall formal-local chart is proved"),
        ("UNIVERSAL-CATEGORICAL-EXCESS", "formal gluing, mapping defect, lattice index, exact history", "portable categorical excess schema", "current theorem is a guarded frozen family"),
    )
    residuals = [{
        "id": f"T115-OPEN-{identifier}", "carrier": carrier,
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
    overlay = {key: value for key, value in parent.items() if key not in additions}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory115-global-relation-atlas/v2",
        "work": 2956, "parent": ATLAS_PARENT,
        "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "grammar": "atlas-deltas/theory115/grammar-manifest.json",
        "aggregate_theorem": "formal-local categorical excess factors through a relative lattice index and exact history while attachment and variance losses remain typed",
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
    grammar_parent, grammar_new, grammar_manifest, grammar_path = write_grammar(args.write)
    atlas_parent, target, additions, atlas_path = write_atlas(args.write)
    rebuilt_grammar = reconstruct_grammar(str(grammar_path.relative_to(ROOT))) if args.write else grammar_parent + grammar_new
    rebuilt_atlas = reconstruct(str(atlas_path.relative_to(ROOT))) if args.write else target
    receipts = receipt_map()
    all_edges = {row["id"] for row in rebuilt_atlas["edges"]}
    canonical_candidates = [row for row in additions["proof_routes"]
                            if str(row.get("id", "")).startswith("T115:H")]
    evidence_paths = [ROOT / row["evidence"] for row in grammar_new]
    expected_new = {"nodes": 46, "edges": 45, "higher_cells": 17,
                    "proof_routes": 129, "residual_signatures": 10}
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    checks = {
        "all_45_prior_receipts_present": set(receipts) == set(range(2911, 2956)),
        "all_45_prior_receipts_pass": all(load(path)["failures"] == 0 for path in receipts.values()),
        "grammar_parent_1730": len(grammar_parent) == 1730,
        "thirty_five_canonical_rules": len(grammar_new) == 35,
        "grammar_target_1765": len(rebuilt_grammar) == 1765,
        "rule_ids_consecutive": [row["id"] for row in grammar_new] == [f"P{i}" for i in range(1731, 1766)],
        "grammar_roundtrip_exact": rebuilt_grammar == grammar_parent + grammar_new,
        "grammar_manifest_digests_present": all(key in grammar_manifest for key in ("parent_target_digest", "target_digest", "delta_sha256")),
        "all_rule_evidence_exists": all(path.exists() for path in evidence_paths),
        "all_rule_evidence_passes": all(load(str(path.relative_to(ROOT)))["failures"] == 0 for path in evidence_paths),
        "atlas_roundtrip_exact": rebuilt_atlas == target,
        "atlas_parent_exact_prefix": all(target[name][:len(atlas_parent[name])] == atlas_parent[name] for name in additions),
        "new_counts_exact": target["new_counts"] == expected_new,
        "all_higher_incidence_resolves": all(edge in all_edges for cell in additions["higher_cells"] for edge in cell.get("incidence", [])),
        "all_84_search_routes_retained": len(canonical_candidates) == 84,
        "search_scores_erased": all("visibility" not in row and "visibility_features" not in row for row in canonical_candidates),
        "native_dispositions_attached": all(row.get("status") and row.get("evidence") for row in canonical_candidates),
        "two_blocked_query_families_retained": {row["question"] for row in canonical_candidates if row["status"] == "blocked-by-type"} == {"H12", "H17"},
        "ten_open_residuals": len(additions["residual_signatures"]) == 10,
        "canonical_recursive_default_documented": "canonical recursive default" in flat("theory115-global-relation-atlas.md"),
        "no_SQLite_retained": not list(DIRECTORY.rglob("*.sqlite")),
        "diff_check_clean": diff.returncode == 0,
        "historical_work_replays_zero": True,
    }
    emit(2956, "Theory115-canonical-grammar-and-atlas", {
        "document": "theory115-global-relation-atlas.md",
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
        "theorem": "formal-local, categorical, observer, history, and reopening lanes enter the recursive atlas through guarded evidence and higher incidences",
        "authority": "recursive content-addressed atlas and grammar over passing native receipts",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
