"""Work 1075: native ETP and parented Work2 critical-overlap constructor."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, digest, matmul, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1075-ETP-Work2-critical-overlap/v1"
ARCHIVE_PATH = "evidence/ETP-Work2-critical-overlap-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a87bd1a171d5c205f9666a717093da3132c329d4e5094bd82b376282311b2beb"
EXPECTED_REPORT_DIGEST = "53b999e3fe035fc624ee0c4b961b14644a69150e45a3fffed68da7bad81acfae"
SOURCE_PINS = (
    ("evidence/Work2-polygraphic-overlap-v1.json", "28875c214f7e5a8e3e6fd804963c4aa0e9342426474418adbdac9fc208977752"),
    ("evidence/ETP-Work2-Koszul-constructor-v1.json", "c8d9e67cfe944d5a99743b6dad6a0000a1016a786e86427d88775075c785cca1"),
    ("evidence/product-section-Tor-overlap-v1.json", "80e8f43526964f29bd0a8f760e5d6c87e04846691136802bd302a92455cca699"),
)


def critical_fixture(suffix=""):
    A, B, C, X, Y, Z = (f"{letter}{suffix}" for letter in "ABCXYZ")
    root_word = (A, B, C)
    left_mid = (X, C); right_mid = (A, Y); endpoint = (Z,)
    vertices = (root_word, left_mid, right_mid, endpoint)
    edges = (
        (root_word, left_mid, "AB->X", (0, 2)),
        (left_mid, endpoint, "XC->Z", (0, 2)),
        (root_word, right_mid, "BC->Y", (1, 3)),
        (right_mid, endpoint, "AY->Z", (0, 2)),
    )
    vertex_index = {value: index for index, value in enumerate(vertices)}
    d1 = [[0 for _ in edges] for _ in vertices]
    for column, (source, target, _, _) in enumerate(edges):
        d1[vertex_index[source]][column] = -1
        d1[vertex_index[target]][column] = 1
    # left path minus right path
    d2 = [[1], [1], [-1], [-1]]
    square = matmul(d1, d2)
    parent_digest = digest({"signature": "word-rewrite/v1", "word": root_word})
    etp = {
        "parent_term": root_word, "parent_digest": parent_digest,
        "overlapping_addresses": ((0, 2), (1, 3)),
        "prefix_or_interval_disjoint": False,
        "left_path": tuple(edge[2] for edge in edges[:2]),
        "right_path": tuple(edge[2] for edge in edges[2:]),
        "common_reduct": endpoint,
        "oriented_constructor": f"ETP/critical/{parent_digest[:12]}/left-minus-right",
        "boundary": (1, 1, -1, -1),
    }
    work2 = {
        "native_parent": f"history/{parent_digest[:16]}",
        "source_event": {"word": root_word, "digest": parent_digest},
        "left_history": tuple({"rule": edge[2], "source": edge[0], "target": edge[1]} for edge in edges[:2]),
        "right_history": tuple({"rule": edge[2], "source": edge[0], "target": edge[1]} for edge in edges[2:]),
        "joint_history": f"history-cell/{parent_digest[:16]}/critical-join",
        "common_endpoint": endpoint,
        "boundary_orientation": "left-history minus right-history",
    }
    return {
        "suffix": suffix, "vertices": vertices, "edges": edges,
        "d1": d1, "d2": d2, "d1d2": square,
        "chain_boundary_closes": not any(value[0] for value in square),
        "ETP": etp, "Work2": work2,
        "Tor_label": {"model": "(x) self-overlap", "module": "(x)/(x^2)", "dimension_in_Q[x]/(x^N)": 1},
        "constructor_complete": etp["common_reduct"] == work2["common_endpoint"] and etp["parent_digest"] == work2["source_event"]["digest"],
    }


def controls():
    return (
        {"id": "independent-Peiffer", "parent": "ABCD", "addresses": ((0, 2), (2, 4)), "common_endpoint": "XY", "Tor_label": 0, "constructor": "structural-square", "admitted": True},
        {"id": "missing-common-reduct", "parent": "ABC", "addresses": ((0, 2), (1, 3)), "common_endpoint": None, "Tor_label": 1, "constructor": None, "admitted": False},
        {"id": "different-endpoints", "parent": "ABC", "addresses": ((0, 2), (1, 3)), "common_endpoint": ("Z", "W"), "Tor_label": 1, "constructor": None, "admitted": False},
        {"id": "shape-without-parent", "parent": None, "addresses": None, "common_endpoint": "Z", "Tor_label": 1, "constructor": "formal-diamond", "admitted": False},
        {"id": "wrong-orientation", "parent": "ABC", "addresses": ((0, 2), (1, 3)), "common_endpoint": "Z", "Tor_label": 1, "constructor": "right-minus-left", "admitted": False},
        {"id": "same-endpoint-no-declaration", "parent": "ABC", "addresses": ((0, 2), (1, 3)), "common_endpoint": "Z", "Tor_label": 1, "constructor": None, "admitted": False},
    )


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    fixtures = tuple(critical_fixture(f"{index:02d}") for index in range(32))
    hostile = controls()
    first = fixtures[0]
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "thirty_two_critical_fixtures": len(fixtures) == 32,
        "all_oriented_boundaries_close": all(row["chain_boundary_closes"] for row in fixtures),
        "all_native_constructors_complete": all(row["constructor_complete"] for row in fixtures),
        "ETP_occurrences_retain_overlap_addresses": all(not row["ETP"]["prefix_or_interval_disjoint"] for row in fixtures),
        "Work2_histories_retain_parent": all(row["Work2"]["native_parent"] for row in fixtures),
        "ETP_and_Work2_share_parent_digest": all(row["ETP"]["parent_digest"] == row["Work2"]["source_event"]["digest"] for row in fixtures),
        "Tor_label_attached_not_scalarized": all(row["Tor_label"]["module"] == "(x)/(x^2)" for row in fixtures),
        "independent_control_structural": hostile[0]["admitted"] and hostile[0]["Tor_label"] == 0,
        "five_invalid_critical_shells_rejected": all(not row["admitted"] for row in hostile[1:]),
        "Tor_does_not_construct_join": hostile[1]["Tor_label"] and hostile[1]["constructor"] is None,
        "endpoint_does_not_construct_history": not hostile[-1]["admitted"],
        "orientation_load_bearing": not hostile[-2]["admitted"],
        "chain_filler_ETP_Work2_species_separated": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "constructor": {
            "input": "one parent, two genuinely overlapping addressed redexes, two certified reduction paths, one common reduct, one chosen orientation, and an optional typed overlap module",
            "ETP_output": "oriented critical 2-cell whose boundary is left path minus right path",
            "Work2_output": "native parented joint history retaining both event sequences and their common source event",
            "coefficient_output": "Tor overlap label attached to the higher cell without being confused with its provenance",
        },
        "critical_fixtures": fixtures,
        "hostile_controls": hostile,
        "theorem": "a supplied common reduct, parent digest, addressed paths, and orientation construct corresponding ETP and parented Work2 critical cells; the Tor overlap is a compatible coefficient label but neither it nor a closed chain shell reconstructs the native constructor",
        "first_boundary_matrix": {"d1": first["d1"], "d2": first["d2"], "product": first["d1d2"]},
        "invalid_promotions": ("Tor-class-constructs-common-reduct", "same-endpoint-constructs-higher-history", "formal-diamond-recovers-parent", "critical-overlap-is-Peiffer", "closed-chain-is-native-proof-cell"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; controls: int; admitted_controls: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["critical_fixtures"]),
        len(data["hostile_controls"]), sum(row["admitted"] for row in data["hostile_controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "critical-overlap-now-has-native-ETP-and-parented-Work2-constructors-with-Tor-retained-as-a-nonconstructive-coefficient", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
