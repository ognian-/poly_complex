#!/usr/bin/env python3
"""Fresh Theory374 blind sentinel; read-only search, local frozen output only."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
CONFIG = "theory373-search-current-v2.json"
PREFIX = ["./campaign-code/theory361/run-python.sh", "apoly/current_atlas_search.py", "--config", CONFIG]


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n")


def reference(path):
    raw = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def run(probe):
    start = time.monotonic()
    process = subprocess.run(probe["argv"], cwd=ROOT, capture_output=True, text=True, timeout=300)
    elapsed = time.monotonic() - start
    directory = OUT / "probes" / probe["probe_id"]
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "stdout.json").write_text(process.stdout)
    (directory / "stderr.txt").write_text(process.stderr)
    result = {"schema": "Theory374BlindActualProbe-v1", **probe, "returncode": process.returncode,
              "elapsed_seconds": elapsed, "stdout": reference(directory / "stdout.json"),
              "stderr": reference(directory / "stderr.txt"), "automatic_promotions": 0}
    try:
        decoded = json.loads(process.stdout)
        result["output_schema"] = decoded.get("schema")
        result["atlas_mutated"] = decoded.get("atlas_mutated")
        result["result_keys"] = list(decoded.get("result", {}))
    except json.JSONDecodeError:
        result["output_is_json"] = False
    write(directory / "receipt-v1.json", result)
    print(json.dumps({"probe_id": probe["probe_id"], "returncode": process.returncode,
                      "elapsed_seconds": round(elapsed, 3)}), flush=True)
    return result


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    if (OUT / "query-plan-v1.json").exists():
        raise RuntimeError("Append-only packet already has a plan; refuse overwrite")
    baseline = json.loads((ROOT / "theory374-baseline.json").read_text())
    registry = json.loads((ROOT / "benchmark-clients/manifest.json").read_text())
    config = json.loads((ROOT / CONFIG).read_text())
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, check=True, capture_output=True, text=True).stdout.strip()
    assert commit == baseline["repository_commit"] == "ef40bbad6f61bcc8d816ac22f93d6c10890672f4"
    pins = ["AGENTS.md", "benchmark-halo-protocol.md", "benchmark-clients/manifest.json", "theory374-baseline.json",
            CONFIG, "theory373-search-manual-v2.md", "theory368-search-manual-v3.md", "apoly/current_atlas_search.py",
            "apoly/theory368_search.py", "apoly/reviewed_frontier_search.py", "campaign-code/theory361/run-python.sh",
            "campaign-code/theory358/run-python.sh", config["current_written_atlas"]["path"],
            config["current_written_grammar"]["path"], config["current_written_coordinates"]["path"]]
    pins += [entry["path"] for entry in registry["clients"]]
    frozen = []
    for source in pins:
        src = ROOT / source
        dst = OUT / "frozen" / source
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        frozen.append({"original": reference(src), "frozen": reference(dst)})
    write(OUT / "frozen-inputs-v1.json", {"schema": "Theory374BlindInputPins-v1", "repository_commit": commit,
          "pins": frozen, "automatic_promotions": 0})
    write(OUT / "inputs/empty-given-v1.json", [])
    hostile_given = [{"id": "orthogonal-source-card", "type": "SourceCard", "value": {
        "input_sort": "MarkedMomentPolyInput367", "output_sort": "MarkedMomentPolyConstruction367",
        "authority": "source-scoped", "semantic_executable": True}}]
    hostile_request = {"interface": "marked-moment-poly-cellular-construction", "inputs": ["orthogonal-source-card"]}
    write(OUT / "inputs/orthogonal-source-card-given-v1.json", hostile_given)
    write(OUT / "inputs/orthogonal-source-card-request-v1.json", hostile_request)
    probes = []
    exact_targets = []
    for entry in registry["clients"]:
        client = json.loads((ROOT / entry["path"]).read_text())
        targets = [{"id": "client-target-interface", "expected_type": client["target_interface"]}] + client["hard_obligations"]
        exact_targets.append({"client_id": client["client_id"], "spec_version": client["spec_version"],
                              "specification": reference(ROOT / entry["path"]), "targets": targets,
                              "guards": client["type_guards"], "forbidden_relaxations": client["forbidden_relaxations"],
                              "normalized_residuals": client["normalized_residuals"]})
        for target in targets:
            base = client["client_id"] + "--" + target["expected_type"]
            common = {"client_id": client["client_id"], "obligation_id": target["id"], "expected_type": target["expected_type"]}
            probes.append({**common, "probe_id": base + "--written", "kind": "exact-target-written-retrieval",
                           "argv": PREFIX + ["query", target["expected_type"], "--reviewed-only", "--limit", "1"]})
            probes.append({**common, "probe_id": base + "--native-output", "kind": "exact-native-output-sort-selector",
                           "argv": PREFIX + ["interfaces", "--output-sort", target["expected_type"], "--given",
                                   str((OUT / "inputs/empty-given-v1.json").relative_to(ROOT)), "--limit", "64"]})
    probes.append({"probe_id": "orthogonal-source-card-nominal-hostile", "kind": "nominal-input-guard-hostile",
                   "argv": PREFIX + ["native", "--request", str((OUT / "inputs/orthogonal-source-card-request-v1.json").relative_to(ROOT)),
                           "--given", str((OUT / "inputs/orthogonal-source-card-given-v1.json").relative_to(ROOT)), "--max-steps", "1"]})
    write(OUT / "query-plan-v1.json", {"schema": "Theory374BlindQueryPlan-v1", "created_utc": datetime.now(timezone.utc).isoformat(),
          "repository_commit": commit, "configuration": reference(ROOT / CONFIG), "clients": exact_targets, "probes": probes,
          "bounds": {"written_limit": 1, "native_selector_limit": 64, "operands": [], "catalogue": False,
                     "hostile_max_steps": 1, "native_checker_calls": 0, "native_execution": False, "parallel_workers": 2},
          "blindness": {"campaign_conclusions_read": False, "campaign_frontier_read": False, "corpus_reads": False,
                        "literature_federation_queried": False, "past_mathematical_replay": False}, "automatic_promotions": 0})
    with ThreadPoolExecutor(max_workers=2) as executor:
        results = list(executor.map(run, probes))
    write(OUT / "actual-probes-v1.json", {"schema": "Theory374BlindActualProbes-v1", "probes": results,
          "all_returncodes_zero": all(result["returncode"] == 0 for result in results), "automatic_promotions": 0})


if __name__ == "__main__":
    main()
