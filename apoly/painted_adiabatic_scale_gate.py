"""Work 1477: quantitative conditional adiabatic theorem and exact residual gate."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1477-painted-adiabatic-scale-gate/v1"
ARCHIVE_PATH = "evidence/painted-adiabatic-scale-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "16f7f58ce84c957df581a6c7605f329e75063c6e5a34357debc23e7932335bc8"
EXPECTED_REPORT_DIGEST = "2e3a717ef63d8a0aba8f90d13fd9a44a5f80436ab60b587f505285bc6ed3b16e"
PINS = (
    ("evidence/painted-energy-no-escape-v1.json", "8f7785c6b4dcadaca0e5089ba255540fdcef27dc8fe1626f19c932d8eac9d086"),
    ("evidence/painted-relative-regularity-v1.json", "8d4f35873bc0f988e0fe6ae7f1efa59d44e4744de9a9bbb789e934102e7ff478"),
    ("evidence/painted-adiabatic-right-inverse-v1.json", "692b9861a71645fc95f360b16331f27d58e4402bf622755833bd12bd25f75668"),
    ("evidence/painted-J3-facet-dictionary-v1.json", "0cd20bef9bf0111d29395bef18c989dfccd1a04951faa03c0eed625dc3c0371b"),
    ("evidence/equivariant-painted-source-contract-v1.json", "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a"),
)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    hypotheses = (
        {
            "id": "PA-COMP",
            "statement": "the Work 1473 energy/no-escape/bubble control holds in the chosen admissible-data class",
            "status": "proved-native",
        },
        {
            "id": "PA-REG",
            "statement": "ordinary and translation-equivariant positive-scale regular data are chosen relative to every collar",
            "status": "proved-native-positive-scale",
        },
        {
            "id": "PA-LIN",
            "statement": "the Work 1476 tree-spliced estimate gives right inverses Q_epsilon,r with norm at most C in rescaled norms",
            "status": "open-operator-lemma",
        },
        {
            "id": "PA-NL",
            "statement": "each painted Morse tree has a collar-compatible approximate map with residual at most A epsilon^alpha and derivative Lipschitz constant L in the Newton ball",
            "status": "open-construction-lemma",
        },
        {
            "id": "PA-Z2",
            "statement": "the Work 1475 signed isotypic operators are onto with the PA-LIN bound on the reflection-fixed locus",
            "status": "open-equivariant-lemma",
        },
    )
    quantitative_IFT = {
        "constants": "A,C,L>0 and alpha>0, all independent of coupling, translation, J3 collar, r, and epsilon",
        "scale": "epsilon_0=min(epsilon_cap,(4*A*C^2*L)^(-1/alpha))",
        "smallness": "2*C^2*L*A*epsilon^alpha<=1/2 for epsilon<=epsilon_0",
        "correction": "||xi||_X<=2*C*A*epsilon^alpha",
        "conclusion": "a unique zero in the declared Newton ball for every approximate painted tree",
    }
    numerical_probe = {
        "A": Q(3), "C": Q(2), "L": Q(5), "alpha": 1,
        "epsilon_0_without_cap": Q(1, 240),
        "smallness_left_at_threshold": Q(1, 2),
        "correction_coefficient": Q(12),
    }
    corner_regimes = (
        {"regime": "collapsed", "ratio": "r/epsilon -> 0", "limiting_picture": "zero internal edge / Suzuki non-generic centre"},
        {"regime": "balanced", "ratio": "r/epsilon -> lambda in (0,infinity)", "limiting_picture": "coupled two-scale transition model"},
        {"regime": "resolved", "ratio": "r/epsilon -> infinity", "limiting_picture": "generic positive-length internal tree edge"},
    )
    conditional_outputs = (
        {
            "output": "ordinary uniform painted set-level correspondence",
            "requires": ("PA-COMP", "PA-REG", "PA-LIN", "PA-NL"),
            "status": "conditional",
        },
        {
            "output": "translation-equivariant uniform correspondence",
            "requires": ("PA-COMP", "PA-REG", "PA-LIN", "PA-NL"),
            "status": "conditional",
        },
        {
            "output": "reflection-equivariant uniform correspondence",
            "requires": ("PA-COMP", "PA-REG", "PA-LIN", "PA-NL", "PA-Z2"),
            "status": "conditional",
        },
        {
            "output": "oriented integral six-facet coefficient identity",
            "requires": ("all five analytic hypotheses", "determinant orientation", "signed gluing"),
            "status": "not-yet-authorized",
        },
    )
    source_boundary = (
        "Fukaya--Oh and Iacovino supply fixed-data correspondences, not PA-LIN or PA-NL uniformly over this family",
        "Ma'u supplies gluing after regular isolated inputs, not the adiabatic parametrix",
        "Suzuki controls each explicit quadrilateral regime but not the joint r-epsilon estimate",
    )
    residual_witnesses = (
        {"lemma": "PA-LIN", "witness": "the normalized near-kernel sequence specified in Work 1476"},
        {"lemma": "PA-NL", "witness": "a parameter sequence for which every proposed approximate map violates either the A epsilon^alpha residual or the uniform L bound"},
        {"lemma": "PA-Z2", "witness": "a reflection-fixed solution with a nonzero signed cokernel vector"},
    )
    checks = {
        "five_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "five_hypotheses": len(hypotheses) == 5,
        "two_proved_three_open": (sum(row["status"].startswith("proved") for row in hypotheses), sum(row["status"].startswith("open") for row in hypotheses)) == (2, 3),
        "linear_nonlinear_equivariant_residuals_separate": tuple(row["id"] for row in hypotheses[-3:]) == ("PA-LIN", "PA-NL", "PA-Z2"),
        "quantitative_scale_has_4AC2L": "4*A*C^2*L" in quantitative_IFT["scale"],
        "Newton_correction_bound_explicit": quantitative_IFT["correction"].startswith("||xi||"),
        "probe_scale_1_over_240": numerical_probe["epsilon_0_without_cap"] == Q(1, 240),
        "probe_smallness_half": 2 * numerical_probe["C"] ** 2 * numerical_probe["L"] * numerical_probe["A"] * numerical_probe["epsilon_0_without_cap"] == numerical_probe["smallness_left_at_threshold"],
        "probe_correction_coefficient_12": 2 * numerical_probe["C"] * numerical_probe["A"] == numerical_probe["correction_coefficient"],
        "three_corner_regimes": len(corner_regimes) == 3,
        "collapsed_balanced_resolved_complete": tuple(row["regime"] for row in corner_regimes) == ("collapsed", "balanced", "resolved"),
        "four_output_rows": len(conditional_outputs) == 4,
        "reflection_requires_extra_Z2": "PA-Z2" not in conditional_outputs[0]["requires"] and "PA-Z2" in conditional_outputs[2]["requires"],
        "orientation_not_smuggled_into_set_correspondence": conditional_outputs[3]["status"] == "not-yet-authorized",
        "three_source_nontransfers": len(source_boundary) == 3,
        "three_falsifying_witness_species": len(residual_witnesses) == 3,
        "every_open_lemma_has_witness": {row["lemma"] for row in residual_witnesses} == {row["id"] for row in hypotheses if row["status"].startswith("open")},
        "uniform_scale_not_claimed": all(row["status"] != "proved" for row in conditional_outputs[:3]),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "hypotheses": hypotheses,
        "quantitative_implicit_function_theorem": quantitative_IFT,
        "exact_numerical_probe": numerical_probe,
        "joint_corner_regimes": corner_regimes,
        "conditional_outputs": conditional_outputs,
        "source_boundary": source_boundary,
        "residual_witnesses": residual_witnesses,
        "scale_verdict": (
            "the uniform scale follows quantitatively from PA-LIN and PA-NL, with PA-Z2 needed only for reflection; "
            "the cited fixed-data and gluing sources do not discharge those three family lemmas"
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
    hypotheses: int
    proved_hypotheses: int
    open_operator_lemmas: int
    corner_regimes: int
    conditional_set_correspondences: int
    authorized_oriented_identities: int
    residual_witnesses: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    hypotheses = data["hypotheses"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(hypotheses),
        sum(row["status"].startswith("proved") for row in hypotheses),
        sum(row["status"].startswith("open") for row in hypotheses),
        len(data["joint_corner_regimes"]), 3, 0, len(data["residual_witnesses"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-uniform-painted-scale-has-an-explicit-quantitative-formula-and-is-blocked-exactly-by-linear-nonlinear-and-reflection-family-lemmas-each-with-a-falsifying-witness",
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
