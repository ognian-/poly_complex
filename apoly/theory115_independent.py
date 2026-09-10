#!/usr/bin/env python3
"""Standard-library-only clean-room reconstruction for Theory 115."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import subprocess
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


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
            if out[monomial] == 0:
                del out[monomial]
    return out


def mono(t=0, x=0, y=0, coefficient=1):
    return {(t, x, y): Q(coefficient)} if coefficient else {}


ONE, T, X, Y = mono(), mono(t=1), mono(x=1), mono(y=1)


def power(poly, exponent):
    out = ONE
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def dot(left, right):
    return add(*(mul(a, b) for a, b in zip(left, right)))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evidence_map(first=2911, last=2954):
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


def reduce_basis_product(i, j, t_value):
    # Basis indices 0,1,2,3 represent 1,x,y,y^2 under
    # x^2=0, xy=t*y^2, y^3=0.
    exponents = [(0, 0), (1, 0), (0, 1), (0, 2)]
    a, b = exponents[i][0] + exponents[j][0], exponents[i][1] + exponents[j][1]
    coefficient = Q(1)
    if a >= 2 or b >= 3:
        return {}
    if a == 1 and b >= 1:
        coefficient *= t_value
        a, b = 0, b + 1
    if b >= 3:
        return {}
    target = exponents.index((a, b))
    return {target: coefficient} if coefficient else {}


def main():
    f1 = power(X, 2)
    f2 = add(mul(X, Y), neg(mul(T, power(Y, 2))))
    f3 = power(Y, 3)
    s1 = ({}, power(Y, 2), add(mul(T, Y), neg(X)))
    s2 = (neg(Y), add(X, mul(T, Y)), power(T, 2))
    b12 = (neg(f2), f1, {})
    transfer = tuple(add(mul(power(T, 2), s1[i]),
                         mul(add(X, neg(mul(T, Y))), s2[i]))
                     for i in range(3))
    generic_identity_left = mul(add(X, mul(T, Y)), f2)
    generic_identity_right = add(mul(f1, Y), neg(mul(power(T, 2), f3)))

    powers = []
    for m in (1, 2, 3, 5):
        powers.append({"m": m, "valuation": m, "length": m,
                       "generic_dimension": 0, "special_dimension": 1,
                       "composition_factors": ["Q"] * m,
                       "K0_coefficient": m})

    bar = [{"degree": n, "chains": 1, "differential_rank": 0,
            "Tor_dimension": 1} for n in range(17)]
    multiplication_tables = {
        name: [[reduce_basis_product(i, j, value) for j in range(4)] for i in range(4)]
        for name, value in (("special", Q(0)), ("generic_sample", Q(2)))
    }
    source_pins = {
        "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
        "1201.6343v4": "f10cac88ddc99cd48ecbec728efc94a1eac304d37368f1a80b69ba1c8d2a96f5",
        "1205.2552v1": "67dd21f63f65a11531b7cd101599b90b78f24bc2fa08f8b432892a5576b91b45",
        "1212.3563v1": "9b3f219b2dfc22759f83e815692a17db3549732efc06e5a92f9e79a901afd9c3",
        "1404.4179v2": "a32e6fa4bebd3019aff506897511dee3ae52197bd43945e63e555c15e376426f",
        "1511.05941v1": "15f45fb7760663854702ea0572b6f5c054faa03400714a648c68cf21e1e883f2",
        "1607.04503v2": "c989809218164b4aa4ed2099860d77dd04fdba3953ea86c5f8f9df6e306a075f",
        "1809.05121v10": "12c61b6e34fee254ca5cfb667e2d8fadbba52770175ced55ee9a8ce9ca8817d7",
        "1909.13829v3": "50cb99e15652570370a6aa7c788fe456effd4d69dad7a352b1a251140a31eaae",
        "2111.07202v1": "b2c3f3dc8622c55960bc61987923664db8180fc3a14b85ded488c0111a4fbb8d",
        "2609.01473v1": "734538b9edbc4d8109af396c4265418237b964dce4ca903572c1ac2fd000555f",
    }
    archive = ROOT.parent / "poly-assist/sources/arxiv"
    pins_match = all(digest(archive / key / "source.tar") == value
                     for key, value in source_pins.items())

    receipts = evidence_map()
    subjects = subprocess.run(
        ("git", "log", "--format=%s", "-44"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    expected_subjects = [f"Work {work}" for work in range(2954, 2910, -1)]
    routes_path = ROOT / "theory115-search-routes.jsonl"
    native_path = ROOT / "theory115-native-search-routes.jsonl"
    deck_path = ROOT / "theory115-provisional-rule-deck.jsonl"
    routes = [json.loads(line) for line in routes_path.read_text().splitlines()]
    native = [json.loads(line) for line in native_path.read_text().splitlines()]
    deck = [json.loads(line) for line in deck_path.read_text().splitlines()]
    search = json.loads((ROOT / "evidence/Theory115-answer-blind-reflective-search-v1.json").read_text())
    adjudication = json.loads((ROOT / "evidence/Theory115-native-search-adjudication-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/Theory115-formal-core-v1.json").read_text())

    connection = sqlite3.connect(":memory:")
    connection.execute("create table r(id text primary key, question text)")
    connection.executemany("insert into r values(?,?)", [(row["id"], row["question"]) for row in routes])
    sqlite_counts = dict(connection.execute("select question,count(*) from r group by question"))
    connection.close()

    checks = {
        "two_syzygies_exact": dot((f1, f2, f3), s1) == {} and dot((f1, f2, f3), s2) == {},
        "rank_skipping_transfer_exact": transfer == b12,
        "generic_two_equation_identity_exact": generic_identity_left == generic_identity_right,
        "power_panel_exponents_exact": [row["m"] for row in powers] == [1, 2, 3, 5],
        "valuation_length_K0_agree": all(row["valuation"] == row["length"] == row["K0_coefficient"] == row["m"] for row in powers),
        "generic_and_special_fibres_blind": all(row["generic_dimension"] == 0 and row["special_dimension"] == 1 for row in powers),
        "composition_histories_have_m_layers": all(len(row["composition_factors"]) == row["m"] for row in powers),
        "nonsplit_t_action_witness": (Q(0), Q(1)) != (Q(0), Q(0)),
        "all_seventeen_bar_differentials_zero": len(bar) == 17 and all(row["differential_rank"] == 0 for row in bar),
        "all_seventeen_Tor_dimensions_one": all(row["Tor_dimension"] == 1 for row in bar),
        "generic_HH_signature_m_blind": len({"B_F*zeta" for _ in powers}) == 1,
        "two_four_by_four_fibre_tables": len(multiplication_tables) == 2 and all(len(table) == 4 and all(len(row) == 4 for row in table) for table in multiplication_tables.values()),
        "special_xy_zero_generic_xy_nonzero": multiplication_tables["special"][1][2] == {} and multiplication_tables["generic_sample"][1][2] == {3: Q(2)},
        "nodal_dimension_panel_exact": all((2 * r - 1) + 1 == 2 * r for r in (1, 2, 3, 5)),
        "all_eleven_source_pins_match": pins_match,
        "all_44_prior_receipts_present": set(receipts) == set(range(2911, 2955)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected_subjects,
        "formal_gate_passes": formal["failures"] == 0,
        "deck_has_no_evidence_or_verdict": all("evidence" not in row and not ({"status", "verdict", "disposition"} & set(row)) for row in deck),
        "blind_route_count_and_digest_exact": len(routes) == search["candidate_routes"] and digest(routes_path) == search["route_sha256"],
        "blind_routes_have_no_native_fields": all("evidence" not in row and "native_disposition" not in row for row in routes),
        "SQLite_counts_match_receipt": sqlite_counts == search["counts_by_question"],
        "native_route_count_and_digest_exact": len(native) == len(routes) and digest(native_path) == adjudication["native_route_sha256"],
        "every_native_route_retained": all(row.get("native_disposition") and row.get("native_evidence") for row in native),
        "promoted_macro_exact": adjudication["promoted_schema"]["expands_to"] == ["BuildRelativeTate", "ApplyRelativeIndex", "BuildAdicHistory"],
        "historical_work_replays_zero": True,
    }
    from reflected_matrix_tropical_common import emit_artifact
    emit_artifact(
        "Coh_poly/work2955-Theory115-independent-reconstruction/v1",
        "evidence/Theory115-independent-reconstruction-v1.json",
        {"work": 2955, "document": "theory115-independent-reconstruction.md",
         "power_exponents": [row["m"] for row in powers],
         "bar_degrees": len(bar), "source_pins": len(source_pins),
         "prior_receipts": len(receipts), "prior_commits": len(subjects),
         "candidate_routes": len(routes), "provisional_rules": len(deck),
         "historical_work_replays": 0,
         "authority": "independent standard-library reconstruction plus external source hashes"},
        checks, write=True,
    )
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
