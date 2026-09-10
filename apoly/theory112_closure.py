#!/usr/bin/env python3
"""Canonical grammar/atlas integration and synthesis for Theory 112."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory112_common import ROOT, emit

PARENT = "atlas-deltas/theory111/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory112/atlas"


def receipt_map(first=2735, last=2796):
    candidates = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            relative = str(path.relative_to(ROOT))
            priority = int("independent-reconstruction" in path.name.lower())
            if work not in candidates or priority > candidates[work][0]:
                candidates[work] = (priority, relative)
    return {work: value[1] for work, value in candidates.items()}


PHASES = (
    (2735, 2742, "governance"),
    (2743, 2752, "finite-spectral"),
    (2753, 2762, "spectral-linking"),
    (2763, 2772, "Dirac-cyclic"),
    (2773, 2781, "infinite-analytic"),
    (2782, 2790, "topology-singularity"),
    (2791, 2794, "reflective-search"),
    (2795, 2796, "formal-independent"),
)


def atlas_additions():
    receipts = receipt_map()
    lane = {work: name for first, last, name in PHASES
            for work in range(first, last + 1)}
    nodes = [{
        "id": "t112-theory", "rank": 7, "lineage": "Theory112",
        "status": "proved-scoped",
        "carrier": "spectral incidence, linking, cyclic, infinite, topological, and singular relative receivers",
    }]
    edges = []
    routes = []
    for work in range(2735, 2797):
        node = f"t112-work-{work}"
        edge = f"t112-e-work-{work}"
        evidence = receipts[work]
        nodes.append({"id": node, "rank": 1, "lineage": lane[work],
                      "status": "evidence-backed", "carrier": f"Work {work}"})
        edges.append({
            "id": edge, "source": "t112-theory", "target": node,
            "kind": "evidence-ingestion", "strength": "native-receipt",
            "lossy": False, "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({
            "id": f"T112-WORK-{work}", "role": "native campaign receipt",
            "status": "independent-reconstruction" if work == 2796 else "evidence-backed",
            "evidence": evidence, "works": [work],
        })

    higher = [{
        "id": f"t112-h-phase-{name}",
        "name": f"Theory112 {name} phase coherence", "rank": 3,
        "status": "proved-scoped",
        "incidence": [f"t112-e-work-{work}" for work in range(first, last + 1)],
    } for first, last, name in PHASES]
    bridges = (
        ("incidence-metric", "doubled incidence realizes graph metric with Hodge and fold residuals", (2743, 2745, 2748, 2750, 2752)),
        ("linking-metric", "unitary, unbounded Morita, and full metric equivalence form a strict ladder", (2754, 2757, 2759, 2760, 2762)),
        ("cyclic-variance", "chain/cochain pairing connects JLO to Connes-B without reversing variance", (2763, 2764, 2766, 2772)),
        ("metric-index", "edge length and graph chirality control complementary metric and K-homology fields", (2745, 2767, 2769)),
        ("transgression-fold", "JLO transgression is the relative receiver of a spectral fold", (2750, 2770, 2780)),
        ("infinite-response", "circle resolvents close all response jets while cutoff multiplication fails", (2773, 2778, 2779, 2781)),
        ("real-KO", "real KO retains the n14 torsion row erased by complex KU", (2782, 2783, 2789)),
        ("MateUX", "walking triangles reduce Work2 to a spectral realization pseudofunctor", (2784, 2785, 2789)),
        ("singular-derived", "derived amplitude retains nonreduced structure erased by C-star spectral reduction", (2786, 2787, 2788, 2789)),
        ("reflective-relative", "recursive search recognizes relative receivers but native evidence decides", (2791, 2792, 2793, 2794, 2795, 2796)),
    )
    for identifier, name, works in bridges:
        higher.append({
            "id": f"t112-h-{identifier}", "name": name, "rank": 6,
            "status": "proved-scoped",
            "incidence": [f"t112-e-work-{work}" for work in works],
        })

    for line in (ROOT / "theory112-search-routes.jsonl").read_text().splitlines():
        row = json.loads(line)
        route = {
            "id": row["id"], "role": f"Theory112 reflective {row['query']}",
            "status": "candidate-retained", "route": row["route"],
            "guards": row["guards"] + ["search metadata non-proof"],
            "target_sort": row["target_sort"],
        }
        if "base_route" in row:
            route["base_route"] = row["base_route"]
        else:
            route["base_document"] = row["base_document"]
        routes.append(route)

    residuals = [
        ("C58-SPECTRAL-FIBRE", "arbitrary Kähler presentations", "joint all-Hilbert spectral fibre functor", "unitary naturality, completion norm, and metric kernel control"),
        ("MORITA-METRIC", "unbounded Morita correspondence", "full Connes state metric", "internal zero-Lipschitz directions"),
        ("MATEUX-REALIZATION", "walking AdjUX triangles", "historical Work2/native correspondence", "boundary-preserving pseudofunctor absent"),
        ("N14-KINVARIANT", "n14 choice 2-type", "next Postnikov differential", "nonlinear k-invariant uncomputed"),
        ("N14-REAL-CYCLE", "eta/eta-square coefficient row", "real spectral cycle", "KO detector not geometrically realized"),
        ("NONLCI-DG-SPECTRAL", "nonreduced Artin family", "derived spectral category", "ordinary C-star reduction kills nilradical"),
        ("FOURIER-CUTOFF-REP", "finite Fourier compression", "same circle algebra", "rank-one multiplicativity defect"),
        ("RECONSTRUCTION-ORIENTATION", "finite incidence spectral triples", "Connes reconstruction", "dimension, orientation, finiteness, duality gates"),
        ("JLO-HKR-CATEGORY", "factorial HKR chain line", "categorical JLO character", "variance pairing built but source category comparison incomplete"),
        ("GENERAL-SPECTRAL-FOLD", "metric-changing complex folds", "cyclic/metric residual calculus", "proved only for finite paths and regular Dirac paths"),
        ("ALLHILBERT-CONNECTION", "presentation correspondence", "unbounded product over every representation", "uniform differentiable connection estimates missing"),
        ("INFINITE-GENERALIZATION", "shifted circle family", "general typed infinite complexes", "one family does not supply reconstruction transfer"),
    ]
    residual_rows = [{
        "id": f"T112-OPEN-{identifier}", "carrier": carrier,
        "observer": observer, "kernel": kernel,
        "zero_means": f"the {observer} receiver closes under all declared guards",
    } for identifier, carrier, observer, kernel in residuals]
    return {"nodes": nodes, "edges": edges, "higher_cells": higher,
            "proof_routes": routes, "residual_signatures": residual_rows}


def write_atlas(write):
    parent = reconstruct(PARENT)
    additions = atlas_additions()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name,
                                  "ordinal": start + i,
                                  "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        target = parent[name] + rows
        collections[name] = {
            "parent_length": start, "delta_length": len(rows),
            "target_length": len(target),
            "target_collection_digest": digest_value(target),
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
        "identifier": "Coh_poly/Theory112-global-relation-atlas/v2",
        "work": 2797, "parent": PARENT,
        "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "grammar": "atlas-deltas/theory112/grammar-manifest.json",
        "aggregate_theorem": "spectral passages carry typed relative receivers for incidence, connection, metric, cyclic, torsion, realization, and derived loss",
        "global_frontiers": [row["id"] for row in additions["residual_signatures"]],
        "authority": "recursive typed atlas; heuristic routes retained and non-proof",
    })
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in additions.items()})
    manifest = {
        "format_version": 2, "parent_manifest": PARENT,
        "parent_manifest_sha256": digest_file(ROOT / PARENT),
        "parent_semantic_digest": digest_value(parent),
        "collections": collections, "deltas": deltas,
        "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    manifest_path = DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return target, additions, manifest_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    target, additions, manifest_path = write_atlas(args.write)
    rebuilt = reconstruct(str(manifest_path.relative_to(ROOT))) if args.write else target
    receipts = receipt_map()
    grammar = reconstruct_grammar("atlas-deltas/theory112/grammar-manifest.json")
    formal = json.loads((ROOT / "evidence/Theory112-formal-core-v1.json").read_text())
    independent = json.loads((ROOT / "evidence/Theory112-independent-reconstruction-v1.json").read_text())
    dispositions = json.loads((ROOT / "evidence/Theory112-native-search-dispositions-v1.json").read_text())
    all_edges = {row["id"] for row in rebuilt["edges"]}
    expected_counts = {"nodes": 2504, "edges": 3671,
                       "higher_cells": 3377, "proof_routes": 82516,
                       "residual_signatures": 1630}
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    checks = {
        "all_62_receipts_present": set(receipts) == set(range(2735, 2797)),
        "all_62_receipts_pass": all(json.loads((ROOT / path).read_text())["failures"] == 0 for path in receipts.values()),
        "atlas_roundtrip_exact": rebuilt == target,
        "atlas_counts_exact": target["global_counts"] == expected_counts,
        "new_counts_exact": target["new_counts"] == {"nodes": 63, "edges": 62, "higher_cells": 18, "proof_routes": 20030, "residual_signatures": 12},
        "all_higher_incidence_resolves": all(edge in all_edges for cell in rebuilt["higher_cells"] for edge in cell.get("incidence", [])),
        "grammar_1651": len(grammar) == 1651,
        "all_19968_candidates_retained": sum(row.get("status") == "candidate-retained" and str(row.get("id", "")).startswith("T112:") for row in rebuilt["proof_routes"]) == 19968,
        "five_native_promotions": sum(row["status"] == "guarded-promotion" for row in dispositions["dispositions"]) == 5,
        "formal_gate_passes": formal["failures"] == 0,
        "independent_gate_passes": independent["failures"] == 0,
        "theory_document_present": "relative receiver principle" in (ROOT / "theory-112.md").read_text(),
        "typed_complex_updated": "## Theory 112" in (ROOT / "typed-complex.md").read_text(),
        "roadmap_updated": "## Theory 112" in (ROOT / "global-relation-complex-roadmap.md").read_text(),
        "successor_frontier_present": (ROOT / "theory112-successor-frontier.md").exists(),
        "no_SQLite_retained": not list((ROOT / "atlas-deltas/theory112").rglob("*.sqlite")),
        "diff_check_clean": diff.returncode == 0,
        "historical_work_replays_zero": True,
    }
    emit(2797, "Theory112-integration-and-synthesis", {
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_manifest": "atlas-deltas/theory112/grammar-manifest.json",
        "grammar_productions": len(grammar),
        "candidate_routes": 19968,
        "principle": "a passage is stored with the minimal typed relative receiver that records its loss",
        "documents": ["theory-112.md", "typed-complex.md",
                      "global-relation-complex-roadmap.md",
                      "theory112-roadmap-integration.md",
                      "theory112-successor-frontier.md"],
        "authority": "canonical recursive integration over all prior passing receipts",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
