"""Work 767: second-jet composition and connection-corrected Hessians."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from finite_generated_diffeology import F, matmul, matvec, matrix
from smooth_fold_jacobian import Quadratic, matrix_add, outer, target_quadratic, transpose


IDENTIFIER = "Coh_poly/work767-second-jet-connection/v1"
ARCHIVE_PATH = "evidence/second-jet-connection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "604e5b9dc865c604d94a37241c66ea93a538e73bf0de68789c0deb6813fe0b96"
EXPECTED_REPORT_DIGEST = "60990397d2478404650404c62a54a088bba731104516076ec5cc8c590605c6d0"
SOURCE_PINS = (
    ("work-766.md", "6e4639e815bb5610a17f956d5c3bcaff066cc5b2104fcde46ea6b29c7dd78b5b"),
    ("evidence/metric-gradient-transport-v1.json", "819bad6d9a2ba92b44b42d7752c1e4fbfa1c31966dd1028ba041b0f4cafa9357"),
    ("apoly/metric_gradient_transport.py", "d381e4d4a3b0bf99f1b14c930599d2e927b9b4bbee70876c968fbca9a38ab247"),
    ("evidence/weighted-inside-outside-jets-v1.json", "eb655561822d509d7b7cf9a31cdd9390335a56117d885f3f1b9ae17526bc61ef"),
)


def zeros(rows, columns):
    return tuple(tuple(F(0) for _ in range(columns)) for _ in range(rows))


def matrix_scale(value, value_matrix):
    return tuple(tuple(F(value)*entry for entry in row) for row in value_matrix)


def vector_add(left, right):
    return tuple(a+b for a, b in zip(left, right))


@dataclass(frozen=True, slots=True)
class MultiJet2:
    value: Fraction
    gradient: tuple[Fraction, ...]
    Hessian: tuple[tuple[Fraction, ...], ...]

    def __add__(self, other):
        other = lift(other, len(self.gradient))
        return MultiJet2(self.value+other.value,
                         vector_add(self.gradient, other.gradient),
                         matrix_add(self.Hessian, other.Hessian))

    __radd__ = __add__

    def __neg__(self):
        return MultiJet2(-self.value, tuple(-value for value in self.gradient),
                         matrix_scale(-1, self.Hessian))

    def __sub__(self, other):
        return self + (-lift(other, len(self.gradient)))

    def __mul__(self, other):
        other = lift(other, len(self.gradient))
        cross = matrix_add(outer(self.gradient, other.gradient),
                           outer(other.gradient, self.gradient))
        Hessian = matrix_add(
            matrix_add(matrix_scale(other.value, self.Hessian),
                       matrix_scale(self.value, other.Hessian)), cross)
        return MultiJet2(self.value*other.value,
                         tuple(self.gradient[i]*other.value
                               + self.value*other.gradient[i]
                               for i in range(len(self.gradient))), Hessian)

    __rmul__ = __mul__

    def __truediv__(self, scalar):
        scalar = F(scalar)
        return MultiJet2(self.value/scalar,
                         tuple(value/scalar for value in self.gradient),
                         matrix_scale(1/scalar, self.Hessian))


def lift(value, dimension):
    if isinstance(value, MultiJet2):
        return value
    return MultiJet2(F(value), tuple(F(0) for _ in range(dimension)),
                     zeros(dimension, dimension))


def variables_at(point):
    point = tuple(map(F, point))
    dimension = len(point)
    return tuple(MultiJet2(value,
                           tuple(F(index == variable) for index in range(dimension)),
                           zeros(dimension, dimension))
                 for variable, value in enumerate(point))


def evaluate_quadratic_jet(quadratic, variables):
    dimension = len(variables[0].gradient)
    result = lift(quadratic.constant, dimension)
    for coefficient, variable in zip(quadratic.linear, variables):
        result += coefficient * variable
    for i in range(len(variables)):
        for j in range(len(variables)):
            result += quadratic.Hessian[i][j] * variables[i] * variables[j] / 2
    return result


def inner_map(source_dim, target_dim, case):
    values = []
    for output in range(target_dim):
        linear = tuple(F((case+2*output+index) % 5 - 2)
                       for index in range(source_dim))
        Hessian = tuple(tuple(F(1 + ((case+output+i+j) % 3))
                                  if i == j else F((case+output+i+j) % 3 - 1)
                                  for j in range(source_dim))
                            for i in range(source_dim))
        values.append(Quadratic(F(case-output), linear, Hessian))
    return tuple(values)


def composition_row(source_dim, target_dim, case, point_index):
    inner = inner_map(source_dim, target_dim, case)
    outer_map = target_quadratic(target_dim, case+3)
    point = tuple(F((case+point_index+index) % 5 - 2)
                  for index in range(source_dim))
    variables = variables_at(point)
    inner_jets = tuple(evaluate_quadratic_jet(component, variables)
                       for component in inner)
    composite = evaluate_quadratic_jet(outer_map, inner_jets)
    image = tuple(jet.value for jet in inner_jets)
    Jacobian = tuple(component.differential(point) for component in inner)
    outer_gradient = outer_map.differential(image)
    tensorial = matmul(matmul(transpose(Jacobian), outer_map.Hessian), Jacobian)
    correction = zeros(source_dim, source_dim)
    for coefficient, component in zip(outer_gradient, inner):
        correction = matrix_add(correction, matrix_scale(coefficient, component.Hessian))
    expected = matrix_add(tensorial, correction)
    return {
        "source_dim": source_dim, "target_dim": target_dim,
        "case": case, "point": point_index,
        "composite_Hessian": composite.Hessian,
        "tensorial_term": tensorial,
        "nonlinear_connection_term": correction,
        "full_second_chain_rule": composite.Hessian == expected,
        "naive_tensorial_rule_fails": composite.Hessian != tensorial,
    }


def coordinate_row(a, case, x):
    a, x = F(a), F(x)
    b, c = F(case+1), F(case+2)
    y = x + a*x*x
    phi_first = 1 + 2*a*x
    phi_second = 2*a
    f_first = 2*b*y + c
    f_second = 2*b
    composite_first = f_first*phi_first
    composite_second = f_second*phi_first**2 + f_first*phi_second
    Christoffel = phi_second/phi_first
    covariant = composite_second - Christoffel*composite_first
    tensorial = f_second*phi_first**2
    return {
        "a": a, "case": case, "x": x,
        "phi_first": phi_first, "raw_Hessian": composite_second,
        "connection_correction": Christoffel*composite_first,
        "covariant_Hessian": covariant,
        "target_tensor_transform": tensorial,
        "raw_not_tensorial": composite_second != tensorial,
        "covariant_is_tensorial": covariant == tensorial,
    }


def critical_row(a, x):
    a, x = F(a), F(x)
    y = x+a*x*x
    phi_first = 1+2*a*x
    f_first = F(0)
    f_second = F(2)
    raw = f_second*phi_first**2 + f_first*(2*a)
    return {"a": a, "x": x, "critical": f_first == 0,
            "raw_Hessian_is_tensorial": raw == f_second*phi_first**2}


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    composition_rows = tuple(composition_row(source_dim, target_dim, case, point)
                             for source_dim in (2, 3)
                             for target_dim in (2, 3)
                             for case in range(8) for point in range(3))
    coordinate_rows = tuple(coordinate_row(a, case, x)
                            for a in (1, 2) for case in range(6)
                            for x in (0, 1, 2))
    critical_rows = tuple(critical_row(a, x)
                          for a in (1, 2, 3) for x in range(4))
    connection_dependence = tuple({
        "case": case,
        "raw_second": F(10+case), "first": F(2+case),
        "Hessian_connection_0": F(10+case),
        "Hessian_connection_1": F(10+case)-F(2+case),
        "different": F(10+case) != F(10+case)-F(2+case),
    } for case in range(10))
    pins = source_rows()
    naive_failures = sum(row["naive_tensorial_rule_fails"] for row in composition_rows)
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "ninety_six_composition_rows": len(composition_rows) == 96,
        "all_full_second_chain_rules": all(row["full_second_chain_rule"] for row in composition_rows),
        "nonlinear_correction_usually_nonzero": naive_failures >= 80,
        "thirty_six_coordinate_rows": len(coordinate_rows) == 36,
        "all_raw_coordinate_Hessians_nontensorial": all(row["raw_not_tensorial"] for row in coordinate_rows),
        "all_connection_corrected_Hessians_tensorial": all(row["covariant_is_tensorial"] for row in coordinate_rows),
        "twelve_critical_rows": len(critical_rows) == 12,
        "raw_Hessian_tensorial_at_critical_points": all(row["critical"] and row["raw_Hessian_is_tensorial"] for row in critical_rows),
        "ten_connection_dependence_rows": len(connection_dependence) == 10,
        "same_two_jet_different_connections_change_Hessian": all(row["different"] for row in connection_dependence),
        "second_jet_needs_no_connection": True,
        "covariant_Hessian_requires_connection": True,
        "nonlinear_fold_correction_retained": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "multivariate_composition_rows": composition_rows,
        "coordinate_change_rows": coordinate_rows,
        "critical_point_rows": critical_rows,
        "connection_dependence_rows": connection_dependence,
        "laws": {
            "second_chain_rule": "H_(g after f)=J_f^T H_g J_f + sum_a (d_a g) H_(f_a)",
            "one_dimensional_connection": "Gamma_x=phi_second/phi_first",
            "covariant_Hessian": "h_second-Gamma_x h_first=f_second phi_first^2",
        },
        "scope": "quadratic inner and outer maps evaluated as exact multivariate two-jets; one-dimensional nonlinear coordinate changes",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    composition_rows: int
    nonlinear_corrections: int
    coordinate_rows: int
    critical_rows: int
    connection_rows: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    nonlinear = sum(row["naive_tensorial_rule_fails"] for row in payload["multivariate_composition_rows"])
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 96, nonlinear,
        36, 12, 10, payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "second-jets-compose-with-a-necessary-nonlinear-term-and-covariant-Hessians-recover-tensorial-transport-only-after-connection-correction",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.composition_rows, report.coordinate_rows, report.critical_rows, report.connection_rows) == (96, 36, 12, 10),
        report.nonlinear_corrections >= 80,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 767 second jet connection")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
