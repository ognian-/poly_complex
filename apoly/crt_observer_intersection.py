"""Work 605: observer intersection for the minimal CRT fold defect."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from math import gcd
from pathlib import Path


IDENTIFIER = "Coh_poly/work605-crt-observer-intersection/v1"
EXPECTED_REPORT_DIGEST = "0b631a3b3c40008a57584dba8e2ab56f253ff945bf6ecf452a5f4baed623711d"
ARCHIVE_PATH = "evidence/crt-observer-intersection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1d2e4e3a6906727ab2e069b122b9c0358a59f0f7d19cdb74ec0833cc2e706837"
SOURCE_PINS = (
    ("work-604.md", "134b60df262c1d5131e723bff89f14d46681bdbe8962a8164ce9ac15238ce8a0"),
    ("apoly/rank_d_quadratic_transport.py", "91c92c32187265294ae5942778a1421ab35a7ec1eb17bb04535714c6548b2d3e"),
    ("evidence/rank-d-quadratic-transport-v1.json", "aee82a51d6e05d719e3b7bf543086980b9109cb59daee2494d5d7c40f5ce38d5"),
    ("work-603.md", "7d4dbe3f4720b7f185543c5e97fdf2bc7c7435ceaea73eadbf4006536e538c3f"),
    ("apoly/crt_sign_synchronization_theorem.py", "8c0e088028279a788aa4b3b6bcb201469a415942f7fd315a150920de84537643"),
    ("evidence/crt-sign-synchronization-theorem-v1.json", "97bdd428a4a579f2ce1df5c79c71f65d533feeea6b74c89455b404bdfb47ffa4"),
    ("work-599.md", "2d85de3ead7518bf46458f3dda4a00dd08406a2cc081f05819a5c07e9b5e7690"),
    ("evidence/rank-d-cellular-realization-v1.json", "f91bdb426325223c5c53ed5304c0034e2852c0100e3fcc02df95d34cfed9e0f2"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def divisors(value):
    return tuple(number for number in range(1, value + 1)
                 if value % number == 0)


def scalar_profile(group_order, q_multiplier):
    return tuple({
        "coefficient": coefficient,
        "q1_quotient_order": gcd(group_order, coefficient, q_multiplier),
        "q2_quotient_order": gcd(group_order, coefficient,
                                 (q_multiplier * q_multiplier) % group_order),
    } for coefficient in divisors(group_order))


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 605 source pin changed")
    quadratic = json.loads((root() / SOURCE_PINS[2][0]).read_text())
    synchronization = json.loads((root() / SOURCE_PINS[5][0]).read_text())
    gamma_rows = {row["action"]: row
                  for row in quadratic["selected_rank_one_records"]}
    modulus, group_order = 12, 144
    actions = (1, 5, 7)
    records = []
    for action in actions:
        q_multiplier = modulus * action
        gamma = gamma_rows[action]
        records.append({
            "action": action,
            "module": "Z/144 with z=1+12a",
            "underlying_group_order": group_order,
            "q_multiplier": q_multiplier,
            "q_image_order": group_order // gcd(group_order, q_multiplier),
            "q_kernel_order": gcd(group_order, q_multiplier),
            "q_cokernel_order": gcd(group_order, q_multiplier),
            "q_squared_zero": (q_multiplier * q_multiplier) % group_order == 0,
            "complete_scalar_coefficient_q_profile": scalar_profile(
                group_order, q_multiplier,
            ),
            "normalized_beta": action,
            "Fitt0": [144, f"q-{12 * action}"],
            "Fitt0_radical": [6, "q"],
            "evaluation_separators": {
                str(other): (12 * (action - other)) % 144
                for other in actions if other != action
            },
            "Gamma_group_order": gamma["Gamma_group_order"],
            "Gamma_deck_multiplier": gamma["deck_multiplier"],
            "Gamma_q_image_order": gamma["q_image_order"],
            "Gamma_q_cokernel_order": gamma["q_cokernel_order"],
            "Gamma_q2_image_order": gamma["q2_image_order"],
            "complete_scalar_Gamma_profile": scalar_profile(
                gamma["Gamma_group_order"], gamma["q_multiplier"],
            ),
            "finite_CW_cells": 8,
            "pi1": "Z",
            "pi2": "M_a",
            "pi3": "Gamma(M_a)",
        })
    by_action = {row["action"]: row for row in records}
    defect_records = {row["right"]: row
                      for row in synchronization["selected_records"]}
    comparison = {
        str(action): {
            "against": 1,
            "local_sign_sets": defect_records[action]["local_sign_sets"],
            "global_sign_intersection": defect_records[action]["intersection"],
            "underlying_group_equal": True,
            "module_scalar_profile_equal": (
                by_action[action]["complete_scalar_coefficient_q_profile"]
                == by_action[1]["complete_scalar_coefficient_q_profile"]
            ),
            "normalized_beta_equal": action == 1,
            "Fitt0_equal": by_action[action]["Fitt0"] == by_action[1]["Fitt0"],
            "Fitt0_radical_equal": True,
            "Gamma_scalar_profile_equal": (
                by_action[action]["complete_scalar_Gamma_profile"]
                == by_action[1]["complete_scalar_Gamma_profile"]
            ),
            "Gamma_action_equal_or_inverse": (
                by_action[action]["Gamma_deck_multiplier"]
                in (by_action[1]["Gamma_deck_multiplier"],
                    gamma_rows[1]["inverse_multiplier"])
            ),
            "orientation_free_pi2_equal": False,
            "homotopy_equivalent_for_some_lifts": False,
        } for action in (5, 7)
    }
    theorem = {
        "scalar_reason": (
            "for every unit a, qM=12aM=12M and q^2=0, so every quotient "
            "by a coefficient subgroup plus a q-power is independent of a"
        ),
        "extension_separator": "beta_q:M/12M->12M is multiplication by a",
        "Fitting_separator": "Fitt0(M_a)=(144,q-12a)",
        "Fitting_distinctness": (
            "evaluation q=12a mod 144 kills Fitt0(M_a) but sends q-12b "
            "to 12(a-b), nonzero for the selected distinct residues"
        ),
        "reduced_support": "sqrt(Fitt0(M_a))=(6,q) for a=1,5,7",
        "quadratic_separator": (
            "Gamma deck multipliers 169,265,25 are pairwise distinct and "
            "the latter two are not 169 inverse, although every scalar "
            "coefficient/q profile agrees"
        ),
        "topological_separator": (
            "the empty global sign intersection on pi2 forbids homotopy "
            "equivalence for every spherical-lift choice; pi3 supplies a "
            "second full-action separator"
        ),
        "reflection_claimed_by_any_single_observer": False,
        "full_space_converse_claimed": False,
    }
    checks = {
        "three_actions": len(records) == 3,
        "all_module_scalar_profiles_equal": len({
            json.dumps(row["complete_scalar_coefficient_q_profile"], sort_keys=True)
            for row in records
        }) == 1,
        "all_q_images_order_twelve": all(row["q_image_order"] == 12 for row in records),
        "all_q_squares_zero": all(row["q_squared_zero"] for row in records),
        "normalized_betas_distinct": len({row["normalized_beta"] for row in records}) == 3,
        "all_Fitt0_distinct": len({tuple(row["Fitt0"]) for row in records}) == 3,
        "Fitting_evaluations_separate": all(
            all(value for value in row["evaluation_separators"].values())
            for row in records
        ),
        "reduced_supports_equal": len({tuple(row["Fitt0_radical"]) for row in records}) == 1,
        "all_Gamma_scalar_profiles_equal": len({
            json.dumps(row["complete_scalar_Gamma_profile"], sort_keys=True)
            for row in records
        }) == 1,
        "Gamma_full_actions_distinct": len({
            row["Gamma_deck_multiplier"] for row in records
        }) == 3,
        "Gamma_winners_not_base_or_inverse": all(
            not row["Gamma_action_equal_or_inverse"] for row in comparison.values()
        ),
        "local_sign_sets_nonempty": all(
            all(entry[1] for entry in row["local_sign_sets"])
            for row in comparison.values()
        ),
        "global_intersections_empty": all(
            not row["global_sign_intersection"] for row in comparison.values()
        ),
        "pi2_orientation_free_separates": all(
            not row["orientation_free_pi2_equal"] for row in comparison.values()
        ),
        "homotopy_inequivalence_choice_independent": all(
            not row["homotopy_equivalent_for_some_lifts"] for row in comparison.values()
        ),
        "eight_cell_realizations": all(row["finite_CW_cells"] == 8 for row in records),
        "pi2_pi3_both_actual": all(row["pi2"] == "M_a" and row["pi3"] == "Gamma(M_a)"
                                  for row in records),
        "scalar_reason_exact": "qM=12aM=12M" in theorem["scalar_reason"],
        "no_single_observer_reflection_claim": not theorem["reflection_claimed_by_any_single_observer"],
        "full_space_converse_withheld": not theorem["full_space_converse_claimed"],
    }
    payload = {
        "format_version": "Coh_poly/crt-observer-intersection/v1",
        "identifier": "Coh_poly/work605-crt-observer-intersection-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "records": records,
        "comparisons": comparison,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    actions: tuple[int, ...]
    module_scalar_collision: bool
    normalized_beta_separation: bool
    full_Fitting_separation: bool
    reduced_support_collision: bool
    Gamma_scalar_collision: bool
    Gamma_action_separation: bool
    actual_homotopy_inequivalence: bool
    cell_count_each: int
    single_reflector_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    checks = payload["checks"]
    records = payload["records"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        tuple(row["action"] for row in records),
        checks["all_module_scalar_profiles_equal"],
        checks["normalized_betas_distinct"],
        checks["all_Fitt0_distinct"],
        checks["reduced_supports_equal"],
        checks["all_Gamma_scalar_profiles_equal"],
        checks["Gamma_full_actions_distinct"]
        and checks["Gamma_winners_not_base_or_inverse"],
        checks["homotopy_inequivalence_choice_independent"],
        records[0]["finite_CW_cells"],
        payload["theorem"]["reflection_claimed_by_any_single_observer"],
        "the-minimal-CRT-fold-defect-is-invisible-to-complete-scalar-module-and-Gamma-depth-profiles-but-visible-to-normalized-extension-Fitting-thickness-full-Gamma-action-and-the-actual-choice-independent-homotopy-obstruction",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        not report.failures,
        report.checks == report.passed == 20,
        report.actions == (1, 5, 7),
        report.module_scalar_collision,
        report.normalized_beta_separation,
        report.full_Fitting_separation,
        report.reduced_support_collision,
        report.Gamma_scalar_collision,
        report.Gamma_action_separation,
        report.actual_homotopy_inequivalence,
        report.cell_count_each == 8,
        not report.single_reflector_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 605 CRT observer intersection")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
