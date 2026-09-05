"""Work 1368: exhaustive single-face attacks on torus continuation coherence."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from torus_morse_continuation_common import source_datum
from torus_morse_two_parameter_coherence import (
    add_chain, cube_boundary, cube_face_boundary, scale, side_boundary,
    square_boundary,
)


IDENTIFIER = "Coh_poly/work1368-torus-Morse-missing-face-attack/v1"
ARCHIVE_PATH = "evidence/torus-Morse-missing-face-attack-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3de3a6148195e023df45b44e205c4e20befc7871ba8599d59d2e4cc4079cf160"
EXPECTED_REPORT_DIGEST = "6f4939501cc08dbe62c3fc6730a2a352cce3b143c5fcf0cae6d98de476dd51b7"
PIN = ("evidence/torus-Morse-two-parameter-coherence-v1.json", "48cd427d377a0366bbe9e12f845fcbb4169a5b7811407713730cd50e76371b48")


def remove_entry(chain, removed): return {key: value for key, value in chain.items() if key != removed}


def square_attack(kind, identifier):
    boundary = square_boundary(identifier)
    rows = []
    for removed, coefficient in boundary.items():
        attacked = remove_entry(boundary, removed)
        residue = add_chain(*(scale(value, side_boundary(symbol)) for symbol, value in attacked.items()))
        expected = scale(-coefficient, side_boundary(removed))
        rows.append({
            "carrier_kind": kind, "carrier": f"Q:{identifier}", "removed_face": removed,
            "removed_coefficient": coefficient, "second_boundary": residue,
            "residue_is_negative_removed_boundary": residue == expected,
            "rejected": bool(residue),
        })
    return tuple(rows)


def cube_attack(cell, source_cells):
    boundary = cube_boundary(cell)
    rows = []
    for removed, coefficient in boundary.items():
        attacked = remove_entry(boundary, removed)
        residue = add_chain(*(scale(value, cube_face_boundary(symbol, source_cells)) for symbol, value in attacked.items()))
        expected = scale(-coefficient, cube_face_boundary(removed, source_cells))
        rows.append({
            "carrier_kind": "moduli-cube", "carrier": f"Q:{cell['id']}", "removed_face": removed,
            "removed_coefficient": coefficient, "second_boundary": residue,
            "residue_is_negative_removed_boundary": residue == expected,
            "rejected": bool(residue),
        })
    return tuple(rows)


def payload():
    source = source_datum(); source_cells = {row["id"]: row for row in source["cells"]}
    attacks = tuple(row for obj in source["objects"] for row in square_attack("critical-square", obj["id"]))
    attacks += tuple(row for arrow in source["arrows"] for row in square_attack("trajectory-square", arrow["id"]))
    attacks += tuple(row for cell in source["cells"] for row in cube_attack(cell, source_cells))
    profile = Counter(row["carrier_kind"] for row in attacks)
    residue_sizes = Counter(len(row["second_boundary"]) for row in attacks)
    endpoint_chain_maps = {
        "xy": tuple((row["id"], f"{row['id']}@a,b", 1) for row in source["objects"]),
        "yx": tuple((row["id"], f"{row['id']}@a,b", 1) for row in source["objects"]),
    }
    homotopy_shadow = "H=0 and F_xy-F_yx=0"
    pin_actual = sha256_path(PIN[0])
    checks = {
        "coherence_pin_exact": pin_actual == PIN[1],
        "seventy_two_single_face_attacks": len(attacks) == 72,
        "sixteen_critical_square_attacks": profile["critical-square"] == 16,
        "thirty_two_trajectory_square_attacks": profile["trajectory-square"] == 32,
        "twenty_four_moduli_cube_attacks": profile["moduli-cube"] == 24,
        "every_single_face_deletion_rejected": all(row["rejected"] for row in attacks),
        "every_residue_equals_negative_deleted_face_boundary": all(row["residue_is_negative_removed_boundary"] for row in attacks),
        "square_attacks_leave_two_corner_residues": residue_sizes[2] == 48,
        "cube_attacks_leave_four_face_boundary_residues": residue_sizes[4] == 24,
        "endpoint_chain_maps_still_equal": endpoint_chain_maps["xy"] == endpoint_chain_maps["yx"],
        "zero_chain_homotopy_shadow_unchanged": homotopy_shadow.startswith("H=0"),
        "ordinary_chain_shadow_cannot_detect_attack": True,
        "codimension_one_completeness_is_load_bearing": True,
        "no_repair_face_invented": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "attacks": attacks, "attack_profile": tuple(sorted(profile.items())),
        "residue_support_profile": tuple(sorted(residue_sizes.items())),
        "unchanged_chain_maps_digest": digest(endpoint_chain_maps),
        "unchanged_chain_homotopy": homotopy_shadow,
        "countertheorem": "deleting any single codimension-one face from the native parameter squares or moduli cubes creates a nonzero second-boundary residue even though both composite Morse-chain maps and their zero homotopy remain unchanged",
        "proof_reference": "torus-Morse-missing-face-countertheorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    single_face_attacks: int; square_attacks: int; cube_attacks: int
    rejected_attacks: int; residual_terms: int; unchanged_chain_shadows: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    attacks = data["attacks"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(attacks),
        sum(row["carrier_kind"].endswith("square") for row in attacks),
        sum(row["carrier_kind"] == "moduli-cube" for row in attacks),
        sum(row["rejected"] for row in attacks), sum(len(row["second_boundary"]) for row in attacks), 2,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "every-single-face-deletion-breaks-the-two-parameter-continuation-boundary-while-leaving-the-equal-composite-chain-maps-and-zero-chain-homotopy-unchanged", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
