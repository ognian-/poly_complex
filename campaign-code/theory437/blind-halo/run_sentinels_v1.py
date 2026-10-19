"""Bounded blind retrieval and exact declaration sentinels; no atlas mutation."""
from pathlib import Path
import concurrent.futures
import hashlib
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
FREEZE = json.loads((OUT / "question-freeze-v1.json").read_text())


def query(item):
    name, question = item
    directory = OUT / "calls" / name
    directory.mkdir(parents=True, exist_ok=True)
    command = [sys.executable, "apoly/current_atlas_search_qualified_435.py",
               "--config", FREEZE["configuration"], "query", question,
               "--reviewed-only", "--limit", str(FREEZE["query_limit"])]
    start = time.monotonic()
    try:
        result = subprocess.run(command, cwd=ROOT, capture_output=True,
                                timeout=FREEZE["query_timeout_seconds"])
        stdout, stderr, code = result.stdout, result.stderr, result.returncode
    except subprocess.TimeoutExpired as error:
        stdout, stderr, code = error.stdout or b"", error.stderr or b"", None
    (directory / "stdout.json").write_bytes(stdout)
    (directory / "stderr.txt").write_bytes(stderr)
    receipt = {"command": command, "returncode": code,
               "timeout_seconds": FREEZE["query_timeout_seconds"],
               "elapsed_seconds": round(time.monotonic() - start, 3),
               "stdout_sha256": hashlib.sha256(stdout).hexdigest(),
               "stderr_sha256": hashlib.sha256(stderr).hexdigest(),
               "native_execution": False, "automatic_promotions": 0}
    (directory / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    return {"client": name, **receipt}


def declarations():
    sys.path.insert(0, str(ROOT / "apoly"))
    from theory253_global_index import grammar_chain
    config = json.loads((ROOT / FREEZE["configuration"]).read_text())
    rows, handles = grammar_chain(ROOT, config["data"]["grammar"])
    clients = json.loads((ROOT / "benchmark-clients/manifest.json").read_text())["clients"]
    from dataclasses import asdict
    checks = []
    for client in clients:
        spec = json.loads((ROOT / client["path"]).read_text())
        for obligation in spec["hard_obligations"]:
            matches = [r for r in rows if r.get("output_sort") == obligation["expected_type"]]
            checks.append({"client_id": spec["client_id"], "obligation_id": obligation["id"],
                           "expected_type": obligation["expected_type"],
                           "matches": [{"declaration": r, "source": asdict(handles[r["id"]])}
                                       for r in matches],
                           "matched_before_cap": len(matches)})
    output = {"schema": "Theory437BlindExactDeclarationSentinel-v1",
              "grammar": config["data"]["grammar"], "declarations": len(rows),
              "checks": checks, "automatic_promotions": 0,
              "authority": "Exact output-sort declaration search; not a native execution or no-path theorem.",
              "unsearched": ["input-bound native route planning", "separately callable service outputs",
                             "semantic aliases without a declared exact output sort"]}
    (OUT / "exact-declarations-v1.json").write_text(json.dumps(output, indent=2) + "\n")
    return {"declarations": len(rows), "checks": len(checks),
            "matches": sum(x["matched_before_cap"] for x in checks)}


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "declarations":
        print(json.dumps(declarations()))
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=FREEZE["query_parallelism"]) as pool:
            for receipt in pool.map(query, FREEZE["queries"]):
                print(json.dumps({k: receipt[k] for k in ["client", "returncode", "elapsed_seconds"]}), flush=True)
