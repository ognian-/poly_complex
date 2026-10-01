"""Prospective pinned343 exploration; advisory outputs and exclusive receipts.

No Theory344 mathematical receiver is imported or indexed. Source contacts
remain addresses, not mathematical objects. Root owns all adjudication.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
DECK = "theory344-exploration-questions.json"
RELEASE = "28dc03071"
ARMS = ("receiver-role-operative-evidence", "generic-guard-token-retrieval")
CHANNELS = ("strict", "multi_input", "adapter_relaxed", "horns",
            "residual_followups", "rejected")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(value):
    return sha256(canonical(value).encode()).hexdigest()


def file_digest(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


def emit(path, value):
    with (ROOT / path).open("x") as stream:
        stream.write(canonical(value) + "\n")
    print(json.dumps({"artifact": path, "sha256": file_digest(path)}), flush=True)


def timestamp():
    return datetime.now(timezone.utc).isoformat()


def load_deck():
    deck = json.loads((ROOT / DECK).read_text())
    for path, expected in deck["pins"].items():
        if file_digest(path) != expected:
            raise ValueError("frozen dependency changed: " + path)
    if deck["automatic_promotions"] != 0 or deck["future_theory344_visibility"]:
        raise ValueError("authority or visibility changed")
    return deck


def request(deck, question, branch, channels=()):
    from theory324_search import validate_chart
    row = {**deck["v3_common_request"],
           "name": f"T344-{question['id']}-{branch}",
           "channels": [list(x) for x in channels],
           "required_tokens": question["v3_tokens"], "optional_tokens": []}
    validate_chart(row)
    return row


def flatten(result):
    out = []
    for channel in CHANNELS:
        for candidate in result.get(channel, ()):
            for rid in candidate.get("ids", [candidate.get("id")]):
                if rid:
                    out.append({"id": rid, "channel": channel,
                                "score": candidate.get("score", 0),
                                "candidate": candidate})
    return out


def displayed(metadata, cap=4):
    """Deterministic returned-rank interleave, deduplicated; raw arms retained."""
    channels = ("reviewed_roles", "metadata")
    seen, cards = set(), []
    rows = [metadata[channel]["portfolio"] for channel in channels]
    for rank in range(max(map(len, rows), default=0)):
        for channel, candidates in zip(channels, rows):
            if rank < len(candidates):
                card = candidates[rank]
                if card["id"] not in seen:
                    seen.add(card["id"])
                    cards.append({"channel": channel, "rank": rank,
                                  "card": card})
    return cards[:cap]


def initial():
    from atlas_search_driver_v3 import AtlasSearchQueryV3
    from theory323_source import DirectQuestionSearch
    from theory323_source_index import ManagedChartDriver
    deck = load_deck()
    config = json.loads((ROOT / deck["configuration"]).read_text())
    jobs = []
    for question in deck["questions"]:
        queries = {ARMS[0]: question["operative_query"],
                   ARMS[1]: question["operative_query"] + " " +
                            deck["comparison"]["generic_suffix"]}
        jobs.append({"question": question["id"], "queries": queries,
                     "chart": request(deck, question, "unseeded-hop2")})
    emit("theory344-exploration-initial-issuance.json", {
        "schema": "Theory344ExplorationInitialIssuance-v1",
        "release_commit": RELEASE, "started": timestamp(),
        "questions_sha256": file_digest(DECK), "configuration": config,
        "configuration_sha256": file_digest(deck["configuration"]),
        "code_sha256": file_digest("apoly/theory344_exploration.py"),
        "jobs": jobs, "automatic_promotions": 0,
        "future344_visibility": False, "native_checker_calls": 0})
    started = perf_counter()
    print(json.dumps({"event": "building-pinned343-source-index"}), flush=True)
    source = DirectQuestionSearch(config["data"])
    driver = ManagedChartDriver(ROOT, config["data"]["atlas"])
    rows, hydrated = [], {}
    try:
        for job in jobs:
            arms, addresses = {}, []
            for arm, query in job["queries"].items():
                result = source.query(query, limit=4)
                arms[arm] = {"raw": result, "displayed": displayed(result)}
                for channel in ("metadata", "reviewed_roles"):
                    addresses.extend(card["id"] for card in result[channel]["portfolio"])
            chart = driver.run(AtlasSearchQueryV3.from_dict(job["chart"]))
            addresses.extend(row["id"] for row in flatten(chart))
            unavailable = []
            for rid in dict.fromkeys(addresses):
                if rid in hydrated:
                    continue
                try:
                    handle = source.global_index.handle(rid)
                    hydrated[rid] = {"id": rid, "source_pointer": asdict(handle),
                                     "exact_payload": source.global_index.load(handle)}
                except KeyError:
                    unavailable.append({"id": rid, "reason": "registry-only address; raw source pointer retained"})
            rows.append({"id": job["question"], "arms": arms, "chart": chart,
                         "unavailable_in343_atlas": unavailable,
                         "event_time": timestamp(), "root_review_required": True})
            print(json.dumps({"question": job["question"],
                "displayed": {arm: [x["card"]["id"] for x in row["displayed"]]
                              for arm, row in arms.items()},
                "v3_first": [x["id"] for x in flatten(chart)[:8]],
                "hydrated": len(hydrated)}), flush=True)
        emit("theory344-exploration-initial-results.json", {
            "schema": "Theory344ExplorationInitialResults-v1",
            "release_commit": RELEASE, "baseline_commit": deck["baseline_commit"],
            "questions_sha256": file_digest(DECK), "queries": rows,
            "exact_returned_payloads": hydrated, "source_pins": source.pins,
            "source_initialization_seconds": source.initialization_seconds,
            "elapsed_seconds": perf_counter() - started,
            "cache": driver.atlas.cache_report(), "automatic_promotions": 0,
            "native_checker_calls": 0, "future344_visibility": False})
    finally:
        driver.close()
        source.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=["initial"])
    args = parser.parse_args()
    globals()[args.phase]()
