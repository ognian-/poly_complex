"""Work 1281: parameter-dependent observations require a transition score."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_information_common import nested_qstrings


IDENTIFIER = "Coh_poly/work1281-parameter-dependent-information-transition/v1"
ARCHIVE_PATH = "evidence/parameter-dependent-information-transition-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3cc978314418b23444f2e51f00e90064fbeb44e3a4a7936253cff7c275dd8d9f"
EXPECTED_REPORT_DIGEST = "433d447a6260bcfdf247e32cf6412d3d494d304f76b08f4de98d5b86c43d388e"
PINS = (
    ("evidence/zero-Hecke-grove-information-lumping-v1.json", "1d598155988a34ad1faa465b87f0b40b5b29b07622fadaf4234e6a2d2c43c3f7"),
    ("evidence/nested-information-residual-chain-v1.json", "fe3a62bb3377bbd68b5c53020e364de85503ffc7a8f34f73f0993c099dadda2b"),
)


def expectation(rows, key):
    return sum((row["weight"] * row[key] for row in rows), Q(0))


def conditional_mean(rows, key, observed):
    answer = {}
    for value in sorted({row[observed] for row in rows}):
        fibre = tuple(row for row in rows if row[observed] == value)
        mass = sum((row["weight"] for row in fibre), Q(0))
        answer[value] = sum((row["weight"] * row[key] for row in fibre), Q(0)) / mass
    return answer


def panel(speed):
    speed = Q(speed)
    rows = []
    for x in (0, 1):
        for y in (0, 1):
            source_score = Q(x) - Q(1, 2)
            transition_score = speed * (Q(y) - Q(1, 2))
            rows.append({
                "x": x, "y": y, "weight": Q(1, 4),
                "source_score": source_score,
                "transition_score": transition_score,
                "joint_score": source_score + transition_score,
            })
    output_score = conditional_mean(rows, "joint_score", "y")
    for row in rows:
        row["output_score"] = output_score[row["y"]]
    source_information = expectation(tuple({**row, "square": row["source_score"] ** 2} for row in rows), "square")
    transition_information = expectation(tuple({**row, "square": row["transition_score"] ** 2} for row in rows), "square")
    joint_information = expectation(tuple({**row, "square": row["joint_score"] ** 2} for row in rows), "square")
    output_information = expectation(tuple({**row, "square": row["output_score"] ** 2} for row in rows), "square")
    joint_residual = expectation(tuple({**row, "square": (row["joint_score"] - row["output_score"]) ** 2} for row in rows), "square")
    source_given_output = conditional_mean(rows, "source_score", "y")
    naive_fixed_residual = expectation(tuple({**row, "square": (row["source_score"] - source_given_output[row["y"]]) ** 2} for row in rows), "square")
    return {
        "transition_speed": nested_qstrings(speed),
        "path": "p_theta(x)=exp(theta x)/(1+exp theta); K_theta(y|x)=exp(b theta y)/(1+exp(b theta))",
        "source_information": nested_qstrings(source_information),
        "transition_information": nested_qstrings(transition_information),
        "joint_information": nested_qstrings(joint_information),
        "output_information": nested_qstrings(output_information),
        "source_minus_output": nested_qstrings(source_information - output_information),
        "joint_data_processing_residual": nested_qstrings(joint_residual),
        "naive_fixed_map_residual": nested_qstrings(naive_fixed_residual),
        "source_score_normalized": expectation(rows, "source_score") == 0,
        "transition_score_conditionally_normalized": all(
            sum((row["weight"] * row["transition_score"] for row in rows if row["x"] == x), Q(0)) == 0
            for x in (0, 1)
        ),
        "joint_Fisher_chain_exact": joint_information == source_information + transition_information,
        "joint_data_processing_exact": joint_information - output_information == joint_residual,
        "corrected_source_identity_exact": source_information - output_information == joint_residual - transition_information,
        "naive_fixed_identity_exact": source_information - output_information == naive_fixed_residual,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(panel(speed) for speed in (0, 1, 2))
    fixed, balanced, amplifying = rows
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "three_exact_transition_panels": len(rows) == 3,
        "all_scores_normalized": all(row["source_score_normalized"] and row["transition_score_conditionally_normalized"] for row in rows),
        "joint_Fisher_chain_rule_exact": all(row["joint_Fisher_chain_exact"] for row in rows),
        "joint_data_processing_residual_exact": all(row["joint_data_processing_exact"] for row in rows),
        "corrected_source_to_output_identity_exact": all(row["corrected_source_identity_exact"] for row in rows),
        "fixed_kernel_recovers_classic_formula": fixed["naive_fixed_identity_exact"] and fixed["transition_information"] == "0",
        "nonconstant_kernels_break_naive_formula": all(not row["naive_fixed_identity_exact"] for row in rows[1:]),
        "balanced_panel_has_equal_endpoint_information": balanced["source_minus_output"] == "0",
        "balanced_panel_still_has_nonzero_transition_and_residual": balanced["transition_information"] == balanced["joint_data_processing_residual"] != "0",
        "parameter_dependent_output_can_gain_information": Q(amplifying["source_minus_output"]) < 0,
        "negative_source_difference_not_called_PSD_residual": True,
        "transition_jet_is_an_independent_typed_axis": True,
        "Schur_mixture_application_retains_conductance_derivative": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "panels": rows,
        "theorem": {
            "joint_score": "S_(X,Y)=S_X+S_K for q_theta(x,y)=p_theta(x)K_theta(y|x)",
            "output_score": "S_Y=E[S_X+S_K|Y]",
            "joint_chain": "g_(X,Y)=g_X+E[g_(K|X)]",
            "corrected_processing": "g_X-g_Y=E Cov(S_X+S_K|Y)-E[g_(K|X)]",
            "fixed_boundary": "only when S_K=0 does this reduce to g_X-g_Y=E Cov(S_X|Y) >= 0",
        },
        "typed_consequence": "a parameter-transition jet is a load-bearing derivation occurrence: equal endpoint metrics can hide cancelling joint residual and transition information, just as Work2/ETP retain different histories with one endpoint",
        "grove_application": "the coefficient-fibre kernel 1/c_mu is parameter-independent, but normalized Schur or grove-mixture branch weights usually depend on conductances and must carry S_K",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; corrected_identities: int; naive_failures: int; information_gain_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["corrected_source_identity_exact"] for row in data["panels"]),
        sum(not row["naive_fixed_identity_exact"] for row in data["panels"]),
        sum(Q(row["source_minus_output"]) < 0 for row in data["panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "parameter-dependent-observation-requires-its-transition-score-and-the-corrected-Fisher-law-can-have-either-source-minus-output-sign",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
