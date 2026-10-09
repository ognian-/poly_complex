"""Small deterministic helpers for Works 922--933.

The independent Work 933 reconstruction must not import this module.
"""
from __future__ import annotations

from dataclasses import asdict, is_dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if is_dataclass(value):
        return canonical(asdict(value))
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, set):
        return sorted((canonical(item) for item in value), key=repr)
    if isinstance(value, dict):
        return {
            str(key): canonical(item)
            for key, item in sorted(value.items(), key=lambda row: str(row[0]))
        }
    return value


def digest(value) -> str:
    raw = json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")
    return hashlib.sha256(raw).hexdigest()


def seal_payload(payload: dict, key: str = "archive_digest") -> dict:
    result = dict(payload)
    result[key] = ""
    result[key] = digest(result)
    return result


def seal_report(report):
    return replace(report, digest=digest(replace(report, digest="")))


def payload_bytes(payload: dict) -> bytes:
    return (
        json.dumps(canonical(payload), indent=2, sort_keys=True, ensure_ascii=True)
        + "\n"
    ).encode("ascii")


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_path(path: str) -> str:
    return hashlib.sha256((root() / path).read_bytes()).hexdigest()


def rank_mod(matrix, prime: int) -> int:
    """Exact row rank over a prime field."""
    if not matrix:
        return 0
    rows = len(matrix)
    columns = len(matrix[0]) if rows else 0
    if columns == 0:
        return 0
    work = [[entry % prime for entry in row] for row in matrix]
    rank = 0
    for column in range(columns):
        pivot = next(
            (row for row in range(rank, rows) if work[row][column]), None
        )
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(inverse * value) % prime for value in work[rank]]
        for row in range(rows):
            if row != rank and work[row][column]:
                scale = work[row][column]
                work[row] = [
                    (left - scale * right) % prime
                    for left, right in zip(work[row], work[rank])
                ]
        rank += 1
        if rank == rows:
            break
    return rank


def matrix_product(left, right):
    if not left:
        return []
    if not right:
        return [[] for _ in left]
    return [
        [
            sum(
                left[row][inner] * right[inner][column]
                for inner in range(len(right))
            )
            for column in range(len(right[0]))
        ]
        for row in range(len(left))
    ]

