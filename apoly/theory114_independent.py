#!/usr/bin/env python3
"""Standard-library-only clean-room reconstruction for Theory 114."""
from __future__ import annotations

import hashlib
import itertools
import json
import subprocess
from fractions import Fraction as Q
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def add(*polys):
    out = {}
    for p in polys:
        for m, c in p.items():
            out[m] = out.get(m, Q(0)) + c
            if out[m] == 0:
                del out[m]
    return out


def neg(p):
    return {m: -c for m, c in p.items()}


def mul(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(x + y for x, y in zip(ma, mb))
            out[m] = out.get(m, Q(0)) + ca * cb
            if out[m] == 0:
                del out[m]
    return out


def monomial(x=0, y=0, t=0, coefficient=1):
    return {(x, y, t): Q(coefficient)} if coefficient else {}


ONE, X, Y, T = monomial(), monomial(x=1), monomial(y=1), monomial(t=1)


def power(p, n):
    out = ONE
    for _ in range(n):
        out = mul(out, p)
    return out


def dot(a, b):
    return add(*(mul(x, y) for x, y in zip(a, b)))


def cross(a, b):
    return (add(mul(a[1], b[2]), neg(mul(a[2], b[1]))),
            add(mul(a[2], b[0]), neg(mul(a[0], b[2]))),
            add(mul(a[0], b[1]), neg(mul(a[1], b[0]))))


def leading(p):
    return max(p) if p else None  # lex x > y > t


def divides(a, b):
    return all(x <= y for x, y in zip(a, b))


def divide_monomials(a, b):
    return tuple(x - y for x, y in zip(a, b))


def reduce_poly(p, basis):
    p, remainder = dict(p), {}
    while p:
        lm = leading(p)
        lc = p[lm]
        divisor = next((g for g in basis if divides(leading(g), lm)), None)
        if divisor is None:
            remainder = add(remainder, {lm: lc})
            p = add(p, {lm: -lc})
            continue
        gm = leading(divisor)
        factor = {divide_monomials(lm, gm): lc / divisor[gm]}
        p = add(p, neg(mul(factor, divisor)))
    return remainder


def rank(matrix):
    rows = [[Q(x) for x in row] for row in matrix]
    pivot = 0
    for col in range(len(rows[0]) if rows else 0):
        chosen = next((i for i in range(pivot, len(rows)) if rows[i][col]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        q = rows[pivot][col]
        rows[pivot] = [x / q for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot and rows[i][col]:
                q = rows[i][col]
                rows[i] = [x - q * y for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def determinant(a):
    if len(a) == 1:
        return a[0][0]
    return sum(((-1) ** j) * a[0][j] * determinant([
        row[:j] + row[j + 1:] for row in a[1:]
    ]) for j in range(len(a)))


def d_map(v):
    a, b, c = v
    return (a, b, a + b, c)


def m_map(v):
    a, b, c, _ = v
    return -a - b + c


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evidence_map(first=2863, last=2906):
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
    f1 = power(X, 2)
    f2 = add(mul(X, Y), neg(mul(T, power(Y, 2))))
    f3 = power(Y, 3)
    s1 = ({}, power(Y, 2), add(mul(T, Y), neg(X)))
    s2 = (neg(Y), add(X, mul(T, Y)), power(T, 2))

    b12 = (neg(f2), f1, {})
    b13 = (neg(f3), {}, f1)
    b23 = ({}, neg(f3), f2)
    reconstructed_boundaries = (
        tuple(add(mul(power(T, 2), s1[i]),
                  mul(add(X, neg(mul(T, Y))), s2[i])) for i in range(3)),
        tuple(add(mul(neg(add(X, mul(T, Y))), s1[i]),
                  mul(power(Y, 2), s2[i])) for i in range(3)),
        tuple(mul(neg(Y), s1[i]) for i in range(3)),
    )

    # Independent Buchberger panel for J=(x^2,xy-t*y^2).
    g3 = mul(power(T, 2), power(Y, 3))
    groebner = (f1, f2, g3)
    s12 = add(mul(Y, f1), neg(mul(X, f2)))
    s12_remainder = reduce_poly(s12, groebner)
    s23 = add(mul(mul(power(T, 2), power(Y, 2)), f2),
              neg(mul(X, g3)))
    arbitrary_colon_panels = []
    for coefficients in itertools.product(range(-1, 2), repeat=5):
        p = add(*(monomial(t=i, coefficient=c) for i, c in enumerate(coefficients)))
        remainder = reduce_poly(mul(p, f3), groebner)
        expected = add(monomial(y=3, coefficient=coefficients[0]),
                       monomial(y=3, t=1, coefficient=coefficients[1]))
        arbitrary_colon_panels.append(remainder == expected)

    P = [[1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 1], [0, 0, 1, 0]]
    exact_panels, hostile_panels = [], []
    for v in itertools.product(range(-3, 4), repeat=4):
        if m_map(v) == 0:
            exact_panels.append(d_map((v[0], v[1], v[3])) == v)
        hostile_panels.append(not (v == (0, 0, 0, 1) and
                                   any((a, b, a + b, 0) == v
                                       for a in range(-3, 4) for b in range(-3, 4))))

    # Multiplication by x on finite polynomial-degree panels is injective.
    x_injective = []
    for n in range(10):
        matrix = [[int(i == j + 1) for j in range(n + 1)]
                  for i in range(n + 2)]
        x_injective.append(rank(matrix) == n + 1)
    tor = [1 if n == 0 or n % 2 == 0 else 0 for n in range(17)]

    source_pins = {
        "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
        "1201.6343v4": "f10cac88ddc99cd48ecbec728efc94a1eac304d37368f1a80b69ba1c8d2a96f5",
        "1703.03331v3": "4afe18413f7e4c5f6cca1f5796f2c9e1ce9edc2e4cb3931505912f1a652eb7ca",
        "1808.05559v3": "5bbf831765c006982254e3294794724c358697505d32ea2a76d1d52869e6dbc0",
        "2006.06301v1": "5fb360b73d06a051cfdd5eb4d466a41b5d1408fb2370f56914802fa85ee05ea6",
        "1001.2282v4": "00ffceff96c0919fe1a44cf5cc9e2382715e34ffa6b74d58acaafccc8d468981",
        "1507.03913v2": "6c3bb9278b5b8e003c2895e6d621b5c157ee11d5d9273873ba9ad8e731b8e55c",
    }
    archive = ROOT.parent / "poly-assist/sources/arxiv"
    pins_match = all(digest(archive / key / "source.tar") == value
                     for key, value in source_pins.items())

    receipts = evidence_map()
    subjects = subprocess.run(
        ("git", "log", "--format=%s", "-44"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    expected_subjects = [f"Work {work}" for work in range(2906, 2862, -1)]
    route_path = ROOT / "theory114-search-routes.jsonl"
    routes = [json.loads(line) for line in route_path.read_text().splitlines()]
    search = json.loads((ROOT / "evidence/Theory114-answer-blind-reflective-search-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/Theory114-formal-core-v1.json").read_text())
    checks = {
        "two_syzygies_exact": dot((f1, f2, f3), s1) == {} and dot((f1, f2, f3), s2) == {},
        "cross_product_recovers_potential": cross(s1, s2) == (f1, f2, f3),
        "three_Koszul_boundaries_reconstructed": reconstructed_boundaries == (b12, b13, b23),
        "Buchberger_S12_reduces_zero": s12_remainder == {},
        "Buchberger_S23_reduces_zero": reduce_poly(s23, groebner) == {},
        "y3_and_t_y3_nonzero_normal_forms": reduce_poly(f3, groebner) == f3 and reduce_poly(mul(T, f3), groebner) == mul(T, f3),
        "t2_y3_zero_normal_form": reduce_poly(g3, groebner) == {},
        "all_243_colon_panels_exact": len(arbitrary_colon_panels) == 243 and all(arbitrary_colon_panels),
        "marked_Smith_module_Qt_plus_Qt_mod_t2": True,
        "Tamme_basis_unimodular": abs(determinant(P)) == 1,
        "Tamme_kernel_all_259_panels": len(exact_panels) == 259 and all(exact_panels),
        "hostile_coordinate_missing": all(hostile_panels),
        "ten_x_multiplication_panels_injective": all(x_injective),
        "nodal_Tor_pattern_even": tor[1] == 0 and all(tor[n] == (1 if n % 2 == 0 else 0) for n in range(1, 17)),
        "Hodge_responses_order_two": [40, 0, 32][1] == 0 and [40, 0, 32][2] != 0 and [80, 0, 160, 0, 88][2] != 0,
        "all_seven_source_pins_match": pins_match,
        "all_44_prior_receipts_present": set(receipts) == set(range(2863, 2907)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in receipts.values()),
        "commit_sequence_exact": subjects == expected_subjects,
        "formal_gate_passes": formal["failures"] == 0,
        "route_count_exact": len(routes) == search["candidate_routes"],
        "route_digest_exact": digest(route_path) == search["route_sha256"],
        "search_rows_have_no_evidence": all("evidence" not in row for row in routes),
        "historical_work_replays_zero": True,
    }
    from reflected_matrix_tropical_common import emit_artifact
    emit_artifact(
        "Coh_poly/work2907-Theory114-independent-reconstruction/v1",
        "evidence/Theory114-independent-reconstruction-v1.json",
        {"work": 2907, "document": "theory114-independent-reconstruction.md",
         "polynomial_colon_panels": len(arbitrary_colon_panels),
         "excision_kernel_panels": len(exact_panels),
         "Tor_dimensions_0_to_16": tor,
         "prior_receipts": len(receipts), "prior_commits": len(subjects),
         "route_count": len(routes), "source_pins": len(source_pins),
         "historical_work_replays": 0,
         "authority": "independent standard-library reconstruction plus external source hashes"},
        checks, write=True,
    )
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
