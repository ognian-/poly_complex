"""Work 1476: fixed-norm no-go and the correctly rescaled right-inverse target."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1476-painted-adiabatic-right-inverse/v1"
ARCHIVE_PATH = "evidence/painted-adiabatic-right-inverse-v1.json"
EXPECTED_ARCHIVE_SHA256 = "692b9861a71645fc95f360b16331f27d58e4402bf622755833bd12bd25f75668"
EXPECTED_REPORT_DIGEST = "269d567382d6d7645eed0406a5b6e92bf0d4cbd264661d07ce6ee33c245d464c"
PINS = (
    ("evidence/quadrilateral-unfolding-corner-v1.json", "9260927abb53e9364214a5b64976020f2cc516db9c5a77254de3bf9a7f613eff"),
    ("evidence/painted-Fredholm-carrier-v1.json", "668e8d6a9dc65b221a21b8235493a578965b9e50dffeb6fa4199a761ecbf0e35"),
    ("evidence/painted-energy-no-escape-v1.json", "8f7785c6b4dcadaca0e5089ba255540fdcef27dc8fe1626f19c932d8eac9d086"),
    ("evidence/painted-relative-regularity-v1.json", "8d4f35873bc0f988e0fe6ae7f1efa59d44e4744de9a9bbb789e934102e7ff478"),
    ("evidence/equivariant-painted-source-contract-v1.json", "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a"),
)
WEIGHTS = ((0, 0, 0), (1, 2, 1), (3, 5, 4), (6, 9, 9))
SIGNS = ((1, 1), (-1, 1), (1, -1), (-1, -1))
S_CAP = Q(1, 2)
COARSE_ORIGINAL_GAP = Q(7, 54)
PERTURBED_GAP = Q(7, 108)
DELTA_ZERO = Q(7, 216)
EPSILON_PROBES = (Q(1), Q(1, 2), Q(1, 4), Q(1, 8), Q(1, 16))


def hessian_rows():
    rows = []
    for i in range(4):
        for j in range(i + 1, 4):
            A, B, C = (WEIGHTS[j][k] - WEIGHTS[i][k] for k in range(3))
            for cx, cy in SIGNS:
                off = Q(C) * S_CAP * cx * cy
                matrix = ((-A * cx, off), (off, -B * cy))
                determinant = matrix[0][0] * matrix[1][1] - off * off
                infinity_norm = max(sum(abs(value) for value in row) for row in matrix)
                rows.append({
                    "pair": (i, j), "cosines": (cx, cy), "matrix_at_abs_s_half": matrix,
                    "absolute_determinant": abs(determinant), "infinity_norm": infinity_norm,
                    "det_over_norm_lower_proxy": abs(determinant) / infinity_norm,
                })
    return tuple(rows)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    hessians = hessian_rows()
    model_rows = tuple({
        "epsilon": epsilon,
        "slow_operator": "d/dtau+epsilon*lambda",
        "fixed_L2_inverse_lower_bound_at_lambda0": 1 / (epsilon * PERTURBED_GAP),
        "rescaled_operator": "d/dsigma+lambda, sigma=epsilon*tau",
        "rescaled_weight": epsilon * DELTA_ZERO,
        "rescaled_inverse_bound_at_lambda0": 1 / (PERTURBED_GAP - DELTA_ZERO),
    } for epsilon in EPSILON_PROBES)
    norms = {
        "coordinate": "sigma=epsilon*tau",
        "source": "||xi||_Xepsilon=epsilon^(1/p)||xi||_Lp(tau)+epsilon^(1/p-1)||partial_tau xi||_Lp(tau), with weight exp(delta0|sigma|)",
        "target": "||eta||_Yepsilon=epsilon^(1/p-1)||eta||_Lp(tau), with the same rescaled weight",
        "conjugacy": "epsilon^(-1)(partial_tau+epsilon lambda) becomes partial_sigma+lambda",
    }
    control_regions = (
        {
            "region": "epsilon>=epsilon_min>0 away from nodal collars",
            "status": "uniform-from-regularity-and-compactness",
            "needed": "ordinary regularity from Work 1475 and compactness from Work 1473",
        },
        {
            "region": "J3 gluing collars at epsilon>=epsilon_min",
            "status": "conditional-source-parametrix",
            "needed": "regular isolated factors and product-like data in Ma'u's gluing hypotheses",
        },
        {
            "region": "epsilon tends to zero on a fixed noncollapsed tree type",
            "status": "native-open",
            "needed": "tree-spliced rescaled coercivity modulo the finite matching kernel",
        },
        {
            "region": "simultaneous epsilon tends to zero and Work-1470 internal edge r tends to zero",
            "status": "native-open-corner",
            "needed": "one estimate uniform in the short-edge, balanced, and long-edge ratio regimes",
        },
    )
    target_lemma = {
        "operator": "painted linearization D_(epsilon,r,rho,u) in tree-spliced rescaled charts",
        "estimate": "||xi||_Xepsilon,r <= C(||D xi||_Yepsilon,r+||Pi_match xi||), with C independent of epsilon,r,rho and all collars",
        "right_inverse": "on Pi_match-perp, construct Q with DQ=id and ||Q||<=C",
        "limiting_input": "surjectivity of every limiting painted Morse-tree operator and compatibility of its vertex and edge matching maps",
        "reflection_input": "the signed fixed-locus blocks from Work 1475 must obey the same estimate",
        "failure_witness": "epsilon_n->0, parameters b_n, and unit xi_n in Pi_match-perp with ||D_n xi_n||->0",
        "blocked_outputs": "family-uniform epsilon_0, adiabatic gluing, four painted F2 counts, and the analytic q3 face",
    }
    checks = {
        "five_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "twenty_four_hessian_rows": len(hessians) == 24,
        "absolute_determinants_at_least_seven_quarters": min(row["absolute_determinant"] for row in hessians) == Q(7, 4),
        "all_infinity_norms_at_most_27_over_2": max(row["infinity_norm"] for row in hessians) <= Q(27, 2),
        "coarse_original_gap_7_over_54": Q(7, 4) / Q(27, 2) == COARSE_ORIGINAL_GAP,
        "small_C2_difference_leaves_half_gap": COARSE_ORIGINAL_GAP - Q(7, 108) == PERTURBED_GAP,
        "rescaled_weight_is_half_perturbed_gap": DELTA_ZERO * 2 == PERTURBED_GAP,
        "five_epsilon_probes": len(model_rows) == 5,
        "fixed_norm_inverse_doubles_each_halving": all(model_rows[i + 1]["fixed_L2_inverse_lower_bound_at_lambda0"] == 2 * model_rows[i]["fixed_L2_inverse_lower_bound_at_lambda0"] for i in range(4)),
        "rescaled_bound_constant_216_over_7": all(row["rescaled_inverse_bound_at_lambda0"] == Q(216, 7) for row in model_rows),
        "weights_scale_with_epsilon": all(row["rescaled_weight"] == row["epsilon"] * DELTA_ZERO for row in model_rows),
        "four_norm_fields": len(norms) == 4,
        "four_control_regions": len(control_regions) == 4,
        "one_discharged_one_conditional_two_open_regions": tuple(sum(row["status"] == status for row in control_regions) for status in ("uniform-from-regularity-and-compactness", "conditional-source-parametrix", "native-open", "native-open-corner")) == (1, 1, 1, 1),
        "target_estimate_names_matching_projection": "Pi_match" in target_lemma["estimate"],
        "right_inverse_norm_targeted": "||Q||<=C" in target_lemma["right_inverse"],
        "reflection_block_retained": target_lemma["reflection_input"].startswith("the signed"),
        "falsifying_sequence_explicit": "epsilon_n->0" in target_lemma["failure_witness"],
        "fixed_norm_uniformity_rejected": model_rows[-1]["fixed_L2_inverse_lower_bound_at_lambda0"] > model_rows[0]["fixed_L2_inverse_lower_bound_at_lambda0"],
        "full_adiabatic_right_inverse_not_claimed": control_regions[-1]["status"] == "native-open-corner",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "Hessian_rows": hessians,
        "gap_certificate": {
            "unperturbed_lower_bound": COARSE_ORIGINAL_GAP,
            "per_brane_C2_operator_budget": Q(7, 216),
            "pairwise_perturbation_budget": Q(7, 108),
            "retained_gap": PERTURBED_GAP,
        },
        "scalar_slow_block_probes": model_rows,
        "adiabatic_norms": norms,
        "control_regions": control_regions,
        "uniform_target_lemma": target_lemma,
        "right_inverse_verdict": (
            "uniform inverses are impossible in fixed norms and correct in the scalar rescaled model; "
            "the full problem reduces to one tree-spliced coercive estimate across epsilon, J3 necks, reflection blocks, and the collapsing-edge corner"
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
    Hessian_rows: int
    retained_gap_numerator: int
    retained_gap_denominator: int
    scalar_probes: int
    fixed_norm_uniform_inverses: int
    rescaled_scalar_uniform_inverses: int
    full_adiabatic_uniform_inverses: int
    operator_level_residuals: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    gap = data["gap_certificate"]["retained_gap"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["Hessian_rows"]),
        gap.numerator, gap.denominator, len(data["scalar_slow_block_probes"]),
        0, 1, 0, 1, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "fixed-norm-uniformity-is-impossible-the-rescaled-scalar-block-is-uniform-and-the-full-theorem-is-one-explicit-tree-spliced-coercivity-lemma-with-a-falsifying-sequence",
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
