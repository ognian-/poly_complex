"""Fifth exact source-role allocation; unchanged inherited predicates and guards."""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timezone
import gzip
import json
from pathlib import Path
import re
import sys
import time

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory257_role_kernels import SnapshotSources
from theory257_route_history_kernels import RouteHistoryKernels
from theory257_early_route_kernels import EarlyRouteKernels
from theory257_middle_route_kernels import MiddleRouteKernels
from theory257_registration_kernels import RegistrationKernels
from theory257_late_route_kernels import LateRouteKernels
from theory257_canonical_route_scopes import CanonicalRouteScopes
from theory257_noncanonical_higher import LaterHigher
from theory258_bulk_review import review as initial_review
from theory258_bulk_histories import eligible_history, eligible_canonical
from theory258_bulk_tail import Tail, CanonicalTail
from theory258_bulk_native_memory import FACTORIES
from theory260_bulk_review import StrictMemory, complete as parent_complete, snapshot, ERRORS, DOCS
from theory261_bulk_selection import selected, MANIFEST, RECORDS

OUT = "adjudication/theory261/bulk-role-review-v1.jsonl.gz"
EXCEPTIONS = "adjudication/theory261/bulk-exceptions-v1.json"
SUMMARY = "adjudication/theory261/bulk-review-summary-v1.json"
OBSERVER = {"residual_signatures", "coordinates"}


class AllocatedHigher(CanonicalTail):
    def __init__(self, rows):
        self.s = SnapshotSources()
        self.arrays, self.trees, self.input_cache = {}, {}, {}
        self.ids = {r["record_id"] for r in rows if r["collection"] == "higher_cells"
                    and r["stratum"] == "canonical-base"}
        self.s.raw(MANIFEST)


class AllocatedTail(Tail):
    def __init__(self, rows):
        super().__init__([])
        self.canonical = AllocatedHigher(rows)


def complete(row, verdict, stage):
    result = parent_complete(row, verdict, stage)
    result.pop("theory260_review_stage", None)
    result["theory261_review_stage"] = stage
    return result


def code_pins():
    modules = {m.__file__ for name, m in sys.modules.items()
               if name.startswith(("theory257_", "theory258_", "theory259_", "theory260_bulk", "theory261_bulk"))
               and getattr(m, "__file__", None)}
    modules.add(__file__)
    return {str(Path(p).resolve().relative_to(ROOT)): file_sha(p) for p in modules}


def run(write=False):
    start, clock = time.monotonic(), datetime.now(timezone.utc).isoformat()
    allrows = selected()
    rows = [r for r in allrows if r["collection"] not in OBSERVER]
    byid = {r["record_id"]: r for r in rows}
    manifest_sha = file_sha(ROOT / MANIFEST)
    first, exceptions, pins = initial_review(rows)
    decisions = [complete(byid[v["record_id"]], v, "inherited-role-declaration") for v in first]
    todo = {v["record_id"]: v for v in exceptions}
    history, early, middle = RouteHistoryKernels(), EarlyRouteKernels(), MiddleRouteKernels()
    registration, canonical = RegistrationKernels(), CanonicalRouteScopes()
    late = LateRouteKernels(record_ids=[r["record_id"] for r in rows if r["record_id"] in todo
                                       and r["collection"] == "proof_routes"])
    higher, later, memory, tail = AllocatedHigher(rows), LaterHigher(), StrictMemory(), AllocatedTail(rows)
    engines = (history, early, middle, registration, canonical, late, higher, later, memory, tail)
    remaining = []
    for row in rows:
        rid = row["record_id"]
        if rid not in todo:
            continue
        candidates = []
        if eligible_history(history, row):
            candidates.append(history)
        for engine in (early, middle, registration):
            if engine.matches(row):
                candidates.append(engine)
        if eligible_canonical(canonical, row):
            candidates.append(canonical)
        match = re.search(r"atlas-deltas/theory(\d+)/", row["source_address"]["path"])
        if row["collection"] == "proof_routes" and match and 150 <= int(match[1]) <= 253:
            candidates.append(late)
        if row["collection"] == "higher_cells":
            candidates.append(higher if row["stratum"] == "canonical-base" else later)
        if row["collection"] == "proof_routes" and row["stratum"] == "canonical-base" and rid.split("-")[0] in FACTORIES:
            candidates.append(memory)
        candidates.append(tail)
        attempts = []
        for engine in candidates:
            try:
                verdict = engine.adjudicate(row)
                decisions.append(complete(row, verdict, type(engine).__name__))
                break
            except ERRORS as error:
                attempts.append({"reader": type(engine).__name__, "reason": str(error)})
        else:
            remaining.append({**todo[rid], "attempts": attempts, "selected_payload": row["payload"]})
    for engine in engines:
        snapshot(pins, getattr(engine, "sources", getattr(engine, "s", None)))
    snapshot(pins, tail.canonical.s)
    if file_sha(ROOT / MANIFEST) != manifest_sha:
        raise ValueError("selection changed during review")
    if len(decisions) + len(remaining) != len(rows) or len({r["record_id"] for r in decisions}) != len(decisions):
        raise ValueError("bulk partition failure")
    summary = {"schema": "Theory261-bulk-role-review-v1", "selected": len(allrows),
               "allocated_nonobserver": len(rows), "completed_source_roles": len(decisions),
               "individual_exceptions": len(remaining),
               "by_collection": dict(Counter(r["collection"] for r in decisions)),
               "by_kernel": dict(Counter(r.get("kernel_id", "role-rejection") for r in decisions)),
               "by_stage": dict(Counter(r["theory261_review_stage"] for r in decisions)),
               "remaining_by_collection": dict(Counter(r["collection"] for r in remaining)),
               "observer_lane": dict(Counter(r["collection"] for r in allrows if r["collection"] in OBSERVER)),
               "strict_emitters": {k: {"emitted": len(e.rows), "errors": e.errors} for k, e in memory.emitters.items()},
               "mathematical_claims_verified": 0, "fresh_mathematical_results": 0, "automatic_promotions": 0,
               "started_utc": clock, "finished_utc": datetime.now(timezone.utc).isoformat(),
               "script_elapsed_seconds": time.monotonic() - start,
               "timing_scope": "automated exact source-role applicability, not manual theorem-review throughput",
               "selected_records": RECORDS, "selected_records_sha256": file_sha(ROOT / RECORDS),
               "selection_manifest_sha256": manifest_sha, "source_pins": pins, "code_pins": code_pins(),
               "argument_pins": {p: file_sha(ROOT / p) for p in [*DOCS, "theory261-bulk-review.md"]},
               "main_adjudication_status": "pending"}
    if write:
        install(OUT, gzip.compress("".join(json.dumps(r, sort_keys=True) + "\n" for r in decisions).encode(), mtime=0))
        install(EXCEPTIONS, json_data({"schema": "Theory261-individual-source-role-exceptions-v1",
                                      "records": remaining, "automatic_promotions": 0}))
        summary.update(decision_records=OUT, decision_records_sha256=file_sha(ROOT / OUT),
                       exception_records=EXCEPTIONS, exception_records_sha256=file_sha(ROOT / EXCEPTIONS))
        install(SUMMARY, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith("pins") and k != "by_kernel"}, indent=2))
    return decisions, remaining, summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
