"""Generated-evidence writer around the unchanged frozen retrieval experiment.

The decode option salvages the already-started compressed repeat without a
third global-index execution. It changes neither ranking nor frozen code.
"""
import base64
import gzip
import json
from pathlib import Path
import sys

from theory257_adjudication import ROOT, file_sha, install, json_data
from theory272_retrieval_experiment import FREEZE, run, verify_frozen


def main():
    args = sys.argv[1:]
    frozen = json.loads((ROOT / FREEZE).read_text())
    verify_frozen(frozen)
    transport = None
    if len(args) == 2 and args[0] == "--decode-base64":
        transport = Path(args[1]).resolve()
        raw = gzip.decompress(base64.b64decode(transport.read_bytes(), validate=False))
        result = json.loads(raw)
    elif not args:
        result = run()
    else:
        raise SystemExit("usage: theory272_retrieval_capture.py [--decode-base64 ABSOLUTE_PATH]")
    if result["schema"] != "Theory272RetrievalRun-v1" or result["freeze_sha256"] != file_sha(ROOT / FREEZE):
        raise ValueError("captured run has wrong schema or frozen source")
    verify_frozen(frozen)
    output = install("theory272-retrieval-run.json", json_data(result))
    ledger = {
        "schema": "Theory272RetrievalCaptureLedger-v1", "automatic_promotions": 0,
        "unchanged_frozen_run": True, "ranker_retuned": False,
        "capture_wrapper": {"path": str(Path(__file__).resolve().relative_to(ROOT)), "sha256": file_sha(Path(__file__))},
        "output": {"path": str(output.relative_to(ROOT)), "sha256": file_sha(output)},
        "first_run": {"completed": True, "raw_stdout_truncated": True,
                      "elapsed_seconds": 95.64074510708451, "global_initialization_seconds": 91.66758457408287,
                      "maxrss_kib": 8647584, "displayed_cards_observed_in_surviving_header": {"baseline": 29, "candidate": 32},
                      "full_first_run_raw_portfolio_not_recoverable": True},
        "retained_run": {"elapsed_seconds": result["elapsed_seconds"], "global_initialization_seconds": result["global_initialization_seconds"],
                         "maxrss_kib": result["maxrss_kib"], "displayed_cards": result["displayed_cards"]},
        "serial_global_index_constructions_total": 2,
        "simultaneous_global_index_instances": 1,
        "total_measured_run_seconds": 95.64074510708451 + result["elapsed_seconds"],
        "native_bindings_all_runs": 0, "native_checker_calls_all_runs": 0,
        "transport": {"path": str(transport.relative_to(ROOT)), "sha256": file_sha(transport)} if transport else None,
        "efficiency_claim": "none; first failed capture and second execution are both charged",
    }
    install("theory272-retrieval-capture-ledger.json", json_data(ledger))
    print(json.dumps({"path": str(output), "sha256": file_sha(output), "displayed_cards": result["displayed_cards"],
                      "retained_run_seconds": result["elapsed_seconds"], "total_run_seconds": ledger["total_measured_run_seconds"]}))


if __name__ == "__main__":
    main()
