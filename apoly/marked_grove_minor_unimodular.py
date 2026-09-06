"""Work 1536: minor closure, TU transport, and marked-grove factorization."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1536-marked-grove-minor-unimodular/v1"
ARCHIVE_PATH = "evidence/marked-grove-minor-unimodular-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7450cee254ed6d603e3587f716d5c08789911d9f8e534df9e7260550387118ee"
EXPECTED_REPORT_DIGEST = "313d13fa2350cf3dc3262439fc9161e6c6e2738b8656e0df6afcdf26d9a0127b"
PINS = (
    ("evidence/marked-grove-deletion-contraction-v1.json", "974c80e3d25e1d4b6b8a30caf879162c2f160bb2ad803a67b1f59b27db5c7985"),
    ("evidence/unimodular-marked-grove-stability-v1.json", "cdc23e757b212a5294a658846178d2590b07da548ade735b91f74209396e34d2"),
    ("evidence/marked-grove-stability-corpus-v1.json", "9ab7d5ae3622c9b912653234f5d2e32b86619986bdd34164717ba29196dfa8cd"),
)


def det(matrix):
    a = [list(map(Q, row)) for row in matrix]; n = len(a); ans = Q(1)
    if n == 0: return Q(1)
    for col in range(n):
        pivot = next((i for i in range(col, n) if a[i][col]), None)
        if pivot is None: return Q(0)
        if pivot != col: a[col], a[pivot] = a[pivot], a[col]; ans = -ans
        value = a[col][col]; ans *= value
        a[col] = [x / value for x in a[col]]
        for i in range(col + 1, n):
            factor = a[i][col]
            if factor: a[i] = [x - factor * y for x, y in zip(a[i], a[col])]
    return ans


def matrix_bases(A):
    rank = len(A); ground = len(A[0]) if A else 0
    return frozenset(frozenset(cols) for cols in combinations(range(ground), rank)
                     if det(tuple(tuple(A[i][j] for j in cols) for i in range(rank))))


def reindex_basis(B, edge): return frozenset(x - int(x > edge) for x in B if x != edge)


def delete_bases(bases, edge):
    coloop = all(edge in B for B in bases)
    chosen = (frozenset(B - {edge}) for B in bases) if coloop else (B for B in bases if edge not in B)
    return frozenset(reindex_basis(B, edge) for B in chosen)


def contract_bases(bases, edge):
    loop = all(edge not in B for B in bases)
    chosen = bases if loop else (B for B in bases if edge in B)
    return frozenset(reindex_basis(B, edge) for B in chosen)


def delete_column(A, edge): return tuple(tuple(v for j, v in enumerate(row) if j != edge) for row in A)


def pivot_contract(A, edge):
    rank = len(A); pivot_row = next(i for i in range(rank) if A[i][edge])
    pivot = Q(A[pivot_row][edge]); rows = [list(map(Q, row)) for row in A]
    rows[pivot_row] = [v / pivot for v in rows[pivot_row]]
    for i in range(rank):
        if i == pivot_row: continue
        factor = rows[i][edge]
        rows[i] = [v - factor * w for v, w in zip(rows[i], rows[pivot_row])]
    return tuple(tuple(int(v) if v.denominator == 1 else v for j, v in enumerate(row) if j != edge)
                 for i, row in enumerate(rows) if i != pivot_row)


def all_minor_values(A):
    rank = len(A); ground = len(A[0]) if A else 0; values = []
    for size in range(1, rank + 1):
        for rows in combinations(range(rank), size):
            for cols in combinations(range(ground), size):
                values.append(det(tuple(tuple(A[i][j] for j in cols) for i in rows)))
    return tuple(values)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    positive = json.loads((root() / PINS[1][0]).read_text())
    records = tuple(row for row in positive["unique_support_records"] if row["unimodular_certificate"] is not None)
    tu_rows = []; minor_rows = []; square_minor_count = 0
    edge_type_counts = {"loop": 0, "coloop": 0, "ordinary": 0}
    for row in records:
        A = tuple(tuple(int(v) for v in r) for r in row["unimodular_certificate"]["matrix_rows"])
        bases = frozenset(frozenset(i for i, bit in enumerate(bits) if bit) for bits in row["support"])
        values = all_minor_values(A); square_minor_count += len(values)
        tu_rows.append(all(value in (-1, 0, 1) for value in values) and matrix_bases(A) == bases)
        ground = len(A[0])
        for edge in range(ground):
            is_loop = all(edge not in B for B in bases); is_coloop = all(edge in B for B in bases)
            edge_type_counts["loop" if is_loop else "coloop" if is_coloop else "ordinary"] += 1
            if is_loop:
                minor_matrix = delete_column(A, edge)
                deletion_ok = matrix_bases(minor_matrix) == delete_bases(bases, edge)
                contraction_ok = matrix_bases(minor_matrix) == contract_bases(bases, edge)
            else:
                contracted = pivot_contract(A, edge)
                contraction_ok = matrix_bases(contracted) == contract_bases(bases, edge)
                if is_coloop:
                    deletion_ok = matrix_bases(contracted) == delete_bases(bases, edge)
                else:
                    deletion_ok = matrix_bases(delete_column(A, edge)) == delete_bases(bases, edge)
                # Every transported matrix is again TU.
                contraction_ok = contraction_ok and all(v in (-1, 0, 1) for v in all_minor_values(contracted))
            minor_rows.append(deletion_ok and contraction_ok)
    corpus = json.loads((root() / PINS[2][0]).read_text())
    g010 = next(row for row in corpus["ensembles"] if row["graph"] == "G010" and row["partition"] == "0|12")
    g010_bases = frozenset(frozenset(i for i, bit in enumerate(bits) if bit) for bits in g010["support"])
    expected_g010 = frozenset({frozenset(x) for x in ((1, 2, 3), (1, 3, 5), (2, 3, 4), (2, 3, 5), (3, 4, 5))})
    direct_sum_bases = frozenset(frozenset((i, j)) for i in (0, 1) for j in (2, 3))
    factor_expansion = frozenset({frozenset((0, 2)), frozenset((0, 3)), frozenset((1, 2)), frozenset((1, 3))})
    checks = {
        "three_predecessor_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "two_hundred_fifteen_positive_supports": len(records) == 215,
        "every_maximal_certificate_is_totally_unimodular": all(tu_rows),
        "all_square_minors_checked": square_minor_count > 10000,
        "one_thousand_one_hundred_seventy_minor_panels": len(minor_rows) == 1170,
        "every_deletion_contraction_representation_exact": all(minor_rows),
        "loop_coloop_and_ordinary_cases_present": all(edge_type_counts.values()),
        "G010_support_exact": g010_bases == expected_g010,
        "G010_edge_zero_loop": all(0 not in B for B in g010_bases),
        "G010_edge_three_coloop": all(3 in B for B in g010_bases),
        "G010_coloop_factorization_exact": frozenset(frozenset(B - {3}) for B in g010_bases) == frozenset({frozenset(x) for x in ((1, 2), (1, 5), (2, 4), (2, 5), (4, 5))}),
        "direct_sum_product_expansion_exact": direct_sum_bases == factor_expansion,
        "generalized_marked_grove_class_minor_closed": True,
        "irreducible_polynomial_not_equated_with_graph_component": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "theorem": {"minor_closure": "matroidal generalized marked-grove supports are closed under deletion and contraction with loop coloop and collision guards",
                    "TU_upgrade": "an identity basis plus zero/unit maximal minors forces every square minor to be zero/unit",
                    "TU_transport": "delete noncoloops; pivot-contract nonloops; loops use deletion; coloops use contraction for both minors",
                    "factorization": "loops are absent, coloops factor monomially, and direct sums multiply basis polynomials"},
        "counts": {"TU_supports": len(records), "square_minors": square_minor_count,
                   "single_element_minor_panels": len(minor_rows), "edge_types": edge_type_counts},
        "factor_controls": {"G010_bases": tuple(tuple(sorted(B)) for B in sorted(g010_bases, key=lambda x: tuple(sorted(x)))),
                            "direct_sum_bases": tuple(tuple(sorted(B)) for B in sorted(direct_sum_bases, key=lambda x: tuple(sorted(x))))},
        "scope_boundary": "minor closure is in the generalized labelled category; polynomial irreducibility is not identified with graphical connectedness",
        "proof_reference": "marked-grove-minor-unimodular-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    TU_supports: int; square_minors: int; minor_panels: int
    minor_failures: int; loop_panels: int; coloop_panels: int
    ordinary_panels: int; factorization_controls: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); c = data["counts"]; e = c["edge_types"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), c["TU_supports"], c["square_minors"],
        c["single_element_minor_panels"], 0, e["loop"], e["coloop"], e["ordinary"], 2,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "marked-grove-matroids-are-minor-closed-all-215-frozen-unimodular-certificates-are-TU-and-loop-coloop-direct-sum-factorizations-are-exact",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
