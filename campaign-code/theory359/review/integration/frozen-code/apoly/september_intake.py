"""Manual September source-reading logistics and provisional retrieval only.

No extractor creates receipts. Validation checks attestations, pinned bytes,
anchors, coverage and authority boundaries, not comprehension or mathematics.
No command binds native inputs, executes a constructor or promotes a claim.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sqlite3
import sys

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ROOT = ROOT / "literature/september-2026"
READ_SCHEMA = "SeptemberSourceRead-v1"
CARD_SCHEMA = "SeptemberMechanismCandidate-v1"
ASSIGNMENT_SCHEMA = "SeptemberAssignment-v1"
MANIFEST_SCHEMA = "SeptemberValidatedShard-v1"
AUTHORITY = "advisory-source-scoped"
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
READ_FIELDS = {"schema", "paper_id", "reader_id", "assignment_id", "reading_depth",
    "source_anchors", "section_map", "main_results", "proof_map", "unread_parts",
    "limitations", "mechanism_ids", "disposition", "reopening_condition"}
CARD_FIELDS = {"schema", "mechanism_id", "paper_id", "reader_id", "authority",
    "automatic_promotions", "composable", "source_claim", "anchors", "inputs",
    "operation", "outputs", "guards", "preserved", "forgotten", "residual",
    "positive_instance", "cheap_test", "atlas_hypotheses", "reading_limitations",
    "reopening_condition"}
REVISION_FIELDS = {"supersedes_sha256", "correction_reason"}
FORBIDDEN_FIELDS = {"executor", "semantic_executable", "native_payload",
    "record_to_port_binding", "constructor_binding", "atlas_binding",
    "input_objects_supplied", "proved", "proof_verified", "formally_verified",
    "native", "execution_binding", "construction_ast"}
COMPLETE_DEPTHS = {"structural-read", "selected-deep-read"}
ALL_DEPTHS = COMPLETE_DEPTHS | {"incomplete", "unavailable"}
SOURCE_PROVENANCE_FIELDS = {"collection", "family_id", "git_commit", "manuscript_date",
    "source_overlap", "additional_variants", "claimed_verification", "source_exceptions",
    "source_claimed_dependencies"}


def canonical_bytes(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def file_hash(path):
    hasher = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value, name):
    require(type(value) is str and bool(value.strip()), f"{name}: nonempty string required")
    return value


def literal_int(value, name, lower=0, upper=None):
    require(type(value) is int and value >= lower and
            (upper is None or value <= upper), f"{name}: literal integer out of bounds")
    return value


def list_value(value, name):
    require(type(value) is list, f"{name}: list required")
    return value


def string_list(value, name, nonempty=False):
    list_value(value, name)
    require(not nonempty or bool(value), f"{name}: nonempty list required")
    for item in value:
        text(item, name)
    return value


def reject_capabilities(value):
    if type(value) is dict:
        require(not (FORBIDDEN_FIELDS & set(value)), "invented execution or authoritative binding")
        for item in value.values():
            reject_capabilities(item)
    elif type(value) is list:
        for item in value:
            reject_capabilities(item)


def object_fields(value, required, optional=(), name="record"):
    require(type(value) is dict, f"{name}: object required")
    require(required <= set(value), f"{name}: missing fields {sorted(required - set(value))}")
    require(set(value) <= required | set(optional),
            f"{name}: unknown fields {sorted(set(value) - required - set(optional))}")
    reject_capabilities(value)
    if "supersedes_sha256" in value or "correction_reason" in value:
        require(REVISION_FIELDS <= set(value), "correction needs predecessor hash and reason")
        require(bool(SHA_RE.fullmatch(value["supersedes_sha256"])), "bad correction predecessor hash")
        text(value["correction_reason"], "correction_reason")


def read_jsonl(path):
    path = Path(path)
    result = []
    with path.open(encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                row = json.loads(line, parse_constant=lambda x: (_ for _ in ()).throw(
                    ValueError("nonfinite JSON number")))
            except ValueError as error:
                raise ValueError(f"{path}:{number}: {error}") from error
            require(type(row) is dict, f"{path}:{number}: object required")
            result.append(row)
    return result


def read_json(path):
    with Path(path).open(encoding="utf-8") as stream:
        return json.load(stream)


def immutable_json(path, value):
    """Publish new evidence or reuse identical bytes; never overwrite it."""
    path = Path(path)
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2,
                      allow_nan=False).encode("utf-8") + b"\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("xb") as stream:
            stream.write(data)
    except FileExistsError:
        require(path.read_bytes() == data, f"refusing to overwrite frozen artifact: {path}")
    return {"path": str(path.resolve()), "sha256": file_hash(path), "bytes": len(data)}


def effective_inventory(inventory_path, corrections_path=None):
    from september_inventory import load_effective_inventory
    return load_effective_inventory(Path(inventory_path), corrections_path)


def correction_pin(inventory_path):
    path = Path(inventory_path).parent / "inventory-corrections.jsonl"
    return {"path": str(path.resolve()), "sha256": file_hash(path),
            "bytes": path.stat().st_size} if path.exists() else None


def create_assignments(inventory_path, root=DEFAULT_ROOT, size=10, pilot_papers=()):
    literal_int(size, "assignment size", 1, 25)
    inventory_path, root = Path(inventory_path).resolve(), Path(root).resolve()
    frozen = file_hash(inventory_path)
    corrections = correction_pin(inventory_path)
    rows = sorted(effective_inventory(inventory_path), key=lambda row: row["paper_id"])
    ids = [text(row.get("paper_id"), "inventory paper_id") for row in rows]
    require(len(ids) == len(set(ids)), "duplicate inventory paper_id")
    require(file_hash(inventory_path) == frozen, "inventory changed while assigning")
    require(correction_pin(inventory_path) == corrections, "inventory corrections changed while assigning")
    by_id = {row["paper_id"]: row for row in rows}
    require(len(pilot_papers) == len(set(pilot_papers)), "duplicate pilot paper selection")
    pilots = []
    for paper in sorted(pilot_papers):
        require(paper in by_id, "pilot paper is not an exact frozen inventory ID")
        suffix = re.fullmatch(r"2609\.(\d+)(?:v\d+)?", paper)
        require(suffix is not None, "unsupported pilot paper ID")
        pilots.append((f"pilot-{suffix[1]}", [by_id[paper]]))
    require(len({name for name, _ in pilots}) == len(pilots), "pilot assignment naming collision")
    effective_sha = digest(rows)
    # Check the old manifest before creating any new assignment files.
    manifest_path = root / "assignments-manifest.json"
    if manifest_path.exists():
        old = read_json(manifest_path)
        require(old["inventory"]["sha256"] == frozen and old["assignment_size"] == size and
                old.get("inventory_corrections") == corrections and
                old.get("pilot_papers", []) == sorted(pilot_papers),
                "changed inventory, corrections, pilots or size requires a new campaign root; frozen assignments preserved")
    pins = []
    remaining = [row for row in rows if row["paper_id"] not in set(pilot_papers)]
    batches = [(f"batch-{start // size + 1:04d}", remaining[start:start + size])
               for start in range(0, len(remaining), size)]
    for assignment_id, sources in [*pilots, *batches]:
        packet = {"schema": ASSIGNMENT_SCHEMA, "assignment_id": assignment_id,
            "inventory_sha256": frozen, "paper_ids": [row["paper_id"] for row in sources],
            "effective_inventory_sha256": effective_sha,
            "inventory_corrections_sha256": corrections["sha256"] if corrections else None,
            "sources": sources, "manual_reading_required": True,
            "automatic_promotions": 0}
        pins.append(immutable_json(root / "assignments" / f"{assignment_id}.json", packet))
    manifest = {"schema": "SeptemberAssignmentsManifest-v1",
        "inventory": {"path": str(inventory_path), "sha256": frozen,
                      "bytes": inventory_path.stat().st_size},
        "assignment_size": size, "source_count": len(rows), "assignments": pins,
        "effective_inventory_sha256": effective_sha, "inventory_corrections": corrections,
        "pilot_papers": sorted(pilot_papers),
        "manual_reading_required": True, "automatic_promotions": 0}
    immutable_json(manifest_path, manifest)
    return manifest


def load_assignments(root):
    root = Path(root).resolve()
    manifest = read_json(root / "assignments-manifest.json")
    inventory = manifest["inventory"]
    require(file_hash(inventory["path"]) == inventory["sha256"], "frozen inventory changed")
    require(correction_pin(inventory["path"]) == manifest.get("inventory_corrections"),
            "frozen inventory corrections changed or unpinned correction appeared")
    effective_rows = sorted(effective_inventory(inventory["path"]), key=lambda row: row["paper_id"])
    require(digest(effective_rows) == manifest["effective_inventory_sha256"], "effective inventory differs")
    effective_by_id = {row["paper_id"]: row for row in effective_rows}
    assignments = {}
    assigned = set()
    for pin in manifest["assignments"]:
        require(file_hash(pin["path"]) == pin["sha256"], "frozen assignment changed")
        row = read_json(pin["path"])
        require(row.get("schema") == ASSIGNMENT_SCHEMA, "assignment schema differs")
        require(row["inventory_sha256"] == inventory["sha256"], "assignment inventory differs")
        require(row["effective_inventory_sha256"] == manifest["effective_inventory_sha256"],
                "assignment effective inventory differs")
        ids = row["paper_ids"]
        require(ids == [source["paper_id"] for source in row["sources"]], "assignment source IDs differ")
        require(all(source == effective_by_id.get(source["paper_id"]) for source in row["sources"]),
                "assignment source differs from effective inventory")
        require(len(ids) == len(set(ids)) and not (assigned & set(ids)), "overlapping assignments")
        assigned.update(ids)
        require(row["assignment_id"] not in assignments, "duplicate assignment ID")
        assignments[row["assignment_id"]] = row
    require(len(assigned) == manifest["source_count"], "assignment coverage differs")
    return manifest, assignments


def source_key(reference):
    return reference["path"], reference.get("archive_member")


def required_sources(source):
    """Prefer TeX over duplicate PDF/HTML, retaining all inventoried TeX members."""
    refs = source["source_files"]
    if any(ref.get("role") == "primary_tex" for ref in refs):
        return [ref for ref in refs if ref.get("role") not in {"primary_pdf", "primary_html"}]
    pdfs = [ref for ref in refs if ref.get("role") == "primary_pdf"]
    return pdfs or [ref for ref in refs if ref.get("role") == "primary_html"]


def _metadata_span(lines, start, end):
    """Cheap hostile guard, not a complete TeX semantic parser."""
    content = "\n".join(lines[start - 1:end])
    before = "\n".join(lines[:start - 1])
    complete = "\n".join(lines)
    if r"\begin{document}" in complete and r"\begin{document}" not in before + content:
        return True
    if before.rfind(r"\begin{abstract}") > before.rfind(r"\end{abstract}"):
        return True
    if r"\begin{abstract}" in content or re.search(r"\\(?:title|author|maketitle)\b", content):
        return True
    return False


class AnchorValidator:
    def __init__(self, source, text_reader=None, repository_root=ROOT):
        self.source = source
        self.repository_root = Path(repository_root)
        self.refs = {source_key(ref): ref for ref in source["source_files"]}
        require(len(self.refs) == len(source["source_files"]), "duplicate source-file reference")
        self.cache = {}
        if text_reader is None:
            from september_inventory import read_source_text
            self.reader = lambda ref: read_source_text(ref, repository_root=self.repository_root)
        else:
            self.reader = text_reader

    def lines(self, key):
        if key not in self.cache:
            ref = self.refs[key]
            source_path = self.repository_root / ref["path"]
            source_dir = self.repository_root / self.source["source_dir"]
            require(source_path.resolve().is_relative_to(source_dir.resolve()),
                    "source reference escapes frozen source directory")
            require(not source_path.is_symlink(), "source reference is a symlink")
            if "archive_member" in ref:
                member = PurePosixPath(ref["archive_member"])
                require(not member.is_absolute() and ".." not in member.parts,
                        "unsafe archive-member address")
            content = self.reader(ref)
            require(type(content) is str, "source reader did not return text")
            lines = content.splitlines()
            require(len(lines) == ref["line_count"], "source line count differs")
            self.cache[key] = lines
        return self.cache[key]

    def check(self, anchor, *, proof=False):
        object_fields(anchor, {"path", "sha256", "start_line", "end_line", "purpose"},
                      {"archive_member"}, "source anchor")
        key = source_key(anchor)
        require(key in self.refs, "anchor path/member is not in assigned paper")
        reference = self.refs[key]
        require(type(anchor["sha256"]) is str and SHA_RE.fullmatch(anchor["sha256"])
                and anchor["sha256"] == reference["sha256"], "anchor source hash differs")
        text(anchor["purpose"], "anchor purpose")
        start = literal_int(anchor["start_line"], "anchor start_line", 1)
        end = literal_int(anchor["end_line"], "anchor end_line", start)
        lines = self.lines(key)
        require(end <= len(lines), "anchor extends beyond frozen source")
        if proof:
            require(anchor["purpose"] == "proof", "proof mechanism requires a proof-purpose anchor")
            require(not _metadata_span(lines, start, end), "metadata or abstract cannot anchor a proof mechanism")
        return key, start, end


def resolve_revisions(rows, key_field, label):
    heads = {}
    known_hashes = {}
    # Input ordering is manifest chronology, never lexicographic record content.
    for row in rows:
        identifier = row[key_field]
        hashed = digest(row)
        if identifier in heads:
            require(row.get("supersedes_sha256") == digest(heads[identifier]),
                    f"duplicate {label} without exact predecessor correction")
            text(row.get("correction_reason"), "correction_reason")
        else:
            require("supersedes_sha256" not in row, f"unknown predecessor for {label} correction")
        require(hashed not in known_hashes, f"duplicate {label} row")
        heads[identifier] = row
        known_hashes[hashed] = identifier
    return heads


def validate_reading(row, assignment, source, validator):
    object_fields(row, READ_FIELDS, REVISION_FIELDS, "source reading")
    require(row["schema"] == READ_SCHEMA, "reading schema differs")
    require(row["paper_id"] == source["paper_id"], "reading paper is not assigned")
    require(row["assignment_id"] == assignment["assignment_id"], "reading assignment differs")
    text(row["reader_id"], "reader_id")
    require(row["reading_depth"] in ALL_DEPTHS, "unsupported reading depth")
    for name in ("disposition", "reopening_condition"):
        text(row[name], name)
    for name in ("unread_parts", "limitations", "mechanism_ids"):
        string_list(row[name], name)
    require(len(row["mechanism_ids"]) == len(set(row["mechanism_ids"])), "duplicate listed mechanism ID")
    spans = {}
    for anchor in list_value(row["source_anchors"], "source_anchors"):
        key, start, end = validator.check(anchor)
        if anchor["purpose"] == "structural-traversal":
            spans.setdefault(key, []).append((start, end))
    for part in list_value(row["section_map"], "section_map"):
        object_fields(part, {"section", "summary"}, name="section map")
        text(part["section"], "section label")
        text(part["summary"], "section summary")
    for result in list_value(row["main_results"], "main_results"):
        object_fields(result, {"statement", "hypotheses", "anchor"}, name="main result")
        text(result["statement"], "result statement")
        string_list(result["hypotheses"], "result hypotheses")
        validator.check(result["anchor"])
        require(result["anchor"]["purpose"] in {"statement", "hypotheses"},
                "main result requires a statement/hypotheses anchor")
    for proof in list_value(row["proof_map"], "proof_map"):
        object_fields(proof, {"mechanism", "steps", "anchor"}, name="proof map")
        text(proof["mechanism"], "proof mechanism")
        string_list(proof["steps"], "proof steps", nonempty=True)
        validator.check(proof["anchor"], proof=True)
    if row["reading_depth"] in COMPLETE_DEPTHS:
        completeness = source.get("source_completeness", "")
        exceptional = source.get("exceptional_states", [])
        require(not (source.get("asset_status") == "tex_partial_readable" or
                completeness.startswith("partial") or
                any(flag in exceptional for flag in {"source_archive_truncated",
                    "structural_reading_incomplete_source", "full_paper_structure_not_available"}) or
                any(flag.startswith(("archive_parse_failed:", "archive_member_budget_exceeded",
                                     "oversized_tex_member:", "nontext_tex_member:"))
                    for flag in exceptional)), "partial source cannot support complete structural reading")
        require(not row["unread_parts"], "complete structural reading has unread parts")
        require(bool(row["section_map"] and row["main_results"] and row["proof_map"]),
                "shallow structural receipt lacks source-specific structure/result/proof maps")
        required = required_sources(source)
        require(bool(required), "no substantive source for complete structural reading")
        for ref in required:
            key = source_key(ref)
            intervals = sorted(spans.get(key, []))
            boundary = 1
            for start, end in intervals:
                require(start <= boundary, "structural traversal has unread line gap")
                boundary = max(boundary, end + 1)
            require(boundary > ref["line_count"], "structural traversal does not cover full source")
            require(not ref.get("replacement_characters", 0),
                    "decoding replacement requires an incomplete receipt and review")
    else:
        require(bool(row["unread_parts"] or row["limitations"]),
                "incomplete/unavailable receipt needs explicit debt")
        if row["reading_depth"] == "unavailable":
            require(not row["mechanism_ids"], "unavailable source cannot supply mechanisms")


def validate_card(row, reading, validator):
    object_fields(row, CARD_FIELDS, REVISION_FIELDS | {"proof_status"}, "mechanism candidate")
    require(row["schema"] == CARD_SCHEMA, "mechanism schema differs")
    text(row["mechanism_id"], "mechanism_id")
    require(row["paper_id"] == reading["paper_id"], "mechanism paper differs from reading")
    require(row["reader_id"] == reading["reader_id"], "mechanism reader differs from active reading")
    require(reading["reading_depth"] != "unavailable", "unavailable source supplied a mechanism")
    require(row["authority"] == AUTHORITY, "mechanism authority exceeds advisory source scope")
    require(type(row["automatic_promotions"]) is int and row["automatic_promotions"] == 0,
            "automatic_promotions must be literal zero")
    require(row["composable"] is False, "mechanism is not an executable composition")
    require(row.get("proof_status", "source-asserted") == "source-asserted",
            "raw intake proof status is source-asserted, not independently verified")
    for name in ("source_claim", "operation", "residual", "positive_instance",
                 "cheap_test", "reopening_condition"):
        text(row[name], name)
    for name in ("inputs", "outputs", "guards", "preserved", "forgotten", "reading_limitations"):
        string_list(row[name], name, nonempty=name in {"inputs", "outputs", "guards", "reading_limitations"})
    anchors = list_value(row["anchors"], "mechanism anchors")
    require(bool(anchors), "mechanism needs exact source anchors")
    proof_found = False
    for anchor in anchors:
        validator.check(anchor, proof=anchor.get("purpose") == "proof")
        proof_found |= anchor["purpose"] == "proof"
    require(proof_found, "keyword/metadata extraction is not a proof mechanism")
    for proposal in list_value(row["atlas_hypotheses"], "atlas_hypotheses"):
        object_fields(proposal, {"lineage", "possible_use", "missing_input", "test", "status"},
                      name="atlas hypothesis")
        require(proposal["status"] == "proposal", "atlas hypothesis must remain a proposal")
        for name in ("lineage", "possible_use", "missing_input", "test"):
            text(proposal[name], name)


def validate_batch(assignment, readings, mechanisms, *, previous_readings=(),
                   previous_mechanisms=(), text_reader=None, repository_root=ROOT,
                   partial=False):
    """Return active rows after syntactic/source-pin checks, never theorem checks."""
    require(assignment.get("schema") == ASSIGNMENT_SCHEMA, "wrong assignment schema")
    sources = {row["paper_id"]: row for row in assignment["sources"]}
    require(list(sources) == assignment["paper_ids"], "assignment source coverage differs")
    require(len(sources) == len(assignment["sources"]), "duplicate assigned source")
    # Historical readings supply correction lineage, not fresh verification.
    all_readings = [*previous_readings, *readings]
    for row in all_readings:
        require(row.get("paper_id") in sources, "reading paper is not assigned")
    heads = resolve_revisions(all_readings, "paper_id", "source reading")
    require(type(partial) is bool, "partial must be a literal boolean")
    if partial:
        require(bool(heads), "partial publication needs an actual source receipt")
        require(set(heads) <= set(sources), "partial receipt outside assignment")
    else:
        require(set(heads) == set(sources), "batch needs a receipt for every assigned source")
    validators = {}
    for paper, row in heads.items():
        validators[paper] = AnchorValidator(sources[paper], text_reader, repository_root)
        validate_reading(row, assignment, sources[paper], validators[paper])
    cards = resolve_revisions([*previous_mechanisms, *mechanisms], "mechanism_id", "mechanism")
    listed = {identifier: paper for paper, row in heads.items() for identifier in row["mechanism_ids"]}
    require(sum(len(row["mechanism_ids"]) for row in heads.values()) == len(listed),
            "mechanism ID listed by multiple papers")
    require(set(cards) == set(listed), "reading/mechanism ID coverage differs")
    for identifier, row in cards.items():
        paper = row.get("paper_id")
        require(paper in heads and listed[identifier] == paper, "mechanism paper is not assigned/listed")
        validate_card(row, heads[paper], validators[paper])
    return {"schema": "SeptemberBatchValidation-v1", "assignment_id": assignment["assignment_id"],
        "source_count": len(heads), "assignment_source_count": len(sources),
        "assignment_missing_papers": sorted(set(sources) - set(heads)),
        "publication_complete": set(heads) == set(sources),
        "depths": dict(sorted(Counter(
            row["reading_depth"] for row in heads.values()).items())),
        "mechanism_count": len(cards), "readings": list(heads.values()),
        "mechanisms": list(cards.values()), "validation_scope": "fields, pinned source bytes, anchors and coverage attestations only",
        "mathematical_claims_verified": False, "automatic_promotions": 0,
        "composable": False, "native_checker_calls": 0}


def load_shard_manifests(root):
    manifests = [read_json(path) for path in sorted((Path(root) / "validated").glob("*.json"))]
    # Sequence numbers establish correction chronology independent of filenames.
    manifests.sort(key=lambda row: row["sequence"])
    require([m["sequence"] for m in manifests] == list(range(1, len(manifests) + 1)),
            "validation manifest sequence has a gap or duplicate")
    for manifest in manifests:
        require(manifest.get("schema") == MANIFEST_SCHEMA, "validation manifest schema differs")
        for pin in manifest["shards"]:
            require(file_hash(pin["path"]) == pin["sha256"],
                    "validated shard overwritten; append a correction in a new file")
    return manifests


def load_recorded_rows(root, manifests=None):
    manifests = load_shard_manifests(root) if manifests is None else manifests
    readings, mechanisms, seen = [], [], set()
    for manifest in manifests:
        for pin in manifest["shards"]:
            key = (pin["path"], pin["sha256"])
            if key in seen:
                continue
            seen.add(key)
            rows = read_jsonl(pin["path"])
            (readings if pin["kind"] == "readings" else mechanisms).extend(rows)
    return readings, mechanisms


def validate_shards(root, assignment_path, readings_path=None, mechanisms_path=None,
                    *, partial=False):
    root = Path(root).resolve()
    _, assignments = load_assignments(root)
    assignment = read_json(assignment_path)
    require(assignment.get("assignment_id") in assignments and
            assignment == assignments[assignment["assignment_id"]], "assignment is not frozen in this campaign")
    batch = assignment["assignment_id"]
    readings_path = Path(readings_path or root / "readings" / f"{batch}.jsonl").resolve()
    mechanisms_path = Path(mechanisms_path or root / "mechanisms" / f"{batch}.jsonl").resolve()
    require(readings_path.is_relative_to(root / "readings") and
            mechanisms_path.is_relative_to(root / "mechanisms"), "reader shards must stay in campaign directories")
    manifests = load_shard_manifests(root)
    prior_readings, prior_cards = load_recorded_rows(root, manifests)
    current_pins = [{"kind": kind, "path": str(path), "sha256": file_hash(path),
                     "bytes": path.stat().st_size} for kind, path in
                    (("readings", readings_path), ("mechanisms", mechanisms_path))]
    prior_keys = {(pin["kind"], pin["path"], pin["sha256"])
                  for manifest in manifests for pin in manifest["shards"]}
    new_readings = [] if ("readings", str(readings_path), current_pins[0]["sha256"]) in prior_keys else read_jsonl(readings_path)
    new_cards = [] if ("mechanisms", str(mechanisms_path), current_pins[1]["sha256"]) in prior_keys else read_jsonl(mechanisms_path)
    papers = set(assignment["paper_ids"])
    result = validate_batch(assignment, new_readings, new_cards,
        previous_readings=[row for row in prior_readings if row["paper_id"] in papers],
        previous_mechanisms=[row for row in prior_cards if row["paper_id"] in papers],
        partial=partial)
    for pin in current_pins:
        require(file_hash(pin["path"]) == pin["sha256"], "reader shard changed during validation")
    already = next((manifest for manifest in manifests if manifest["shards"] == current_pins), None)
    if already is not None:
        result["shard_manifest"] = already
        return result
    manifest = {"schema": MANIFEST_SCHEMA, "sequence": len(manifests) + 1,
        "assignment_id": batch, "assignment_sha256": digest(assignment), "shards": current_pins,
        "source_count": result["source_count"], "depths": result["depths"],
        "assignment_source_count": result["assignment_source_count"],
        "assignment_missing_papers": result["assignment_missing_papers"],
        "publication_complete": result["publication_complete"],
        "mechanism_count": result["mechanism_count"], "validation_scope": result["validation_scope"],
        "mathematical_claims_verified": False, "automatic_promotions": 0}
    name = f"{manifest['sequence']:06d}-{batch}-{digest(current_pins)[:16]}.json"
    immutable_json(root / "validated" / name, manifest)
    result["shard_manifest"] = manifest
    return result


def coverage(root=DEFAULT_ROOT):
    manifest, assignments = load_assignments(root)
    readings, cards = load_recorded_rows(root)
    heads = resolve_revisions(readings, "paper_id", "source reading")
    mechanisms = resolve_revisions(cards, "mechanism_id", "mechanism")
    assigned = {paper for assignment in assignments.values() for paper in assignment["paper_ids"]}
    require(set(heads) <= assigned, "recorded receipt outside frozen census")
    return {"schema": "SeptemberCoverage-v1", "inventory_sha256": manifest["inventory"]["sha256"],
        "effective_inventory_sha256": manifest["effective_inventory_sha256"],
        "inventory_corrections": manifest.get("inventory_corrections"),
        "assigned_sources": len(assigned), "recorded_receipts": len(heads),
        "missing_papers": sorted(assigned - set(heads)),
        "depths": dict(sorted(Counter(row["reading_depth"] for row in heads.values()).items())),
        "structurally_read_sources": sum(row["reading_depth"] in COMPLETE_DEPTHS for row in heads.values()),
        "mechanism_candidates": len(mechanisms), "underlying_proofs_verified": False,
        "source_pins_rechecked": False,
        "validation_scope": "byte-pinned recorded shards and coverage attestations; unchanged source mathematics not replayed",
        "automatic_promotions": 0, "composable": False}


def publish_snapshot(root=DEFAULT_ROOT, label=""):
    """Export a full-denominator ledger and current advisory backlog, not readings."""
    require(type(label) is str and re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", label),
            "snapshot label must be a bounded lower-case identifier")
    root = Path(root).resolve()
    census = coverage(root)
    assignment_manifest, assignments = load_assignments(root)
    shard_manifests = load_shard_manifests(root)
    readings, cards = load_recorded_rows(root, shard_manifests)
    active_reads = resolve_revisions(readings, "paper_id", "source reading")
    active_cards = resolve_revisions(cards, "mechanism_id", "mechanism")
    sources = {source["paper_id"]: source for assignment in assignments.values()
               for source in assignment["sources"]}
    ledger = []
    for paper, source in sorted(sources.items()):
        reading = active_reads.get(paper)
        ledger.append({"schema": "SeptemberReadingLedgerEntry-v1",
            "paper_id": paper, "base_id": source["base_id"], "version": source.get("version"),
            "title": source.get("title"), "categories": source.get("categories", []),
            "asset_status": source.get("asset_status"),
            "source_dir": source["source_dir"],
            "status": reading["reading_depth"] if reading else "pending",
            "reading_receipt_sha256": digest(reading) if reading else None,
            "mechanism_ids": reading["mechanism_ids"] if reading else [],
            "limitations": reading["limitations"] if reading else ["No source reading receipt published yet"],
            "unread_parts": reading["unread_parts"] if reading else ["Assigned source not yet published as read"],
            "authority": AUTHORITY, "underlying_proofs_verified": False,
            "automatic_promotions": 0, "composable": False})
    pins = []
    for kind, rows in (("reading-ledger", ledger),
                       ("mechanism-backlog", [active_cards[key] for key in sorted(active_cards)])):
        path = root / "snapshots" / f"{label}-{kind}.jsonl"
        data = b"".join(canonical_bytes(row) + b"\n" for row in rows)
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with path.open("xb") as stream:
                stream.write(data)
        except FileExistsError:
            require(path.read_bytes() == data, "snapshot changed; use a fresh label")
        pins.append({"kind": kind, "path": str(path), "sha256": file_hash(path),
                     "bytes": len(data), "rows": len(rows)})
    receipt = {"schema": "SeptemberIntakeSnapshot-v1", "label": label,
        "coverage": census, "assignment_manifest_sha256": digest(assignment_manifest),
        "validated_shard_manifest_digest": digest(shard_manifests),
        "code_sha256": file_hash(Path(__file__)), "artifacts": pins,
        "export_generates_readings": False, "automatic_promotions": 0,
        "composable": False}
    immutable_json(root / "snapshots" / f"{label}-manifest.json", receipt)
    return {**receipt, "coverage": {key: value for key, value in census.items()
                                    if key != "missing_papers"}}


def searchable_text(card):
    # IDs, paths, verdicts and reader labels are provenance, not rank features.
    return "\n".join([card["source_claim"], card["operation"], *card["inputs"],
        *card["outputs"], *card["guards"], *card["preserved"], *card["forgotten"],
        card["residual"], card["positive_instance"], card["cheap_test"],
        *[p["possible_use"] + " " + p["missing_input"] for p in card["atlas_hypotheses"]]])


def paper_lead(source, reading=None):
    """A catalogue/reading lead, including sources with no mechanism cards."""
    aliases = sorted({source["paper_id"], source["base_id"],
                      *[alias["paper_id"] for alias in source.get("aliases", [])]})
    lead = {"schema": "SeptemberPaperLead-v1", "paper_id": source["paper_id"],
        "base_id": source["base_id"], "version": source.get("version"),
        "version_resolution": source.get("version_resolution"), "id_aliases": aliases,
        "title": source.get("title"), "categories": source.get("categories", []),
        "source_dir": source["source_dir"],
        "source_availability": {"asset_status": source.get("asset_status"),
            "source_completeness": source.get("source_completeness"),
            "exceptional_states": source.get("exceptional_states", []),
            "source_files": source["source_files"]},
        "reading_status": reading["reading_depth"] if reading else "pending",
        "reading": reading,
        "mechanism_ids": reading["mechanism_ids"] if reading else [],
        "authority": AUTHORITY, "automatic_promotions": 0, "composable": False,
        "proof_status": "source-asserted" if reading and reading["reading_depth"] != "unavailable" else "not-read",
        "input_objects_supplied": False, "record_to_port_binding": False,
        "lead_kind": "catalogue-and-source-reading; not an executable mechanism"}
    provenance = {key: source[key] for key in sorted(SOURCE_PROVENANCE_FIELDS) if key in source}
    if provenance:
        # Collection metadata and reported verification never set authority or proof status.
        lead["source_provenance"] = provenance
    return lead


def paper_searchable_text(lead):
    reading = lead["reading"] or {}
    return "\n".join([lead["title"] or "", *lead["id_aliases"], *lead["categories"],
        *[part["section"] + " " + part["summary"] for part in reading.get("section_map", [])],
        *[result["statement"] + " " + " ".join(result["hypotheses"])
          for result in reading.get("main_results", [])],
        *[proof["mechanism"] + " " + " ".join(proof["steps"])
          for proof in reading.get("proof_map", [])]])


def _verify_reference_pins(references, checked):
    for ref in references:
        expected = ref.get("raw_sha256", ref["sha256"])
        path = ROOT / ref["path"]
        require(not path.is_symlink(), "issued source reference is a symlink")
        if str(path) not in checked:
            checked[str(path)] = file_hash(path)
        require(checked[str(path)] == expected,
                "issued source bytes changed; append source/version correction")


def _require_advisory_card(card):
    require(card["authority"] == AUTHORITY and card["composable"] is False and
            type(card["automatic_promotions"]) is int and card["automatic_promotions"] == 0,
            "unclamped card cannot enter provisional retrieval")
    reject_capabilities(card)


def verify_issued_paper_pins(papers, assignments, *, checked=None):
    sources = {source["paper_id"]: source for assignment in assignments.values()
               for source in assignment["sources"]}
    checked = {} if checked is None else checked
    for paper in papers:
        require(paper["paper_id"] in sources, "paper lead outside frozen assignment census")
        _verify_reference_pins(sources[paper["paper_id"]]["source_files"], checked)
    return len(checked)


def verify_issued_source_pins(cards, assignments, *, checked=None):
    """Rehash issued source files/archives only; do not replay source mathematics."""
    sources = {source["paper_id"]: source for assignment in assignments.values()
               for source in assignment["sources"]}
    checked = {} if checked is None else checked
    for card in cards:
        require(card["paper_id"] in sources, "indexed card outside frozen assignment census")
        refs = {source_key(ref): ref for ref in sources[card["paper_id"]]["source_files"]}
        for anchor in card["anchors"]:
            key = source_key(anchor)
            require(key in refs and anchor["sha256"] == refs[key]["sha256"],
                    "indexed source anchor differs from frozen inventory")
            ref = refs[key]
            _verify_reference_pins([ref], checked)
    return len(checked)


def lookup_paper(identifier, root=DEFAULT_ROOT):
    """Resolve an exact frozen identity; never send an ID through lexical search."""
    text(identifier, "paper ID")
    root = Path(root).resolve()
    census, assignments = load_assignments(root)
    manifests = load_shard_manifests(root)
    readings, cards = load_recorded_rows(root, manifests)
    heads = resolve_revisions(readings, "paper_id", "source reading")
    active_cards = resolve_revisions(cards, "mechanism_id", "mechanism")
    leads = [paper_lead(source, heads.get(source["paper_id"]))
             for assignment in assignments.values() for source in assignment["sources"]]
    exact = [lead for lead in leads if lead["paper_id"] == identifier]
    matches = exact or [lead for lead in leads if identifier in lead["id_aliases"]]
    require(bool(matches), "paper ID not in frozen canonical catalogue; versions are not inferred")
    require(len(matches) == 1, "paper ID is ambiguous; use an exact canonical version ID")
    lead = matches[0]
    mechanisms = []
    for key, card in sorted(active_cards.items()):
        if card["paper_id"] != lead["paper_id"]:
            continue
        _require_advisory_card(card)
        mechanisms.append(dict(card, authority=AUTHORITY, automatic_promotions=0,
            composable=False, proof_status="source-asserted",
            reading_depth=lead["reading_status"], input_objects_supplied=False,
            record_to_port_binding=False))
    checked = {}
    verify_issued_source_pins(mechanisms, assignments, checked=checked)
    issued_count = verify_issued_paper_pins([lead], assignments, checked=checked)
    return {"schema": "SeptemberPaperLookup-v1", "requested_id": identifier,
        "canonical_id": lead["paper_id"], "paper": lead, "mechanisms": mechanisms,
        "inventory_sha256": census["inventory"]["sha256"],
        "validated_shard_manifest_digest": digest(manifests),
        "authority": AUTHORITY, "automatic_promotions": 0, "composable": False,
        "native_checker_calls": 0, "issued_source_pins_rechecked": True,
        "issued_source_file_count": issued_count, "full_mathematics_revalidated": False,
        "bounded_conclusion": "exact frozen paper lead; source claims are not verified or executable"}


def rebuild_index(root=DEFAULT_ROOT, database=None):
    root = Path(root).resolve()
    database = Path(database or root / "search.sqlite").resolve()
    require(database.is_relative_to(root), "provisional index must stay in campaign directory")
    census = coverage(root)
    manifests = load_shard_manifests(root)
    readings, cards = load_recorded_rows(root, manifests)
    heads = resolve_revisions(readings, "paper_id", "source reading")
    candidates = resolve_revisions(cards, "mechanism_id", "mechanism")
    _, assignments = load_assignments(root)
    papers = {source["paper_id"]: paper_lead(source, heads.get(source["paper_id"]))
              for assignment in assignments.values() for source in assignment["sources"]}
    # Recheck the authority envelope, not full unchanged source mathematics.
    for card in candidates.values():
        _require_advisory_card(card)
    database.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(database)
    try:
        with connection:
            connection.execute("CREATE TABLE IF NOT EXISTS index_meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
            connection.execute("CREATE TABLE IF NOT EXISTS cards (mechanism_id TEXT PRIMARY KEY, paper_id TEXT NOT NULL, payload TEXT NOT NULL)")
            connection.execute("CREATE VIRTUAL TABLE IF NOT EXISTS cards_fts USING fts5(mechanism_id UNINDEXED, paper_id UNINDEXED, body, tokenize='unicode61')")
            connection.execute("CREATE TABLE IF NOT EXISTS papers (paper_id TEXT PRIMARY KEY, payload TEXT NOT NULL)")
            connection.execute("CREATE VIRTUAL TABLE IF NOT EXISTS papers_fts USING fts5(paper_id UNINDEXED, body, tokenize='unicode61')")
            connection.execute("DELETE FROM cards")
            connection.execute("DELETE FROM cards_fts")
            connection.execute("DELETE FROM papers")
            connection.execute("DELETE FROM papers_fts")
            connection.execute("DELETE FROM index_meta")
            for identifier, card in sorted(candidates.items()):
                payload = dict(card, proof_status="source-asserted", reading_depth=heads[card["paper_id"]]["reading_depth"])
                connection.execute("INSERT INTO cards VALUES (?,?,?)", (identifier, card["paper_id"], canonical_bytes(payload).decode()))
                connection.execute("INSERT INTO cards_fts VALUES (?,?,?)", (identifier, card["paper_id"], searchable_text(card)))
            for identifier, lead in sorted(papers.items()):
                connection.execute("INSERT INTO papers VALUES (?,?)", (identifier, canonical_bytes(lead).decode()))
                connection.execute("INSERT INTO papers_fts VALUES (?,?)", (identifier, paper_searchable_text(lead)))
            metadata = {"schema": "SeptemberProvisionalIndex-v1", "inventory_sha256": census["inventory_sha256"],
                "effective_inventory_sha256": census["effective_inventory_sha256"],
                "assignments_manifest_sha256": file_hash(root / "assignments-manifest.json"),
                "shard_manifest_digest": digest(manifests), "indexed_cards": len(candidates),
                "indexed_paper_families": len({card["paper_id"] for card in candidates.values()}),
                "indexed_catalogue_papers": len(papers), "indexed_recorded_papers": len(heads),
                "code_sha256": file_hash(Path(__file__)), "authority": AUTHORITY,
                "proof_status": "source-asserted", "automatic_promotions": 0, "composable": False,
                "tokenizer": "unicode61", "ranking": "FTS5 bm25, mechanism_id tie-break, one result per paper",
                "source_pins_rechecked": False, "full_mathematics_revalidated": False}
            for key, value in metadata.items():
                connection.execute("INSERT INTO index_meta VALUES (?,?)", (key, json.dumps(value)))
    finally:
        connection.close()
    return {**metadata, "database": str(database), "database_sha256": file_hash(database)}


def _check_index_metadata(metadata, manifests, census, root):
    require(metadata["shard_manifest_digest"] == digest(manifests),
            "provisional index stale; explicitly rebuild it")
    require(metadata["inventory_sha256"] == census["inventory"]["sha256"] and
            metadata["effective_inventory_sha256"] == census["effective_inventory_sha256"] and
            metadata["assignments_manifest_sha256"] == file_hash(root / "assignments-manifest.json"),
            "provisional index inventory/assignment pins stale")
    require(metadata["code_sha256"] == file_hash(Path(__file__)),
            "provisional index code stale; explicitly rebuild it")


def _fts_expression(question):
    tokens = sorted(set(re.findall(r"[^\W_]+", question.lower(), flags=re.UNICODE)))
    return " OR ".join('"' + token.replace('"', '""') + '"' for token in tokens)


def query_index(question, root=DEFAULT_ROOT, database=None, limit=8):
    text(question, "question")
    literal_int(limit, "query limit", 1, 100)
    root = Path(root).resolve()
    database = Path(database or root / "search.sqlite").resolve()
    require(database.is_relative_to(root), "provisional index must stay in campaign directory")
    require(database.exists(), "provisional index unavailable; explicitly rebuild it")
    manifests = load_shard_manifests(root)
    census_manifest, assignments = load_assignments(root)
    uri = database.as_uri() + "?mode=ro&immutable=1"
    connection = sqlite3.connect(uri, uri=True)
    try:
        metadata = {key: json.loads(value) for key, value in connection.execute("SELECT key,value FROM index_meta")}
        _check_index_metadata(metadata, manifests, census_manifest, root)
        expression = _fts_expression(question)
        matches = []
        scanned = 0
        seen = set()
        if expression:
            cursor = connection.execute("SELECT c.payload,bm25(cards_fts) AS score FROM cards_fts JOIN cards c ON c.mechanism_id=cards_fts.mechanism_id WHERE cards_fts MATCH ? ORDER BY score,c.mechanism_id", (expression,))
            for payload, score in cursor:
                scanned += 1
                card = json.loads(payload)
                if card["paper_id"] in seen:
                    continue
                seen.add(card["paper_id"])
                card.update(authority=AUTHORITY, automatic_promotions=0, composable=False,
                            proof_status="source-asserted", retrieval_score=score,
                            input_objects_supplied=False, record_to_port_binding=False)
                matches.append(card)
                if len(matches) == limit:
                    break
    finally:
        connection.close()
    issued_pin_count = verify_issued_source_pins(matches, assignments)
    return {"schema": "SeptemberProvisionalQuery-v1", "question": question, "limit": limit,
        "index": metadata, "matches": matches, "rows_scanned_to_cap": scanned,
        "diversity": "at most one card per pinned paper version; cross-version aliases unreviewed",
        "authority": AUTHORITY, "automatic_promotions": 0, "composable": False,
        "native_checker_calls": 0,
        "issued_source_pins_rechecked": True, "issued_source_file_count": issued_pin_count,
        "full_mathematics_revalidated": False,
        "bounded_conclusion": "advisory retrieval only; empty/capped results are not mathematical no-path"}


def query_papers(question, root=DEFAULT_ROOT, database=None, limit=8):
    """Search catalogue and reading summaries without inventing mechanism cards."""
    text(question, "question")
    literal_int(limit, "query limit", 1, 100)
    root = Path(root).resolve()
    database = Path(database or root / "search.sqlite").resolve()
    require(database.is_relative_to(root), "provisional index must stay in campaign directory")
    require(database.exists(), "provisional index unavailable; explicitly rebuild it")
    manifests = load_shard_manifests(root)
    census, assignments = load_assignments(root)
    connection = sqlite3.connect(database.as_uri() + "?mode=ro&immutable=1", uri=True)
    try:
        metadata = {key: json.loads(value) for key, value in connection.execute("SELECT key,value FROM index_meta")}
        _check_index_metadata(metadata, manifests, census, root)
        require("indexed_catalogue_papers" in metadata,
                "provisional paper index unavailable; explicitly rebuild it")
        matches = []
        expression = _fts_expression(question)
        if expression:
            rows = connection.execute("SELECT p.payload,bm25(papers_fts) AS score FROM papers_fts JOIN papers p ON p.paper_id=papers_fts.paper_id WHERE papers_fts MATCH ? ORDER BY score,p.paper_id LIMIT ?",
                                      (expression, limit))
            for payload, score in rows:
                lead = json.loads(payload)
                lead.update(authority=AUTHORITY, automatic_promotions=0, composable=False,
                            input_objects_supplied=False, record_to_port_binding=False,
                            retrieval_score=score)
                matches.append(lead)
    finally:
        connection.close()
    issued_count = verify_issued_paper_pins(matches, assignments)
    return {"schema": "SeptemberPaperQuery-v1", "question": question, "limit": limit,
        "index": metadata, "matches": matches, "authority": AUTHORITY,
        "automatic_promotions": 0, "composable": False, "native_checker_calls": 0,
        "issued_source_pins_rechecked": True, "issued_source_file_count": issued_count,
        "full_mathematics_revalidated": False,
        "bounded_conclusion": "catalogue/source-reading leads; empty results are not mathematical no-path"}


def parser():
    argument_parser = argparse.ArgumentParser(description=__doc__)
    argument_parser.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    commands = argument_parser.add_subparsers(dest="command", required=True)
    assignments = commands.add_parser("assignments")
    assignments.add_argument("--inventory", type=Path)
    assignments.add_argument("--size", type=int, default=10)
    assignments.add_argument("--pilot-paper", action="append", default=[],
                             help="exact inventory paper ID; separate immutable pilot-XXXXX assignment")
    validate = commands.add_parser("validate")
    validate.add_argument("--assignment", type=Path, required=True)
    validate.add_argument("--readings", type=Path)
    validate.add_argument("--mechanisms", type=Path)
    validate.add_argument("--partial", action="store_true",
                          help="publish only actual completed receipts; missing assignment papers stay pending")
    commands.add_parser("coverage")
    snapshot = commands.add_parser("snapshot")
    snapshot.add_argument("--label", required=True)
    index = commands.add_parser("index")
    index.add_argument("action", choices=["rebuild"])
    index.add_argument("--database", type=Path)
    query = commands.add_parser("query")
    query.add_argument("question")
    query.add_argument("--limit", type=int, default=8)
    query.add_argument("--database", type=Path)
    paper = commands.add_parser("paper", help="exact canonical/base ID lookup, independent of the disposable index")
    paper.add_argument("paper_id")
    papers = commands.add_parser("papers", help="catalogue/reading search, including sources with no mechanism cards")
    papers.add_argument("question")
    papers.add_argument("--limit", type=int, default=8)
    papers.add_argument("--database", type=Path)
    return argument_parser


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        if args.command == "assignments":
            result = create_assignments(args.inventory or args.root / "inventory.jsonl", args.root,
                                        args.size, args.pilot_paper)
        elif args.command == "validate":
            result = validate_shards(args.root, args.assignment, args.readings, args.mechanisms,
                                     partial=args.partial)
            result = {key: value for key, value in result.items() if key not in {"readings", "mechanisms"}}
        elif args.command == "coverage":
            result = coverage(args.root)
        elif args.command == "snapshot":
            result = publish_snapshot(args.root, args.label)
        elif args.command == "index":
            result = rebuild_index(args.root, args.database)
        elif args.command == "paper":
            result = lookup_paper(args.paper_id, args.root)
        elif args.command == "papers":
            result = query_papers(args.question, args.root, args.database, args.limit)
        else:
            result = query_index(args.question, args.root, args.database, args.limit)
        print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
        return 0
    except (ValueError, OSError, KeyError, TypeError, sqlite3.Error) as error:
        print(json.dumps({"status": "rejected", "reason": str(error),
                          "automatic_promotions": 0, "composable": False}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
