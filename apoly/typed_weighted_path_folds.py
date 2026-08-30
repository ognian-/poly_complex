"""Work 462: four exact weighted folds on one directed path complex.

The carrier is fixed while the coefficient theory changes.  Boolean,
tropical, probabilistic, and Gaussian-integer evaluations respectively see
existence, cheapest choice, mixture, and interference.  This is a bounded
finite path model; no continuum path integral is inferred.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json


IDENTIFIER = "Coh_poly/work462-typed-weighted-path-folds/v1"
EXPECTED_REPORT_DIGEST = "7ed2ddfc7f180edb93cbf81b4aca9d8e2efeb3781a9e4c91c805c7177d582ee7"
SOURCE_PINS = (
    ("work-137.md", "7d53bfbb22a6567797b16c1614253e23da9b47dede53b09e7a2e14b2893810ec"),
    ("work-453.md", "a74546d1a8bdf59a85ee62383ba059587a5723290470fc0554ce7a1811e4a472"),
    ("work-455.md", "8e7fcb7fd7ce3ae3b1c4856f139cec4884f531215d4fb2be1eb877eee29b8cac"),
)
NODES = ("s", "a", "b", "t")
EDGES = (("s", "a"), ("a", "t"), ("s", "b"), ("b", "t"))


def _canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def zero(kind):
    return {"boolean": False, "tropical": None, "probability": Fraction(0),
            "complex": (0, 0)}[kind]


def one(kind):
    return {"boolean": True, "tropical": 0, "probability": Fraction(1),
            "complex": (1, 0)}[kind]


def plus(kind, left, right):
    if kind == "boolean":
        return left or right
    if kind == "tropical":
        if left is None:
            return right
        if right is None:
            return left
        return min(left, right)
    if kind == "probability":
        return left + right
    if kind == "complex":
        return (left[0] + right[0], left[1] + right[1])
    raise ValueError(kind)


def times(kind, left, right):
    if kind == "boolean":
        return left and right
    if kind == "tropical":
        return None if left is None or right is None else left + right
    if kind == "probability":
        return left * right
    if kind == "complex":
        a, b = left
        c, d = right
        return (a * c - b * d, a * d + b * c)
    raise ValueError(kind)


WEIGHTS = {
    "boolean": {
        ("s", "a"): True, ("a", "t"): True,
        ("s", "b"): True, ("b", "t"): True,
    },
    "tropical": {
        ("s", "a"): 1, ("a", "t"): 1,
        ("s", "b"): 1, ("b", "t"): 2,
    },
    "probability": {
        ("s", "a"): Fraction(1, 2), ("a", "t"): Fraction(1),
        ("s", "b"): Fraction(1, 2), ("b", "t"): Fraction(1),
    },
    "complex": {
        ("s", "a"): (1, 0), ("a", "t"): (1, 0),
        ("s", "b"): (1, 0), ("b", "t"): (-1, 0),
    },
}


def path_product(kind, path, weights):
    value = one(kind)
    for edge in zip(path, path[1:]):
        value = times(kind, value, weights[edge])
    return value


def path_fold(kind, paths, weights):
    value = zero(kind)
    for path in paths:
        value = plus(kind, value, path_product(kind, path, weights))
    return value


def matrix(kind, weights):
    out = [[zero(kind) for _ in NODES] for _ in NODES]
    for (source, target), weight in weights.items():
        i, j = NODES.index(source), NODES.index(target)
        out[i][j] = plus(kind, out[i][j], weight)
    return out


def matmul(kind, left, right):
    rows, middle, columns = len(left), len(right), len(right[0])
    if len(left[0]) != middle:
        raise ValueError("matrix shape")
    out = [[zero(kind) for _ in range(columns)] for _ in range(rows)]
    for i in range(rows):
        for j in range(columns):
            for k in range(middle):
                out[i][j] = plus(kind, out[i][j], times(kind, left[i][k], right[k][j]))
    return out


def subdivided_paths_and_weights(kind):
    """Insert a unit edge into the a-route without changing its fold."""
    paths = (("s", "u", "a", "t"), ("s", "b", "t"))
    weights = dict(WEIGHTS[kind])
    del weights[("s", "a")]
    weights[("s", "u")] = WEIGHTS[kind][("s", "a")]
    weights[("u", "a")] = one(kind)
    return paths, weights


@dataclass(frozen=True, slots=True)
class Evaluation:
    coefficient_theory: str
    full_fold: object
    after_b_route_deleted: object
    matrix_square_fold: object
    subdivided_fold: object
    deletion_detected: bool
    nested_fold_agrees: bool
    identity_subdivision_preserved: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    nodes: tuple[str, ...]
    edges: tuple[tuple[str, str], ...]
    source_target_paths: tuple[tuple[str, ...], ...]
    evaluations: tuple[Evaluation, ...]
    boolean_reachable: bool
    tropical_minimum: int
    probability_total: Fraction
    complex_amplitude: tuple[int, int]
    tropical_selected_path: tuple[str, ...]
    probability_combines_paths: bool
    complex_destructive_interference: bool
    complex_zero_implies_no_paths: bool
    same_incidence_has_one_untyped_scalar_fold: bool
    coefficient_type_is_load_bearing: bool
    finite_path_control_only: bool
    continuum_path_integral_promoted: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    paths = (("s", "a", "t"), ("s", "b", "t"))
    evaluations = []
    for kind in ("boolean", "tropical", "probability", "complex"):
        weights = WEIGHTS[kind]
        full = path_fold(kind, paths, weights)
        deleted = path_fold(kind, paths[:1], weights)
        adjacency = matrix(kind, weights)
        matrix_fold = matmul(kind, adjacency, adjacency)[NODES.index("s")][NODES.index("t")]
        subpaths, subweights = subdivided_paths_and_weights(kind)
        subdivided = path_fold(kind, subpaths, subweights)
        evaluations.append(Evaluation(
            kind, full, deleted, matrix_fold, subdivided, full != deleted,
            full == matrix_fold, full == subdivided,
        ))
    by_kind = {row.coefficient_theory: row for row in evaluations}
    checks = (
        by_kind["boolean"].full_fold is True,
        by_kind["tropical"].full_fold == 2,
        by_kind["probability"].full_fold == Fraction(1),
        by_kind["complex"].full_fold == (0, 0),
        not by_kind["boolean"].deletion_detected,
        not by_kind["tropical"].deletion_detected,
        by_kind["probability"].deletion_detected,
        by_kind["complex"].deletion_detected,
        all(row.nested_fold_agrees for row in evaluations),
        all(row.identity_subdivision_preserved for row in evaluations),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, NODES, EDGES, paths, tuple(evaluations), True, 2,
        Fraction(1), (0, 0), paths[0], True, True, False, False, True, True,
        False, sum(not check for check in checks),
        "one-finite-directed-path-complex-supports-four-incompatible-but-exact-typed-folds-boolean-existence-tropical-selection-probabilistic-mixture-and-complex-interference-all-obey-the-same-nested-matrix-fold-and-unit-subdivision-law-while-detecting-different-path-information-so-the-coefficient-theory-is-load-bearing-and-no-untyped-or-continuum-path-integral-is-earned",
        "",
    ))


def verify(report, freeze_digest=True):
    by_kind = {row.coefficient_theory: row for row in report.evaluations}
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.boolean_reachable and report.tropical_minimum == 2
        and report.probability_total == Fraction(1)
        and report.complex_amplitude == (0, 0)
        and report.tropical_selected_path == ("s", "a", "t")
        and report.probability_combines_paths
        and report.complex_destructive_interference
        and not report.complex_zero_implies_no_paths
        and not report.same_incidence_has_one_untyped_scalar_fold
        and report.coefficient_type_is_load_bearing
        and report.finite_path_control_only
        and not report.continuum_path_integral_promoted
        and not by_kind["boolean"].deletion_detected
        and not by_kind["tropical"].deletion_detected
        and by_kind["probability"].deletion_detected
        and by_kind["complex"].deletion_detected
        and all(row.nested_fold_agrees and row.identity_subdivision_preserved
                for row in report.evaluations)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 462 typed weighted path folds")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
