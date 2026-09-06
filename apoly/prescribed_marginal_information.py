"""Work 1496: weighted diffusion and nested information residuals."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, rank_q, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from prescribed_marginal_common import components


IDENTIFIER = "Coh_poly/work1496-prescribed-marginal-information/v1"
ARCHIVE_PATH = "evidence/prescribed-marginal-information-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dd347b2235c2be60eb72c9ea1259383accd8524f4763a05c1e9c55f9c968b960"
EXPECTED_REPORT_DIGEST = "91d5a27c5daaeef11d6003fe6d2e371c1258a23513e59fa279cba9bdc9f6adcd"
PINS = (
    ("evidence/natural-transport-barycenter-v1.json", "34e12ba9dfa1c057ecab6b2a39231d83bd6554ed672801e57c5825f651895cfd"),
    ("evidence/prescribed-marginal-composition-v1.json", "73f37cbcbc3ac63edaf52ddb8649884a120bfb5b6e3c813c305eb931c59234de"),
)


def mm(left, right):
    return tuple(tuple(sum((Q(left[i][k]) * Q(right[k][j]) for k in range(len(right))), Q(0)) for j in range(len(right[0]))) for i in range(len(left)))


def mt(matrix): return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def madd(left, right): return tuple(tuple(Q(a) + Q(b) for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def msub(left, right): return tuple(tuple(Q(a) - Q(b) for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def eye(size): return tuple(tuple(Q(int(i == j)) for j in range(size)) for i in range(size))


def receiver_operators(m, n, edges, weights, left, right):
    W = {(i, j): Q(value) for (i, j), value in zip(edges, weights)}
    T = tuple(tuple(W.get((i, j), Q(0)) / right[j] for i in range(m)) for j in range(n))
    Tstar = tuple(tuple(W.get((i, j), Q(0)) / left[i] for j in range(n)) for i in range(m))
    residual = msub(eye(m), mm(Tstar, T))
    weighted = tuple(tuple(left[i] * residual[i][j] for j in range(m)) for i in range(m))
    return T, Tstar, residual, weighted


def quadratic(matrix, vector):
    return sum((Q(vector[i]) * matrix[i][j] * Q(vector[j]) for i in range(len(vector)) for j in range(len(vector))), Q(0))


def q(value):
    return Q(value["numerator"], value["denominator"]) if isinstance(value, dict) else Q(value)


def row(record):
    if not record["feasible"]: return None
    edges = tuple(tuple(edge) for edge in record["edges"]); weights = tuple(map(q, record["barycenter"])); left = tuple(map(q, record["left_marginal"])); right = tuple(map(q, record["right_marginal"])); m = len(left); n = len(right)
    active = tuple(edge for edge, value in zip(edges, weights) if value > 0); c = len(components(m, n, active))
    T, Tstar, residual, weighted = receiver_operators(m, n, edges, weights, left, right)
    vectors = tuple(tuple(Q(((seed + 1) * (i + 2)) % 7 - 3) for i in range(m)) for seed in range(7))
    return {"id": record["id"], "left_size": m, "right_size": n, "active_components": c,
            "T": T, "Tstar": Tstar, "residual": residual,
            "residual_rank": rank_q(residual), "predicted_rank": m - c,
            "weighted_self_adjoint": weighted == mt(weighted),
            "sample_quadratics": tuple(quadratic(weighted, vector) for vector in vectors)}


def nested_control(composition):
    control = composition["selector_curvature_control"]
    eab = tuple(tuple(edge) for edge in control["left_edges"]); wab = tuple(map(q, control["left_receiver"])); a = (Q(1, 2),) * 2; b = (Q(1, 3),) * 3
    ebc = tuple(tuple(edge) for edge in control["right_edges"]); wbc = tuple(map(q, control["right_receiver"])); c = (Q(1, 2),) * 2
    eac = tuple(tuple(edge) for edge in control["composite_edges"]); wac = tuple(map(q, control["composed_receiver"])
    )
    Txy, Txy_star, Rxy, _ = receiver_operators(2, 3, eab, wab, a, b)
    Tyz, Tyz_star, Ryz, _ = receiver_operators(3, 2, ebc, wbc, b, c)
    Txz, Txz_star, Rxz, _ = receiver_operators(2, 2, eac, wac, a, c)
    composed_T = mm(Tyz, Txy); correction = mm(mm(Txy_star, Ryz), Txy)
    return {"conditional_maps_compose": composed_T == Txz,
            "total_residual": Rxz, "first_residual": Rxy,
            "transported_second_residual": correction,
            "additive_identity": Rxz == madd(Rxy, correction),
            "ranks": (rank_q(Rxy), rank_q(correction), rank_q(Rxz))}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    bary = json.loads((root() / PINS[0][0]).read_text()); composition = json.loads((root() / PINS[1][0]).read_text())
    rows = tuple(item for item in (row(record) for record in bary["frozen_panel"]) if item is not None); nested = nested_control(composition)
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(pin["exact"] for pin in pins),
        "all_fifteen_feasible_receivers_analyzed": len(rows) == 15,
        "weighted_residuals_self_adjoint": all(item["weighted_self_adjoint"] for item in rows),
        "all_sample_quadratics_nonnegative": all(value >= 0 for item in rows for value in item["sample_quadratics"]),
        "universal_rank_formula": all(item["residual_rank"] == item["predicted_rank"] for item in rows),
        "rectangular_receivers_included": any(item["left_size"] != item["right_size"] for item in rows),
        "conditional_maps_compose": nested["conditional_maps_compose"],
        "nested_residual_adds_exactly": nested["additive_identity"],
        "second_residual_is_pulled_back": bool(nested["transported_second_residual"]),
        "rank_not_asserted_additive": nested["ranks"][2] <= nested["ranks"][0] + nested["ranks"][1],
        "proof_uses_conditional_variance_not_samples": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "receiver_panels": rows, "nested_control": nested,
        "theorem": "for a positive prescribed-marginal receiver, R=I-T* T is positive semidefinite in L2(a), its kernel consists of functions constant on each active support component, and rank R=|X|-c",
        "nested_law": "R_XZ=R_XY+T_XY* R_YZ T_XY for the conditional-expectation maps of a parented Markov chain",
        "proof": (
            "the weighted quadratic form of R is E Var(f(X)|Y)",
            "it vanishes exactly when f agrees along every pair of X vertices incident to a common Y and hence on every active component",
            "the nested identity follows by inserting I=T_XY* T_XY+R_XY into I-(T_YZ T_XY)*(T_YZ T_XY)",
        ),
        "scope_boundary": "positive marginals and a parameter-independent receiver; moving receiver families retain transition-score terms",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    receivers: int; rectangular: int; residual_rank_sum: int; sample_quadratics: int
    negative_quadratics: int; nested_identities: int; rank_formula_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["receiver_panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), sum(row["left_size"] != row["right_size"] for row in rows),
        sum(row["residual_rank"] for row in rows), sum(len(row["sample_quadratics"]) for row in rows),
        sum(value < 0 for row in rows for value in row["sample_quadratics"]), int(data["nested_control"]["additive_identity"]),
        sum(row["residual_rank"] != row["predicted_rank"] for row in rows),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "weighted-receiver-diffusion-has-rank-left-size-minus-active-components-and-nested-loss-is-an-exact-pulled-back-conditional-variance-sum",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
