#!/usr/bin/env python3
"""Read-only, mechanism-level literature handoff for guarded research search.

This module does not download sources, modify the mirror, or transport a source
theorem to a new receiver.  Exact textual anchors are an audit aid, not a
substitute for mathematical reading of a source's grammar and hypotheses.
"""
from __future__ import annotations

from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
from typing import Mapping


MECHANISM_KINDS = {
    "source-theorem", "proof-mechanism", "source-example", "speculative-transport",
}
FEEDBACK_OUTCOMES = {
    "exact-positive", "exact-counterexample", "narrowed-hypothesis",
    "missing-input", "source-mismatch", "inconclusive",
}
HARD_AXES = (
    "coefficient", "domain", "branch", "orientation", "grading",
    "variance", "effectivity", "native_realization", "source_version",
)
_SHA256 = re.compile(r"[0-9a-f]{64}\Z")


def mechanism_key(packet: dict) -> tuple[str, str, str, str]:
    """The unit of deduplication is a mechanism, not an arXiv paper."""
    return tuple(packet[field] for field in
                 ("paper_id", "version", "anchor_id", "mechanism_id"))


def _source_path(mirror_root: Path, relative_path: str) -> Path:
    relative = Path(relative_path)
    if relative.is_absolute() or not relative.parts or ".." in relative.parts:
        raise ValueError("source path must be relative and contained in mirror")
    root = mirror_root.resolve()
    path = (root / relative).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError("source absent or escapes read-only mirror")
    return path


def validate_pinned_source(pin: dict, mirror_root: Path) -> dict:
    """Verify locally mirrored bytes; do not fetch or write any source."""
    required = {"source_id", "paper_id", "version", "relative_path", "sha256"}
    if required - pin.keys() or not all(pin.get(field) for field in required):
        raise ValueError("incomplete pinned source identity")
    if not _SHA256.fullmatch(pin["sha256"]):
        raise ValueError("invalid source SHA-256")
    path = _source_path(mirror_root, pin["relative_path"])
    raw = path.read_bytes()
    actual = sha256(raw).hexdigest()
    if actual != pin["sha256"]:
        raise ValueError("pinned source hash mismatch")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as error:
        raise ValueError("source is not UTF-8 text") from error
    return {"path": str(path), "sha256": actual, "text": text,
            "authority": "source bytes verified; no mathematical claim verified"}


def _validate_interface(entries: list[dict], name: str) -> None:
    if not isinstance(entries, list):
        raise ValueError(f"{name} must be a list")
    for entry in entries:
        if not isinstance(entry, dict) or not entry.get("sort"):
            raise ValueError(f"{name} needs typed sort")
        for axis in HARD_AXES:
            if axis in entry and (not isinstance(entry[axis], str) or not entry[axis]):
                raise ValueError(f"{name} has empty {axis} axis")


def validate_mechanism(packet: dict, pins: Mapping[str, dict],
                       mirror_root: Path) -> dict:
    """Check identity, exact local claim/hypothesis anchors, and source version.

    The relation clause must start with the claimed subject and contain the
    claimed predicate.  This catches common subject swaps, e.g. assigning a
    property of HP^Q to J^p.  It is a lexical guard, not a theorem parser.
    """
    required = {"paper_id", "version", "anchor_id", "mechanism_id", "source_id",
                "kind", "anchor_quote", "relation_clause", "subject", "predicate",
                "hypothesis_quotes", "offers", "requires", "reopen_conditions"}
    if required - packet.keys():
        raise ValueError(f"mechanism missing {sorted(required - packet.keys())}")
    if not all(packet[field] for field in ("paper_id", "version", "anchor_id",
                                            "mechanism_id", "source_id")):
        raise ValueError("empty mechanism identity")
    if packet["kind"] not in MECHANISM_KINDS:
        raise ValueError("unknown mechanism kind")
    if packet["source_id"] not in pins:
        raise ValueError("source not in pinned manifest")
    pin = pins[packet["source_id"]]
    if (packet["paper_id"], packet["version"]) != (pin["paper_id"], pin["version"]):
        raise ValueError("mechanism paper/version disagrees with source pin")
    source = validate_pinned_source(pin, mirror_root)
    anchor = packet["anchor_quote"]
    clause = packet["relation_clause"]
    if not isinstance(anchor, str) or not anchor.strip() or source["text"].count(anchor) != 1:
        raise ValueError("anchor quote absent or ambiguous in pinned source")
    if not isinstance(clause, str) or not clause or clause not in anchor:
        raise ValueError("subject-predicate clause is not in source anchor")
    if (not isinstance(packet["subject"], str) or not packet["subject"] or
        not isinstance(packet["predicate"], str) or not packet["predicate"] or
        not clause.lstrip().startswith(packet["subject"]) or
        packet["predicate"] not in clause):
        raise ValueError("claimed subject/predicate not anchored by local clause")
    hypotheses = packet["hypothesis_quotes"]
    anchor_at = source["text"].index(anchor)
    theorem_at = source["text"].rfind("\\begin{theorem}", 0, anchor_at)
    # A conclusion may be a short unique anchor at the end of a long theorem.
    # Admit hypotheses immediately *before* that conclusion, bounded by the
    # start of the same theorem (or a short plain-text window in test packets).
    before_start = max(anchor_at - 1500, theorem_at if theorem_at >= 0 else 0)
    local_context = source["text"][before_start:anchor_at + len(anchor)]
    if (not isinstance(hypotheses, list) or
        (packet["kind"] == "source-theorem" and packet["requires"] and not hypotheses) or
        any(not isinstance(hypothesis, str) or not hypothesis or
            hypothesis not in local_context for hypothesis in hypotheses)):
        raise ValueError("claimed hypothesis not anchored in same source passage")
    _validate_interface(packet["offers"], "offers")
    _validate_interface(packet["requires"], "requires")
    if not isinstance(packet["reopen_conditions"], list) or not all(
        isinstance(condition, str) and condition for condition in packet["reopen_conditions"]
    ):
        raise ValueError("reopening conditions must be explicit strings")
    return {"key": list(mechanism_key(packet)), "source_sha256": source["sha256"],
            "source_id": packet["source_id"], "kind": packet["kind"],
            "authority": "source-scoped lexical anchor only; receiver transfer unproved"}


def validate_mechanism_library(packets: list[dict], pins: Mapping[str, dict],
                               mirror_root: Path) -> dict:
    keys = [mechanism_key(packet) for packet in packets]
    if len(keys) != len(set(keys)):
        raise ValueError("duplicate paper/version/anchor/mechanism key")
    receipts = [validate_mechanism(packet, pins, mirror_root) for packet in packets]
    return {"mechanisms": len(receipts), "papers": len({key[0] for key in keys}),
            "kinds": dict(Counter(packet["kind"] for packet in packets)),
            "receipts": receipts, "automatic_promotions": 0}


def export_research_need(need: dict) -> dict:
    """Export a version-pinned problem interface, not a topical keyword query."""
    required = {"id", "atlas_digest", "grammar_digest", "question", "current_diagram",
                "desired_change", "failed_mechanisms", "obstruction_scope",
                "acceptable_variants", "cheapest_observation", "demands"}
    if required - need.keys() or not all(need.get(field) for field in
                                          required - {"failed_mechanisms", "acceptable_variants"}):
        raise ValueError("research need lacks a pinned diagram or obstruction")
    if not isinstance(need["failed_mechanisms"], list) or not isinstance(
        need["acceptable_variants"], list
    ):
        raise ValueError("failed mechanisms and variants must be lists")
    _validate_interface(need["demands"], "demands")
    return {**need, "authority": "research need only; no source or theorem promotion",
            "automatic_promotions": 0}


def _interface_match(offer: dict, demand: dict) -> tuple[bool, list[str]]:
    if offer["sort"] != demand["sort"]:
        return False, []
    debt = []
    for axis in HARD_AXES:
        target = demand.get(axis)
        if target is None:
            continue
        actual = offer.get(axis)
        if actual is None:
            debt.append(f"unknown-{axis}")
        elif actual != target:
            return False, []
    return True, debt


def _contact(packet: dict, need: dict) -> dict | None:
    matches = []
    for offer_index, offer in enumerate(packet["offers"]):
        for demand_index, demand in enumerate(need["demands"]):
            compatible, debt = _interface_match(offer, demand)
            if compatible:
                matches.append({"offer": offer_index, "demand": demand_index,
                                "guard_debt": debt})
    if not matches:
        return None
    return {"need_id": need["id"], "mechanism_key": list(mechanism_key(packet)),
            "matching_interfaces": matches,
            "missing_inputs": packet["requires"],
            "reopen_conditions": packet["reopen_conditions"],
            "kind": packet["kind"],
            "authority": "source-scoped candidate contact; no receiver-local theorem",
            "automatic_promotions": 0}


def event_triggered_contacts(needs: list[dict], packets: list[dict],
                             event: dict, *, pins: Mapping[str, dict],
                             mirror_root: Path) -> dict:
    """Rescan only an interface changed by an event, never the whole corpus."""
    for need in needs:
        export_research_need(need)
    packet_by_key = {mechanism_key(packet): packet for packet in packets}
    if len(packet_by_key) != len(packets):
        raise ValueError("duplicate mechanism key")
    kind = event.get("kind")
    if kind == "need-interface-changed":
        selected_needs = [need for need in needs if need["id"] == event.get("need_id")]
        if len(selected_needs) != 1:
            raise ValueError("changed research need not uniquely present")
        selected_packets = packets
    elif kind == "mechanism-interface-added":
        key = tuple(event.get("mechanism_key", ()))
        if key not in packet_by_key:
            raise ValueError("added mechanism not present")
        selected_needs = needs
        selected_packets = [packet_by_key[key]]
    else:
        raise ValueError("event must identify changed need or mechanism interface")
    source_receipts = [validate_mechanism(packet, pins, mirror_root)
                       for packet in selected_packets]
    contacts = [result for need in selected_needs for packet in selected_packets
                if (result := _contact(packet, need)) is not None]
    return {"event": event, "contacts": contacts,
            "scanned_needs": len(selected_needs), "scanned_mechanisms": len(selected_packets),
            "source_receipts": source_receipts,
            "authority": "advisory interface contact only", "automatic_promotions": 0}


def feedback_record(contact: dict, *, outcome: str, evidence: str,
                    missing_input: str = "", failed_hypothesis: str = "",
                    narrower_claim: str = "", reopen_when: str = "") -> dict:
    """A negative result records its bound and reopening trigger, not a ban."""
    if outcome not in FEEDBACK_OUTCOMES or not evidence:
        raise ValueError("feedback needs a typed outcome and evidence")
    if outcome != "exact-positive" and not reopen_when:
        raise ValueError("nonpositive feedback requires a reopening condition")
    return {"need_id": contact["need_id"], "mechanism_key": contact["mechanism_key"],
            "outcome": outcome, "evidence": evidence, "missing_input": missing_input,
            "failed_hypothesis": failed_hypothesis, "narrower_claim": narrower_claim,
            "reopen_when": reopen_when,
            "authority": "feedback only; receiver-local mathematics still required",
            "automatic_promotions": 0}
