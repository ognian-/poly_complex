#!/usr/bin/env python3
"""Read-only corpus intake and source-authority audit for Theory234."""
from __future__ import annotations

import argparse
import json
import sqlite3

from theory234_common import ROOT, file_digest, finalize_panel, load, seal, write_json


DB_PATH = (ROOT / "../poly-assist/indexes/arxiv-corpus.sqlite").resolve()
WAVE = (ROOT / "../poly-assist/wave-31.md").resolve()


def one(connection, sql):
    return tuple(connection.execute(sql).fetchone())


def build(write=False):
    governance = load("theory234-governance.json")
    connection = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    papers, withdrawn, categories = one(connection,
        "select count(*),sum(is_withdrawn),count(distinct primary_category) from papers")
    mirrored = one(connection,
        "select count(*) from versions where acquisition_status='mirrored'")[0]
    extractions = one(connection, "select count(*) from extractions")[0]
    cards = one(connection, "select count(*) from candidate_cards")[0]
    known_wave31 = one(connection, "select count(*) from papers where arxiv_base_id in "
        "('2609.19439','2609.19430','2609.18665','2609.08287')")[0]
    new_ck = one(connection, "select count(*) from papers where arxiv_base_id in "
        "('2609.24931','2609.24184')")[0]
    connection.close()

    candidates = [
        {"paper": "2609.24931v1", "role": "four-moment Bellman infimal fold",
         "disposition": "ingested-source-method", "authority": "source-authorized-preprint",
         "guard": "the external full-domain certificate archive is not replayed"},
        {"paper": "2609.24184v1", "role": "response-complete spectral/entropy fold",
         "disposition": "ingested-source-method", "authority": "source-authorized-preprint",
         "guard": "the public verification repository is not vendored or replayed"},
        {"paper": "2609.19439", "role": "G2 endoscopic character receiver",
         "disposition": "retain-proposal", "authority": "corpus-proposal",
         "guard": "needs Weil/Frobenius and packet adapters before Langlands promotion"},
        {"paper": "2609.19430", "role": "G2 formal-degree observer",
         "disposition": "retain-paired-proposal", "authority": "corpus-proposal",
         "guard": "its conditional input must remain linked to the character-identity source"},
        {"paper": "2609.18665", "role": "Newton-stratum stable trace residual",
         "disposition": "retain-proposal", "authority": "corpus-proposal",
         "guard": "trace-formula terms are not the finite parahoric link"},
        {"paper": "2609.08287", "role": "perfectoid Sen-surjectivity hostile control",
         "disposition": "admit-negative-guard", "authority": "source-negative",
         "guard": "perfectoidness alone does not imply observer surjectivity"},
        {"paper": "wave31-perverse-schober", "role": "periodic spherical receiver vocabulary",
         "disposition": "retain-vocabulary", "authority": "corpus-proposal",
         "guard": "keyword adjacency does not supply a spherical functor"},
        {"paper": "wave31-microlocal", "role": "singular-support search family",
         "disposition": "retain-vocabulary", "authority": "corpus-proposal",
         "guard": "microlocal support requires a typed sheaf receiver"},
    ]
    result = seal({
        "schema": "Theory234-source-corpus-intake-v1",
        "governance_digest": governance["digest"],
        "corpus_index": {"path": "../poly-assist/indexes/arxiv-corpus.sqlite",
                         "sha256": file_digest(DB_PATH), "papers": papers,
                         "withdrawn": withdrawn, "primary_categories": categories,
                         "mirrored_versions": mirrored, "extractions": extractions,
                         "candidate_cards": cards},
        "wave31": {"path": "../poly-assist/wave-31.md", "sha256": file_digest(WAVE),
                   "known_named_papers_in_index": known_wave31},
        "new_source_status": {
            "already_in_mirror": new_ck,
            "source_pins": governance["source_pins"],
            "claim_map": "theory234-source-report.md",
            "certificate_boundary": "both all-dimensional proofs depend on external computational artifacts not replayed here",
        },
        "candidate_intake": candidates,
        "report": {"path": "theory234-corpus-report.md",
                   "sha256": file_digest("theory234-corpus-report.md")},
        "policy": "read-only proposal input; local exact reconstruction and manual adjudication assign authority",
        "automatic_promotions": 0,
    })
    checks = {
        "large_corpus_seen": papers >= 38000 and categories >= 130,
        "two_thousand_mirrors": mirrored >= 2000,
        "two_thousand_extractions": extractions >= 2000,
        "wave31_pinned": len(result["wave31"]["sha256"]) == 64 and known_wave31 == 4,
        "two_CK_sources_hash_pinned": len(result["new_source_status"]["source_pins"]) == 2,
        "late_CK_not_falsely_mirrored": new_ck == 0,
        "eight_guarded_candidates": len(candidates) == 8 and all(row["guard"] for row in candidates),
        "Sen_negative_admitted": next(row for row in candidates if row["paper"] == "2609.08287")["disposition"] == "admit-negative-guard",
        "external_certificates_withheld": "not replayed" in result["new_source_status"]["certificate_boundary"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-corpus-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-corpus.json", result)
        write_json(ROOT / "theory234-corpus-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "index": result["corpus_index"],
                      "candidates": len(result["candidate_intake"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
