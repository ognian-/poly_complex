"""Two exact new residual source bindings; no historical mathematical replay."""
import argparse
from datetime import datetime, timezone
import gzip
import json
import time

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory257_role_kernels import require
from theory261_bulk_selection import selected, MANIFEST, BASELINE
from theory261_bulk_review import complete, snapshot, ERRORS, code_pins
from theory261_bulk_residuals import ResidualReview, EXCEPTIONS

OUT = "adjudication/theory261/bulk-residual-tail-v1.jsonl.gz"
SUMMARY = "adjudication/theory261/bulk-residual-tail-summary-v1.json"
IDS = {"t155-residual-nearby", "T157-SCOPE-03"}


class ResidualTail(ResidualReview):
    def native_bindings(self, row):
        if row["record_id"] != "T157-SCOPE-03":
            return super().native_bindings(row)
        source, publisher = "theory157-interactions-panel.json", "apoly/theory157_atlas.py"
        stop = self.s.data(source)["scope_stops"][2]
        require(stop == "stable coefficient extraction is not a tree bijection", "scope-stop operand differs")
        projection = self.tail.exact_dict(publisher, row["payload"], self.tail.env(publisher, i=2, stop=stop))
        return [{**self.s.ref(source, json_pointer="/scope_stops/2"), "native_literal": stop,
                 "authority": "literal nonpromotion boundary; count adapter is not a supplied tree bijection"},
                {**projection, "native_literal": row["payload"], "authority": "complete indexed scope-stop projection"}]

    def adjudicate(self, row):
        require(row["record_id"] in IDS and row["record_id"] in self.ids, "outside two exact residual exceptions")
        if row["record_id"] != "t155-residual-nearby":
            return super().adjudicate(row)
        p, occurrence = self.s.selected_occurrence(row)
        require(p["status"] == "open" and p["residual"] == "derived multi-parameter comparison absent"
                and p["incidence"] == ["t155-threepoint"], "nearby overlay scope differs")
        source, publisher = "apoly/theory155_search.py", "apoly/theory155_atlas.py"
        projection = self.tail.exact_dict(source, {**p, "collection": "residual_signatures"})
        require('collection = copy.pop("collection")' in self.s.text(publisher)
                and 'collections[collection].append(copy)' in self.s.text(publisher), "overlay publication differs")
        node, node_ref = self.s.by_id("atlas-deltas/theory155/atlas/nodes.jsonl", "nodes")["t155-threepoint"]
        require(node["fiber"]["receiver"] == "finite-pushforward-H0", "nearby endpoint receiver differs")
        verdict = {"schema": "Theory261ResidualLegacyOverlay-v1", "baseline_commit": BASELINE,
                   "record_id": row["record_id"], "kernel_id": "named-open-construction-obligation",
                   "source_ref": occurrence, "support_sources": [projection, self.s.ref(publisher, line=237), node_ref],
                   "record_role_verified": True, "mathematical_claim_verified": False, "automatic_promotions": 0,
                   "retained_claim": {"native_overlay": p, "addressed_endpoint": node,
                                      "scope": "exact open strict multi-nearby comparison request, not an H0-to-derived realization",
                                      "missing_standard_fields": ["carrier", "observer", "kernel", "zero_means", "rank"],
                                      "invented_standard_fields": False},
                   "retained_debt": ["Supply the actual derived multi-parameter nearby comparison and compatibility data.",
                                     "An H0 finite-pushforward endpoint does not supply the derived nearby receiver.",
                                     "Branch, coefficient, orientation, locality and triple-collision guards remain native.",
                                     "Absent zero criterion and rank remain absent; default authority tags are not witnesses."],
                   "literal_record_semantics": {"residual_field": p["residual"], "historical_zero_means_field": None,
                                                "actual_carrier_map_and_witness_supplied": False,
                                                "legacy_schema_no_zero_field": True}}
        return complete(row, verdict, "ResidualTail")


def run(write=False):
    clock, start = datetime.now(timezone.utc).isoformat(), time.monotonic()
    exceptions = json.loads((ROOT / EXCEPTIONS).read_text())["records"]
    require({r["record_id"] for r in exceptions} == IDS, "initial residual exception allocation differs")
    rows = [r for r in selected() if r["record_id"] in IDS]
    engine, output = ResidualTail(rows), []
    for row in rows:
        output.append(engine.adjudicate(row))
    pins = {}
    snapshot(pins, engine.s)
    summary = {"schema": "Theory261-residual-tail-v1", "allocated": len(rows), "completed": len(output),
               "exceptions": [], "input_exception_sha256": file_sha(ROOT / EXCEPTIONS),
               "selection_manifest_sha256": file_sha(ROOT / MANIFEST), "source_pins": pins, "code_pins": code_pins(),
               "argument_pins": {"theory261-bulk-residual-tail.md": file_sha(ROOT / "theory261-bulk-residual-tail.md")},
               "started_utc": clock, "finished_utc": datetime.now(timezone.utc).isoformat(),
               "script_elapsed_seconds": time.monotonic() - start, "mathematical_claims_verified": 0,
               "fresh_mathematical_results": 0, "automatic_promotions": 0, "main_adjudication_status": "pending"}
    summary["code_pins"]["apoly/theory261_bulk_residual_tail.py"] = file_sha(ROOT / "apoly/theory261_bulk_residual_tail.py")
    if write:
        install(OUT, gzip.compress("".join(json.dumps(r, sort_keys=True) + "\n" for r in output).encode(), mtime=0))
        summary.update(decision_records=OUT, decision_records_sha256=file_sha(ROOT / OUT))
        install(SUMMARY, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith("pins")}, indent=2))
    return output, summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
