"""Second, separately frozen disjoint source-role pass; no finite math replay.

The inherited residual-alphabet and F5 orbit verifiers are explicitly excluded.
Their useful mathematics is not rerun for the purpose of filling record counts.
"""
from __future__ import annotations
import argparse
from collections import Counter
import gzip
import json
import re
import time

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory257_route_history_kernels import RouteHistoryKernels, RESIDUAL
from theory257_early_route_kernels import EarlyRouteKernels
from theory257_middle_route_kernels import MiddleRouteKernels
from theory257_registration_kernels import RegistrationKernels
from theory257_late_route_kernels import LateRouteKernels
from theory257_canonical_route_scopes import CanonicalRouteScopes
from theory258_bulk_selection import selected
from theory258_bulk_review import accepted, EXCEPTIONS

OUTPUT = "adjudication/theory258/bulk-history-review-v1.jsonl.gz"
REMAINING = "adjudication/theory258/bulk-exceptions-v2.json"
SUMMARY = "adjudication/theory258/bulk-history-summary-v1.json"
DOCS = ["theory258-bulk-histories.md", "theory257-route-history-kernels.md",
        "theory257-registration-kernels.md", "theory257-middle-route-kernels.md",
        "theory257-late-route-review.md", "theory257-canonical-route-scopes.md"]
MODULES = ["theory258_bulk_histories", "theory257_route_history_kernels",
           "theory257_early_route_kernels", "theory257_middle_route_kernels",
           "theory257_registration_kernels", "theory257_late_route_kernels",
           "theory257_canonical_route_scopes", "theory257_canonical_declarations",
           "theory257_role_kernels", "relative_composition_grammar",
           "residual_relift_reflection_grammar"]


def eligible_history(engine, row):
    return engine.matches(row) and row["payload"].get("evidence") != RESIDUAL


def eligible_canonical(engine, row):
    return engine.matches(row) and row["payload"].get("role") != "native-gauge-orbit"


def run(write=False):
    started = time.monotonic()
    packet = json.loads((ROOT / EXCEPTIONS).read_text())
    exceptions = {r["record_id"]: r for r in packet["records"]}
    rows = [r for r in selected() if r["record_id"] in exceptions]
    history, early, middle = RouteHistoryKernels(), EarlyRouteKernels(), MiddleRouteKernels()
    registration, canonical = RegistrationKernels(), CanonicalRouteScopes()
    late = LateRouteKernels(record_ids=[r["record_id"] for r in rows if r["collection"] == "proof_routes"])
    outputs, remaining = [], []
    for row in rows:
        candidates = []
        if eligible_history(history, row): candidates.append(history)
        if early.matches(row): candidates.append(early)
        if middle.matches(row): candidates.append(middle)
        if registration.matches(row): candidates.append(registration)
        if eligible_canonical(canonical, row): candidates.append(canonical)
        match = re.search(r"atlas-deltas/theory(\d+)/", row["source_address"]["path"])
        if row["collection"] == "proof_routes" and match and 150 <= int(match[1]) <= 253:
            candidates.append(late)
        attempts, accepted_verdict = [], None
        for engine in candidates:
            try:
                verdict = engine.adjudicate(row)
            except (ValueError, KeyError, IndexError, TypeError, AttributeError, StopIteration, FileNotFoundError) as error:
                attempts.append({"reader": type(engine).__name__, "exception": str(error)})
                continue
            if accepted(verdict):
                accepted_verdict = verdict
                break
            attempts.append({"reader": type(engine).__name__,
                             "exception": verdict.get("reason", verdict.get("unsupported_reason", "unsupported role"))})
        if accepted_verdict is not None:
            outputs.append({**accepted_verdict, "stratum": row["stratum"], "review_complete": True,
                            "main_adjudication_status": "pending", "fresh_mathematical_result": False,
                            "campaign_authority": "advisory exact applicability of inherited shared source-history argument",
                            "underlying_claim_authority": "unchanged source attribution; not recertified"})
        else:
            remaining.append({**exceptions[row["record_id"]], "second_pass_attempts": attempts})
    pins = {}
    for engine in (history, early, middle, registration, late, canonical):
        sources = getattr(engine, "sources", getattr(engine, "s", None))
        if not all(sources.verify_unchanged().values()):
            raise ValueError("supporting history source changed during check")
        for path, sha in sources.pins.items():
            if path in pins and pins[path] != sha:
                raise ValueError("cross-reader source snapshot disagreement")
            pins[path] = sha
    summary = {"schema": "Theory258-bulk-history-review-v1", "input_exceptions": len(rows),
               "newly_role_supported": len(outputs), "remaining_exceptions": len(remaining),
               "by_collection": dict(Counter(r["collection"] for r in outputs)),
               "by_kernel": dict(Counter(r["kernel_id"] for r in outputs)),
               "remaining_by_collection": dict(Counter(r["collection"] for r in remaining)),
               "mathematical_claims_verified": 0, "fresh_mathematical_results": 0, "automatic_promotions": 0,
               "script_elapsed_seconds": time.monotonic() - started,
               "input_exception_sha256": file_sha(ROOT / EXCEPTIONS), "source_pins": pins,
               "argument_pins": {p: file_sha(ROOT / p) for p in DOCS},
               "code_pins": {f"apoly/{m}.py": file_sha(ROOT / f"apoly/{m}.py") for m in MODULES},
               "main_adjudication_status": "pending"}
    if write:
        raw = "".join(json.dumps(r, sort_keys=True) + "\n" for r in outputs).encode()
        install(OUTPUT, gzip.compress(raw, mtime=0))
        install(REMAINING, json_data({"schema": "Theory258-individual-role-exceptions-v2", "records": remaining,
                                      "parent": EXCEPTIONS, "automatic_promotions": 0, "review_complete": False}))
        summary.update(decision_records=OUTPUT, decision_records_sha256=file_sha(ROOT / OUTPUT),
                       exception_records=REMAINING, exception_records_sha256=file_sha(ROOT / REMAINING))
        install(SUMMARY, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith("pins")}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
