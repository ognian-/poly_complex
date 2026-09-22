#!/usr/bin/env python3
"""Pinned-source audit and read-only assistant-corpus intake for Theory233."""
from __future__ import annotations

import argparse
import json
import sqlite3
import tarfile

from theory233_common import ROOT, file_digest, finalize_panel, load, seal, tree_digest, write_json


DB_PATH = (ROOT / "../poly-assist/indexes/arxiv-corpus.sqlite").resolve()


def query_one(connection, sql):
    row = connection.execute(sql).fetchone()
    return tuple(row)


def build(write=False):
    governance = load("theory233-governance.json")
    with tarfile.open((ROOT / "../poly-assist/sources/arxiv/2609.03784v1/source/recovered.tex").resolve()) as archive:
        mf = archive.extractfile("main.tex").read().decode(errors="replace")
    db = (ROOT / "../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex").resolve().read_text(errors="replace")
    parahoric = (ROOT / "../poly-assist/sources/arxiv/2609.05123v1/source/parahoric_motivic_arxiv.tex").resolve().read_text(errors="replace")
    schober = (ROOT / "../poly-assist/sources/arxiv/2609.19692v1/source/1_introduction.tex").resolve().read_text(errors="replace")
    solid = (ROOT / "../poly-assist/sources/arxiv/2403.01951v2/source/descent.tex").resolve().read_text(errors="replace")
    source_audits = {
        "matrix_factorization": {"markers": {"boundary_bulk": "boundary--bulk" in mf,
                                                 "augmentation": "augmentation lattice" in mf,
                                                 "tensor": "Thom--Sebastiani" in mf}},
        "geometric_DB": {"markers": {"Abel_Jacobi": "Abel-Jacobi" in db,
                                        "blowup": "\\mathrm{Bl}_{\\tilde{C}}" in db,
                                        "double": "double Deligne-Beilinson" in db}},
        "parahoric": {"markers": {"equivalence": "canonical equivalence" in parahoric,
                                     "convolution": "monoidal with respect to convolution" in parahoric,
                                     "nearby": "nearby cycles" in parahoric}},
        "schober": {"markers": {"spherical": "spherical monad" in schober.lower(),
                                   "periodic": "periodic" in schober.lower(),
                                   "schober": "schober" in schober.lower()}},
        "solid": {"markers": {"dualizable": "dualizable" in solid,
                                 "limits": "commutes with limits" in solid,
                                 "hyperdescent": "hypercomplete $v$-sheaf" in solid}},
    }
    connection = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    papers, withdrawn, category_count = query_one(connection,
        "select count(*),sum(is_withdrawn),count(distinct primary_category) from papers")
    mirrored = query_one(connection,
        "select count(*) from versions where acquisition_status='mirrored'")[0]
    extractions = query_one(connection, "select count(*) from extractions")[0]
    cards = query_one(connection, "select count(*) from candidate_cards")[0]
    connection.close()
    candidates = [
        {"paper": "2609.10437v1", "role": "condensed cubical receiver", "disposition": "retain-proposal",
         "guard": "faithful translation is not the benchmark finite-free comparison"},
        {"paper": "math-0112247v1", "role": "Hodge hostile control", "disposition": "retain-control",
         "guard": "a special complex torus does not transfer its obstruction to split octics"},
        {"paper": "2502.14993v2", "role": "partial trace adapter", "disposition": "retain-proposal",
         "guard": "kernel-image trace hypotheses must be checked in each atlas receiver"},
        {"paper": "2609.20030v1", "role": "isospectral nonidentification control", "disposition": "admit-method",
         "guard": "spectra guide search but incidence witnesses decide identification"},
        {"paper": "2609.20002v1", "role": "p-adic digit valuation adapter", "disposition": "retain-proposal",
         "guard": "no primality classifier follows from the valuation formula alone"},
        {"paper": "2609.20632v1", "role": "higher-interaction analogy", "disposition": "retain-analogy",
         "guard": "phase-reduction interactions are not typed-complex higher cells without an adapter"},
    ]
    result = seal({
        "schema": "Theory233-source-corpus-intake-v1",
        "governance_digest": governance["digest"], "source_audits": source_audits,
        "corpus_index": {"path": "../poly-assist/indexes/arxiv-corpus.sqlite",
                         "sha256": file_digest(DB_PATH), "papers": papers,
                         "withdrawn": withdrawn, "primary_categories": category_count,
                         "mirrored_versions": mirrored, "extractions": extractions,
                         "candidate_cards": cards},
        "candidate_intake": candidates,
        "report": {"path": "theory233-corpus-report.md",
                   "sha256": file_digest("theory233-corpus-report.md")},
        "policy": "read-only proposal input; local exact reconstruction and manual adjudication assign authority",
        "automatic_promotions": 0,
    })
    checks = {
        "five_source_families": len(source_audits) == 5,
        "all_source_markers": all(all(row["markers"].values()) for row in source_audits.values()),
        "large_corpus_seen": papers >= 38000 and category_count >= 130,
        "at_least_two_thousand_mirrors": mirrored >= 2000,
        "at_least_two_thousand_extractions": extractions >= 2000,
        "candidate_cards_present": cards >= 30,
        "six_scoped_candidates": len(candidates) == 6 and all(row["guard"] for row in candidates),
        "isospectral_control_admitted": next(row for row in candidates if row["paper"] == "2609.20030v1")["disposition"] == "admit-method",
        "report_pinned": len(result["report"]["sha256"]) == 64,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-corpus-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-corpus.json", result)
        write_json(ROOT / "theory233-corpus-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "index": result["corpus_index"],
                      "candidates": len(result["candidate_intake"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
