"""New exact residual allocation over unchanged inherited role predicates."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import gzip
import json
import re
import time

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory257_role_kernels import require
from theory258_bulk_tail import Tail
from theory260_bulk_residuals import ResidualReview as ParentResidualReview, Sources as ParentSources
from theory261_bulk_selection import selected, MANIFEST, BASELINE
from theory261_bulk_review import complete, snapshot, ERRORS, code_pins

OUT = "adjudication/theory261/bulk-residual-review-v1.jsonl.gz"
SUMMARY = "adjudication/theory261/bulk-residual-summary-v1.json"
EXCEPTIONS = "adjudication/theory261/bulk-residual-exceptions-v1.json"


class Sources(ParentSources):
    def path(self, relative):
        require(not re.search(r"theory261-(blind|development|heldout|corpus)", relative), "sealed campaign input forbidden")
        return super().path(relative)


class ResidualReview(ParentResidualReview):
    def __init__(self, rows):
        self.s = Sources()
        self.old = self.s.data("theory257-observer-frame-v2.jsonl")
        self.canonical = None
        self.ids = {r["record_id"] for r in rows}
        self.tail = Tail([])
        self.tail.s = self.s
        self.tail.c.s = self.s

    def adjudicate(self, row):
        result = super().adjudicate(row)
        result["baseline_commit"] = BASELINE
        result["schema"] = "Theory261ResidualSourceReview-v1"
        return complete(row, result, "ResidualReview")


def run(write=False):
    start, clock = time.monotonic(), datetime.now(timezone.utc).isoformat()
    rows = [r for r in selected() if r["collection"] == "residual_signatures"]
    require(len(rows) == 500, "residual allocation changed")
    engine, output, errors = ResidualReview(rows), [], []
    for row in rows:
        try:
            output.append(engine.adjudicate(row))
        except ERRORS as error:
            errors.append({"record_id": row["record_id"], "reason": str(error), "selected_payload": row["payload"]})
    pins = {}
    snapshot(pins, engine.s)
    summary = {"schema": "Theory261-residual-source-role-v1", "allocated": len(rows), "completed": len(output),
               "exceptions": errors, "by_kernel": dict(Counter(r["kernel_id"] for r in output)),
               "source_pins": pins, "selection_manifest_sha256": file_sha(ROOT / MANIFEST),
               "started_utc": clock, "finished_utc": datetime.now(timezone.utc).isoformat(),
               "script_elapsed_seconds": time.monotonic() - start, "mathematical_claims_verified": 0,
               "fresh_mathematical_results": 0, "automatic_promotions": 0,
               "code_pins": code_pins(), "argument_pins": {p: file_sha(ROOT / p) for p in (
                   "theory258-observer-review.md", "theory259-bulk-residuals.md", "theory260-bulk-residuals.md",
                   "theory261-bulk-residuals.md")}, "main_adjudication_status": "pending"}
    if write:
        install(OUT, gzip.compress("".join(json.dumps(r, sort_keys=True) + "\n" for r in output).encode(), mtime=0))
        install(EXCEPTIONS, json_data({"schema": "Theory261-residual-exceptions-v1", "records": errors,
                                      "review_complete": not errors, "automatic_promotions": 0}))
        summary.update(decision_records=OUT, decision_records_sha256=file_sha(ROOT / OUT),
                       exception_records=EXCEPTIONS, exception_records_sha256=file_sha(ROOT / EXCEPTIONS))
        install(SUMMARY, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith("pins")}, indent=2))
    return output, errors, summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
