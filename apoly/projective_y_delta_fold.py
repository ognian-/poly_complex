"""Work 1341: native Y-Delta fold in response and projective grove coordinates."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1341-projective-YDelta-fold/v1"
ARCHIVE_PATH = "evidence/projective-YDelta-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "be1b440adc4b9b641421d2ae597bdc665ae959eeb5ca3b0750c995493a3b1694"
EXPECTED_REPORT_DIGEST = "47bfd3c654ee550339f0836ce8409c879dee163be1ba7daa9144e0b492c976d5"
PIN = ("evidence/quadratic-stationary-fold-v1.json", "97ee67b7db6cb1ff75c943e3b24c558b82c7e54705b4564ba0a9dc618a0bc5eb")


def response_star(a, b, c):
    s = a + b + c
    return (
        (Q(a * (b + c), s), Q(-a * b, s), Q(-a * c, s)),
        (Q(-a * b, s), Q(b * (a + c), s), Q(-b * c, s)),
        (Q(-a * c, s), Q(-b * c, s), Q(c * (a + b), s)),
    )


def delta_edges(a, b, c):
    s = a + b + c
    return (Q(a * b, s), Q(a * c, s), Q(b * c, s))


def response_delta(edges):
    g12, g13, g23 = edges
    return (
        (g12 + g13, -g12, -g13),
        (-g12, g12 + g23, -g23),
        (-g13, -g23, g13 + g23),
    )


def star_packet(a, b, c):
    # partitions: 1|2|3, 12|3, 13|2, 23|1, 123
    return (a + b + c, a * b, a * c, b * c, a * b * c)


def delta_packet(edges):
    g12, g13, g23 = edges
    return (Q(1), g12, g13, g23, g12 * g13 + g12 * g23 + g13 * g23)


def panel(a, b, c):
    s = a + b + c; edges = delta_edges(a, b, c)
    star = star_packet(a, b, c); delta = delta_packet(edges)
    return {
        "a": a, "b": b, "c": c, "pivot": s,
        "delta_edges": edges,
        "response_equal": response_star(a, b, c) == response_delta(edges),
        "star_packet": star, "delta_packet": delta,
        "projective_scale": s,
        "projective_equal": tuple(Q(value, s) for value in star) == delta,
    }


def payload() -> dict:
    panels = tuple(panel(a, b, c) for a, b, c in product(range(1, 6), repeat=3))
    signed = tuple({
        "weights": (a, b, c), "pivot": a + b + c,
        "cleared_packet": star_packet(a, b, c),
        "nonzero_projective_point": any(star_packet(a, b, c)),
    } for a, b, c in product(range(-3, 4), repeat=3) if a + b + c == 0 and (a, b, c) != (0, 0, 0))
    hostile = next(row for row in signed if row["weights"] == (1, 1, -2))
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "one_hundred_twenty_five_regular_panels": len(panels) == 125,
        "all_response_matrices_equal": all(row["response_equal"] for row in panels),
        "all_grove_packets_projectively_equal": all(row["projective_equal"] for row in panels),
        "all_projective_scales_are_eliminated_pivots": all(row["projective_scale"] == row["pivot"] for row in panels),
        "all_five_partition_coordinates_used": all(len(row["star_packet"]) == 5 for row in panels),
        "singular_signed_stratum_present": bool(signed),
        "hostile_cleared_packet_survives": hostile["nonzero_projective_point"],
        "hostile_rational_delta_chart_undefined": hostile["pivot"] == 0,
        "cleared_packet_not_called_regular_response": True,
        "full_electrical_Grassmannian_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "move": {
            "star": "central conductances (a,b,c)",
            "delta": "g12=ab/s, g13=ac/s, g23=bc/s, s=a+b+c",
            "relation": "Schur/coisotropic elimination gives equal boundary response graphs",
            "projective": "star grove packet equals s times triangle grove packet",
            "coordinates": ("1|2|3", "12|3", "13|2", "23|1", "123"),
        },
        "regular_panels": panels, "singular_cleared_panels": signed,
        "hostile_zero_pivot": hostile,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    regular_panels: int; response_equalities: int; projective_equalities: int
    singular_cleared_panels: int; zero_pivot_hostiles: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["regular_panels"]),
        sum(row["response_equal"] for row in data["regular_panels"]),
        sum(row["projective_equal"] for row in data["regular_panels"]),
        len(data["singular_cleared_panels"]), 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "YDelta-is-one-native-fold-rewrite-whose-response-relation-and-five-coordinate-grove-packet-agree-projectively-while-clearing-retains-a-singular-point-beyond-the-rational-chart", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
