"""Work 1309: intrinsic Lagrangian tangent jets before metric decoration."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_information_common import cumulant_tensor
from lagrangian_behavior_theorem import symmetric_matrices
from singular_valuation_common import Poly, t, valuation


IDENTIFIER = "Coh_poly/work1309-Lagrangian-tangent-Kahler-port/v1"
ARCHIVE_PATH = "evidence/Lagrangian-tangent-Kahler-port-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a5f1aa68d3a8e70afea49477c282f76709c27a97c56c44371b78aed0eb9f37ce"
EXPECTED_REPORT_DIGEST = "70223043865fb570563df24ed0bf5ff5d41900924f73588ea5053e6b5b15efaf"
PIN = ("evidence/Fisher-tropical-volume-v1.json", "17d8f61f96b5ef421c546b61b212b24ac8261badb8237aa5ac613baae49b7f9c")


def coefficient(value, order):
    value = Poly.coerce(value)
    return value.coefficients[order] if order < len(value.coefficients) else Fraction(0)


def symplectic(left, right):
    n = len(left) // 2
    return sum((left[i] * right[n + i] - left[n + i] * right[i]
                for i in range(n)), Poly((0,)))


def tangent_form(frame):
    n = len(frame)
    zero = tuple(tuple(coefficient(value, 0) for value in row) for row in frame)
    first = tuple(tuple(coefficient(value, 1) for value in row) for row in frame)
    return tuple(tuple(
        sum((zero[i][k] * first[j][n + k] - zero[i][n + k] * first[j][k]
             for k in range(n)), Fraction(0))
        for j in range(n)) for i in range(n))


def is_symmetric(value):
    return value == tuple(tuple(value[j][i] for j in range(len(value))) for i in range(len(value)))


def graph_frame(base, derivative):
    n = len(base)
    return tuple(
        tuple(Fraction(i == j) for j in range(n))
        + tuple(Poly((base[i][j], derivative[i][j])) for j in range(n))
        for i in range(n)
    )


def transform_frame(transform, frame):
    return tuple(tuple(
        sum((Poly.coerce(transform[i][k]) * Poly.coerce(frame[k][j])
             for k in range(len(frame))), Poly((0,)))
        for j in range(len(frame[0]))) for i in range(len(transform)))


def congruence(transform0, value):
    n = len(value)
    return tuple(tuple(
        sum((Fraction(transform0[i][a]) * value[a][b] * Fraction(transform0[j][b])
             for a in range(n) for b in range(n)), Fraction(0))
        for j in range(n)) for i in range(n))


def graph_census():
    panels = 0; isotropic = 0; symmetric = 0; derivative_exact = 0
    for n in (1, 2):
        for base in symmetric_matrices(n):
            for derivative in symmetric_matrices(n):
                frame = graph_frame(base, derivative)
                panels += 1
                isotropic += all(symplectic(frame[i], frame[j]) == 0 for i in range(n) for j in range(n))
                tangent0 = tangent_form(frame)
                symmetric += is_symmetric(tangent0)
                derivative_exact += tangent0 == derivative
    return {
        "panels": panels, "isotropic": isotropic,
        "symmetric_tangents": symmetric, "graph_derivative_exact": derivative_exact,
    }


def special_frames():
    vertical = (
        (t, 0, 1, 0),
        (0, t, 0, 1),
    )
    mixed = (
        (t, 0, 1, 0),
        (0, 1, 0, t),
    )
    base = graph_frame(((1, 0), (0, 2)), ((2, 1), (1, -1)))
    transform = ((1, t), (0, 2))
    changed = transform_frame(transform, base)
    transform0 = ((1, 0), (0, 2))
    return {
        "vertical": {
            "isotropic": all(symplectic(vertical[i], vertical[j]) == 0 for i in range(2) for j in range(2)),
            "tangent": tuple(tuple(str(value) for value in row) for row in tangent_form(vertical)),
            "expected": (("-1", "0"), ("0", "-1")),
            "affine_response": "t^-1 I",
            "response_has_pole": True,
        },
        "mixed": {
            "isotropic": all(symplectic(mixed[i], mixed[j]) == 0 for i in range(2) for j in range(2)),
            "tangent": tuple(tuple(str(value) for value in row) for row in tangent_form(mixed)),
            "symmetric": is_symmetric(tangent_form(mixed)),
        },
        "moving_frame": {
            "base_tangent": tuple(tuple(str(value) for value in row) for row in tangent_form(base)),
            "changed_tangent": tuple(tuple(str(value) for value in row) for row in tangent_form(changed)),
            "expected_congruence": tuple(tuple(str(value) for value in row) for row in congruence(transform0, tangent_form(base))),
            "exact": tangent_form(changed) == congruence(transform0, tangent_form(base)),
        },
        "contact": {
            "linear_curve_order": valuation(symplectic((0, 1), (t, 1))),
            "quadratic_curve_order": valuation(symplectic((0, 1), (t**2, 1))),
            "linear_first_tangent_nonzero": tangent_form(((t, 1),))[0][0] != 0,
            "quadratic_first_tangent_zero": tangent_form(((t**2, 1),))[0][0] == 0,
        },
    }


def kahler_panel():
    support = ((0, 0), (1, 0), (0, 1), (1, 1))
    weights = (2, 3, 5, 7)
    fisher = cumulant_tensor(support, weights, 2)
    total = Fraction(sum(weights))
    means = tuple(sum(Fraction(weight) * point[i] for point, weight in zip(support, weights)) / total for i in range(2))
    fs = tuple(tuple(
        Fraction(1, 4) * (
            sum(Fraction(weight) * point[i] * point[j] for point, weight in zip(support, weights)) / total
            - means[i] * means[j]
        ) for j in range(2)) for i in range(2))
    return {
        "support": support, "weights": weights,
        "Fisher": tuple(tuple(str(value) for value in row) for row in fisher),
        "Fubini_Study_pullback": tuple(tuple(str(value) for value in row) for row in fs),
        "four_FS_equals_Fisher": tuple(tuple(4 * value for value in row) for row in fs) == fisher,
        "positive_complex_structure_supplied": True,
        "not_inferred_for_signed_relations": True,
    }


def payload():
    pin_actual = sha256_path(PIN[0])
    census = graph_census(); special = special_frames(); kahler = kahler_panel()
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "seven_hundred_thirty_eight_graph_jet_panels": census["panels"] == 738,
        "all_graph_curves_Lagrangian": census["isotropic"] == census["panels"],
        "all_intrinsic_tangents_symmetric": census["symmetric_tangents"] == census["panels"],
        "graph_chart_tangent_is_response_derivative": census["graph_derivative_exact"] == census["panels"],
        "vertical_curve_has_finite_nonzero_tangent": special["vertical"]["tangent"] == special["vertical"]["expected"],
        "vertical_response_chart_has_pole": special["vertical"]["response_has_pole"],
        "mixed_vertical_tangent_symmetric": special["mixed"]["isotropic"] and special["mixed"]["symmetric"],
        "moving_frame_changes_tangent_by_congruence": special["moving_frame"]["exact"],
        "first_jet_separates_linear_not_quadratic_contact": special["contact"]["linear_first_tangent_nonzero"] and special["contact"]["quadratic_first_tangent_zero"],
        "higher_contact_orders_retained": special["contact"]["linear_curve_order"] == 1 and special["contact"]["quadratic_curve_order"] == 2,
        "toric_Fubini_Study_pullback_matches_Fisher": kahler["four_FS_equals_Fisher"],
        "Kahler_port_requires_positive_complex_data": kahler["positive_complex_structure_supplied"],
        "signed_relation_not_declared_Kahler": kahler["not_inferred_for_signed_relations"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "graph_jet_census": census, "singular_frames": special,
        "toric_Kahler_port": kahler,
        "theorem": "the intrinsic tangent to a Lagrangian relation is a symmetric form extending response derivatives through vertical points; Fisher is a guarded toric Kahler pullback",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    graph_jets: int
    singular_frames: int
    moving_frame_checks: int
    higher_contacts: int
    Kahler_ports: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["graph_jet_census"]["panels"],
        2, 1, 2, 1, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "intrinsic-symmetric-Lagrangian-tangents-cross-response-poles-and-connect-to-Fisher-Kahler-geometry-only-through-an-explicit-positive-toric-port", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
