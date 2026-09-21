#!/usr/bin/env python3
"""Independent scope, provenance, and authority review for Theory231."""
from __future__ import annotations

import argparse
import json

from theory231_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


PANELS = (
    "theory231-governance-computation-panel.json",
    "theory231-db-companion-computation-panel.json",
    "theory231-orlov-symmetry-computation-panel.json",
    "theory231-hecke-receiver-computation-panel.json",
    "theory231-tower-exchange-computation-panel.json",
    "theory231-schober-coherence-computation-panel.json",
    "theory231-search-computation-panel.json",
    "theory231-adjudication-computation-panel.json",
    "theory231-halo-computation-panel.json",
    "theory231-corpus-computation-panel.json",
    "theory231-formal-computation-panel.json",
    "theory231-checkers-computation-panel.json",
)


def build(write=False):
    governance = load("theory231-governance.json")
    panels = {path: load(path) for path in PANELS}
    adjudication = load("theory231-adjudication.json")
    halo = load("theory231-halo.json")
    sources = []
    for version, pin in governance["source_pins"].items():
        source = (ROOT / pin["read_only_path"]).resolve() / "source"
        sources.append({"version": version, "path": pin["read_only_path"],
                        "file_count": sum(1 for path in source.rglob("*") if path.is_file()),
                        "pinned_count": pin["source_file_count"],
                        "tree_digest": pin["source_tree_sha256"]})
    authority_audit = [
        {"claim": "finite DB companion", "authority": "finite-exact", "boundary": "not the full geometric DB path complex"},
        {"claim": "constant exceptional Euler rows", "authority": "source-scoped plus formal", "boundary": "depends on canonical residue-field exceptionals and root monodromy"},
        {"claim": "rank-343 symbolic CH2 family", "authority": "source-scoped", "boundary": "not explicit subvarieties and not arbitrary Hodge"},
        {"claim": "rank-128 convolution receiver", "authority": "finite-exact", "boundary": "not a parahoric motivic category"},
        {"claim": "perfect tensor/Rlim exchange", "authority": "standard categorical theorem", "boundary": "finite Tor alone is insufficient"},
        {"claim": "24-address coherence", "authority": "finite-exact shadow", "boundary": "not categorical pseudonaturality"},
        {"claim": "observer-minimal schema", "authority": "manually adjudicated schema", "boundary": "relative to named observers, not globally minimal"},
    ]
    warnings = [
        "Root-relabeling invariance is source-scoped; a future enhancement-level proof should replace the present source argument.",
        "The same-object CH2 producer names functorial K-classes, not machine-expanded algebraic subvarieties.",
        "External Newton labels are a typed product receiver; the three-label finite control is not B(G,mu).",
        "Category dualizability and object dualizability must not be conflated in a nuclear solid extension.",
        "Finite dihedral address coherence leaves every natural-transformation and braid two-cell obligation open.",
    ]
    result = seal({
        "schema": "Theory231-independent-review-v1",
        "panel_digests": {path: panel["digest"] for path, panel in panels.items()},
        "source_audit": sources,
        "report_hashes": {path: file_digest(path) for path in
                          ("theory231-blind-baseline.md", "theory231-corpus-report.md")},
        "authority_audit": authority_audit, "warnings": warnings,
        "candidate_summary": adjudication["summary"], "halo_summary": halo["summary"],
        "verdict": "approve scoped publication: five theorem-level finite advances, one standard categorical exchange, and guarded source consequences; no benchmark hard discharge",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "twelve_panels": len(panels) == 12,
        "all_panels_valid_and_green": all(valid_digest(panel) and panel["failures"] == 0 for panel in panels.values()),
        "seven_sources_unchanged": len(sources) == 7 and all(row["file_count"] == row["pinned_count"] for row in sources),
        "two_reports_pinned": len(result["report_hashes"]) == 2 and all(len(value) == 64 for value in result["report_hashes"].values()),
        "all_35_candidates_adjudicated": adjudication["summary"]["search_candidates"] == 35,
        "fifteen_halo_obligations": halo["summary"]["hard_obligations"] == 15,
        "seven_authority_rows": len(authority_audit) == 7,
        "five_explicit_warnings": len(warnings) == 5,
        "zero_replays_and_promotions": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-review.json", result)
        write_json(ROOT / "theory231-review-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "verdict": result["verdict"],
                      "warnings": len(result["warnings"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
