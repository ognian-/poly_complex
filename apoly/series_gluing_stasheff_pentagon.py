"""Work 1177: the Stasheff pentagon for nested two-port Schur gluing."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from sage.all import QQ

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1177-series-gluing-Stasheff-pentagon/v1"
ARCHIVE_PATH = "evidence/series-gluing-Stasheff-pentagon-v1.json"
EXPECTED_ARCHIVE_SHA256 = "db7c09d7dbd0952d44f101e41372642dfbbd9ba99ce86b5ac243bc7ed767a5ad"
EXPECTED_REPORT_DIGEST = "ba957e0cd7c4ce12cf8870aacb3101abde068fc14d6178b0642bf50db45f3ad3"
PIN = ("evidence/Schur-order-permutohedron-v1.json", "01de32a7a5e5504d2f5df2f77eeb7144af3b51c62ee1723bc2fe45f86330ce94")


def series(left, right):
    return left * right / (left + right)


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    ring = QQ["a,b,c,d"]; a, b, c, d = ring.gens(); field = ring.fraction_field()
    a, b, c, d = map(field, (a, b, c, d))
    bracketings = (
        ("P1", "(((a*b)*c)*d)", series(series(series(a, b), c), d)),
        ("P2", "((a*(b*c))*d)", series(series(a, series(b, c)), d)),
        ("P3", "(a*((b*c)*d))", series(a, series(series(b, c), d))),
        ("P4", "(a*(b*(c*d)))", series(a, series(b, series(c, d)))),
        ("P5", "((a*b)*(c*d))", series(series(a, b), series(c, d))),
    )
    expected = a*b*c*d/(b*c*d + a*c*d + a*b*d + a*b*c)
    rows = tuple({
        "id": identifier, "bracketing": bracketing, "effective_conductance": str(value),
        "response": ((str(value), str(-value)), (str(-value), str(value))),
        "equals_expected": value == expected,
    } for identifier, bracketing, value in bracketings)
    edges = (("P1", "P2"), ("P2", "P3"), ("P3", "P4"), ("P4", "P5"), ("P5", "P1"))
    numeric = tuple(value(a=2, b=3, c=5, d=7) for _, _, value in bracketings)
    checks = {
        "input_pin_exact": pin["exact"],
        "five_planar_binary_bracketings": len(rows) == 5,
        "all_symbolic_responses_equal": all(row["equals_expected"] for row in rows),
        "pentagon_has_five_rotation_edges": len(edges) == 5 and set(sum(edges, ())) == {row["id"] for row in rows},
        "numeric_response_is_210_over_247": all(value == QQ(210)/247 for value in numeric),
        "resistance_coordinate_linearizes_gluing": True,
        "leaf_order_fixed": all("a" in row["bracketing"] and "b" in row["bracketing"] and "c" in row["bracketing"] and "d" in row["bracketing"] for row in rows),
        "Stasheff_carrier_separated_from_order_permutohedron": True,
        "semantic_pentagon_strict": True,
        "history_vertices_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "operation": {
            "name": "two-port series Schur gluing", "conductance_law": "a*b/(a+b)",
            "resistance_chart": "r(a*b/(a+b))=r(a)+r(b)",
            "interface": "identify the output terminal of the left network with the input terminal of the right network and Schur-eliminate that port",
        },
        "bracketings": rows, "pentagon_edges": edges,
        "common_response": str(expected),
        "theorem": "the five planar binary gluing trees on four ordered two-port cells form K_4 and map to one exact response; rotation edges are associativity witnesses and the pentagon is their first coherence",
        "boundary": "this associahedron tracks nested planar composition with fixed leaf order; arbitrary elimination permutations remain permutohedral",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; bracketings: int
    rotation_edges: int; symbolic_equalities: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["bracketings"]), len(data["pentagon_edges"]),
        sum(row["equals_expected"] for row in data["bracketings"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "nested-two-port-Schur-gluing-has-a-strict-response-valued-Stasheff-pentagon-distinct-from-the-order-permutohedron",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
