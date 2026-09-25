"""Validate full advisory source-role closure and stage a nonauthorizing manifest."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import gzip
import json
import os
import subprocess
import sys
import time
from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_merge import review_complete
from theory257_role_kernels import SnapshotSources, require, sha
from theory258_merge import read_rows
from theory260_bulk_selection import selected, MANIFEST, RECORDS
from theory260_bulk_finalize import packets

COORDINATES = "adjudication/theory260/bulk-coordinate-review-v1.jsonl.gz"
COORDSUMMARY = "adjudication/theory260/bulk-coordinate-summary-v1.json"
INPUTS = (
    ("bulk-role-review-v1.jsonl.gz", "theory260-bulk-review.md"),
    ("bulk-tail-review-v1.jsonl.gz", "theory260-bulk-tail.md"),
    ("bulk-residual-review-v1.jsonl.gz", "theory260-bulk-residuals.md"),
    ("bulk-coordinate-review-v1.jsonl.gz", "theory260-bulk-coordinates.md"),
    ("bulk-address-corrections-v1.json", "theory260-bulk-tail.md"),
)


def run(write=False, tests=False):
    started = datetime.now(timezone.utc).isoformat(); start = time.monotonic()
    source, reviewed, origin = packets()
    summary = json.loads((ROOT / COORDSUMMARY).read_text())
    require(file_sha(ROOT / COORDINATES) == summary["decision_records_sha256"], "coordinate packet changed")
    for row in read_rows(COORDINATES):
        rid = row["record_id"]
        require(rid not in reviewed and source[rid]["collection"] == "coordinates", "coordinate overlap or outside selection")
        reviewed[rid] = row; origin[rid] = COORDINATES
    require(set(reviewed) == set(source) and len(reviewed) == 27987, "full allocation incomplete")
    for rid, row in reviewed.items():
        require(row["payload_sha256"] == source[rid]["payload_sha256"] and row["selected_payload"] == source[rid]["payload"], "selected payload changed")
        require(review_complete(row, origin[rid]) and row["main_adjudication_status"] == "pending", "advisory role not complete")
        require(row["automatic_promotions"] == 0 and row["mathematical_claim_verified"] is False and row["fresh_mathematical_result"] is False, "authority broadened")
    reader = SnapshotSources(); coordinate_pins = {}
    for field in ("source_pins", "code_pins", "argument_pins"):
        for path, pin in summary[field].items():
            require(sha(reader._read(path)) == pin, "coordinate support changed: " + path)
            coordinate_pins[path] = pin
    test_receipt = {"ran": False}
    if tests:
        env = {**os.environ, "PYTHONPATH": str(ROOT / "apoly")}
        command = [sys.executable, "-m", "unittest", "test_theory260_bulk"]
        result = subprocess.run(command, cwd=ROOT, env=env, text=True, capture_output=True)
        require(result.returncode == 0, "fresh bulk conservation/hostile tests failed: " + result.stderr)
        test_receipt = {"ran": True, "command": command, "returncode": result.returncode,
            "stdout": result.stdout, "stderr": result.stderr,
            "test_code_sha256": file_sha(ROOT / "apoly/test_theory260_bulk.py")}
    prefix = "adjudication/theory260/"
    specs = [{"path": prefix + name, "sha256": file_sha(ROOT / (prefix + name)),
        "main_review_argument": doc, "argument_sha256": file_sha(ROOT / doc)} for name, doc in INPUTS]
    strict = prefix + "bulk-native-strict-audit-v1.json"
    proposal = {"schema": "Theory260AdvisoryInputManifestProposal-v1",
        "main_source_review_complete": False,
        "main_review": {"path": "theory260-main-bulk-review.md", "sha256": None},
        "strict_native_memory_audit": {"path": strict, "sha256": file_sha(ROOT / strict)},
        "inputs": specs, "automatic_promotions": 0,
        "required_next_action": "Root reads source arguments, mathematical meanings, exceptions and authority boundaries; only root may write theory260-reviewed-inputs.json with explicit main admission and a real review SHA256.",
        "not_authorization": "This proposal cannot be consumed as main approval and does not publish an operational registry."}
    receipt = {"schema": "Theory260FullAdvisorySourceRoleClosure-v1",
        "selected": 27987, "source_roles_complete": len(reviewed), "unresolved": 0,
        "source_identity_rejections": sum(r.get("record_role_verified") is False for r in reviewed.values()),
        "by_collection": dict(Counter(r["collection"] for r in reviewed.values())),
        "coordinate_source_code_argument_pins_checked": len(coordinate_pins),
        "coordinate_pin_union_sha256": digest(coordinate_pins),
        "source_payloads_preserved": True, "authority_bounds_preserved": True,
        "historical_denominator": 279845, "prior_excluded": 83961,
        "proposed_combined_source_roles": 111948, "proposed_historical_remaining": 167897,
        "operational_registry_written": False, "main_adjudication_status": "pending",
        "automatic_promotions": 0, "new_mathematical_claims_verified": 0,
        "source_inputs": specs, "test_receipt": test_receipt,
        "selection_manifest_sha256": file_sha(ROOT / MANIFEST),
        "selected_records_sha256": file_sha(ROOT / RECORDS),
        "code_sha256": file_sha(ROOT / "apoly/theory260_bulk_handoff.py"),
        "started_utc": started, "finished_utc": datetime.now(timezone.utc).isoformat(),
        "script_elapsed_seconds": time.monotonic() - start,
        "timing_scope": "packet conservation, coordinate pin validation and optional tests, not independent theorem-proof review"}
    if write:
        install(prefix + "bulk-proposed-reviewed-inputs-v1.json", json_data(proposal))
        install(prefix + "bulk-complete-advisory-closure-v1.json", json_data(receipt))
    print(json.dumps({k: v for k, v in receipt.items() if k not in ("source_inputs", "test_receipt")}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--tests", action="store_true")
    args = parser.parse_args(); run(args.write, args.tests)
