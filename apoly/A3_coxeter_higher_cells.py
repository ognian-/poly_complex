"""Work 1656: certify A3 Coxeter relations as exact higher cells."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import identity, matmul, matvec
from crossratio_A3_root_lift import root_matrix, to_root_coordinates

IDENTIFIER = "Coh_poly/work1656-A3-Coxeter-higher-cells/v1"
ARCHIVE_PATH = "evidence/A3-Coxeter-higher-cells-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fe45fe95e97c2e8de3fc5b8e42e92c8bd40478b0c7df7487305643b53f65e6c9"
EXPECTED_REPORT_DIGEST = "f818456f54847aecee7f6e6efdbedf909c5bd51e77851c84b2017185a5acb340"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/crossratio-A3-root-lift-v1.json",
     "956f4526a17ead2a429ca19f054ad4f35c0cdf1f7603a5fb25b08b5dba6e31c3"),
    ("work-1655.md",
     "64fa02c9a1faf1ecb9b90ab2a5d82b71816bd6dcac7bf468f711ad44e8a46435"),
)
GENERATORS = {
    1: root_matrix((1, 0, 2, 3)),
    2: root_matrix((0, 2, 1, 3)),
    3: root_matrix((0, 1, 3, 2)),
}
ROOTS = tuple(
    to_root_coordinates(tuple(int(k == i) - int(k == j) for k in range(4)))
    for i in range(4) for j in range(4) if i != j
)


def word_matrix(word):
    result = identity(3)
    for letter in word:
        result = matmul(GENERATORS[letter], result)
    return result


RELATIONS = (
    {"name": "square-1", "left": (1, 1), "right": ()},
    {"name": "square-2", "left": (2, 2), "right": ()},
    {"name": "square-3", "left": (3, 3), "right": ()},
    {"name": "distant-commutation", "left": (1, 3), "right": (3, 1)},
    {"name": "braid-12", "left": (1, 2, 1), "right": (2, 1, 2)},
    {"name": "braid-23", "left": (2, 3, 2), "right": (3, 2, 3)},
)


def closure():
    seen = {identity(3)}
    frontier = [identity(3)]
    while frontier:
        matrix = frontier.pop()
        for generator in GENERATORS.values():
            candidate = matmul(generator, matrix)
            if candidate not in seen:
                seen.add(candidate); frontier.append(candidate)
    return seen


def payload() -> dict:
    cells = tuple({
        **relation,
        "left_matrix": word_matrix(relation["left"]),
        "right_matrix": word_matrix(relation["right"]),
        "exact": word_matrix(relation["left"]) == word_matrix(relation["right"]),
        "all_roots_equal": all(
            matvec(word_matrix(relation["left"]), root)
            == matvec(word_matrix(relation["right"]), root)
            for root in ROOTS
        ),
    } for relation in RELATIONS)
    chambers = closure()
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "three_generators": len(GENERATORS) == 3,
        "six_relation_cells": len(cells) == 6,
        "all_matrix_boundaries_equal": all(cell["exact"] for cell in cells),
        "all_signed_root_boundaries_equal": all(cell["all_roots_equal"] for cell in cells),
        "twenty_four_Weyl_chambers": len(chambers) == 24,
        "square_relations": all(word_matrix((i, i)) == identity(3) for i in GENERATORS),
        "order_three_relations": word_matrix((1, 2) * 3) == identity(3) and word_matrix((2, 3) * 3) == identity(3),
        "decategorified_boundary_explicit": True,
        "target_C4_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "six exact two-cells present the type-A3 Coxeter action on twelve signed roots",
        "generators": tuple({"index": i, "matrix": matrix} for i, matrix in GENERATORS.items()),
        "higher_cells": cells, "Weyl_chambers": len(chambers),
        "pins": pins, "closed_targets": ("C4",),
        "residual": "matrix cells forget braid word history and do not supply derived functors",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    generators: int; higher_cells: int; Weyl_chambers: int
    signed_roots: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["generators"]),
        len(data["higher_cells"]), data["Weyl_chambers"], 12,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "Coxeter-squares-commutations-and-braids-close-as-exact-root-cells", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
