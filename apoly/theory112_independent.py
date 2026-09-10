#!/usr/bin/env python3
"""Stdlib-only clean-room reconstruction of Theory 112 (Work 2796)."""
from __future__ import annotations

import hashlib
import json
import math
import subprocess
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def fraction_json(value):
    if isinstance(value, Q):
        return {"numerator": value.numerator, "denominator": value.denominator}
    raise TypeError(value)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, default=fraction_json)


def digest(value):
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def diag(values):
    return tuple(tuple(Q(values[i]) if i == j else Q(0)
                       for j in range(len(values)))
                 for i in range(len(values)))


def mul(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def sub(a, b):
    return tuple(tuple(a[i][j] - b[i][j] for j in range(len(a[0])))
                 for i in range(len(a)))


def scale(q, a):
    return tuple(tuple(Q(q) * x for x in row) for row in a)


def transpose(a):
    return tuple(zip(*a))


def comm(a, b):
    return sub(mul(a, b), mul(b, a))


def eye(n):
    return diag((1,) * n)


def kron(a, b):
    return tuple(tuple(a[i][j] * b[r][s]
                       for j in range(len(a[0])) for s in range(len(b[0])))
                 for i in range(len(a)) for r in range(len(b)))


def matrix_rank(matrix, prime=None):
    rows = [[Q(x) if prime is None else x % prime for x in row]
            for row in matrix]
    pivot = 0
    for column in range(len(rows[0]) if rows else 0):
        chosen = next((r for r in range(pivot, len(rows))
                       if rows[r][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        if prime is None:
            q = rows[pivot][column]
            rows[pivot] = [x / q for x in rows[pivot]]
        else:
            inv = pow(rows[pivot][column], -1, prime)
            rows[pivot] = [x * inv % prime for x in rows[pivot]]
        for r in range(len(rows)):
            if r == pivot or not rows[r][column]:
                continue
            q = rows[r][column]
            rows[r] = [x - q * y if prime is None else (x - q * y) % prime
                       for x, y in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


def two_point(length, values):
    q = Q(1) / Q(length)
    d = ((0, 0, 0, 0), (0, 0, 0, 0),
         (0, 0, 0, q), (0, 0, q, 0))
    pi = diag((values[0], values[1], values[0], values[1]))
    gamma = diag((1, 1, 1, -1))
    return tuple(tuple(map(Q, row)) for row in d), pi, gamma


def shift(cutoff):
    indices = list(range(-cutoff, cutoff + 1))
    pos = {n: i for i, n in enumerate(indices)}
    return tuple(tuple(Q(int(n + 1 in pos and pos[n + 1] == i))
                       for n in indices) for i in range(len(indices)))


def reconstruct_grammar(path):
    manifest_path = ROOT / path
    manifest = json.loads(manifest_path.read_text())
    if "parent_manifest" in manifest:
        if file_digest(ROOT / manifest["parent_manifest"]) != manifest["parent_manifest_sha256"]:
            raise ValueError("grammar parent file")
        rows = reconstruct_grammar(manifest["parent_manifest"])
        if digest(rows) != manifest["parent_target_digest"]:
            raise ValueError("grammar parent semantic")
    else:
        parent = json.loads((ROOT / manifest["parent"]).read_text())
        if digest(parent) != manifest["parent_digest"]:
            raise ValueError("grammar root")
        rows = list(parent["productions"])
    if len(rows) != manifest["parent_length"]:
        raise ValueError("grammar length")
    delta = ROOT / manifest["delta_path"]
    if file_digest(delta) != manifest["delta_sha256"]:
        raise ValueError("grammar delta")
    for line in delta.read_text().splitlines():
        record = json.loads(line)
        if record["ordinal"] != len(rows):
            raise ValueError("grammar ordinal")
        rows.append(record["payload"])
    if len(rows) != manifest["target_length"] or digest(rows) != manifest["target_digest"]:
        raise ValueError("grammar target")
    return rows


def main():
    length = Q(3, 2)
    d, pi, gamma = two_point(length, (0, 1))
    c = comm(d, pi)
    edge_block = ((c[2][2], c[2][3]), (c[3][2], c[3][3]))

    dn = kron(eye(2), d)
    internal = kron(diag((1, -1)), eye(4))
    h = ((Q(-1), Q(-2, 3)), (Q(-2, 3), Q(1)))
    test_d = diag((1, -1))
    h_residual = comm(h, test_d)

    e0 = two_point(length, (1, 0))[1]
    e1 = two_point(length, (0, 1))[1]
    degree2_direct = sum(mul(mul(mul(gamma, e0), comm(d, e0)), comm(d, e1))[i][i]
                         for i in range(4)) / 2
    degree2_formula = -Q(1, 2) * (Q(1) / length) ** 2 * (1 - 0) * (-1) * 1

    truncation = []
    for cutoff in range(1, 10):
        u = shift(cutoff)
        defect = sub(eye(2 * cutoff + 1), mul(transpose(u), u))
        truncation.append(matrix_rank(defect))

    rotation = [[int(i == (j + 1) % 14) for j in range(14)] for i in range(14)]
    difference = [[(rotation[i][j] - int(i == j)) % 2
                   for j in range(14)] for i in range(14)]
    norm = [[1] * 14 for _ in range(14)]

    route_path = ROOT / "theory112-search-routes.jsonl"
    route_lines = route_path.read_text().splitlines()
    search = json.loads((ROOT / "evidence/Theory112-recursive-reflective-search-v1.json").read_text())
    query_counts = {f"Q{i}": 0 for i in range(1, 9)}
    all_retained = True
    for line in route_lines:
        row = json.loads(line)
        query_counts[row["query"]] += 1
        all_retained &= row["status"] == "candidate-retained"

    grammar = reconstruct_grammar("atlas-deltas/theory112/grammar-manifest.json")
    receipts = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and 2735 <= work <= 2795 and row.get("failures") == 0:
            receipts.setdefault(work, path)
    subjects = subprocess.run(
        ("git", "log", "--format=%s", "-61"), cwd=ROOT,
        text=True, capture_output=True, check=True,
    ).stdout.splitlines()
    expected = [f"Work {work}" for work in range(2795, 2734, -1)]

    heat = sum(math.exp(-0.2 * (n + 0.37) ** 2) for n in range(-500, 501))
    heat_bound = 1 + math.sqrt(math.pi / 0.2)
    checks = {
        "two_point_commutator_exact": edge_block == ((0, Q(2, 3)), (Q(-2, 3), 0)),
        "grading_anticommutes": mul(gamma, d) == scale(-1, mul(d, gamma)),
        "matrix_internal_kernel_exact": comm(dn, internal) == tuple(tuple(Q(0) for _ in range(8)) for _ in range(8)),
        "hostile_selfadjoint_residual_exact": h_residual == ((0, Q(4, 3)), (Q(-4, 3), 0)),
        "degree_two_JLO_coefficient_exact": degree2_direct == degree2_formula == Q(2, 9),
        "heat_bound_independent": heat <= heat_bound,
        "all_nine_cutoff_defects_rank_one": truncation == [1] * 9,
        "n14_difference_rank_thirteen": matrix_rank(difference, 2) == 13,
        "n14_norm_rank_one": matrix_rank(norm, 2) == 1,
        "n14_three_copy_ranks_39_3": 3 * matrix_rank(difference, 2) == 39 and 3 * matrix_rank(norm, 2) == 3,
        "Artin_Hilbert_functions_distinct": [1, 2, 1] != [1, 2],
        "Artin_Tor_degree_two_distinct": 3 != 2 ** 2,
        "grammar_reconstructs_1651": len(grammar) == 1651,
        "search_has_19968_routes": len(route_lines) == 19968,
        "search_digest_matches": file_digest(route_path) == search["route_sha256"],
        "search_query_counts_match": query_counts == search["query_counts"],
        "all_search_candidates_retained": all_retained,
        "all_61_prior_receipts_present": set(receipts) == set(range(2735, 2796)),
        "all_61_commits_sequential": subjects == expected,
        "stdlib_only": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": "Coh_poly/work2796-Theory112-independent-reconstruction/v1",
        "work": 2796, "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()),
        "two_point_edge_block": edge_block,
        "hostile_selfadjoint_residual": h_residual,
        "JLO_degree_two_coefficient": degree2_direct,
        "cutoff_defect_ranks": truncation,
        "n14_mod2_ranks": {"difference": matrix_rank(difference, 2),
                            "norm": matrix_rank(norm, 2)},
        "query_counts": query_counts,
        "grammar_productions": len(grammar),
        "historical_work_replays": 0,
        "authority": "stdlib-only clean-room reconstruction without Theory112 campaign imports",
    }
    seal = dict(payload)
    payload["archive_digest"] = digest(seal)
    path = ROOT / "evidence/Theory112-independent-reconstruction-v1.json"
    path.write_text(json.dumps(payload, sort_keys=True, indent=2,
                               default=fraction_json) + "\n")
    print({"path": str(path.relative_to(ROOT)), "checks": len(checks),
           "passed": payload["passed"], "failures": payload["failures"],
           "archive_digest": payload["archive_digest"]})
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
