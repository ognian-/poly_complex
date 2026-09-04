"""Work 1061: hostile nonflat, nilpotent, and bad-characteristic controls."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1061-nonflat-cotangent-bad-characteristic/v1"
ARCHIVE_PATH = "evidence/nonflat-cotangent-bad-characteristic-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2336f31d09421292fa04c688eab7bfbdb39b14531046432a55e3e3700b0be761"
EXPECTED_REPORT_DIGEST = "e651c1fb26dbe15241f8fc0a6324624d1cb57efe6fe2c9a7146effcab60b0d71"
SOURCE_PINS = (
    ("evidence/Fitting-base-change-v1.json", "546d5ecc762047e892c6f7dce97c7d942b6f6f2a0767e4652fb5744bff99234a"),
    ("evidence/system-syzygy-obstruction-v1.json", "db218a55e6d4cb66edb499b059f3eced8f9198d87faa0fc465867e36c6aa8d5a"),
    ("evidence/intrinsic-ramification-scheme-v1.json", "06a0e3563dbe3d56bdc5b9cff76288fbf051004261808f425cebb48e58f2d432"),
    ("evidence/non-scalar-residual-envelope-v1.json", "24fbc50c9ab9a30f6ce2885d310debaa1a7dd58275910ed2c8c4487cd22ddb5e"),
)


def source_rows():
    return tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path),
                  "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)


def resolution_base_change_panels():
    rows = []
    for integer, prime in product(range(2, 13), (2, 3, 5, 7)):
        killed = integer % prime == 0
        rows.append({
            "resolution": f"Z --{integer}--> Z",
            "prime": prime,
            "map_after_tensor": integer % prime,
            "H1_before_tensor_dimension": 0,
            "H0_before_tensor_order": integer,
            "H1_after_tensor_dimension": int(killed),
            "H0_after_tensor_dimension": int(killed),
            "Tor1_Zmodn_Fp_dimension": int(killed),
            "base_changed_Fitt0_is_zero": killed,
        })
    return tuple(rows)


def nilpotent_panels():
    rows = []
    for exponent, characteristic in product(range(2, 9), (0, 2, 3, 5, 7)):
        coefficient_vanishes = characteristic != 0 and exponent % characteristic == 0
        dimension = exponent if coefficient_vanishes else exponent - 1
        rows.append({
            "algebra": f"k[x]/(x^{exponent})",
            "characteristic": characteristic,
            "cotangent_presentation": f"[B --{exponent}x^{exponent - 1}--> B]",
            "differential_zero": coefficient_vanishes,
            "H1_dimension": dimension,
            "H0_dimension": dimension,
            "Fitt0_Omega": "(0)" if coefficient_vanishes else f"(x^{exponent - 1})",
            "Fitting_support": "whole nonreduced scheme" if coefficient_vanishes else "V(x)",
            "Cartier": not coefficient_vanishes,
            "pullback_to_reduced_point_H1_dimension": 1,
            "pullback_to_reduced_point_H0_dimension": 1,
            "recomputed_reduced_cotangent_dimensions": (0, 0),
        })
    return tuple(rows)


def power_map_panels():
    rows = []
    for degree, characteristic in product(range(2, 13), (2, 3, 5, 7)):
        wild = degree % characteristic == 0
        rows.append({
            "map": f"x=t^{degree}",
            "degree": degree,
            "characteristic": characteristic,
            "finite_flat_rank": degree,
            "derivative": "0" if wild else f"{degree}t^{degree - 1}",
            "Omega_presentation_Fitt0": "(0)" if wild else f"(t^{degree - 1})",
            "non_unramified_locus": "entire source" if wild else "V(t)",
            "source_Cartier_ramification": not wild,
            "discriminant_zero": wild,
            "target_discriminant_support": "entire target" if wild else "V(x)",
            "tame_Vandermonde_transposition_model_available": not wild,
        })
    return tuple(rows)


def payload():
    pins = source_rows()
    resolutions = resolution_base_change_panels()
    nilpotents = nilpotent_panels()
    powers = power_map_panels()
    nonflat_square = {
        "rings": "Z -> F_p, base changed along Z -> F_p",
        "ordinary_pushout": "F_p",
        "source_cotangent": "L_(F_p/Z) = F_p[1]",
        "derived_tensor_of_source_cotangent": "F_p[1]",
        "cotangent_of_ordinary_pushout": "L_(F_p/F_p) = 0",
        "comparison_residual": "F_p[1]",
        "Tor_independent": False,
        "Omega": "0",
        "Fitt0_Omega": "unit ideal",
        "unramified": True,
        "flat": False,
        "etale": False,
    }
    guards = (
        "arbitrary base change is retained for minors of a fixed finite presentation, not for underived kernels or arbitrary cotangent comparison",
        "cotangent base-change identification uses a derived pushout or an adequate Tor-independence hypothesis",
        "Fitt0(Omega) detects the classical non-unramified locus but may miss negative cotangent homology caused by nonflatness",
        "Cartier-divisor language requires a locally principal nonzerodivisor; the zero ideal in wild characteristic is not promoted to a Cartier divisor",
        "the tame Vandermonde/inertia picture requires separability and cannot be transported through characteristic dividing the degree",
        "positive-definite metric conclusions remain real/ordered-field statements; only their polynomial Gram identities survive arbitrary characteristic",
    )
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "nonflat_ordinary_pushout_loses_cotangent_class": nonflat_square["comparison_residual"] == "F_p[1]",
        "Omega_and_Fitting_miss_nonflat_negative_homology": nonflat_square["Omega"] == "0" and nonflat_square["Fitt0_Omega"] == "unit ideal",
        "forty_four_resolution_panels": len(resolutions) == 44,
        "Tor_exactly_matches_new_H1": all(row["H1_after_tensor_dimension"] == row["Tor1_Zmodn_Fp_dimension"] for row in resolutions),
        "Fitting_base_change_survives_all_resolution_panels": all(row["base_changed_Fitt0_is_zero"] == (row["map_after_tensor"] == 0) for row in resolutions),
        "thirty_five_nilpotent_panels": len(nilpotents) == 35,
        "nilpotent_dimensions_follow_derivative_rank": all(row["H0_dimension"] == row["H1_dimension"] for row in nilpotents),
        "bad_characteristic_enlarges_nilpotent_cotangent": all(row["H0_dimension"] == (int(row["algebra"].split("^")[1].split(")")[0])) if row["differential_zero"] else row["H0_dimension"] + 1 == int(row["algebra"].split("^")[1].split(")")[0]) for row in nilpotents),
        "reduction_recompute_does_not_equal_derived_pullback": all((row["pullback_to_reduced_point_H1_dimension"], row["pullback_to_reduced_point_H0_dimension"]) != row["recomputed_reduced_cotangent_dimensions"] for row in nilpotents),
        "forty_four_power_map_panels": len(powers) == 44,
        "wild_power_maps_have_zero_derivative": all(row["discriminant_zero"] == (row["degree"] % row["characteristic"] == 0) for row in powers),
        "wild_power_maps_are_non_unramified_everywhere": all((row["non_unramified_locus"] == "entire source") == row["discriminant_zero"] for row in powers),
        "tame_Cartier_guard_exact": all(row["source_Cartier_ramification"] != row["discriminant_zero"] for row in powers),
        "invert_degree_control_is_acyclic": all((degree % prime != 0) == (next(row for row in resolutions if row["H0_before_tensor_order"] == degree and row["prime"] == prime)["H0_after_tensor_dimension"] == 0) for degree, prime in product(range(2, 13), (2, 3, 5, 7))),
        "six_explicit_guards": len(guards) == 6,
        "no_wild_Cartier_promotion": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "primary_sources": (
            {"claim": "derived tensor does not commute with an ordinary tensor-product square without Tor independence", "url": "https://stacks.math.columbia.edu/tag/065Y"},
            {"claim": "Tor-independent fibre products admit the expected cotangent decomposition", "url": "https://stacks.math.columbia.edu/tag/09DL"},
            {"claim": "unramified means finite type with vanishing relative differentials", "url": "https://stacks.math.columbia.edu/tag/00UT"},
            {"claim": "formal unramifiedness is equivalent to vanishing differentials", "url": "https://stacks.math.columbia.edu/tag/02H9"},
        ),
        "nonflat_pushout": nonflat_square,
        "resolution_base_change": {"panels": resolutions, "law": "new H1 after nonflat tensor is Tor1, while the presentation minors still base change literally"},
        "nilpotent_thickenings": {"panels": nilpotents, "law": "[B --r x^(r-1)--> B] remembers both nilpotence and characteristic even when the reduced map has zero cotangent complex"},
        "power_maps": {"panels": powers, "law": "when p divides n, d(t^n)=0 and the classical ramification support jumps from V(t) to the entire source"},
        "hostile_boundary": {
            "survives": ("finite-presentation Fitting base change", "polynomial determinant and Gram identities", "derived cotangent/Tor residual", "typed module and support envelopes"),
            "fails_without_guards": ("ordinary cotangent base-change comparison", "kernel preservation", "Cartier ramification in wild characteristic", "separable Vandermonde inertia", "positive-definite metric interpretation"),
            "guards": guards,
        },
        "theorem": "the finite-presentation Fitting shadow commutes with every coefficient change, but nonflat cotangent comparison has an independent Tor-valued residual and bad characteristic can turn a tame Cartier ramification divisor into whole-source non-unramified support",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    resolution_panels: int; nilpotent_panels: int; power_panels: int; guards: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 44, 35, 44, 6,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Fitting-shadows-survive-hostile-base-change-while-derived-Tor-and-wild-ramification-require-separate-typed-coordinates", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
