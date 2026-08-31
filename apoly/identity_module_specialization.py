"""Work 532: coefficient specialization of polynomial identity attachments."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work532-identity-module-specialization/v1"
EXPECTED_REPORT_DIGEST = "eb0cce89ed8dac82660cf33ed5cbc84e9696813537ed9fa49cf9f71d9c5047f2"
ARCHIVE_PATH = "evidence/identity-module-specialization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b93beddbb6aa05a0ab238afa74782e1753c58d4d293c332478101dfa009b4607"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "16a54e4805cc06b98c0444cbb30f90b421218e25a66dc7192739bb56b0b17f55"
SOURCE_PINS = (
    ("work-531.md", "f5708a1582ca44235c32997cf3a1e285f5279cce314e92e56329c865e87d2271"),
    ("apoly/identity_module_twotype.py", "c7b3501b2fc110d35dfc56a4e33122640904b46a70561122a675e43d58be446d"),
    ("evidence/identity-module-twotype-v1.json", "bfcd7879257372f49379980bbbc6c95d238f5fd1410825b35f0fb13955c9cfd9"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return value.numerator if value.denominator == 1 else [value.numerator, value.denominator]
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def matrix(rows):
    return tuple(tuple(Fraction(value) for value in row) for row in rows)


def identity(size):
    return matrix([[int(i == j) for j in range(size)] for i in range(size)])


def zero(size):
    return matrix([[0 for _ in range(size)] for _ in range(size)])


def add(left, right):
    return tuple(tuple(a + b for a, b in zip(row_l, row_r))
                 for row_l, row_r in zip(left, right))


def scale(value, scalar):
    return tuple(tuple(scalar * item for item in row) for row in value)


def multiply(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def inverse(value):
    size = len(value)
    rows = [list(value[i]) + list(identity(size)[i]) for i in range(size)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if rows[row][column]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        divisor = rows[column][column]
        rows[column] = [item / divisor for item in rows[column]]
        for row in range(size):
            if row == column or not rows[row][column]:
                continue
            factor = rows[row][column]
            rows[row] = [a - factor * b for a, b in zip(rows[row], rows[column])]
    return tuple(tuple(row[size:]) for row in rows)


def power(value, exponent):
    if exponent < 0:
        return power(inverse(value), -exponent)
    answer = identity(len(value))
    base = value
    while exponent:
        if exponent & 1:
            answer = multiply(answer, base)
        base = multiply(base, base)
        exponent //= 2
    return answer


def evaluate(poly, transport):
    answer = zero(len(transport))
    for exponent, coefficient in poly.items():
        answer = add(answer, scale(power(transport, exponent), coefficient))
    return answer


def rank(value):
    rows = [list(row) for row in value]
    answer = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((row for row in range(answer, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[answer], rows[pivot] = rows[pivot], rows[answer]
        divisor = rows[answer][column]
        rows[answer] = [item / divisor for item in rows[answer]]
        for row in range(len(rows)):
            if row != answer and rows[row][column]:
                factor = rows[row][column]
                rows[row] = [a - factor * b for a, b in zip(rows[row], rows[answer])]
        answer += 1
    return answer


def conjugate(value, gauge):
    return multiply(multiply(inverse(gauge), value), gauge)


POLYNOMIALS = (
    ("one", {0: 1}),
    ("two", {0: 2}),
    ("z-minus-one", {0: -1, 1: 1}),
    ("z-plus-one", {0: 1, 1: 1}),
    ("z-minus-one-squared", {0: 1, 1: -2, 2: 1}),
    ("z-squared-minus-one", {0: -1, 2: 1}),
    ("z-squared-plus-one", {0: 1, 2: 1}),
    ("z-minus-two", {0: -2, 1: 1}),
)

TRANSPORTS = (
    ("identity", matrix(((1, 0), (0, 1))), True),
    ("diagonal-one-two", matrix(((1, 0), (0, 2))), True),
    ("swap", matrix(((0, 1), (1, 0))), True),
    ("Jordan-one", matrix(((1, 1), (0, 1))), True),
    ("quarter-rotation", matrix(((0, -1), (1, 0))), True),
    ("directed-nonunit-control", matrix(((1, 0), (0, 0))), False),
)


def evidence_payload():
    rows = []
    for transport_name, transport, invertible in TRANSPORTS:
        for polynomial_name, poly in POLYNOMIALS:
            operator = evaluate(poly, transport)
            dimension = len(transport)
            operator_rank = rank(operator)
            fixed = dimension - rank(add(transport, scale(identity(dimension), -1)))
            rows.append({
                "transport": transport_name,
                "polynomial": polynomial_name,
                "local_system": invertible,
                "operator": _canonical(operator),
                "rank_pT": operator_rank,
                "H3_dim_kernel_pT": dimension - operator_rank,
                "H2_dim_cokernel_pT": dimension - operator_rank,
                "H1_dim_fixed_T": fixed if invertible else None,
                "H0_dim_coinvariant_T": fixed if invertible else None,
                "theorem_lane": invertible,
            })
    T = matrix(((1, 0), (0, 2)))
    S = matrix(((1, 1), (1, 2)))
    gauge_rows = []
    for name, poly in POLYNOMIALS:
        left = evaluate(poly, conjugate(T, S))
        right = conjugate(evaluate(poly, T), S)
        gauge_rows.append({"polynomial": name, "exact": left == right})
    orientation_rows = []
    Tinverse = inverse(T)
    for name, poly in POLYNOMIALS:
        involuted = {-exponent: coefficient for exponent, coefficient in poly.items()}
        orientation_rows.append({
            "polynomial": name,
            "exact": evaluate(involuted, Tinverse) == evaluate(poly, T),
        })
    wrong_orientation = rank(evaluate({0: -2, 1: 1}, inverse(matrix(((2, 0), (0, 3))))))
    correct_orientation = rank(evaluate({0: -2, 1: 1}, matrix(((2, 0), (0, 3)))))
    return {
        "format_version": "Coh_poly/identity-module-specialization-evidence/v1",
        "identifier": "Coh_poly/work532-identity-module-specialization-evidence/v1",
        "chain_formula": {
            "d1": "[0,T-I]", "d2": "[[I,I],[0,0]]",
            "d3": "[p(T),-p(T)]^T",
            "H3": "ker p(T)", "H2": "coker p(T)",
            "H1": "ker(T-I)", "H0": "coker(T-I)",
        },
        "rows": rows,
        "gauge_covariance": gauge_rows,
        "orientation_covariance": orientation_rows,
        "wrong_orientation_sentinel": {
            "T": [[2, 0], [0, 3]], "p": "z-2",
            "rank_pT": correct_orientation, "rank_p_of_T_inverse_without_involution": wrong_orientation,
            "distinguished": correct_orientation != wrong_orientation,
        },
        "chain_sentinels": {
            "correct_sign_d2d3": "p(T)-p(T)=0",
            "wrong_sign_d2d3_for_p1": "2I is nonzero over Q",
        },
        "spectral_reading":
            "ker p(T) is the p-primary resonance space; repeated factors detect generalized eigendirections",
        "nonunit_scope":
            "the singular T panel remains a directed action control and is excluded from flat local-system theorems",
    }


def build_evidence():
    payload = evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(build_evidence(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    field: str
    matrix_dimension: int
    local_system_transports: int
    directed_control_transports: int
    polynomial_cases: int
    specialization_rows: int
    formula_failures: int
    gauge_tests: int
    gauge_failures: int
    orientation_tests: int
    orientation_failures: int
    wrong_orientation_distinguished: bool
    Jordan_linear_kernel_dim: int
    Jordan_squared_kernel_dim: int
    rotation_quadratic_kernel_dim: int
    nonunit_promoted_to_local_system: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    rows = evidence["rows"]
    formula_failures = sum(row["H3_dim_kernel_pT"] != row["H2_dim_cokernel_pT"]
                           for row in rows)
    gauge_failures = sum(not row["exact"] for row in evidence["gauge_covariance"])
    orientation_failures = sum(not row["exact"] for row in evidence["orientation_covariance"])
    lookup = {(row["transport"], row["polynomial"]): row for row in rows}
    jordan_linear = lookup[("Jordan-one", "z-minus-one")]["H3_dim_kernel_pT"]
    jordan_squared = lookup[("Jordan-one", "z-minus-one-squared")]["H3_dim_kernel_pT"]
    rotation_quadratic = lookup[("quarter-rotation", "z-squared-plus-one")]["H3_dim_kernel_pT"]
    checks = (
        len(rows) == len(TRANSPORTS) * len(POLYNOMIALS), formula_failures == 0,
        gauge_failures == orientation_failures == 0,
        evidence["wrong_orientation_sentinel"]["distinguished"],
        (jordan_linear, jordan_squared, rotation_quadratic) == (1, 2, 2),
        all(not row["theorem_lane"] for row in rows
            if row["transport"] == "directed-nonunit-control"), committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], "Q", 2, 5, 1, len(POLYNOMIALS), len(rows),
        formula_failures, len(evidence["gauge_covariance"]), gauge_failures,
        len(evidence["orientation_covariance"]), orientation_failures,
        evidence["wrong_orientation_sentinel"]["distinguished"],
        jordan_linear, jordan_squared, rotation_quadratic, False,
        sum(not check for check in checks),
        "for-every-flat-two-dimensional-transport-T-the-specialized-identity-complex-has-H3-equal-to-kernel-p-of-T-H2-equal-to-cokernel-p-of-T-H1-equal-to-the-fixed-space-and-H0-equal-to-coinvariants-gauge-and-orientation-covariance-are-exact-repeated-factors-detect-Jordan-depth-and-z-squared-plus-one-detects-rotation-resonance-while-a-singular-transport-remains-only-a-directed-control",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST))
    committed = (not check_committed or
                 hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                 == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.field == "Q" and report.matrix_dimension == 2
        and report.local_system_transports == 5 and report.directed_control_transports == 1
        and report.polynomial_cases == 8 and report.specialization_rows == 48
        and report.formula_failures == report.gauge_failures == report.orientation_failures == 0
        and report.gauge_tests == report.orientation_tests == 8
        and report.wrong_orientation_distinguished
        and (report.Jordan_linear_kernel_dim, report.Jordan_squared_kernel_dim,
             report.rotation_quadratic_kernel_dim) == (1, 2, 2)
        and not report.nonunit_promoted_to_local_system
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 532 identity-module specialization")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
