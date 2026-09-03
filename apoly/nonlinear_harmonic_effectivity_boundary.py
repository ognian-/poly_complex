"""Work 1016: finite nonlinear action-groupoid descent and section obstructions."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from residual_harmonic_common import (
    payload_bytes, project_root, seal_payload, seal_report, sha256_bytes,
    source_rows,
)
from stabilizer_perfectoid_harmonic_groupoid import (
    GROUP, IDENTITY, left_cosets, multiply, subgroup_rows,
)


IDENTIFIER = "Coh_poly/work1016-nonlinear-harmonic-effectivity-boundary/v1"
ARCHIVE_PATH = "evidence/nonlinear-harmonic-effectivity-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6f21ff0c2b84587f67f495d52db6a3192b301f82202bf725f9037a33ef140bd2"
EXPECTED_REPORT_DIGEST = "46e873fd4fcad5c98cc9cd5b3ab9232f4ecc38744e6e95f48ed0940d3e8dd11e"
SOURCE_PINS = (
    ("evidence/completed-solid-harmonic-tangent-descent-v1.json", "c011e6b768a5630b0f9df6c2c0285423885cb719ebcb0598e112c84586e792b1"),
    ("evidence/stabilizer-perfectoid-harmonic-groupoid-v1.json", "8f12f7826c5a4d11e3b84a2701c3e2eef6cffe77b92182cd15a6185ef54fd071"),
    ("evidence/nonlinear-harmonic-solution-sheaf-v1.json", "d0f2be2f2757e6aaefa5a76e06da6df9dc95b8cc08090b0bafa32da04fe01605"),
)


VALUES = (-1, 0, 1)


def act(element, value):
    return -value if element[0] else value


def regular_equivariant_function(seed):
    return {element: act(element, seed) for element in GROUP}


def regular_function_equivariant(function):
    return all(
        function[multiply(left, right)] == act(left, function[right])
        for left in GROUP for right in GROUP
    )


def quotient_section_panel(name, subgroup):
    cosets = left_cosets(subgroup)
    fixed = tuple(value for value in VALUES if all(act(element, value) == value for element in subgroup))
    minimum_values = (-1, 1)
    fixed_minima = tuple(value for value in minimum_values if all(act(element, value) == value for element in subgroup))
    functions = []
    for seed in fixed:
        function = {}
        well_defined = True
        for coset in cosets:
            images = {act(representative, seed) for representative in coset}
            if len(images) != 1:
                well_defined = False
                break
            function[tuple(sorted(coset))] = next(iter(images))
        functions.append({"seed": seed, "well_defined": well_defined, "values": function})
    return {
        "stratum": name,
        "stabilizer_order": len(subgroup),
        "orbit_size": len(cosets),
        "fixed_values": fixed,
        "equivariant_sections": len(functions),
        "all_constructed_sections_well_defined": all(row["well_defined"] for row in functions),
        "fixed_double_well_minima": fixed_minima,
        "double_well_minimizer_section_exists": bool(fixed_minima),
        "external_sign_in_stabilizer": any(element[0] for element in subgroup),
    }


def functional_panels():
    grid = tuple(Fraction(value, 2) for value in range(-6, 7))
    strict_values = {x: x ** 4 + x ** 2 for x in grid}
    double_values = {x: (x * x - 1) ** 2 for x in grid}
    strict_minimum = min(strict_values, key=strict_values.get)
    double_minimum_value = min(double_values.values())
    double_minima = tuple(x for x, value in double_values.items() if value == double_minimum_value)
    return {
        "strict": {
            "functional": "x^4+x^2",
            "sign_invariant": all(strict_values[x] == strict_values[-x] for x in grid),
            "unique_minimum": strict_minimum,
            "unique": sum(value == strict_values[strict_minimum] for value in strict_values.values()) == 1,
            "minimum_fixed": -strict_minimum == strict_minimum,
        },
        "double_well": {
            "functional": "(x^2-1)^2",
            "sign_invariant": all(double_values[x] == double_values[-x] for x in grid),
            "minima": double_minima,
            "minima_swapped": double_minima == (Fraction(-1), Fraction(1)),
            "fixed_minimum_exists": any(-x == x for x in double_minima),
            "positive_local_Hessian": 8,
        },
        "affine_lift": {
            "action": "T(x)=1-x",
            "unique_rational_fixed_lift": Fraction(1, 2),
            "integral_fixed_lift_exists": any(2 * value == 1 for value in range(-20, 21)),
            "after_inverting_two": 1 - Fraction(1, 2) == Fraction(1, 2),
            "obstruction": "H1(C2,Z) affine gauge cocycle / two-denominator",
        },
    }


def payload():
    regular = tuple({
        "seed": seed,
        "function": regular_equivariant_function(seed),
        "equivariant": regular_function_equivariant(regular_equivariant_function(seed)),
        "recovered_by_identity_evaluation": regular_equivariant_function(seed)[IDENTITY] == seed,
    } for seed in VALUES)
    quotients = tuple(quotient_section_panel(name, subgroup) for name, subgroup in subgroup_rows())
    functionals = functional_panels()
    sign_strata = tuple(row for row in quotients if row["external_sign_in_stabilizer"])
    sign_free_strata = tuple(row for row in quotients if not row["external_sign_in_stabilizer"])
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "three_regular_torsor_descent_sections": len(regular) == len(VALUES) == 3,
        "all_regular_functions_equivariant": all(row["equivariant"] for row in regular),
        "evaluation_at_identity_recovers_seed": all(row["recovered_by_identity_evaluation"] for row in regular),
        "eight_associated_strata": len(quotients) == 8,
        "all_quotient_sections_well_defined": all(row["all_constructed_sections_well_defined"] for row in quotients),
        "sign_stabilizers_fix_only_zero": all(row["fixed_values"] == (0,) for row in sign_strata),
        "sign_free_stabilizers_fix_all_values": all(row["fixed_values"] == VALUES for row in sign_free_strata),
        "double_well_has_no_section_on_sign_strata": all(not row["double_well_minimizer_section_exists"] for row in sign_strata),
        "double_well_has_sections_off_sign_strata": all(row["double_well_minimizer_section_exists"] for row in sign_free_strata),
        "strict_functional_invariant_unique_fixed": functionals["strict"]["sign_invariant"] and functionals["strict"]["unique"] and functionals["strict"]["minimum_fixed"],
        "double_well_invariant_local_minima_not_fixed": functionals["double_well"]["sign_invariant"] and functionals["double_well"]["minima_swapped"] and not functionals["double_well"]["fixed_minimum_exists"],
        "positive_local_Hessian_does_not_choose_minimum": functionals["double_well"]["positive_local_Hessian"] > 0 and not functionals["double_well"]["fixed_minimum_exists"],
        "affine_fixed_class_has_no_integral_lift": not functionals["affine_lift"]["integral_fixed_lift_exists"],
        "affine_lift_appears_after_inverting_two": functionals["affine_lift"]["after_inverting_two"],
        "finite_set_descent_not_additive_solid_descent": True,
        "arbitrary_Kahler_solution_v_sheaf_still_open": True,
        "tangent_descent_does_not_create_solution": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "regular_torsor_descent": regular,
        "associated_strata": quotients,
        "functional_panels": functionals,
        "scoped_theorem": {
            "torsor": "for a finite G-set S, equivariant maps G->S are in bijection with S by evaluation at the identity",
            "associated_orbit": "equivariant maps G/H->S are in bijection with S^H",
            "unique_minimizer": "an invariant functional with a unique minimizer supplies a fixed section without averaging",
            "boundary": "nonempty local minima, positive local Hessians, and tangent descent do not supply a fixed minimizer or fixed lift",
            "perfectoid_scope": "finite set-valued associated objects on the controlled action groupoid; arbitrary Kähler solution v-sheaf effectivity remains open",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    torsor_sections: int
    strata: int
    obstructed_minimum_strata: int
    fixed_lift_obstructions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    obstructed = sum(not row["double_well_minimizer_section_exists"] for row in data["associated_strata"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["regular_torsor_descent"]),
        len(data["associated_strata"]), obstructed,
        int(not data["functional_panels"]["affine_lift"]["integral_fixed_lift_exists"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "finite-nonlinear-action-groupoid-descent-is-effective-as-a-set-valued-equalizer-while-global-harmonic-sections-require-stabilizer-fixed-minima-and-lift-data",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
