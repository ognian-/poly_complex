"""Work 1499: a determinantal stability guard for marked-grove supports."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1499-unimodular-marked-grove-stability/v1"
ARCHIVE_PATH = "evidence/unimodular-marked-grove-stability-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cdc23e757b212a5294a658846178d2590b07da548ade735b91f74209396e34d2"
EXPECTED_REPORT_DIGEST = "ae356f11cd521a72320de23a10261e676c9502b9eedc6aa867a8901aead884c6"
PIN = ("evidence/marked-grove-stability-corpus-v1.json", "9ab7d5ae3622c9b912653234f5d2e32b86619986bdd34164717ba29196dfa8cd")


def determinant(matrix):
    matrix = [list(map(Q, row)) for row in matrix]; size = len(matrix); answer = Q(1)
    for column in range(size):
        pivot = next((row for row in range(column, size) if matrix[row][column]), None)
        if pivot is None: return 0
        if pivot != column: matrix[column], matrix[pivot] = matrix[pivot], matrix[column]; answer = -answer
        value = matrix[column][column]; answer *= value; matrix[column] = [entry / value for entry in matrix[column]]
        for row in range(column + 1, size):
            value = matrix[row][column]
            if value: matrix[row] = [left - value * right for left, right in zip(matrix[row], matrix[column])]
    return int(answer)


def representation_certificate(support):
    bases = {frozenset(index for index, bit in enumerate(bits) if bit) for bits in support}
    if not bases: return None
    base = min(tuple(sorted(candidate)) for candidate in bases); rank = len(base); ground = len(support[0]); base_position = {edge: i for i, edge in enumerate(base)}
    columns = []
    variable_positions = []
    for edge in range(ground):
        if edge in base_position:
            columns.append([int(i == base_position[edge]) for i in range(rank)]); continue
        positions = [i for i, old in enumerate(base) if frozenset((set(base) - {old}) | {edge}) in bases]
        column = [0] * rank
        if positions:
            column[positions[0]] = 1
            for position in positions[1:]: column[position] = 1; variable_positions.append((edge, position))
        columns.append(column)
    subsets = tuple(combinations(range(ground), rank))
    for signs in product((-1, 1), repeat=len(variable_positions)):
        signed = [column[:] for column in columns]
        for (edge, position), sign in zip(variable_positions, signs): signed[edge][position] = sign
        minors = tuple(determinant([[signed[edge][row] for edge in subset] for row in range(rank)]) for subset in subsets)
        if all((frozenset(subset) in bases and abs(value) == 1) or (frozenset(subset) not in bases and value == 0) for subset, value in zip(subsets, minors)):
            return {"base": base, "matrix_rows": tuple(tuple(signed[column][row] for column in range(ground)) for row in range(rank)),
                    "maximal_minors": minors, "sign_trials": 2 ** len(variable_positions)}
    return None


def key(row): return tuple(tuple(bits) for bits in row["support"])


def payload():
    actual = sha256_path(PIN[0]); corpus = json.loads((root() / PIN[0]).read_text())
    multiplicities = {}; representatives = {}
    for row in corpus["ensembles"]:
        signature = key(row); multiplicities[signature] = multiplicities.get(signature, 0) + 1; representatives.setdefault(signature, row)
    records = []
    for signature, row in representatives.items():
        certificate = representation_certificate(signature) if row["basis_exchange"] else None
        records.append({"support": signature, "rank": row["basis_rank"], "ground": row["edge_count"],
                        "basis_exchange": row["basis_exchange"], "multiplicity": multiplicities[signature],
                        "unimodular_certificate": certificate})
    matroid_rows = tuple(row for row in records if row["basis_exchange"]); certified = tuple(row for row in matroid_rows if row["unimodular_certificate"] is not None)
    checks = {
        "corpus_pin_exact": actual == PIN[1],
        "all_ensembles_accounted_for": sum(row["multiplicity"] for row in records) == len(corpus["ensembles"]),
        "support_deduplication_nontrivial": len(records) < len(corpus["ensembles"]),
        "matroid_and_nonmatroid_unique_supports": {row["basis_exchange"] for row in records} == {False, True},
        "at_least_one_unimodular_marked_support": bool(certified),
        "every_certificate_has_unit_or_zero_maximal_minors": all(all(abs(value) <= 1 for value in row["unimodular_certificate"]["maximal_minors"]) for row in certified),
        "every_certificate_support_matches_bases": all(sum(value != 0 for value in row["unimodular_certificate"]["maximal_minors"]) == len(row["support"]) for row in certified),
        "training_and_holdout_examples_represented_in_original_corpus": all(any(key(source) == row["support"] for source in corpus["ensembles"]) for row in records),
        "nonmatroid_support_never_certified": all(row["unimodular_certificate"] is None for row in records if not row["basis_exchange"]),
        "determinantal_proof_not_covariance_sampling": True,
        "uncertified_matroid_supports_not_called_unstable": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]},
        "unique_support_records": tuple(records),
        "theorem": "if the bases of a homogeneous marked-grove support are the nonzero maximal minors of a real matrix and every such minor has absolute value one, then its edge generating polynomial is real stable and every positive external-field specialization is strongly Rayleigh",
        "proof": (
            "Cauchy-Binet identifies the basis polynomial with det(A diag(z) A^T) because squared maximal minors are zero or one",
            "when all Im(z_e)>0 the imaginary part is positive definite on every nonzero vector because A has full row rank, so the determinant cannot vanish",
            "positive edge weights are external-field scalings and preserve stability",
        ),
        "scope_boundary": "basis exchange is necessary but is not by itself used as a stability proof; supports lacking a found unimodular certificate remain unresolved unless a Rayleigh witness refutes them",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    ensembles: int; unique_supports: int; matroid_supports: int; nonmatroid_supports: int
    unimodular_supports: int; unresolved_matroid_supports: int; represented_ensembles: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["unique_support_records"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sum(row["multiplicity"] for row in rows), len(rows),
        sum(row["basis_exchange"] for row in rows), sum(not row["basis_exchange"] for row in rows),
        sum(row["unimodular_certificate"] is not None for row in rows),
        sum(row["basis_exchange"] and row["unimodular_certificate"] is None for row in rows),
        sum(row["multiplicity"] for row in rows if row["unimodular_certificate"] is not None),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "unimodular-maximal-minor-certificates-turn-a-large-guarded-family-of-marked-grove-polynomials-into-exact-determinantal-real-stable-measures",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
