"""New frozen higher allocation under inherited boundary-role predicates.

Only allocation changes. All ancestry, incidence, source-operand and authority
guards in the inherited adjudicators remain active. No filler is constructed.
"""
from collections import Counter
import gzip
import json
import time
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory257_role_kernels import SnapshotSources
from theory257_canonical_higher import CanonicalHigher
from theory257_noncanonical_higher import LaterHigher
from theory258_bulk_selection import selected
from theory258_bulk_review import accepted

INPUT = "adjudication/theory258/bulk-exceptions-v2.json"
OUTPUT = "adjudication/theory258/bulk-higher-review-v1.jsonl.gz"
SUMMARY = "adjudication/theory258/bulk-higher-summary-v1.json"


class SelectedCanonicalHigher(CanonicalHigher):
    def __init__(self, rows):
        self.s = SnapshotSources()
        self.arrays, self.trees, self.input_cache = {}, {}, {}
        self.ids = {r["record_id"] for r in rows if r["collection"] == "higher_cells"
                    and r["stratum"] == "canonical-base"}
        self.s.raw(INPUT)


def run():
    started = time.monotonic()
    ids = {r["record_id"] for r in json.loads((ROOT / INPUT).read_text())["records"]}
    rows = [r for r in selected() if r["record_id"] in ids and r["collection"] == "higher_cells"]
    canonical, later = SelectedCanonicalHigher(rows), LaterHigher()
    decisions, exceptions = [], []
    for row in rows:
        try:
            engine = canonical if row["stratum"] == "canonical-base" else later
            verdict = engine.adjudicate(row)
            if not accepted(verdict):
                raise ValueError("missing supported bounded role conclusion")
            decisions.append({**verdict, "stratum": row["stratum"], "main_adjudication_status": "pending",
                              "fresh_mathematical_result": False,
                              "campaign_authority": "advisory source-boundary argument, not new coherence mathematics"})
        except (ValueError, KeyError, TypeError, IndexError, StopIteration, FileNotFoundError) as error:
            exceptions.append({"record_id": row["record_id"], "reason": str(error), "review_complete": False,
                               "collection": "higher_cells", "payload_sha256": row["payload_sha256"]})
    pins = {}
    for engine in (canonical, later):
        if not all(engine.s.verify_unchanged().values()):
            raise ValueError("higher source changed")
        pins.update(engine.s.pins)
    raw = "".join(json.dumps(r, sort_keys=True) + "\n" for r in decisions).encode()
    install(OUTPUT, gzip.compress(raw, mtime=0))
    summary = {"schema": "Theory258-bulk-higher-v1", "allocated": len(rows), "supported": len(decisions),
               "exceptions": exceptions, "by_kernel": dict(Counter(r["kernel_id"] for r in decisions)),
               "source_pins": pins, "script_elapsed_seconds": time.monotonic() - started,
               "mathematical_claims_verified": 0, "fresh_mathematical_results": 0, "automatic_promotions": 0,
               "decision_records": OUTPUT, "decision_records_sha256": file_sha(ROOT / OUTPUT),
               "argument_pins": {p: file_sha(ROOT / p) for p in (
                   "theory258-bulk-higher.md", "theory257-canonical-higher-review.md", "theory257-noncanonical-higher.md")},
               "code_pins": {p: file_sha(ROOT / p) for p in (
                   "apoly/theory258_bulk_higher.py", "apoly/theory257_canonical_higher.py", "apoly/theory257_noncanonical_higher.py")}}
    install(SUMMARY, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith("pins")}, indent=2))


if __name__ == "__main__": run()
