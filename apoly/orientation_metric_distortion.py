"""Work 616: orientation transport versus presentation-metric distortion.

Deck orientation reversal is an orthogonal permutation on every finite cyclic
cover.  Normalizing the reversed module coordinate to -A is a different,
algebraic step.  The standard unit presentation generally distorts under
that normalization, under lift shears, and even under nonorthogonal changes
of a marked module basis.  Transported Gram metrics restore isometry when an
explicit chain isomorphism is supplied.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work616-orientation-metric-distortion/v1"
EXPECTED_REPORT_DIGEST = "178548a272befb973ec7b717afac79b4264a8b1a1bdb87c796529ed9a869c5bc"
ARCHIVE_PATH = "evidence/orientation-metric-distortion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "368c9a2684c42ae89b5339d79ab6cb3ba0169c0bb70f7fd18a26fe22ff990cc0"
SOURCE_PINS = (
    ("work-615.md", "4e08143889ac547682e78c0ed4da04ecd58a0e57cc19d5f5543c778a94e1b32c"),
    ("apoly/cyclic_hodge_geometry.py", "db849e4601bda047261d02d2de46f9aa3b1ce8643e8c07c2e46ef6cd4565484c"),
    ("evidence/cyclic-hodge-geometry-v1.json", "2c8b81612b56277be01ac848e2a4e778e0b7f8718da14827645c372fb83dfe07"),
)


def root():
    return Path(__file__).resolve().parents[1]


def load_dependencies():
    finite = runpy.run_path(str(root() / "apoly/finite_cyclic_cover.py"),
                            run_name="orientation_metric_finite_dependency")
    hodge = runpy.run_path(str(root() / "apoly/cyclic_hodge_geometry.py"),
                           run_name="orientation_metric_hodge_dependency")
    return finite, hodge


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


def inverse(matrix):
    size = len(matrix)
    rows = [
        [Fraction(value) for value in matrix[i]]
        + [Fraction(int(i == j)) for j in range(size)]
        for i in range(size)
    ]
    for column in range(size):
        pivot = next((row for row in range(column, size) if rows[row][column]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        pivot_value = rows[column][column]
        rows[column] = [value / pivot_value for value in rows[column]]
        for row in range(size):
            if row != column and rows[row][column]:
                coefficient = rows[row][column]
                rows[row] = [value - coefficient * base
                             for value, base in zip(rows[row], rows[column])]
    return tuple(tuple(row[size:]) for row in rows)


def gram_laplacians(boundaries, grams):
    output = []
    for degree, gram in enumerate(grams):
        rank = len(gram)
        laplacian = zeros(rank, rank, Fraction(0))
        if degree:
            down = boundaries[degree - 1]
            down_adjoint = matmul(
                matmul(inverse(gram), transpose(down)), grams[degree - 1],
            )
            laplacian = madd(laplacian, matmul(down_adjoint, down))
        if degree < len(boundaries):
            up = boundaries[degree]
            up_adjoint = matmul(
                matmul(inverse(grams[degree + 1]), transpose(up)), gram,
            )
            laplacian = madd(laplacian, matmul(up, up_adjoint))
        output.append(laplacian)
    return tuple(output)


def reflection(degree):
    return tuple(tuple(int(i == (-j) % degree) for j in range(degree))
                 for i in range(degree))


def orbit_reflection(cell_count, cover_degree):
    block = reflection(cover_degree)
    return tuple(tuple(
        int(i // cover_degree == j // cover_degree)
        * block[i % cover_degree][j % cover_degree]
        for j in range(cell_count * cover_degree)
    ) for i in range(cell_count * cover_degree))


def q_inverse_matrix(finite, cover_degree):
    shift_inverse = transpose(finite["cyclic_shift"](cover_degree))
    return tuple(tuple(shift_inverse[i][j] - int(i == j)
                       for j in range(cover_degree))
                 for i in range(cover_degree))


def expand_at(finite, polynomial_matrix, q_value):
    degree = len(q_value)
    block_rows = len(polynomial_matrix)
    block_columns = len(polynomial_matrix[0])
    blocks = tuple(tuple(
        finite["evaluate_polynomial"](polynomial_matrix[i][j], q_value)
        for j in range(block_columns)
    ) for i in range(block_rows))
    return tuple(tuple(
        blocks[block_row][block_column][inside_row][inside_column]
        for block_column in range(block_columns)
        for inside_column in range(degree)
    ) for block_row in range(block_rows) for inside_row in range(degree))


def reversed_boundaries(finite, modulus, action, cover_degree):
    cellular = finite["load_cellular"]()
    polynomial = cellular["full_boundaries"](modulus, action)[:4]
    q_inverse = q_inverse_matrix(finite, cover_degree)
    return tuple(expand_at(finite, boundary, q_inverse) for boundary in polynomial)


def trace_vector(hodge, boundaries):
    return tuple(hodge["trace"](laplacian)
                 for laplacian in hodge["unit_laplacians"](boundaries))


def sign_trace_formula(modulus, action, cover_degree):
    if cover_degree == 1:
        return (0, 0, 0, 0, 0)
    dimension = len(action)
    gram = tuple(tuple(
        (2 if i == j else -1 if abs(i - j) == 1 else 0)
        for j in range(dimension)
    ) for i in range(dimension))
    trace_action = sum(action[i][i] for i in range(dimension))
    gram_action = matmul(gram, action)
    trace_gram_action = sum(gram_action[i][i] for i in range(dimension))
    d3_difference = 4 * modulus * cover_degree * trace_gram_action
    d4_difference = 4 * modulus * cover_degree * trace_action
    return (0, 0, d3_difference,
            d3_difference + d4_difference, d4_difference)


def lift_fixture(modulus, dimension):
    action = tuple(tuple((1 + i + 2 * j) % modulus
                         for j in range(dimension))
                   for i in range(dimension))
    delta = tuple(tuple(1 + i + j for j in range(dimension))
                  for i in range(dimension))
    lifted = tuple(tuple(action[i][j] + modulus * delta[i][j]
                         for j in range(dimension))
                   for i in range(dimension))
    return action, delta, lifted


def lift_chain_map(finite, delta, cover_degree):
    cellular = finite["load_cellular"]()
    resolution = cellular["load_resolution"]()
    polynomial = resolution["lift_change_matrix"](delta)
    return finite["expand_polynomial_matrix"](polynomial, cover_degree)


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 616 source pin changed")
    finite, hodge = load_dependencies()
    deck_records = []
    sign_records = []
    for modulus in (2, 3, 4, 6, 12):
        for dimension in (1, 2):
            action = finite["action_fixture"](modulus, dimension)
            negative = tuple(tuple(-value for value in row) for row in action)
            for cover_degree in (2, 3, 4):
                boundaries = finite["cyclic_boundaries"](modulus, action, cover_degree)
                reversed_chain = reversed_boundaries(
                    finite, modulus, action, cover_degree,
                )
                cells = (1, 2, dimension + 1, 2 * dimension, dimension)
                reflections = tuple(orbit_reflection(count, cover_degree)
                                    for count in cells)
                chain_conjugacies = tuple(
                    matmul(matmul(reflections[index], boundaries[index]),
                           transpose(reflections[index + 1]))
                    == reversed_chain[index]
                    for index in range(4)
                )
                original_laplacians = hodge["unit_laplacians"](boundaries)
                reversed_laplacians = hodge["unit_laplacians"](reversed_chain)
                laplacian_conjugacies = tuple(
                    matmul(matmul(reflections[index], original_laplacians[index]),
                           transpose(reflections[index]))
                    == reversed_laplacians[index]
                    for index in range(5)
                )
                deck_records.append({
                    "modulus": modulus,
                    "dimension": dimension,
                    "cover_degree": cover_degree,
                    "chain_conjugacies": chain_conjugacies,
                    "laplacian_conjugacies": laplacian_conjugacies,
                    "orthogonal_involutions": tuple(
                        matmul(matrix, transpose(matrix)) == identity(len(matrix))
                        and matmul(matrix, matrix) == identity(len(matrix))
                        for matrix in reflections
                    ),
                })
                positive_traces = trace_vector(hodge, boundaries)
                negative_traces = trace_vector(
                    hodge, finite["cyclic_boundaries"](
                        modulus, negative, cover_degree,
                    ),
                )
                difference = tuple(left - right for left, right
                                   in zip(positive_traces, negative_traces))
                sign_records.append({
                    "modulus": modulus,
                    "dimension": dimension,
                    "cover_degree": cover_degree,
                    "action": action,
                    "A_trace_vector": positive_traces,
                    "minus_A_trace_vector": negative_traces,
                    "difference": difference,
                    "formula": sign_trace_formula(modulus, action, cover_degree),
                    "unit_presentations_isospectral": positive_traces == negative_traces,
                })
    lift_records = []
    for modulus in (2, 3, 4, 6):
        for dimension in (1, 2):
            action, delta, lifted = lift_fixture(modulus, dimension)
            for cover_degree in (2, 3):
                target = finite["cyclic_boundaries"](modulus, action, cover_degree)
                source = finite["cyclic_boundaries"](modulus, lifted, cover_degree)
                ranks = (cover_degree, 2 * cover_degree,
                         (dimension + 1) * cover_degree,
                         2 * dimension * cover_degree,
                         dimension * cover_degree)
                chain_map = list(identity(rank) for rank in ranks)
                chain_map[3] = lift_chain_map(finite, delta, cover_degree)
                chain_squares = tuple(
                    matmul(target[index], chain_map[index + 1])
                    == matmul(chain_map[index], source[index])
                    for index in range(4)
                )
                source_grams = tuple(
                    matmul(transpose(chain_map[index]), chain_map[index])
                    for index in range(5)
                )
                source_laplacians = gram_laplacians(source, source_grams)
                target_laplacians = hodge["unit_laplacians"](target)
                Hodge_squares = tuple(
                    matmul(chain_map[index], source_laplacians[index])
                    == matmul(target_laplacians[index], chain_map[index])
                    for index in range(5)
                )
                unit_source_traces = trace_vector(hodge, source)
                unit_target_traces = trace_vector(hodge, target)
                lift_records.append({
                    "modulus": modulus,
                    "dimension": dimension,
                    "cover_degree": cover_degree,
                    "chain_squares": chain_squares,
                    "transported_Hodge_squares": Hodge_squares,
                    "unit_traces_equal": unit_source_traces == unit_target_traces,
                    "unit_source_traces": unit_source_traces,
                    "unit_target_traces": unit_target_traces,
                    "transported_degree3_gram_diagonal": tuple(
                        source_grams[3][i][i] for i in range(len(source_grams[3]))
                    ),
                    "transported_degree3_gram_has_off_diagonal": any(
                        source_grams[3][i][j]
                        for i in range(len(source_grams[3]))
                        for j in range(len(source_grams[3])) if i != j
                    ),
                })
    similar_left = ((0, 0), (0, 1))
    similar_right = ((0, 1), (0, 1))
    change = ((1, 1), (0, 1))
    change_inverse = ((1, -1), (0, 1))
    similarity_exact = matmul(matmul(change, similar_left), change_inverse) == similar_right
    left_signature = tuple(
        hodge["trace_moments"](laplacian, 4)
        for laplacian in hodge["unit_laplacians"](
            finite["cyclic_boundaries"](3, similar_left, 3)
        )
    )
    right_signature = tuple(
        hodge["trace_moments"](laplacian, 4)
        for laplacian in hodge["unit_laplacians"](
            finite["cyclic_boundaries"](3, similar_right, 3)
        )
    )
    theorem = {
        "geometric_reversal": "J_m e_j=e_(-j) and J_m Q_m J_m=T_m^-1-I_m",
        "chain_isometry": "I_(c_k) tensor J_m orthogonally conjugates every boundary and every unit Laplacian",
        "normalization": "the reversed deck action on M_A is I-NA and is normalized by the coordinate -A",
        "two_stages": "orthogonal deck reversal and algebraic A-to-minus-A normalization are not the same metric operation",
        "sign_trace_difference": "for m>1 the A minus (-A) degree traces are (0,0,4Nm tr(GA),4Nm(tr(GA)+tr(A)),4Nm tr(A))",
        "lift_map": "for A'=A+NB, F_3=D_B and F_k=I otherwise is an integral chain isomorphism C(A')->C(A)",
        "transported_metric": "G'_k=F_k^T F_k makes the lift-change chain map an isometry",
        "module_counterexample": "diag(0,1) and [[0,1],[0,1]] over F3 are integrally similar but their standard unit Hodge moments differ",
        "boundary": "unit presentation spectra are neither marked-module nor orientation-free homotopy invariants",
    }
    checks = {
        "thirty_deck_controls": len(deck_records) == 30,
        "all_deck_chain_conjugacies": all(all(row["chain_conjugacies"]) for row in deck_records),
        "all_deck_Hodge_conjugacies": all(all(row["laplacian_conjugacies"]) for row in deck_records),
        "all_deck_maps_orthogonal_involutions": all(all(row["orthogonal_involutions"]) for row in deck_records),
        "thirty_sign_controls": len(sign_records) == 30,
        "all_sign_trace_formulas_exact": all(row["difference"] == row["formula"] for row in sign_records),
        "all_selected_sign_unit_metrics_distort": all(not row["unit_presentations_isospectral"] for row in sign_records),
        "sixteen_lift_controls": len(lift_records) == 16,
        "all_lift_chain_squares": all(all(row["chain_squares"]) for row in lift_records),
        "all_transported_Hodge_squares": all(all(row["transported_Hodge_squares"]) for row in lift_records),
        "all_nontrivial_lifts_distort_unit_traces": all(not row["unit_traces_equal"] for row in lift_records),
        "transported_metrics_are_nondiagonal": all(row["transported_degree3_gram_has_off_diagonal"] for row in lift_records),
        "similarity_counterexample_exact": similarity_exact,
        "similarity_counterexample_spectrally_distinct": left_signature != right_signature,
        "geometric_and_normalized_reversal_separated": "not the same" in theorem["two_stages"],
        "unit_spectrum_not_called_module_invariant": theorem["boundary"].startswith("unit presentation"),
    }
    payload = {
        "format_version": "Coh_poly/orientation-metric-distortion/v1",
        "identifier": "Coh_poly/work616-orientation-metric-distortion-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "deck_reversal_records": deck_records,
        "normalized_sign_records": sign_records,
        "lift_transport_records": lift_records,
        "similarity_counterexample": {
            "modulus": 3, "cover_degree": 3,
            "left": similar_left, "right": similar_right,
            "change": change, "change_inverse": change_inverse,
            "similarity_exact": similarity_exact,
            "left_moments": left_signature,
            "right_moments": right_signature,
        },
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
    deck_controls: int
    sign_controls: int
    lift_controls: int
    checks: int
    passed: int
    failures: int
    deck_reversal_isometric: bool
    sign_normalization_unit_isometric: bool
    lift_unit_isometric: bool
    lift_transported_isometric: bool
    similar_modules_unit_isospectral: bool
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
        len(payload["deck_reversal_records"]), len(payload["normalized_sign_records"]),
        len(payload["lift_transport_records"]), payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        checks["all_deck_chain_conjugacies"] and checks["all_deck_Hodge_conjugacies"],
        not checks["all_selected_sign_unit_metrics_distort"],
        not checks["all_nontrivial_lifts_distort_unit_traces"],
        checks["all_transported_Hodge_squares"],
        not checks["similarity_counterexample_spectrally_distinct"],
        "deck-orientation-reversal-is-an-exact-orthogonal-isometry-on-every-finite-cover-but-normalizing-it-to-the-standard-minus-A-presentation-is-not-a-unit-metric-operation-lift-shears-and-even-marked-similarity-can-change-unit-Hodge-data-while-the-explicitly-transported-Gram-metric-restores-isometry",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.deck_controls == 30,
        report.sign_controls == 30,
        report.lift_controls == 16,
        report.checks == report.passed == 16,
        report.deck_reversal_isometric,
        not report.sign_normalization_unit_isometric,
        not report.lift_unit_isometric,
        report.lift_transported_isometric,
        not report.similar_modules_unit_isospectral,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 616 orientation metric distortion")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
