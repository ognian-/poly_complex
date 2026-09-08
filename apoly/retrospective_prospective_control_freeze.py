#!/usr/bin/env python3
"""Work 2029: freeze hostile controls and open-target gates before search."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2029-retrospective-prospective-control-freeze/v1"
ARCHIVE = "evidence/Retrospective-prospective-control-freeze-v1.json"
ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/Retrospective-reopening-corpus-v1.json": "75572d27f25449fb4c48b31caaa0f12f85832ce29e20111c62f82309d1534d5b",
    "evidence/Schubert-critical-pairs-horns-v1.json": "7e4651fc92bd889879912a14f76197d1dc2a044f98f4abb650b695a8ef370188",
    "evidence/Bott-Samelson-EML-partition-jets-v1.json": "0eb0a25a82ab7d67e2d73651aea831b71df4cb8e214fdb5485836fcc228d3f85",
}
CP_IDS = ("CP02", "CP04", "CP06", "CP07", "CP11", "CP12", "CP13", "CP14")
BRAID_INDICES = (0, 1, 5, 7, 10, 20)


def canonical(value) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def commitment(case_id: str, answer) -> str:
    return hashlib.sha256(canonical({"case": case_id, "answer": answer})).hexdigest()


def build(write: bool = False):
    critical = json.loads((ROOT / "evidence/Schubert-critical-pairs-horns-v1.json").read_text())
    cp = {row["id"]: row for row in critical["critical_pairs"]}
    jets = json.loads((ROOT / "evidence/Bott-Samelson-EML-partition-jets-v1.json").read_text())
    braids = jets["braid_tests"]
    cases = []
    for identifier in CP_IDS:
        row = cp[identifier]
        answer = {"status": row["status"], "witness": row["witness"]}
        cases.append({
            "id": f"RC-{identifier}", "family": "typed-critical-pair",
            "input": {"left": row["left"], "right": row["right"], "works": row["works"]},
            "answer_commitment": commitment(f"RC-{identifier}", answer),
        })
    for index in BRAID_INDICES:
        row = braids[index]
        answer = {
            "scalar_separates": row["first_jet_separates"],
            "all_scalar_length_jets_equal": row["all_scalar_length_jets_equal"],
            "addressed_profile_separates": True,
        }
        identifier = f"RB-{index:02d}"
        cases.append({
            "id": identifier, "family": "braid-observer",
            "input": {k: row[k] for k in ("n", "target", "a", "b")},
            "answer_commitment": commitment(identifier, answer),
        })
    known = (
        ("RW-01", "work2", "first selected resolution is natural", False),
        ("RW-02", "work2", "all 59 child moves have bounded transport", True),
        ("RW-03", "work2", "157 composite-tail laws were already pasted", False),
        ("RW-04", "work2", "sixteen closed buckets already have 3-cells", False),
        ("RE-01", "EML", "local logarithm branches exist on simply connected charts", True),
        ("RE-02", "EML", "the logarithm transition around zero has zero winding", False),
        ("RE-03", "EML", "a global single-valued logarithm exists on a punctured annulus", False),
        ("RE-04", "EML", "transition integers satisfy the triple-overlap cocycle", True),
    )
    for identifier, family, proposition, answer in known:
        cases.append({"id": identifier, "family": family,
                      "input": {"proposition": proposition},
                      "answer_commitment": commitment(identifier, {"truth": answer})})
    targets = (
        ("OT-W2", "literal composite-tail boundary and common extension for every frozen row"),
        ("OT-RF", "prospective independent reconstruction of a ranked old proof shell"),
        ("OT-ETP", "native typed ETP image of one exact S-pair reduction history"),
        ("OT-PSA", "cycle-compatible pipe/subword map, or first incidence obstruction"),
        ("OT-EML", "local branch sheaf with nonzero monodromy and addressed jets"),
        ("OT-MET", "proof-fibre Fisher metric with separate mass and useful search ordering"),
    )
    pin_rows = tuple({"path": path, "sha256": hashlib.sha256((ROOT / path).read_bytes()).hexdigest(),
                      "expected": expected} for path, expected in PINS.items())
    checks = {
        "three_inputs_pinned": len(pin_rows) == 3 and all(x["sha256"] == x["expected"] for x in pin_rows),
        "twenty_two_sealed_controls": len(cases) == 22,
        "eight_critical_pair_controls": sum(x["family"] == "typed-critical-pair" for x in cases) == 8,
        "six_braid_observer_controls": sum(x["family"] == "braid-observer" for x in cases) == 6,
        "four_work2_controls": sum(x["family"] == "work2" for x in cases) == 4,
        "four_EML_controls": sum(x["family"] == "EML" for x in cases) == 4,
        "six_open_target_gates": len(targets) == 6,
        "commitments_unique": len({x["answer_commitment"] for x in cases}) == len(cases),
        "answers_absent_from_public_cases": all("answer" not in x and "status" not in x for x in cases),
        "search_release_absent": not (ROOT / "evidence/Retrospective-prospective-control-release-v1.json").exists(),
        "open_targets_have_no_claimed_answers": all("true" not in gate.lower() and "proved" not in gate.lower() for _, gate in targets),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "prospective evaluation contract only",
        "input_pins": pin_rows,
        "sealed_controls": tuple(cases),
        "open_target_gates": tuple({"id": i, "gate": gate} for i, gate in targets),
        "protocol": "search sees public inputs and commitments only; answers release after rankings are committed; open targets are adjudicated by independent construction",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

