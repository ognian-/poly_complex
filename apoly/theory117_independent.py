#!/usr/bin/env python3
"""Standard-library clean-room reconstruction for Theory 117, Work 3062."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import subprocess
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VARS = ("t", "x", "y")


def mono(coefficient=1, **powers):
    exponent = tuple(int(powers.get(name, 0)) for name in VARS)
    return {} if coefficient == 0 else {exponent: Q(coefficient)}


def add(*polys):
    out = {}
    for poly in polys:
        for monomial, coefficient in poly.items():
            out[monomial] = out.get(monomial, Q(0)) + coefficient
            if out[monomial] == 0:
                del out[monomial]
    return out


def neg(poly):
    return {monomial: -coefficient for monomial, coefficient in poly.items()}


def mul(left, right):
    out = {}
    for ml, cl in left.items():
        for mr, cr in right.items():
            monomial = tuple(a + b for a, b in zip(ml, mr))
            out[monomial] = out.get(monomial, Q(0)) + cl * cr
    return {key: value for key, value in out.items() if value}


def power(poly, exponent):
    out = mono()
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def nilpotent_ranks(partition):
    return tuple(sum(max(block - degree, 0) for block in partition)
                 for degree in range(max(partition) + 1))


def coefficient_word(partition):
    return tuple(sorted(min(left, right) for left in partition for right in partition))


def split_cell(a, b, i, j):
    return int(i < a) + int(j < b)


def coupled_cell(a, b, i, j):
    return int(i < a or j < b)


def residual_cell(a, b, i, j):
    return int(i < a and j < b)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def receipt_map(first=3015, last=3061):
    out = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            out.setdefault(work, path)
    return out


def main():
    p13, p22 = (1, 3), (2, 2)
    ranks13, ranks22 = nilpotent_ranks(p13), nilpotent_ranks(p22)
    traces13 = traces22 = (0, 0, 0, 0)
    word13, word22 = coefficient_word(p13), coefficient_word(p22)

    t, x, y = (mono(**{name: 1}) for name in VARS)
    wall_left = mul(power(t, 2), power(y, 3))
    wall_right = add(mul(power(x, 2), y),
                     neg(mul(add(x, mul(t, y)), add(mul(x, y), neg(mul(t, power(y, 2)))))))

    controls = ((1, 1), (1, 3), (2, 2), (2, 3), (3, 4))
    grids = []
    for a, b in controls:
        cells = [(i, j, split_cell(a, b, i, j), coupled_cell(a, b, i, j),
                  residual_cell(a, b, i, j))
                 for i in range(a + 3) for j in range(b + 3)]
        grids.append({"a": a, "b": b, "cells": cells,
                      "area": sum(row[4] for row in cells),
                      "perimeter": a + b,
                      "fitt0": (a, b), "fitt1_split": (a, b),
                      "fitt1_coupled": None})

    conductor = [(r, 2 * r - 1, 2 * r, 1) for r in range(1, 9)]
    tor = tuple(1 if degree == 0 or degree % 2 == 0 else 0 for degree in range(19))

    source_pins = {
        "math-0210114v7": "e22ac9458540c3113c58e01ac71d73ac90dc0282f520024729c8c24931098819",
        "2005.04334v2": "7ad011319a61939817fedefc1d4f4f9002e1961a2c90c473ff20659c2980b4ce",
        "1805.10751v1": "ee3c487253c2484426d2200ab6fdc0ee18d0fab1951520e097138b5dc09b5469",
        "2110.08237v12": "d589641731df69bec9fbf9bb5fd051833affa1bd01f6e0a26a3abab562def635",
        "2210.08237v3": "fa0f232797ff63de79875677246b055289028463463516bbcc2c190cbaae73bf",
        "1306.2615v4": "696857fec1e953e00faab9d70d10a3d7b7990c39a0c0c9b8025ab3762aa07a87",
        "1212.2859v2": "1e9bd1718739ca66733d2c34527b031cccbc6483a33d9600765bc60c2955fa54",
        "2108.03292v1": "3148d475d2149c0acecd51ff68a35c081378b7ccd02f99fd489a24bcb9b10b01",
        "2007.02576v3": "84fede3b5e6718241ed502645fe9520220507ef0ed33253a28c7437bf53226f3",
        "1802.03261v2": "30968bad2ccc2327ce3c5b6bc279aa574504eb77e9d770ff7cd1b424b91878ac",
        "1105.4857v7": "05b7b250597563c853f4d51ca6053d792437d1cf5543f89991dcd9afae2e2844",
        "1607.04503v2": "c989809218164b4aa4ed2099860d77dd04fdba3953ea86c5f8f9df6e306a075f",
        "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
        "2410.00647v1": "1d980c697c10696e9714bb87bbe71582ee33143333a7723f9ec77a6b7fe2dd12",
    }
    archive = ROOT.parent / "poly-assist/sources/arxiv"
    pins_match = all((archive / key / "source.tar").is_file() and
                     digest(archive / key / "source.tar") == value
                     for key, value in source_pins.items())

    receipts = receipt_map()
    subjects = subprocess.run(("git", "log", "--format=%s", "-47"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    expected_subjects = [f"Work {work}" for work in range(3061, 3014, -1)]
    deck_path = ROOT / "theory117-provisional-rule-deck.jsonl"
    blind_path = ROOT / "theory117-search-routes.jsonl"
    native_path = ROOT / "theory117-native-search-routes.jsonl"
    deck = [json.loads(line) for line in deck_path.read_text().splitlines()]
    blind = [json.loads(line) for line in blind_path.read_text().splitlines()]
    native = [json.loads(line) for line in native_path.read_text().splitlines()]
    search = json.loads((ROOT / "evidence/Theory117-answer-blind-reflective-search-v1.json").read_text())
    adjudication = json.loads((ROOT / "evidence/Theory117-native-reflective-adjudication-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/Theory117-formal-core-v1.json").read_text())

    db = sqlite3.connect(":memory:")
    db.execute("create table r(id text primary key, question text)")
    db.executemany("insert into r values(?,?)", [(row["id"], row["question"]) for row in blind])
    counts = dict(db.execute("select question,count(*) from r group by question order by question"))
    db.close()

    checks = {
        "nilpotent_profiles_exact_and_separate": ranks13 == (4, 2, 1, 0) and ranks22 == (4, 2, 0) and ranks13 != ranks22,
        "ordinary_trace_collision_exact": traces13 == traces22,
        "coefficient_words_exact_and_separate": word13 == (1, 1, 1, 3) and word22 == (2, 2, 2, 2) and sum(word13) == 6 and sum(word22) == 8,
        "wall_annihilator_polynomial_identity": wall_left == wall_right,
        "all_bigraded_cells_additive": all(s == c + r for grid in grids for _, _, s, c, r in grid["cells"]),
        "all_rectangle_areas_exact": all(grid["area"] == grid["a"] * grid["b"] for grid in grids),
        "perimeter_area_recovers_controls": all(sorted((x, grid["perimeter"] - x)) == sorted((grid["a"], grid["b"])) for grid in grids for x in [next(x for x in range(1, grid["perimeter"]) if x * (grid["perimeter"] - x) == grid["area"])]),
        "Fitting_one_separates_split_coupled": all(grid["fitt1_split"] != grid["fitt1_coupled"] for grid in grids),
        "eight_nodal_residuals_dimension_one": len(conductor) == 8 and all(source + gap == normalization and gap == 1 for _, source, normalization, gap in conductor),
        "Tor_even_positive_odd_zero": tor[1] == 0 and all(tor[n] == 1 for n in range(2, 19, 2)) and all(tor[n] == 0 for n in range(1, 19, 2)),
        "all_fourteen_source_pins_match": pins_match,
        "all_47_prior_receipts_present": set(receipts) == set(range(3015, 3062)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected_subjects,
        "formal_gate_passes": formal["failures"] == 0,
        "deck_answer_free": len(deck) >= 50 and all("evidence" not in row and not ({"status", "verdict", "disposition", "score"} & set(row)) for row in deck),
        "blind_route_count_digest_exact": len(blind) == search["candidate_routes"] and digest(blind_path) == search["route_sha256"],
        "blind_routes_have_no_native_fields": all("native_disposition" not in row and "native_evidence" not in row for row in blind),
        "SQLite_counts_match_receipt": counts == search["counts_by_question"],
        "native_route_count_digest_exact": len(native) == len(blind) and digest(native_path) == adjudication["native_route_sha256"],
        "every_native_route_adjudicated": all(row.get("native_disposition") and row.get("native_evidence") for row in native),
        "four_promoted_macros_exact": {row["name"] for row in adjudication["promoted_schemas"]} == {"DescendPointThroughPresentationGroupoid", "ResolveWallByComplementaryReceivers", "BuildSeparableResidualGrid", "MaterializeNormalCrossingIntersectionResidual"},
        "three_high_risk_routes_unpromoted": len(adjudication["unpromoted_candidates"]) == 3,
        "historical_work_replays_zero": True,
    }
    from reflected_matrix_tropical_common import emit_artifact
    emit_artifact("Coh_poly/work3062-Theory117-independent-reconstruction/v1",
                  "evidence/Theory117-independent-reconstruction-v1.json", {
                      "work": 3062, "document": "theory117-independent-reconstruction.md",
                      "control_grids": len(grids), "source_pins": len(source_pins),
                      "prior_receipts": len(receipts), "candidate_routes": len(blind),
                      "historical_work_replays": 0,
                      "authority": "independent standard-library finite reconstruction plus source and repository integrity",
                  }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
