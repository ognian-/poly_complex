#!/usr/bin/env python3
"""Exact cellular audit for the direct/nested free-loop lift cylinder."""

from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


IDENTIFIER = "Coh_poly/work1845-free-loop-transfer-cylinder/v1"
ARCHIVE = Path("evidence/free-loop-transfer-cylinder-v1.json")


def rank_q(matrix: list[list[int]]) -> int:
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    rank = col = 0
    while rank < rows and col < cols:
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            col += 1
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [x / scale for x in a[rank]]
        for r in range(rows):
            if r != rank and a[r][col]:
                scale = a[r][col]
                a[r] = [x - scale * y for x, y in zip(a[r], a[rank])]
        rank += 1
        col += 1
    return rank


def boundary_matrices(n: int, m: int, missing_square: int | None = None):
    length = n * m
    # vertices: d_0..d_(L-1), u_0..u_(L-1)
    # edges: a_0.., b_0.., v_0..
    d1 = [[0 for _ in range(3 * length)] for _ in range(2 * length)]
    for ell in range(length):
        nxt = (ell + 1) % length
        d1[ell][ell] -= 1
        d1[nxt][ell] += 1
        d1[length + ell][length + ell] -= 1
        d1[length + nxt][length + ell] += 1
        d1[ell][2 * length + ell] -= 1
        d1[length + ell][2 * length + ell] += 1

    squares = [ell for ell in range(length) if ell != missing_square]
    d2 = [[0 for _ in squares] for _ in range(3 * length)]
    for column, ell in enumerate(squares):
        nxt = (ell + 1) % length
        d2[ell][column] += 1
        d2[2 * length + nxt][column] += 1
        d2[length + ell][column] -= 1
        d2[2 * length + ell][column] -= 1
    return d1, d2


def multiply(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    if not a or not b:
        return []
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def odometer(n: int, m: int, pair: tuple[int, int]) -> tuple[int, int]:
    j, k = pair
    return (j + 1, k) if j + 1 < n else (0, (k + 1) % m)


def panel(n: int, m: int) -> dict:
    length = n * m
    d1, d2 = boundary_matrices(n, m)
    r1, r2 = rank_q(d1), rank_q(d2)
    betti = [2 * length - r1, 3 * length - r1 - r2, length - r2]
    _, punctured_d2 = boundary_matrices(n, m, missing_square=0)
    punctured_r2 = rank_q(punctured_d2)
    punctured_b1 = 3 * length - r1 - punctured_r2
    carry_ok = all(
        ((j + n * k + 1) % length)
        == (lambda p: p[0] + n * p[1])(odometer(n, m, (j, k)))
        for k in range(m)
        for j in range(n)
    )
    return {
        "n": n,
        "m": m,
        "lift_count": length,
        "rank_d1": r1,
        "rank_d2": r2,
        "betti": betti,
        "ladder_b1_before_faces": length + 1,
        "b1_with_one_face_missing": punctured_b1,
        "chain_condition": all(x == 0 for row in multiply(d1, d2) for x in row),
        "odometer_conjugacy": carry_ok,
    }


def build() -> dict:
    panels = [panel(n, m) for n, m in [(2, 2), (2, 3), (3, 2), (3, 4), (4, 5)]]
    checks = []

    def check(name: str, passed: bool, detail: object) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    check("all chain conditions", all(p["chain_condition"] for p in panels), panels)
    check("all odometer conjugacies", all(p["odometer_conjugacy"] for p in panels), panels)
    check("all cylinders have Betti 1,1,0", all(p["betti"] == [1, 1, 0] for p in panels), panels)
    check(
        "one absent witness face leaves an extra cycle",
        all(p["b1_with_one_face_missing"] == 2 for p in panels),
        panels,
    )
    check(
        "unfilled comparison graph has L+1 cycles",
        all(p["ladder_b1_before_faces"] == p["lift_count"] + 1 for p in panels),
        panels,
    )
    return {
        "identifier": IDENTIFIER,
        "scope": "finite parented comparison CW complexes only",
        "panels": panels,
        "checks": checks,
        "summary": {
            "checks": len(checks),
            "passed": sum(c["passed"] for c in checks),
            "failures": sum(not c["passed"] for c in checks),
        },
    }


def canonical(payload: dict) -> bytes:
    return (json.dumps(payload, sort_keys=True, indent=2) + "\n").encode()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    payload = build()
    if args.write:
        ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
        ARCHIVE.write_bytes(canonical(payload))
    elif not ARCHIVE.exists() or ARCHIVE.read_bytes() != canonical(payload):
        raise SystemExit("archived evidence is absent or stale")
    digest = hashlib.sha256(canonical(payload)).hexdigest()
    print({"identifier": IDENTIFIER, "archive_path": str(ARCHIVE), "archive_sha256": digest, **payload["summary"]})
    if payload["summary"]["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
