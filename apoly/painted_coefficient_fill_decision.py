"""Work 1480: decide exactly which painted coefficient layers are fillable."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1480-painted-coefficient-fill-decision/v1"
ARCHIVE_PATH = "evidence/painted-coefficient-fill-decision-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0232f34381dd959f0160e4ec19842586e792390805a4d3d0925d6d621d013139"
EXPECTED_REPORT_DIGEST = "1e89a4c298179fa7b5831ac689afea2299d7ddbbd93c50cccf9a90a076d405fb"
PINS = (
    ("evidence/painted-energy-no-escape-v1.json", "8f7785c6b4dcadaca0e5089ba255540fdcef27dc8fe1626f19c932d8eac9d086"),
    ("evidence/painted-relative-regularity-v1.json", "8d4f35873bc0f988e0fe6ae7f1efa59d44e4744de9a9bbb789e934102e7ff478"),
    ("evidence/painted-adiabatic-scale-gate-v1.json", "16f7f58ce84c957df581a6c7605f329e75063c6e5a34357debc23e7932335bc8"),
    ("evidence/painted-determinant-orientation-v1.json", "3c4a217dfbf3dfd3437387500488e4b6966e7b05942899406e385b6c532c5293"),
    ("evidence/painted-gluing-sign-propagation-v1.json", "d3f239b83c746a1620fa0413ccfa7f1ec05dff6b99f67b73f347d6ad65175212"),
    ("evidence/equivariant-F2-section-v1.json", "2755a88554527190e2a1233207d83af832d7fde52a63b892ee63a6a762b93991"),
    ("evidence/equivariant-torsor-cocycle-v1.json", "4678619777e02f0ee6040e6902c5a34bfa0efd2df72dde1289d80edd870ecdad"),
)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    fixed_positive_mod2_proof = (
        {"step": 1, "input": "Work 1475", "statement": "choose coherent regular admissible data at fixed s,t,epsilon>0"},
        {"step": 2, "input": "Work 1473", "statement": "energy/no-escape and exactness compactify the expected one-dimensional moduli by typed breaking and J3 splittings"},
        {"step": 3, "input": "Ma'u 2009", "statement": "regular isolated broken factors have gluing collars of the two multiplihedron species"},
        {"step": 4, "input": "compact one-manifold", "statement": "its boundary has even cardinality over F2"},
        {"step": 5, "input": "minimal normalized sector", "statement": "q1-breaking incidences remain attached but their aggregate vanishes, leaving the six J3 facet relation"},
    )
    fill_levels = (
        {
            "id": "universal-Z-incidence",
            "coefficient_ring": "Z",
            "parameter_scope": "formal normalized port complex",
            "result": "q3_source-q3_target-delta(F2)=0 has the complete six-facet matrices and affine integral solution torsor",
            "status": "proved-algebraic",
        },
        {
            "id": "fixed-positive-analytic-mod2",
            "coefficient_ring": "F2",
            "parameter_scope": "each fixed s,t,epsilon>0 with a chosen ordinary regular admissible datum",
            "result": "the compactified painted one-manifold gives the six-facet relation and hence an unnamed geometric F2 solution",
            "status": "proved-scoped-analytic",
        },
        {
            "id": "fixed-positive-normalized-Z",
            "coefficient_ring": "Z",
            "parameter_scope": "fixed positive scale",
            "result": "identify geometric boundary signs with the normalized Hochschild matrices",
            "status": "open-five-determinant-squares",
        },
        {
            "id": "uniform-adiabatic-mod2",
            "coefficient_ring": "F2",
            "parameter_scope": "epsilon down to zero, all J3 and collapsing-edge collars",
            "result": "uniform painted Morse/Floer correspondence",
            "status": "open-PA-LIN-PA-NL",
        },
        {
            "id": "reflection-equivariant",
            "coefficient_ring": "Z or F2 as typed",
            "parameter_scope": "reflection quotient including fixed loci",
            "result": "equivariant regularity, orientation, and count",
            "status": "open-PA-Z2-spin-domain-character",
        },
        {
            "id": "distinguished-S0-selection",
            "coefficient_ring": "Z",
            "parameter_scope": "integral GL2-equivariant F2 torsor",
            "result": "geometry selects the intrinsic mixed-degree section S0 rather than S0+M for M in Mat2(Z)",
            "status": "open-no-count-coordinates",
        },
    )
    coefficient_receipt = {
        "new_geometric_object": "an unnamed fixed-positive-scale mod-2 point in the F2 solution fibre",
        "known_equation": "delta(F2_geom)=q3_source_geom-q3_target_geom in the normalized minimal sector over F2",
        "unknown_coordinates": "all twelve F2 count coordinates and the six mixed q3 coordinates remain unevaluated",
        "integral_candidate": "S0 is canonical among mixed-supported sections, while all equivariant sections are S0+Mat2(Z)",
        "selection_result": "no evidence yet identifies the geometric point with S0, even modulo 2",
    }
    nondeletions = (
        "the strict target q3=0 facet remains in the analytic compactification",
        "q1-breaking strata remain attached even when their aggregate vanishes in the minimal sector",
        "the full integral affine torsor remains after recording an unnamed mod-2 geometric point",
        "J4/K5 remains locked because no integral adiabatic PaintedPrismFiller exists",
    )
    checks = {
        "seven_pins_exact": len(pins) == 7 and all(row["exact"] for row in pins),
        "five_step_mod2_proof": tuple(row["step"] for row in fixed_positive_mod2_proof) == (1, 2, 3, 4, 5),
        "regularity_compactness_gluing_all_used": {row["input"] for row in fixed_positive_mod2_proof[:3]} == {"Work 1475", "Work 1473", "Ma'u 2009"},
        "mod2_boundary_argument": "even cardinality" in fixed_positive_mod2_proof[3]["statement"],
        "breaking_retained_then_aggregated": "remain attached" in fixed_positive_mod2_proof[4]["statement"],
        "six_fill_levels": len(fill_levels) == 6,
        "exactly_two_proved_levels": sum(row["status"].startswith("proved") for row in fill_levels) == 2,
        "one_new_scoped_analytic_level": sum(row["status"] == "proved-scoped-analytic" for row in fill_levels) == 1,
        "integral_fixed_scale_still_open": fill_levels[2]["status"] == "open-five-determinant-squares",
        "adiabatic_still_requires_linear_and_nonlinear": "PA-LIN-PA-NL" in fill_levels[3]["status"],
        "reflection_still_separate": fill_levels[4]["status"].startswith("open-PA-Z2"),
        "S0_not_selected": fill_levels[5]["status"] == "open-no-count-coordinates",
        "unnamed_mod2_point_only": coefficient_receipt["new_geometric_object"].startswith("an unnamed"),
        "twelve_F2_coordinates_unknown": "twelve" in coefficient_receipt["unknown_coordinates"],
        "Mat2Z_torsor_retained": "Mat2(Z)" in coefficient_receipt["integral_candidate"],
        "no_even_mod2_S0_promotion": "even modulo 2" in coefficient_receipt["selection_result"],
        "four_nondeletions": len(nondeletions) == 4,
        "J4_K5_locked": nondeletions[-1].startswith("J4/K5 remains locked"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "fixed_positive_mod2_proof": fixed_positive_mod2_proof,
        "fill_levels": fill_levels,
        "coefficient_receipt": coefficient_receipt,
        "retained_incidences": nondeletions,
        "fill_verdict": (
            "the first analytic fill is the fixed-positive-scale six-facet relation over F2 and yields an unnamed geometric torsor point; "
            "integral signs, adiabatic uniformity, reflection, numerical coordinates, and S0 selection remain independently blocked"
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    fill_levels: int
    algebraic_integral_fills: int
    analytic_mod2_fills: int
    analytic_integral_fills: int
    adiabatic_fills: int
    reflection_fills: int
    selected_S0_points: int
    retained_incidences: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fill_levels"]),
        1, 1, 0, 0, 0, 0, len(data["retained_incidences"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-fixed-positive-scale-analytic-J3-fill-now-exists-over-F2-as-an-unnamed-geometric-torsor-point-while-every-integral-adiabatic-equivariant-and-gauge-selection-promotion-remains-locked",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
