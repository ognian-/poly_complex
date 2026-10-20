#!/usr/bin/env python3
"""Bounded positive, changed-input and malformed-input service validation."""
from pathlib import Path
import json
import subprocess
import sys

out = Path(__file__).resolve().parent
for folder in ("requests", "outputs"):
    (out / folder).mkdir(exist_ok=True)
for name, script in [("adapter-receipt-v1.json", "polarization_theta_adapter_v1.py"),
                     ("period-convention-receipt-v1.json", "period_convention_check_v1.py")]:
    r = subprocess.run([sys.executable, str(out / script)], capture_output=True, text=True, check=True)
    (out / name).write_text(r.stdout)
base = {"a": "2", "cyclic_order": 3, "kernel_second": 1, "mode": "polarization"}
cases = {
    "positive": base, "new-valid": {**base, "a": "5/2"},
    "theta": {**base, "mode": "theta"}, "sign": {**base, "kernel_second": 2},
    "cm-polarization-only": {**base, "a": "1/3"},
    "singular": {**base, "a": "1"}, "wrong-kernel": {**base, "kernel_second": 0},
    "bool-kernel": {**base, "kernel_second": True},
    "bool-order": {**base, "cyclic_order": True},
    "wrong-order": {**base, "cyclic_order": 2},
    "unknown-field": {**base, "claim": "geometric theorem"},
    "bool-parameter": {**base, "a": True}, "float-order": {**base, "cyclic_order": 3.0},
    "wrong-mode": {**base, "mode": "promote"}
}
raw_cases = {k: json.dumps(v, indent=2) + "\n" for k, v in cases.items()}
raw_cases.update({
    "duplicate": '{"a":"2","a":"3","cyclic_order":3,"kernel_second":1,"mode":"polarization"}',
    "nonfinite": '{"a":"2","cyclic_order":NaN,"kernel_second":1,"mode":"polarization"}'
})
rows = []
valid = {"positive", "new-valid", "theta", "sign", "cm-polarization-only"}
for label, raw in raw_cases.items():
    p = out / "requests" / (label + "-v1.json")
    p.write_text(raw)
    r = subprocess.run([sys.executable, str(out / "polarization_service_v1.py"),
                        "--input", str(p)], capture_output=True, text=True)
    q = out / "outputs" / (label + "-v1.json")
    q.write_text(r.stdout)
    expected = label in valid
    d = json.loads(r.stdout)
    assert (r.returncode == 0) == expected
    assert (d["status"] == "finite-check-passed") == expected
    rows.append({"label": label, "input": str(p.relative_to(out)),
                 "output": str(q.relative_to(out)), "exit_code": r.returncode,
                 "expected_accept": expected, "passed": True})
metadata = {
    "schema": "Theory441K3SourceServiceCandidate-v1", "status": "candidate-awaiting-root-review",
    "entrypoint": "campaign-code/theory441/k3-source/polarization_service_v1.py",
    "implementation": "campaign-code/theory441/k3-source/polarization_theta_adapter_v1.py",
    "source_anchors": "campaign-code/theory441/k3-source/source-anchors-v1.json",
    "source_manifest": "campaign-code/theory441/k3-source/sources/manifest-v1.json",
    "request_fields": {"a": "exact rational string; excludes0,+1,-1",
                       "cyclic_order": "strict integer3", "kernel_second": "strict integer1or2",
                       "mode": "polarization or theta"},
    "unknown_fields": "reject", "duplicate_keys": "reject", "nonfinite": "reject",
    "native_composition": False, "finite_checker": True,
    "authority": "finite rational and representation calculations only",
    "not_certified": ["Hom(E_a,Eminus)=0", "analytic theta convergence",
                      "smooth quartic at CM parameters", "algebraic coordinate map fromY",
                      "arithmetic descent", "priority"],
    "automatic_promotions": 0, "validation": rows
}
(out / "service-candidate-v1.json").write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
print(json.dumps({"service_cases": len(rows), "all_passed": True,
                  "independent_period_convention": "passed"}, indent=2))
