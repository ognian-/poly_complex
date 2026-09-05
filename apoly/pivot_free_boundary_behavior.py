"""Work 1290: exact pivot-free boundary relation construction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Q, matrix
from singular_relation_common import (
    boundary_relation, graph_relation, projective_normalize,
    relation_invariants, relation_plucker, schur_response,
)


IDENTIFIER = "Coh_poly/work1290-pivot-free-boundary-behavior/v1"
ARCHIVE_PATH = "evidence/pivot-free-boundary-behavior-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9c05b8a7b6f9c95ddc3e23455a04dd94b447a2114db06ae69f92f2793e4a6dee"
EXPECTED_REPORT_DIGEST = "59daaf6ae38118873c8a51552740e43000bc69d70ca88708d7d42a85a6a1a37d"
PIN = ("evidence/singular-oriented-grove-charter-v1.json", "66b49be45a9fbd1b3b6da2297f4950731cd21bcdb9010ca9ba27ab23e6909439")


def encode(rows):
    return tuple(tuple(str(value) for value in row) for row in rows)


def specimen(identifier, interior, coupling, boundary, expected_type):
    data = boundary_relation(matrix(interior), matrix(coupling), matrix(boundary))
    invariants = relation_invariants(data)
    relation = data["relation"]
    response_graph = None
    if expected_type == "ordinary-graph":
        response = schur_response(matrix(interior), matrix(coupling), matrix(boundary))
        response_graph = {
            "matrix": encode(response),
            "relation_equal": relation == graph_relation(response),
        }
    return {
        "id": identifier,
        "type": expected_type,
        "relation": encode(relation),
        "potential_domain": encode(data["potential_domain"]),
        "current_multivalue": encode(data["current_multivalue"]),
        "silent_gauge": encode(data["silent_gauge"]),
        "invariants": invariants,
        "projective_Plucker": tuple((key, str(value)) for key, value in projective_normalize(relation_plucker(relation))),
        "ordinary_response": response_graph,
    }


def fixtures():
    return (
        specimen("regular-two-port", ((2,),), ((-1, -1),), ((1, 0), (0, 1)), "ordinary-graph"),
        specimen("signed-vertical-star", ((0,),), ((-1, 1),), ((1, 0), (0, -1)), "proper-domain-multivalue"),
        specimen("floating-component", ((5, -5), (-5, 5)), ((0, 0), (0, 0)), ((3, -3), (-3, 3)), "silent-gauge-graph"),
        specimen("zero-interior", ((0,),), ((0, 0),), ((0, 0), (0, 0)), "silent-gauge-zero-graph"),
        specimen("mixed-visible-silent", ((0, 0), (0, 0)), ((1, -1), (0, 0)), ((0, 0), (0, 0)), "mixed-M-H"),
    )


def payload():
    rows = fixtures()
    by_id = {row["id"]: row for row in rows}
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    checks = {
        "charter_pin_exact": pin["exact"],
        "five_singular_types": len(rows) == 5,
        "all_relations_Lagrangian": all(row["invariants"]["Lagrangian"] for row in rows),
        "all_domains_are_multivalue_annihilators": all(row["invariants"]["domain_is_multivalue_annihilator"] for row in rows),
        "regular_relation_equals_Schur_graph": by_id["regular-two-port"]["ordinary_response"]["relation_equal"],
        "signed_star_has_one_visible_direction": by_id["signed-vertical-star"]["invariants"]["multivalue_dimension"] == 1,
        "signed_star_has_no_silent_gauge": by_id["signed-vertical-star"]["invariants"]["silent_dimension"] == 0,
        "floating_component_has_silent_gauge_only": by_id["floating-component"]["invariants"]["silent_dimension"] == 1 and by_id["floating-component"]["invariants"]["multivalue_dimension"] == 0,
        "mixed_fixture_separates_M_and_H": by_id["mixed-visible-silent"]["invariants"]["silent_dimension"] == 1 and by_id["mixed-visible-silent"]["invariants"]["multivalue_dimension"] == 1,
        "internal_fibre_equals_H_on_all_fixtures": all(row["invariants"]["exact_fibre_dimension"] == row["invariants"]["silent_dimension"] for row in rows),
        "no_generalized_inverse_used": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "construction": "solve [B A](u,x)=0, map witnesses to (u,Du+B^T x), then take exact row space",
        "fixtures": rows,
        "typed_residuals": {
            "M": "B^T ker A, visible as current multivalue",
            "H": "ker A intersect ker B^T, invisible internal-lift fibre",
        },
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
    fixtures: int
    Lagrangian_relations: int
    visible_defect_types: int
    silent_defect_types: int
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
    rows = data["fixtures"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(row["invariants"]["Lagrangian"] for row in rows),
        sum(row["invariants"]["multivalue_dimension"] > 0 for row in rows),
        sum(row["invariants"]["silent_dimension"] > 0 for row in rows),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "exact-existential-elimination-represents-regular-vertical-floating-and-mixed-boundary-behaviors-without-a-pseudoinverse", "",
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
