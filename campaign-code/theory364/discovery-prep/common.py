"""Lossless portfolio helpers. Importing this module does no I/O or search."""
from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from datetime import datetime, timezone
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import shlex

SCHEMA = "LosslessProspectivePortfolio-v2"
DECLARATION = re.compile(r"\b(input(?:_sort)?|output(?:_sort)?|interface)(?:\s*[:=]\s*|\s+)([A-Za-z][A-Za-z0-9_-]*)\b")
STOP = frozenset("a an the and or to of in on at by for from with without which that this these those is are be as how can supply supplies construct construction missing current remaining operand actual full retain retained preserve preserving beyond pending determine compare identify identify all every use used through while before after only into has have first more explicit new old genuine literal receiver local question required also result scope tests test proved checked admitted already localmaps mappings corrected extend establishes establish map maps".split())
BLOCKED = frozenset(("input", "output", "interface", "input_sort", "output_sort"))


def now():
    return datetime.now(timezone.utc).isoformat()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()


def digest(value):
    return sha256(canonical(value)).hexdigest()


def resolve(root, path):
    path = Path(path)
    return path if path.is_absolute() else root / path


def pin(root, path):
    path = resolve(root, path).resolve()
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(root)) if path.is_relative_to(root) else str(path), sha256=sha256(raw).hexdigest(), bytes=len(raw))


def verify_pin(root, ref):
    actual = pin(root, ref["path"])
    if actual["sha256"] != ref["sha256"] or actual["bytes"] != ref["bytes"]:
        raise ValueError("Changed pinned input: " + ref["path"])


def read(root, path):
    path = resolve(root, path)
    raw = path.read_bytes()
    return json.loads(gzip.decompress(raw) if path.suffix == ".gz" else raw)


def write(root, output, name, value, compressed=False):
    target = output / name
    target.parent.mkdir(parents=True, exist_ok=True)
    raw = canonical(value) if compressed else (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode()
    # Exclusive creation prevents accidental replacement of frozen evidence.
    with target.open("xb") as handle:
        handle.write(gzip.compress(raw, mtime=0) if compressed else raw)
    ref = pin(root, target)
    if compressed:
        ref.update(uncompressed_sha256=sha256(raw).hexdigest(), uncompressed_bytes=len(raw))
    return ref


def exact_zero(value):
    return type(value) is int and value == 0


def walk(value, pointer=""):
    if isinstance(value, dict):
        yield pointer, value
        for key, child in value.items():
            yield from walk(child, pointer + "/" + str(key).replace("~", "~0").replace("/", "~1"))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk(child, pointer + "/" + str(index))


def pointer(value, address):
    if not address:
        return value
    for token in address.lstrip("/").split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def assert_zero_tree(value):
    for _, item in walk(value):
        if "automatic_promotions" in item and not exact_zero(item["automatic_promotions"]):
            raise ValueError("Nonzero/noninteger authority boundary in input")


def lexical_bounds(query):
    terms = {term.casefold() for term in shlex.split(query) if term}
    if not 0 < len(query) <= 4096 or not 0 < len(terms) <= 32:
        raise ValueError("Query exceeds public Source lexical budget")
    if not re.fullmatch(r"[A-Za-z0-9 ]+", query) or DECLARATION.search(query):
        raise ValueError("Lexical query is not punctuation free or declares typed intent")
    return dict(characters=len(query), unique_casefolded_shlex_terms=len(terms), max_terms=32, labelled_intent_declarations=0)


def string_leaves(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for child in value.values():
            yield from string_leaves(child)
    elif isinstance(value, list):
        for child in value:
            yield from string_leaves(child)


def short_query(operand, identity, used, explicit=None):
    """A lexical subset is advisory; complete operand remains separately pinned.

    Identity terms provide only deterministic query disambiguation. No source
    scoring, receiver inference, typed declaration or construction occurs.
    """
    text = explicit if explicit is not None else " ".join(string_leaves(operand))
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    terms = []
    removed = []
    for term in re.findall(r"[A-Za-z0-9]+", text):
        term = term.casefold()
        if term in BLOCKED or term in STOP:
            removed.append(term)
        elif term not in terms:
            terms.append(term)
    if not terms:
        raise ValueError("Missing substantive lexical operand: " + identity)
    query = " ".join(terms[:32])
    disambiguation = []
    if query in used:
        disambiguation = [term.casefold() for term in re.findall(r"[A-Za-z0-9]+", identity) if term.casefold() not in BLOCKED]
        disambiguation = list(dict.fromkeys(disambiguation))[:12]
        query = " ".join(list(dict.fromkeys(terms[:32-len(disambiguation)] + disambiguation)))
    if query in used:
        raise ValueError("Duplicate lexical proposal requires root-reviewed override: " + identity)
    lexical_bounds(query)
    used.add(query)
    return query, dict(policy="verbatim operand lexical subset; no inferred native intent", removed_stop_or_declaration_tokens=removed, omitted_substantive_terms=terms[32:], disambiguation_terms=disambiguation, explicit_reviewable_override=explicit is not None)


def inventory(scope):
    questions = {q["commitment_id"]: deepcopy(q) for q in scope["questions"]}
    if len(questions) != len(scope["questions"]):
        raise ValueError("Duplicate parent IDs")
    facets = {}
    for qid, question in questions.items():
        for address, obj in walk(question):
            if "facet_id" not in obj:
                continue
            fid = obj["facet_id"]
            record = facets.setdefault(fid, dict(facet_id=fid, record_variants=[], parent_occurrences=[], parents=[]))
            if digest(obj) not in {v["canonical_sha256"] for v in record["record_variants"]}:
                record["record_variants"].append(dict(canonical_sha256=digest(obj), full_record=deepcopy(obj)))
            record["parent_occurrences"].append(dict(commitment_id=qid, json_pointer="/full_original_parent_records/" + qid + address, record_canonical_sha256=digest(obj)))
            if qid not in record["parents"]:
                record["parents"].append(qid)
    current = defaultdict(list)
    for qid, question in questions.items():
        # Later append-only receiver interpretations supersede earlier local
        # debt for execution, while every earlier object stays in the inventory.
        latest = {}
        for obj in question.get("current_facet_receiver_interpretations", []):
            if "current_remaining_operand" not in obj or not obj["current_remaining_operand"]:
                raise ValueError("Facet has no current remaining operand: " + obj["facet_id"])
            latest[obj["facet_id"]] = obj
        for obj in latest.values():
            entry = dict(commitment_id=qid, full_interpretation=deepcopy(obj))
            current[obj["facet_id"]].append(entry)
    current_records = {}
    for fid, rows in current.items():
        operands = {digest(row["full_interpretation"]["current_remaining_operand"]): row["full_interpretation"]["current_remaining_operand"] for row in rows}
        current_records[fid] = dict(facet_id=fid, parents=list(dict.fromkeys(row["commitment_id"] for row in rows)), current_remaining_operand=list(operands.values()), full_receiver_interpretations=rows, all_full_facet_variants=deepcopy(facets[fid]["record_variants"]))
    candidates = {}
    for qid, question in questions.items():
        for obj in question.get("pending_candidate_extensions", []):
            fid = obj["facet_id"]
            entry = candidates.setdefault(fid, dict(facet_id=fid, full_packet_variants=[], receiver_parent_occurrences=[]))
            if digest(obj) not in {v["canonical_sha256"] for v in entry["full_packet_variants"]}:
                entry["full_packet_variants"].append(dict(canonical_sha256=digest(obj), full_record=deepcopy(obj)))
            entry["receiver_parent_occurrences"].append(qid)
    # Keep root-declared packets in addition to receiver-local variants.
    for _, obj in walk(scope.get("new_discoveries", {})):
        if obj.get("facet_id") in candidates and "parents" in obj:
            entry = candidates[obj["facet_id"]]
            entry.setdefault("root_declared_full_packets", []).append(deepcopy(obj))
    return questions, facets, current_records, candidates


def verify_opening_gate(root, gate_path, scope_path, campaign):
    gate = read(root, gate_path)
    required = ("root_ready", "blind_ready", "clean_committed_opening", "fresh_bounded_blind_completed")
    if gate.get("schema") != "LosslessProspectiveOpeningGate-v1" or any(gate.get(k) is not True for k in required):
        raise ValueError("Root clean-opening and fresh blind seal is required before scope/context intake")
    if gate.get("campaign") != campaign or gate.get("scope") != pin(root, scope_path)["path"]:
        raise ValueError("Opening gate campaign/scope mismatch")
    if not exact_zero(gate.get("automatic_promotions")) or not re.fullmatch(r"[0-9a-f]{40}", gate.get("baseline_commit", "")):
        raise ValueError("Opening gate lacks exact clean baseline/promotion boundary")
    refs = {ref["path"]: ref for ref in gate.get("pins", [])}
    for name in ("scope", "blind_packet", "baseline_record"):
        if gate.get(name) not in refs:
            raise ValueError("Opening gate omitted pin: " + name)
    for ref in refs.values():
        verify_pin(root, ref)
    return gate
