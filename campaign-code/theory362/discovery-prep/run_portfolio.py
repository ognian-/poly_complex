#!/usr/bin/env python3
"""Execute root-reviewed discovery requests after a pinned blind readiness seal.

No native construction, authority promotion, physical corpus read by this
runner, training, atlas mutation or query rewrite is performed. Invoke through
the repository's documented Sage/Python wrapper.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import gzip
from hashlib import sha256
import importlib
import json
from pathlib import Path
import re
import shlex
import sys

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "apoly"))


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    data = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "sha256": sha256(data).hexdigest(), "bytes": len(data)}


def read(path):
    return json.loads((ROOT / path).read_text())


def verify_pin(ref):
    actual = pin(ref["path"])
    if actual["sha256"] != ref["sha256"] or actual["bytes"] != ref["bytes"]:
        raise ValueError("Changed input: " + ref["path"])


def exact_zero(value):
    return type(value) is int and value == 0


def resolve_pointer(value, pointer):
    for token in pointer.lstrip("/").split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portfolio", required=True)
    parser.add_argument("--ready", required=True)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", args.run_id):
        raise ValueError("Safe append-only run ID required")
    portfolio = read(args.portfolio)
    ready = read(args.ready)
    if ready.get("schema") != "Theory362ProspectiveSearchReady-v1" or ready.get("root_ready") is not True or ready.get("blind_ready") is not True:
        raise ValueError("Explicit root BLIND_READY and search readiness seal required")
    if not exact_zero(ready.get("automatic_promotions")) or not exact_zero(portfolio.get("automatic_promotions")):
        raise ValueError("Strict integer zero promotion boundary required")
    ready_pins = {ref["path"]: ref for ref in ready["pins"]}
    required_paths = {args.portfolio, ready["config"], ready["scope"], ready["blind_packet"], str(Path(__file__).relative_to(ROOT)), portfolio["complete_retained_contexts"]["path"]}
    if not required_paths <= set(ready_pins):
        raise ValueError("Readiness omitted an exact runner, proposal, context, scope, configuration or blind seal")
    for ref in ready_pins.values():
        verify_pin(ref)
    for name in ("authoritative_scope", "complete_retained_contexts", "baseline_configuration", "baseline_manual", "prepared_runner", "preparation_script"):
        verify_pin(portfolio[name])
    if args.portfolio != ready.get("portfolio") or ready["scope"] != portfolio["authoritative_scope"]["path"]:
        raise ValueError("Readiness and portfolio identities disagree")
    if (ROOT / "search-current.json").read_bytes() != (ROOT / ready["config"]).read_bytes():
        raise ValueError("Prospective configuration is not actual current")
    config = read(ready["config"])
    if config["backend"] != portfolio["baseline_backend"] or config["entrypoint"] != portfolio["baseline_entrypoint"]:
        raise ValueError("Backend changed after preparation; freeze a new reviewed request portfolio")
    if not exact_zero(config["automatic_promotions"]):
        raise ValueError("Configuration promotion boundary changed")
    context_ref = portfolio["complete_retained_contexts"]
    raw_context = gzip.decompress((ROOT / context_ref["path"]).read_bytes())
    if sha256(raw_context).hexdigest() != context_ref["uncompressed_sha256"] or len(raw_context) != context_ref["uncompressed_bytes"]:
        raise ValueError("Changed complete context content")
    contexts = json.loads(raw_context)
    for row in portfolio["requests"]:
        terms = {t.casefold() for t in shlex.split(row["query"]) if t}
        if not 0 < len(terms) <= 32 or not 0 < len(row["query"]) <= 4096:
            raise ValueError("Unbounded prospective request")
        value = resolve_pointer(contexts, row["full_context"]["json_pointer"])
        if sha256(canonical(value)).hexdigest() != row["full_context"]["record_canonical_sha256"]:
            raise ValueError("Full question/facet/test changed")
        if row["explicit_intent_arguments"] != {} or row["native_checker_budget"] != 0:
            raise ValueError("Unreviewed intent or native budget")
    out = OWN / "runs" / args.run_id
    if out.exists():
        raise ValueError("Append-only run already exists")
    out.mkdir(parents=True)
    refs = []

    def write(name, value, compressed=False):
        target = out / name
        if target.exists():
            raise ValueError("Existing receipt: " + name)
        target.parent.mkdir(parents=True, exist_ok=True)
        raw = canonical(value) if compressed else (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()
        target.write_bytes(gzip.compress(raw, mtime=0) if compressed else raw)
        ref = pin(target)
        if compressed:
            ref.update(uncompressed_bytes=len(raw), uncompressed_sha256=sha256(raw).hexdigest())
        refs.append(ref)
        return ref

    freeze = write("freeze.json", {
        "schema": "Theory362ActualProspectiveSearchFreeze-v1",
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "ready": pin(args.ready), "portfolio": pin(args.portfolio), "actual_current_configuration": pin(ready["config"]),
        "root_scope": pin(ready["scope"]), "blind_packet": pin(ready["blind_packet"]),
        "runner": pin(Path(__file__)), "complete_contexts": context_ref,
        "query_schema": "AtlasObjectBoundSearch.source.query(question, limit=4)",
        "constructor_selection_preceded_by_prospective_search": True,
        "automatic_promotions": 0, "native_checker_budget": 0,
    })
    live = None
    completed = []
    try:
        live = importlib.import_module(config["backend"]).AtlasObjectBoundSearch(given=(), use_catalogue=False, config=config["data"])
        live.verify()
        for row in portfolio["requests"]:
            result = live.source.query(row["query"], limit=row["limit_per_arm"])
            if result["question"] != row["query"] or not exact_zero(result["automatic_promotions"]):
                raise ValueError("Literal request or promotion boundary changed")
            for key in ("literature_candidates", "current_manual_receiver_bindings"):
                if not exact_zero(result[key]["native_checker_calls"]):
                    raise ValueError("Advisory retrieval performed a native construction")
            raw = write(row["anticipated_trace_suffix"], {"frozen_proposal": row, "full_context": row["full_context"], "actual_query": result}, compressed=True)
            completed.append({"request_id": row["request_id"], "kind": row["kind"], "identity": row["identity"],
                              "query": row["query"], "parents": row["target_parent_ids"], "raw": raw,
                              "automatic_promotions": 0, "native_checker_calls": 0,
                              "full_question_closed": False, "first_origin_mathematical_discovery_claimed": False})
            print("PASS prospective " + row["request_id"], flush=True)
        live.verify()
        for ref in ready_pins.values():
            verify_pin(ref)
        write("receipt.json", {"schema": "Theory362ActualProspectiveSearchReceipt-v1", "status": "PASS",
                                "freeze": freeze, "requests": completed, "request_count": len(completed),
                                "all_frozen_requests_executed": len(completed) == portfolio["request_count"],
                                "source_first_chronology_preserved": True,
                                "automatic_promotions": 0, "native_checker_calls": 0,
                                "authority": "Actual guarded advisory discovery retrieval only; mechanism reads, mathematical probes and root admission remain separate.",
                                "postchange_pass": False, "mathematical_completion_claimed": False})
    except BaseException as error:
        write("failure.json", {"schema": "Theory362ProspectiveSearchFailure-v1", "status": "FAIL",
                                "error_type": type(error).__name__, "reason": str(error),
                                "completed_request_ids": [r["request_id"] for r in completed],
                                "automatic_promotions": 0, "native_checker_calls": 0,
                                "resume_policy": "Preserve successful raw receipts and freeze an explicit reviewed continuation; do not replay them as new mathematics."})
        raise
    finally:
        if live is not None:
            live.close()


if __name__ == "__main__":
    main()
