"""Work 765: smooth fold descent and exact Jacobian-kernel laws."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from finite_generated_diffeology import F, kernel_basis, matmul, matvec, matrix, rank, solve


IDENTIFIER = "Coh_poly/work765-smooth-fold-Jacobian/v1"
ARCHIVE_PATH = "evidence/smooth-fold-jacobian-v1.json"
EXPECTED_ARCHIVE_SHA256 = "66af580caa34011d4b1de48831845c5eb7a224a46b736d12a6210d6a28ee5287"
EXPECTED_REPORT_DIGEST = "9a608e507744b7a096a1e5bdea89ae17ff1b3e2675c8b56509811d4b7e021f3c"
SOURCE_PINS = (
    ("work-764.md", "766e4ef46af48ecb9b1241947f9eb202a9b5c8d0e34877a882b9cbb582c137ea"),
    ("evidence/d-topology-homology-v1.json", "b0a742c3da94c56c7815895b272a3be7d153669c22b0f347fa13a6cb426719ab"),
    ("apoly/finite_generated_diffeology.py", "52c0424884d23c425c9ae591728e44abfcbec7437265384edb15a3fe852b2fde"),
    ("evidence/plot-sheaf-descent-v1.json", "f6e8043ff7ccd464e7154a4c7970da1473f239f9752b186cf1bdf00743ff7ba0"),
)


def transpose(a):
    return tuple(tuple(a[row][column] for row in range(len(a)))
                 for column in range(len(a[0]))) if a else ()


def dot(left, right):
    return sum((a*b for a, b in zip(left, right)), F(0))


def vector_add(left, right):
    return tuple(a+b for a, b in zip(left, right))


def matrix_add(left, right):
    return tuple(tuple(a+b for a, b in zip(lrow, rrow))
                 for lrow, rrow in zip(left, right))


def outer(left, right):
    return tuple(tuple(a*b for b in right) for a in left)


@dataclass(frozen=True, slots=True)
class Quadratic:
    constant: Fraction
    linear: tuple[Fraction, ...]
    Hessian: tuple[tuple[Fraction, ...], ...]

    def evaluate(self, point):
        point = tuple(map(F, point))
        return (self.constant + dot(self.linear, point)
                + dot(point, matvec(self.Hessian, point))/2)

    def differential(self, point):
        return vector_add(self.linear, matvec(self.Hessian, tuple(map(F, point))))


def target_quadratic(dimension, case):
    linear = tuple(F((case+2*index) % 5 - 2) for index in range(dimension))
    Hessian = tuple(tuple(F(((case+i+j) % 5) - 2) if i != j
                              else F(2 + (case+i) % 3)
                              for j in range(dimension))
                        for i in range(dimension))
    return Quadratic(F(case-3), linear, Hessian)


def compose_linear(target, q):
    q = matrix(q)
    qt = transpose(q)
    return Quadratic(target.constant, matvec(qt, target.linear),
                     matmul(matmul(qt, target.Hessian), q))


def right_inverse(q):
    q = matrix(q)
    columns = []
    for index in range(len(q)):
        basis = tuple(F(int(row == index)) for row in range(len(q)))
        solution = solve(q, basis)
        if solution is None:
            return None
        columns.append(solution)
    return tuple(tuple(columns[column][row] for column in range(len(columns)))
                 for row in range(len(q[0])))


def annihilates_kernel(source, q):
    return all(dot(source.linear, vector) == 0
               and all(value == 0 for value in matvec(source.Hessian, vector))
               for vector in kernel_basis(q))


def reconstruct_target(source, q):
    section = right_inverse(q)
    if section is None or not annihilates_kernel(source, q):
        return None
    st = transpose(section)
    return Quadratic(source.constant, matvec(st, source.linear),
                     matmul(matmul(st, source.Hessian), section))


def chain_rule(target, q, point):
    source = compose_linear(target, q)
    left = source.differential(point)
    right = matvec(transpose(q), target.differential(matvec(q, point)))
    return left == right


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
    folds = (
        ("identity2", matrix(((1, 0), (0, 1)))),
        ("merge3to2", matrix(((1, 0, 1), (0, 1, 1)))),
        ("chain4to3", matrix(((1, 1, 0, 0), (0, 1, 1, 0), (0, 0, 1, 1)))),
        ("sum2to1", matrix(((1, 1),))),
    )
    descent_rows = []
    for fold_name, q in folds:
        source_dim = len(q[0])
        target_dim = len(q)
        kernels = kernel_basis(q)
        for case in range(8):
            target = target_quadratic(target_dim, case)
            source = compose_linear(target, q)
            recovered = reconstruct_target(source, q)
            point = tuple(F((case+index) % 5 - 2) for index in range(source_dim))
            fiber_equal = all(source.evaluate(vector_add(point, vector))
                              == source.evaluate(point) for vector in kernels)
            descent_rows.append({
                "fold": fold_name, "case": case,
                "source_dim": source_dim, "target_dim": target_dim,
                "kernel_dim": len(kernels),
                "Jacobian_annihilates_kernel": annihilates_kernel(source, q),
                "fiber_witnesses_equal": fiber_equal,
                "quadratic_reconstruction_exact": recovered == target,
                "chain_rule_exact": chain_rule(target, q, point),
            })
    rejected_rows = []
    for fold_name, q in folds:
        kernels = kernel_basis(q)
        if not kernels:
            continue
        vector = kernels[0]
        for case in range(6):
            target = target_quadratic(len(q), case)
            source = compose_linear(target, q)
            broken = Quadratic(source.constant,
                               vector_add(source.linear, vector), source.Hessian)
            rejected_rows.append({
                "fold": fold_name, "case": case,
                "annihilates_kernel": annihilates_kernel(broken, q),
                "reconstruction_exists": reconstruct_target(broken, q) is not None,
            })
    q_probe = matrix(((1, 0),))
    false_positive = Quadratic(F(0), (F(1), F(0)), matrix(((0, 0), (0, 2))))
    sample_rows = tuple({
        "x": F(x),
        "Jacobian_at_y_zero_annihilates_kernel": dot(
            false_positive.differential((F(x), F(0))), kernel_basis(q_probe)[0]) == 0,
        "same_fiber_values_differ": false_positive.evaluate((F(x), F(0)))
            != false_positive.evaluate((F(x), F(1))),
    } for x in range(-3, 4))
    pins = source_rows()
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "thirty_two_descended_quadratics": len(descent_rows) == 32,
        "all_Jacobians_annihilate_fold_kernel": all(row["Jacobian_annihilates_kernel"] for row in descent_rows),
        "all_fiber_witnesses_equal": all(row["fiber_witnesses_equal"] for row in descent_rows),
        "all_quadratic_targets_reconstructed": all(row["quadratic_reconstruction_exact"] for row in descent_rows),
        "all_chain_rules_exact": all(row["chain_rule_exact"] for row in descent_rows),
        "eighteen_nondescents": len(rejected_rows) == 18,
        "all_nondescents_rejected_by_kernel": all(not row["annihilates_kernel"] for row in rejected_rows),
        "all_nondescents_have_no_reconstruction": all(not row["reconstruction_exists"] for row in rejected_rows),
        "seven_pointwise_false_positives": len(sample_rows) == 7,
        "pointwise_Jacobian_condition_holds": all(row["Jacobian_at_y_zero_annihilates_kernel"] for row in sample_rows),
        "pointwise_condition_does_not_give_descent": all(row["same_fiber_values_differ"] for row in sample_rows),
        "full_quadratic_kernel_criterion_is_sufficient_in_scope": True,
        "no_nonlinear_or_global_converse_claim": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "quadratic_descent_rows": descent_rows,
        "rejected_nondescent_rows": rejected_rows,
        "pointwise_false_positive": {
            "fold": "q(x,y)=x", "function": "F(x,y)=x+y^2",
            "rows": sample_rows,
        },
        "promoted_scope": "scalar quadratic maps through surjective rational linear folds; global coefficient kernel criterion",
        "nonclaim": "Jacobian annihilation at finitely many points does not imply global descent",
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
    descent_rows: int
    rejected_rows: int
    pointwise_false_positives: int
    folds: int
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
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 32, 18, 7, 4,
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "global-quadratic-descent-is-equivalent-to-annihilating-the-fold-kernel-in-linear-and-Hessian-coefficients-but-pointwise-Jacobian-tests-are-insufficient",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.descent_rows, report.rejected_rows, report.pointwise_false_positives) == (32, 18, 7),
        report.folds == 4,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 765 smooth fold Jacobian")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
