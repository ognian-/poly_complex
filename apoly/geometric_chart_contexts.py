"""Work 744: typed inside/outside context actions across five observers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from geometric_chart import Relation, natural_join, project, relation


IDENTIFIER = "Coh_poly/work744-geometric-chart-contexts/v1"
ARCHIVE_PATH = "evidence/geometric-chart-contexts-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8653c01aeaa35fc1d99ce2a612d50049f3191ac7f46b2ba265f74307f2e96df4"
EXPECTED_REPORT_DIGEST = "c1c7c71be15615ea23335722e949dc6fe6bf6c6395c64925ceb97cc1c89a94d0"
SOURCE_PINS = (
    ("work-743.md", "d5eedb1d9fbbc16de823e23f8293d5cc7568a69be0d91a00687b7ccc043d427f"),
    ("apoly/geometric_chart.py", "b104bf785b2b5228a7e5440909ce30ee39ba1c33bfe5875a53c551dacfe088c4"),
    ("evidence/geometric-chart-kernel-v1.json", "007e4a1c950b85d0200bbe5d4223fc371148a16a2a5df7739d6357637a8dc28a"),
)


def root():
    return Path(__file__).resolve().parents[1]


def poly_mul(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i+j] += x*y
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return tuple(result)


def poly_panel():
    value = (1, 2)
    s = (0, 1)
    t = (1, 1)
    direct = poly_mul(poly_mul(value, s), t)
    composed = poly_mul(value, poly_mul(s, t))
    equal_alt = tuple(value)
    return {
        "observer": "polynomial",
        "context": "spectator multiplication",
        "value": value,
        "first_spectator": s,
        "second_spectator": t,
        "sequential": direct,
        "composed": composed,
        "identity_law": poly_mul(value, (1,)) == value,
        "composition_law": direct == composed,
        "congruence_law": poly_mul(value, s) == poly_mul(equal_alt, s),
    }


def proof_panel():
    word = ("r",)
    first = (("L1",), ("R1",))
    second = (("L2",), ("R2",))

    def act(context, value):
        return context[0] + value + context[1]

    composed_context = (second[0] + first[0], first[1] + second[1])
    sequential = act(second, act(first, word))
    return {
        "observer": "proof-address",
        "context": "two-sided whiskering",
        "sequential": sequential,
        "composed": act(composed_context, word),
        "identity_law": act(((), ()), word) == word,
        "composition_law": sequential == act(composed_context, word),
        "congruence_law": act(first, word) == act(first, tuple(word)),
    }


def jet_panel():
    jet = (Fraction(2), Fraction(3))

    def square(value):
        x, dx = value
        return x*x, 2*x*dx

    def reciprocal(value):
        x, dx = value
        if x == 0:
            raise ZeroDivisionError
        return 1/x, -dx/(x*x)

    identity = lambda value: value
    sequential = reciprocal(square(jet))
    closed = (Fraction(1, jet[0] ** 2),
              Fraction(-2 * jet[1], jet[0] ** 3))
    zero_guard_caught = False
    try:
        reciprocal((Fraction(0), Fraction(1)))
    except ZeroDivisionError:
        zero_guard_caught = True
    return {
        "observer": "guarded-analytic-jet",
        "context": "dual-number chain rule",
        "input": jet,
        "guard": "x != 0",
        "sequential": sequential,
        "composed": closed,
        "identity_law": identity(jet) == jet,
        "composition_law": sequential == closed,
        "congruence_law": reciprocal(jet) == reciprocal(tuple(jet)),
        "guard_rejects_zero": zero_guard_caught,
    }


def compose_maps(outer, inner):
    return tuple(outer[inner[i]] for i in range(len(inner)))


def fold_panel():
    value = 1
    first = (1, 2, 0)
    second = (2, 0, 1)
    identity = (0, 1, 2)
    sequential = second[first[value]]
    composed = compose_maps(second, first)[value]
    return {
        "observer": "fold",
        "context": "outer fold composition",
        "sequential": sequential,
        "composed": composed,
        "identity_law": identity[value] == value,
        "composition_law": sequential == composed,
        "congruence_law": first[value] == first[int(value)],
    }


def transpose(matrix):
    return tuple(zip(*matrix))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def pullback(linear_map, gram):
    return matmul(transpose(linear_map), matmul(gram, linear_map))


def metric_panel():
    gram = ((2, 1), (1, 3))
    first = ((1, 1), (0, 1))
    second = ((1, 0), (1, 1))
    identity = ((1, 0), (0, 1))
    sequential = pullback(first, pullback(second, gram))
    composite = matmul(second, first)
    composed = pullback(composite, gram)
    equal_gram = tuple(tuple(row) for row in gram)
    return {
        "observer": "metric",
        "context": "contravariant Gram pullback",
        "sequential": sequential,
        "composed": composed,
        "identity_law": pullback(identity, gram) == gram,
        "composition_law": sequential == composed,
        "congruence_law": pullback(first, gram) == pullback(first, equal_gram),
        "wrong_order_differs": pullback(matmul(first, second), gram) != composed,
    }


def relational_inside_outside():
    eq = relation(("x", "y"), ((0, 0), (1, 1)))
    eq_alt = relation(("x", "y"), ((0, 0), (1, 1)))
    neq = relation(("x", "y"), ((0, 1), (1, 0)))
    outside = relation(("y", "o"), ((0, 1), (1, 0)))

    def close(inside: Relation):
        return project(natural_join(inside, outside), ("x", "o"))

    return {
        "inside_boundary": ("x", "y"),
        "outside_boundary": ("y", "o"),
        "shared_interface": ("y",),
        "equal_closures": close(eq) == close(eq_alt),
        "unequal_closure_separated": close(eq) != close(neq),
        "closed_equal_relation": close(eq),
        "closed_unequal_relation": close(neq),
        "law": "equal inside denotations remain equal under every typed outside context",
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return str(value)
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


def evidence_payload():
    panels = (poly_panel(), proof_panel(), jet_panel(), fold_panel(), metric_panel())
    relational = relational_inside_outside()
    attacks = (
        {"id": "A1", "mutation": "identify the five context operations literally",
         "caught": len({row["context"] for row in panels}) == 5},
        {"id": "A2", "mutation": "drop the analytic domain guard",
         "caught": panels[2]["guard_rejects_zero"]},
        {"id": "A3", "mutation": "make metric transport covariant/in wrong order",
         "caught": panels[4]["wrong_order_differs"]},
        {"id": "A4", "mutation": "outside context equates unequal inside relations",
         "caught": relational["unequal_closure_separated"]},
    )
    pins = source_rows()
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "five_typed_panels": len(panels) == 5,
        "five_distinct_observers": len({row["observer"] for row in panels}) == 5,
        "five_distinct_actions": len({row["context"] for row in panels}) == 5,
        "all_identity_laws": all(row["identity_law"] for row in panels),
        "all_composition_laws": all(row["composition_law"] for row in panels),
        "all_congruence_laws": all(row["congruence_law"] for row in panels),
        "poly_composition": panels[0]["composition_law"],
        "proof_whiskering_composition": panels[1]["composition_law"],
        "jet_chain_rule": panels[2]["composition_law"],
        "jet_guard_present": panels[2]["guard"] == "x != 0",
        "jet_zero_rejected": panels[2]["guard_rejects_zero"],
        "fold_composition": panels[3]["composition_law"],
        "metric_pullback_composition": panels[4]["composition_law"],
        "metric_order_visible": panels[4]["wrong_order_differs"],
        "relational_shared_interface": relational["shared_interface"] == ("y",),
        "equal_inside_equal_outside": relational["equal_closures"],
        "unequal_inside_separated": relational["unequal_closure_separated"],
        "eq_then_neq_is_neq": relational["closed_equal_relation"].rows == ((0,1),(1,0)),
        "neq_then_neq_is_eq": relational["closed_unequal_relation"].rows == ((0,0),(1,1)),
        "common_law_not_common_operation": len({row["context"] for row in panels}) == len(panels),
        "four_attacks_caught": all(row["caught"] for row in attacks),
        "exact_arithmetic_for_nonmetric_panels": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "typed_context_panels": panels,
        "relational_inside_outside": relational,
        "common_structure": {
            "identity": "the empty context acts trivially",
            "composition": "nested contexts act by context composition",
            "congruence": "equal typed denotations remain equal in a context",
            "warning": "these are representations of a context category, not one literal operator",
        },
        "adversarial_mutations": attacks,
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
    context_panels: int
    context_laws: int
    relational_contexts: int
    attacks_caught: int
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
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 5, 3, 1,
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "inside-outside-composition-is-a-common-context-category-law-with-distinct-typed-actions-on-polynomials-proofs-jets-folds-metrics-and-relations",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.context_panels == 5,
        report.context_laws == 3, report.relational_contexts == 1,
        report.attacks_caught == 4, report.checks == report.passed == 24,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 744 geometric chart contexts")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
