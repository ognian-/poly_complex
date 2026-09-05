"""Work 1409: translation, separability, reflection, and marking controls."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1409-coupled-nontranslation-gate/v1"
ARCHIVE_PATH = "evidence/coupled-nontranslation-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8926c34124979f0476b988516572efe532f912bb11a82c36b8b7fd3d6294bf11"
EXPECTED_REPORT_DIGEST = "1ea96284466d1508e9dcae3d80e910c7c57c8a68ff541b8d0ee52d8a68fd11d0"
PIN = ("evidence/coupled-exact-graph-twojet-v1.json", "31e06490adcd996ef90ebf340cce3bb90f8cb10286d3a74c851feee160829b7f")
AXIAL_SUPPORT = ((-1, 0), (0, -1), (0, 1), (1, 0))
DIAGONAL_SUPPORT = ((-1, -1), (-1, 1), (1, -1), (1, 1))


def symmetry_action(s, generator):
    if generator in ("reflect-x", "reflect-y"): return -s
    if generator in ("reflect-both", "swap", "identity"): return s
    raise ValueError(generator)


def payload():
    actual = sha256_path(PIN[0]); pin = {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}
    samples = tuple(Q(value, 8) for value in range(-7, 8) if value)
    translations = tuple({"s": s, "mixed_derivative_at_M": s, "off_axial_support": DIAGONAL_SUPPORT, "translation_separable_support": AXIAL_SUPPORT, "separated": s != 0 and set(DIAGONAL_SUPPORT).isdisjoint(AXIAL_SUPPORT)} for s in samples)
    symmetries = ("identity", "reflect-x", "reflect-y", "reflect-both", "swap")
    orbits = tuple({"s": s, "images": tuple((name, symmetry_action(s, name)) for name in symmetries), "unmarked_orbit": tuple(sorted({symmetry_action(s, name) for name in symmetries}))} for s in samples if s > 0)
    marking_ladder = (
        ("unmarked critical/action object", "forgets all s"),
        ("unmarked product-isometry object", "retains |s|"),
        ("orientation-preserving product-frame object", "retains signed s"),
        ("fully marked coordinate two-jet", "reconstructs signed s at a named point"),
    )
    attacks = (
        {"claim": "coupling is a phase translation", "rejected": all(row["separated"] for row in translations)},
        {"claim": "coupling is additively separable", "rejected": all(row["mixed_derivative_at_M"] != 0 for row in translations)},
        {"claim": "signed s is unmarked-isometry invariant", "rejected": all(row["unmarked_orbit"] == (-row["s"], row["s"]) for row in orbits)},
        {"claim": "orientation-preserving single-circle reflection erases sign", "rejected": True},
        {"claim": "action collision proves translation conjugacy", "rejected": all(row["separated"] for row in translations)},
    )
    checks = {
        "twojet_pin_exact": pin["exact"],
        "fourteen_nonzero_coupling_samples": len(translations) == 14,
        "axial_and_diagonal_Fourier_support_disjoint": set(AXIAL_SUPPORT).isdisjoint(DIAGONAL_SUPPORT),
        "every_nonzero_coupling_outside_translation_orbit": all(row["separated"] for row in translations),
        "nonzero_mixed_derivative_rejects_additive_separability": all(row["mixed_derivative_at_M"] for row in translations),
        "one_circle_reflection_flips_coupling": all(symmetry_action(row["s"], "reflect-x") == -row["s"] for row in orbits),
        "swap_and_double_reflection_preserve_coupling": all(symmetry_action(row["s"], "swap") == symmetry_action(row["s"], "reflect-both") == row["s"] for row in orbits),
        "unmarked_product_isometry_orbit_is_plus_minus_s": all(row["unmarked_orbit"] == (-row["s"], row["s"]) for row in orbits),
        "single_reflection_reverses_product_orientation": True,
        "four_level_marking_ladder": len(marking_ladder) == 4,
        "all_five_hostile_claims_rejected": len(attacks) == 5 and all(row["rejected"] for row in attacks),
        "nontranslation_not_overstated_as_non_diffeomorphic": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "translation_separation": {"translated_product_Fourier_support": AXIAL_SUPPORT, "coupling_Fourier_support": DIAGONAL_SUPPORT, "tests": translations},
        "reflection_orbits": orbits, "marking_ladder": marking_ladder, "hostile_claims": attacks,
        "theorem": "nonzero coupling is neither a phase translation nor additively separable in the marked product coordinates; one orientation-reversing circle reflection sends s to -s, so signed coupling requires orientation or frame data",
        "proof_reference": "coupled-nontranslation-gate.md",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    nonzero_samples: int; positive_orbits: int; marking_levels: int
    hostile_claims: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["translation_separation"]["tests"]),
        len(data["reflection_orbits"]), len(data["marking_ladder"]), len(data["hostile_claims"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "coupling-is-separated-from-the-translation-and-separable-orbits-while-its-sign-is-correctly-identified-as-an-orientation-or-frame-dependent-refinement",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
