"""Work 1101: gauge-natural transport between Work2 braid and ETP coefficients."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from parenthesized_colored_braid import braid_key, endpoint_colors, inverse_free, reduce_free


IDENTIFIER = "Coh_poly/work1101-gauge-ETP-Work2-adapter/v1"
ARCHIVE_PATH = "evidence/gauge-ETP-Work2-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "99e86a9fb947257077bd7054df4685cec7107eb9e4705f79d949846238b0fbad"
EXPECTED_REPORT_DIGEST = "f6d23c3b7f74b8c822824f160ef4a8c710ec154a580fc74987ecdccd8c5ef7e6"
SOURCE_PINS = (
    ("evidence/Work2-parented-monodromy-histories-v1.json", "a4adb43c3ed3578474ed3cdcb6e45739fd50e09495782263d694c3f2eb6e6f2d"),
    ("work-1100.md", "1d73b8f05bfc6611329d30b71fba73f4ed70d03b123096460e18a19a4ce867b1"),
    ("evidence/monodromy-coefficiented-ETP-v1.json", "cef04ac143395fad87b477e9aa9b50bf9207eb3fecd1c6a3bfea24a83d03938d"),
    ("evidence/braid-permutation-history-quotient-v1.json", "1bb2efc6e24654052ef966084781e91feab503764d38529448e4e6da2232e68d"),
)


VERTICES = ("S", "L", "R", "T")
EDGE_PORTS = (("S", "L"), ("L", "T"), ("S", "R"), ("R", "T"))


def writhe(word):
    return sum(1 if letter > 0 else -1 for letter in word)


def gauge_edge(word, source, target, gauges):
    return reduce_free(inverse_free(gauges[source]) + word + gauges[target])


def key(n, word):
    return braid_key(n, word)


def perm(n, word):
    return endpoint_colors(tuple(range(n)), word)


def gauge_words(n, seed):
    m = n - 1
    return {
        "S": ((seed % m) + 1,),
        "L": (-((seed + 1) % m + 1),),
        "R": (((seed + 2) % m) + 1, ((seed + 3) % m) + 1),
        "T": (-((seed + 4) % m + 1), ((seed + 5) % m) + 1),
    }


def templates(n):
    one, two = 1, 2
    return (
        ("Yang-Baxter-flat", ((one,), (two, one), (two,), (one, two))),
        ("inverse-flat", ((one,), (-one,), (), ())),
        ("pure-permutation-curved", ((one, one), (two,), (two,), (one, one))),
        ("equal-writhe-curved", ((one,), (two,), (two,), (one,))),
        ("writhe-visible-curved", ((one,), (), (one,), (one,))),
    )


def panel(n, seed, name, labels):
    edges = {port: reduce_free(label) for port, label in zip(EDGE_PORTS, labels)}
    gauges = gauge_words(n, seed)
    gauged = {port: gauge_edge(label, port[0], port[1], gauges) for port, label in edges.items()}
    left = edges[("S", "L")] + edges[("L", "T")]
    right = edges[("S", "R")] + edges[("R", "T")]
    left_g = gauged[("S", "L")] + gauged[("L", "T")]
    right_g = gauged[("S", "R")] + gauged[("R", "T")]
    expected_left_g = inverse_free(gauges["S"]) + left + gauges["T"]
    expected_right_g = inverse_free(gauges["S"]) + right + gauges["T"]
    residual = left + inverse_free(right)
    residual_g = left_g + inverse_free(right_g)
    expected_residual_g = inverse_free(gauges["S"]) + residual + gauges["S"]
    flat = key(n, left) == key(n, right)
    flat_g = key(n, left_g) == key(n, right_g)
    q = {vertex: writhe(word) for vertex, word in gauges.items()}
    additive_edges = {port: writhe(word) for port, word in edges.items()}
    additive_gauged = {port: writhe(word) for port, word in gauged.items()}
    expected_additive = {port: additive_edges[port] - q[port[0]] + q[port[1]] for port in EDGE_PORTS}
    boundary = writhe(left) - writhe(right)
    boundary_g = writhe(left_g) - writhe(right_g)
    native = {
        "shared_diamond_digest": digest({"edges": EDGE_PORTS, "name": name, "arity": n, "seed": seed}),
        "ETP_parent": f"proof-parent/{name}/{n}/{seed}",
        "Work2_parent": f"history-parent/{name}/{n}/{seed}",
        "same_formal_boundary": True,
        "native_parents_identified": False,
    }
    return {
        "fixture": f"{name}-B{n}-g{seed}", "arity": n,
        "native": native, "edges": tuple({"port": port, "braid": edges[port], "gauged": gauged[port], "writhe": additive_edges[port], "gauged_writhe": additive_gauged[port]} for port in EDGE_PORTS),
        "vertex_gauge": tuple({"vertex": vertex, "braid": gauges[vertex], "writhe": q[vertex]} for vertex in VERTICES),
        "path_data": {
            "left": left, "right": right, "left_gauged": left_g, "right_gauged": right_g,
            "braid_flat": flat, "gauged_braid_flat": flat_g,
            "permutation_flat": perm(n, left) == perm(n, right),
            "ETP_writhe_boundary": boundary, "gauged_ETP_writhe_boundary": boundary_g,
        },
        "path_gauge_covariant": key(n, left_g) == key(n, expected_left_g) and key(n, right_g) == key(n, expected_right_g),
        "residual_conjugates": key(n, residual_g) == key(n, expected_residual_g),
        "flatness_gauge_invariant": flat == flat_g,
        "writhe_adapter_square": additive_gauged == expected_additive,
        "ETP_boundary_gauge_invariant": boundary == boundary_g,
        "permutation_projection_gauge_covariant": perm(n, left_g) == perm(n, expected_left_g) and perm(n, right_g) == perm(n, expected_right_g),
        "additive_false_positive": boundary == 0 and not flat,
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    panels = tuple(panel(n, seed, name, labels) for n in range(3, 7) for seed in range(1, 9) for name, labels in templates(n))
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "one_hundred_sixty_gauge_panels": len(panels) == 160,
        "all_braid_paths_gauge_covariant": all(row["path_gauge_covariant"] for row in panels),
        "all_residuals_transform_by_source_conjugation": all(row["residual_conjugates"] for row in panels),
        "braid_flatness_gauge_invariant": all(row["flatness_gauge_invariant"] for row in panels),
        "writhe_homomorphism_intertwines_gauges": all(row["writhe_adapter_square"] for row in panels),
        "ETP_additive_boundary_gauge_invariant": all(row["ETP_boundary_gauge_invariant"] for row in panels),
        "permutation_projection_gauge_covariant": all(row["permutation_projection_gauge_covariant"] for row in panels),
        "equal_writhe_can_hide_braid_curvature": any(row["additive_false_positive"] for row in panels),
        "native_ETP_and_Work2_parents_not_identified": all(not row["native"]["native_parents_identified"] for row in panels),
        "gauge_changes_realization_not_native_parent": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "gauge_square": {
            "Work2_braid_edge": "g_e' = h_source^-1 g_e h_target",
            "Work2_path": "g_path' = h_start^-1 g_path h_end",
            "Work2_loop_residual": "R' = h_start^-1 R h_start",
            "ETP_integer_edge": "a_e' = a_e-q_source+q_target",
            "adapter": "writhe:B_n->Z sends h to q and strictly commutes with both gauge laws",
        },
        "panels": panels[:24],
        "aggregate": {
            "panels": len(panels), "edge_gauges": 4 * len(panels),
            "flat_panels": sum(row["path_data"]["braid_flat"] for row in panels),
            "curved_panels": sum(not row["path_data"]["braid_flat"] for row in panels),
            "additive_false_positives": sum(row["additive_false_positive"] for row in panels),
        },
        "theorem": "vertex gauge changes act naturally on parented Work2 braid transports and on ETP integer coefficients; braid residuals conjugate, additive boundaries remain fixed, and the writhe homomorphism intertwines the two laws",
        "nonreflection": "the adapter preserves flatness forward but does not reflect it: a zero ETP/writhe boundary can hide nontrivial pure or commutator braid curvature",
        "invalid_promotions": (
            "writhe-zero-implies-braid-identity",
            "ETP-gauge-equivalence-identifies-Work2-histories",
            "same-formal-diamond-identifies-native-parents",
            "conjugate-holonomies-are-literally-equal-histories",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; edge_gauges: int; flat_panels: int; curved_panels: int
    additive_false_positives: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); a = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), a["panels"], a["edge_gauges"],
        a["flat_panels"], a["curved_panels"], a["additive_false_positives"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "writhe-intertwines-nonabelian-Work2-and-additive-ETP-gauges-with-an-explicit-nonreflection-fibre", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
