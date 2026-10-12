"""Run only the queries in the sealed strict-blind question packet."""
from pathlib import Path
import datetime
import hashlib
import json
import os
import signal
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
BASE = Path(__file__).resolve().parent


def main():
    freeze_path = BASE / "questions-v1.json"
    seal = json.loads((BASE / "question-seal-v1.json").read_text())
    assert hashlib.sha256(freeze_path.read_bytes()).hexdigest() == seal["sha256"]
    freeze = json.loads(freeze_path.read_text())
    cli = ["./campaign-code/theory361/run-python.sh", "apoly/current_atlas_search_389.py"]
    captures = BASE / "captures"
    captures.mkdir(exist_ok=True)
    records = []
    for q in freeze["questions"]:
        commands = [("reviewed-" + str(i), cli + ["query", term, "--reviewed-only", "--limit", "3"])
                    for i, term in enumerate(q["reviewed_terms"], 1)]
        commands.append(("exact-declaration", cli + ["grammar", "--output-sort", q["target_sort"], "--limit", "4"]))
        for kind, command in commands:
            start = time.monotonic()
            process = subprocess.Popen(command, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                       start_new_session=True)
            stopped = False
            try:
                out, err = process.communicate(timeout=30)
            except subprocess.TimeoutExpired:
                stopped = True
                os.killpg(process.pid, signal.SIGKILL)
                out, err = process.communicate()
            prefix = q["client_id"] + "-" + kind
            pins = []
            for suffix, data in [("stdout.txt", out), ("stderr.txt", err)]:
                path = captures / (prefix + "." + suffix)
                with path.open("xb") as stream:
                    stream.write(data)
                pins.append({"path": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
            row = {"client_id": q["client_id"], "kind": kind, "argv": command, "elapsed_seconds": round(time.monotonic() - start, 3),
                   "returncode": process.returncode, "resource_stop": stopped, "timeout_seconds": 30, "captures": pins}
            records.append(row)
            print(json.dumps({k: row[k] for k in ("client_id", "kind", "returncode", "resource_stop", "elapsed_seconds")}), flush=True)
    receipt = {"schema": "Theory392StrictBlindSearchExecution-v1", "created_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "question_seal": seal, "actual_calls": records, "automatic_promotions": 0, "native_executions": 0,
               "syntax_correction": "Task hint query TARGETSORT --exact is absent from actual CLI; grammar --output-sort TARGETSORT is the documented exact declaration selector in CLI help and implementation.",
               "scope": "Reviewed written retrieval and exact declarations, no native construction or benchmark discharge."}
    with (BASE / "search-execution-v1.json").open("x") as stream:
        json.dump(receipt, stream, indent=2, sort_keys=True)
        stream.write("\n")


if __name__ == "__main__":
    main()
