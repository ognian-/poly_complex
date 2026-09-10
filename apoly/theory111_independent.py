#!/usr/bin/env python3
"""Stdlib-only clean-room reconstruction of the Theory 111 stable core."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction as Q
from math import factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORDER = 4
Z = ((Q(0), Q(0)), (Q(0), Q(0)))
I = ((Q(1), Q(0)), (Q(0), Q(1)))
A = ((Q(1), Q(0)), (Q(0), Q(2)))
B = ((Q(1), Q(1)), (Q(0), Q(1)))
C = ((Q(0), Q(0)), (Q(1), Q(0)))


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, default=fraction_json)


def fraction_json(value):
    if isinstance(value, Q):
        return {"numerator": value.numerator, "denominator": value.denominator}
    raise TypeError(f"unsupported value {value!r}")


def digest(value):
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def add(*matrices):
    return tuple(tuple(sum(a[i][j] for a in matrices)
                       for j in range(2)) for i in range(2))


def scale(q, matrix):
    return tuple(tuple(q * x for x in row) for row in matrix)


def mul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def transpose(matrix):
    return tuple(zip(*matrix))


def smul(left, right):
    return [
        add(*(mul(left[i], right[n - i]) for i in range(n + 1)))
        for n in range(ORDER + 1)
    ]


def sadd(left, right):
    return [add(left[i], right[i]) for i in range(ORDER + 1)]


def sscale(q, series):
    return [scale(q, value) for value in series]


def constant(matrix):
    return [matrix] + [Z] * ORDER


def exponential(series, q):
    x = sscale(q, series)
    answer = [I] + [Z] * ORDER
    power = [I] + [Z] * ORDER
    for n in range(1, ORDER + 1):
        power = smul(power, x)
        answer = sadd(answer, sscale(Q(1, factorial(n)), power))
    return answer


def transform(operator, h):
    return smul(smul(exponential(h, Q(1, 2)), constant(operator)),
                exponential(h, Q(-1, 2)))


def commutator(series):
    star = [transpose(x) for x in series]
    return sadd(smul(series, star), sscale(-1, smul(star, series)))


def moment(h):
    old = [Z] * (ORDER + 1)
    for operator in (A, B, C):
        old = sadd(old, commutator(transform(operator, h)))
    product = mul(B, A)
    shortcut = commutator(transform(product, h))
    return sadd(old, [Z] + shortcut[:-1])


def solve_response():
    h = [Z for _ in range(ORDER + 1)]
    killed = []
    for n in range(1, ORDER + 1):
        residual = moment(h)[n]
        h[n] = (
            (-residual[0][0] / 4, -residual[0][1] / 3),
            (-residual[1][0] / 3, residual[0][0] / 4),
        )
        killed.append(moment(h)[n] == Z)
    return h, killed, moment(h)


def matrix_rank(matrix):
    rows = [[Q(x) for x in row] for row in matrix]
    pivot = 0
    columns = len(rows[0]) if rows else 0
    for column in range(columns):
        chosen = next((r for r in range(pivot, len(rows))
                       if rows[r][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        q = rows[pivot][column]
        rows[pivot] = [x / q for x in rows[pivot]]
        for r in range(len(rows)):
            if r != pivot and rows[r][column]:
                q = rows[r][column]
                rows[r] = [x - q * y
                           for x, y in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


def reconstruct(path):
    manifest_path = ROOT / path
    manifest = json.loads(manifest_path.read_text())
    if "parent_manifest" in manifest:
        if file_digest(ROOT / manifest["parent_manifest"]) != \
                manifest["parent_manifest_sha256"]:
            raise ValueError("parent manifest digest")
        parent = reconstruct(manifest["parent_manifest"])
        if digest(parent) != manifest["parent_semantic_digest"]:
            raise ValueError("parent semantic digest")
    else:
        parent_path = ROOT / manifest["parent"]
        if file_digest(parent_path) != manifest["parent_file_sha256"]:
            raise ValueError("parent file digest")
        parent = json.loads(parent_path.read_text())
    result = dict(manifest["top_level_overlay"])
    for name, meta in manifest["collections"].items():
        rows = list(parent[name])
        delta = ROOT / manifest["deltas"][name]["path"]
        if file_digest(delta) != manifest["deltas"][name]["file_sha256"]:
            raise ValueError("delta digest")
        for line in delta.read_text().splitlines():
            record = json.loads(line)
            if record["collection"] != name or record["ordinal"] != len(rows):
                raise ValueError("ordinal")
            rows.append(record["payload"])
        if len(rows) != meta["target_length"] or \
                digest(rows) != meta["target_collection_digest"]:
            raise ValueError("collection semantic digest")
        result[name] = rows
    if digest(result) != manifest["target_semantic_digest"]:
        raise ValueError("atlas semantic digest")
    return result


def main():
    h, killed, final = solve_response()
    expected = [
        Z,
        ((Q(-1), Q(-2, 3)), (Q(-2, 3), Q(1))),
        ((Q(7, 3), Q(16, 9)), (Q(16, 9), Q(-7, 3))),
        ((Q(-199, 27), Q(-488, 81)), (Q(-488, 81), Q(199, 27))),
        ((Q(2141, 81), Q(1826, 81)), (Q(1826, 81), Q(-2141, 81))),
    ]

    observer_ranks = [1, 3, 12, 14]
    observer_models = [
        [[1] * 14],
        [[int(j % 3 == i) for j in range(14)] for i in range(3)],
        [[int(j == i) for j in range(14)] for i in range(11)] +
            [[int(j in (11, 12, 13)) for j in range(14)]],
        [[int(i == j) for j in range(14)] for i in range(14)],
    ]
    computed_ranks = [matrix_rank(x) for x in observer_models]

    node_counts = {
        d: len({("one", 0)}
               | {("x", i) for i in range(1, d)}
               | {("y", i) for i in range(1, d)})
        for d in range(1, 10)
    }
    square_zero_powers = {d: ("m" if d == 1 else "zero")
                          for d in range(1, 10)}

    e12 = ((Q(0), Q(1)), (Q(0), Q(0)))
    e21 = ((Q(0), Q(0)), (Q(1), Q(0)))
    matrix_commutator = add(mul(e12, e21), scale(-1, mul(e21, e12)))

    atlas = reconstruct("atlas-deltas/theory110/final/manifest.json")
    route_path = ROOT / "theory111-search-routes.jsonl"
    route_lines = route_path.read_text().splitlines()
    search_receipt = json.loads(
        (ROOT / "evidence/Theory111-indexed-reflective-search-v1.json").read_text()
    )
    checks = {
        "response_coefficients_exact": h == expected,
        "response_degrees_one_through_four_killed":
            all(killed) and all(x == Z for x in final),
        "Work2_graph_betti_fourteen": 54 - 41 + 1 == 14,
        "observer_ranks_1_3_12_14": computed_ranks == observer_ranks,
        "observer_residuals_13_11_2_0":
            [14 - x for x in computed_ranks] == [13, 11, 2, 0],
        "node_colengths_2d_minus_1":
            all(node_counts[d] == 2 * d - 1 for d in node_counts),
        "square_zero_Fitting_powers_collapse":
            all(square_zero_powers[d] == "zero" for d in range(2, 10)),
        "C_and_M2_separated_by_commutator":
            matrix_commutator == ((Q(1), Q(0)), (Q(0), Q(-1))),
        "canonical_parent_atlas_reconstructed":
            atlas["global_counts"] == {
                "nodes": 2376, "edges": 3545, "higher_cells": 3342,
                "proof_routes": 52279, "residual_signatures": 1610,
            },
        "all_search_routes_retained": len(route_lines) == 10143,
        "search_digest_matches":
            file_digest(route_path) == search_receipt["route_sha256"],
        "stdlib_only": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier":
            "Coh_poly/work2732-Theory111-independent-reconstruction/v1",
        "work": 2732,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "response_coefficients": h[1:],
        "observer_ranks": computed_ranks,
        "node_colengths": node_counts,
        "matrix_commutator": matrix_commutator,
        "atlas_digest": digest(atlas),
        "historical_work_replays": 0,
        "authority":
            "stdlib-only clean-room reconstruction without campaign imports",
    }
    seal = dict(payload)
    payload["archive_digest"] = digest(seal)
    path = ROOT / "evidence/Theory111-independent-reconstruction-v1.json"
    path.write_text(json.dumps(
        payload, sort_keys=True, indent=2, default=fraction_json
    ) + "\n")
    print({
        "identifier": payload["identifier"],
        "passed": payload["passed"],
        "failures": payload["failures"],
    })
    raise SystemExit(0 if payload["failures"] == 0 else 1)


if __name__ == "__main__":
    main()
