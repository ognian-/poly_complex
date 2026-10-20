#!/usr/bin/env python3
"""Validate the schema-bearing public service receiver independently of v1 data."""
from pathlib import Path
import json
import subprocess
import sys

here = Path(__file__).resolve().parent
for folder in ("requests-v2", "outputs-v2"):
    (here / folder).mkdir(exist_ok=True)
base = {"schema": "Theory441PolarizationRequest-v1", "a": "2",
        "cyclic_order": 3, "kernel_second": 1, "mode": "polarization"}
cases = {
    "positive": base, "changed": {**base, "a": "5/2"},
    "theta": {**base, "mode": "theta"}, "sign": {**base, "kernel_second": 2},
    "cm-polarization-only": {**base, "a": "1/3"},
    "singular": {**base, "a": "1"}, "wrong-kernel": {**base, "kernel_second": 0},
    "bool-kernel": {**base, "kernel_second": True},
    "bool-order": {**base, "cyclic_order": True},
    "wrong-order": {**base, "cyclic_order": 2},
    "unknown-field": {**base, "claim": "geometric theorem"},
    "bool-parameter": {**base, "a": True}, "float-order": {**base, "cyclic_order": 3.0},
    "wrong-mode": {**base, "mode": "promote"},
    "wrong-schema": {**base, "schema": "Theory440PolarizationRequest-v1"},
    "missing-schema": {k: v for k, v in base.items() if k != "schema"}
}
raw_cases = {k: json.dumps(v, indent=2) + "\n" for k, v in cases.items()}
raw_cases["duplicate"] = json.dumps(base)[:-1] + ',"a":"3"}'
raw_cases["nonfinite"] = json.dumps(base).replace('"cyclic_order": 3', '"cyclic_order": NaN')
rows = []
valid = {"positive", "changed", "theta", "sign", "cm-polarization-only"}
for label, raw in raw_cases.items():
    p = here / "requests-v2" / (label + ".json")
    p.write_text(raw)
    r = subprocess.run([sys.executable, str(here / "polarization_service_v2.py"),
                        "--input", str(p)], capture_output=True, text=True)
    q = here / "outputs-v2" / (label + ".json")
    q.write_text(r.stdout)
    d = json.loads(r.stdout)
    assert (r.returncode == 0) == (label in valid)
    assert (d["status"] == "finite-check-passed") == (label in valid)
    rows.append({"label": label, "input": str(p.relative_to(here)),
                 "output": str(q.relative_to(here)), "exit_code": r.returncode, "passed": True})
metadata = json.loads((here / "service-candidate-v1.json").read_text())
metadata["schema"] = "Theory441K3SourceServiceCandidate-v2"
metadata["entrypoint"] = "campaign-code/theory441/k3-source/polarization_service_v2.py"
metadata["request_fields"]["schema"] = "Theory441PolarizationRequest-v1"
metadata["dependencies"] = [
    "campaign-code/theory441/k3-source/polarization_service_v1.py",
    "campaign-code/theory441/k3-source/polarization_theta_adapter_v1.py"
]
metadata["validation"] = rows
metadata["historical_v1_request_lacks_dispatcher_schema"] = True
(here / "service-candidate-v2.json").write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
print(json.dumps({"status": "PASS", "cases": len(rows), "schema": base["schema"]}))
