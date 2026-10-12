"""Exact output-sort discovery in the pre-existing frozen policy view."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
VIEW = "../.poly-complex-theory386-search-view"

def run(obligation):
    oid = obligation["id"]
    argv = [sys.executable, "apoly/policy_bound_search.py", "run", "--directory", VIEW,
            "--", "interfaces", "--output-sort", obligation["expected_type"],
            "--given", str(OUT / "empty-inputs.json"), "--limit", "16"]
    start = time.monotonic()
    p = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=240,
                       env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    (OUT / f"native-{oid}.json").write_text(p.stdout)
    (OUT / f"native-{oid}.stderr.txt").write_text(p.stderr)
    return {"obligation_id": oid, "expected_type": obligation["expected_type"],
            "argv": argv, "returncode": p.returncode, "seconds": time.monotonic()-start,
            "output_path": str((OUT/f"native-{oid}.json").relative_to(ROOT)),
            "output_sha256": sha256(p.stdout.encode()).hexdigest(),
            "stderr": p.stderr}

obligations = []
for client in ["discrete-lie", "condensed-perfectoid"]:
    obligations.extend(json.loads((ROOT/f"benchmark-clients/{client}-v31.json").read_text())["hard_obligations"])
with ThreadPoolExecutor(max_workers=2) as pool:
    results = list(pool.map(run, obligations))
packet = {"schema": "BlindExactInterfaceSentinel-v1", "automatic_promotions": 0,
          "native_checker_calls": 0, "empty_supplied_inputs": True, "catalogue": False,
          "bounds": {"queries": 8, "limit_per_query": 16, "timeout_seconds": 240},
          "traces": results}
(OUT/"native-interface-trace-v1.json").write_text(json.dumps(packet, indent=2, sort_keys=True)+"\n")
print(json.dumps({"returncodes": [r["returncode"] for r in results]}, indent=2))
