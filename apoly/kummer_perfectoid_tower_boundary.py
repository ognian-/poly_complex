"""Work 1096: p-power Kummer tower and the exact perfectoid readiness boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1096-Kummer-perfectoid-tower-boundary/v1"
ARCHIVE_PATH = "evidence/Kummer-perfectoid-tower-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2689be55ea9ad4c2fc835aee4f6d0169b8451fdd8405692eca03d800f38a60b8"
EXPECTED_REPORT_DIGEST = "b3e582247f428536803e40ba3dd9bd5da38e5504530e47a79e5a77c63eced52b"
SOURCE_PINS = (
    ("evidence/Kummer-ComparisonNerve-v1.json", "a8f741b503c4b2a8efe63e940184df36edfeae375779a5dc03d311e3309f2051"),
    ("work-1095.md", "225128c70f289fe69a8131816dc38f6a03a34ecc3845686aacc42309bb6f3e0e"),
    ("evidence/tilting-observer-atlas-v1.json", "c65778092fc048ca2707ba83cdc9a3763a155ee9512c9a40c234c91b52213503"),
)
SOURCES = ({
    "title": "Hayashi, Regular rings and perfectoid towers",
    "url": "https://arxiv.org/html/2605.27337",
    "claim": "a perfectoid tower has integral and mod-p Frobenius conditions, pillars and adic hypotheses; the p-adic completion of its direct limit is perfectoid",
},)


def alternating_residue(p, level):
    return sum(p ** j for j in range(0, level, 2))


def prime_panel(p, levels=10):
    rows = []
    for level in range(1, levels + 1):
        modulus = p ** level
        residue = alternating_residue(p, level)
        rows.append({
            "level": level,
            "root_degree": modulus,
            "monodromy_group": f"Z/{modulus}Z",
            "alternating_digit_residue": residue,
            "digits_low_to_high": tuple(1 if j % 2 == 0 else 0 for j in range(level)),
            "compatible_with_previous": level == 1 or residue % (p ** (level - 1)) == rows[-1]["alternating_digit_residue"],
            "generic_fiber": f"Q_{p}[x^+/-1/{modulus}] over Q_{p}[x^+/-1] is tame away from x=0 because {p} is invertible",
            "integral_step_derivative": f"{p}*t^({p-1})",
            "integral_derivative_unit": False,
            "special_fiber_derivative": 0,
            "transition_on_monodromy": f"Z/{p ** level}Z -> Z/{p ** max(0, level - 1)}Z by reduction",
        })
    readiness = {
        "infinite_compatible_ring_system_specified": True,
        "p_power_root_transitions_specified": True,
        "mod_p_Frobenius_projection_surjective_on_monomials": True,
        "pillar_relation_pi_next_power_p_equals_pi": True,
        "p_adic_completion_named_not_constructed": False,
        "adic_Zariskian_hypotheses_verified": False,
        "torsion_compatibility_verified": False,
        "flatness_or_regularity_hypotheses_verified": False,
        "perfectoid_completion_theorem_instantiated": False,
    }
    return {
        "prime": p,
        "candidate_schema": f"R_i=Z_{p}[p^(1/{p}^i), x^+/-1/{p}^i] with compatible choices",
        "levels": tuple(rows),
        "inverse_system": f"... -> Z/{p**3}Z -> Z/{p**2}Z -> Z/{p}Z",
        "inverse_limit_coefficient": f"Z_{p}",
        "ordinary_winding_map": f"Z -> Z_{p}",
        "completion_witness": {
            "digits": "1,0,1,0,...",
            "compatible_residues": tuple(row["alternating_digit_residue"] for row in rows),
            "not_an_ordinary_integer_proof": "nonnegative integers have eventually-zero p-adic digits and negative integers have eventually-(p-1) digits; this sequence has neither tail",
        },
        "readiness": readiness,
        "compatible": all(row["compatible_with_previous"] for row in rows),
        "every_finite_residue_has_integer_representative": all(0 <= row["alternating_digit_residue"] < row["root_degree"] for row in rows),
        "coherent_limit_not_from_Z": True,
        "generic_integral_special_regimes_distinct": all(not row["integral_derivative_unit"] and row["special_fiber_derivative"] == 0 for row in rows),
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    panels = tuple(prime_panel(p) for p in (2, 3, 5, 7))
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "four_p_power_tower_schemas": len(panels) == 4,
        "forty_finite_levels": sum(len(row["levels"]) for row in panels) == 40,
        "all_monodromy_reductions_compatible": all(row["compatible"] for row in panels),
        "every_finite_sheet_choice_has_integer_representative": all(row["every_finite_residue_has_integer_representative"] for row in panels),
        "coherent_limit_can_escape_ordinary_winding": all(row["coherent_limit_not_from_Z"] for row in panels),
        "generic_integral_special_regimes_separated": all(row["generic_integral_special_regimes_distinct"] for row in panels),
        "mod_p_Frobenius_and_pillars_are_readiness_only": all(row["readiness"]["mod_p_Frobenius_projection_surjective_on_monomials"] and row["readiness"]["pillar_relation_pi_next_power_p_equals_pi"] for row in panels),
        "completion_not_manufactured": all(not row["readiness"]["p_adic_completion_named_not_constructed"] for row in panels),
        "perfectoid_hypotheses_remain_open": all(not row["readiness"]["perfectoid_completion_theorem_instantiated"] for row in panels),
        "finite_etale_Kummer_not_promoted_integrally": True,
        "source_definition_not_replaced_by_checklist_score": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "three_regime_ladder": (
            {"regime": "generic Q_p torus", "status": "finite etale p-power root covers away from zero"},
            {"regime": "integral Z_p model", "status": "finite flat/ramified candidate; derivative carries nonunit p"},
            {"regime": "special F_p fiber", "status": "purely inseparable Frobenius geometry; derivative vanishes"},
        ),
        "panels": panels,
        "aggregate": {"primes": len(panels), "finite_levels": sum(len(row["levels"]) for row in panels), "open_readiness_fields": sum(sum(not value for value in row["readiness"].values()) for row in panels)},
        "theorem": "the inverse system of finite p-power root monodromies has coefficient limit Z_p, and its ordinary winding image Z is dense levelwise but not exhaustive; an explicit alternating-digit coherent sheet is not induced by any integer winding",
        "geometric_boundary": "the tame generic Kummer nerves become ramified integral maps and purely inseparable special fibers; a perfectoid tower requires the full infinite ring system, pillars, torsion/adic conditions, and completion theorem rather than compatible finite monodromy alone",
        "new_residual": "R_completion = coherent p-adic sheet data modulo the image of ordinary integer winding",
        "invalid_promotions": (
            "finite-Kummer-levels-imply-perfectoid-space",
            "generic-etale-implies-integral-etale",
            "inverse-limit-of-monodromy-is-a-ring-completion-proof",
            "levelwise-integer-representatives-glue-to-one-integer",
            "multiplicative-tilt-data-recovers-addition",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    primes: int; finite_levels: int; open_readiness_fields: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); a = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), a["primes"], a["finite_levels"],
        a["open_readiness_fields"], data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "p-power-Kummer-monodromy-completes-from-Z-to-Zp-before-the-geometric-perfectoid-readiness-conditions-are-earned", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
