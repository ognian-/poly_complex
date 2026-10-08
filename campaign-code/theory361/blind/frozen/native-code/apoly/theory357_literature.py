"""Federated advisory source retrieval; source cards never become native inputs."""
from __future__ import annotations

import json
from pathlib import Path
import re
import sqlite3

import september_intake as intake
import theory356_intake_backlog as backlog

ROOT = Path(__file__).resolve().parents[1]
LIBRARIES = ("literature/september-2026", "literature/october-2026-high-value")


def card_query(question, *, root, limit=8):
    """Keep several mechanisms from a paper, preferring all-term lexical hits."""
    intake.text(question, "question")
    intake.literal_int(limit, "limit", 1, 100)
    root = Path(root).resolve()
    manifests = intake.load_shard_manifests(root)
    census, assignments = intake.load_assignments(root)
    database = root / "search.sqlite"
    intake.require(database.exists(), "intake index missing; explicitly rebuild it")
    connection = sqlite3.connect(database.as_uri() + "?mode=ro&immutable=1", uri=True)
    try:
        metadata = {k: json.loads(v) for k, v in connection.execute("SELECT key,value FROM index_meta")}
        intake._check_index_metadata(metadata, manifests, census, root)
        exact = re.fullmatch(r"\d{4}\.\d{4,5}(?:v\d+)?", question.strip())
        hits = []
        mode = "all-terms-first; OR fallback; BM25; multiple mechanisms per paper"
        if exact:
            identifier = exact.group()
            rows = connection.execute(
                "SELECT payload,0 FROM cards WHERE paper_id=? OR paper_id LIKE ? ORDER BY mechanism_id LIMIT ?",
                (identifier, identifier + "v%", limit))
            hits = [dict(json.loads(payload), retrieval_score=score) for payload, score in rows]
            mode = "exact paper ID/version lookup; multiple mechanisms per paper"
        else:
            expression = intake._fts_expression(question)
            seen = set()
            for clause in (expression.replace(" OR ", " AND "), expression):
                if not clause:
                    continue
                rows = connection.execute(
                    "SELECT c.payload,bm25(cards_fts) FROM cards_fts JOIN cards c "
                    "ON c.mechanism_id=cards_fts.mechanism_id WHERE cards_fts MATCH ? "
                    "ORDER BY bm25(cards_fts),c.mechanism_id LIMIT ?", (clause, limit))
                for payload, score in rows:
                    card = json.loads(payload)
                    if card["mechanism_id"] not in seen:
                        seen.add(card["mechanism_id"])
                        hits.append(dict(card, retrieval_score=score,
                                         lexical_match="all-terms" if " AND " in clause else "OR-fallback"))
                if len(hits) >= limit:
                    break
            hits = hits[:limit]
        for card in hits:
            card.update(authority="advisory-source-scoped", automatic_promotions=0,
                        composable=False, input_objects_supplied=False, record_to_port_binding=False)
    finally:
        connection.close()
    count = intake.verify_issued_source_pins(hits, assignments)
    return {"root": str(root), "matches": hits, "ranking": mode,
            "index": metadata, "issued_source_files_checked": count,
            "native_checker_calls": 0, "automatic_promotions": 0}


def federate(question, *, limit=4, libraries=LIBRARIES, include_slots=True):
    intake.text(question, "question")
    intake.literal_int(limit, "limit", 1, 16)
    services = []
    for library in libraries:
        root = ROOT / library
        cards = card_query(question, root=root, limit=limit)
        papers = intake.query_papers(question, root=root, limit=limit)
        services.append({"library": library, "mechanisms": cards, "paper_leads": papers})
    slots = None
    if include_slots:
        identifier = question.strip()
        exact = re.fullmatch(r"\d{4}\.\d{4,5}(?:v\d+)?", identifier)
        # Bare arXiv IDs also reach explicitly versioned original receipts.
        slots = backlog.query(question, limit=limit)
    return {"schema": "Theory357FederatedSourceCandidates-v1", "question": question,
            "libraries": services, "original_slots": slots,
            "authority": "advisory retrieval with source provenance; no native input or theorem transport",
            "automatic_promotions": 0, "composable": False, "native_checker_calls": 0,
            "no_path_claimed": False,
            "bounds": {"per_library_card_limit": limit, "per_library_paper_limit": limit,
                       "original_slot_limit": limit, "cross_card_composition": "reviewed typed role service only"}}
