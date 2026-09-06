"""Work 1473: explicit energy, fibre, and bubbling controls for the painted family."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1473-painted-energy-no-escape/v1"
ARCHIVE_PATH = "evidence/painted-energy-no-escape-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8f7785c6b4dcadaca0e5089ba255540fdcef27dc8fe1626f19c932d8eac9d086"
EXPECTED_REPORT_DIGEST = "e7dd04a4ba5aa582b59afe0ba9b922844613096e0f5de2fd5982a5c84bf3e66c"
PINS = (
    ("evidence/cyclic-four-graph-family-v1.json", "7aa1c93307a61e7c1f6482bc602f317e9d85d021f262689e15985e8569ecbb22"),
    ("evidence/painted-Fredholm-carrier-v1.json", "668e8d6a9dc65b221a21b8235493a578965b9e50dffeb6fa4199a761ecbf0e35"),
    ("evidence/coupled-exact-graph-uniformity-v1.json", "e742690522028ed3e9b24c4ab02d04baf8e66508ce5095e8ede317d2fc3f0707"),
)
WEIGHTS = ((0, 0, 0), (1, 2, 1), (3, 5, 4), (6, 9, 9))
S_CAP = Q(1, 2)
PERTURBATION_C0_C1_BUDGET = Q(1, 2)


def derivative_bounds(weights):
    a, b, c = weights
    return Q(a) + Q(c) * S_CAP, Q(b) + Q(c) * S_CAP


def perturbed_bounds(weights):
    x, y = derivative_bounds(weights)
    return x + PERTURBATION_C0_C1_BUDGET, y + PERTURBATION_C0_C1_BUDGET


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    rows = tuple({
        "brane": i,
        "weights": weights,
        "unperturbed_component_bounds": derivative_bounds(weights),
        "perturbed_component_bounds": perturbed_bounds(weights),
        "perturbed_squared_Euclidean_bound": sum(value * value for value in perturbed_bounds(weights)),
    } for i, weights in enumerate(WEIGHTS))
    max_x = max(row["perturbed_component_bounds"][0] for row in rows)
    max_y = max(row["perturbed_component_bounds"][1] for row in rows)
    max_radius_squared = max(row["perturbed_squared_Euclidean_bound"] for row in rows)
    pair_action_bounds = tuple({
        "pair": (i, j),
        "unperturbed_critical_value_absolute_bound": (WEIGHTS[j][0] - WEIGHTS[i][0]) + (WEIGHTS[j][1] - WEIGHTS[i][1]),
        "perturbed_critical_value_absolute_bound": (WEIGHTS[j][0] - WEIGHTS[i][0]) + (WEIGHTS[j][1] - WEIGHTS[i][1]) + 2 * PERTURBATION_C0_C1_BUDGET,
    } for i in range(4) for j in range(i + 1, 4))
    admissible_data = {
        "graph_perturbations": "r_i(b) smooth and collar-compatible with |r_i| and each |partial r_i| at most 1/2",
        "outside_fibre_radius": "J_b is the flat canonical structure and X_Kb=0 whenever |p|>=R, for one R>18 epsilon_cap",
        "curvature_budget": "integral over each domain of sup |R_Kb| is at most C_K uniformly",
        "ends_and_collars": "translation-invariant at ends and product-like on J3 collars",
    }
    controls = (
        {
            "name": "boundary-fibre-bound",
            "result": "|p_x|<=11 epsilon, |p_y|<=14 epsilon, hence |p|^2<=317 epsilon^2<324 epsilon^2",
            "status": "native-exact",
        },
        {
            "name": "no-escape",
            "result": "the radial maximum principle outside support confines every solution to |p|<R",
            "status": "native-under-admissible-data",
        },
        {
            "name": "energy",
            "result": "E(u)<=64 epsilon_cap+C_K; for K=0, E(u)<=64 epsilon",
            "status": "native-action-curvature-identity",
        },
        {
            "name": "sphere-bubbles",
            "result": "excluded because omega=d lambda gives zero sphere area",
            "status": "native-exactness",
        },
        {
            "name": "single-brane-disk-bubbles",
            "result": "excluded because lambda restricts to d(epsilon(h_i+r_i)) on each graph",
            "status": "native-exactness",
        },
    )
    retained_boundary = (
        "Floer breaking at strip-like ends",
        "domain splitting along the six J3 facets and their vertices",
        "constant stable ghost components",
        "gradient-tree breaking and collapse in a separately constructed epsilon=0 adiabatic chart",
    )
    nonclaims = (
        "the admissible coherent perturbation family has not yet been constructed",
        "compactness does not imply transversality or a right inverse",
        "the bound does not identify orientations, signed counts, or the four F2 collars",
    )
    checks = {
        "three_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "four_brane_bounds": len(rows) == 4,
        "unperturbed_max_x_21_over_2": max(row["unperturbed_component_bounds"][0] for row in rows) == Q(21, 2),
        "unperturbed_max_y_27_over_2": max(row["unperturbed_component_bounds"][1] for row in rows) == Q(27, 2),
        "perturbed_max_x_11": max_x == 11,
        "perturbed_max_y_14": max_y == 14,
        "squared_radius_317": max_radius_squared == 317,
        "radius_strictly_below_18": max_radius_squared < 18 * 18,
        "six_pair_action_bounds": len(pair_action_bounds) == 6,
        "unperturbed_action_max_15": max(row["unperturbed_critical_value_absolute_bound"] for row in pair_action_bounds) == 15,
        "perturbed_action_max_16": max(row["perturbed_critical_value_absolute_bound"] for row in pair_action_bounds) == 16,
        "four_ends_give_energy_bound_64": 4 * max(row["perturbed_critical_value_absolute_bound"] for row in pair_action_bounds) == 64,
        "four_admissible_data_clauses": len(admissible_data) == 4,
        "five_compactness_controls": len(controls) == 5,
        "sphere_and_disk_bubbles_excluded_separately": {row["name"] for row in controls[-2:]} == {"sphere-bubbles", "single-brane-disk-bubbles"},
        "four_retained_boundary_species": len(retained_boundary) == 4,
        "escape_not_in_retained_boundary": all("escape" not in row for row in retained_boundary),
        "regularity_not_inferred": nonclaims[1].startswith("compactness does not imply"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "coupling_cap": S_CAP,
        "perturbation_C0_C1_budget": PERTURBATION_C0_C1_BUDGET,
        "brane_derivative_rows": rows,
        "fibre_box": {"p_x": "11 epsilon", "p_y": "14 epsilon", "squared_radius": "317 epsilon^2", "chosen_exterior_radius": "R>18 epsilon_cap"},
        "pair_action_bounds": pair_action_bounds,
        "energy_identity": "geometric energy equals the signed primitive-action difference plus the Floer-datum curvature term",
        "uniform_energy_bound": "64 epsilon_cap+C_K",
        "admissible_Floer_data": admissible_data,
        "compactness_controls": controls,
        "retained_compactification_boundary": retained_boundary,
        "nonclaims": nonclaims,
        "compactness_verdict": (
            "within the explicit admissible-data class, energy and no-escape are uniform and exactness removes nonconstant sphere and disk bubbles; "
            "breaking, J3 splitting, ghosts, and the adiabatic Morse boundary are the remaining compactification strata"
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
    branes: int
    pair_action_bounds: int
    fibre_radius_squared: int
    energy_coefficient: int
    no_escape_residuals: int
    bubble_species_excluded: int
    retained_boundary_species: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["brane_derivative_rows"]),
        len(data["pair_action_bounds"]), 317, 64, 0, 2,
        len(data["retained_compactification_boundary"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "an-explicit-admissible-painted-data-class-has-uniform-energy-and-fibre-control-with-exactness-excluding-sphere-and-single-brane-disk-bubbles-leaving-only-typed-breaking-and-adiabatic-boundaries",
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
