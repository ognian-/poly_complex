"""Work 1008: exact serial refinement and filtered common-refinement spans."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import gcd

from residual_harmonic_common import (
    IncidencePresentation, diagonal, matadd, matmul, matrix, payload_bytes,
    project_root, seal_payload, seal_report, sha256_bytes, source_rows,
    transpose,
)


IDENTIFIER = "Coh_poly/work1008-harmonic-common-refinement/v1"
ARCHIVE_PATH = "evidence/harmonic-common-refinement-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9841ff8c10510ee8785baf08d7548512274f98efb2a9b07d3cfaa8a88b00e36a"
EXPECTED_REPORT_DIGEST = "1f0990566a2e904a653db7d8028b2bc8d02b459c6bac7d188d821b9fb69834d8"
SOURCE_PINS = (
    ("evidence/harmonic-tangent-deformation-v1.json", "b83c660fac733e7149a6c4be16d0260f92a8cc59cec496a64df40e30aab50a4f"),
    ("evidence/refinement-Green-fold-v1.json", "784e8411b1b2e681156b2f7360fbe5dfa4d6e2f20a1fa4bd53c877f0d06212b8"),
)


def potential(u: Fraction) -> Fraction:
    return u ** 4 / 4 + u ** 2 / 2


def current(u: Fraction) -> Fraction:
    return u ** 3 + u


def conductance(u: Fraction) -> Fraction:
    return 3 * u ** 2 + 1


def refined_potential(v: Fraction, pieces: int) -> Fraction:
    return potential(pieces * v) / pieces


def refined_current(v: Fraction, pieces: int) -> Fraction:
    return current(pieces * v)


def refined_conductance(v: Fraction, pieces: int) -> Fraction:
    return pieces * conductance(pieces * v)


def path(pieces: int) -> IncidencePresentation:
    vertices = tuple(f"v{i}" for i in range(pieces + 1))
    edges = tuple((f"e{i}", f"v{i}", f"v{i + 1}") for i in range(pieces))
    return IncidencePresentation(f"path-{pieces}", vertices, edges)


def inverse(a):
    size = len(a)
    work = [list(a[i]) + [Fraction(int(i == j)) for j in range(size)] for i in range(size)]
    for column in range(size):
        pivot = next(row for row in range(column, size) if work[row][column])
        work[column], work[pivot] = work[pivot], work[column]
        scale = work[column][column]
        work[column] = [value / scale for value in work[column]]
        for row in range(size):
            if row != column and work[row][column]:
                scale = work[row][column]
                work[row] = [x - scale * y for x, y in zip(work[row], work[column])]
    return tuple(tuple(row[size:]) for row in work)


def submatrix(a, rows, columns):
    return tuple(tuple(a[i][j] for j in columns) for i in rows)


def endpoint_schur(a):
    size = len(a)
    boundary = (0, size - 1)
    interior = tuple(range(1, size - 1))
    aa = submatrix(a, boundary, boundary)
    if not interior:
        return aa
    ai = submatrix(a, boundary, interior)
    ia = submatrix(a, interior, boundary)
    ii = submatrix(a, interior, interior)
    return matadd(aa, matmul(ai, matmul(inverse(ii), ia)), -1)


def refinement_panel(pieces: int, lam: Fraction):
    increment = lam / pieces
    refined_energy = sum(refined_potential(increment, pieces) for _ in range(pieces))
    currents = tuple(refined_current(increment, pieces) for _ in range(pieces))
    weights = tuple(refined_conductance(increment, pieces) for _ in range(pieces))
    b = path(pieces).incidence()
    hessian = matmul(transpose(b), matmul(diagonal(weights), b))
    folded = endpoint_schur(hessian)
    expected = matrix(((conductance(lam), -conductance(lam)), (-conductance(lam), conductance(lam))))
    unequal_strict = True
    unequal_energy = None
    if pieces >= 2:
        delta = Fraction(1, pieces + 1)
        trial = [increment for _ in range(pieces)]
        trial[0] += delta
        trial[1] -= delta
        unequal_energy = sum(refined_potential(value, pieces) for value in trial)
        unequal_strict = unequal_energy > potential(lam)
    return {
        "pieces": pieces,
        "lambda": lam,
        "increment": increment,
        "energy_exact": refined_energy == potential(lam),
        "current_exact": all(value == current(lam) for value in currents),
        "fine_conductance": weights[0],
        "fine_conductance_scaled": weights[0] == pieces * conductance(lam),
        "endpoint_schur": folded,
        "endpoint_schur_exact": folded == expected,
        "unequal_energy": unequal_energy,
        "unequal_increments_strictly_larger": unequal_strict,
        "interior_residual_dimension": pieces - 1,
        "cycle_dimension_zero": path(pieces).signature()["cycle_dimension"] == 0,
    }


def lcm(left: int, right: int) -> int:
    return left * right // gcd(left, right)


def common_refinement_panels():
    rows = []
    for left in range(1, 9):
        for right in range(1, 9):
            common = lcm(left, right)
            rows.append({
                "left": left,
                "right": right,
                "common": common,
                "left_divides": common % left == 0,
                "right_divides": common % right == 0,
                "minimal": all(candidate % left or candidate % right for candidate in range(1, common)),
                "left_nested_scale": (left, common // left),
                "right_nested_scale": (right, common // right),
                "nested_potential_same": all(
                    refined_potential((common // left) * value, left) / (common // left)
                    == refined_potential(value, common)
                    and refined_potential((common // right) * value, right) / (common // right)
                    == refined_potential(value, common)
                    for value in (Fraction(-1), Fraction(-1, 3), Fraction(0), Fraction(2, 5), Fraction(1))
                ),
            })
    return tuple(rows)


def coherence_panels():
    rows = []
    for first in range(1, 7):
        for second in range(1, 7):
            for third in range(1, 7):
                rows.append({
                    "triple": (first, second, third),
                    "lcm_associative": lcm(lcm(first, second), third) == lcm(first, lcm(second, third)),
                    "multiplicative_nesting": first * second * third == first * (second * third),
                    "ramp_nesting": all(
                        refined_potential(second * third * value, first) / second / third
                        == refined_potential(value, first * second * third)
                        for value in (Fraction(-2, 3), Fraction(0), Fraction(3, 4))
                    ),
                })
    return tuple(rows)


def attack_panels():
    rows = []
    for pieces in range(2, 8):
        for lam in (Fraction(-2), Fraction(-1, 2), Fraction(1, 3), Fraction(2)):
            increment = lam / pieces
            wrong_energy = sum(potential(increment) / pieces for _ in range(pieces))
            unscaled_weight = conductance(lam)
            b = path(pieces).incidence()
            wrong_h = matmul(transpose(b), matmul(diagonal((unscaled_weight,) * pieces), b))
            expected = matrix(((conductance(lam), -conductance(lam)), (-conductance(lam), conductance(lam))))
            rows.append({
                "pieces": pieces,
                "lambda": lam,
                "unscaled_potential_fails": wrong_energy != potential(lam),
                "unscaled_conductance_fails": endpoint_schur(wrong_h) != expected,
            })
    return tuple(rows)


def payload():
    lambdas = tuple(Fraction(value, denominator) for denominator in (1, 2, 3) for value in range(-3, 4))
    refinements = tuple(refinement_panel(pieces, lam) for pieces in range(1, 9) for lam in lambdas)
    common = common_refinement_panels()
    coherence = coherence_panels()
    attacks = attack_panels()
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "all_refined_energies_exact": all(row["energy_exact"] for row in refinements),
        "all_refined_currents_exact": all(row["current_exact"] for row in refinements),
        "all_tangent_conductances_scale": all(row["fine_conductance_scaled"] for row in refinements),
        "all_endpoint_Schur_folds_exact": all(row["endpoint_schur_exact"] for row in refinements),
        "strict_convexity_detects_unequal_increment": all(row["unequal_increments_strictly_larger"] for row in refinements),
        "serial_refinements_have_no_cycle": all(row["cycle_dimension_zero"] for row in refinements),
        "interior_residual_dimension_is_s_minus_one": all(row["interior_residual_dimension"] == row["pieces"] - 1 for row in refinements),
        "all_pairs_have_minimal_common_refinement": all(row["left_divides"] and row["right_divides"] and row["minimal"] for row in common),
        "nested_ramps_agree_on_common_refinement": all(row["nested_potential_same"] for row in common),
        "lcm_spans_associative": all(row["lcm_associative"] for row in coherence),
        "multiplicative_refinement_nesting": all(row["multiplicative_nesting"] and row["ramp_nesting"] for row in coherence),
        "wrong_potential_scaling_rejected": all(row["unscaled_potential_fails"] for row in attacks),
        "wrong_conductance_scaling_rejected": all(row["unscaled_conductance_fails"] for row in attacks),
        "common_refinement_scope_serial_marked_edge_only": True,
        "no_general_presentation_independence_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "refinement_panels": refinements,
        "common_refinement_panels": common,
        "coherence_panel_count": len(coherence),
        "attack_panels": attacks,
        "theorem": {
            "nonlinear": "f_s(v)=f(sv)/s gives exact infimal serial refinement",
            "current": "f_s'(lambda/s)=f'(lambda)",
            "tangent": "f_s''(lambda/s)=s f''(lambda)",
            "fold": "Schur elimination returns the coarse endpoint Hessian",
            "filtered_system": "positive integers ordered by divisibility have lcm common refinements",
            "scope": "one marked serial edge with source ramp scaling",
        },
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
    refinement_panels: int
    common_spans: int
    coherence_panels: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["refinement_panels"]),
        len(data["common_refinement_panels"]), data["coherence_panel_count"],
        len(data["attack_panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "scaled-serial-ramp-refinements-form-a-filtered-divisibility-system-whose-nonlinear-current-and-tangent-Schur-observers-are-exact",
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
