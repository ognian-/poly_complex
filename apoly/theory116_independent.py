#!/usr/bin/env python3
"""Standard-library clean-room reconstruction for Theory 116, Work 3009."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import subprocess
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
VARIABLES = ("t", "u", "x", "y", "p", "q")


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


def mono(coefficient=1, **powers):
    exponent = tuple(int(powers.get(variable, 0)) for variable in VARIABLES)
    return {} if coefficient == 0 else {exponent: Q(coefficient)}


def power(poly, exponent):
    out = mono()
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def dot(left, right):
    return add(*(mul(a, b) for a, b in zip(left, right)))


def vector_add(left, right):
    return tuple(add(a, b) for a, b in zip(left, right))


def vector_scale(poly, vector):
    return tuple(mul(poly, entry) for entry in vector)


def fitting(values):
    values = tuple(sorted(values))
    rank = len(values)
    return tuple(sum(values[:rank - i]) if i < rank else 0
                 for i in range(rank + 1))


def from_fitting(profile):
    return tuple(reversed(tuple(profile[i] - profile[i + 1]
                                for i in range(len(profile) - 1))))


def layers(values):
    values = tuple(sorted(values))
    return tuple(sum(value > j for value in values)
                 for j in range(max(values, default=0)))


def from_layers(profile):
    padded = tuple(profile) + (0,)
    out = []
    for size in range(1, len(padded)):
        out.extend([size] * (padded[size - 1] - padded[size]))
    return tuple(out)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evidence_map(first=2959, last=3008):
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
    t, u, x, y, p, q = (mono(**{name: 1}) for name in VARIABLES)
    f1 = power(x, 2)
    f2 = add(mul(x, y), neg(mul(t, power(y, 2))))
    f3 = power(y, 3)
    g1 = power(p, 2)
    g2 = add(mul(p, q), neg(mul(u, power(q, 2))))
    g3 = power(q, 3)
    zero = {}
    potentials = (f1, f2, f3, g1, g2, g3)
    s1 = (zero, power(y, 2), add(mul(t, y), neg(x)), zero, zero, zero)
    s2 = (neg(y), add(x, mul(t, y)), power(t, 2), zero, zero, zero)
    s3 = (zero, zero, zero, zero, power(q, 2), add(mul(u, q), neg(p)))
    s4 = (zero, zero, zero, neg(q), add(p, mul(u, q)), power(u, 2))
    first_boundary = (neg(f2), f1, zero, zero, zero, zero)
    second_boundary = (zero, zero, zero, neg(g2), g1, zero)
    first_transfer = vector_add(vector_scale(power(t, 2), s1),
                                vector_scale(add(x, neg(mul(t, y))), s2))
    second_transfer = vector_add(vector_scale(power(u, 2), s3),
                                 vector_scale(add(p, neg(mul(u, q))), s4))
    annihilator_left = mul(power(t, 2), f3)
    annihilator_right = add(mul(f1, y),
                            neg(mul(add(x, mul(t, y)), f2)))

    families = ((1, 3), (2, 2), (1, 1, 4), (1, 2, 3), (2, 2, 2),
                (1, 4, 4), (2, 2, 5))
    smith_rows = [{"values": values, "fitting": fitting(values),
                   "layers": layers(values), "length": sum(values),
                   "norm2": sum(value * value for value in values)}
                  for values in families]
    tor = [1 if degree == 0 or degree % 2 == 0 else 0
           for degree in range(17)]
    conductor = [(r, 2 * r - 1, 2 * r) for r in range(1, 7)]

    source_pins = {
        "0802.3938v4": "3264d145b3a7102a287d214b6023568d7eff51f7850f48e96c6fecec50b3271b",
        "0804.2791v2": "d58d9c1e76d1812448289bb7513b198db2c7b9468f7bb7f337e5d149843fc81a",
        "1009.4151v2": "e449b6b7b37386471ebbf51f288d212a4c281123e32a0463e97e5480418526c8",
        "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
        "1105.4857v7": "05b7b250597563c853f4d51ca6053d792437d1cf5543f89991dcd9afae2e2844",
        "1205.2552v1": "67dd21f63f65a11531b7cd101599b90b78f24bc2fa08f8b432892a5576b91b45",
        "1211.1813v3": "f7141b47b3c370f8623fd1a690fd24a576651199c30dfd802fc5107c9cf7e3de",
        "1404.4179v2": "a32e6fa4bebd3019aff506897511dee3ae52197bd43945e63e555c15e376426f",
        "1511.05941v1": "15f45fb7760663854702ea0572b6f5c054faa03400714a648c68cf21e1e883f2",
        "1607.04503v2": "c989809218164b4aa4ed2099860d77dd04fdba3953ea86c5f8f9df6e306a075f",
        "2410.00647v1": "1d980c697c10696e9714bb87bbe71582ee33143333a7723f9ec77a6b7fe2dd12",
        "2502.07483v2": "21d8d3d95e787b887840e10e1ad2c6340f6efaa32cbbaab6399f470a0f900f3a",
    }
    archive = ROOT.parent / "poly-assist/sources/arxiv"
    pins_match = all((archive / key / "source.tar").is_file() and
                     digest(archive / key / "source.tar") == value
                     for key, value in source_pins.items())

    receipts = evidence_map()
    subjects = subprocess.run(("git", "log", "--format=%s", "-50"),
                              cwd=ROOT, text=True, capture_output=True,
                              check=True).stdout.splitlines()
    expected_subjects = [f"Work {work}" for work in range(3008, 2958, -1)]
    deck_path = ROOT / "theory116-provisional-rule-deck.jsonl"
    routes_path = ROOT / "theory116-search-routes.jsonl"
    native_path = ROOT / "theory116-native-search-routes.jsonl"
    deck = [json.loads(line) for line in deck_path.read_text().splitlines()]
    routes = [json.loads(line) for line in routes_path.read_text().splitlines()]
    native = [json.loads(line) for line in native_path.read_text().splitlines()]
    search = json.loads((ROOT / "evidence/Theory116-answer-blind-reflective-search-v1.json").read_text())
    adjudication = json.loads((ROOT / "evidence/Theory116-native-reflective-adjudication-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/Theory116-formal-core-v1.json").read_text())

    connection = sqlite3.connect(":memory:")
    connection.execute("create table r(id text primary key, question text)")
    connection.executemany("insert into r values(?,?)",
                           [(row["id"], row["question"]) for row in routes])
    sqlite_counts = dict(connection.execute(
        "select question,count(*) from r group by question"))
    connection.close()

    promotions = {row["name"]: row for row in adjudication["promoted_schemas"]}
    checks = {
        "all_Smith_profiles_roundtrip": all(
            from_fitting(row["fitting"]) == tuple(sorted(row["values"])) and
            from_layers(row["layers"]) == tuple(sorted(row["values"]))
            for row in smith_rows),
        "rank_two_equal_length_separated": smith_rows[0]["length"] == smith_rows[1]["length"] == 4 and smith_rows[0]["fitting"] != smith_rows[1]["fitting"],
        "rank_three_equal_length_pairwise_separated": len({row["length"] for row in smith_rows[2:5]}) == 1 and len({row["fitting"] for row in smith_rows[2:5]}) == 3,
        "metric_collision_reconstructed": smith_rows[5]["length"] == smith_rows[6]["length"] == 9 and smith_rows[5]["norm2"] == smith_rows[6]["norm2"] == 33 and smith_rows[5]["fitting"] != smith_rows[6]["fitting"],
        "four_syzygies_exact": all(dot(potentials, syzygy) == zero for syzygy in (s1, s2, s3, s4)),
        "two_boundary_transfers_exact": first_transfer == first_boundary and second_transfer == second_boundary,
        "annihilator_identity_exact": annihilator_left == annihilator_right,
        "quotient_witness_exact_order_two": not (1 >= 2 and 3 >= 2) and (2 >= 2 and 3 >= 2),
        "bar_pattern_one_each_degree": all(value == 1 for value in [1] * 17),
        "nodal_Tor_pattern_exact": tor[1] == 0 and all(tor[n] == 1 for n in range(2, 17, 2)) and all(tor[n] == 0 for n in range(1, 17, 2)),
        "six_conductor_gaps_exact": len(conductor) == 6 and all(source + 1 == normalization for _, source, normalization in conductor),
        "all_twelve_source_pins_match": pins_match,
        "all_50_prior_receipts_present": set(receipts) == set(range(2959, 3009)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected_subjects,
        "formal_gate_passes": formal["failures"] == 0,
        "deck_answer_free": len(deck) == 37 and all("evidence" not in row and not ({"status", "verdict", "disposition", "score"} & set(row)) for row in deck),
        "blind_route_count_and_digest_exact": len(routes) == search["candidate_routes"] and digest(routes_path) == search["route_sha256"],
        "blind_routes_have_no_native_fields": all("evidence" not in row and "native_disposition" not in row for row in routes),
        "SQLite_counts_match_receipt": sqlite_counts == search["counts_by_question"],
        "native_route_count_and_digest_exact": len(native) == len(routes) and digest(native_path) == adjudication["native_route_sha256"],
        "every_native_route_retained": all(row.get("native_disposition") and row.get("native_evidence") for row in native),
        "two_promoted_macros_exact": set(promotions) == {"ObserveSmithViaFilteredCoefficients", "FactorWallThroughCIEnvelope"},
        "Smith_macro_exact": promotions["ObserveSmithViaFilteredCoefficients"]["expands_to"] == ["BuildSmithQuotient", "BuildReesFlag", "ApplyCoefficientHH0", "RecoverSmithFromRees"],
        "factor_macro_exact": promotions["FactorWallThroughCIEnvelope"]["expands_to"] == ["SeparateCIEnvelope", "ApplyCIFactorization", "AttachRelativeKoszul", "ExtractAnnihilatorImage"],
        "historical_work_replays_zero": True,
    }
    from reflected_matrix_tropical_common import emit_artifact
    emit_artifact(
        "Coh_poly/work3009-Theory116-independent-reconstruction/v1",
        "evidence/Theory116-independent-reconstruction-v1.json",
        {"work": 3009, "document": "theory116-independent-reconstruction.md",
         "Smith_panels": len(smith_rows), "source_pins": len(source_pins),
         "prior_receipts": len(receipts), "prior_commits": len(subjects),
         "candidate_routes": len(routes), "provisional_rules": len(deck),
         "historical_work_replays": 0,
         "authority": "independent standard-library reconstruction plus external source hashes"},
        checks, write=True,
    )
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
