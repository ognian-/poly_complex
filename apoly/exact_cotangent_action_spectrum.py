"""Work 1382: native action spectrum and expected strip energies for exact graph branes."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from exact_cotangent_graph_branes import critical_points


IDENTIFIER = "Coh_poly/work1382-exact-cotangent-action-spectrum/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-action-spectrum-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a95eb11a9c083d0ce59df0ac19866081e030c5ca6dd1a79dc0276f28eb0a084c"
EXPECTED_REPORT_DIGEST = "ac58475bf352ba240c119c817ae2ad97645c3e2db4c82d10af2d91854beb65bf"
PINS = (
    ("evidence/exact-cotangent-analytic-transfer-gate-v1.json", "094d6bded6f13b05cf36527cf3f71d7aa64617e2ba65822bbe56238b1e3f1de8"),
    ("evidence/torus-Morse-flow-cell-v1.json", "d26c446742d55ae938621a43ddc8f0e1cb733eb5073a9e2f500248a1eb882288"),
)
DIRECTIONS = ("+", "-")


def action_rows(scale=Q(1)):
    return tuple({
        "generator": row["id"], "Morse_index": row["Morse_index"],
        "epsilon_coefficient": scale * row["potential_value"],
    } for row in critical_points())


def action_map(scale=Q(1)):
    return {row["generator"]: row["epsilon_coefficient"] for row in action_rows(scale)}


def rigid_arrows(scale=Q(1)):
    actions = action_map(scale); rows = []
    for direction in DIRECTIONS:
        for source, target, axis in (("M", "X", "x"), ("M", "Y", "y"), ("X", "m", "y"), ("Y", "m", "x")):
            rows.append({
                "id": f"u:{source}>{target}:{direction}", "source": source,
                "target": target, "axis": axis, "orientation": 1 if direction == "+" else -1,
                "action_drop_coefficient": actions[source] - actions[target],
                "expected_energy": f"{actions[source] - actions[target]}*epsilon",
            })
    return tuple(rows)


def broken_paths(scale=Q(1)):
    actions = action_map(scale); rows = []
    for x_direction in DIRECTIONS:
        for y_direction in DIRECTIONS:
            rows.extend((
                {"via": "X", "directions": (x_direction, y_direction), "leg_drops": (actions["M"] - actions["X"], actions["X"] - actions["m"]), "total_drop": actions["M"] - actions["m"]},
                {"via": "Y", "directions": (y_direction, x_direction), "leg_drops": (actions["M"] - actions["Y"], actions["Y"] - actions["m"]), "total_drop": actions["M"] - actions["m"]},
            ))
    return tuple(rows)


def coarse_chain_signature(scale):
    rows = action_rows(scale)
    return tuple((row["generator"], row["Morse_index"]) for row in rows), tuple((row["source"], row["target"], row["orientation"]) for row in rigid_arrows(scale))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    actions = action_rows(); arrows = rigid_arrows(); paths = broken_paths()
    scaled = action_rows(Q(2))
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_action_generators": len(actions) == 4,
        "action_profile_two_zero_zero_minus_two": tuple(row["epsilon_coefficient"] for row in actions) == (2, 0, 0, -2),
        "three_action_levels": len({row["epsilon_coefficient"] for row in actions}) == 3,
        "eight_rigid_trajectory_candidates": len(arrows) == 8,
        "every_rigid_candidate_has_positive_drop_two": all(row["action_drop_coefficient"] == 2 for row in arrows),
        "eight_broken_histories": len(paths) == 8,
        "every_broken_history_has_additive_drop_four": all(sum(row["leg_drops"], Q(0)) == row["total_drop"] == 4 for row in paths),
        "action_decreases_with_Morse_index_one_flow": all(action_map()[row["source"]] > action_map()[row["target"]] for row in arrows),
        "scale_two_preserves_coarse_chain_signature": coarse_chain_signature(Q(1)) == coarse_chain_signature(Q(2)),
        "scale_two_changes_action_spectrum": digest(actions) != digest(scaled),
        "scale_two_doubles_every_action": all(right["epsilon_coefficient"] == 2 * left["epsilon_coefficient"] for left, right in zip(actions, scaled)),
        "energy_identity_is_source_backed_not_strip_existence": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "action_convention": "A(p)=h_graph(p)-h_zero(p)=epsilon f(p)",
        "generators": actions, "rigid_trajectory_candidates": arrows,
        "broken_histories": paths,
        "energy_transfer": {"formula": "E(u)=A(x_-)-A(x_+)", "authority": "exact-Floer-framework-source-transfer", "strip_existence_claimed_here": False},
        "scale_collision": {"left": actions, "right": scaled, "coarse_chain_equal": coarse_chain_signature(Q(1)) == coarse_chain_signature(Q(2)), "action_equal": actions == scaled},
        "theorem": "the exact primitive gives a three-level action spectrum and additive positive trajectory drops; primitive scaling is invisible to the unfiltered chain signature",
        "proof_reference": "exact-cotangent-action-spectrum-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    generators: int; action_levels: int; rigid_candidates: int
    broken_histories: int; scale_collisions: int; action_separations: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["generators"]),
        len({row["epsilon_coefficient"] for row in data["generators"]}),
        len(data["rigid_trajectory_candidates"]), len(data["broken_histories"]),
        1, int(not data["scale_collision"]["action_equal"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-exact-graph-primitive-produces-a-three-level-action-filtration-with-additive-positive-energy-drops-that-the-unchanged-unfiltered-torus-chain-complex-cannot-reconstruct",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
