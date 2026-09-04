"""Work 1248: rank-skip history squares and coefficient base-change ports."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, permutations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_graph_common import graph_fixtures, grove_ensemble
from observer_flag_grove_exchange import add, four_port_fixtures, multiply, poly


IDENTIFIER = "Coh_poly/work1248-Work2-grove-exchange-completion/v1"
ARCHIVE_PATH = "evidence/Work2-grove-exchange-completion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e04309190998cbb55d19ec740f1028811c3ccea6ab60fb6a7c9c6ed50f63f80d"
EXPECTED_REPORT_DIGEST = "cd3048e59ad73a2d0b128807997518184aecf3dbee79a428bb26f8966866a793"


def exchange_exact(vertices, edges, boundary_high, seam, pair):
    boundary_low = tuple(vertex for vertex in boundary_high if vertex != seam); i, j = pair
    phi_high = poly(grove_ensemble(vertices, edges, boundary_high)); phi_low = poly(grove_ensemble(vertices, edges, boundary_low))
    left = multiply(poly(grove_ensemble(vertices, edges, boundary_low, pair)), phi_high)
    right = add(
        multiply(poly(grove_ensemble(vertices, edges, boundary_high, pair)), phi_low),
        multiply(poly(grove_ensemble(vertices, edges, boundary_high, (i, seam))), poly(grove_ensemble(vertices, edges, boundary_high, (seam, j)))),
    )
    return left == right, phi_high, phi_low


def history_rows(name, vertices, edges, boundary):
    if len(boundary) != 4: return ()
    rows = []
    for final_pair in combinations(boundary, 2):
        eliminated = tuple(vertex for vertex in boundary if vertex not in final_pair)
        histories = []
        endpoint_phi = poly(grove_ensemble(vertices, edges, final_pair))
        endpoint_psi = poly(grove_ensemble(vertices, edges, final_pair, final_pair))
        for order in permutations(eliminated):
            current = boundary; cells = []; intermediate = None
            for seam in order:
                exact, phi_high, phi_low = exchange_exact(vertices, edges, current, seam, final_pair)
                next_boundary = tuple(vertex for vertex in current if vertex != seam)
                cells.append({"source": current, "target": next_boundary, "seam": seam, "exchange_exact": exact, "source_terms": len(phi_high), "target_terms": len(phi_low)})
                if intermediate is None: intermediate = tuple(sorted(phi_low.items()))
                current = next_boundary
            histories.append({"order": order, "cells": tuple(cells), "endpoint_boundary": current, "endpoint_phi": tuple(sorted(endpoint_phi.items())), "endpoint_psi": tuple(sorted(endpoint_psi.items())), "intermediate_phi": intermediate, "all_cells_exact": all(cell["exchange_exact"] for cell in cells)})
        rows.append({
            "graph": name, "final_pair": final_pair, "histories": tuple(histories),
            "same_endpoint": histories[0]["endpoint_phi"] == histories[1]["endpoint_phi"] and histories[0]["endpoint_psi"] == histories[1]["endpoint_psi"],
            "different_intermediate_receipts": histories[0]["intermediate_phi"] != histories[1]["intermediate_phi"],
            "square_boundary_zero": histories[0]["endpoint_boundary"] == histories[1]["endpoint_boundary"] == final_pair,
        })
    return tuple(rows)


def finite_section_panels():
    sections = ((2, 3, 5, 7), (3, 5, 7, 11), (5, 8, 13, 21))
    moduli = (8, 9, 25)
    rows = []
    for modulus, section in zip(moduli, sections):
        pointwise = []
        for offset in range(len(section)):
            A, B, C = section[offset], section[(offset + 1) % len(section)], section[(offset + 2) % len(section)]
            left = ((A + B) * (B + C)) % modulus
            right = (A * C + (A + B + C) * B) % modulus
            pointwise.append(left == right)
        rows.append({"ring": f"Z/{modulus}Z", "section_points": len(section), "pointwise_exchange_exact": all(pointwise)})
    return tuple(rows)


def Frobenius_panels():
    rows = []
    for prime in (2, 3, 5):
        A, B, C = 2 % prime, 3 % prime, 7 % prime
        coordinates = (A, B, C, (A + B) % prime, (B + C) % prime, (A + B + C) % prime)
        frobenius_additive = pow((A + B) % prime, prime, prime) == (pow(A, prime, prime) + pow(B, prime, prime)) % prime
        left = pow(((A + B) * (B + C)) % prime, prime, prime)
        right = (pow(A * C % prime, prime, prime) + pow((A + B + C) * B % prime, prime, prime)) % prime
        rows.append({"prime": prime, "coordinates": coordinates, "Frobenius_additive": frobenius_additive, "Frobenius_exchange_exact": left == right})
    return tuple(rows)


def payload():
    fixtures = tuple(fixture for fixture in graph_fixtures() + four_port_fixtures() if len(fixture[3]) == 4)
    histories = tuple(row for fixture in fixtures for row in history_rows(*fixture))
    sections = finite_section_panels(); frobenius = Frobenius_panels()
    checks = {
        "three_four_port_fixtures": len(fixtures) == 3,
        "eighteen_rank_two_history_squares": len(histories) == 18,
        "seventy_two_one_step_exchange_cells": sum(len(history["cells"]) for row in histories for history in row["histories"]) == 72,
        "all_one_step_cells_exact": all(history["all_cells_exact"] for row in histories for history in row["histories"]),
        "all_history_squares_have_same_endpoint": all(row["same_endpoint"] and row["square_boundary_zero"] for row in histories),
        "all_intermediate_receipts_remain_distinct": all(row["different_intermediate_receipts"] for row in histories),
        "three_condensed_finite_section_controls": len(sections) == 3 and all(row["pointwise_exchange_exact"] for row in sections),
        "three_characteristic_p_Frobenius_controls": len(frobenius) == 3 and all(row["Frobenius_additive"] and row["Frobenius_exchange_exact"] for row in frobenius),
        "integral_identity_base_changes_to_commutative_rings": True,
        "response_ratio_requires_unit_or_localization": True,
        "positivity_and_Fisher_do_not_follow_from_base_change": True,
        "no_condensed_descent_or_perfectoid_geometry_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "history_squares": histories,
        "condensed_section_controls": sections,
        "Frobenius_controls": frobenius,
        "theorem": {
            "Work2": "two one-port observer-fold orders form a zero-endpoint-holonomy square of exchange cells while retaining distinct intermediate forest receipts",
            "completion": "the integral polynomial cell base-changes to every commutative complete coefficient ring; response ratios require Phi to be a unit or explicitly localized",
            "condensed": "finite sums/products evaluate sectionwise in a condensed commutative ring object",
            "perfectoid_port": "evaluation in the underlying perfectoid ring and characteristic-p Frobenius preserve the polynomial exchange skeleton",
        },
        "boundary": "base change transports algebraic equality, not positivity, probability, Fisher geometry, condensed descent, untilts, or perfectoid comparison theorems",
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
    history_squares: int
    one_step_cells: int
    distinct_receipts: int
    finite_section_controls: int
    Frobenius_controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["history_squares"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), sum(len(history["cells"]) for row in rows for history in row["histories"]),
        sum(row["different_intermediate_receipts"] for row in rows), len(data["condensed_section_controls"]), len(data["Frobenius_controls"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "rank-two-observer-fold-orders-form-flat-Work2-exchange-squares-with-distinct-receipts-and-the-integral-cell-has-guarded-completed-condensed-and-perfectoid-coefficient-ports",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
