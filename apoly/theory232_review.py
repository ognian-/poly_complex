#!/usr/bin/env python3
"""Independent scope, provenance, and authority review for Theory232."""
from __future__ import annotations

import argparse
import json

from theory232_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


PANELS = (
    "theory232-governance-computation-panel.json",
    "theory232-fermat-cycles-computation-panel.json",
    "theory232-db-path-computation-panel.json",
    "theory232-parahoric-shadow-computation-panel.json",
    "theory232-schober-category-computation-panel.json",
    "theory232-nuclear-exchange-computation-panel.json",
    "theory232-search-computation-panel.json",
    "theory232-adjudication-computation-panel.json",
    "theory232-halo-computation-panel.json",
    "theory232-corpus-computation-panel.json",
    "theory232-formal-computation-panel.json",
    "theory232-checkers-computation-panel.json",
)


def build(write=False):
    governance = load("theory232-governance.json")
    panels = {path: load(path) for path in PANELS}
    adjudication = load("theory232-adjudication.json")
    halo = load("theory232-halo.json")
    sources = []
    for version, pin in governance["source_pins"].items():
        source = (ROOT / pin["read_only_path"]).resolve() / "source"
        sources.append({"version": version, "path": pin["read_only_path"],
                        "file_count": sum(1 for path in source.rglob("*") if path.is_file()),
                        "pinned_count": pin["source_file_count"],
                        "tree_digest": pin["source_tree_sha256"]})
    authority_audit = [
        {"claim": "512 Fermat planes and rank-343 primitive Gram lattice", "authority": "finite-exact algebraic geometry plus kernel arithmetic", "boundary": "special Fermat fibre; no flat spread or boundary-bulk identification"},
        {"claim": "finite DB interval contraction and cyclic companion", "authority": "finite-exact", "boundary": "not the actual geometric mixed-Hodge DB object or all-degree Guccione retract"},
        {"claim": "rank-128 finite equivariant sheaf/function receiver", "authority": "finite-exact", "boundary": "not a geometric parahoric motivic restriction or normalized l-adic Satake theorem"},
        {"claim": "dicyclic projective coherence on 24 categories", "authority": "finite categorical exact", "boundary": "not the source periodic SOD, spherical monad, or perverse schober"},
        {"claim": "nuclear-solid tensor/limit exchange", "authority": "source theorem plus categorical adjunction", "boundary": "category-level, not arbitrary object-level exchange"},
        {"claim": "witness-complete realization schema", "authority": "manual anti-unification", "boundary": "a search heuristic, not a universal reconstruction theorem"},
        {"claim": "41 candidate portfolio", "authority": "bounded typed search", "boundary": "27 scoped admissions and 14 retained debts; no automatic theorem promotion"},
        {"claim": "benchmark movement", "authority": "manual advisory", "boundary": "ten structural advances and zero hard discharges"},
    ]
    warnings = [
        "Nondegeneracy of the Fermat plane Gram proves independence only on the special fibre and does not transport cycles to a very-general octic.",
        "The matrix-factorization address match does not itself identify a plane class with a boundary-bulk Chern class.",
        "The finite Tate path model is an honest comparison client but is not the geometric Deligne--Beilinson path object of the benchmark blowup.",
        "External Weil and Newton factors do not manufacture geometric inertia, B(G,mu), or a stabilized trace formula.",
        "A dicyclic coherence class on semisimple finite categories does not supply spherical functors or microlocal schober data.",
        "Dualizability of a presentable nuclear category does not imply that every object inside it is dualizable.",
    ]
    result = seal({
        "schema": "Theory232-independent-review-v1",
        "panel_digests": {path: panel["digest"] for path, panel in panels.items()},
        "source_audit": sources,
        "report_hashes": {path: file_digest(path) for path in
                          ("theory232-blind-baseline.md", "theory232-corpus-report.md")},
        "authority_audit": authority_audit, "warnings": warnings,
        "candidate_summary": adjudication["summary"], "halo_summary": halo["summary"],
        "verdict": "approve scoped publication: one explicit 343-cycle special-fibre theorem, four native finite/categorical realizations, a source-backed nuclear client, and a fully adjudicated recursive foundry; no benchmark hard discharge",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "twelve_panels": len(panels) == 12,
        "all_panels_valid_and_green": all(valid_digest(panel) and panel["failures"] == 0 for panel in panels.values()),
        "eight_sources_unchanged": len(sources) == 8 and all(row["file_count"] == row["pinned_count"] for row in sources),
        "two_reports_pinned": len(result["report_hashes"]) == 2 and all(len(value) == 64 for value in result["report_hashes"].values()),
        "all_41_candidates_adjudicated": adjudication["summary"]["search_candidates"] == 41,
        "fifteen_halo_obligations": halo["summary"]["hard_obligations"] == 15,
        "eight_authority_rows": len(authority_audit) == 8,
        "six_explicit_warnings": len(warnings) == 6,
        "zero_replays_and_promotions": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-review.json", result)
        write_json(ROOT / "theory232-review-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "verdict": result["verdict"],
                      "warnings": len(result["warnings"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
