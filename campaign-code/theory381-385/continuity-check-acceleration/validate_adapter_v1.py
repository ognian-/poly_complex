"""Write a fixture-only review receipt; do not touch the actual ledger."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time

import run_cached_verifier_v1 as adapter
from test_cached_verifier_v1 import fixture


HERE = Path(__file__).resolve().parent


def pinned(path):
    raw = path.read_bytes()
    return {"path": str(path.relative_to(adapter.REPOSITORY)), "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest()}


def main():
    completed = subprocess.run([sys.executable, str(HERE / "test_cached_verifier_v1.py")],
                               capture_output=True, text=True, check=True)
    timings = {}
    outputs = {}
    with tempfile.TemporaryDirectory(prefix="continuity-cache-timing-") as directory:
        root = Path(directory) / "repository"
        fixture(root, evidence_bytes=b"x" * (4 * 1024 * 1024))
        for cached in (False, True):
            before = time.perf_counter()
            output, counters = adapter.execute(["closure", "--scope", "scope.json"],
                                               root=root, cached=cached)
            elapsed = time.perf_counter() - before
            name = "cached" if cached else "original"
            timings[name] = {"wall_seconds": elapsed, "administrative_counters": counters}
            outputs[name] = output
        if outputs["original"] != outputs["cached"]:
            raise ValueError("fixture outputs differ")
    receipt = {
        "schema": "RunLocalCommitmentVerifierCacheFixtureReview-v1",
        "status": "PASS", "automatic_promotions": 0,
        "created_at": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
        "original_verifier": pinned(adapter.SOURCE),
        "implementation": [pinned(HERE / name) for name in
                           ("run_cached_verifier_v1.py", "test_cached_verifier_v1.py",
                            "validate_adapter_v1.py", "README.md")],
        "temporary_fixture_tests": {"returncode": completed.returncode,
                                    "stdout": completed.stdout, "stderr": completed.stderr},
        "synthetic_repeated_evidence": {
            "evidence_bytes": 4 * 1024 * 1024, "copies_per_evidence_list": 12,
            "ledger_events": 2, "command": "closure --scope scope.json",
            "original_and_cached_stdout_identical": True,
            "stdout_sha256": hashlib.sha256(outputs["original"].encode()).hexdigest(),
            "timing": timings,
            "timing_authority": "one local synthetic run; not a real-campaign speed forecast",
        },
        "actual_campaign_ledger_runs": 0,
        "mathematical_research_effort_credit": 0,
        "authority": "engineering candidate pending root review; no authoritative campaign output",
    }
    target = HERE / "fixture-review-receipt-v1.json"
    if target.exists():
        raise ValueError("immutable fixture receipt already exists")
    target.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
    print(json.dumps({"status": "PASS", "receipt": str(target.relative_to(adapter.REPOSITORY)),
                      "timings": {key: row["wall_seconds"] for key, row in timings.items()}}, sort_keys=True))


if __name__ == "__main__":
    main()
