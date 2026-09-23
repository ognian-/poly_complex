#!/usr/bin/env python3
"""Pin every Wave-33 search row without promoting it to a source theorem."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory241_common import ROOT, file_digest, seal, write_json


MIRROR = ROOT.parent / "poly-assist"
FILES = {
    "aggregate": "wave-33.md",
    "arc_map": "wave-33-track1-hodge-map.md",
    "arc_map_json": "wave-33-track1-hodge-map.json",
    "mining": "wave-33-track3-mining.jsonl",
    "mining_report": "corpus-runs/wave33-track3-mining-report.md",
    "deep_report": "wave-33-track4-deep.md",
    "deep_packets": "derived/arxiv/packets/wave33-track4-packets.jsonl",
}


def jsonl(path):
    with path.open(encoding="utf-8") as source:
        return [json.loads(line) for line in source if line.strip()]


def build(write=False):
    rows = jsonl(MIRROR / FILES["mining"])
    packets = jsonl(MIRROR / FILES["deep_packets"])
    packet_by_paper = {row["paper"]: row for row in packets}
    if len(packet_by_paper) != len(packets):
        raise AssertionError("duplicate deep packet paper")
    ids = [row["opp_id"] for row in rows]
    lead_counts = Counter(row["source_of_lead"] for row in rows)
    index = []
    for row in rows:
        paper = row["paper"]
        packet = packet_by_paper.get(paper)
        index.append({
            "opportunity_id": row["opp_id"],
            "paper": paper,
            "lead_kind": row["source_of_lead"],
            "reported_score": row["evidence"].get("score"),
            "ask_numbers": [item["ask_n"] for item in row["arc_ask_satisfied"]],
            "wave_deep_packet": packet["packet_id"] if packet else None,
            "authority": "search-hypothesis-even-if-deep-packet-exists",
            "disposition": ("deep-packet-requires-current-manual-adjudication" if packet
                            else "indexed-not-source-verified; reopen on a typed native trigger"),
        })
    packet_index = [{"packet_id": row["packet_id"], "paper": row["paper"],
                     "wave_verdict": row["pass2_verdict"],
                     "source_sha256_if_recorded": row.get("source_sha256"),
                     "authority": "advisory-source-read-needs-current-adjudication"}
                    for row in packets]
    checks = {
        "all_532_rows_indexed": len(index) == 532,
        "unique_opportunity_ids": len(set(ids)) == len(ids),
        "unique_papers_in_mined_rows": len({row["paper"] for row in rows}) == 532,
        "454_rescan_78_backward": lead_counts == {"rescan": 454, "citation": 78},
        "twelve_deep_packets": len(packets) == 12,
        "all_rows_candidate_only": all(row["authority"].startswith("search-hypothesis") for row in index),
        "wave_sha256_pinned": file_digest(MIRROR / FILES["aggregate"]) ==
                                "e88851e400d890c6823c1f138b272da16809ab78c2f75e3c1fb295ff5ff92b9d",
    }
    if not all(checks.values()):
        raise AssertionError([key for key, okay in checks.items() if not okay])
    result = seal({
        "schema": "Theory247-wave33-search-intake-v1",
        "repo_baseline_commit": "839b274c119c2d335946982b7ae54ee26ab72b5e",
        "input_files": [{"path": "../poly-assist/"+path,
                         "sha256": file_digest(MIRROR / path)}
                        for path in FILES.values()],
        "mined_opportunity_count": len(index),
        "mined_lead_counts": dict(sorted(lead_counts.items())),
        "mined_opportunities": index,
        "deep_packet_count": len(packet_index),
        "deep_packets": packet_index,
        "interpretation": ("all 532 search rows have durable indexed disposition, "
                           "not 532 independent source reads or accepted mathematical relations"),
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": 0,
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory247-wave33-inventory.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"rows": row["mined_opportunity_count"],
           "deep_packets": row["deep_packet_count"],
           "checks": row["check_count"], "passed": row["passed"]})
