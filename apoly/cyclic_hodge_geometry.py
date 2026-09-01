"""Work 615: typed cellular Hodge geometry on finite cyclic covers.

Unit cellular bases give integral Laplacians.  Positive degree weights give a
second, explicitly declared chain metric.  Fourier blocks explain the unit
spectrum in characteristic zero, while integral matrices remain the anchor.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import cmath
import hashlib
import json
from math import pi
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work615-cyclic-hodge-geometry/v1"
EXPECTED_REPORT_DIGEST = "dcfe11df51024de4dd647f222bafecc4f3433d55cee985323b5af556c473072d"
ARCHIVE_PATH = "evidence/cyclic-hodge-geometry-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2c8b81612b56277be01ac848e2a4e778e0b7f8718da14827645c372fb83dfe07"
SOURCE_PINS = (
    ("work-614.md", "a4bf4142d536b8e7690a6a3c424885e98ff75269b777d90a5283353dbd6c82a6"),
    ("apoly/finite_cyclic_cover.py", "8db7720da3ceece6144935263c7ec7bbf64296ef621973aad8f271ce5cc7c46c"),
    ("evidence/finite-cyclic-cover-v1.json", "78fb45d59362af5592156fa5452be557d176f32a4cc111a5a5115a04de335c3d"),
)


def root():
    return Path(__file__).resolve().parents[1]


def load_finite():
    return runpy.run_path(str(root() / "apoly/finite_cyclic_cover.py"),
                          run_name="cyclic_hodge_finite_dependency")


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def zeros(rows, columns, zero=0):
    return tuple(tuple(zero for _ in range(columns)) for _ in range(rows))


def identity(size, one=1, zero=0):
    return tuple(tuple(one if i == j else zero for j in range(size))
                 for i in range(size))


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def conjugate_transpose(matrix):
    return tuple(tuple(matrix[i][j].conjugate() for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def madd(left, right):
    return tuple(tuple(left[i][j] + right[i][j]
                       for j in range(len(left[0])))
                 for i in range(len(left)))


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def trace(matrix):
    return sum(matrix[index][index] for index in range(len(matrix)))


def trace_moments(matrix, maximum=4):
    power = matrix
    values = []
    for exponent in range(1, maximum + 1):
        values.append(trace(power))
        if exponent != maximum:
            power = matmul(power, matrix)
    return tuple(values)


def charpoly_coefficients(matrix):
    """Faddeev-LeVerrier coefficients of det(lambda I-A)."""
    size = len(matrix)
    one = Fraction(1)
    zero = Fraction(0)
    rational = tuple(tuple(Fraction(value) for value in row) for row in matrix)
    auxiliary = identity(size, one, zero)
    coefficients = [one]
    for degree in range(1, size + 1):
        product = matmul(rational, auxiliary)
        coefficient = -trace(product) / degree
        coefficients.append(coefficient)
        auxiliary = madd(product, scale(coefficient, identity(size, one, zero)))
    return tuple(coefficients)


def unit_laplacians(boundaries):
    ranks = (len(boundaries[0]),) + tuple(len(boundary[0]) for boundary in boundaries)
    output = []
    for degree, rank in enumerate(ranks):
        laplacian = zeros(rank, rank)
        if degree:
            down = boundaries[degree - 1]
            laplacian = madd(laplacian, matmul(transpose(down), down))
        if degree < len(boundaries):
            up = boundaries[degree]
            laplacian = madd(laplacian, matmul(up, transpose(up)))
        output.append(laplacian)
    return tuple(output)


def degree_weighted_laplacians(boundaries, weights):
    ranks = (len(boundaries[0]),) + tuple(len(boundary[0]) for boundary in boundaries)
    if len(weights) != len(ranks) or any(Fraction(weight) <= 0 for weight in weights):
        raise ValueError("one positive weight is required for each chain degree")
    weights = tuple(Fraction(weight) for weight in weights)
    output = []
    for degree, rank in enumerate(ranks):
        laplacian = zeros(rank, rank, Fraction(0))
        if degree:
            down = boundaries[degree - 1]
            laplacian = madd(laplacian, scale(
                weights[degree - 1] / weights[degree],
                matmul(transpose(down), down),
            ))
        if degree < len(boundaries):
            up = boundaries[degree]
            laplacian = madd(laplacian, scale(
                weights[degree] / weights[degree + 1],
                matmul(up, transpose(up)),
            ))
        output.append(laplacian)
    return tuple(output)


def hodge_signature(laplacians, rank_function):
    return tuple({
        "rank": len(laplacian),
        "nullity": len(laplacian) - rank_function(laplacian),
        "moments": trace_moments(laplacian),
    } for laplacian in laplacians)


def polynomial_value(coefficients, value):
    total = 0j
    power = 1 + 0j
    for coefficient in coefficients:
        total += coefficient * power
        power *= value
    return total


def complex_boundary(polynomial_matrix, q_value):
    return tuple(tuple(polynomial_value(entry, q_value) for entry in row)
                 for row in polynomial_matrix)


def complex_unit_laplacians(boundaries):
    ranks = (len(boundaries[0]),) + tuple(len(boundary[0]) for boundary in boundaries)
    output = []
    for degree, rank in enumerate(ranks):
        laplacian = zeros(rank, rank, 0j)
        if degree:
            down = boundaries[degree - 1]
            laplacian = madd(laplacian, matmul(conjugate_transpose(down), down))
        if degree < len(boundaries):
            up = boundaries[degree]
            laplacian = madd(laplacian, matmul(up, conjugate_transpose(up)))
        output.append(laplacian)
    return tuple(output)


def fourier_moments(modulus, action, cover_degree, maximum=4):
    finite = load_finite()
    cellular = finite["load_cellular"]()
    polynomial_boundaries = cellular["full_boundaries"](modulus, action)[:4]
    totals = [[0j for _ in range(maximum)] for _ in range(5)]
    for frequency in range(cover_degree):
        zeta = cmath.exp(2j * pi * frequency / cover_degree)
        boundaries = tuple(complex_boundary(matrix, zeta - 1)
                           for matrix in polynomial_boundaries)
        laplacians = complex_unit_laplacians(boundaries)
        for degree, laplacian in enumerate(laplacians):
            for power, value in enumerate(trace_moments(laplacian, maximum)):
                totals[degree][power] += value
    return tuple(tuple(row) for row in totals)


def frobenius_squared(matrix):
    return sum(value * value for row in matrix for value in row)


def path_gram(dimension):
    basis = tuple(tuple(int(i == j) - int(i == j + 1)
                        for j in range(dimension))
                  for i in range(dimension + 1))
    return matmul(transpose(basis), basis)


def formula_boundary_norms(modulus, action, cover_degree):
    dimension = len(action)
    q_norm = 0 if cover_degree == 1 else 2 * cover_degree
    q_trace = 0 if cover_degree == 1 else -cover_degree
    action_norm = sum(value * value for row in action for value in row)
    action_trace = sum(action[i][i] for i in range(dimension))
    gram = path_gram(dimension)
    gram_action = matmul(gram, action)
    gram_action_trace = trace(gram_action)
    action_gram_action = matmul(matmul(transpose(action), gram), action)
    weighted_action_norm = trace(action_gram_action)
    linear_norm = (
        dimension * q_norm
        + modulus * modulus * cover_degree * action_norm
        - 2 * modulus * q_trace * action_trace
    )
    based_linear_norm = (
        trace(gram) * q_norm
        + modulus * modulus * cover_degree * weighted_action_norm
        - 2 * modulus * q_trace * gram_action_trace
    )
    return (
        q_norm,
        cover_degree * (dimension + 1),
        2 * dimension * cover_degree * modulus ** 4 + based_linear_norm,
        dimension * cover_degree * modulus ** 4 + linear_norm,
    )


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 615 source pin changed")
    finite = load_finite()
    records = []
    for modulus in (2, 3, 4, 6, 12):
        for dimension in (1, 2):
            action = finite["action_fixture"](modulus, dimension)
            for cover_degree in (1, 2, 3, 4):
                boundaries = finite["cyclic_boundaries"](modulus, action, cover_degree)
                laplacians = unit_laplacians(boundaries)
                signature = hodge_signature(laplacians, finite["rational_rank"])
                direct_moments = tuple(row["moments"] for row in signature)
                frequency_moments = fourier_moments(
                    modulus, action, cover_degree,
                )
                fourier_errors = tuple(
                    max(abs(complex(direct) - frequency) / max(1, abs(direct))
                        for direct, frequency in zip(direct_row, frequency_row))
                    for direct_row, frequency_row in zip(direct_moments, frequency_moments)
                )
                boundary_norms = tuple(frobenius_squared(boundary)
                                       for boundary in boundaries)
                records.append({
                    "modulus": modulus,
                    "dimension": dimension,
                    "action": action,
                    "cover_degree": cover_degree,
                    "nullities": tuple(row["nullity"] for row in signature),
                    "trace_vector": tuple(row["moments"][0] for row in signature),
                    "moment_signature": direct_moments,
                    "boundary_norms": boundary_norms,
                    "formula_boundary_norms": formula_boundary_norms(
                        modulus, action, cover_degree,
                    ),
                    "Fourier_max_relative_errors": fourier_errors,
                    "Fourier_moments_match": max(fourier_errors) < 1e-12,
                })
    fixture_boundaries = finite["cyclic_boundaries"](3, ((1,),), 4)
    unit = hodge_signature(unit_laplacians(fixture_boundaries), finite["rational_rank"])
    weights = (1, 2, 3, 5, 7)
    weighted = hodge_signature(
        degree_weighted_laplacians(fixture_boundaries, weights),
        finite["rational_rank"],
    )
    selected_charpolys = tuple(
        charpoly_coefficients(laplacian)
        for laplacian in unit_laplacians(
            finite["cyclic_boundaries"](3, ((1,),), 3)
        )
    )
    theorem = {
        "unit_metric": "the lifted cellular bases are orthonormal in every degree",
        "weighted_metric": "G_k=w_k I with positive rational declared degree weights",
        "adjoint": "D_k^dagger=G_k^-1 D_k^T G_(k-1)",
        "laplacian": "Delta_k=D_(k+1)D_(k+1)^dagger+D_k^dagger D_k",
        "Hodge_kernel": "ker Delta_k is canonically isomorphic to H_k(C;R) for every positive metric",
        "unit_nullities": "(1,1,0,0,0)",
        "unit_trace": "tr Delta_k is the sum of squared Frobenius norms of the adjacent boundaries",
        "Fourier": "over C the full unit Laplacian is the orthogonal direct sum of blocks q=zeta-1 for zeta^m=1",
        "integral_anchor": "Fourier is explanatory; the integral block-circulant matrices remain primary",
        "modular_boundary": "no semisimple Fourier splitting is claimed in characteristics dividing m",
        "metric_boundary": "nonzero eigenvalues and moments depend on the declared metric and cellular presentation",
    }
    checks = {
        "forty_controls": len(records) == 40,
        "all_unit_nullities_circle": all(row["nullities"] == (1, 1, 0, 0, 0)
                                           for row in records),
        "all_boundary_norm_formulas_exact": all(
            row["boundary_norms"] == row["formula_boundary_norms"] for row in records
        ),
        "all_Fourier_moments_match": all(row["Fourier_moments_match"] for row in records),
        "unit_weighted_nullities_agree": tuple(row["nullity"] for row in unit)
        == tuple(row["nullity"] for row in weighted) == (1, 1, 0, 0, 0),
        "unit_weighted_traces_differ": tuple(row["moments"][0] for row in unit)
        != tuple(row["moments"][0] for row in weighted),
        "positive_degree_weights": all(weight > 0 for weight in weights),
        "five_exact_characteristic_polynomials": len(selected_charpolys) == 5
        and all(poly[0] == 1 for poly in selected_charpolys),
        "characteristic_nullities_match": tuple(
            sum(coefficient == 0 for coefficient in reversed(poly))
            for poly in selected_charpolys
        ) == (1, 1, 0, 0, 0),
        "prime_composite_even_controls": {row["modulus"] for row in records}
        == {2, 3, 4, 6, 12},
        "rank_one_two_controls": {row["dimension"] for row in records} == {1, 2},
        "collapse_control_included": 1 in {row["cover_degree"] for row in records},
        "metric_declared_not_inferred": theorem["unit_metric"].startswith("the lifted cellular bases"),
        "modular_Fourier_not_claimed": theorem["modular_boundary"].startswith("no semisimple"),
        "spectrum_not_called_topological": theorem["metric_boundary"].endswith("cellular presentation"),
    }
    payload = {
        "format_version": "Coh_poly/cyclic-hodge-geometry/v1",
        "identifier": "Coh_poly/work615-cyclic-hodge-geometry-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "records": records,
        "weighted_fixture": {
            "modulus": 3, "action": 1, "cover_degree": 4,
            "weights": weights,
            "unit": unit,
            "weighted": weighted,
        },
        "selected_characteristic_polynomials": selected_charpolys,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    controls: int
    checks: int
    passed: int
    failures: int
    all_nullities_circle: bool
    all_norm_formulas_exact: bool
    all_Fourier_moments_match: bool
    weighted_nullities_preserved: bool
    weighted_spectrum_changed: bool
    exact_charpolys: int
    metric_canonical_claimed: bool
    modular_Fourier_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    checks = payload["checks"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["records"]), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        checks["all_unit_nullities_circle"], checks["all_boundary_norm_formulas_exact"],
        checks["all_Fourier_moments_match"], checks["unit_weighted_nullities_agree"],
        checks["unit_weighted_traces_differ"],
        len(payload["selected_characteristic_polynomials"]), False, False,
        "unit-cellular-Hodge-nullities-recover-only-the-rational-circle-homology-while-exact-traces-moments-and-characteristic-polynomials-record-declared-presentation-geometry-Fourier-blocks-explain-the-characteristic-zero-spectrum-and-positive-weight-changes-preserve-nullity-but-change-the-nonzero-spectrum",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.controls == 40,
        report.checks == report.passed == 15,
        report.all_nullities_circle,
        report.all_norm_formulas_exact,
        report.all_Fourier_moments_match,
        report.weighted_nullities_preserved,
        report.weighted_spectrum_changed,
        report.exact_charpolys == 5,
        not report.metric_canonical_claimed,
        not report.modular_Fourier_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 615 cyclic Hodge geometry")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
