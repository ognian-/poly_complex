"""Known-question source-memory contrast; registry-only, no construction.

Reads exact Theory264 development deck and its old fixed metadata snapshot.
Emits a losslessly compressed full result table to stdout; no atlas, source,
registry, or manifest writes. Human source-role triage is a separate packet.
"""
from __future__ import annotations

import base64
import gc
import hashlib
import json
import math
import sys
import zlib

from theory257_adjudication import ROOT, file_sha
from theory258_lowering import tokens
from theory260_search import ConfiguredQuestionSearch

DECK = "theory264-source-questions.json"
REGISTRIES = {"before": "adjudication/theory264/operational-records-v1.jsonl.gz",
              "after": "adjudication/theory265/operational-records-v1.jsonl.gz"}
COVERAGE = "adjudication/theory265/coverage-v1.json"


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def pack(value):
    raw = canonical(value)
    payload = base64.b64encode(zlib.compress(raw, 9)).decode()
    assert zlib.decompress(base64.b64decode(payload)) == raw
    return {"encoding": "canonical JSON UTF-8 / zlib / base64", "payload": payload,
            "sha256_uncompressed": hashlib.sha256(raw).hexdigest()}


def score_rows(index, question, portfolio):
    query_tokens = tokens(question, concepts=True)
    rows = []
    for rank, card in enumerate(portfolio, 1):
        features = index.features[card["id"]]
        shared = sorted(query_tokens & features)
        # Same fixed-seed query-token order as TextIndex's Counter accumulation.
        weighted = 0.0
        for term in query_tokens:
            if term in features:
                weighted += math.log(1 + len(index.rows) / (1 + len(index.postings[term])))
        rows.append({"rank": rank, "record_id": card["id"], "shared_terms": shared,
                     "feature_count": len(features), "weighted_match": weighted,
                     "normalized_score": weighted / math.sqrt(max(1, len(features))),
                     "executable": card["executable"], "authority": card["authority"]})
    return rows


def literal_source(card):
    """Verify and expose exactly the addressed source card, not its theorem."""
    ref = card["source"]
    path = (ROOT / ref["path"]).resolve()
    if not path.is_relative_to(ROOT.resolve()) or file_sha(path) != ref["sha256"]:
        raise ValueError("source address escapes repository or source digest differs")
    if "line" in ref:
        if type(ref["line"]) is not int or ref["line"] < 1:
            raise ValueError("positive literal source line required")
        value = json.loads(path.read_bytes().splitlines()[ref["line"] - 1])
    else:
        value = json.loads(path.read_text())
    pointer = ref.get("json_pointer", "")
    if pointer:
        if not pointer.startswith("/"):
            raise ValueError("literal JSON pointer required")
        for token in pointer[1:].split("/"):
            token = token.replace("~1", "/").replace("~0", "~")
            value = value[int(token)] if isinstance(value, list) else value[token]
    if not isinstance(value, dict) or value.get("id") != card["id"]:
        raise ValueError("addressed source-card identity differs")
    return {"source": ref, "literal_payload": value, "authority": "exact source occurrence only, not a theorem reproof"}


def build():
    if sys.flags.hash_randomization:
        raise ValueError("run with PYTHONHASHSEED=0 to pin floating-score accumulation order")
    for path in (*REGISTRIES.values(), COVERAGE):
        if not (ROOT / path).is_file():
            raise ValueError("wait for pinned registry publication: " + path)
    deck = json.loads((ROOT / DECK).read_text())
    parent = deck["parent_deck"]
    assert file_sha(ROOT / parent["path"]) == parent["sha256"]
    parent_deck = json.loads((ROOT / parent["path"]).read_text())
    assert deck["questions"] == parent_deck["questions"]
    cap = deck["review_cap_per_arm"]
    assert len(deck["questions"]) == 12 and cap == 4
    coverage = json.loads((ROOT / COVERAGE).read_text())
    assert coverage["combined_registry"]["path"] == REGISTRIES["after"]
    assert coverage["combined_registry"]["sha256"] == file_sha(ROOT / REGISTRIES["after"])
    counts = {"before": 195933, "after": coverage["combined_reviewed"]}
    assert type(counts["after"]) is int and counts["after"] >= counts["before"]
    fixed = deck["fixed_snapshot"]
    pinned_paths = [DECK, COVERAGE, *fixed.values(), *REGISTRIES.values(),
                   "apoly/theory265_source_search.py", "apoly/theory260_search.py",
                   "apoly/theory258_search.py", "apoly/theory258_lowering.py",
                   "apoly/theory253_global_index.py"]
    pins = {path: file_sha(ROOT / path) for path in pinned_paths}
    arms, raw_results, old_ids = {}, {}, set()
    for label, registry in REGISTRIES.items():
        print("initializing " + label + " registry", file=sys.stderr, flush=True)
        config = {**fixed, "registry": registry}
        engine = ConfiguredQuestionSearch(config)
        try:
            assert len(engine.reviewed.rows) == counts[label]
            if label == "before":
                old_ids = set(engine.reviewed.rows)
            else:
                assert old_ids <= engine.reviewed.rows.keys()
            rows, raw = [], []
            for question in deck["questions"]:
                result = engine.query(question["question"], limit=cap)
                portfolio = result["reviewed_roles"]["portfolio"]
                rows.append({"id": question["id"], "question": question["question"],
                    "portfolio": score_rows(engine.reviewed, question["question"], portfolio),
                    "metadata_digest": digest(result["metadata"]),
                    "global_coverage_digest": digest(result["global_coverage"]),
                    "interpretations_digest": digest(result["interpretations"]),
                    "reviewed_records_before_cap": result["reviewed_roles"]["before_cap"]})
                raw.append({"id": question["id"], "result": result})
                print(label + " " + question["id"], file=sys.stderr, flush=True)
            raw_results[label] = raw
            arms[label] = {"config": config, "pins": engine.pins,
                "initialization_seconds": engine.initialization_seconds,
                "registry_count": len(engine.reviewed.rows), "questions": rows,
                "lossless_full_query_results": pack(raw)}
        finally:
            engine.close()
            del engine
            gc.collect()
    differences, contacts = [], []
    for a, b in zip(raw_results["before"], raw_results["after"]):
        assert a["id"] == b["id"]
        for field in ("metadata", "global_coverage", "interpretations"):
            assert a["result"][field] == b["result"][field]
        left = a["result"]["reviewed_roles"]["portfolio"]
        right = b["result"]["reviewed_roles"]["portfolio"]
        before, after = [r["id"] for r in left], [r["id"] for r in right]
        new = [r for r in right if r["id"] not in before]
        differences.append({"id": a["id"], "before": before, "after": after,
            "changed": before != after, "new_to_review_cap": [r["id"] for r in new],
            "displaced_from_review_cap": [rid for rid in before if rid not in after]})
        contacts.extend({"question_id": a["id"], "contact": row,
                         "verified_source": literal_source(row),
                         "registry_origin": "reranked-existing-record" if row["id"] in old_ids else "newly-admitted-source-role-record"}
                        for row in new)
    assert all(file_sha(ROOT / path) == sha for path, sha in pins.items())
    return {"schema": "Theory265RegistryOnlySourceContrast-v1", "pins": pins,
            "deck": DECK, "parent_deck": parent, "arms": arms, "differences": differences,
            "reviewed_registry_counts_from_coverage": counts,
            "review_cap_per_arm": cap, "changed_questions": sum(row["changed"] for row in differences),
            "new_to_cap_occurrences": len(contacts),
            "unique_new_to_cap_records": len({row["contact"]["id"] for row in contacts}),
            "new_to_cap_contacts": contacts, "automatic_promotions": 0,
            "fixed_metadata_global_coverage_and_interpretations_verified": True,
            "native_constructor_invocations": 0,
            "python_hash_seed": 0,
            "python_version": sys.version,
            "authority": "advisory source-memory retrieval only; exact source triage remains separate",
            "exposure": "same 12 disclosed historical development/source questions used in Theory263/264; not blind novelty, temporal holdout, whole-lineage holdout or global recall",
            "causal_scope": "only operational source-role registry changes; no Theory265 constructor, atlas, grammar or coordinate gain is attributed to this comparison",
            "budget_scope": "4 source cards per question per arm; not a native execution budget or equal wall-time measure"}


if __name__ == "__main__":
    result = build()
    print("THEORY265_JSON_BEGIN")
    print(json.dumps(result, sort_keys=True, indent=2))
