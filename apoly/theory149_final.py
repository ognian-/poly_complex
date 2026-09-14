#!/usr/bin/env python3
"""Full assurance and scoped synthesis, Works 6700--6701."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import subprocess

from atlas_delta_adapter import digest_file
from theory149_assurance import base_compute
from theory149_common import ROOT, emit, materialize, phase_common


ENTRIES = {
    6700: ("theory149-full-campaign-assurance.md", "Theory 149 full campaign assurance", r"""
The complete pre-synthesis prefix, Works 6502--6699, has 198 unique
sequential commits and digest-valid zero-failure receipts.  Native federation,
interaction, search, Fermat, K2, metric, reflection, storage, and document
panels agree with 94 read-free checks, 77 warning-free Lean shadows, one
hundred prospective outcomes, 144 hostile rejections, and exact append-only
atlas/SQLite parity.  No historical Work was replayed.
"""),
    6701: ("theory-149.md", "Theory 149 synthesis", ""),
}
SLUGS = {6700: "Theory149-full-campaign-assurance", 6701: "Theory149-synthesis"}
PANEL = ROOT / "theory149-full-assurance-panel.json"
SYNTHESIS_PANEL = ROOT / "theory149-synthesis-panel.json"


def load(name):
    return json.loads((ROOT / name).read_text())


def integration_state():
    grammar = load("atlas-deltas/theory149/grammar-manifest.json")
    atlas_manifest = load("atlas-deltas/theory149/atlas/manifest.json")
    atlas_panel = load("theory149-atlas-integration-panel.json")["atlas"]
    documents = load("theory149-document-integration-panel.json")
    multiscale = load("theory149-multiscale-federation-panel.json")
    source_exact = digest_file(ROOT / grammar["delta_path"]) == grammar["delta_sha256"] and all(
        digest_file(ROOT / row["path"]) == row["file_sha256"] for row in atlas_manifest["deltas"].values())
    return {"grammar": {"count": grammar["target_length"], "digest": grammar["target_digest"]},
            "atlas": atlas_panel, "documents": documents, "multiscale": multiscale,
            "source_digests_exact": source_exact}


def python_compile():
    files = sorted((ROOT / "apoly").glob("*theory149*.py")) + [ROOT / "apoly/federated_atlas.py",
                                                                  ROOT / "apoly/typed_interactions.py",
                                                                  ROOT / "apoly/residual_proof_search.py"]
    run = subprocess.run(["python", "-Werror", "-m", "py_compile", *map(str, files)],
                         cwd=ROOT, text=True, capture_output=True)
    return {"returncode": run.returncode, "stdout": run.stdout, "stderr": run.stderr,
            "files": len(files), "clean": run.returncode == 0 and not run.stdout and not run.stderr}


def compute(last):
    assurance = base_compute(last)
    integration = integration_state()
    compilation = python_compile()
    return {"assurance": assurance, "integration": integration, "Python": compilation,
            "historical_work_replays": 0,
            "authority": "native panels plus read-free, formal, receipt, storage, and document assurance"}


def common_checks(work, data):
    assurance, integration = data["assurance"], data["integration"]
    ph = assurance["prospective_hostile"]
    atlas = integration["atlas"]
    return {**phase_common(work, ENTRIES[work][0]),
            "all_prefix_receipts": assurance["chain"]["all_exact"],
            "independent94": assurance["independent"]["check_count"] == 94 and not assurance["independent"]["failures"],
            "read_free": assurance["independent_audit"]["clean"],
            "formal77": assurance["formal"]["warning_free"] and assurance["formal"]["theorem_count"] == 77,
            "prospective100": ph["outcomes"] == 100 and ph["prospective_exact"],
            "hostile144": ph["hostile"] == 144 and ph["hostile_exact"],
            "grammar6259": integration["grammar"]["count"] == 6259,
            "atlas_counts": atlas["global_counts"] == {"nodes": 6917, "edges": 8136,
                "higher_cells": 4516, "proof_routes": 149224, "residual_signatures": 2097},
            "atlas_recursive": atlas["recursive_exact"] and atlas["prefix_exact"],
            "SQLite_exact": atlas["SQLite"]["semantic_digest"] == atlas["digest"],
            "lazy_exact": atlas["lazy"]["counts"] == atlas["global_counts"]
                          and atlas["lazy"]["semantic_payloads_copied"] == 0,
            "source_digests": integration["source_digests_exact"],
            "typed_integrated": all(integration["documents"]["typed"].values()),
            "roadmap_integrated": all(integration["documents"]["roadmap"].values()),
            "multiscale_zero_copy": integration["multiscale"]["payloads_copied"] == 0
                                    and integration["multiscale"]["SQLite_exact"],
            "Python_warning_free": data["Python"]["clean"],
            "no_replay": data["historical_work_replays"] == 0}


def synthesis_checks(data):
    text = (ROOT / "theory-149.md").read_text()
    required = (
        "Claim 149.200", "Scoped synthesis theorem", "170,890", "6,259",
        "rank-216", "rank-1,644", "degree-49 Kummer", "Gersten-exact",
        "residue", "normalized analytic period", "Fubini--Study",
        "Residual-directed proof-skeleton synthesis", "classic Hodge conjecture",
        "Freeze evidence, not ontology",
    )
    stops = ("integral Fermat saturation", "non-isotrivial deformation transport",
             "nonzero\nFermat higher-Chow cap", "general algebraic--analytic comparison",
             "classic Hodge conjecture")
    return {**common_checks(6701, data), "prefix199": data["assurance"]["chain"]["count"] == 199,
            "required_synthesis": all(x in text for x in required),
            "scope_stops_listed": all(x in text for x in stops),
            "three_clients": all(x in text for x in ("Fermat transport", "Mixed support closes", "metric--algebraic"))}


def run(work, write=False):
    if write and work == 6700:
        materialize(work, ENTRIES, SLUGS)
    if write and work == 6701:
        (ROOT / "work-6701.md").write_text(
            "# Work 6701 -- Theory 149 synthesis\n\n"
            "Claim 149.200 is established in [theory-149.md](theory-149.md). "
            "Machine-checkable scoped evidence: "
            "[Theory149-synthesis-v1.json](evidence/Theory149-synthesis-v1.json).\n\n"
            "> **Freeze evidence, not ontology.**\n")
    data = compute(work - 1)
    checks = common_checks(work, data) if work == 6700 else synthesis_checks(data)
    if work == 6700:
        checks["prefix198"] = data["assurance"]["chain"]["count"] == 198
    if write:
        (PANEL if work == 6700 else SYNTHESIS_PANEL).write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit({"work": work, "checks": result["checks"]})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(6700, 6701), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
