#!/usr/bin/env python3
"""Reconstruct pinned source-mechanism handoff and exact fold control."""
from __future__ import annotations

import argparse
from pathlib import Path

from mechanism_source_handoff import (
    event_triggered_contacts, export_research_need, validate_mechanism_library,
)
from theory241_common import ROOT, file_digest, load, seal, write_json
from theory251_weighted_fold import build as weighted_fold


def build(write=False):
    packet = load("theory251-source-mechanisms.json")
    mirror = (ROOT / packet["mirror_root"]).resolve()
    checked = validate_mechanism_library(packet["mechanisms"], packet["pins"], mirror)
    needs = [export_research_need(need) for need in packet["needs"]]
    contacts = event_triggered_contacts(
        packet["needs"], packet["mechanisms"],
        {"kind": "need-interface-changed", "need_id": packet["needs"][0]["id"]},
        pins=packet["pins"], mirror_root=mirror,
    )
    exact = weighted_fold()
    if (checked["mechanisms"], checked["papers"], len(contacts["contacts"])) != (2, 1, 1):
        raise AssertionError("source mechanism multiplicity/contact changed")
    if not exact["exact_witnesses"]["kernel_nilpotence"]["K_squared_nonzero"]:
        raise AssertionError("weighted residual witness changed")
    row = seal({
        "schema": "Theory251-source-handoff-and-weighted-fold-receipt-v1",
        "source_packet_sha256": file_digest("theory251-source-mechanisms.json"),
        "source_validation": checked, "research_needs": needs,
        "changed_interface_contact": contacts,
        "weighted_fold_exact": exact,
        "prior_ingestion": "Theory246 source-scoped warning; Theory251 receiver-local residual is new",
        "authority": "source-scoped handoff plus exact local Q monomial argument; no general theorem transport",
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory251-source-handoff-receipt.json", row)
    return row


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    receipt = build(args.write)
    print(receipt["digest"])
