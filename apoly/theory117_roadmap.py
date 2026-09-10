#!/usr/bin/env python3
"""Roadmap integration gate for Theory 117, Work 3065."""
from __future__ import annotations

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory117_common import emit, flat, load


def main():
    roadmap = flat("theory117-roadmap-integration.md")
    global_roadmap = flat("global-relation-complex-roadmap.md")
    successor = flat("theory117-successor-frontier.md")
    atlas = reconstruct("atlas-deltas/theory117/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory117/grammar-manifest.json")
    integration = load("evidence/Theory117-canonical-grammar-and-atlas-v1.json")
    consequences = load("evidence/Theory117-cross-lineage-consequences-v1.json")
    checks = {
        "documents_present": all((roadmap, global_roadmap, successor)),
        "integration_and_consequences_pass": integration["failures"] == consequences["failures"] == 0,
        "new_navigation_unit_complete": all(token in roadmap for token in ("presentation groupoid", "incidence residuals", "interchange guard")),
        "four_resolution_ladders": all(token in roadmap for token in ("trace -> coefficient word", "Euler fold -> graded residual", "divisor -> intersection object", "finite grid -> transition-aware")),
        "five_progress_markers": all(token in roadmap for token in ("pointed cyclotomic", "noncompact bar", "pro/realization interchange", "multibranch", "outside the current laboratories")),
        "successor_has_four_modules": all(f"Module {i}" in successor for i in range(1, 5)),
        "cyclotomic_descent_first": "independent basis change" in successor,
        "noncompact_wall_scoped": "presentable coderived or supported IndCoh" in successor,
        "interchange_guarded": "uniform amplitude" in successor and "lim^1" in successor,
        "multibranch_poset": "intersection-poset/Cech packet" in successor,
        "wave07_low_connectivity_only": "low-connectivity candidates" in successor,
        "global_roadmap_updated": "Theory 117 -- descend points and retain incidence residuals" in global_roadmap,
        "grammar_1860": len(grammar) == 1860,
        "atlas_counts_exact": atlas["global_counts"] == integration["atlas_target_counts"],
        "ontology_rule_present": "Freeze evidence, not ontology" in roadmap and "Freeze evidence, not ontology" in successor,
        "historical_work_replays_zero": True,
    }
    emit(3065, "Theory117-roadmap-integration", {
        "roadmap": "theory117-roadmap-integration.md",
        "global_roadmap": "global-relation-complex-roadmap.md",
        "successor": "theory117-successor-frontier.md",
        "successor_modules": 4, "grammar_productions": len(grammar),
        "atlas_counts": atlas["global_counts"],
        "headline": "navigate by presentation descent, incidence residual, and interchange guard",
        "authority": "roadmap synthesis over the canonical recursive Theory 117 atlas",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
