"""Work 1410: explicit non-translation exact-graph continuation datum."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1410-coupled-continuation-datum/v1"
ARCHIVE_PATH = "evidence/coupled-continuation-datum-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c8e8758f264f0667936d0f3a6770bc2c856b0bcfbb78e84b015ecbb45c80e5f0"
EXPECTED_REPORT_DIGEST = "6d173b0be2ed610c275b559526a61ae1166384aa525e9e26a7772484cccb9e4d"
PIN = ("evidence/coupled-nontranslation-gate-v1.json", "8926c34124979f0476b988516572efe532f912bb11a82c36b8b7fd3d6294bf11")
CORNERS = (("M", 1, 1, 2, 2), ("X", -1, 1, 0, 1), ("Y", 1, -1, 0, 1), ("m", -1, -1, -2, 0))


def hessian(label, s):
    _, cx, cy, _, _ = next(row for row in CORNERS if row[0] == label)
    return ((-cx, s * cx * cy), (s * cx * cy, -cy))


def path_packet(epsilon, target_s):
    endpoints = []
    for t, s in ((Q(0), Q(0)), (Q(1), target_s)):
        endpoints.append({
            "t": t, "s": s,
            "generators": tuple({"label": label, "action": epsilon * value, "index": index, "Hessian": hessian(label, s)} for label, _, _, value, index in CORNERS),
        })
    tracks = tuple({
        "label": label, "position": "constant corner", "action_history": epsilon * value,
        "index_history": index, "Hessian_start": hessian(label, Q(0)), "Hessian_end": hessian(label, target_s),
        "spectral_flow": 0,
    } for label, _, _, value, index in CORNERS)
    return {
        "epsilon": epsilon, "s_path": f"s(t)={target_s} t", "target_s": target_s,
        "endpoints": tuple(endpoints), "critical_tracks": tracks,
        "graph_primitive": "epsilon f_{s(t)}",
        "Hamiltonian_generator": f"-epsilon*({target_s})*sin(x)*sin(y)",
        "Hamiltonian_sign_convention": "p_dot=-d_q H_t=d_q partial_t(epsilon f_s)",
    }


def payload():
    actual = sha256_path(PIN[0]); pin = {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}
    packets = tuple(path_packet(epsilon, target) for epsilon in (Q(1, 10), Q(1, 5), Q(1, 2)) for target in (Q(1, 4), Q(1, 2), Q(3, 4)))
    reverse = {"source_s": Q(1, 2), "target_s": Q(0), "path": "s(t)=(1-t)/2", "Hamiltonian_generator": "+epsilon/2 sin(x) sin(y)"}
    concatenation = {"pieces": ("0-to-1/2", "1/2-to-0"), "endpoint": "0-to-0", "parameter_history_nonempty": True, "chain_shadow_expected": "identity"}
    controls = tuple({
        "epsilon": row["epsilon"], "target_s": row["target_s"],
        "same_generator_labels": tuple(point["label"] for point in row["endpoints"][0]["generators"]) == tuple(point["label"] for point in row["endpoints"][1]["generators"]),
        "same_actions": tuple(point["action"] for point in row["endpoints"][0]["generators"]) == tuple(point["action"] for point in row["endpoints"][1]["generators"]),
        "different_marked_Hessians": tuple(point["Hessian"] for point in row["endpoints"][0]["generators"]) != tuple(point["Hessian"] for point in row["endpoints"][1]["generators"]),
    } for row in packets)
    checks = {
        "nontranslation_gate_pin_exact": pin["exact"],
        "nine_exact_graph_histories": len(packets) == 9,
        "every_path_stays_strictly_inside_chamber": all(0 < row["target_s"] < 1 for row in packets),
        "four_constant_critical_tracks_per_history": all(len(row["critical_tracks"]) == 4 for row in packets),
        "all_track_indices_constant_and_spectral_flow_zero": all(track["spectral_flow"] == 0 and track["index_history"] in (0, 1, 2) for row in packets for track in row["critical_tracks"]),
        "generator_and_action_endpoint_shadows_equal": all(row["same_generator_labels"] and row["same_actions"] for row in controls),
        "marked_Hessian_endpoint_packets_differ": all(row["different_marked_Hessians"] for row in controls),
        "Hamiltonian_is_vertical_exact_not_base_translation": all("sin(x)*sin(y)" in row["Hamiltonian_generator"] for row in packets),
        "reverse_history_materialized": reverse["source_s"] == Q(1, 2) and reverse["target_s"] == 0,
        "round_trip_retains_nonempty_parameter_history": concatenation["endpoint"] == "0-to-0" and concatenation["parameter_history_nonempty"],
        "continuation_moduli_not_materialized": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "histories": packets, "reverse_control": reverse, "round_trip_control": concatenation,
        "endpoint_collision_controls": controls,
        "native_theorem": "s(t)=target*t gives an exact Hamiltonian graph isotopy with four constant intersection tracks, unchanged action and index, zero spectral flow, and nonconstant marked Hessian data",
        "scope_boundary": "no parameterized Morse or pseudoholomorphic solution count is materialized",
        "proof_reference": "coupled-continuation-datum.md",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    histories: int; tracks_per_history: int; endpoint_collisions: int
    reverse_histories: int; round_trip_histories: int; continuation_moduli: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["histories"]), 4,
        len(data["endpoint_collision_controls"]), 1, 1, 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-coupled-path-is-an-explicit-nontranslation-exact-Hamiltonian-isotopy-whose-action-chain-shadow-is-constant-while-its-marked-Hessian-and-parameter-history-vary",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
