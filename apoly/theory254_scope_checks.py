#!/usr/bin/env python3
"""Receiver-scope controls for the Theory254 provisional-packet adjudication."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parents[1]


def load(path: str) -> dict:
    return json.loads((ROOT / path).read_text())


def grammar_record(path: str, identity: str) -> dict:
    for line in (ROOT / path).read_text().splitlines():
        row = json.loads(line)["payload"]
        if row.get("id") == identity:
            return row
    raise AssertionError(f"missing grammar record {identity}")


def main() -> None:
    # Theory245's explicitly constructed cross-pair line has 8 diagonal
    # contacts -14 and 56 off-diagonal contacts 2 against the old 64 lines.
    values = [-14 if a == b else 2 for a in range(8) for b in range(8)]
    assert all(sum(values[8*a+b] for b in range(8)) == 0 for a in range(8))
    assert all(sum(values[8*a+b] for a in range(8)) == 0 for b in range(8))
    projection_norm = Fraction(sum(v*v for v in values), 128)
    residual_square = Fraction(98) - projection_norm
    assert projection_norm == 14 and residual_square == 84

    split = load("theory233-boundary-bulk.json")
    assert split["SplitFamilyCycleTheorem"]["scope"].startswith("the smooth split locus only")
    assert split["FlatPrimitiveLocalSystem"]["rank"] == 343

    solid = load("theory233-native-receivers.json")["PerfectSolidObject"]
    assert solid["perfect"] is True
    assert "zero differential and two adjacent copies" in solid["special_fibre"]

    period = load("evidence/Theory137-filtered-motivic-period-theorem-v1.json")
    assert period["panel"]["branch_comparison"]["actions_intertwined"] is False
    p3629 = grammar_record("atlas-deltas/theory137/grammar.jsonl", "P3629")
    assert p3629["input_sorts"] == ["Theory137Work4710"]
    assert p3629["output_sort"] == "Theory137Work4711"

    receipt = grammar_record("atlas-deltas/theory162/grammar.jsonl", "P10885")
    assert receipt["input_sorts"] == ["Work8981"]
    assert receipt["output_sort"] == "evidence/Theory162-mapping-spectral-sequence-v1.json"
    assert receipt["residual"] == "receipt is not global theorem"

    print(json.dumps({
        "authority": "exact finite arithmetic plus exact source-scope checks",
        "hodge_old_packet_projection_norm": str(projection_norm),
        "hodge_new_split_witness_residual_square": str(residual_square),
        "split_family_algebraic_rank": 343,
        "solid_special_fibre_two_grades": True,
        "P3629_actions_intertwined": False,
        "P3629_output_sort": p3629["output_sort"],
        "P10885_output_sort": receipt["output_sort"],
        "P10885_residual": receipt["residual"],
        "automatic_promotions": 0,
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
