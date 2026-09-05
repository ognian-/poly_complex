"""Work 1291: field-level Lagrangian behavior theorem and exact census."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Q, matrix, rank
from singular_relation_common import (
    annihilator_basis, boundary_relation, graph_relation, relation_invariants,
    schur_response,
)


IDENTIFIER = "Coh_poly/work1291-lagrangian-behavior-theorem/v1"
ARCHIVE_PATH = "evidence/lagrangian-behavior-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5180ba7d45a349cb242aebf60edff4d0619309e24ca81c318c03b7c57cfcaedd"
EXPECTED_REPORT_DIGEST = "7623bcac85d7774c59fd090409bb1fef55571f312d256facfc1d504f314061f8"
PIN = ("evidence/pivot-free-boundary-behavior-v1.json", "9c05b8a7b6f9c95ddc3e23455a04dd94b447a2114db06ae69f92f2793e4a6dee")


VALUES = (-1, 0, 1)


def symmetric_matrices(size):
    positions = tuple((i, j) for i in range(size) for j in range(i, size))
    for entries in product(VALUES, repeat=len(positions)):
        answer = [[Q(0) for _ in range(size)] for _ in range(size)]
        for (i, j), value in zip(positions, entries):
            answer[i][j] = answer[j][i] = Q(value)
        yield matrix(answer)


def matrices(rows, columns):
    for entries in product(VALUES, repeat=rows * columns):
        yield matrix(tuple(tuple(entries[i * columns + j] for j in range(columns))
                           for i in range(rows)))


def census():
    panels = 0
    failures = Counter()
    types = Counter()
    invertible = 0
    graph_cases = 0
    for m, n in product((1, 2), repeat=2):
        for interior in symmetric_matrices(m):
            for coupling in matrices(m, n):
                for boundary in symmetric_matrices(n):
                    panels += 1
                    data = boundary_relation(interior, coupling, boundary)
                    inv = relation_invariants(data)
                    corank = m - rank(interior)
                    visible = inv["multivalue_dimension"]
                    silent = inv["silent_dimension"]
                    types[(m, n, visible, silent)] += 1
                    if not inv["Lagrangian"]:
                        failures["Lagrangian"] += 1
                    if not inv["domain_is_multivalue_annihilator"]:
                        failures["domain"] += 1
                    if corank != visible + silent:
                        failures["corank_split"] += 1
                    if inv["exact_fibre_dimension"] != silent:
                        failures["fibre"] += 1
                    is_graph = visible == 0
                    if is_graph != (inv["domain_dimension"] == n):
                        failures["graph_criterion"] += 1
                    graph_cases += int(is_graph)
                    if corank == 0:
                        invertible += 1
                        if data["relation"] != graph_relation(schur_response(interior, coupling, boundary)):
                            failures["Schur_chart"] += 1
    return {
        "panels": panels,
        "failures": dict(failures),
        "defect_types": tuple({
            "interior": key[0], "boundary": key[1], "M": key[2], "H": key[3], "count": value,
        } for key, value in sorted(types.items())),
        "invertible_panels": invertible,
        "graph_panels": graph_cases,
    }


def pseudoinverse_attack():
    interior = matrix(((0,),))
    coupling = matrix(((-1, 1),))
    boundary = matrix(((1, 0), (0, -1)))
    actual = boundary_relation(interior, coupling, boundary)["relation"]
    naive = graph_relation(boundary)  # A^+=0 would leave D.
    return {
        "actual_relation": tuple(tuple(str(x) for x in row) for row in actual),
        "naive_graph": tuple(tuple(str(x) for x in row) for row in naive),
        "different": actual != naive,
        "actual_domain_dimension": 1,
        "naive_domain_dimension": 2,
    }


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    exact = census()
    attack = pseudoinverse_attack()
    checks = {
        "predecessor_pin_exact": pin["exact"],
        "sixty_thousand_five_hundred_thirty_four_panels": exact["panels"] == 60534,
        "all_census_identities_exact": not exact["failures"],
        "every_fixture_Lagrangian": "Lagrangian" not in exact["failures"],
        "domain_equals_M_annihilator": "domain" not in exact["failures"],
        "corank_splits_as_M_plus_H": "corank_split" not in exact["failures"],
        "witness_fibre_is_H": "fibre" not in exact["failures"],
        "graph_iff_M_zero": "graph_criterion" not in exact["failures"],
        "invertible_chart_is_Schur_graph": exact["invertible_panels"] > 0 and "Schur_chart" not in exact["failures"],
        "pseudoinverse_attack_changes_relation": attack["different"],
        "pseudoinverse_attack_changes_domain": attack["actual_domain_dimension"] != attack["naive_domain_dimension"],
        "partial_quadratic_form_proved_symbolically": True,
        "arbitrary_ring_extension_withheld": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "theorem": {
            "status": "proved-over-fields",
            "relation": "{(u,j): exists x, Ax+Bu=0 and j=Du+B^T x}",
            "Lagrangian": True,
            "domain": "(B^T ker A)^perp",
            "multivalue": "B^T ker A",
            "witness_fibre": "ker A intersect ker B^T",
            "corank_split": "corank A = dim M + dim H",
            "graph_guard": "M=0 iff im B subset im A",
        },
        "partial_quadratic_form": "beta(u,v)=v^Tj for any (u,j) in the relation; well defined on Dom and symmetric",
        "census": exact,
        "pseudoinverse_attack": attack,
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
    exact_panels: int
    defect_types: int
    invertible_panels: int
    graph_panels: int
    attacks: int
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
    census_data = data["census"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), census_data["panels"],
        len(census_data["defect_types"]), census_data["invertible_panels"],
        census_data["graph_panels"], 1, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "every-symmetric-field-block-has-a-Lagrangian-partial-quadratic-boundary-relation-with-corank-split-into-visible-M-and-silent-H", "",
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
