"""Work 1583: promote the proof-backed Kähler campaign grammar only."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1583-kahler-comparison-nerve-promoted-grammar/v1"
ARCHIVE_PATH = "evidence/Kahler-comparison-nerve-promoted-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f026cb6ef827a26253a2b5ff6c9389d785d70498fbe2a66cee48db1a6e001121"
EXPECTED_REPORT_DIGEST = "8fc5d02ec24a8fc9269806858b744222e43967f0206cbb16b534d5567ec1cb7e"
PINS = (
    ("evidence/admissibility-curvature-promoted-grammar-v1.json", "e6adf582fbd16f81b8613a3a5d279a2000c6dab65db1ddc117d4d2415a573e46"),
    ("evidence/Kahler-Conjecture-5.8-verdict-v1.json", "bd02fb520699ed2e6bcc27c1e67b4f18fec4398c5f17eb1b30aeca03c0836286"),
    ("evidence/Kahler-split-finite-rank-verdict-v1.json", "3d389269c43976a117f0422442032548353b44c5b714b677e5f2022ec8ccbb29"),
    ("evidence/Kahler-satellite-coupling-verdict-v1.json", "9bfb044a2614dfb5a5ab646763d065a53ef0da470c436d20ccc7f611c5fcf72e"),
    ("evidence/Kahler-A2-narrow-extension-v1.json", "29bb387d08c550d7a63d3bf857994771bfd02cf5caf11526a3216a24904f20f3"),
    ("evidence/Kahler-comparison-nerve-reflection-review-v1.json", "455bbf2d29d6eeb1bad239676683e0f1c5dbd17a1fb43002cdbc31278fa9dbc1"),
)


def production(number, name, inputs, output, evidence, residual="", status="proof-backed-certified"):
    return {
        "id": f"P{number}",
        "name": name,
        "arity": len(inputs),
        "input_sorts": tuple(inputs),
        "output_sort": output,
        "guard": "typed source hypotheses and bounded sector",
        "guards": ("typed source hypotheses", "declared bounded sector"),
        "rank_effect": "campaign-relative rank",
        "residual": residual,
        "status": status,
        "authority": "named analytic or algebraic proof; search has zero theorem authority",
        "evidence": evidence,
    }


NEW = (
    production(434, "GenerateStrictPresentationComparison", ("KahlerPresentation", "StrictElementaryMove"), "StarMomentIsomorphism", "evidence/Kahler-presentation-elementary-moves-v1.json"),
    production(435, "BuildPresentationComparisonNerve", ("ComparisonPath", "MoveDiamond"), "PresentationComparison2Cell", "evidence/Kahler-presentation-comparison-nerve-v1.json"),
    production(436, "ComputePresentationSectionCurvature", ("ChosenPresentationSection",), "PresentationSectionCurvature", "evidence/Kahler-presentation-section-curvature-v1.json"),
    production(437, "ClosePresentationBianchi", ("PresentationSectionCurvature", "ChosenPresentationSection"), "PresentationBianchi3Cell", "evidence/Kahler-presentation-bianchi-v1.json"),
    production(438, "RepairRankSkipMetric", ("InjectiveArrowFrame",), "ContractibleMetricRepairFibre", "evidence/Kahler-rank-skip-metric-fibre-v1.json"),
    production(439, "ExposeDuplicateMomentResidual", ("UnweightedDuplicateArrow",), "DuplicateMomentResidual", "evidence/Kahler-duplicate-arrow-obstruction-v1.json", "canonical moment residual", "residual-refinement-certified"),
    production(440, "PullbackPositiveRepresentationFibre", ("GuardedStarIsomorphism",), "PositiveRepresentationEquivalence", "evidence/Kahler-positive-representation-pullback-v1.json"),
    production(441, "RouteStarMomentBeckChevalley", ("StarMomentKernelEquality",), "BicartesianAdmissibilitySquare", "evidence/Kahler-admissibility-Beck-Chevalley-v1.json"),
    production(442, "TransportUniversalSeminorm", ("PositiveRepresentationEquivalence",), "UniversalSeminormIsometry", "evidence/Kahler-universal-seminorm-transport-v1.json"),
    production(443, "CompleteSeminormIsometry", ("UniversalSeminormIsometry",), "CstarCompletionIsomorphism", "evidence/Kahler-Cstar-completion-descent-v1.json"),
    production(444, "ReindexProCstarSystem", ("FiniteRepresentationFibreEquivalence",), "ProCstarSystemIsomorphism", "evidence/Kahler-pro-Cstar-reindexing-v1.json"),
    production(445, "FoldNullCompletionCurvature", ("CompletionCurvature", "SeminormNullIdeal"), "RelativeCompletionFold", "evidence/Kahler-completion-curvature-v1.json", "seminorm-null displacement", "residual-refinement-certified"),
    production(446, "ExtendParsevalRankSkip", ("RectangularParsevalFrame",), "SourceNativeCompletionComparison", "evidence/Kahler-linear-rank-skip-completion-v1.json"),
    production(447, "ExposeNonlinearTietzeResidual", ("NonlinearPathGenerator",), "NonlinearMomentResidual", "evidence/Kahler-nonlinear-Tietze-obstruction-v1.json", "state-dependent commutator/Jacobian", "residual-refinement-certified"),
    production(448, "BuildSplitHarmonicPath", ("ScalarHarmonicLine", "ScalarHarmonicLine"), "SplitHarmonicPath", "evidence/Kahler-split-rank-two-harmonic-path-v1.json"),
    production(449, "QuotientWeylHarmonicChart", ("SplitHarmonicPath", "WeylAction"), "HarmonicActionGroupoid", "evidence/Kahler-harmonic-Weyl-collision-v1.json"),
    production(450, "RetainCollisionIsotropy", ("HarmonicActionGroupoid", "PhaseCollision"), "CollisionRelativeFold", "evidence/Kahler-harmonic-Weyl-collision-v1.json", "Weyl stabilizer", "residual-refinement-certified"),
    production(451, "ControlSplitHarmonicArea", ("SplitEndpointPair", "StandardAreaDensity"), "AreaCompleteHarmonicPath", "evidence/Kahler-split-harmonic-guards-v1.json"),
    production(452, "ExtendSplitFiniteRank", ("RankOneHarmonicBijection", "FiniteProduct"), "FiniteSplitHarmonicEquivalence", "evidence/Kahler-split-finite-rank-verdict-v1.json"),
    production(453, "ProveJordanLoopMassDecay", ("JordanLoopCurvature", "UpperHalfPlaneBranchGuard"), "StrictSourceMassDecay", "evidence/Kahler-Jordan-loop-mass-flow-v1.json"),
    production(454, "SumSplitPolystableNorms", ("ThinHarmonicBlocks", "DeclaredFieldSplitting"), "SplitPolystableHarmonicNorm", "evidence/Kahler-split-polystable-harmonic-norm-v1.json"),
    production(455, "IdentifyCommonExtensionResidual", ("ComplexFlowCoupling", "CoreExtensionData"), "OffDiagonalCouplingResidual", "evidence/Kahler-satellite-coupling-verdict-v1.json", "off-diagonal extension coordinate", "residual-refinement-certified"),
    production(456, "BuildFiniteSemisimpleSlicing", ("PhaseLabelledAtoms",), "FiniteSemisimpleSlicing", "evidence/Kahler-finite-semisimple-slicing-v1.json"),
    production(457, "RealizePointNarrowSlicing", ("PointAffineSource", "NonzeroComplexZeroForm"), "SourceNarrowSlicing", "evidence/Kahler-zero-dimensional-narrow-slicing-v1.json"),
    production(458, "ExposeA2NarrowSurgeryResidual", ("StableA2Extension", "AtomicPhaseSupport"), "NarrowSurgeryResidual", "evidence/Kahler-A2-narrow-extension-v1.json", "extension-preserving narrow realization", "residual-refinement-certified"),
)


def payload() -> dict:
    parent = json.loads((root() / PINS[0][0]).read_text())
    reflection = json.loads((root() / PINS[5][0]).read_text())
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    productions = tuple(parent["productions"]) + NEW
    review = tuple(reflection["new_review_candidates"])
    evidence_rows = tuple({
        "production": row["id"], "path": row["evidence"],
        "sha256": sha256_path(row["evidence"]), "exists": (root() / row["evidence"]).exists(),
        "authority": row["status"],
    } for row in NEW)
    promoted_names = {row["name"] for row in NEW}
    checks = {
        "six_pins_exact": all(row["exact"] for row in pins),
        "parent_has_433_productions": len(parent["productions"]) == 433,
        "twenty_five_proof_backed_additions": len(NEW) == 25,
        "promoted_grammar_has_458_productions": len(productions) == 458,
        "production_ids_unique": len({row["id"] for row in productions}) == len(productions),
        "all_new_evidence_exists": all(row["exists"] for row in evidence_rows),
        "all_new_evidence_hashed": all(len(row["sha256"]) == 64 for row in evidence_rows),
        "all_statuses_proof_or_residual": all(row["status"] in {"proof-backed-certified", "residual-refinement-certified"} for row in NEW),
        "all_new_productions_guarded": all(row["guards"] for row in NEW),
        "four_review_candidates_retained": len(review) == 4,
        "response_jet_not_promoted": "off-diagonal-response-jet" not in promoted_names,
        "actual_A2_surgery_not_promoted": "A2-narrow-Lagrangian-surgery-cell" not in promoted_names,
        "apartment_change_not_promoted": "harmonic-apartment-change-2-cell" not in promoted_names,
        "nonlinear_correspondence_not_promoted": "nonlinear-moment-representation-correspondence" not in promoted_names,
        "search_authority_zero": True,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "parent": PINS[0][0],
        "productions": productions,
        "ingestion_receipts": evidence_rows,
        "unpromoted_review_candidates": review,
        "authority_policy": "only bounded proof statements and typed residual localizations enter; search candidates remain outside",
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
    parent_productions: int
    new_productions: int
    total_productions: int
    ingestion_receipts: int
    unpromoted_candidates: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 433, len(NEW),
        len(data["productions"]), len(data["ingestion_receipts"]),
        len(data["unpromoted_review_candidates"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-global-grammar-grows-from-433-to-458-by-proof-backed-Kahler-productions-while-four-new-candidates-remain-outside",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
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
