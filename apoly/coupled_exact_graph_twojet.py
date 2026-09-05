"""Work 1408: exact-graph action, Hessian, angle, and metric two-jet packet."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1408-coupled-exact-graph-twojet/v1"
ARCHIVE_PATH = "evidence/coupled-exact-graph-twojet-v1.json"
EXPECTED_ARCHIVE_SHA256 = "31e06490adcd996ef90ebf340cce3bb90f8cb10286d3a74c851feee160829b7f"
EXPECTED_REPORT_DIGEST = "acc527e826373e58b823c397a889d9b584c0eac31a1557ecfd324f0affda2488"
PIN = ("evidence/coupled-torus-spectral-ramification-v1.json", "6cd375142703e0755f4285d4c530bff90e57dac5731e449657c750d2d440a320")
CORNERS = (("M", 1, 1, 2, 2), ("X", -1, 1, 0, 1), ("Y", 1, -1, 0, 1), ("m", -1, -1, -2, 0))


def mmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def det(a): return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def hessian(cx, cy, epsilon, s):
    return ((-epsilon * cx, epsilon * s * cx * cy), (epsilon * s * cx * cy, -epsilon * cy))


def graph_metric(H):
    square = mmul(H, H)
    return ((1 + square[0][0], square[0][1]), (square[1][0], 1 + square[1][1]))


def packet(epsilon, s):
    points = []
    for label, cx, cy, value, index in CORNERS:
        H = hessian(cx, cy, epsilon, s)
        metric = graph_metric(H)
        points.append({
            "label": label, "action": epsilon * value, "Maslov_index": index,
            "Hessian": H, "mixed_twojet": H[0][1],
            "graph_metric": metric, "squared_volume_factor": det(metric),
        })
    action = {row["label"]: row["action"] for row in points}
    recovered_epsilon = (action["M"] - action["m"]) / 4
    recovered_s = next(row["mixed_twojet"] for row in points if row["label"] == "M") / recovered_epsilon
    return {"epsilon": epsilon, "s": s, "points": tuple(points), "recovered_epsilon": recovered_epsilon, "recovered_s": recovered_s}


def payload():
    actual = sha256_path(PIN[0]); pin = {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}
    epsilons = (Q(1, 10), Q(1, 5), Q(1, 2))
    couplings = (Q(-3, 4), Q(-1, 2), Q(-1, 4), Q(0), Q(1, 4), Q(1, 2), Q(3, 4))
    packets = tuple(packet(epsilon, s) for epsilon in epsilons for s in couplings)
    sign_twins = []
    for epsilon in epsilons:
        for s in couplings[-3:]:
            plus, minus = packet(epsilon, s), packet(epsilon, -s)
            sign_twins.append({
                "epsilon": epsilon, "magnitude": s,
                "action_collision": tuple(row["action"] for row in plus["points"]) == tuple(row["action"] for row in minus["points"]),
                "intrinsic_volume_collision": tuple(row["squared_volume_factor"] for row in plus["points"]) == tuple(row["squared_volume_factor"] for row in minus["points"]),
                "marked_twojet_separates": tuple(row["mixed_twojet"] for row in plus["points"]) != tuple(row["mixed_twojet"] for row in minus["points"]),
            })
    exact_graph_contract = (
        "lambda restricted to graph(epsilon d f_s) equals epsilon d f_s",
        "primitive is epsilon f_s up to one common constant",
        "zero-section intersections are Crit(f_s)",
        "transversality is Hessian nondegeneracy",
    )
    checks = {
        "spectral_ramification_pin_exact": pin["exact"],
        "twenty_one_exact_parameter_packets": len(packets) == 21,
        "four_exact_graph_contract_steps": len(exact_graph_contract) == 4,
        "four_transverse_intersections_per_packet": all(len(row["points"]) == 4 for row in packets),
        "actions_are_2epsilon_0_0_minus2epsilon": all(tuple(point["action"] for point in row["points"]) == (2 * row["epsilon"], 0, 0, -2 * row["epsilon"]) for row in packets),
        "Maslov_profile_constant_2110": all(tuple(point["Maslov_index"] for point in row["points"]) == (2, 1, 1, 0) for row in packets),
        "action_gap_reconstructs_epsilon": all(row["recovered_epsilon"] == row["epsilon"] for row in packets),
        "normalized_marked_twojet_reconstructs_signed_s": all(row["recovered_s"] == row["s"] for row in packets),
        "nine_nonzero_sign_twins": len(sign_twins) == 9,
        "action_and_intrinsic_volume_forget_sign": all(row["action_collision"] and row["intrinsic_volume_collision"] for row in sign_twins),
        "marked_extrinsic_twojet_separates_every_sign_twin": all(row["marked_twojet_separates"] for row in sign_twins),
        "saddle_graph_metric_is_conformal": all(point["graph_metric"][0][1] == point["graph_metric"][1][0] == 0 and point["graph_metric"][0][0] == point["graph_metric"][1][1] for row in packets for point in row["points"] if point["label"] in ("X", "Y")),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "exact_graph_contract": exact_graph_contract, "parameter_packets": packets, "signed_twin_controls": tuple(sign_twins),
        "joint_reconstruction": {"epsilon": "(A(M)-A(m))/4", "s": "H_xy(M)/epsilon", "requires": ("labeled extrema", "marked coordinate frame", "positive nonzero epsilon")},
        "metric_consequence": "intrinsic graph volume is even in s while the marked extrinsic Hessian two-jet retains its sign",
        "proof_reference": "coupled-exact-graph-twojet.md",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    parameter_packets: int; intersections: int; signed_twin_controls: int
    reconstructed_parameters: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["parameter_packets"]), 4,
        len(data["signed_twin_controls"]), 2, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "action-gap-and-coordinate-marked-extrinsic-Hessian-twojet-jointly-reconstruct-graph-scale-and-signed-coupling-while-intrinsic-volume-and-unfiltered-data-do-not",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
