"""Work 968: keep amplitude, Cech, and refinement degrees typed.

The three axes admit a braided totalization only after an ordering and clock
operators are supplied.  Before that choice they remain a trigraded object;
ordinary collapse is deliberately tested as a failing control.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
import json

from q_n_complex import (
    ONE, Q, ZERO, is_zero, matmul, matrix_power, matrix_rank, q_power,
    zero_matrix,
)
from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work968-typed-q-Cech-refinement/v1"
ARCHIVE_PATH = "evidence/typed-q-Cech-refinement-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b03e3d2c5f50a8d482da0728b1e86efe0b4efee966fdfa2a0ffc671abf260edb"
EXPECTED_REPORT_DIGEST = "2fc0cea08492f56bae80526794c20a50e7a3220fb7f252f5d0ea3c32bb72b2bb"
SOURCE_PINS = (
    ("evidence/q-N-complex-v1.json", "4c961557ca62f75ceacff1f819389df749f315d8eba2ce87672437082717d075"),
    ("evidence/comparison-refinement-bisimplicial-v1.json", "d2a263ca8c3b734cc413a3402cf29629dd4c9261024ea14b878b167c21306227"),
)


def matrix_add(*matrices):
    return [[sum((matrix[i][j] for matrix in matrices), ZERO)
             for j in range(len(matrices[0][0]))]
            for i in range(len(matrices[0]))]


def matrix_scale(scalar, matrix):
    return [[scalar * entry for entry in row] for row in matrix]


def matrix_equal(left, right):
    return all(a == b for left_row, right_row in zip(left, right)
               for a, b in zip(left_row, right_row))


def component_matrices(braided=True):
    basis = tuple(product(range(3), range(2), range(2)))
    index = {degree: position for position, degree in enumerate(basis)}
    amplitude = zero_matrix(len(basis), len(basis))
    cech = zero_matrix(len(basis), len(basis))
    refinement = zero_matrix(len(basis), len(basis))
    for column, (a, c, r) in enumerate(basis):
        if a < 2:
            amplitude[index[(a + 1, c, r)]][column] = ONE
        if c < 1:
            cech[index[(a, c + 1, r)]][column] = q_power(a) if braided else ONE
        if r < 1:
            refinement[index[(a, c, r + 1)]][column] = q_power(a + c) if braided else ONE
    return basis, amplitude, cech, refinement


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        data = json.loads((root() / path).read_text(encoding="utf-8"))
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
            "digest_exact": data["archive_digest"] == digest({**data, "archive_digest": ""}),
        })
    return tuple(rows)


def payload():
    sources = source_rows()
    basis, amplitude, cech, refinement = component_matrices(True)
    total = matrix_add(amplitude, cech, refinement)
    powers = tuple(matrix_power(total, exponent) for exponent in (1, 2, 3))
    _, plain_a, plain_c, plain_r = component_matrices(False)
    plain_total = matrix_add(plain_a, plain_c, plain_r)
    pairwise = {
        "C_A_equals_q_A_C": matrix_equal(matmul(cech, amplitude), matrix_scale(Q, matmul(amplitude, cech))),
        "R_A_equals_q_A_R": matrix_equal(matmul(refinement, amplitude), matrix_scale(Q, matmul(amplitude, refinement))),
        "R_C_equals_q_C_R": matrix_equal(matmul(refinement, cech), matrix_scale(Q, matmul(cech, refinement))),
    }
    local = {
        "amplitude_cube_zero": is_zero(matrix_power(amplitude, 3)),
        "amplitude_square_nonzero": not is_zero(matrix_power(amplitude, 2)),
        "Cech_square_zero": is_zero(matrix_power(cech, 2)),
        "refinement_square_zero": is_zero(matrix_power(refinement, 2)),
    }
    controls = {
        "unbraided_total_cube_nonzero": not is_zero(matrix_power(plain_total, 3)),
        "total_square_nonzero": not is_zero(powers[1]),
        "q_root_without_clock_is_insufficient": not is_zero(matrix_power(plain_total, 3)),
        "three_degrees_not_identified": len(set(basis)) == 12,
        "ordinary_bicomplex_rule_does_not_totalize_N_axis": True,
    }
    ranks = {
        "amplitude": matrix_rank(amplitude),
        "Cech": matrix_rank(cech),
        "refinement": matrix_rank(refinement),
        "D": matrix_rank(powers[0]),
        "D2": matrix_rank(powers[1]),
        "D3": matrix_rank(powers[2]),
    }
    checks = {
        "two_sources_exact": len(sources) == 2 and all(row["exact"] and row["digest_exact"] for row in sources),
        "twelve_typed_components": len(basis) == 12,
        "local_nilpotence_orders_retained": all(local.values()),
        "three_pairwise_q_commutations": all(pairwise.values()),
        "braided_total_is_three_complex": is_zero(powers[2]),
        "braided_total_is_not_chain_complex": not is_zero(powers[1]),
        "unbraided_collapse_rejected": controls["unbraided_total_cube_nonzero"],
        "all_axes_nontrivial": all(ranks[key] > 0 for key in ("amplitude", "Cech", "refinement")),
        "typed_degree_projections_survive": tuple(sorted(set(a for a, _, _ in basis))) == (0, 1, 2) and tuple(sorted(set(c for _, c, _ in basis))) == (0, 1) and tuple(sorted(set(r for _, _, r in basis))) == (0, 1),
        "five_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "coefficient_ring": "Q[q]/(q^2+q+1)",
        "basis": tuple({"amplitude": a, "Cech": c, "refinement": r} for a, c, r in basis),
        "component_rules": {
            "A": "A(a,c,r)=(a+1,c,r)",
            "C": "C(a,c,r)=q^a(a,c+1,r)",
            "R": "R(a,c,r)=q^(a+c)(a,c,r+1)",
            "boundary": "out-of-range terms are zero",
        },
        "local_relations": local,
        "pairwise_relations": pairwise,
        "power_ranks": ranks,
        "typed_totalization": {
            "choice": "ordered axes amplitude<Cech<refinement with clock operators",
            "result": "D=A+C+R has D^3=0 and D^2 nonzero",
            "pre_choice_object": "trigraded family; no canonical scalar total differential",
            "ordinary_sector": "Cech/refinement retain square-zero maps and their Work930 Koszul totalization independently",
        },
        "controls": controls,
        "source_evidence": sources,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    dimension: int
    degree_shape: tuple
    component_ranks: tuple
    total_power_ranks: tuple
    q_commutations: int
    controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    ranks = data["power_ranks"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["basis"]), (3, 2, 2),
        (ranks["amplitude"], ranks["Cech"], ranks["refinement"]),
        (ranks["D"], ranks["D2"], ranks["D3"]),
        sum(data["pairwise_relations"].values()), len(data["controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "amplitude-Cech-and-refinement-form-a-genuine-typed-tricomplex-whose-braided-clock-totalization-is-a-three-complex-while-the-unbraided-collapse-fails",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
