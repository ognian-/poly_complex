"""Frozen original-slot backlog; retrieval preserves questions and proves nothing.

The join covers September after phase IK and every October receipt, including
adopted receipts. Source-level mechanism references deliberately do not become
slot-to-card mappings. Export/validation read records and pins, not source proofs.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import shlex
import sys
from pathlib import PurePosixPath

import september_intake as intake

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "literature/intake-backlog/theory356"
LIBRARIES = ("literature/september-2026", "literature/october-2026-high-value")
BASELINE = "9982cc20a3544dde6f7e84f5b74e48cdcbd57c6c"
BOUNDARY = "literature/september-2026/snapshots/phase-ik-manifest.json"
BOUNDARY_LEDGER = "literature/september-2026/snapshots/phase-ik-reading-ledger.jsonl"
EXPECTED = {"receipt_references": 3131, "distinct_exact_ids": 2861,
            "main_results": 9995, "proof_map": 12140, "slot_references": 22135,
            "new_exact_ids_after_ik": 2852, "october_adoptions": 279,
            "october_adoptions_from_ik": 9}
KINDS = ("main_results", "proof_map")
AUTHORITY = "advisory-source-scoped-original-slot-question"
COMPLETION = {"original_slot_accounting_complete": True,
              "manual_semantic_mapping_complete": False,
              "required_source_reading_complete": False,
              "receiver_local_adjudication_complete": False,
              "source_theorem_verified": False}
RETAINED = ("reading_depth", "source_anchors", "limitations", "unread_parts",
            "disposition", "reopening_condition")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def path(reference):
    value = Path(reference)
    return value if value.is_absolute() else ROOT / value


def relative(value):
    value = Path(value).resolve()
    return str(value.relative_to(ROOT)) if value.is_relative_to(ROOT) else str(value)


def pin(value):
    value = Path(value).resolve()
    return {"path": relative(value), "sha256": intake.file_hash(value),
            "bytes": value.stat().st_size}


def verify_pin(reference, checked=None):
    require(type(reference) is dict, "pin must be an object")
    require(type(reference.get("path")) is str and reference["path"], "missing pin path")
    require(type(reference.get("sha256")) is str and
            intake.SHA_RE.fullmatch(reference["sha256"]), "invalid SHA256 pin")
    key = (reference["path"], reference["sha256"])
    if checked is not None and key in checked:
        return
    source = path(reference["path"])
    require(source.is_file(), "pinned file missing: " + reference["path"])
    require(intake.file_hash(source) == reference["sha256"],
            "pinned bytes changed: " + reference["path"])
    if "bytes" in reference:
        require(type(reference["bytes"]) is int and
                source.stat().st_size == reference["bytes"], "pinned size differs")
    if checked is not None:
        checked.add(key)


def source_pin(reference):
    """Preserve member/containing-file variance; a member hash is not a tar hash."""
    keys = ("path", "sha256", "bytes", "raw_sha256", "archive_member", "reader_encoding")
    result = {key: reference[key] for key in keys if key in reference}
    if reference.get("reader_encoding") == "tar-member":
        result.update({key: reference[key] for key in ("text_sha256", "line_count")})
    return result


def source_identity(reference):
    return reference["path"], reference.get("archive_member", ""), reference["sha256"]


def verify_source_pin(reference, checked=None):
    require(not path(reference["path"]).is_symlink(), "source reference is a symlink")
    if reference.get("reader_encoding") == "tar-member":
        member = PurePosixPath(reference["archive_member"])
        require(not member.is_absolute() and ".." not in member.parts,
                "unsafe archive-member address")
        verify_pin({"path": reference["path"], "sha256": reference["raw_sha256"]}, checked)
        from september_inventory import read_source_text
        # The frozen reader checks the exact member bytes; no archive extraction or writes.
        read_source_text(reference, repository_root=ROOT)
    else:
        verify_pin(reference, checked)


def physical_row(reference, checked=None, cache=None):
    """Resolve a pinned *physical* line, rejecting bools and negative indices."""
    verify_pin(reference, checked)
    require(type(reference.get("line")) is int and reference["line"] >= 1,
            "physical line must be a positive literal integer")
    key = (reference["path"], reference["sha256"])
    if cache is not None and key in cache:
        lines = cache[key]
    else:
        lines = path(reference["path"]).read_text().splitlines()
        if cache is not None:
            cache[key] = lines
    require(reference["line"] <= len(lines), "physical line outside shard")
    result = json.loads(lines[reference["line"] - 1])
    require(intake.digest(result) == reference.get("record_sha256"),
            "physical row digest differs")
    return result


def load_library(root, frozen_manifest_refs=None):
    root = path(root)
    if frozen_manifest_refs is None:
        manifests = intake.load_shard_manifests(root)
        by_sequence = {intake.read_json(p)["sequence"]: p
                       for p in (root / "validated").glob("*.json")}
        references = [pin(by_sequence[m["sequence"]]) for m in manifests]
    else:
        checked = set()
        for reference in frozen_manifest_refs:
            verify_pin(reference, checked)
        manifests = [intake.read_json(path(p["path"])) for p in frozen_manifest_refs]
        require([m["sequence"] for m in manifests] == list(range(1, len(manifests)+1)),
                "frozen manifest sequence has a gap")
        for manifest in manifests:
            require(manifest["schema"] == intake.MANIFEST_SCHEMA, "manifest schema differs")
            for reference in manifest["shards"]:
                verify_pin(reference, checked)
        references = frozen_manifest_refs
    raw_reads, raw_cards = intake.load_recorded_rows(root, manifests)
    reads = intake.resolve_revisions(raw_reads, "paper_id", "reading")
    cards = intake.resolve_revisions(raw_cards, "mechanism_id", "mechanism")
    locations = {"readings": {}, "mechanisms": {}}
    seen = set()
    for manifest in manifests:
        for shard in manifest["shards"]:
            key = (shard["path"], shard["sha256"])
            if key in seen:
                continue
            seen.add(key)
            identifier = "paper_id" if shard["kind"] == "readings" else "mechanism_id"
            for line, raw in enumerate(path(shard["path"]).read_text().splitlines(), 1):
                if not raw.strip():
                    continue
                record = json.loads(raw)
                locations[shard["kind"]][record[identifier]] = {
                    "path": relative(shard["path"]), "sha256": shard["sha256"],
                    "line": line, "record_sha256": intake.digest(record),
                    "validated_sequence": manifest["sequence"], "kind": shard["kind"]}
    return {"reads": reads, "cards": cards, "locations": locations,
            "manifests": manifests, "manifest_refs": references}


def receipt_identifier(library, reading_sha):
    return "T356R-" + intake.digest([library, reading_sha])


def slot_identifier(library, reading_sha, kind, index):
    require(kind in KINDS, "unknown slot kind")
    require(type(index) is int and index >= 0, "slot index must be a nonnegative literal integer")
    return "T356S-" + intake.digest([library, reading_sha, kind, index])


def build():
    libraries = {name: load_library(name) for name in LIBRARIES}
    inherited = {r["paper_id"] for r in intake.read_jsonl(path(BOUNDARY_LEDGER))
                 if r["status"] != "pending"}
    september = libraries[LIBRARIES[0]]["reads"]
    require(intake.digest(libraries[LIBRARIES[0]]["manifests"][:471]) ==
            intake.read_json(path(BOUNDARY))["validated_shard_manifest_digest"],
            "phase-IK boundary digest differs")
    receipts, slots, sources = [], [], {}
    for name in LIBRARIES:
        library = libraries[name]
        selected = set(library["reads"])
        if name == LIBRARIES[0]:
            selected -= inherited
        assignments = {}
        for paper_id in sorted(selected):
            reading = library["reads"][paper_id]
            assignment_id = reading["assignment_id"]
            assignment_path = path(name) / "assignments" / (assignment_id + ".json")
            if assignment_id not in assignments:
                assignment = intake.read_json(assignment_path)
                assignments[assignment_id] = (assignment,
                    {s["paper_id"]: s for s in assignment["sources"]}, pin(assignment_path))
            assignment, assigned, assignment_pin = assignments[assignment_id]
            source = assigned[paper_id]
            reading_sha = intake.digest(reading)
            receipt_id = receipt_identifier(name, reading_sha)
            adopted = name == LIBRARIES[1] and paper_id in september
            entry = {"schema": "Theory356OriginalReadingJoin-v1",
                "receipt_id": receipt_id, "library_root": name, "paper_id": paper_id,
                "title": source.get("title"), "assignment_id": assignment_id,
                "source_assignment_pin": assignment_pin,
                "canonical_reading": library["locations"]["readings"][paper_id],
                "original_reading_context": {key: reading[key] for key in RETAINED},
                "source_files": source["source_files"],
                "original_source_provenance": {key: source[key] for key in
                    sorted(intake.SOURCE_PROVENANCE_FIELDS | {
                        "exceptional_states", "version", "version_status", "selection_policy",
                        "source_completeness", "intake_action", "reuse_origin"}) if key in source},
                "original_slot_counts": {kind: len(reading[kind]) for kind in KINDS},
                "mechanism_refs": [dict(library["locations"]["mechanisms"][identifier],
                    mechanism_id=identifier) for identifier in reading["mechanism_ids"]],
                "new_exact_id_after_ik": paper_id not in inherited,
                "adopted_october_receipt": adopted,
                "adopted_from_inherited_ik": adopted and paper_id in inherited,
                "same_source_not_independent_evidence": adopted,
                "authority": AUTHORITY, "automatic_promotions": 0, "composable": False,
                "fresh_source_reading_claimed": False,
                "semantic_slot_to_card_mapping_status": "manual-mapping-pending",
                "original_slot_accounting_complete": True}
            receipts.append(entry)
            for source_ref in source["source_files"]:
                source_key = source_identity(source_ref)
                byte_pin = source_pin(source_ref)
                require(source_key not in sources or sources[source_key] == byte_pin,
                        "source byte pin differs under identical path and digest")
                sources[source_key] = byte_pin
            for kind in KINDS:
                for index, payload in enumerate(reading[kind]):
                    slots.append({"schema": "Theory356OriginalSlotQuestion-v1",
                        "slot_id": slot_identifier(name, reading_sha, kind, index),
                        "receipt_id": receipt_id, "library_root": name, "paper_id": paper_id,
                        "reading_sha256": reading_sha, "slot_kind": kind,
                        "zero_based_slot_index": index, "payload_sha256": intake.digest(payload),
                        "original_payload": payload,
                        "reading_context_ref": {"receipt_id": receipt_id,
                            "field": "original_reading_context"},
                        "source_assertion_status": "retained-original-source-assertion",
                        "proof_producer_status": "original-proof-map-retained-with-original-limits"
                            if kind == "proof_map" else "no-proof-reading-credit-from-statement-slot",
                        "semantic_mapping_status": "manual-mapping-pending",
                        "receiver_local_adjudication_status": "not-attested-by-this-export",
                        "authority": AUTHORITY, "automatic_promotions": 0,
                        "composable": False, "fresh_source_reading_claimed": False})
    counts = count_rows(receipts, slots)
    require(all(counts[k] == value for k, value in EXPECTED.items()),
            "source corpus differs from frozen Theory356 denominator")
    metadata = {"schema": "Theory356OriginalSlotBacklogManifest-v1",
        "repository_baseline_commit": BASELINE, "authority": AUTHORITY,
        "automatic_promotions": 0, "composable": False,
        "completion": COMPLETION, "counts": counts,
        "scope": "September canonical receipts outside phase IK plus all October receipts",
        "boundary_pins": [pin(path(BOUNDARY)), pin(path(BOUNDARY_LEDGER))],
        "library_manifest_refs": {name: libraries[name]["manifest_refs"] for name in LIBRARIES},
        "library_manifest_digests": {name: intake.digest(libraries[name]["manifests"])
                                     for name in LIBRARIES},
        "code_pins": [pin(Path(__file__)), pin(ROOT / "apoly/september_intake.py"),
                      pin(ROOT / "apoly/september_inventory.py")],
        "read_claim": "Export reads records only; whole-file hashes add no proof-reading credit.",
        "mapping_guard": "Card references are source-level references, not semantic slot mappings.",
        "adoption_guard": "Repeated library receipts, companions and source families are not independent witnesses.",
        "search_guard": "Lexical retrieval proposes original source questions; it executes no constructor.",
        "source_hash_check_policy": "Physical record pins checked by validate; --source-bytes additionally hashes source files without reading credit."}
    return receipts, slots, [sources[k] for k in sorted(sources)], metadata


def count_rows(receipts, slots):
    counts = Counter(s["slot_kind"] for s in slots)
    return {"receipt_references": len(receipts),
        "distinct_exact_ids": len({r["paper_id"] for r in receipts}),
        "main_results": counts["main_results"], "proof_map": counts["proof_map"],
        "slot_references": len(slots),
        "new_exact_ids_after_ik": len({r["paper_id"] for r in receipts if r["new_exact_id_after_ik"]}),
        "october_adoptions": sum(r["adopted_october_receipt"] for r in receipts),
        "october_adoptions_from_ik": sum(r["adopted_from_inherited_ik"] for r in receipts),
        "receipt_depths": dict(sorted(Counter(r["original_reading_context"]["reading_depth"]
                                             for r in receipts).items())),
        "per_library_receipts": dict(sorted(Counter(r["library_root"] for r in receipts).items())),
        "per_library_card_references": sum(len(r["mechanism_refs"]) for r in receipts),
        "distinct_selected_card_ids": len({p["mechanism_id"] for r in receipts for p in r["mechanism_refs"]})}


def export(output=DEFAULT):
    output = Path(output).resolve()
    receipts, slots, sources, manifest = build()
    output.mkdir(parents=True, exist_ok=True)
    for name, rows in (("receipts.jsonl", receipts), ("slots.jsonl", slots),
                       ("source-pins.jsonl", sources)):
        content = b"".join(intake.canonical_bytes(row) + b"\n" for row in rows)
        target = output / name
        require(not target.exists() or target.read_bytes() == content,
                "refusing to overwrite a different frozen export: " + str(target))
        target.write_bytes(content)
    manifest["artifacts"] = [pin(output / name) for name in
                             ("receipts.jsonl", "slots.jsonl", "source-pins.jsonl")]
    content = json.dumps(manifest, indent=2, sort_keys=True).encode() + b"\n"
    target = output / "manifest.json"
    require(not target.exists() or target.read_bytes() == content,
            "refusing to overwrite a different frozen manifest")
    target.write_bytes(content)
    return {"manifest": relative(target), "counts": manifest["counts"],
            "completion": COMPLETION, "automatic_promotions": 0}


def load_export(output=DEFAULT):
    output = Path(output)
    manifest = intake.read_json(output / "manifest.json")
    require(manifest.get("schema") == "Theory356OriginalSlotBacklogManifest-v1",
            "unsupported backlog manifest")
    require(manifest.get("automatic_promotions") == 0 and
            type(manifest.get("automatic_promotions")) is int and
            manifest.get("composable") is False, "authority boundary differs")
    checked = set()
    for reference in manifest["artifacts"]:
        verify_pin(reference, checked)
    return manifest, intake.read_jsonl(output / "receipts.jsonl"), intake.read_jsonl(output / "slots.jsonl")


def verify_slot(slot, receipt, reading):
    require(slot.get("slot_kind") in KINDS, "unknown slot kind")
    kind = slot["slot_kind"]
    index = slot.get("zero_based_slot_index")
    require(type(index) is int and 0 <= index < len(reading[kind]), "slot index outside reading")
    reading_sha = intake.digest(reading)
    require(slot.get("reading_sha256") == reading_sha, "slot reading hash differs")
    require(slot.get("receipt_id") == receipt["receipt_id"] and
            slot.get("library_root") == receipt["library_root"] and
            slot.get("paper_id") == receipt["paper_id"], "slot receipt identity differs")
    require(slot.get("slot_id") == slot_identifier(receipt["library_root"], reading_sha, kind, index),
            "slot identity differs")
    require(slot.get("original_payload") == reading[kind][index] and
            slot.get("payload_sha256") == intake.digest(reading[kind][index]), "slot payload differs")
    require(slot.get("automatic_promotions") == 0 and type(slot.get("automatic_promotions")) is int
            and slot.get("composable") is False and slot.get("authority") == AUTHORITY,
            "slot authority boundary differs")
    require(slot.get("semantic_mapping_status") == "manual-mapping-pending" and
            slot.get("fresh_source_reading_claimed") is False and
            slot.get("receiver_local_adjudication_status") == "not-attested-by-this-export",
            "export invented reading, semantic mapping or adjudication")
    require(slot.get("reading_context_ref") == {"receipt_id": receipt["receipt_id"],
            "field": "original_reading_context"}, "slot dropped context reference")


def validate(output=DEFAULT, source_bytes=False):
    manifest, receipts, slots = load_export(output)
    require(manifest["completion"] == COMPLETION, "completion boundary differs")
    checked, cache, rows = set(), {}, {}
    for reference in manifest["boundary_pins"] + manifest["code_pins"]:
        verify_pin(reference, checked)
    libraries = {name: load_library(name, manifest["library_manifest_refs"][name]) for name in LIBRARIES}
    require(all(intake.digest(libraries[name]["manifests"]) ==
                manifest["library_manifest_digests"][name] for name in LIBRARIES),
            "frozen manifest digest differs")
    inherited = {r["paper_id"] for r in intake.read_jsonl(path(BOUNDARY_LEDGER)) if r["status"] != "pending"}
    expected_receipts = {(LIBRARIES[0], paper) for paper in libraries[LIBRARIES[0]]["reads"] if paper not in inherited}
    expected_receipts |= {(LIBRARIES[1], paper) for paper in libraries[LIBRARIES[1]]["reads"]}
    require({(r["library_root"], r["paper_id"]) for r in receipts} == expected_receipts and
            len(receipts) == len(expected_receipts), "whole receipt denominator differs")
    by_receipt = {}
    expected_slots = set()
    for receipt in receipts:
        name, paper = receipt["library_root"], receipt["paper_id"]
        reading = physical_row(receipt["canonical_reading"], checked, cache)
        require(reading == libraries[name]["reads"][paper], "referenced reading is not frozen canonical head")
        require(receipt["receipt_id"] == receipt_identifier(name, intake.digest(reading)), "receipt identity differs")
        require(receipt["receipt_id"] not in by_receipt, "duplicate receipt identity")
        require(receipt["original_reading_context"] == {key: reading[key] for key in RETAINED},
                "reading context or guards differ")
        require(receipt["original_slot_counts"] == {kind: len(reading[kind]) for kind in KINDS}, "receipt slot counts differ")
        adopted = name == LIBRARIES[1] and paper in libraries[LIBRARIES[0]]["reads"]
        require(receipt["new_exact_id_after_ik"] is (paper not in inherited) and
                receipt["adopted_october_receipt"] is adopted and
                receipt["adopted_from_inherited_ik"] is (adopted and paper in inherited),
                "adoption or new-target classification differs")
        require(receipt.get("authority") == AUTHORITY and
                type(receipt.get("automatic_promotions")) is int and
                receipt["automatic_promotions"] == 0 and receipt.get("composable") is False
                and receipt.get("fresh_source_reading_claimed") is False and
                receipt.get("semantic_slot_to_card_mapping_status") == "manual-mapping-pending",
                "receipt claims reading credit or semantic promotion")
        verify_pin(receipt["source_assignment_pin"], checked)
        assignment = intake.read_json(path(receipt["source_assignment_pin"]["path"]))
        source = next(s for s in assignment["sources"] if s["paper_id"] == paper)
        require(receipt["source_files"] == source["source_files"], "source version pins differ")
        require(receipt["assignment_id"] == reading["assignment_id"] == assignment["assignment_id"], "assignment differs")
        require([ref["mechanism_id"] for ref in receipt["mechanism_refs"]] == reading["mechanism_ids"], "source card references differ")
        for reference in receipt["mechanism_refs"]:
            card = physical_row(reference, checked, cache)
            require(card == libraries[name]["cards"][reference["mechanism_id"]], "card is not frozen canonical head")
        by_receipt[receipt["receipt_id"]] = receipt
        rows[receipt["receipt_id"]] = reading
        for kind in KINDS:
            expected_slots.update(slot_identifier(name, intake.digest(reading), kind, i) for i in range(len(reading[kind])))
    require(len({s["slot_id"] for s in slots}) == len(slots) and
            {s["slot_id"] for s in slots} == expected_slots, "whole original-slot union differs")
    for slot in slots:
        require(slot["receipt_id"] in by_receipt, "unknown slot receipt")
        verify_slot(slot, by_receipt[slot["receipt_id"]], rows[slot["receipt_id"]])
    counts = count_rows(receipts, slots)
    require(counts == manifest["counts"] and all(counts[k] == v for k, v in EXPECTED.items()), "coverage counts differ")
    source_refs = intake.read_jsonl(Path(output) / "source-pins.jsonl")
    expected_sources = {source_identity(r): source_pin(r) for entry in receipts for r in entry["source_files"]}
    require({source_identity(r): r for r in source_refs} == expected_sources and
            len(source_refs) == len(expected_sources), "source pin index differs")
    if source_bytes:
        for reference in source_refs:
            verify_source_pin(reference, checked)
    return {"schema": "Theory356OriginalSlotValidationReceipt-v1", "status": "pass",
        "counts": counts, "completion": COMPLETION, "source_bytes_checked": source_bytes,
        "source_proof_reading_credit": 0, "automatic_promotions": 0, "composable": False,
        "unique_source_pin_references": len(source_refs), "record_pin_checks": len(checked)}


def coverage(output=DEFAULT):
    manifest, receipts, slots = load_export(output)
    counts = count_rows(receipts, slots)
    require(counts == manifest["counts"], "coverage count differs")
    return {"schema": "Theory356OriginalSlotCoverage-v1", "counts": counts,
        "completion": manifest["completion"], "authority": AUTHORITY,
        "automatic_promotions": 0, "composable": False}


def query(terms, *, output=DEFAULT, limit=10, kind="all", paper_id=None, library=None):
    require(type(terms) is str and len(terms) <= 4096, "query must be a bounded string")
    require(type(limit) is int and 1 <= limit <= 100, "query limit must be an integer from 1 to 100")
    require(kind == "all" or kind in KINDS, "unsupported query slot kind")
    require(paper_id is None or type(paper_id) is str, "paper id must be a string")
    require(library is None or library in LIBRARIES, "unknown library filter")
    try:
        tokens = tuple(dict.fromkeys(t.casefold() for t in shlex.split(terms) if t))
    except ValueError as exc:
        raise ValueError("query has unbalanced quotation marks") from exc
    require(len(tokens) <= 32 and (tokens or paper_id is not None), "query needs terms or a paper-id filter")
    manifest, receipts, slots = load_export(output)
    by_receipt = {r["receipt_id"]: r for r in receipts}
    hits = []
    for slot in slots:
        if (kind != "all" and slot["slot_kind"] != kind or
                paper_id is not None and slot["paper_id"] != paper_id or
                library is not None and slot["library_root"] != library):
            continue
        receipt = by_receipt[slot["receipt_id"]]
        text = (str(receipt["title"]) + " " + slot["paper_id"] + " " +
                json.dumps(slot["original_payload"], ensure_ascii=False)).casefold()
        if not all(token in text for token in tokens):
            continue
        score = sum(text.count(token) for token in tokens)
        hits.append((score, slot, receipt))
    hits.sort(key=lambda hit: (-hit[0], hit[1]["library_root"], hit[1]["paper_id"],
                               hit[1]["slot_kind"], hit[1]["zero_based_slot_index"]))
    return {"schema": "Theory356OriginalSlotQueryResult-v1", "query_terms": list(tokens),
        "query_mode": "all-terms-casefolded-literal-substrings; quoted phrases retained",
        "matching_slot_references": len(hits), "limit": limit,
        "results": [dict(slot, title=receipt["title"],
            canonical_reading=receipt["canonical_reading"],
            original_reading_context=receipt["original_reading_context"],
            source_files=receipt["source_files"],
            source_level_mechanism_refs=receipt["mechanism_refs"],
            adopted_october_receipt=receipt["adopted_october_receipt"])
            for _, slot, receipt in hits[:limit]],
        "authority": AUTHORITY, "automatic_promotions": 0, "composable": False,
        "no_path_claimed": False, "native_execution_added": False,
        "source_pins_status": "frozen-original-assignment-pins; not rehashed by query",
        "source_byte_validation_performed_by_query": False}


def resolve(slot_id, output=DEFAULT):
    require(type(slot_id) is str and slot_id.startswith("T356S-"), "invalid slot id")
    _, receipts, slots = load_export(output)
    by_receipt = {r["receipt_id"]: r for r in receipts}
    selected = [s for s in slots if s["slot_id"] == slot_id]
    require(len(selected) == 1, "unknown or duplicate slot id")
    slot = selected[0]
    receipt = by_receipt[slot["receipt_id"]]
    reading = physical_row(receipt["canonical_reading"])
    verify_slot(slot, receipt, reading)
    return {"slot": slot, "receipt": receipt, "physical_original_payload":
        reading[slot["slot_kind"]][slot["zero_based_slot_index"]],
        "automatic_promotions": 0, "composable": False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT, help="frozen backlog artifact directory")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("export")
    commands.add_parser("coverage")
    validator = commands.add_parser("validate")
    validator.add_argument("--source-bytes", action="store_true")
    search = commands.add_parser("query")
    search.add_argument("terms", nargs="?", default="")
    search.add_argument("--limit", type=int, default=10)
    search.add_argument("--kind", choices=("all",)+KINDS, default="all")
    search.add_argument("--paper-id")
    search.add_argument("--library", choices=LIBRARIES)
    resolver = commands.add_parser("resolve")
    resolver.add_argument("slot_id")
    args = parser.parse_args(argv)
    try:
        if args.command == "export":
            result = export(args.root)
        elif args.command == "coverage":
            result = coverage(args.root)
        elif args.command == "validate":
            result = validate(args.root, args.source_bytes)
        elif args.command == "query":
            result = query(args.terms, output=args.root, limit=args.limit, kind=args.kind,
                           paper_id=args.paper_id, library=args.library)
        else:
            result = resolve(args.slot_id, args.root)
    except (ValueError, OSError, KeyError, json.JSONDecodeError) as exc:
        parser.exit(2, "backlog: " + str(exc) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
