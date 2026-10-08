"""Thin planning view and pin checks; no mathematical promotion or execution."""
from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "apoly"))
import september_intake as intake

BASELINE = "f4564766c7bbf9889fea077131e16fdd41e01a2e"
FRONTIER = ROOT / "discovery-frontier"
EVENTS = FRONTIER / "events-v1.jsonl"
MANIFEST = FRONTIER / "manifest-v1.json"
POOL_ROOTS = ("literature/september-2026", "literature/october-2026-high-value")


def pin(path):
    p = Path(path)
    if not p.is_absolute():
        p = ROOT / p
    return {"path": str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),
            "sha256": sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size}


def check_pin(row):
    actual = pin(row["path"])
    assert actual["sha256"] == row["sha256"], row["path"]
    if "bytes" in row:
        assert actual["bytes"] == row["bytes"], row["path"]


def read(path):
    return json.loads((ROOT / path).read_text())


def immutable_json(path, data):
    with Path(path).open("x") as stream:
        stream.write(json.dumps(data, sort_keys=True, indent=2) + "\n")


def pool():
    summaries, cards, readings = [], {}, {}
    for relative in POOL_ROOTS:
        manifests = intake.load_shard_manifests(ROOT / relative)
        raw_readings, raw_cards = intake.load_recorded_rows(ROOT / relative, manifests)
        rh = intake.resolve_revisions(raw_readings, "paper_id", "reading")
        ch = intake.resolve_revisions(raw_cards, "mechanism_id", "mechanism")
        summaries.append({"root": relative, "validated_manifests": len(manifests),
                          "validated_manifests_sha256": intake.digest(manifests),
                          "reading_heads_sha256": intake.digest([rh[k] for k in sorted(rh)]),
                          "mechanism_heads_sha256": intake.digest([ch[k] for k in sorted(ch)]),
                          "readings": len(rh), "mechanism_ids": len(ch),
                          "contact_rows": sum(len(c["atlas_hypotheses"]) for c in ch.values()),
                          "reading_depths": dict(sorted(Counter(r["reading_depth"] for r in rh.values()).items())),
                          "new_mechanism_ids": len(set(ch) - set(cards)),
                          "new_contact_rows": sum(len(c["atlas_hypotheses"]) for k, c in ch.items() if k not in cards)})
        revision_context = {"supersedes_sha256", "correction_reason"}
        contextual_reuse = 0
        for k in set(cards) & set(ch):
            left = {f: v for f, v in cards[k].items() if f not in revision_context}
            right = {f: v for f, v in ch[k].items() if f not in revision_context}
            assert intake.digest(left) == intake.digest(right), "reused mathematical payload differs: " + k
            contextual_reuse += intake.digest(cards[k]) != intake.digest(ch[k])
        summaries[-1]["reuse_with_distinct_revision_context"] = contextual_reuse
        # Keep original September correction history; October reuse may omit it.
        cards.update({k: c for k, c in ch.items() if k not in cards})
        # Reading receipts may differ between intakes; use (root, paper) keys.
        readings.update({(relative, k): r for k, r in rh.items()})
    summary = {"intakes": summaries, "distinct_mechanism_ids": len(cards),
               "contact_rows_after_mechanism_reuse": sum(len(c["atlas_hypotheses"]) for c in cards.values()),
               "mathematical_relations_counted": False,
               "all_unselected_cards": "available advisory candidates, not automatically active or executable"}
    return summary, cards, readings


def event_rows(cards=None):
    rows = [json.loads(line) for line in EVENTS.read_text().splitlines() if line.strip()]
    by_id, latest = {}, {}
    for i, e in enumerate(rows, 1):
        assert e["schema"] == "RelationFrontierEvent-v1" and e["sequence"] == i
        assert e["automatic_promotions"] == 0 and e["native_execution_added"] is False
        assert e["event"] in {"discovered", "integrated-local", "obstructed-bounded"}
        rid = e["relation_id"]
        if e["event"] == "discovered":
            assert rid not in by_id, "duplicate discovery: " + rid
            assert all(e.get(k) for k in ("lines", "receiver", "question", "next_probe", "guards", "provenance"))
            by_id[rid] = e
            for parent in e.get("supersedes_relation_ids", []):
                assert parent in latest and parent != rid, "missing earlier question: " + parent
        else:
            assert rid in by_id and latest[rid]["event"] == "discovered", rid
            assert all(e.get(k) for k in ("closed_question", "evidence", "reopening_condition"))
            assert isinstance(e["residual_relation_ids"], list)
        for ref in e.get("provenance", []) + e.get("evidence", []):
            if ref["kind"] == "mechanism":
                if cards is not None:
                    assert ref["mechanism_id"] in cards, ref["mechanism_id"]
                    assert intake.digest(cards[ref["mechanism_id"]]) == ref["sha256"]
            elif ref["kind"] in {"source", "work"}:
                check_pin(ref)
            else:
                assert ref["kind"] == "external-publication" and ref.get("url") and ref.get("anchor")
        latest[rid] = e
    for e in rows:
        for rid in e.get("residual_relation_ids", []):
            # Residuals may themselves be integrated in later campaigns.
            assert rid in by_id and rid != e["relation_id"], "missing residual: " + rid
    return rows, by_id, latest


def closure_summary(rows, discovered, latest):
    return {"events": len(rows), "selected_relations": len(discovered),
            "pending_relations": sum(e["event"] == "discovered" for e in latest.values()),
            "scoped_outcomes": dict(sorted(Counter(e["event"] for e in latest.values() if e["event"] != "discovered").items())),
            "whole_pool_adjudicated": False}


def freeze():
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip() == BASELINE
    summary, cards, _ = pool()
    rows, discovered, latest = event_rows(cards)
    frozen_paths = ["next-campaign-after-theory355.md", "search-current.json", "search-manual.md",
                    "theory355-runtime-dependencies.json", "AGENTS.md", "mechanism-discovery-protocol.md",
                    "literature/september-2026/snapshots/phase-ik-manifest.json",
                    "literature/september-2026/snapshots/phase-ik-mechanism-backlog.jsonl"]
    data = {"schema": "RelationFrontierManifest-v1", "baseline_commit": BASELINE,
            "automatic_promotions": 0, "authority": "planning and retrospective evidence join; source math not re-proved",
            "source_pool": summary, "event_prefix": pin(EVENTS),
            "selected_join": closure_summary(rows, discovered, latest),
            "frozen_baseline_pins": [pin(p) for p in frozen_paths],
            "failed_thread_checkpoint": "eb77871ef1072a6c89becf5a507e471ea635c915",
            "failed_thread_phase_ik": {"readings": 1842, "cards": 5186, "contact_rows": 1049},
            "scope": pin("next-campaign-after-theory355-v2.md"),
            "intake_audit": pin("planning/after-theory355/intake-backlog-audit.md"),
            "problem376_note": pin("planning/after-theory355/problem376.md"),
            "problem376_source_audit": pin("planning/after-theory355/problem376-source-audit.json"),
            "producer": pin(__file__)}
    immutable_json(MANIFEST, data)
    print(json.dumps({"status": "frozen", "source_pool": summary, "selected_join": data["selected_join"]}, sort_keys=True))


def validate():
    manifest = read("discovery-frontier/manifest-v1.json")
    assert manifest["automatic_promotions"] == 0 and manifest["baseline_commit"] == BASELINE
    for p in manifest["frozen_baseline_pins"]:
        check_pin(p)
    for k in ("scope", "intake_audit", "problem376_note", "problem376_source_audit", "producer"):
        check_pin(manifest[k])
    prefix = manifest["event_prefix"]
    assert sha256(EVENTS.read_bytes()[:prefix["bytes"]]).hexdigest() == prefix["sha256"], "frozen event prefix changed"
    summary, cards, _ = pool()
    assert summary == manifest["source_pool"], "new or changed intake requires a new frontier manifest"
    rows, discovered, latest = event_rows(cards)
    if EVENTS.stat().st_size == prefix["bytes"]:
        assert closure_summary(rows, discovered, latest) == manifest["selected_join"]
    audit = read("planning/after-theory355/problem376-source-audit.json")
    assert audit["automatic_promotions"] == 0 and not audit["kernel_build_executed"] and not audit["comparator_executed"]
    for p in audit["local_source_pins"]:
        check_pin(p)
    mirror = audit["repository"]
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=mirror, text=True).strip() == audit["repository_commit"]
    assert not subprocess.check_output(["git", "status", "--porcelain=v1", "--untracked-files=all"], cwd=mirror, text=True).strip()
    dependencies = read("theory355-runtime-dependencies.json")
    for p in dependencies["pins"]:
        check_pin(p)
    pointer = read("research-frontier-current.json")
    assert pointer["automatic_promotions"] == 0 and pointer["native_execution_added"] is False
    for k in ("scope", "frontier_manifest"):
        check_pin(pointer[k])
    old_roadmap = subprocess.check_output(["git", "show", BASELINE + ":global-relation-complex-roadmap.md"], cwd=ROOT)
    assert (ROOT / "global-relation-complex-roadmap.md").read_bytes().startswith(old_roadmap), "roadmap history rewritten"
    changed = subprocess.check_output(["git", "diff", "--name-only", BASELINE], cwd=ROOT, text=True).splitlines()
    changed += subprocess.check_output(["git", "ls-files", "--others", "--exclude-standard"], cwd=ROOT, text=True).splitlines()
    sizes = [(p, (ROOT / p).stat().st_size) for p in set(changed) if (ROOT / p).is_file()]
    assert all(n < 100_000_000 for _, n in sizes), "file exceeds GitHub limit"
    return {"schema": "RelationFrontierValidation-v1", "status": "PASS", "automatic_promotions": 0,
            "scope": "record/schema/source-identity/immutability checks; no math replay or kernel proof",
            "source_pool": summary, "selected_join": closure_summary(rows, discovered, latest),
            "runtime_pins_checked": len(dependencies["pins"]),
            "problem376_local_sources_checked": len(audit["local_source_pins"]),
            "old_scope_and_current_search_unchanged": True, "roadmap_old_prefix_preserved": True,
            "all_changed_files_under_100MB": True,
            "largest_changed_file": max(sizes, key=lambda x: x[1]) if sizes else None,
            "producer": pin(__file__), "manifest": pin(MANIFEST)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("freeze", "list", "validate"))
    parser.add_argument("--line")
    parser.add_argument("--receipt", help="write a new immutable validation receipt")
    args = parser.parse_args()
    if args.operation == "freeze":
        freeze()
    elif args.operation == "list":
        _, discovered, latest = event_rows()
        for rid, d in discovered.items():
            if latest[rid]["event"] == "discovered" and (not args.line or args.line in d["lines"]):
                print(json.dumps({k: d[k] for k in ("relation_id", "lines", "receiver", "question", "next_probe")}, sort_keys=True))
    else:
        result = validate()
        if args.receipt:
            immutable_json(ROOT / args.receipt, result)
        print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
