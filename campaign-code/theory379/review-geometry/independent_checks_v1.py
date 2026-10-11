#!/usr/bin/env python3
"""Fresh geometry reconstruction; writes only this review directory."""
import copy
import hashlib
import itertools
import json
import pathlib
import subprocess
import sys
from fractions import Fraction

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
GEOM = HERE.parent / "geometry"

def public_case(program, name, payload, expected_status, expected=None):
    path = HERE / (name + "-input-v1.json")
    path.write_text(json.dumps(payload, indent=2) + "\n")
    command = [sys.executable, str(GEOM / program), "--input", str(path)]
    run = subprocess.run(command, capture_output=True, text=True)
    output = json.loads(run.stdout)
    assert output["status"] == expected_status, (name, output)
    assert run.returncode == (0 if expected_status == "checked" else 2)
    for key, value in (expected or {}).items():
        assert output[key] == value, (name, key, output[key], value)
    return dict(name=name, command=command, input=payload, output=output,
                exit_code=run.returncode)

nodal = dict(schema="NodalGluingInput-v1", vertex_genera=[0, 1, 2],
             edges=[[1, 0], [1, 2], [2, 0], [0, 0]],
             gluing=["2", "3", "5", "7"], spanning_tree=[0, 1],
             require_product=False)
cases = []
cases.append(public_case("nodal_gluing_checker_v1.py", "reverse-tree-self-node", nodal,
    "checked", dict(tree_gauge=["1", "2", "2/3"], normalized_gluing=["1", "1", "15/2", "7"],
                    torus_rank=2, arithmetic_genus=5)))
gauge = [Fraction(3), Fraction(5), Fraction(7)]
changed = copy.deepcopy(nodal)
changed["gluing"] = [str(gauge[b] * Fraction(q) / gauge[a])
                     for (a, b), q in zip(nodal["edges"], nodal["gluing"])]
cases.append(public_case("nodal_gluing_checker_v1.py", "nonconstant-gauge-invariance", changed,
    "checked", dict(normalized_gluing=["1", "1", "15/2", "7"])))
reversed_edge = copy.deepcopy(nodal)
reversed_edge["edges"][2] = [0, 2]
reversed_edge["gluing"][2] = "1/5"
cases.append(public_case("nodal_gluing_checker_v1.py", "reverse-cycle-orientation", reversed_edge,
    "checked", dict(normalized_gluing=["1", "1", "2/15", "7"])))
for name, changes in [
    ("reject-cycle-product", {"require_product": True}),
    ("reject-zero-gluing", {"gluing": ["2", "0", "5", "7"]}),
    ("reject-nontree", {"spanning_tree": [0, 3]}),
    ("reject-float-gluing", {"gluing": [2.0, "3", "5", "7"]}),
]:
    d = copy.deepcopy(nodal); d.update(changes)
    cases.append(public_case("nodal_gluing_checker_v1.py", name, d, "guard-rejected"))

moment = dict(schema="ToricMomentInput-v1", weights=[1, -1, 1], areas=["1", "1", "1"],
              level="0", cotangent_sign=1, moment_sign=-1, require_free_regular=True)
cases.append(public_case("toric_moment_checker_v1.py", "mixed-sign-three-sphere", moment,
    "checked", dict(free_regular=True, critical_values=["-3", "-1", "1", "3"],
                    normalized_moment_density_at_regular_level="3/8")))
isotropy = dict(moment, weights=[2, 3], areas=["1", "1"], level="0",
                require_free_regular=False)
cases.append(public_case("toric_moment_checker_v1.py", "effective-action-nonfree-level", isotropy,
    "checked", dict(free_regular=False, normalized_moment_density_at_regular_level="1/6")))
assert any(x["stabilizer_order"] == 3 for x in cases[-1]["output"]["level_strata"])
for name, d in [
    ("reject-effective-nonfree", dict(isotropy, require_free_regular=True)),
    ("reject-internal-fixed-value", dict(moment, level="1")),
    ("reject-empty-level", dict(moment, level="4")),
    ("reject-negative-area", dict(moment, areas=["1", "-1", "1"])),
    ("reject-opposite-cotangent-sign", dict(moment, cotangent_sign=-1)),
    ("reject-boolean-weight", dict(moment, weights=[True, -1, 1])),
]: cases.append(public_case("toric_moment_checker_v1.py", name, d, "guard-rejected"))

# Document schema gaps separately from the mathematical valid/hostile tests.
schema_cases = []
schema_cases.append(public_case("nodal_gluing_checker_v1.py", "schema-string-gluing",
    dict(schema="NodalGluingInput-v1", vertex_genera=[1], edges=[[0, 0]],
         gluing="2", spanning_tree=[], require_product=False), "checked"))
schema_cases.append(public_case("toric_moment_checker_v1.py", "schema-object-areas",
    dict(schema="ToricMomentInput-v1", weights=[1], areas={"2": "ignored"},
         level="0", cotangent_sign=1, moment_sign=-1, require_free_regular=True), "checked"))

# Independent CM19 valuation enumeration, without the supplied D formula.
target = {1, 2, 4, 5, 7, 8, 9, 13, 16}
assert {19-j for j in target}.isdisjoint(target)
target_stabilizer = [u for u in range(1, 19) if {u*j % 19 for j in target} == target]
assert target_stabilizer == [1]
old = {(row["a"], row["b"]): row for row in json.loads(
    (GEOM / "cm19-cubic-symmetry-v1.json").read_text())["rows"]}
rows, induced = [], []
for a, b in itertools.product(range(1, 19), repeat=2):
    if (a + 3*b) % 19 == 0: continue
    buckets = [[], [], []]
    valuations = []
    for j in range(1, 19):
        rmin = next(r for r in range(20) if 19*r + 18 - j*a >= 0)
        smin = next(s for s in range(20) if 19*s + 18 - j*b >= 0)
        for r in range(rmin, 100):
            v_infinity = j*(a+3*b) - 19*r - 57*smin - 20
            if v_infinity < 0: break
            bucket = (r + 1 - a*j) % 3
            buckets[bucket].append((-j) % 19)
            valuations.append([j, r, smin, 19*r+18-j*a, 19*smin+18-j*b, v_infinity])
    assert list(map(len, buckets)) == [9, 9, 9]
    assert all(len(set(row)) == 9 for row in buckets)
    assert sorted(buckets[0]) == old[a, b]["quotient_type"]
    assert [sorted(row) for row in buckets[1:]] == old[a, b]["Prym_two_buckets"]
    is_induced = set(buckets[1]) == set(buckets[2])
    if is_induced: induced.append([a, b])
    hits = [(label, u) for label, row in [("quotient", buckets[0])] +
            ([("Prym", buckets[1])] if is_induced else [])
            for u in range(1, 19) if {u*k % 19 for k in row} == target]
    assert not hits
    rows.append(dict(a=a, b=b, tau_eigen_dimensions=[9, 9, 9],
        quotient_type=sorted(buckets[0]), Prym_types=[sorted(row) for row in buckets[1:]],
        induced=is_induced, target_hits=hits, valuations=valuations))
assert len(rows) == 306 and len(induced) == 18

receipt = dict(public_changed_and_hostile_cases=cases,
    public_schema_gaps=schema_cases,
    cm19=dict(method="Independent local-valuation inequalities at zero, roots and infinity",
              target_primitive_stabilizer=target_stabilizer, family_count=len(rows),
              induced_pairs=induced, all_target_matches=[], rows=rows),
    authority="Computational reconstruction and public-interface checks; advisory only",
    automatic_promotions=0)
(HERE / "independent-checks-v1.json").write_text(json.dumps(receipt, indent=2) + "\n")
print("PASS: 15 valid/hostile CLI cases; 2 concrete input-schema gaps; all 306 CM19 rows independently reconstructed")
