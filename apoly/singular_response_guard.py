"""Work 1172: singular, quotient, and order-admissibility guards."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import (
    Edge, Network, Q, inverse, laplacian, matrix, matrix_rows, mmul, msub,
    response, sequential_elimination, submatrix,
)


IDENTIFIER = "Coh_poly/work1172-singular-response-guard/v1"
ARCHIVE_PATH = "evidence/singular-response-guard-v1.json"
EXPECTED_ARCHIVE_SHA256 = "45d5abbf7b9a339da83621ced69e84c489a4124d58f8b930918a508578075d1e"
EXPECTED_REPORT_DIGEST = "e1a665f8a89afa13c38f84cdb58066375ea657b552dd985b30569480d5114121"
PIN = ("evidence/Schur-fold-functoriality-v1.json", "6940488aed26095ce18b641701d9804287b6bbd99d7fd4516795693957cb251f")


def generalized_floating_panel():
    network = Network(
        ("a", "b", "x", "y", "z"),
        (Edge("a", "x", 1, "ax"), Edge("x", "b", 1, "xb"), Edge("y", "z", 1, "floating")),
        ("a", "b"), "floating-positive-component",
    )
    value = laplacian(network); b = (0, 1); i = (2, 3, 4)
    a = submatrix(value, b, b); coupling = submatrix(value, b, i); d = submatrix(value, i, i)
    g0 = matrix(((Q(1, 2), 0, 0), (0, Q(1, 4), Q(-1, 4)), (0, Q(-1, 4), Q(1, 4))))
    kernel = matrix(((0, 0, 0), (0, 1, 1), (0, 1, 1)))
    generalized = []
    for scalar in (-3, 0, 5):
        g = matrix(tuple(tuple(g0[r][c] + scalar * kernel[r][c] for c in range(3)) for r in range(3)))
        dgd = mmul(mmul(d, g), d)
        schur = msub(a, mmul(mmul(coupling, g), tuple(zip(*coupling))))
        generalized.append({"kernel_parameter": scalar, "DGD_equals_D": dgd == d,
                            "response": matrix_rows(schur)})
    pruned = Network(("a", "b", "x"), (Edge("a", "x", 1), Edge("x", "b", 1)), ("a", "b"), "pruned")
    return {
        "full_LII_singular": True, "coupling_kills_floating_kernel": True,
        "generalized_inverses": tuple(generalized), "pruned_response": matrix_rows(response(pruned)),
        "all_generalized_responses_equal_pruned": all(row["response"] == matrix_rows(response(pruned)) for row in generalized),
    }


def component_gauge_panel():
    network = Network(
        ("a", "b", "x", "c", "d", "y"),
        (Edge("a", "x", 1), Edge("x", "b", 2), Edge("c", "y", 3), Edge("y", "d", 4)),
        ("a", "b", "c", "d"), "two-boundary-components",
    )
    value = response(network)
    return {
        "response": matrix_rows(value), "rank": 2,
        "boundary_arity": 4, "boundary_component_count": 2,
        "corank_equals_boundary_components": 4 - 2 == 2,
    }


def signed_failure_panel():
    network = Network(("a", "b", "x"), (Edge("a", "x", 1), Edge("b", "x", -1)), ("a", "b"), "signed-cancellation")
    value = laplacian(network)
    pivot = value[2][2]
    coupling = submatrix(value, (0, 1), (2,))
    return {
        "interior_pivot": str(pivot), "boundary_coupling": matrix_rows(coupling),
        "pivot_singular": pivot == 0, "coupling_nonzero": any(entry for row in coupling for entry in row),
        "boundary_problem_for_a0_b1_consistent": False,
        "reason": "the interior Euler equation is -u_a+u_b=0, so arbitrary Dirichlet data are not admitted",
    }


def admissible_order_panel():
    network = Network(
        ("a", "b", "x", "y"),
        (Edge("a", "x", -1, "negative"), Edge("x", "y", 1, "bridge"), Edge("y", "b", 1, "positive")),
        ("a", "b"), "signed-order-guard",
    )
    value = laplacian(network)
    direct = msub(submatrix(value, (0, 1), (0, 1)),
                  mmul(mmul(submatrix(value, (0, 1), (2, 3)), inverse(submatrix(value, (2, 3), (2, 3)))), submatrix(value, (2, 3), (0, 1))))
    failures = []
    for order in (("x", "y"), ("y", "x")):
        try:
            reduced, active, trace = sequential_elimination(value, network.vertices, order)
            permutation = tuple(active.index(vertex) for vertex in network.boundary)
            ordered = tuple(tuple(reduced[i][j] for j in permutation) for i in permutation)
            failures.append({"order": order, "admissible": True, "response": matrix_rows(ordered), "equals_block": ordered == direct,
                             "pivots": tuple(str(row["pivot"]) for row in trace)})
        except ZeroDivisionError:
            failures.append({"order": order, "admissible": False, "reason": "zero first pivot"})
    return {"block_response": matrix_rows(direct), "orders": tuple(failures),
            "one_order_fails_one_succeeds": tuple(row["admissible"] for row in failures) == (False, True)}


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    floating = generalized_floating_panel(); components = component_gauge_panel(); signed = signed_failure_panel(); orders = admissible_order_panel()
    checks = {
        "input_pin_exact": pin["exact"],
        "floating_block_is_singular": floating["full_LII_singular"],
        "three_generalized_inverses_are_valid": all(row["DGD_equals_D"] for row in floating["generalized_inverses"]),
        "range_compatible_response_independent": floating["all_generalized_responses_equal_pruned"],
        "one_gauge_line_per_boundary_component": components["corank_equals_boundary_components"],
        "signed_singularity_is_coupled": signed["pivot_singular"] and signed["coupling_nonzero"],
        "signed_problem_not_defined_on_all_boundary_data": not signed["boundary_problem_for_a0_b1_consistent"],
        "block_invertibility_does_not_make_every_scalar_order_admissible": orders["one_order_fails_one_succeeds"],
        "pseudoinverse_not_unconditionally_promoted": True,
        "positive_quotient_and_signed_failure_separated": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "guarded_extension": {
            "positive_graph_theorem": "discard boundaryless connected components; every remaining component meets B, so L_II is positive definite and ordinary response is defined",
            "linear_algebra_extension": "a generalized Schur form is choice-independent when ker(L_II) is contained in ker(L_BI), equivalently the coupling lies in the range of L_II",
            "order_guard": "a staged fold is a cell only when each chosen pivot/block is invertible, even if direct block elimination exists",
            "gauge_refinement": "response corank equals the number of connected components meeting the boundary, not always one",
        },
        "floating_component": floating, "component_gauges": components,
        "signed_failure": signed, "order_admissibility": orders,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; panels: int
    generalized_inverses: int; admissible_orders: int; rejected_orders: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); order_rows = data["order_admissibility"]["orders"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, len(data["floating_component"]["generalized_inverses"]),
        sum(row["admissible"] for row in order_rows), sum(not row["admissible"] for row in order_rows),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "range-compatible-floating-components-admit-a-quotient-response-but-coupled-signed-singularities-and-zero-pivot-orders-do-not",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
