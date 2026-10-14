"""Capture bounded blind public-search calls without changing any atlas."""
from __future__ import annotations
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent


def pin(path: Path) -> dict:
    data = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


def main() -> None:
    key, question = sys.argv[1:3]
    argv = ["./campaign-code/theory361/run-python.sh",
            "apoly/current_atlas_search_389.py", "--config",
            "theory411-search-current-v1.json", "query", question,
            "--reviewed-only", "--limit", "4"]
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    result = subprocess.run(argv, cwd=ROOT, capture_output=True, timeout=120)
    stdout = OUT / f"{key}-stdout-v1.json"
    stderr = OUT / f"{key}-stderr-v1.txt"
    stdout.write_bytes(result.stdout)
    stderr.write_bytes(result.stderr)
    record = {"schema": "Theory412BlindActualCommand-v1", "key": key,
              "argv": argv, "cwd": str(ROOT), "started_utc": started,
              "finished_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "exit_code": result.returncode, "stdout": pin(stdout),
              "stderr": pin(stderr), "checker_calls": 0,
              "native_execution": False, "automatic_promotions": 0}
    (OUT / f"{key}-command-v1.json").write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps(record))


if __name__ == "__main__":
    main()
