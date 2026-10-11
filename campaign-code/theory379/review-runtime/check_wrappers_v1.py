"""Check the new wrappers' exact preservation and strict structural rejection."""
from copy import deepcopy
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CAMPAIGN = HERE.parent


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


freeze = json.loads((HERE / "case-freeze-v1.json").read_text())
baseline = [pin(CAMPAIGN / x) for x in ["geometry/nodal_gluing_checker_v1.py", "geometry/toric_moment_checker_v1.py", "review-geometry/nodal_gluing_checker_v2.py", "review-geometry/toric_moment_checker_v2.py", "analytic/gamma_simplex_v1.py"]]
results = []
selected = {"nodal-unit-gluing", "compact-toric-moment-level", "fixed-partition-Gamma-simplex"}
families = {f["id"]: f for f in freeze["families"]}
for case in freeze["cases"]:
    if case["family"] not in selected:
        continue
    family = families[case["family"]]
    path = ROOT / case["input"]["path"]
    command = [sys.executable, family["implementation"]["path"], *[str(path) if x == "{input}" else x for x in family["arguments"]]]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=20)
    output = json.loads(result.stdout)
    assert result.returncode == (2 if case["role"] == "hostile" else 0), (case, result.stderr)
    assert output["status"] == case["expected_status"]
    if case["role"] != "hostile":
        data = json.loads(path.read_text())
        if case["family"] == "fixed-partition-Gamma-simplex":
            original = runpy.run_path(str(CAMPAIGN / "analytic/gamma_simplex_v1.py"))["run"](data)
            original = json.loads(json.dumps(original, default=str))
            assert original == output
            assert sum(map(Fraction, output["simplex"])) == 1
        else:
            filename = "nodal_gluing_checker_v2.py" if case["family"] == "nodal-unit-gluing" else "toric_moment_checker_v2.py"
            original = runpy.run_path(str(CAMPAIGN / "review-geometry" / filename))["solve"](data)
            assert dict(original, schema=output["schema"]) == output
        if case["id"] == "nodal-unit-gluing--positive":
            assert output["cycle_coordinates"] == {"1": "6", "2": "5"}
        if case["id"] == "compact-toric-moment-level--changed":
            assert output["free_regular"] is False
    destination = HERE / (case["id"] + "-wrapper-output-v1.json")
    assert not destination.exists()
    destination.write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")
    results.append(dict(case=case["id"], exit_code=result.returncode, status=output["status"], exact_base_result_preserved=case["role"] != "hostile", output=pin(destination)))

# Systematic array rejection targets the concrete bug found during this review.
module = runpy.run_path(str(HERE / "gamma_simplex_public_v2.py"))
data = json.loads((HERE / "inputs/fixed-partition-Gamma-simplex--positive.json").read_text())
for field in ("masses", "shapes", "labels"):
    for kind, value in (("string", "12"), ("object", {"1": 1, "2": 2}), ("null", None)):
        changed = deepcopy(data)
        changed[field] = value
        try:
            module["run"](changed)
        except ValueError as error:
            assert "JSON array" in str(error)
        else:
            raise AssertionError((field, kind))
        results.append(dict(case="simplex-" + field + "-" + kind, status="guard-rejected"))
assert baseline == [pin(ROOT / ref["path"]) for ref in baseline]
receipt = dict(schema="Theory379RuntimeWrapperReview-v1", status="PASS", cases=len(results), results=results, unchanged_sealed_dependencies=baseline, wrappers=[pin(HERE / "geometry_public_v3.py"), pin(HERE / "gamma_simplex_public_v2.py")], automatic_promotions=0, mathematical_change=False, native_runtime_changed=False, authority="independent runtime advisory; root admission required")
destination = HERE / "wrapper-review-v1.json"
assert not destination.exists()
destination.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
print(json.dumps(dict(status="PASS", cases=len(results))))
