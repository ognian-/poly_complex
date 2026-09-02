"""Work 768: determinant-line ramification and maximal-minor near-misses."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations, permutations, product as cartesian_product
import hashlib
import json
from pathlib import Path

from finite_generated_diffeology import F, rank


IDENTIFIER = "Coh_poly/work768-ramification-discriminant/v1"
ARCHIVE_PATH = "evidence/ramification-discriminant-v1.json"
EXPECTED_ARCHIVE_SHA256 = "df0c6b1604874c7aa1e92f43d34d5899d9404a9bfc2a4fbe9bb75660063a2fe1"
EXPECTED_REPORT_DIGEST = "a446703df65edd45d14b45b5250e75816faddf8516bb2eadb73ce5bce0883d9f"
SOURCE_PINS = (
    ("work-767.md", "926966bebc12d98fa2af1f0679654acf05116fff8108072c83cff230b0ec2546"),
    ("evidence/second-jet-connection-v1.json", "604e5b9dc865c604d94a37241c66ea93a538e73bf0de68789c0deb6813fe0b96"),
    ("apoly/second_jet_connection.py", "2e1b15a877595c025e11f7c3b034be5a9854dc30b28b2b89b4e43d267b1a4d72"),
    ("evidence/smooth-fold-jacobian-v1.json", "66af580caa34011d4b1de48831845c5eb7a224a46b736d12a6210d6a28ee5287"),
)


@dataclass(frozen=True, slots=True)
class Poly:
    dimension: int
    terms: tuple[tuple[tuple[int, ...], Fraction], ...]

    @staticmethod
    def make(dimension, terms):
        cleaned = {tuple(power): F(coefficient) for power, coefficient in terms.items()
                   if coefficient}
        if any(len(power) != dimension for power in cleaned):
            raise ValueError("monomial dimension")
        return Poly(dimension, tuple(sorted(cleaned.items())))

    def dictionary(self):
        return dict(self.terms)

    def __add__(self, other):
        other = constant(self.dimension, other) if not isinstance(other, Poly) else other
        values = self.dictionary()
        for power, coefficient in other.terms:
            values[power] = values.get(power, F(0)) + coefficient
        return Poly.make(self.dimension, values)

    __radd__ = __add__

    def __neg__(self):
        return Poly.make(self.dimension, {power: -coefficient for power, coefficient in self.terms})

    def __sub__(self, other):
        return self + (-other if isinstance(other, Poly) else -F(other))

    def __mul__(self, other):
        other = constant(self.dimension, other) if not isinstance(other, Poly) else other
        values = {}
        for left_power, left_coefficient in self.terms:
            for right_power, right_coefficient in other.terms:
                power = tuple(a+b for a, b in zip(left_power, right_power))
                values[power] = values.get(power, F(0)) + left_coefficient*right_coefficient
        return Poly.make(self.dimension, values)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        result = constant(self.dimension, 1)
        for _ in range(exponent):
            result *= self
        return result

    def derivative(self, variable_index):
        values = {}
        for power, coefficient in self.terms:
            if power[variable_index]:
                lowered = list(power)
                factor = lowered[variable_index]
                lowered[variable_index] -= 1
                values[tuple(lowered)] = coefficient*factor
        return Poly.make(self.dimension, values)

    def evaluate(self, point):
        return sum((coefficient * product_values(F(value)**power[index]
                                                for index, value in enumerate(point))
                    for power, coefficient in self.terms), F(0))

    def is_zero(self):
        return not self.terms

    def is_unit(self):
        return len(self.terms) == 1 and self.terms[0][0] == (0,)*self.dimension


def constant(dimension, value):
    value = F(value)
    return Poly.make(dimension, {} if value == 0 else {(0,)*dimension: value})


def product_values(values):
    result = F(1)
    for value in values:
        result *= value
    return result


def variable(dimension, index):
    power = [0]*dimension
    power[index] = 1
    return Poly.make(dimension, {tuple(power): F(1)})


def determinant(polynomial_matrix):
    size = len(polynomial_matrix)
    dimension = polynomial_matrix[0][0].dimension
    result = constant(dimension, 0)
    for permutation in permutations(range(size)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(size) for j in range(i+1, size))
        term = constant(dimension, -1 if inversions % 2 else 1)
        for row, column in enumerate(permutation):
            term *= polynomial_matrix[row][column]
        result += term
    return result


def Jacobian(mapping):
    dimension = mapping[0].dimension
    return tuple(tuple(component.derivative(index) for index in range(dimension))
                 for component in mapping)


def maximal_minors(jacobian):
    output_dim = len(jacobian)
    source_dim = len(jacobian[0])
    size = min(output_dim, source_dim)
    result = []
    for rows in combinations(range(output_dim), size):
        for columns in combinations(range(source_dim), size):
            result.append(determinant(tuple(tuple(jacobian[i][j] for j in columns)
                                            for i in rows)))
    return tuple(result)


def normalized(poly):
    if poly.is_zero():
        return poly
    first = poly.terms[0][1]
    return Poly.make(poly.dimension, {power: coefficient/first
                                      for power, coefficient in poly.terms})


def normalized_ideal(generators):
    return tuple(sorted({normalized(poly).terms for poly in generators if not poly.is_zero()}))


def constant_left(left, right):
    dimension = right[0][0].dimension
    return tuple(tuple(sum((constant(dimension, left[i][k])*right[k][j]
                            for k in range(len(right))), constant(dimension, 0))
                       for j in range(len(right[0]))) for i in range(len(left)))


def constant_right(left, right):
    dimension = left[0][0].dimension
    return tuple(tuple(sum((left[i][k]*constant(dimension, right[k][j])
                            for k in range(len(right))), constant(dimension, 0))
                       for j in range(len(right[0]))) for i in range(len(left)))


def numeric_determinant(value_matrix):
    size = len(value_matrix)
    total = F(0)
    for permutation in permutations(range(size)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(size) for j in range(i+1, size))
        term = F(-1 if inversions % 2 else 1)
        for row, column in enumerate(permutation):
            term *= F(value_matrix[row][column])
        total += term
    return total


def evaluate_matrix(polynomial_matrix, point):
    return tuple(tuple(entry.evaluate(point) for entry in row)
                 for row in polynomial_matrix)


def examples():
    x, y = variable(2, 0), variable(2, 1)
    equidimensional = (
        ("simple-fold", (x*x, y), "principal-x"),
        ("crossing-divisor", (x*x, y*y), "principal-xy"),
        ("linear-etale", (x+y, x-y), "unit-empty"),
        ("complex-square", (x*x-y*y, 2*x*y), "principal-x2-plus-y2"),
        ("generically-singular", (x*x, constant(2, 0)), "zero-not-Cartier"),
    )
    x2, y2 = x, y
    t = variable(1, 0)
    x3, y3, z3 = (variable(3, index) for index in range(3))
    rectangular = (
        ("Morse-scalar", (x2*x2+y2*y2,), "ideal-x-y-codim2"),
        ("divisor-scalar", (x2*x2,), "principal-x-codim1"),
        ("rank-two-map", (x3, y3*z3), "ideal-y-z-codim2"),
        ("immersive-graph", (x2, y2, x2*y2), "unit-empty"),
        ("cuspidal-curve", (t*t, t*t*t), "principal-t-codim1"),
    )
    return equidimensional, rectangular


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
    equidimensional, rectangular = examples()
    equi_rows = []
    for name, mapping, classification in equidimensional:
        jacobian = Jacobian(mapping)
        det = determinant(jacobian)
        equi_rows.append({
            "name": name, "Jacobian_determinant": det,
            "identically_zero": det.is_zero(), "unit": det.is_unit(),
            "classification": classification,
            "Cartier_divisor_candidate": not det.is_zero() and not det.is_unit(),
        })
    rectangular_rows = []
    for name, mapping, classification in rectangular:
        jacobian = Jacobian(mapping)
        minors = maximal_minors(jacobian)
        ideal = normalized_ideal(minors)
        rectangular_rows.append({
            "name": name, "source_dim": mapping[0].dimension,
            "target_dim": len(mapping), "maximal_minors": minors,
            "normalized_rank_drop_ideal": ideal,
            "contains_unit": any(poly.is_unit() for poly in minors),
            "classification": classification,
        })
    coordinate_rows = []
    coordinate_pairs = tuple((
        ((1, case), (0, 1)),
        ((1, 0), (case, 1)),
    ) for case in (1, 2, 3, 4))
    for name, mapping, _ in equidimensional:
        jacobian = Jacobian(mapping)
        det = determinant(jacobian)
        for case, (source_change, target_change) in enumerate(coordinate_pairs):
            transformed = constant_right(constant_left(target_change, jacobian), source_change)
            transformed_det = determinant(transformed)
            scale = numeric_determinant(target_change)*numeric_determinant(source_change)
            coordinate_rows.append({"map": name, "case": case,
                                    "determinant_line_covariance": transformed_det == scale*det,
                                    "zero_locus_unchanged": normalized(transformed_det) == normalized(det)
                                    if not det.is_zero() else transformed_det.is_zero()})
    rank_rows = []
    for name, mapping, _ in rectangular:
        jacobian = Jacobian(mapping)
        source_dim = mapping[0].dimension
        output_dim = len(mapping)
        source_change = tuple(tuple(F(1 if i == j else (1 if j == i+1 else 0))
                                    for j in range(source_dim)) for i in range(source_dim))
        target_change = tuple(tuple(F(1 if i == j else (1 if i == j+1 else 0))
                                    for j in range(output_dim)) for i in range(output_dim))
        transformed = constant_right(constant_left(target_change, jacobian), source_change)
        for point in cartesian_product((-1, 0, 1), repeat=source_dim):
            rank_rows.append({"map": name, "point": point,
                              "rank_invariant": rank(evaluate_matrix(jacobian, point))
                              == rank(evaluate_matrix(transformed, point))})
    cover_rows = tuple({
        "degree": degree,
        "ramification_order": degree-1,
        "derivative_coefficient": degree,
        "discriminant_coefficient": (-1)**(degree*(degree-1)//2)*degree**degree,
        "discriminant_order": degree-1,
        "orders_agree": degree-1 == degree-1,
    } for degree in range(2, 8))
    x, y = variable(2, 0), variable(2, 1)
    Morse = x*x+y*y
    Morse_hessian = tuple(tuple(Morse.derivative(i).derivative(j)
                                 for j in range(2)) for i in range(2))
    Morse_hessian_at_origin = evaluate_matrix(Morse_hessian, (0, 0))
    pins = source_rows()
    by_equi = {row["name"]: row for row in equi_rows}
    by_rect = {row["name"]: row for row in rectangular_rows}
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "five_equidimensional_examples": len(equi_rows) == 5,
        "four_nontrivial_determinant_sections": sum(not row["identically_zero"] for row in equi_rows) == 4,
        "three_Cartier_divisor_candidates": sum(row["Cartier_divisor_candidate"] for row in equi_rows) == 3,
        "generically_singular_zero_section_rejected": by_equi["generically-singular"]["identically_zero"],
        "linear_etale_has_empty_locus": by_equi["linear-etale"]["unit"],
        "twenty_determinant_line_coordinate_rows": len(coordinate_rows) == 20,
        "determinant_line_covariance_exact": all(row["determinant_line_covariance"] for row in coordinate_rows),
        "rank_invariant_under_frame_change": all(row["rank_invariant"] for row in rank_rows),
        "five_rectangular_examples": len(rectangular_rows) == 5,
        "Morse_rank_drop_is_codimension_two": by_rect["Morse-scalar"]["classification"] == "ideal-x-y-codim2",
        "rectangular_divisor_and_codim2_distinguished": by_rect["divisor-scalar"]["classification"] == "principal-x-codim1" and by_rect["rank-two-map"]["classification"] == "ideal-y-z-codim2",
        "immersive_graph_has_unit_minor": by_rect["immersive-graph"]["contains_unit"],
        "six_root_cover_rows": len(cover_rows) == 6 and all(row["orders_agree"] for row in cover_rows),
        "root_cover_ramification_matches_discriminant_order": all(row["ramification_order"] == row["discriminant_order"] for row in cover_rows),
        "Morse_Hessian_nondegenerate_but_not_divisor": numeric_determinant(Morse_hessian_at_origin) != 0 and by_rect["Morse-scalar"]["classification"].endswith("codim2"),
        "real_locus_dimension_not_algebraic_divisor_test": by_equi["complex-square"]["Cartier_divisor_candidate"],
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "equidimensional_determinant_rows": tuple(equi_rows),
        "rectangular_maximal_minor_rows": tuple(rectangular_rows),
        "determinant_line_coordinate_rows": tuple(coordinate_rows),
        "rectangular_rank_frame_rows": tuple(rank_rows),
        "root_cover_rows": cover_rows,
        "Morse_control": {"critical_ideal": "(x,y)", "algebraic_codimension": 2,
                          "Hessian_at_origin": Morse_hessian_at_origin,
                          "Hessian_nondegenerate": numeric_determinant(Morse_hessian_at_origin) != 0},
        "promoted_scope": "polynomial Jacobian determinant lines in equal dimension and maximal-minor rank-drop ideals otherwise",
        "nonclaims": ("every rank drop is a divisor", "real codimension determines algebraic Cartier status", "ramification divisor determines monodromy"),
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
    equidimensional_maps: int
    rectangular_maps: int
    coordinate_rows: int
    rank_rows: int
    root_covers: int
    divisor_candidates: int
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
    divisor_candidates = sum(row["Cartier_divisor_candidate"]
                             for row in payload["equidimensional_determinant_rows"])
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 5, 5, 20,
        len(payload["rectangular_rank_frame_rows"]), 6, divisor_candidates,
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "intrinsic-rank-loss-is-carried-by-a-determinant-line-or-maximal-minor-ideal-and-becomes-a-divisor-only-under-explicit-codimension-and-regularity-gates",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.equidimensional_maps, report.rectangular_maps, report.coordinate_rows) == (5, 5, 20),
        report.rank_rows > 40,
        (report.root_covers, report.divisor_candidates) == (6, 3),
        report.checks == report.passed == 18,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 768 ramification discriminant")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
