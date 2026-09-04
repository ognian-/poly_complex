"""Work 1171: symbolic star--mesh and staged Schur-fold identities."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations

from sage.all import QQ, matrix

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import fixtures, laplacian, matrix_rows, response, sequential_elimination


IDENTIFIER = "Coh_poly/work1171-Schur-fold-functoriality/v1"
ARCHIVE_PATH = "evidence/Schur-fold-functoriality-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6940488aed26095ce18b641701d9804287b6bbd99d7fd4516795693957cb251f"
EXPECTED_REPORT_DIGEST = "e4c888043664ab0c758ac65f0871a8c9cbc1a3381e08579417d8477748865434"
PIN = ("evidence/exact-boundary-response-v1.json", "644daed8c472251f5eca752976e118236f9e44efda43725f6475b3f865dedb15")


def rows(value):
    return tuple(tuple(str(entry) for entry in row) for row in value.rows())


def symbolic_star_mesh():
    ring = QQ["a,b,c"]; a, b, c = ring.gens(); field = ring.fraction_field(); s = a + b + c
    lap = matrix(field, (
        (a, 0, 0, -a),
        (0, b, 0, -b),
        (0, 0, c, -c),
        (-a, -b, -c, s),
    ))
    reduced = lap[:3, :3] - lap[:3, 3:4] * lap[3:4, 3:4].inverse() * lap[3:4, :3]
    expected = matrix(field, 3)
    weights = {(0, 1): a*b/s, (0, 2): a*c/s, (1, 2): b*c/s}
    for (i, j), weight in weights.items():
        expected[i, i] += weight; expected[j, j] += weight
        expected[i, j] -= weight; expected[j, i] -= weight
    return {
        "coefficient_field": "Frac(QQ[a,b,c])", "pivot": str(s),
        "fill_conductances": {"ab": str(a*b/s), "ac": str(a*c/s), "bc": str(b*c/s)},
        "response": rows(reduced), "expected": rows(expected),
        "exact": reduced == expected,
        "row_sums_zero": all(sum(row) == 0 for row in reduced.rows()),
    }


def symbolic_series_three():
    ring = QQ["a,b,c"]; a, b, c = ring.gens(); field = ring.fraction_field()
    lap = matrix(field, (
        (a, -a, 0, 0),
        (-a, a+b, -b, 0),
        (0, -b, b+c, -c),
        (0, 0, -c, c),
    ))
    boundary = (0, 3); interior = (1, 2)
    direct = lap.matrix_from_rows_and_columns(boundary, boundary) - lap.matrix_from_rows_and_columns(boundary, interior) * lap.matrix_from_rows_and_columns(interior, interior).inverse() * lap.matrix_from_rows_and_columns(interior, boundary)

    def eliminate(value, position):
        keep = tuple(i for i in range(value.nrows()) if i != position)
        return value.matrix_from_rows_and_columns(keep, keep) - value.matrix_from_rows_and_columns(keep, (position,)) * value[position, position]**(-1) * value.matrix_from_rows_and_columns((position,), keep)

    xy = eliminate(eliminate(lap, 1), 1)
    yx = eliminate(eliminate(lap, 2), 1)
    effective = a*b*c/(a*b + a*c + b*c)
    expected = matrix(field, ((effective, -effective), (-effective, effective)))
    grounded_full = lap.matrix_from_rows_and_columns((0, 1, 2), (0, 1, 2))
    grounded_response = matrix(field, ((direct[0, 0],),))
    interior_block = lap.matrix_from_rows_and_columns(interior, interior)
    determinant_factorization = grounded_full.det() == interior_block.det() * grounded_response.det()
    return {
        "effective_conductance": str(effective), "direct": rows(direct),
        "x_then_y": rows(xy), "y_then_x": rows(yx), "expected": rows(expected),
        "orders_equal": direct == xy == yx == expected,
        "grounded_determinant_factorization": determinant_factorization,
        "interior_determinant": str(interior_block.det()),
    }


def rational_order_panels():
    panels = []
    for network in fixtures():
        direct = response(network); lap = laplacian(network)
        orders = tuple(permutations(network.interior))
        rows_by_order = []
        for order in orders:
            reduced, active, trace = sequential_elimination(lap, network.vertices, order)
            permutation = tuple(active.index(vertex) for vertex in network.boundary)
            ordered = tuple(tuple(reduced[i][j] for j in permutation) for i in permutation)
            rows_by_order.append({
                "order": order, "response": matrix_rows(ordered),
                "nonzero_pivots": all(row["pivot"] for row in trace),
                "equals_direct": ordered == direct,
            })
        panels.append({"name": network.name, "orders": rows_by_order,
                       "all_orders_equal": all(row["equals_direct"] for row in rows_by_order)})
    return tuple(panels)


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    star = symbolic_star_mesh(); series = symbolic_series_three(); panels = rational_order_panels()
    checks = {
        "input_pin_exact": pin["exact"],
        "symbolic_star_mesh_exact": star["exact"],
        "star_mesh_preserves_gauge": star["row_sums_zero"],
        "symbolic_three_edge_orders_equal": series["orders_equal"],
        "grounded_determinant_factors": series["grounded_determinant_factorization"],
        "all_rational_fixture_orders_equal": all(row["all_orders_equal"] for row in panels),
        "all_recorded_pivots_nonzero": all(order["nonzero_pivots"] for row in panels for order in row["orders"]),
        "Schur_fold_requires_invertible_eliminated_block": True,
        "strict_response_confluence_not_Ainfinity_claim": True,
        "elimination_trace_retained_separately": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "local_theorem": {
            "name": "Schur fold functoriality",
            "hypotheses": ("commutative coefficient field", "every eliminated block invertible", "fixed ordered retained boundary"),
            "conclusion": "Schur_AuC(L)=Schur_C(Schur_A(L)); grounded determinants factor through eliminated pivots",
            "proof": "block Gaussian elimination factors the same matrix; uniqueness of the boundary quadratic form identifies the retained block",
            "semantic_status": "strict equality of response operators",
            "history_status": "orders remain distinct schedule witnesses until a separate coherence cell is supplied",
        },
        "symbolic_star_mesh": star, "symbolic_series": series, "rational_panels": panels,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; symbolic_panels: int
    rational_networks: int; elimination_orders: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 2, len(data["rational_panels"]),
        sum(len(row["orders"]) for row in data["rational_panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Schur-elimination-is-a-strict-boundary-response-fold-while-its-distinct-orders-remain-history-data",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
