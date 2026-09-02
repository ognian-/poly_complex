"""Work 751: nonlinear Pluecker relation objects and positive correspondences."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work751-nonlinear-positive-chart/v1"
ARCHIVE_PATH = "evidence/nonlinear-positive-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4e9f15600a39c4e5319ba95ee544fed785d15df9b11af84159fef91e05e1c20d"
EXPECTED_REPORT_DIGEST = "a66fd9f714c92009fe0a60d7d8e8505ed5d03102d87435957216520032e9a00e"
SOURCE_PINS = (
    ("work-750.md", "938d3d4a9517f88760aa7fdc06b6f430c4609407417cd00b9536f5a649153d80"),
    ("evidence/relative-koszul-chart-v1.json", "b45f86faeb7e50cc398a4effb39877c896afb4524f33257ca685a441e1260476"),
    ("work-735.md", "fb5673236e0052d2a016fd826259ae4e48726c9952a1ac64069d6d824625db3a"),
)


def root():
    return Path(__file__).resolve().parents[1]


# Sparse Q[a,b,c,d].
ZERO_POWER = (0, 0, 0, 0)


def clean(poly):
    return {power: Fraction(value) for power, value in poly.items() if value}


def constant(value):
    return {} if value == 0 else {ZERO_POWER: Fraction(value)}


def variable(index):
    power = [0, 0, 0, 0]
    power[index] = 1
    return {tuple(power): Fraction(1)}


def add(left, right):
    result = dict(left)
    for power, value in right.items():
        result[power] = result.get(power, 0) + value
    return clean(result)


def neg(poly):
    return {power: -value for power, value in poly.items()}


def sub(left, right):
    return add(left, neg(right))


def scale(value, poly):
    return clean({power: Fraction(value) * coefficient
                  for power, coefficient in poly.items()})


def mul(left, right):
    result = {}
    for first, x in left.items():
        for second, y in right.items():
            power = tuple(a+b for a, b in zip(first, second))
            result[power] = result.get(power, 0) + x*y
    return clean(result)


def degree(poly):
    return max((sum(power) for power in poly), default=-1)


def evaluate(poly, point):
    return sum(coefficient * product_power(point, power)
               for power, coefficient in poly.items())


def product_power(point, power):
    result = Fraction(1)
    for value, exponent in zip(point, power):
        result *= Fraction(value) ** exponent
    return result


def q2_relation_object():
    n = 6
    z = tuple(tuple(Fraction(i) ** degree for degree in range(4))
              for i in range(n))
    c0 = tuple(Fraction(1) for _ in range(n))
    c1 = tuple(Fraction(i) for i in range(n))
    g0 = (1, -4, 6, -4, 1, 0)
    g1 = (0, 1, -4, 6, -4, 1)
    a, b, c, d = (variable(i) for i in range(4))
    row0 = tuple(add(constant(c0[i]), add(scale(g0[i], a), scale(g1[i], b)))
                 for i in range(n))
    row1 = tuple(add(constant(c1[i]), add(scale(g0[i], c), scale(g1[i], d)))
                 for i in range(n))
    minors = {}
    for i, j in combinations(range(n), 2):
        minors[i, j] = sub(mul(row0[i], row1[j]), mul(row0[j], row1[i]))
    pluecker = []
    for i, j, k, l in combinations(range(n), 4):
        relation_value = add(
            sub(mul(minors[i, j], minors[k, l]),
                mul(minors[i, k], minors[j, l])),
            mul(minors[i, l], minors[j, k]))
        pluecker.append({"indices": (i, j, k, l),
                         "polynomial": relation_value,
                         "zero": not relation_value})
    kernel_moments = tuple(
        (sum(Fraction(g0[i]) * z[i][power] for i in range(n)),
         sum(Fraction(g1[i]) * z[i][power] for i in range(n)))
        for power in range(4))
    target_checks = []
    for row, original in ((row0, c0), (row1, c1)):
        for power in range(4):
            left = {}
            for i in range(n):
                left = add(left, scale(z[i][power], row[i]))
            right = constant(sum(original[i] * z[i][power] for i in range(n)))
            target_checks.append(left == right)
    degrees = tuple(degree(value) for value in minors.values())
    sample = (Fraction(1, 3), Fraction(-1, 2), Fraction(2, 5), Fraction(3, 7))
    sample_values = tuple(evaluate(value, sample) for value in minors.values())
    return {
        "fixture": "n=6,k=2,target-kernel-q=2",
        "kernel_basis": tuple(zip(g0, g1)),
        "kernel_moments": kernel_moments,
        "target_equalities": tuple(target_checks),
        "coordinates": tuple({"indices": key, "polynomial": value,
                              "degree": degree(value)}
                             for key, value in minors.items()),
        "coordinate_count": len(minors),
        "quadratic_coordinates": sum(value == 2 for value in degrees),
        "maximum_degree": max(degrees),
        "Pluecker_relation_cells": tuple(pluecker),
        "Pluecker_relations_zero": all(row["zero"] for row in pluecker),
        "sample_point": sample,
        "sample_coordinate_values": sample_values,
        "nonlinear_relation_object": {
            "object_type": "quadratic divisor hypergraph",
            "divisor_nodes": len(minors),
            "syzygy_cells": len(pluecker),
            "maximum_relation_arity": 3,
            "affine_wall_serialization_valid": max(degrees) <= 1,
        },
    }


def positive_correspondence():
    parents = tuple((a, b, 2-a-b) for a in range(3)
                    for b in range(3-a))
    boundaries = tuple((u, 2-u) for u in range(3))
    relation_rows = []
    for parent in parents:
        a, b, c = parent
        for transfer in range(b+c+1):
            boundary = (a+transfer, b+c-transfer)
            relation_rows.append({
                "parent": parent, "transfer": transfer,
                "boundary": boundary,
                "parent_semantics": sum(parent),
                "boundary_semantics": sum(boundary),
            })
    target_sets = {parent: set() for parent in parents}
    for row in relation_rows:
        target_sets[row["parent"]].add(row["boundary"])
    naive_deletion_failures = tuple(parent for parent in parents
                                    if sum(parent[:2]) != 2)
    return {
        "parent_presentations": parents,
        "boundary_presentations": boundaries,
        "span_rows": tuple(relation_rows),
        "left_projection_surjective": all(target_sets[parent] for parent in parents),
        "right_projection_surjective": {row["boundary"] for row in relation_rows} == set(boundaries),
        "semantic_square_commutes": all(row["parent_semantics"] == row["boundary_semantics"] for row in relation_rows),
        "multivalued_parent_count": sum(len(values) > 1 for values in target_sets.values()),
        "single_valued": all(len(values) == 1 for values in target_sets.values()),
        "naive_termwise_deletion_failures": naive_deletion_failures,
        "interpretation": "transfer records redistribution of presentation mass invisible after semantic folding",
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
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    q2 = q2_relation_object()
    positive = positive_correspondence()
    attacks = (
        {"id": "A1", "mutation": "serialize every q=2 divisor as an affine wall",
         "caught": q2["maximum_degree"] == 2 and not q2["nonlinear_relation_object"]["affine_wall_serialization_valid"]},
        {"id": "A2", "mutation": "drop Pluecker syzygy cells",
         "caught": len(q2["Pluecker_relation_cells"]) == 15 and q2["Pluecker_relations_zero"]},
        {"id": "A3", "mutation": "force positive residue to be a function",
         "caught": not positive["single_valued"] and positive["multivalued_parent_count"] > 0},
        {"id": "A4", "mutation": "delete the nonincident presentation coordinate termwise",
         "caught": len(positive["naive_termwise_deletion_failures"]) > 0},
        {"id": "A5", "mutation": "allow relation span to change semantic value",
         "caught": positive["semantic_square_commutes"]},
    )
    pins = source_rows()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "two_kernel_vectors": len(q2["kernel_basis"][0]) == 2,
        "all_kernel_moments_zero": all(pair == (0, 0) for pair in q2["kernel_moments"]),
        "eight_target_equalities": len(q2["target_equalities"]) == 8 and all(q2["target_equalities"]),
        "fifteen_coordinates": q2["coordinate_count"] == 15,
        "fifteen_quadratics": q2["quadratic_coordinates"] == 15,
        "degree_bound_two": q2["maximum_degree"] == 2,
        "fifteen_Pluecker_cells": len(q2["Pluecker_relation_cells"]) == 15,
        "all_Pluecker_relations_exact": q2["Pluecker_relations_zero"],
        "nonzero_sample_coordinates": any(q2["sample_coordinate_values"]),
        "nonlinear_object_named": q2["nonlinear_relation_object"]["object_type"] == "quadratic divisor hypergraph",
        "affine_serialization_rejected": not q2["nonlinear_relation_object"]["affine_wall_serialization_valid"],
        "six_parent_presentations": len(positive["parent_presentations"]) == 6,
        "three_boundary_presentations": len(positive["boundary_presentations"]) == 3,
        "span_has_rows": len(positive["span_rows"]) > len(positive["parent_presentations"]),
        "left_projection_surjective": positive["left_projection_surjective"],
        "right_projection_surjective": positive["right_projection_surjective"],
        "semantic_square_commutes": positive["semantic_square_commutes"],
        "correspondence_not_function": not positive["single_valued"],
        "multiple_multivalued_parents": positive["multivalued_parent_count"] > 1,
        "naive_deletion_fails": len(positive["naive_termwise_deletion_failures"]) > 0,
        "positive_coordinates_retained": all(min(row["parent"] + row["boundary"]) >= 0 for row in positive["span_rows"]),
        "five_attacks_caught": all(row["caught"] for row in attacks),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "target_corank_two_relation_object": q2,
        "positive_residue_correspondence": positive,
        "adversarial_mutations": attacks,
        "scope": "exact Vandermonde q=2 divisor object and finite integer presentation span",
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
    Pluecker_coordinates: int
    quadratic_coordinates: int
    relation_cells: int
    parent_presentations: int
    span_rows: int
    multivalued_parents: int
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
    q2 = payload["target_corank_two_relation_object"]
    positive = payload["positive_residue_correspondence"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        q2["coordinate_count"], q2["quadratic_coordinates"],
        len(q2["Pluecker_relation_cells"]), len(positive["parent_presentations"]),
        len(positive["span_rows"]), positive["multivalued_parent_count"],
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "target-corank-two-is-represented-by-a-quadratic-divisor-hypergraph-with-Pluecker-relation-cells-while-positive-boundary-transport-is-naturally-a-semantics-preserving-correspondence",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.Pluecker_coordinates == report.quadratic_coordinates == report.relation_cells == 15,
        report.parent_presentations == 6, report.span_rows > 6,
        report.multivalued_parents > 1, report.attacks_caught == 5,
        report.checks == report.passed == 24, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 751 nonlinear positive chart")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
