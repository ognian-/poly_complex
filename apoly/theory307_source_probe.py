"""Prospective predecessor retrieval; current campaign findings remain invisible."""
import json
import time
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory306_live_search_current import AtlasObjectBoundSearch, CURRENT
from theory307_baseline import QUESTIONS


def build():
    path = "theory307-search-questions.json"
    frozen = json.loads((ROOT / path).read_text())
    assert frozen["questions"] == [{"id": key, "text": text} for key, text in QUESTIONS]
    assert frozen["configuration"] == CURRENT and frozen["per_arm_limit"] == 2
    pins = {p: file_sha(ROOT / p) for p in CURRENT.values()}
    rows = []
    start = time.monotonic()
    live = AtlasObjectBoundSearch(use_catalogue=False, config=CURRENT)
    try:
        for key, text in QUESTIONS:
            result = live.source.query(text, limit=2)
            rows.append({"question": {"id": key, "text": text}, "result": result})
            print("Retrieved", key, flush=True)
    finally:
        live.close()
    assert all(file_sha(ROOT / p) == digest for p, digest in pins.items())
    install("theory307-source-probes.json", json_data({
        "schema": "Theory307SourceProbes-v1", "questions": {"path": path, "sha256": file_sha(ROOT / path)},
        "configuration": CURRENT, "configuration_pins": pins, "queries": rows,
        "elapsed_seconds": time.monotonic() - start,
        "source_contact_count": sum(len(row["result"][arm]["portfolio"]) for row in rows for arm in ("metadata", "reviewed_roles")),
        "interpretation": "predecessor source contacts for manual adjudication, not automatic native bindings",
        "source_record_bindings": 0, "automatic_promotions": 0,
    }))


if __name__ == "__main__":
    build()
