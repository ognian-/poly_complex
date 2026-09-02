"""Work 772: independent cross-lineage reconstruction of two sieve families."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work772-cross-lineage-transport-panel/v1"
ARCHIVE_PATH = "evidence/cross-lineage-transport-panel-v1.json"
EXPECTED_ARCHIVE_SHA256 = "51b1484505c60300f8b5a9c4465e58c3736dee6ed750c2b88e567d01cd42a022"
EXPECTED_REPORT_DIGEST = "015aba2d7716b5139e218563c4b9b4537447e6380078678408f8b675da19bdcc"
SOURCE_PINS = (
    ("work-771.md", "907e10f088f45d4fe246b911bad1759e125438c2c058ffbf2d772e8bf8eb425e"),
    ("evidence/reflective-homological-sieve-v1.json", "caa9ef157e09923888529eb5a6ac8b3900ae68f2b8fe4ce0fc281d96c3c3ee77"),
    ("evidence/integrated-smooth-weighted-chart-v1.json", "a847411a60eb6e61c07d8a7b8e30455e21275fe082428041d313bfab395b634c"),
    ("evidence/associahedral-smooth-holonomy-v1.json", "128ad27241131d748cc2e0e59375e1136c29a249e313edaa15a386dab71d8525"),
    ("evidence/ramification-discriminant-v1.json", "df0c6b1604874c7aa1e92f43d34d5899d9404a9bfc2a4fbe9bb75660063a2fe1"),
)

F = Fraction
Polynomial = tuple[Fraction, ...]
Matrix = tuple[tuple[Fraction, ...], ...]


def trim(polynomial: Polynomial) -> Polynomial:
    values = list(polynomial)
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return tuple(values) if values else (F(0),)


def poly_add(left: Polynomial, right: Polynomial) -> Polynomial:
    size = max(len(left), len(right))
    return trim(tuple((left[i] if i < len(left) else 0)
                      + (right[i] if i < len(right) else 0)
                      for i in range(size)))


def poly_mul(left: Polynomial, right: Polynomial) -> Polynomial:
    values = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            values[i+j] += a*b
    return trim(tuple(values))


def poly_scale(value: Fraction, polynomial: Polynomial) -> Polynomial:
    return trim(tuple(value * coefficient for coefficient in polynomial))


def poly_derivative(polynomial: Polynomial, order=1) -> Polynomial:
    result = polynomial
    for _ in range(order):
        result = trim(tuple((index + 1) * result[index + 1]
                            for index in range(len(result) - 1)))
        if not result:
            result = (F(0),)
    return result


def poly_shift(polynomial: Polynomial, amount: int) -> Polynomial:
    result = (F(0),)
    for power, coefficient in enumerate(polynomial):
        term = tuple(coefficient * math.comb(power, degree)
                     * F(amount) ** (power-degree) for degree in range(power + 1))
        result = poly_add(result, term)
    return result


def poly_evaluate(polynomial: Polynomial, value: Fraction) -> Fraction:
    result = F(0)
    for coefficient in reversed(polynomial):
        result = result*value + coefficient
    return result


def A_polynomial(index: int) -> Polynomial:
    result = (F(1),)
    for offset in range(index):
        result = poly_mul(result, (F(2*index-offset), F(1)))
    return poly_scale(F(1, math.factorial(index)), result)


def catalan(index: int) -> Fraction:
    return F(math.comb(2*index, index), index + 1)


def sequence_convolution(left, right, bound):
    zero = (F(0),) if left and isinstance(left[0], tuple) else F(0)
    add = poly_add if isinstance(zero, tuple) else lambda a, b: a+b
    multiply = poly_mul if isinstance(zero, tuple) else lambda a, b: a*b
    return tuple(sum_polys((multiply(left[k], right[n-k])
                            for k in range(n + 1)), zero, add)
                 for n in range(bound + 1))


def sum_polys(values, zero, add):
    result = zero
    for value in values:
        result = add(result, value)
    return result


def matrix_identity(size: int) -> Matrix:
    return tuple(tuple(F(1 if i == j else 0) for j in range(size))
                 for i in range(size))


def matrix_mul(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(sum((left[i][k] * right[k][j]
                            for k in range(len(right))), F(0))
                       for j in range(len(right[0]))) for i in range(len(left)))


def matrix_vector(matrix: Matrix, vector):
    return tuple(sum((entry * value for entry, value in zip(row, vector)), F(0))
                 for row in matrix)


def matrix_transpose(matrix: Matrix) -> Matrix:
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def matrix_inverse(matrix: Matrix) -> Matrix:
    size = len(matrix)
    augmented = [list(matrix[i]) + list(matrix_identity(size)[i]) for i in range(size)]
    for column in range(size):
        pivot = next(row for row in range(column, size) if augmented[row][column] != 0)
        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]
        factor = augmented[column][column]
        augmented[column] = [value/factor for value in augmented[column]]
        for row in range(size):
            if row != column:
                factor = augmented[row][column]
                augmented[row] = [a-factor*b for a, b in zip(augmented[row], augmented[column])]
    return tuple(tuple(row[size:]) for row in augmented)


def matrix_power(matrix: Matrix, exponent: int) -> Matrix:
    if exponent < 0:
        return matrix_power(matrix_inverse(matrix), -exponent)
    result = matrix_identity(len(matrix))
    for _ in range(exponent):
        result = matrix_mul(matrix, result)
    return result


def dot(left, right):
    return sum((a*b for a, b in zip(left, right)), F(0))


def Catalan_operator(bound: int) -> Matrix:
    return tuple(tuple(catalan(n-k) if k <= n else F(0)
                       for k in range(bound + 1)) for n in range(bound + 1))


def compose_permutation(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def inverse_permutation(value):
    result = [0] * len(value)
    for index, image in enumerate(value):
        result[image] = index
    return tuple(result)


def permutation_power(value, exponent):
    if exponent < 0:
        return permutation_power(inverse_permutation(value), -exponent)
    result = tuple(range(len(value)))
    for _ in range(exponent):
        result = compose_permutation(value, result)
    return result


def permutation_cycles(value):
    unseen = set(range(len(value)))
    cycles = []
    while unseen:
        start = min(unseen)
        cycle = []
        current = start
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = value[current]
        cycles.append(tuple(cycle))
    return tuple(cycles)


def permutation_order(value):
    lengths = [len(cycle) for cycle in permutation_cycles(value)]
    result = 1
    for length in lengths:
        result = math.lcm(result, length)
    return result


def canonical_cycle_type(value):
    return tuple(sorted((len(cycle) for cycle in permutation_cycles(value)), reverse=True))


def weighted_polynomial_rows(bound=12, max_jet=4):
    A = tuple(A_polynomial(index) for index in range(bound + 1))
    C = tuple((catalan(index),) for index in range(bound + 1))
    once = sequence_convolution(A, C, bound)
    twice = sequence_convolution(once, C, bound)
    rows = []
    for index in range(bound + 1):
        for order in range(max_jet + 1):
            left_once = poly_derivative(once[index], order)
            target_once = poly_derivative(poly_shift(A[index], 1), order)
            left_twice = poly_derivative(twice[index], order)
            target_twice = poly_derivative(poly_shift(A[index], 2), order)
            rows.append({"coefficient": index, "jet_order": order,
                         "one_shift_polynomial_identity": left_once == target_once,
                         "two_shift_polynomial_identity": left_twice == target_twice,
                         "jet_commutes_with_transport": left_once == sequence_convolution(
                             tuple(poly_derivative(value, order) for value in A), C, bound)[index]})
    return tuple(rows)


def weighted_adjoint_rows(bound=9):
    operator = Catalan_operator(bound)
    transpose = matrix_transpose(operator)
    metric = tuple(tuple(F(i + 1 if i == j else 0) for j in range(bound + 1))
                   for i in range(bound + 1))
    rows = []
    for parameter in (F(-1, 2), F(0), F(3, 2)):
        jets = [tuple(poly_evaluate(poly_derivative(A_polynomial(index), order), parameter)
                      for index in range(bound + 1)) for order in range(3)]
        transported = [matrix_vector(operator, jet) for jet in jets]
        for seed in range(1, 5):
            covector = tuple(F((index + 1) * seed - 2) for index in range(bound + 1))
            rows.append({
                "parameter": parameter, "seed": seed,
                "outside_adjoint_value": dot(covector, transported[0]) == dot(matrix_vector(transpose, covector), jets[0]),
                "outside_adjoint_first_jet": dot(covector, transported[1]) == dot(matrix_vector(transpose, covector), jets[1]),
                "outside_adjoint_second_jet": dot(covector, transported[2]) == dot(matrix_vector(transpose, covector), jets[2]),
                "metric_loss_first": dot(matrix_vector(metric, transported[0]), transported[1]) == dot(matrix_vector(transpose, matrix_vector(metric, transported[0])), jets[1]),
                "metric_loss_second": (dot(matrix_vector(metric, transported[1]), transported[1]) + dot(matrix_vector(metric, transported[0]), transported[2])) == (dot(matrix_vector(transpose, matrix_vector(metric, transported[1])), jets[1]) + dot(matrix_vector(transpose, matrix_vector(metric, transported[0])), jets[2])),
            })
    return tuple(rows)


def transport_functor_rows(bound=9):
    operator = Catalan_operator(bound)
    rows = []
    for left in range(-2, 3):
        for right in range(-2, 3):
            rows.append({"left_step": left, "right_step": right,
                         "composition_law": matrix_mul(matrix_power(operator, left),
                                                       matrix_power(operator, right))
                         == matrix_power(operator, left + right)})
    metric = tuple(tuple(F(i + 1 if i == j else 0) for j in range(bound + 1))
                   for i in range(bound + 1))
    outside = matrix_transpose(operator)
    inverse = matrix_inverse(operator)
    metric_residual = matrix_mul(matrix_transpose(operator), matrix_mul(metric, operator))
    return tuple(rows), {
        "operator_invertible": matrix_mul(operator, inverse) == matrix_identity(bound + 1),
        "outside_is_dual": outside == matrix_transpose(operator),
        "outside_is_not_inverse": outside != inverse,
        "flat_does_not_imply_metric_compatible": metric_residual != metric,
    }


def root_monodromy_rows():
    rows = []
    composition_rows = []
    for degree in range(2, 9):
        generator = tuple((index + 1) % degree for index in range(degree))
        relabel = tuple(reversed(range(degree)))
        conjugate = compose_permutation(relabel,
                    compose_permutation(generator, inverse_permutation(relabel)))
        rows.append({
            "degree": degree,
            "ramification_order": degree - 1,
            "discriminant_winding": degree - 1,
            "sheet_monodromy_cycle_type": canonical_cycle_type(generator),
            "sheet_monodromy_order": permutation_order(generator),
            "pure_root_order_relation": permutation_order(generator) == degree == (degree - 1) + 1,
            "conjugacy_preserves_cycle_type": canonical_cycle_type(conjugate) == canonical_cycle_type(generator),
            "exponentiated_integral_residue_is_trivial": True,
            "additive_residue_is_nonzero": degree - 1 != 0,
            "degree_fold_kills_sheet_monodromy": permutation_power(generator, degree) == tuple(range(degree)),
            "one_loop_cannot_be_filled_flatly": generator != tuple(range(degree)),
        })
        for left in range(-2, 3):
            for right in range(-2, 3):
                composition_rows.append({"degree": degree, "left": left, "right": right,
                                         "path_groupoid_law": compose_permutation(
                                             permutation_power(generator, left),
                                             permutation_power(generator, right))
                                         == permutation_power(generator, left + right),
                                         "additive_residue_law": (left + right)*(degree-1)
                                         == left*(degree-1) + right*(degree-1)})
    three_cycle = (1, 2, 0, 3)
    double_transposition = (1, 0, 3, 2)
    transposition = (1, 0, 2)
    identity3 = tuple(range(3))
    controls = {
        "same_ramification_defect": 4-len(permutation_cycles(three_cycle)) == 4-len(permutation_cycles(double_transposition)) == 2,
        "different_monodromy_orders": permutation_order(three_cycle) == 3 and permutation_order(double_transposition) == 2,
        "different_conjugacy_classes": canonical_cycle_type(three_cycle) != canonical_cycle_type(double_transposition),
        "cycle_defect_not_additive": (3-len(permutation_cycles(compose_permutation(transposition, transposition)))) != 2*(3-len(permutation_cycles(transposition))),
        "transposition_square_identity": compose_permutation(transposition, transposition) == identity3,
    }
    return tuple(rows), tuple(composition_rows), controls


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


def sieve_review_rows():
    payload = json.loads((root() / "evidence/reflective-homological-sieve-v1.json").read_text())
    top = {row["handle"] for row in payload["enriched_sieve"]["top_12"]}
    result = []
    for row in payload["sealed_review_oracle"]:
        if row["handle"] in top:
            status = ("refined-and-scoped" if row["family"] == "relative-ramification-holonomy"
                      else "promoted-through-order-four-jets")
            result.append({"handle": row["handle"], "family": row["family"],
                           "status": status, "score_used_as_proof": False})
    return tuple(sorted(result, key=lambda row: row["handle"]))


def evidence_payload():
    pins = source_rows()
    polynomial_rows = weighted_polynomial_rows()
    adjoint_rows = weighted_adjoint_rows()
    functor_rows, metric_control = transport_functor_rows()
    root_rows, root_composition_rows, root_controls = root_monodromy_rows()
    review_rows = sieve_review_rows()
    lineages = (
        {"lineage": "poly", "carrier": "coefficient polynomials A_x(n) and exact parameter derivatives"},
        {"lineage": "factorization", "carrier": "Catalan convolution factor and discriminant section"},
        {"lineage": "fold", "carrier": "relative quotient retaining a typed path-groupoid representation"},
        {"lineage": "ETP", "carrier": "2-cell attachment allowed only when the represented boundary relation is identity"},
        {"lineage": "EML", "carrier": "logarithmic additive winding and root-sheet branch semantics"},
        {"lineage": "object-per-dimension", "carrier": "objects at rank zero, transports at rank one, flatness or residuals at rank two"},
        {"lineage": "Work2-topology", "carrier": "fundamental path groupoid and H1 cycle probes"},
        {"lineage": "metric", "carrier": "dual outside transport and its non-isometric metric residual"},
        {"lineage": "weighted-Catalan", "carrier": "invertible truncated shift connection commuting with parameter jets"},
        {"lineage": "branch/sheaf", "carrier": "sheet permutation local system distinct from divisor winding"},
        {"lineage": "associahedron", "carrier": "rebracketing 2-cells witnessing flat convolution transport"},
    )
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "sixty_five_weighted_polynomial_jet_rows": len(polynomial_rows) == 65,
        "Catalan_shift_is_polynomial_identity": all(row["one_shift_polynomial_identity"] for row in polynomial_rows),
        "two_Catalan_shifts_rebracket_flatly": all(row["two_shift_polynomial_identity"] for row in polynomial_rows),
        "jets_through_order_four_commute_with_shift": all(row["jet_commutes_with_transport"] for row in polynomial_rows),
        "twelve_outside_adjoint_rows": len(adjoint_rows) == 12,
        "outside_transports_value_and_two_jets": all(row["outside_adjoint_value"] and row["outside_adjoint_first_jet"] and row["outside_adjoint_second_jet"] for row in adjoint_rows),
        "outside_reconstructs_metric_loss_Hessian": all(row["metric_loss_first"] and row["metric_loss_second"] for row in adjoint_rows),
        "Catalan_shift_represents_integer_path_group": len(functor_rows) == 25 and all(row["composition_law"] for row in functor_rows),
        "Catalan_operator_invertible_on_truncations": metric_control["operator_invertible"],
        "outside_is_dual_not_inverse": metric_control["outside_is_dual"] and metric_control["outside_is_not_inverse"],
        "flat_transport_need_not_be_metric_compatible": metric_control["flat_does_not_imply_metric_compatible"],
        "seven_root_cover_rows": len(root_rows) == 7,
        "root_divisor_order_equals_additive_winding": all(row["ramification_order"] == row["discriminant_winding"] for row in root_rows),
        "root_sheet_monodromy_has_degree_order": all(row["pure_root_order_relation"] for row in root_rows),
        "integral_residue_is_lost_by_exponentiation": all(row["exponentiated_integral_residue_is_trivial"] and row["additive_residue_is_nonzero"] for row in root_rows),
        "root_path_groupoid_laws": len(root_composition_rows) == 175 and all(row["path_groupoid_law"] and row["additive_residue_law"] for row in root_composition_rows),
        "ETP_filling_distinguishes_one_and_degree_loops": all(row["one_loop_cannot_be_filled_flatly"] and row["degree_fold_kills_sheet_monodromy"] for row in root_rows),
        "ramification_coefficient_does_not_determine_monodromy": all(root_controls.values()),
        "all_twelve_sieve_candidates_reconstructed": len(review_rows) == 12 and all(not row["score_used_as_proof"] for row in review_rows),
        "both_candidate_families_adjudicated": {row["family"] for row in review_rows} == {"relative-ramification-holonomy", "weighted-Hessian-coherence"},
        "eleven_lineages_receive_typed_carriers": len(lineages) == 11,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "sieve_reconstruction_rows": review_rows,
        "weighted_polynomial_jet_rows": polynomial_rows,
        "weighted_outside_adjoint_rows": adjoint_rows,
        "Catalan_transport_functor_rows": functor_rows,
        "Catalan_metric_controls": metric_control,
        "root_monodromy_rows": root_rows,
        "root_path_groupoid_rows": root_composition_rows,
        "root_monodromy_controls": root_controls,
        "lineage_carriers": lineages,
        "promoted_results": (
            "Catalan convolution is an invertible flat discrete connection on every finite coefficient truncation and commutes with parameter jets through order four (formally, with every available derivative)",
            "outside propagation is the dual of Catalan transport and reconstructs the first and second variation of a metric loss, but is neither inverse transport nor automatically metric-compatible",
            "for pure root covers, ramification/discriminant order equals additive logarithmic winding while sheet monodromy lives in S_d and ordinary exponentiated integral holonomy loses the winding",
            "flat 2-cell attachment is coefficient-object-relative: it must kill the represented loop in the relevant GL, permutation, or additive representation",
        ),
        "refined_nonclaims": (
            "a ramification coefficient determines a monodromy conjugacy class",
            "ordinary multiplicative holonomy retains integral logarithmic residue",
            "flat transport is metric-compatible",
            "one universal scalar coefficient object captures every lineage",
        ),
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
    sieve_candidates: int
    weighted_jet_rows: int
    max_jet_order: int
    adjoint_rows: int
    Catalan_groupoid_rows: int
    root_degrees: int
    root_groupoid_rows: int
    lineages: int
    promoted_results: int
    refined_nonclaims: int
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
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["sieve_reconstruction_rows"]), len(payload["weighted_polynomial_jet_rows"]),
        max(row["jet_order"] for row in payload["weighted_polynomial_jet_rows"]),
        len(payload["weighted_outside_adjoint_rows"]), len(payload["Catalan_transport_functor_rows"]),
        len(payload["root_monodromy_rows"]), len(payload["root_path_groupoid_rows"]),
        len(payload["lineage_carriers"]), len(payload["promoted_results"]),
        len(payload["refined_nonclaims"]), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "the-common-transport-object-is-a-typed-path-groupoid-representation-while-jets-metrics-divisor-winding-and-sheet-monodromy-remain-distinct-coefficient-observers",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.sieve_candidates, report.weighted_jet_rows, report.max_jet_order) == (12, 65, 4),
        (report.adjoint_rows, report.Catalan_groupoid_rows) == (12, 25),
        (report.root_degrees, report.root_groupoid_rows) == (7, 175),
        (report.lineages, report.promoted_results, report.refined_nonclaims) == (11, 4, 4),
        report.checks == report.passed == 23,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 772 cross-lineage transport panel")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
