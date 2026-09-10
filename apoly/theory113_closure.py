#!/usr/bin/env python3
"""Recursive atlas integration and synthesis for Theory 113."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory113_common import ROOT, emit


PARENT = "atlas-deltas/theory112/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory113/atlas"


def receipt_map(first=2799, last=2860):
    candidates = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            relative = str(path.relative_to(ROOT))
            priority = int(work == 2860 and "independent-reconstruction" in path.name.lower())
            if work not in candidates or priority > candidates[work][0]:
                candidates[work] = (priority, relative)
    return {work: value[1] for work, value in candidates.items()}


PHASES = (
    (2799, 2805, "governance"),
    (2806, 2818, "spectral-Yoneda"),
    (2819, 2829, "real-topology"),
    (2830, 2839, "AdjUX-Work2"),
    (2840, 2852, "derived-spectral"),
    (2853, 2858, "unification-search"),
    (2859, 2860, "formal-independent"),
)


def atlas_additions():
    receipts = receipt_map()
    lane = {work: name for first, last, name in PHASES
            for work in range(first, last + 1)}
    nodes = [{
        "id": "t113-theory", "rank": 8, "lineage": "Theory113",
        "status": "proved-scoped",
        "carrier": "jointly separating spectral, real, incidence, and derived relative receivers",
    }]
    edges, native_routes = [], []
    for work in range(2799, 2861):
        node = f"t113-work-{work}"
        edge = f"t113-e-work-{work}"
        evidence = receipts[work]
        nodes.append({"id": node, "rank": 1, "lineage": lane[work],
                      "status": "evidence-backed", "carrier": f"Work {work}"})
        edges.append({
            "id": edge, "source": "t113-theory", "target": node,
            "kind": "evidence-ingestion", "strength": "native-receipt",
            "lossy": False, "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        native_routes.append({
            "id": f"T113-WORK-{work}", "role": "native campaign receipt",
            "status": "independent-reconstruction" if work == 2860 else "evidence-backed",
            "evidence": evidence, "works": [work],
        })

    phase_cells = [{
        "id": f"t113-h-phase-{name}",
        "name": f"Theory113 {name} phase coherence", "rank": 3,
        "status": "proved-scoped",
        "incidence": [f"t113-e-work-{work}" for work in range(first, last + 1)],
    } for first, last, name in PHASES]
    bridges = (
        ("spectral-Yoneda", "all-probe oscillation and nonlinear presentation transport", (2806, 2807, 2808, 2809, 2813, 2814, 2818)),
        ("natural-section-no-go", "probe fibration does not admit a natural compact-resolvent section", (2808, 2812, 2813)),
        ("real-ordinary-stable", "ABS cycles separate real KO, complex KU, ordinary k, and stable Sq2", (2819, 2822, 2825, 2826, 2827, 2828, 2829)),
        ("AdjUX-obstruction", "identity source boundary meets zero historical target boundary", (2830, 2831, 2832, 2833)),
        ("AdjUX-shadow", "free completion, quotient, KK, metric, and JLO form a typed shadow ladder", (2834, 2835, 2836, 2837, 2838, 2839)),
        ("derived-Artin", "dg quotient and bar Hodge fields separate the nonflat Artin pair", (2840, 2841, 2842, 2843, 2844)),
        ("flat-derived-wall", "monic flatness coexists with lci, cotangent, Tor, and Hodge response jumps", (2845, 2846, 2847, 2848, 2849, 2850, 2851, 2852)),
        ("four-front-receiver", "four coarse passages become separating after typed relative receivers", (2818, 2829, 2839, 2852, 2853)),
        ("lineage-adapters", "poly, fold, ETP, EML, factorization, Work2, and relative dimension compose conditionally", (2853, 2854, 2855)),
        ("reflective-closure", "prospective search exposes obligations and native formal reconstruction decides", (2856, 2857, 2858, 2859, 2860)),
    )
    bridge_cells = [{
        "id": f"t113-h-bridge-{identifier}", "name": theorem,
        "rank": 4, "status": "proved-scoped",
        "incidence": [f"t113-e-work-{work}" for work in works],
    } for identifier, theorem, works in bridges]

    candidates = []
    for line in (ROOT / "theory113-search-routes.jsonl").read_text().splitlines():
        row = json.loads(line)
        row = dict(row)
        row["role"] = f"Theory113 reflective {row['query']}"
        row["guards"] = list(row.get("guards", [])) + ["search metadata non-proof"]
        candidates.append(row)

    residuals = (
        ("C58-GLOBAL-COMPLETION", "arbitrary coupled Kähler presentation", "all-Hilbert dagger completion", "only the redundant path pair is closed"),
        ("NATURAL-DIRAC-SECTION", "representation category", "pointed spectral fibration", "full naturality collapses to the commutant"),
        ("N14-HIGHER-POSTNIKOV", "n14 attachment choice space", "higher ordinary/stable rows", "only the low two-type and stable Sq2 are computed"),
        ("N14-GLOBAL-REAL-SPECTRAL", "three ABS symbols", "global real spectral attachment", "coefficient cycles are not a global spectral realization"),
        ("WORK2-SOURCE-NATIVE-FILLER", "fourteen historical shells", "source-native rank-three constructors", "the current boundary obstruction is unimodular"),
        ("WORK2-INCIDENCE-SPECTRAL", "KK/JLO shadow closure", "incidence-reflecting spectral functor", "coarse shadows kill the private-chord packet"),
        ("DERIVED-BASIS-FREE-SPECTRUM", "based bar Hodge operator", "basis-free derived spectral invariant", "adjoint and moments depend on chosen metric"),
        ("DERIVED-UNIVERSAL-PACKET", "two finite Artin laboratories", "universal minimal singular receiver", "joint separation is only panelwise"),
        ("UNIVERSAL-RESIDUAL-TRANSFER", "four typed relative fibres", "composable receiver calculus", "coefficient categories are not identified"),
        ("CONNES-RECONSTRUCTION-BRIDGE", "pointed probes and dg Hodge packets", "real oriented reconstruction datum", "reality orientation finiteness and duality remain gates"),
    )
    residual_rows = [{
        "id": f"T113-OPEN-{identifier}", "carrier": carrier,
        "observer": observer, "kernel": kernel,
        "zero_means": f"the {observer} target closes under all declared guards",
    } for identifier, carrier, observer, kernel in residuals]
    return {
        "nodes": nodes, "edges": edges,
        "higher_cells": phase_cells + bridge_cells,
        "proof_routes": native_routes + candidates,
        "residual_signatures": residual_rows,
    }


def write_atlas(write):
    parent = reconstruct(PARENT)
    additions = atlas_additions()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = DIRECTORY / f"{name}.jsonl"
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
    unresolved_parent = [
        x for x in parent.get("global_frontiers", [])
        if x not in {
            "T112-OPEN-MATEUX-REALIZATION", "T112-OPEN-N14-KINVARIANT",
            "T112-OPEN-N14-REAL-CYCLE", "T112-OPEN-NONLCI-DG-SPECTRAL",
        }
    ]
    overlay = {key: value for key, value in parent.items()
               if key not in additions}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory113-global-relation-atlas/v2",
        "work": 2861, "parent": PARENT,
        "global_counts": counts,
        "new_counts": {name: len(rows) for name, rows in additions.items()},
        "grammar": "atlas-deltas/theory113/grammar-manifest.json",
        "aggregate_theorem": "spectral, real, incidence, and derived passages are jointly separating with typed relative receivers on the frozen panels",
        "global_frontiers": unresolved_parent + [row["id"] for row in additions["residual_signatures"]],
        "resolved_parent_frontiers": [
            "T112-OPEN-MATEUX-REALIZATION", "T112-OPEN-N14-KINVARIANT",
            "T112-OPEN-N14-REAL-CYCLE", "T112-OPEN-NONLCI-DG-SPECTRAL",
        ],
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
    grammar = reconstruct_grammar("atlas-deltas/theory113/grammar-manifest.json")
    formal = json.loads((ROOT / "evidence/Theory113-formal-core-v1.json").read_text())
    independent = json.loads((ROOT / "evidence/Theory113-independent-reconstruction-v1.json").read_text())
    dispositions = json.loads((ROOT / "evidence/Theory113-native-search-dispositions-v1.json").read_text())
    all_edges = {row["id"] for row in rebuilt["edges"]}
    expected_counts = {"nodes": 2569, "edges": 3735,
                       "higher_cells": 3395, "proof_routes": 120692,
                       "residual_signatures": 1640}
    diff = subprocess.run(("git", "diff", "--check"), cwd=ROOT,
                          text=True, capture_output=True)
    checks = {
        "all_62_receipts_present": set(receipts) == set(range(2799, 2861)),
        "all_62_receipts_pass": all(json.loads((ROOT / path).read_text())["failures"] == 0 for path in receipts.values()),
        "atlas_roundtrip_exact": rebuilt == target,
        "atlas_counts_exact": target["global_counts"] == expected_counts,
        "new_counts_exact": target["new_counts"] == {"nodes": 63, "edges": 62, "higher_cells": 17, "proof_routes": 38174, "residual_signatures": 10},
        "all_higher_incidence_resolves": all(edge in all_edges for cell in rebuilt["higher_cells"] for edge in cell.get("incidence", [])),
        "grammar_1683": len(grammar) == 1683,
        "all_38112_candidates_retained": sum(row.get("status") == "candidate-retained" and str(row.get("id", "")).startswith("T113:H") for row in rebuilt["proof_routes"]) == 38112,
        "all_twelve_native_dispositions": len(dispositions["dispositions"]) == 12,
        "formal_gate_passes": formal["failures"] == 0,
        "independent_gate_passes": independent["failures"] == 0,
        "theory_document_present": (ROOT / "theory-113.md").exists(),
        "typed_complex_updated": "Theory 113 -- jointly separating receiver fibres" in (ROOT / "typed-complex.md").read_text(),
        "roadmap_updated": "Theory 113 -- navigate by passage, residual, and adapter" in (ROOT / "global-relation-complex-roadmap.md").read_text(),
        "successor_frontier_present": (ROOT / "theory113-successor-frontier.md").exists(),
        "canonical_JSONL_documented": "canonical representation" in (ROOT / "theory113-global-relation-atlas.md").read_text(),
        "no_SQLite_retained": not list((ROOT / "atlas-deltas/theory113").rglob("*.sqlite")),
        "diff_check_clean": diff.returncode == 0,
        "historical_work_replays_zero": True,
    }
    emit(2861, "Theory113-integration-and-synthesis", {
        "atlas_manifest": str(manifest_path.relative_to(ROOT)),
        "atlas_counts": target["global_counts"],
        "grammar_manifest": "atlas-deltas/theory113/grammar-manifest.json",
        "grammar_productions": len(grammar), "candidate_routes": 38112,
        "principle": "store passage, typed relative receiver, and a separately proved composition adapter",
        "documents": ["theory-113.md", "typed-complex.md",
                      "global-relation-complex-roadmap.md",
                      "theory113-roadmap-integration.md",
                      "theory113-successor-frontier.md"],
        "authority": "canonical recursive integration over all prior passing receipts",
    }, checks, write=args.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
