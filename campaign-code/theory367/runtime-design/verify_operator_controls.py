#!/usr/bin/env python3
"""Prepared successor operator controls; no new constructor or authority change.

Run before any live metadata-verified campaign instance is opened. This script
prepares all leaf outputs before launching the first operator subprocess.
"""
from copy import deepcopy
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
REQUEST = "campaign-code/theory365/runtime-prep/examples/t365-sampling-request.json"
INPUTS = "campaign-code/theory365/runtime-prep/examples/t365-sampling-inputs.json"
LIVE_GOAL = "campaign-code/theory365/root/cli/operator-goals-v2/t365-sampling-live-goal.json"
DIRECT_GOAL = "campaign-code/theory365/runtime-prep/examples/t365-sampling-goal.json"


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": path, "bytes": len(data), "sha256": sha256(data).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entrypoint", required=True)
    parser.add_argument("--backend", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output-child", required=True)
    args = parser.parse_args()
    assert args.backend != "theory366_live_search_current", "old runtime replay deferred by root"
    OUT = HERE / args.output_child
    assert OUT.parent == HERE and args.output_child and not OUT.exists()
    OUT.mkdir(parents=True, exist_ok=False)
    base = ["./campaign-code/theory361/run-python.sh", args.entrypoint, "--config", args.config,
            "native", "--request", REQUEST, "--given", INPUTS]
    review = ["--execute", "--reviewer", "Theory367 engineering current-CLI audit",
              "--evidence", "independent inherited365 literal rational input and complete authored expected arithmetic"]
    cases = [
        ("planning", base),
        ("positive", base + review + ["--goal", LIVE_GOAL, "--checker-budget", "1"]),
        ("direct-goal-shape-mismatch", base + review + ["--goal", DIRECT_GOAL, "--checker-budget", "1"]),
        ("missing-goal", base + review + ["--checker-budget", "1"]),
        ("zero-checker-budget", base + review + ["--goal", LIVE_GOAL, "--checker-budget", "0"]),
    ]
    for name, _ in cases:
        (OUT / (name + ".stdout.json")).touch()
        (OUT / (name + ".stderr.txt")).touch()
    (OUT / "receipt.json").touch()
    frozen = {"schema": "Theory367PreparedSuccessorOperatorControlsFreeze-v1",
              "authority": "engineering compatibility and independent-goal guards only",
              "constructor_selection": "unchanged inherited365 sampling port used as infrastructure control",
              "native_ports_added": 0, "automatic_promotions": 0,
              "pins": [pin(p) for p in (args.config, args.entrypoint,
                   "apoly/" + args.backend + ".py", "apoly/theory261_live_search.py",
                   "apoly/theory261_search.py", REQUEST, INPUTS, LIVE_GOAL, DIRECT_GOAL)],
              "cases": [{"id": name, "argv": argv} for name, argv in cases]}
    (OUT / "freeze.json").write_text(json.dumps(frozen, indent=2, sort_keys=True) + "\n")
    expected = json.loads((ROOT / INPUTS).read_text())[0]["value"]["expected_goal"]
    receipts = []
    for name, argv in cases:
        for item in frozen["pins"]:
            assert pin(item["path"]) == item, "frozen infrastructure/input changed"
        start = time.monotonic()
        completed = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=300)
        stdout = OUT / (name + ".stdout.json")
        stderr = OUT / (name + ".stderr.txt")
        stdout.write_text(completed.stdout)
        stderr.write_text(completed.stderr)
        item = {"id": name, "returncode": completed.returncode,
                "wall_seconds": round(time.monotonic() - start, 6),
                "stdout": pin(str(stdout.relative_to(ROOT))),
                "stderr": pin(str(stderr.relative_to(ROOT)))}
        if name in {"direct-goal-shape-mismatch", "missing-goal"}:
            assert completed.returncode == 2, completed.stderr
            error = json.loads(completed.stderr.strip().splitlines()[-1])
            desired = ("question and independently requested goal differ" if name == "direct-goal-shape-mismatch"
                       else "--execute requires independently supplied --goal JSON")
            assert error["status"] == "rejected" and error["reason"] == desired, error
            item.update(verdict="expected exact rejection", reason=error["reason"],
                        native_checker_calls=0,
                        zero_checker_evidence="CLI validation or live.run independent-goal comparison precedes native.execute")
        else:
            assert completed.returncode == 0, completed.stderr
            result = json.loads(completed.stdout)
            assert result["backend"] == args.backend
            assert result["automatic_promotions"] == 0 and result["atlas_mutated"] is False
            payload = result["result"]
            if name == "planning":
                assert payload["mode"] == "planning-only"
                assert payload["envelope"]["translation"]["status"] == "bound"
                assert "result" not in payload
                item.update(verdict="planning-only; no native execution", native_checker_calls=0)
            else:
                execution = payload["result"]
                if name == "positive":
                    assert execution["status"] == "constructed" and execution["checker_calls"] == 1
                    assert execution["result"]["analysis"]["result"]["arithmetic"] == expected
                    assert execution["result"]["analysis"]["result"]["analytic_proofs_executed"] is False
                    item.update(verdict="constructed; complete independent arithmetic equality", native_checker_calls=1)
                else:
                    assert execution["status"] == "budget-stop" and execution["checker_calls"] == 0
                    assert execution["certificate"] is None and execution["result"] is None
                    item.update(verdict="honest zero-budget stop", native_checker_calls=0)
        receipts.append(item)
        print(json.dumps(item, sort_keys=True), flush=True)
    for item in frozen["pins"]:
        assert pin(item["path"]) == item, "frozen infrastructure/input changed"
    receipt = {"schema": "Theory367SuccessorOperatorControls-v1", "freeze": pin(str((OUT / "freeze.json").relative_to(ROOT))),
               "cases": receipts, "all_expected_controls_passed": True,
               "authority": "exact supplied finite arithmetic and CLI guard compatibility only",
               "analytic_or_geometric_theorems_verified": False, "automatic_promotions": 0,
               "atlas_grammar_defaults_mutated": False}
    (OUT / "receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
