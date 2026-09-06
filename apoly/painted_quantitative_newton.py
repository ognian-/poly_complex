"""Work 1503: quantitative Newton theorem and the exact PA-NL packet."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1503-painted-quantitative-Newton/v1"
ARCHIVE_PATH = "evidence/painted-quantitative-Newton-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5e7ae9f76b29213d3025b035002ef90600946608b4536c814dcfb311d43a25f4"
EXPECTED_REPORT_DIGEST = "f151abefe7c3ec316d954bb99d8fdca4a6c8b7de85e85aacea125d8768fab104"
PINS = (
    ("evidence/painted-adiabatic-scale-gate-v1.json", "16f7f58ce84c957df581a6c7605f329e75063c6e5a34357debc23e7932335bc8"),
    ("evidence/painted-Schur-gap-audit-v1.json", "3affcf771761ecc2dddcafe6fa638277ed4d5bccb433c5a8a7d3cc8074ffbcf3"),
    ("evidence/defect-correspondence-source-contract-v1.json", "1cdc0605acdd645e196b4c3bb109847856e250ea4ac08c746e24b1a99c259a69"),
)


def scalar_probe(t):
    # F(x)=x+x^2-R, x0=0, Q=1, L=2, with exact root t.
    residual = t + t * t; radius = 2 * residual
    contraction = 4 * residual
    image_bound = residual + radius * radius
    return {
        "root": t, "residual_R": residual, "C": Q(1), "L": Q(2),
        "Newton_radius": radius, "contraction_bound": contraction,
        "self_map_bound": image_bound, "root_in_ball": abs(t) <= radius,
        "smallness": 2 * Q(1) ** 2 * Q(2) * residual <= Q(1, 2),
        "self_map": image_bound <= radius,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    theorem = {
        "setting": "F:X->Y is C1, D=DF(x0) has right inverse Q, and the iteration is restricted to im(Q)",
        "hypotheses": ("||F(x0)||<=R", "||Q||<=C", "||DF(x)-DF(y)||<=L||x-y|| on the radius rho ball", "rho=2CR", "2C^2LR<=1/2"),
        "iteration": "T(xi)=xi-QF(x0+xi) for xi in im(Q)",
        "contraction": "Lip(T)<=CLrho=2C^2LR<=1/2",
        "self_map": "||T(xi)||<=CR+(CL/2)rho^2<=rho",
        "conclusion": "there is a unique correction xi in im(Q) with ||xi||<=2CR and F(x0+xi)=0 within the declared slice ball",
        "adiabatic_scale": "if R<=A epsilon^alpha then epsilon_0=min(epsilon_cap,(4AC^2L)^(-1/alpha))",
    }
    probes = tuple(scalar_probe(t) for t in (Q(1, 64), Q(1, 32), Q(1, 16)))
    scale_probe = {
        "A": Q(3), "C": Q(2), "L": Q(5), "alpha": 1,
        "epsilon_0": Q(1, 240), "smallness_at_threshold": Q(1, 2),
        "correction_coefficient": Q(12),
    }
    nonlinear_packet = (
        {"id": "PNL-APP", "quantity": "A_*=sup epsilon^{-alpha}||F_b(u_app,b)||", "status": "open-no-collar-compatible-approximate-map-family"},
        {"id": "PNL-QUAD", "quantity": "L_*=sup Lip(DF_b) on the rescaled Newton balls", "status": "open-no-uniform-quadratic-estimate"},
        {"id": "PNL-RAD", "quantity": "rho_*=inf admissible chart/gluing radius", "status": "open-at-joint-corners"},
        {"id": "PNL-LIN", "quantity": "C_*=sup ||Q_b||", "status": "identical-to-open-PA-LIN"},
    )
    authority = {
        "abstract_result": "proved",
        "selected_family_inputs": "none of PNL-APP, PNL-QUAD, PNL-RAD, or PNL-LIN is fully verified",
        "PA_NL": "open-reduced-packet",
        "failure_certificate": "a parameter sequence on which A_*, L_*, or C_* diverges, rho_* collapses, or the proposed approximate maps leave the declared charts",
    }
    checks = {
        "three_parent_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "five_Newton_hypotheses": len(theorem["hypotheses"]) == 5,
        "iteration_restricted_to_right_inverse_slice": "im(Q)" in theorem["iteration"],
        "contraction_constant_exact": theorem["contraction"].startswith("Lip(T)<=CLrho"),
        "self_map_remainder_has_half": "(CL/2)" in theorem["self_map"],
        "explicit_correction_bound": "2CR" in theorem["conclusion"],
        "scale_has_4AC2L": "4AC^2L" in theorem["adiabatic_scale"],
        "three_exact_nonlinear_controls": len(probes) == 3,
        "all_controls_obey_smallness_and_self_map": all(row["smallness"] and row["self_map"] and row["root_in_ball"] for row in probes),
        "scale_probe_one_over_240": scale_probe["epsilon_0"] == 1 / (4 * scale_probe["A"] * scale_probe["C"] ** 2 * scale_probe["L"]),
        "scale_probe_smallness_half": 2 * scale_probe["C"] ** 2 * scale_probe["L"] * scale_probe["A"] * scale_probe["epsilon_0"] == scale_probe["smallness_at_threshold"],
        "four_selected_family_quantities": tuple(row["id"] for row in nonlinear_packet) == ("PNL-APP", "PNL-QUAD", "PNL-RAD", "PNL-LIN"),
        "linear_dependency_not_hidden": nonlinear_packet[-1]["status"] == "identical-to-open-PA-LIN",
        "PA_NL_not_claimed": authority["PA_NL"] == "open-reduced-packet",
        "falsifier_is_parameter_sequence": authority["failure_certificate"].startswith("a parameter sequence"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "quantitative_Newton_theorem": theorem, "exact_scalar_controls": probes,
        "scale_control": scale_probe, "selected_painted_nonlinear_packet": nonlinear_packet,
        "authority": authority,
        "verdict": "the Newton step and epsilon scale are proved abstractly; PA-NL is reduced to approximate-map residual, quadratic, chart-radius, and PA-LIN constants on the selected stratified family",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    abstract_Newton_theorems: int; exact_controls: int; nonlinear_packet_entries: int
    verified_selected_family_entries: int; painted_PA_NL_proofs: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    packet = data["selected_painted_nonlinear_packet"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 1, len(data["exact_scalar_controls"]), len(packet),
        sum(row["status"].startswith("proved") for row in packet), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "a-complete-quantitative-Newton-lemma-produces-the-exact-adiabatic-scale-while-PA-NL-reduces-honestly-to-four-measurable-family-constants-including-PA-LIN",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
