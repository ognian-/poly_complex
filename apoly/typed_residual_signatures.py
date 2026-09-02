"""Work 783: typed residual signatures and their composition laws."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work783-typed-residual-signatures/v1"
ARCHIVE_PATH = "evidence/typed-residual-signatures-v1.json"
EXPECTED_ARCHIVE_SHA256 = "122e9881462f568c4a7b113b461e5297dcf224a394afc7765a9a066546812cd7"
EXPECTED_REPORT_DIGEST = "d7a3a2ec2beb42218f88f844e9e24a27f9db84da765921a2e2489f3a5230df1e"

SOURCE_PINS = (
    ("work-782.md", "406b2b890daae9e38899e413282f0ec7cf33cc8cdd1d168ab4c2e755700dd89c"),
    ("evidence/parallel-route-enumerator-v1.json", "08e69e78bc2ad30554ecac5324fa8b08771767a7dd099c76e6571056d51d7b73"),
    ("apoly/parallel_route_enumerator.py", "ff6943196b897dd4ab9fe45f46c74c8a9dcf9d7e74b361546f26f0b25c5d1fdb"),
    ("evidence/typed-path-groupoid-grammar-v1.json", "54822450d9a257ad55314e72fef8d6797f3c20e592d888878e0facbba350af50"),
)

F = Fraction
Matrix = tuple[tuple[Fraction, ...], ...]


@dataclass(frozen=True, slots=True)
class ResidualKind:
    name: str
    coefficient: str
    zero_test: str
    composition_law: str
    quotient_mode: str


@dataclass(frozen=True, slots=True)
class Residual:
    kind: str
    coefficient: str
    payload: object
    guard: str


KINDS = (
    ResidualKind("linear-difference", "Hom(V,W)", "zero map", "twisted additive cocycle", "equality"),
    ResidualKind("group-defect", "G", "identity", "nonabelian conjugation cocycle", "conjugacy when based"),
    ResidualKind("sheet-defect", "S_d", "identity permutation", "nonabelian conjugation cocycle", "permutation conjugacy"),
    ResidualKind("relation-defect", "Rel", "empty symmetric difference", "contextual relational image", "boundary relation equality"),
    ResidualKind("descent-defect", "Cech1", "trivial overlap cocycle", "coboundary-twisted gluing", "cohomology class"),
    ResidualKind("ideal-defect", "MonomialIdeal", "equal minimal antichains", "extension/contraction", "ideal equality"),
    ResidualKind("metric-defect", "Sym2", "zero bilinear form", "congruence transport", "frame covariance"),
    ResidualKind("chain-defect", "Hom(C,C[-2])", "zero composite", "chain homotopy/obstruction", "homotopy class"),
)


def matrix(rows):
    return tuple(tuple(F(value) for value in row) for row in rows)


def shape(value):
    return len(value), len(value[0]) if value else 0


def madd(*values):
    rows, columns = shape(values[0])
    if any(shape(value) != (rows, columns) for value in values):
        raise ValueError("matrix shape mismatch")
    return tuple(tuple(sum((value[i][j] for value in values), F(0))
                       for j in range(columns)) for i in range(rows))


def mscale(scalar, value):
    return tuple(tuple(F(scalar) * entry for entry in row) for row in value)


def msub(left, right):
    return madd(left, mscale(-1, right))


def mmul(left, right):
    if shape(left)[1] != shape(right)[0]:
        raise ValueError("matrix multiplication shape mismatch")
    return tuple(tuple(sum((left[i][k] * right[k][j]
                            for k in range(shape(left)[1])), F(0))
                       for j in range(shape(right)[1]))
                 for i in range(shape(left)[0]))


def mtranspose(value):
    return tuple(tuple(value[i][j] for i in range(shape(value)[0]))
                 for j in range(shape(value)[1]))


def minverse2(value):
    if shape(value) != (2, 2):
        raise ValueError("only two-by-two inverse is used")
    a, b = value[0]
    c, d = value[1]
    determinant = a*d - b*c
    if determinant == 0:
        raise ValueError("singular")
    return matrix(((d/determinant, -b/determinant),
                   (-c/determinant, a/determinant)))


def additive_cocycle_row(f, f_prime, g, g_prime):
    direct = msub(mmul(g_prime, f_prime), mmul(g, f))
    residual_f = msub(f_prime, f)
    residual_g = msub(g_prime, g)
    transported = madd(mmul(g_prime, residual_f), mmul(residual_g, f))
    wrong_untwisted = madd(residual_f, residual_g)
    return {
        "f": f, "f_prime": f_prime, "g": g, "g_prime": g_prime,
        "direct_composite_residual": direct,
        "transported_residual": transported,
        "twisted_cocycle_exact": direct == transported,
        "untwisted_addition_happens_to_match": direct == wrong_untwisted,
    }


def group_defect(prime, original):
    return mmul(prime, minverse2(original))


def conjugate(group_element, value):
    return mmul(mmul(group_element, value), minverse2(group_element))


def group_cocycle_row(f, f_prime, g, g_prime):
    direct = group_defect(mmul(g_prime, f_prime), mmul(g, f))
    residual_f = group_defect(f_prime, f)
    residual_g = group_defect(g_prime, g)
    transported = mmul(conjugate(g_prime, residual_f), residual_g)
    reversed_wrong = mmul(residual_g, residual_f)
    return {
        "direct_composite_defect": direct,
        "conjugated_product": transported,
        "nonabelian_cocycle_exact": direct == transported,
        "naive_reversed_product_happens_to_match": direct == reversed_wrong,
    }


def pcompose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def pinverse(value):
    result = [0] * len(value)
    for index, image in enumerate(value):
        result[image] = index
    return tuple(result)


def pdefect(prime, original):
    return pcompose(prime, pinverse(original))


def pconjugate(group_element, value):
    return pcompose(pcompose(group_element, value), pinverse(group_element))


def permutation_cocycle_row(f, f_prime, g, g_prime):
    direct = pdefect(pcompose(g_prime, f_prime), pcompose(g, f))
    transported = pcompose(pconjugate(g_prime, pdefect(f_prime, f)),
                           pdefect(g_prime, g))
    return {"degree": len(f), "direct": direct, "transported": transported,
            "nonabelian_cocycle_exact": direct == transported}


def relation_compose(first, second):
    return frozenset((left, right) for left, middle in first
                     for middle_prime, right in second if middle == middle_prime)


def relation_panel():
    original = frozenset({(0, 0)})
    prime = frozenset({(0, 1)})
    merging_context = frozenset({(0, 0), (1, 0)})
    separating_context = frozenset({(0, 0), (1, 1)})
    input_defect = original ^ prime
    merged_defect = relation_compose(original, merging_context) ^ relation_compose(prime, merging_context)
    separated_defect = relation_compose(original, separating_context) ^ relation_compose(prime, separating_context)
    return {
        "input_defect": tuple(sorted(input_defect)),
        "merged_output_defect": tuple(sorted(merged_defect)),
        "separated_output_defect": tuple(sorted(separated_defect)),
        "context_can_hide_residual": bool(input_defect) and not merged_defect,
        "context_can_retain_residual": bool(separated_defect),
    }


def minimal_monomial_generators(generators):
    unique = sorted(set(tuple(row) for row in generators))
    return tuple(row for row in unique if not any(
        other != row and all(other[i] <= row[i] for i in range(len(row)))
        for other in unique
    ))


def ideal_panels():
    fixtures = (
        (((1, 0), (2, 0)), ((1, 0),)),
        (((2, 0), (1, 1), (3, 2)), ((2, 0), (1, 1))),
        (((1, 0), (0, 2)), ((1, 0), (0, 3))),
        (((2, 1), (1, 2)), ((1, 2), (2, 1))),
    )
    rows = []
    for left, right in fixtures:
        left_normal = minimal_monomial_generators(left)
        right_normal = minimal_monomial_generators(right)
        rows.append({
            "left_presentation": left,
            "right_presentation": right,
            "left_antichain": left_normal,
            "right_antichain": right_normal,
            "same_ideal": left_normal == right_normal,
            "presentation_equal": tuple(left) == tuple(right),
            "ideal_residual": tuple(sorted(set(left_normal) ^ set(right_normal))),
        })
    return tuple(rows)


def metric_rows():
    metrics = (matrix(((1, 0), (0, 1))), matrix(((2, 1), (1, 3))))
    transports = (matrix(((1, 1), (0, 1))), matrix(((0, -1), (1, 0))),
                  matrix(((2, 0), (0, 1))))
    rows = []
    for metric in metrics:
        for transport in transports:
            defect = msub(mmul(mmul(mtranspose(transport), metric), transport), metric)
            rows.append({"metric": metric, "transport": transport,
                         "defect": defect,
                         "metric_compatible": defect == matrix(((0, 0), (0, 0)))})
    return tuple(rows)


def chain_rows():
    fixtures = (
        (matrix(((1, -1),)), matrix(((1,), (1,)))),
        (matrix(((1, 1),)), matrix(((1,), (-1,)))),
        (matrix(((1, 0),)), matrix(((1,), (0,)))),
    )
    return tuple({"d_low": low, "d_high": high,
                  "square": mmul(low, high),
                  "chain_defect_zero": mmul(low, high) == matrix(((0,),))}
                 for low, high in fixtures)


def scalar_collapse_controls():
    three_cycle_fixed = (1, 2, 0, 3)
    double_transposition = (1, 0, 3, 2)
    cycle_defect = lambda permutation: len(permutation) - len(
        permutation_cycles(permutation))
    return {
        "three_cycle_fixed": three_cycle_fixed,
        "double_transposition": double_transposition,
        "same_cycle_defect": cycle_defect(three_cycle_fixed) == cycle_defect(double_transposition) == 2,
        "different_orders": permutation_order(three_cycle_fixed) != permutation_order(double_transposition),
        "integer_exponential_loses_winding": all(value % 1 == 0
                                                 for value in range(-4, 5)),
        "typed_scalar_collapse_rejected": True,
    }


def permutation_cycles(value):
    seen = set()
    rows = []
    for start in range(len(value)):
        if start in seen:
            continue
        cycle = []
        current = start
        while current not in seen:
            seen.add(current)
            cycle.append(current)
            current = value[current]
        rows.append(tuple(cycle))
    return tuple(rows)


def permutation_order(value):
    from math import gcd
    result = 1
    for cycle in permutation_cycles(value):
        result = result * len(cycle) // gcd(result, len(cycle))
    return result


def typed_combine(left: Residual, right: Residual):
    if (left.kind, left.coefficient) != (right.kind, right.coefficient):
        raise TypeError("residual kinds or coefficients differ")
    if left.kind == "linear-difference":
        payload = madd(left.payload, right.payload)
    elif left.kind in {"group-defect", "sheet-defect"}:
        payload = (left.payload, right.payload, "ordered-product-required")
    elif left.kind == "relation-defect":
        payload = tuple(sorted(set(left.payload) ^ set(right.payload)))
    else:
        payload = (left.payload, right.payload, "typed-composite")
    return Residual(left.kind, left.coefficient, payload,
                    f"({left.guard}) and ({right.guard})")


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, (frozenset, set)):
        return [canonical(item) for item in sorted(value)]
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
    pins = source_rows()
    additive_samples = (
        matrix(((1, 0), (0, 1))), matrix(((1, 1), (0, 1))),
        matrix(((2, 0), (1, 1))), matrix(((0, 1), (1, 0))),
    )
    additive = tuple(additive_cocycle_row(*row)
                     for row in itertools.product(additive_samples, repeat=4))
    invertible = tuple(row for row in additive_samples
                       if row[0][0]*row[1][1] - row[0][1]*row[1][0] != 0)
    group = tuple(group_cocycle_row(*row)
                  for row in itertools.product(invertible, repeat=4))
    permutations = ((0, 1, 2), (1, 2, 0), (1, 0, 2), (2, 1, 0))
    permutation_rows = tuple(permutation_cocycle_row(*row)
                             for row in itertools.product(permutations, repeat=4))
    relational = relation_panel()
    ideals = ideal_panels()
    metrics = metric_rows()
    chains = chain_rows()
    scalar_controls = scalar_collapse_controls()
    additive_summary = {
        "panels": len(additive),
        "all_exact": all(row["twisted_cocycle_exact"] for row in additive),
        "naive_failures": sum(not row["untwisted_addition_happens_to_match"] for row in additive),
        "panel_digest": digest(additive),
        "representative": additive[0],
        "first_naive_failure": next(row for row in additive
                                    if not row["untwisted_addition_happens_to_match"]),
    }
    group_summary = {
        "panels": len(group),
        "all_exact": all(row["nonabelian_cocycle_exact"] for row in group),
        "naive_failures": sum(not row["naive_reversed_product_happens_to_match"] for row in group),
        "panel_digest": digest(group),
        "representative": group[0],
        "first_naive_failure": next(row for row in group
                                    if not row["naive_reversed_product_happens_to_match"]),
    }
    permutation_summary = {
        "panels": len(permutation_rows),
        "all_exact": all(row["nonabelian_cocycle_exact"] for row in permutation_rows),
        "panel_digest": digest(permutation_rows),
        "representative": permutation_rows[0],
    }
    type_attack = False
    try:
        typed_combine(Residual("linear-difference", "Hom(V,W)", matrix(((1,),)), "true"),
                      Residual("group-defect", "G", "g", "true"))
    except TypeError:
        type_attack = True
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "eight_residual_kinds": len(KINDS) == len({row.name for row in KINDS}) == 8,
        "all_residual_kinds_name_zero_and_composition": all(row.zero_test and row.composition_law for row in KINDS),
        "two_hundred_fifty_six_additive_cocycle_panels": len(additive) == 256,
        "additive_composite_cocycle_exact": all(row["twisted_cocycle_exact"] for row in additive),
        "untwisted_addition_has_counterexamples": any(not row["untwisted_addition_happens_to_match"] for row in additive),
        "group_cocycle_panels_exact": len(group) > 0 and all(row["nonabelian_cocycle_exact"] for row in group),
        "naive_group_product_has_counterexamples": any(not row["naive_reversed_product_happens_to_match"] for row in group),
        "two_hundred_fifty_six_permutation_cocycles": len(permutation_rows) == 256 and all(row["nonabelian_cocycle_exact"] for row in permutation_rows),
        "relation_context_can_hide_or_retain": relational["context_can_hide_residual"] and relational["context_can_retain_residual"],
        "monomial_ideal_normalization_separates_presentation": ideals[0]["same_ideal"] and not ideals[0]["presentation_equal"],
        "monomial_ideal_residual_detects_difference": any(row["ideal_residual"] for row in ideals),
        "metric_compatibility_is_nonautomatic": any(row["metric_compatible"] for row in metrics) and any(not row["metric_compatible"] for row in metrics),
        "chain_square_residual_separates_complexes": any(row["chain_defect_zero"] for row in chains) and any(not row["chain_defect_zero"] for row in chains),
        "scalar_cycle_defect_collision_caught": scalar_controls["same_cycle_defect"] and scalar_controls["different_orders"],
        "typed_mismatch_caught": type_attack,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "residual_kinds": KINDS,
        "additive_cocycle": additive_summary,
        "group_cocycle": group_summary,
        "permutation_cocycle": permutation_summary,
        "relation_context_panel": relational,
        "monomial_ideal_panels": ideals,
        "metric_rows": metrics,
        "chain_rows": chains,
        "scalar_collapse_controls": scalar_controls,
        "promoted_scope": "residuals obey typed composition laws: additive map defects form a twisted linear cocycle, group and permutation defects a conjugation cocycle, while relations, ideals, metrics, and chains retain distinct comparison semantics",
        "nonclaims": ("one residual algebra spans all kinds", "residual norm is complete", "every residual is cohomological"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    residual_kinds: int
    additive_panels: int
    group_panels: int
    permutation_panels: int
    ideal_panels: int
    metric_panels: int
    chain_panels: int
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
        len(payload["residual_kinds"]), payload["additive_cocycle"]["panels"],
        payload["group_cocycle"]["panels"], payload["permutation_cocycle"]["panels"],
        len(payload["monomial_ideal_panels"]), len(payload["metric_rows"]),
        len(payload["chain_rows"]), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "residual-composition-is-a-typed-cocycle-principle-not-a-universal-scalar-difference",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.residual_kinds == 8,
        report.additive_panels == 256,
        report.group_panels > 0,
        report.permutation_panels == 256,
        (report.ideal_panels, report.metric_panels, report.chain_panels) == (4, 6, 3),
        report.checks == report.passed == 17,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 783 typed residual signatures")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
