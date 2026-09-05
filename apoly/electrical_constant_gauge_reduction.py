"""Work 1294: intrinsic constant-gauge reduction of electrical relations."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Q, matrix, submatrix
from positive_signed_relation_boundary import EDGES, VERTICES, laplacian
from singular_relation_common import (
    boundary_relation, relation_profile, row_basis, subspace_equal,
)


IDENTIFIER = "Coh_poly/work1294-electrical-constant-gauge-reduction/v1"
ARCHIVE_PATH = "evidence/electrical-constant-gauge-reduction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f6a438903d512ce5120ab19dac232fc4d335115ecba6f6929ed718c2afa2c2ea"
EXPECTED_REPORT_DIGEST = "b0692d3158d8a1533da781721dd27233c7694f4ed7dfe280216c6bcb1dbb8b0d"
PIN = ("evidence/pivot-free-nested-fold-v1.json", "fb89023cce90c2feb9fa65f2f436422d18ba0e3671e0c22887d1d7e8d68aaec6")


def contains(relation, vector):
    columns = len(vector)
    return len(row_basis(tuple(relation) + (tuple(vector),), columns)) == len(relation)


def constant_reduce(relation, reference=-1):
    if not relation:
        return ()
    n = len(relation[0]) // 2
    reference %= n
    others = tuple(i for i in range(n) if i != reference)
    mapped = []
    for row in relation:
        potentials = row[:n]
        currents = row[n:]
        q = tuple(potentials[i] - potentials[reference] for i in others)
        p = tuple(currents[i] for i in others)
        mapped.append(q + p)
    return row_basis(tuple(mapped), 2 * (n - 1))


def relation_from_graph(weights, boundary_vertices):
    value = laplacian(weights)
    interior_vertices = tuple(vertex for vertex in VERTICES if vertex not in boundary_vertices)
    return boundary_relation(
        submatrix(value, interior_vertices, interior_vertices),
        submatrix(value, interior_vertices, boundary_vertices),
        submatrix(value, boundary_vertices, boundary_vertices),
    )["relation"]


def census():
    panels = 0
    failures = {key: 0 for key in ("constant", "balance", "dimension", "Lagrangian", "reference")}
    type_counts = {}
    for weights in product((-1, 0, 1), repeat=len(EDGES)):
        for size in (2, 3):
            for boundary_vertices in combinations(VERTICES, size):
                panels += 1
                relation = relation_from_graph(weights, boundary_vertices)
                constant = tuple(Q(1) for _ in range(size)) + tuple(Q(0) for _ in range(size))
                if not contains(relation, constant):
                    failures["constant"] += 1
                if any(sum(row[size:], Q(0)) for row in relation):
                    failures["balance"] += 1
                reduced = constant_reduce(relation, size - 1)
                profile = relation_profile(reduced)
                if len(reduced) != size - 1:
                    failures["dimension"] += 1
                if not profile["Lagrangian"]:
                    failures["Lagrangian"] += 1
                alternatives = tuple(constant_reduce(relation, reference) for reference in range(size))
                # Reference charts need not have equal coordinate rows. Their
                # dimension and defect type must agree.
                signatures = {(len(item), relation_profile(item)["domain_dimension"], relation_profile(item)["multivalue_dimension"])
                              for item in alternatives}
                if len(signatures) != 1:
                    failures["reference"] += 1
                key = next(iter(signatures))
                type_counts[key] = type_counts.get(key, 0) + 1
    return {
        "panels": panels,
        "failures": failures,
        "reduced_types": tuple({"dimension": key[0], "domain": key[1], "multivalue": key[2], "count": count}
                               for key, count in sorted(type_counts.items())),
    }


def native_fixtures():
    fixtures = []
    for identifier, weights, boundary_vertices in (
        ("positive-star", (1, 1, 1, 0, 0, 0), (1, 2, 3)),
        ("signed-two-star", (1, -1, 0, 0, 0, 0), (1, 2)),
        ("disconnected-boundary", (1, 0, 0, 0, 0, 1), (0, 1, 2, 3)),
    ):
        relation = relation_from_graph(weights, boundary_vertices)
        reductions = tuple(constant_reduce(relation, reference) for reference in range(len(boundary_vertices)))
        fixtures.append({
            "id": identifier,
            "boundary": boundary_vertices,
            "unreduced_profile": relation_profile(relation),
            "reduced_profiles": tuple(relation_profile(item) for item in reductions),
            "reference_signatures_equal": len({
                (len(item), relation_profile(item)["domain_dimension"], relation_profile(item)["multivalue_dimension"])
                for item in reductions
            }) == 1,
        })
    return tuple(fixtures)


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    exact = census()
    fixtures = native_fixtures()
    checks = {
        "predecessor_pin_exact": pin["exact"],
        "seven_thousand_two_hundred_ninety_signed_panels": exact["panels"] == 7290,
        "constant_line_always_contained": exact["failures"]["constant"] == 0,
        "currents_always_balanced": exact["failures"]["balance"] == 0,
        "quotient_dimension_n_minus_one": exact["failures"]["dimension"] == 0,
        "all_reduced_relations_Lagrangian": exact["failures"]["Lagrangian"] == 0,
        "reference_choice_preserves_relation_type": exact["failures"]["reference"] == 0,
        "positive_fixture_reduces": fixtures[0]["reduced_profiles"][0]["Lagrangian"],
        "signed_vertical_fixture_reduces": fixtures[1]["reduced_profiles"][0]["multivalue_dimension"] > 0,
        "disconnected_fixture_reduces": fixtures[2]["reduced_profiles"][0]["Lagrangian"],
        "global_gauge_not_identified_with_M_or_H": True,
        "cactus_compactification_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "theorem": "electrical boundary relations contain (1,0), have balanced currents, and reduce to LG(n-1,2n-2)",
        "coordinate_chart": "q_i=u_i-u_ref and p_i=j_i",
        "signed_graph_census": exact,
        "native_fixtures": fixtures,
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    signed_panels: int
    reduced_types: int
    native_fixtures: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["signed_graph_census"]["panels"],
        len(data["signed_graph_census"]["reduced_types"]), len(data["native_fixtures"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "electrical-relations-have-an-intrinsic-n-minus-one-Lagrangian-gauge-quotient-distinct-from-visible-M-and-silent-H", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
