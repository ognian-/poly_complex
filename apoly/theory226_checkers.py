#!/usr/bin/env python3
"""Independent deterministic replay and closure checks for Theory226."""
from __future__ import annotations

import argparse
import json
import re

from theory226_common import (FIRST_WORK, LAST_WORK, ROOT, canonical, file_digest,
                              finalize_panel, load, seal, valid_digest, write_json)
from theory226_harmonic_native import build as harmonic_native
from theory226_harmonic_extension import build as harmonic_extension
from theory226_slot_mixing import build as slot_mixing
from theory226_planar_completion import build as planar_completion
from theory226_lie_w2 import build as lie_w2
from theory226_named_clients import build as named_clients
from theory226_halo_registry import build as halo_registry
from theory226_search import build as search
from theory226_surprise import build as surprise
from theory226_engine import build as engine
from theory226_halo_live import build as halo_live
from theory226_adjudication import build as adjudication
from theory226_formal import build as formal
from theory226_review import build as review
from theory226_synthesis import build as synthesis
from theory226_campaign import build as campaign


BUILDERS = (
    ("harmonic-native", harmonic_native), ("harmonic-extension", harmonic_extension),
    ("slot-mixing", slot_mixing), ("planar-completion", planar_completion),
    ("lie-w2", lie_w2), ("named-clients", named_clients),
    ("halo-registry", halo_registry), ("search", search), ("surprise", surprise),
    ("engine", engine), ("halo-live", halo_live), ("adjudication", adjudication),
    ("review", review), ("synthesis", synthesis), ("campaign", campaign),
)


def work_evidence(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/[^)]+\.json)\)", text)
    return match.group(1) if match else None


def build(write=False):
    checks, replayed = {}, {}
    for name, builder in BUILDERS:
        panel, result = builder(False)
        saved_panel = load(f"theory226-{name}-computation-panel.json")
        checks[f"{name}:panel-byte-semantic-replay"] = canonical(panel) == canonical(saved_panel)
        if name == "campaign":
            saved_result = load("theory226-campaign-ledger.json")
        else:
            saved_result = load(f"theory226-{name}.json")
        checks[f"{name}:result-byte-semantic-replay"] = canonical(result) == canonical(saved_result)
        replayed[name] = {"panel": panel["digest"], "result": result["digest"]}
    formal_panel, receipt, declarations = formal(False)
    checks["formal:panel-byte-semantic-replay"] = canonical(formal_panel) == canonical(
        load("theory226-formal-computation-panel.json"))
    checks["formal:receipt-byte-semantic-replay"] = canonical(receipt) == canonical(
        load("theory226-lean-build-receipt.json"))
    checks["formal:declarations-byte-semantic-replay"] = canonical(declarations) == canonical(
        load("theory226-lean-declarations.json"))
    replayed["formal"] = {"panel": formal_panel["digest"], "receipt": receipt["digest"],
                           "declarations": declarations["digest"]}

    evidences = [work_evidence(work) for work in range(FIRST_WORK, LAST_WORK + 1)]
    checks["all_640_work_addresses_present"] = len(evidences) == 640 and all(evidences)
    receipts = [load(path) for path in evidences if path]
    checks["all_640_receipts_valid"] = len(receipts) == 640 and all(valid_digest(x) for x in receipts)
    checks["work_receipt_bijection"] = [x["work"] for x in receipts] == list(range(FIRST_WORK, LAST_WORK + 1))
    checks["claim_bijection"] = [x["claim"] for x in receipts] == list(range(1, 641))
    checks["all_receipt_panels_green"] = all(all(x["phase_checks"].values()) for x in receipts)
    checks["all_15_hard_obligations_open"] = load("theory226-halo-live.json")["hard_obligations"] == 15 \
        and not load("theory226-halo-live.json")["hard_discharges"]
    checks["all_18_search_candidates_adjudicated"] = sum(
        x["source"] == "recursive-search" for x in load("theory226-adjudication.json")["adjudications"]) == 18
    checks["authority_is_normalized"] = set(load("theory226-adjudication.json")["authority_vocabulary"]) == {
        "kernel-checked", "exact-computational", "source-scoped", "manual-scoped", "proposal-only"}
    checks["no_automatic_promotions"] = all(load(path).get("automatic_promotions", 0) == 0 for path in (
        "theory226-harmonic-native.json", "theory226-harmonic-extension.json",
        "theory226-slot-mixing.json", "theory226-planar-completion.json", "theory226-lie-w2.json",
        "theory226-named-clients.json", "theory226-halo-registry.json", "theory226-search.json",
        "theory226-surprise.json", "theory226-engine.json", "theory226-halo-live.json",
        "theory226-adjudication.json", "theory226-review.json", "theory226-synthesis.json"))
    replay = seal({
        "schema": "Theory226-deterministic-replay-v1", "builders": replayed,
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    result = seal({
        "schema": "Theory226-closure-checkers-v1", "replay": replay["digest"],
        "source_audit": {
            "named_clients": file_digest("apoly/theory226_named_clients.py"),
            "halo": file_digest("apoly/theory226_halo_live.py"),
            "adjudication": file_digest("apoly/theory226_adjudication.py"),
            "review": file_digest("apoly/theory226_review.py"),
            "campaign": file_digest("apoly/theory226_campaign.py"),
        },
        "selective_formal_shadow": True,
        "publication_ready": replay["failures"] == 0,
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    panel_checks = {
        "all_replay_checks_pass": replay["failures"] == 0,
        "at_least_forty_replay_checks": replay["check_count"] >= 40,
        "six_hundred_forty_receipts": len(receipts) == 640,
        "five_source_hashes": len(result["source_audit"]) == 5,
        "selective_formal_shadow_explicit": result["selective_formal_shadow"],
        "publication_ready": result["publication_ready"],
        "no_historical_replays": result["historical_work_replays"] == 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory226-checkers-panel-v1",
                            "result_digest": result["digest"]}, panel_checks)
    if write:
        write_json(ROOT / "theory226-deterministic-replay.json", replay)
        write_json(ROOT / "theory226-checkers.json", result)
        write_json(ROOT / "theory226-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "replay_checks": load("theory226-deterministic-replay.json")["check_count"] if args.write else "computed",
                      "publication_ready": result["publication_ready"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
