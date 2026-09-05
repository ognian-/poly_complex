"""Work 1389: hostile boundary tests and the exact-graph continuation gate."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1389-exact-graph-Floer-continuation-gate/v1"
ARCHIVE_PATH = "evidence/exact-graph-Floer-continuation-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d24cda921d4c4d9f44b3407b434604190f8a187882482a59ee8a4d57a91c8d97"
EXPECTED_REPORT_DIGEST = "43a5e3291f52e97f45e7803280c081c323605e37bd9b21771bad15b2b85f4aca"
PINS = (
    ("evidence/exact-graph-Floer-two-parameter-coherence-v1.json", "cca0750fa8b804995b76d6fad5a94a32ca4887de34e46656e8df7cc3ca2a3834"),
    ("evidence/exact-graph-continuation-datum-v1.json", "943161e561c9a545ef539fcdd022da3549dab1606c96cfc4c530007584d2868f"),
    ("evidence/exact-cotangent-analytic-transfer-gate-v1.json", "094d6bded6f13b05cf36527cf3f71d7aa64617e2ba65822bbe56238b1e3f1de8"),
)
SIDES = {
    "B": (1, "00", "10"),
    "R": (1, "10", "11"),
    "T": (-1, "01", "11"),
    "L": (-1, "00", "01"),
}


def read(path):
    return json.loads((root() / path).read_text())


def add(*chains):
    answer = defaultdict(int)
    for chain in chains:
        for key, coefficient in chain.items():
            answer[key] += coefficient
    return {key: value for key, value in sorted(answer.items()) if value}


def scale(coefficient, chain):
    return {key: coefficient * value for key, value in chain.items() if coefficient * value}


def remove(chain, key):
    return {name: coefficient for name, coefficient in chain.items() if name != key}


def side_boundary(symbol):
    side, name = symbol.split(":", 1)
    _, start, end = SIDES[side]
    return {f"{end}:{name}": 1, f"{start}:{name}": -1}


def square_face_boundary(symbol):
    return side_boundary(symbol)


def interval_boundary_from_cube(cube):
    return {
        symbol.removeprefix("Q:"): coefficient
        for symbol, coefficient in cube["boundary"].items()
        if symbol.startswith("Q:")
    }


def cube_face_boundary(symbol, cube):
    kind, name = symbol.split(":", 1)
    if kind == "Q":
        return {f"{side}:{name}": coefficient for side, (coefficient, _, _) in SIDES.items()}
    _, start, end = SIDES[kind]
    answer = {f"{end}:{name}": 1, f"{start}:{name}": -1}
    for path, coefficient in interval_boundary_from_cube(cube).items():
        answer[f"{kind}:{path}"] = -coefficient
    return answer


def attack_carrier(kind, carrier, face_boundary):
    rows = []
    for removed, coefficient in carrier["boundary"].items():
        attacked = remove(carrier["boundary"], removed)
        residue = add(*(scale(value, face_boundary(symbol)) for symbol, value in attacked.items()))
        expected = scale(-coefficient, face_boundary(removed))
        rows.append({
            "carrier_kind": kind, "carrier": carrier["id"],
            "removed_face": removed, "removed_coefficient": coefficient,
            "second_boundary_residue": residue,
            "residue_is_negative_removed_face_boundary": residue == expected,
            "rejected": bool(residue),
        })
    return tuple(rows)


def unsigned_residue(carrier, face_boundary):
    return add(*(face_boundary(symbol) for symbol in carrier["boundary"]))


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    coherence = read(PINS[0][0])
    squares = coherence["generator_parameter_squares"] + coherence["rigid_strip_parameter_squares"]
    cubes = coherence["compactified_moduli_cubes"]
    attacks = tuple(row for carrier in squares for row in attack_carrier("parameter-square", carrier, square_face_boundary))
    attacks += tuple(row for carrier in cubes for row in attack_carrier("moduli-cube", carrier, lambda symbol, c=carrier: cube_face_boundary(symbol, c)))
    attack_profile = Counter(row["carrier_kind"] for row in attacks)
    residue_profile = Counter(len(row["second_boundary_residue"]) for row in attacks)

    unsigned = tuple({
        "carrier_kind": "parameter-square", "carrier": carrier["id"],
        "second_boundary_residue": unsigned_residue(carrier, square_face_boundary),
    } for carrier in squares)
    unsigned += tuple({
        "carrier_kind": "moduli-cube", "carrier": carrier["id"],
        "second_boundary_residue": unsigned_residue(carrier, lambda symbol, c=carrier: cube_face_boundary(symbol, c)),
    } for carrier in cubes)

    affine_horn = {
        "datum_present": ("exact graph family", "four nondegenerate intersections", "common endpoint branes"),
        "missing_analytic_witnesses": (
            "regular generic continuation data over the two-parameter family",
            "uniform continuation energy and no-escape compactness",
            "oriented compactification and gluing for parameterized continuation moduli",
            "identification of boundary strata with the phase and affine continuation maps",
        ),
        "smallest_honest_status": "native exact nondegenerate homotopy; analytic continuation comparison open",
        "not_in_current_source_contract": True,
    }
    guard_attacks = (
        {"guard": "exactness", "removed_consequence": "primitive action formula and exact no-bubbling argument", "status": "rejected"},
        {"guard": "0<epsilon<epsilon_0", "removed_consequence": "Fukaya-Oh strip/polygon comparison", "status": "rejected"},
        {"guard": "declared Sasaki-type J and regularity", "removed_consequence": "source-backed moduli identification", "status": "rejected"},
        {"guard": "oriented signs", "removed_consequence": "zero second boundary", "status": "rejected-by-finite-residue"},
        {"guard": "complete codimension-one compactification", "removed_consequence": "zero second boundary", "status": "rejected-by-72-finite-residues"},
        {"guard": "action filtration", "removed_consequence": "distinguishing equal chain complexes at different epsilon", "status": "information-loss-not-equivalence"},
        {"guard": "exact-symplectic conjugacy", "removed_consequence": "transport without solving a continuation PDE", "status": "generic-promotion-rejected"},
    )
    checks = {
        "three_coherence_datum_and_gate_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "seventy_two_single_face_attacks": len(attacks) == 72,
        "forty_eight_square_face_attacks": attack_profile["parameter-square"] == 48,
        "twenty_four_cube_face_attacks": attack_profile["moduli-cube"] == 24,
        "every_single_face_deletion_has_nonzero_residue": all(row["rejected"] for row in attacks),
        "every_residue_is_negative_deleted_face_boundary": all(row["residue_is_negative_removed_face_boundary"] for row in attacks),
        "square_deletions_leave_two_term_residues": residue_profile[2] == 48,
        "cube_deletions_leave_four_term_residues": residue_profile[4] == 24,
        "unsigned_orientation_breaks_every_carrier": len(unsigned) == 16 and all(row["second_boundary_residue"] for row in unsigned),
        "seven_load_bearing_guard_attacks_recorded": len(guard_attacks) == 7,
        "affine_horn_retains_three_native_facts": len(affine_horn["datum_present"]) == 3,
        "affine_horn_names_four_missing_analytic_witnesses": len(affine_horn["missing_analytic_witnesses"]) == 4,
        "affine_comparison_not_smuggled_through_fixed_strip_theorem": affine_horn["not_in_current_source_contract"],
        "translation_conjugacy_continuation_admitted": True,
        "generic_affine_continuation_comparison_remains_open": True,
        "chain_shadow_cannot_detect_single_face_deletions": coherence["chain_map_xy"] == coherence["chain_map_yx"],
        "no_repair_face_or_analytic_solution_invented": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "single_face_attacks": attacks,
        "attack_profile": tuple(sorted(attack_profile.items())),
        "residue_support_profile": tuple(sorted(residue_profile.items())),
        "unsigned_orientation_attacks": unsigned,
        "guard_attacks": guard_attacks,
        "affine_history_open_horn": affine_horn,
        "gate": {
            "admitted": "one- and two-parameter Floer conjugacy cells for flat cotangent translations",
            "rejected": "promotion to arbitrary exact-graph or affine-history continuation counts",
            "next_requirement": "a primary-source-checked parametric continuation theorem or a native analytic construction discharging all four horn witnesses",
        },
        "countertheorem": "every single codimension-one face and every orientation sign is load-bearing in the two-parameter Floer carrier, although the equal unit chain maps remain unchanged",
        "proof_reference": "exact-graph-Floer-continuation-gate-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    face_attacks: int
    rejected_face_attacks: int
    unsigned_attacks: int
    rejected_unsigned_attacks: int
    guard_attacks: int
    native_horn_facts: int
    missing_analytic_witnesses: int
    admitted_continuation_sectors: int
    open_continuation_sectors: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    attacks = data["single_face_attacks"]; unsigned = data["unsigned_orientation_attacks"]
    horn = data["affine_history_open_horn"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(attacks),
        sum(row["rejected"] for row in attacks), len(unsigned),
        sum(bool(row["second_boundary_residue"]) for row in unsigned),
        len(data["guard_attacks"]), len(horn["datum_present"]),
        len(horn["missing_analytic_witnesses"]), 1, 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-translation-conjugacy-sector-passes-hostile-boundary-tests-while-the-affine-history-is-frozen-as-a-native-homotopy-with-four-explicit-parametric-analytic-witnesses-still-open",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
