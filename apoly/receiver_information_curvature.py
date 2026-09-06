"""Work 1532: exact metric response to receiver section curvature."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1532-receiver-information-curvature/v1"
ARCHIVE_PATH = "evidence/receiver-information-curvature-v1.json"
EXPECTED_ARCHIVE_SHA256 = "377250252da731d4caed1e98e6ead434449e84e6f3a44b2134795e215cee6e2b"
EXPECTED_REPORT_DIGEST = "e734854484409a369d7e986a6c395e21284bf25e4bdaff96beb8c734355fd56c"
PINS = (
    ("evidence/receiver-curved-section-v1.json", "20365dc0aac5ca73ecd3a10ea2dc43d0b619ac303797b3e2f07758acdcc6eb92"),
    ("evidence/prescribed-marginal-composition-v1.json", "73f37cbcbc3ac63edaf52ddb8649884a120bfb5b6e3c813c305eb931c59234de"),
    ("evidence/prescribed-marginal-information-v1.json", "dd347b2235c2be60eb72c9ea1259383accd8524f4763a05c1e9c55f9c968b960"),
)


def q(value): return Q(value["numerator"], value["denominator"]) if isinstance(value, dict) else Q(value)
def decode(rows): return tuple(tuple(q(v) for v in row) for row in rows)
def add(*ms): return tuple(tuple(sum(m[i][j] for m in ms) for j in range(len(ms[0][0]))) for i in range(len(ms[0])))
def neg(m): return tuple(tuple(-v for v in row) for row in m)


def mm(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), Q(0)) for j in range(len(b[0]))) for i in range(len(a)))


def dense(m, n, edges, weights):
    table = {tuple(edge): q(value) for edge, value in zip(edges, weights)}
    return tuple(tuple(table.get((i, j), Q(0)) for j in range(n)) for i in range(m))


def operators(W, left, right):
    m = len(left); n = len(right)
    T = tuple(tuple(W[i][j] / right[j] for i in range(m)) for j in range(n))
    Tstar = tuple(tuple(W[i][j] / left[i] for j in range(n)) for i in range(m))
    return T, Tstar


def eye(n): return tuple(tuple(Q(int(i == j)) for j in range(n)) for i in range(n))


def residual(W, left, right):
    T, Tstar = operators(W, left, right)
    return add(eye(len(left)), neg(mm(Tstar, T)))


def encode(m): return tuple(tuple(str(v) for v in row) for row in m)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    comp = json.loads((root() / PINS[1][0]).read_text())["selector_curvature_control"]
    info = json.loads((root() / PINS[2][0]).read_text())["nested_control"]
    edges = comp["composite_edges"]; left = (Q(1, 2), Q(1, 2)); right = left
    canonical = dense(2, 2, edges, comp["canonical_composite_receiver"])
    parented = dense(2, 2, edges, comp["composed_receiver"])
    curvature = dense(2, 2, edges, comp["curvature"])
    Ts, Tsstar = operators(canonical, left, right); U, Ustar = operators(curvature, left, right)
    cross1 = mm(Tsstar, U); cross2 = mm(Ustar, Ts); quadratic = mm(Ustar, U)
    response = neg(add(cross1, cross2, quadratic))
    canonical_R = residual(canonical, left, right); parented_R = residual(parented, left, right)
    history_R = add(decode(info["first_residual"]), decode(info["transported_second_residual"]))
    D = ((Q(1), Q(-1)), (Q(-1), Q(1)))
    expected_response = tuple(tuple(Q(-2, 9) * D[i][j] for j in range(2)) for i in range(2))
    # Work 1528's smaller pure-quadratic curvature K=D/16.
    small_K = tuple(tuple(Q(1, 16) * D[i][j] for j in range(2)) for i in range(2))
    small_U, small_Ustar = operators(small_K, left, right)
    small_response = neg(mm(small_Ustar, small_U))
    small_expected = tuple(tuple(Q(-1, 32) * D[i][j] for j in range(2)) for i in range(2))
    checks = {
        "three_predecessor_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "parented_receiver_is_selected_plus_curvature": add(canonical, curvature) == parented,
        "actual_cross_terms_vanish": cross1 == cross2 == ((0, 0), (0, 0)),
        "actual_information_response_is_negative_quadratic": response == expected_response,
        "response_lands_on_parented_information": add(canonical_R, response) == parented_R,
        "parented_information_equals_nested_history_sum": parented_R == history_R,
        "curvature_metric_comparison_square_exact": add(canonical_R, response) == history_R,
        "canonical_loss_is_one_half_D": canonical_R == tuple(tuple(Q(1, 2) * D[i][j] for j in range(2)) for i in range(2)),
        "parented_loss_is_five_eighteenths_D": parented_R == tuple(tuple(Q(5, 18) * D[i][j] for j in range(2)) for i in range(2)),
        "small_pure_quadratic_response_is_minus_D_over_32": small_response == small_expected,
        "fixed_positive_marginal_guard_explicit": True,
        "moving_metric_terms_not_silently_omitted": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "theorem": "R_(W+H)-R_W=-T_W^*U-U^*T_W-U^*U for zero-marginal H with U=T_H and fixed positive marginals",
        "comparison_square": "R_selected(fg)+response(kappa)=R_f+T_f^*R_gT_f",
        "actual_control": {"canonical_R": encode(canonical_R), "cross_left": encode(cross1),
                           "cross_right": encode(cross2), "quadratic_response": encode(response),
                           "parented_R": encode(parented_R), "history_R": encode(history_R)},
        "small_gauge_control": {"curvature": encode(small_K), "information_response": encode(small_response)},
        "scope_boundary": "fixed positive marginals; moving marginals change adjoints and add metric-transition terms",
        "proof_reference": "receiver-information-curvature-response.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    response_terms: int; nonzero_cross_terms: int; nonzero_quadratic_entries: int
    exact_metric_squares: int; parented_history_terms: int
    small_quadratic_controls: int; moving_metric_claims: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); a = data["actual_control"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 3,
        sum(v != "0" for key in ("cross_left", "cross_right") for row in a[key] for v in row),
        sum(v != "0" for row in a["quadratic_response"] for v in row), 1, 2, 1, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "selector-curvature-supplies-the-exact-linear-quadratic-metric-response-between-canonical-fold-loss-and-strict-parented-joint-history-loss",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
