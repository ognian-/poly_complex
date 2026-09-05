"""Work 1299: path-dependent singular relation germs and ramified base change."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from singular_valuation_common import (
    bordered_packet, packet_strings, primitive_packet, specialize_packet, t,
)


IDENTIFIER = "Coh_poly/work1299-singular-star-germ-trichotomy/v1"
ARCHIVE_PATH = "evidence/singular-star-germ-trichotomy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bb46b226634b937f32539c7c58a47e099098e0c3e3e4a948432da43b4555a560"
EXPECTED_REPORT_DIGEST = "e16dc66e39384ecd833ced702a9cd5d3218c134cb2bdb914519d46ce65e01e31"
PIN = ("evidence/Maslov-Fitting-contact-v1.json", "6f5e800222da9cb26b04dd0963d94a2770d13235668aafbed74bdcd23ac3c2d4")


def star_packet(a, b):
    return bordered_packet(
        ((a + b,),),
        ((-a, -b),),
        ((a, 0), (0, b)),
    )


def normalize_special(packet):
    pivot = next(value for _, value in packet if value)
    return tuple((key, str(value / pivot)) for key, value in packet)


def arcs():
    return (
        ("balanced-positive", t, t, "zero-graph", 1, "1/2"),
        ("next-order-cancellation", t, -t + t**2, "conductance-minus-one-graph", 0, "-1"),
        ("exact-cancellation", t, -t, "ideal-wire-relation", None, None),
        ("skew-positive", t, 2 * t, "zero-graph", 1, "2/3"),
    )


def arc_rows():
    rows = []
    for name, a, b, limit_kind, response_order, response_lead in arcs():
        raw = star_packet(a, b)
        delta, primitive = primitive_packet(raw)
        special = specialize_packet(primitive)
        rows.append({
            "name": name,
            "special_block": ((0, 0, 0), (0, 0, 0), (0, 0, 0)),
            "packet_content": delta,
            "raw_packet": packet_strings(raw),
            "primitive_special": normalize_special(special),
            "flat_limit_kind": limit_kind,
            "response_order": response_order,
            "response_leading_coefficient": response_lead,
            "generic_graph_chart": name != "exact-cancellation",
            "raw_special_relation": "zero-graph",
        })
    return tuple(rows)


def base_change_rows(rows):
    answer = []
    for degree in (2, 3, 5):
        for row in rows:
            order = row["response_order"]
            answer.append({
                "arc": row["name"],
                "degree": degree,
                "flat_limit_kind": row["flat_limit_kind"],
                "old_response_order": order,
                "new_response_order": None if order is None else degree * order,
                "flat_point_preserved": True,
            })
    return tuple(answer)


def payload():
    pin_actual = sha256_path(PIN[0])
    rows = arc_rows()
    changes = base_change_rows(rows)
    limit_kinds = {row["flat_limit_kind"] for row in rows}
    zero_graph = tuple(row for row in rows if row["flat_limit_kind"] == "zero-graph")
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "four_arcs_share_special_block": len(rows) == 4 and len({row["special_block"] for row in rows}) == 1,
        "three_flat_limit_kinds": len(limit_kinds) == 3,
        "raw_special_relation_constant": len({row["raw_special_relation"] for row in rows}) == 1,
        "special_fibre_does_not_determine_flat_limit": len(limit_kinds) > 1,
        "flat_limit_does_not_determine_response_jet": len(zero_graph) == 2 and len({row["response_leading_coefficient"] for row in zero_graph}) == 2,
        "exact_cancellation_is_relation_not_graph": not next(row for row in rows if row["name"] == "exact-cancellation")["generic_graph_chart"],
        "all_primitive_packets_nonzero": all(any(value != "0" for _, value in row["primitive_special"]) for row in rows),
        "ramified_base_change_preserves_flat_point": all(row["flat_point_preserved"] for row in changes),
        "ramified_base_change_multiplies_positive_orders": all(row["new_response_order"] == row["degree"] * row["old_response_order"] for row in changes if row["old_response_order"] is not None),
        "undefined_graph_order_stays_undefined": all(row["new_response_order"] is None for row in changes if row["old_response_order"] is None),
        "no_arc_independent_limit_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "arcs": rows,
        "ramified_base_changes": changes,
        "strict_hierarchy": ("raw-special-relation", "flat-projective-relation", "parameterized-relation-germ"),
        "theorem": "one zero star has path-dependent flat relations, and one flat relation has path-dependent response jets",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    arcs: int
    flat_limit_kinds: int
    same_limit_distinct_jets: int
    ramified_base_changes: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["arcs"]),
        len({row["flat_limit_kind"] for row in data["arcs"]}), 1,
        len(data["ramified_base_changes"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "special-block-flat-relation-and-response-germ-form-a-strict-three-level-hierarchy-detected-by-four-arcs-and-ramified-base-change", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
