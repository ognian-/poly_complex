#!/usr/bin/env python3
"""Exercise v2 services against all changed examples and every array field."""
import copy
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
old = json.loads((HERE / "independent-checks-v1.json").read_text())
rows = []

def run(name, program, payload, status, expected=None):
    inp = HERE / (name + "-v2-input.json")
    inp.write_text(json.dumps(payload, indent=2) + "\n")
    command = [sys.executable, str(HERE / program), "--input", str(inp)]
    proc = subprocess.run(command, capture_output=True, text=True)
    out = json.loads(proc.stdout)
    assert out["status"] == status, (name, out)
    assert proc.returncode == (0 if status == "checked" else 2)
    if expected is not None:
        assert out == expected, (name, out, expected)
    rows.append(dict(name=name, command=command, input=payload,
                     output=out, exit_code=proc.returncode))

for row in old["public_changed_and_hostile_cases"]:
    program = pathlib.Path(row["command"][1]).name.replace("_v1", "_v2")
    run(row["name"], program, row["input"], row["output"]["status"], row["output"])
for row in old["public_schema_gaps"]:
    program = pathlib.Path(row["command"][1]).name.replace("_v1", "_v2")
    run(row["name"], program, row["input"], "guard-rejected")
for program, payload, fields in [
    ("nodal_gluing_checker_v2.py", old["public_changed_and_hostile_cases"][0]["input"],
     ["vertex_genera", "edges", "gluing", "spanning_tree"]),
    ("toric_moment_checker_v2.py", old["public_changed_and_hostile_cases"][7]["input"],
     ["weights", "areas"]),
]:
    for field in fields:
        for label, wrong in [("string", "2"), ("object", {"2": "ignored"}), ("null", None)]:
            d = copy.deepcopy(payload); d[field] = wrong
            run(program.split("_")[0] + "-" + field + "-" + label, program, d, "guard-rejected")
    run(program.split("_")[0] + "-top-level-array", program, [], "guard-rejected")
receipt = dict(status="PASS", cases=rows, case_count=len(rows),
    v1_mathematics_unchanged=True, strict_array_guards_added=True,
    automatic_promotions=0)
(HERE / "public-v2-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
print("PASS", len(rows), "v2 public CLI tests")
