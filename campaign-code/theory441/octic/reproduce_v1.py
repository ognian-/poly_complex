"""Reconstruct only new paper dependencies, without overwriting frozen evidence."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile

P = Path(__file__).resolve().parent
ROOT = P.parents[2]
runner = ROOT / "campaign-code/theory361/run-python.sh"
outputs = [
    ("partition_arithmetic_v1.py", "partition-arithmetic-output-v1.json"),
    ("partition_witness_v1.py", "partition-witness-output-v1.json"),
    ("make_runtime_data_v1.py", "runtime-data-v1.json"),
]
def semantic(d):
    if isinstance(d, dict):
        return {k: semantic(v) for k, v in d.items()
                if k not in {"elapsed_seconds", "producer_sha256"}}
    if isinstance(d, list):
        return [semantic(v) for v in d]
    return d

rows = []
with tempfile.TemporaryDirectory(prefix="theory441-octic-reproduction-") as tmp:
    tmp = Path(tmp)
    for producer, output in outputs:
        shutil.copy2(P / producer, tmp / producer)
        p = subprocess.run(["bash", str(runner), str(tmp / producer)],
                           text=True, capture_output=True, check=True)
        actual = json.loads((tmp / output).read_text())
        expected = json.loads((P / output).read_text())
        if semantic(actual) != semantic(expected):
            raise AssertionError("Changed mathematical payload: " + output)
        rows.append({"producer": producer, "payload_equal": True})
for item in json.loads((P / "service-validation-v1.json").read_text())["cases"]:
    name = item["case"]
    p = subprocess.run([sys.executable, str(P / "partition_cycle_checker_v1.py"),
                        "--input", str(P / "requests" / (name + ".json"))],
                       text=True, capture_output=True)
    if p.returncode != item["exit_code"]:
        raise AssertionError("Changed request exit: " + name + ": " + p.stderr)
    result = json.loads(p.stdout if p.returncode == 0 else p.stderr)
    if result["status"] != item["status"]:
        raise AssertionError("Changed request status: " + name)
    if p.returncode == 0:
        if result["least_positive_multiplier_in_displayed_image"] != item["multiplier"]:
            raise AssertionError("Changed exact target multiplier: " + name)
        if result["image_index"] != item["image_index"]:
            raise AssertionError("Changed image index: " + name)
    rows.append({"request": name, "expected_exit": p.returncode, "checked": True})
print(json.dumps({"schema": "Theory441OcticReproduction-v1", "status": "PASS",
                  "automatic_promotions": 0, "frozen_artifacts_overwritten": False,
                  "checks": rows}, indent=2))
