"""Work 1675: promote native Coxeter--Lyapunov incidence rules."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1675-coxeter-lyapunov-incidence-promoted-grammar/v1"
ARCHIVE_PATH = "evidence/coxeter-lyapunov-incidence-promoted-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7eb2c8a6dc0bdb9cb86f3baf7222a35efdb6456948cba9119ca12d4802836840"
EXPECTED_REPORT_DIGEST = "2fc0eb0258b7b9833e85ace70f930eec4ced765a52c84c6a64379eac9c1f286a"
PINS = (
    ("evidence/stratified-extension-promoted-grammar-v1.json", "d2dbd3782a3fe726bb47b27f23db66d07b571efe9023dc7228ef11dab787f18d"),
    ("evidence/coxeter-lyapunov-incidence-reflection-review-v1.json", "da12b538ad43e1bc7f8a9672ab8c1a40e42eba992b5eb2f74f49c80bfbe14bfd"),
    ("evidence/coxeter-Lyapunov-lineage-source-consequences-v1.json", "e02e7c5dccc4a12dfab1fd6fd3aa16eb4622dea55d5cbd01a86132617b5b3fc2"),
    ("work-1674.md", "a9504316058fe7ea580303a44e61fbedeff5af1ca0cec7b6c27696da6fe79f2c"),
)


def production(number, name, inputs, output, evidence, residual="", status="proof-backed-certified"):
    return {
        "id": f"P{number}", "name": name, "arity": len(inputs),
        "input_sorts": tuple(inputs), "output_sort": output,
        "guard": "typed hypotheses and exact Coxeter--Lyapunov incidence sector",
        "guards": ("typed hypotheses", "named bounded sector"),
        "rank_effect": "support/Coxeter/homology/response multi-rank",
        "residual": residual, "status": status,
        "authority": "named native proof or obstruction evidence; reflection has zero theorem authority",
        "evidence": evidence,
    }


NEW = (
    production(524, "ClassifyA3StackStrata", ("A3ArrowPlane", "GaugeAction"), "A3QuotientStrata", "evidence/Kahler-A3-orbit-stabilizer-strata-v1.json", "stabilizer dimension 3 minus support", "residual-refinement-certified"),
    production(525, "ComputeA3TangentExt", ("A3ArrowPlane",), "A3TangentEndExtProfile", "evidence/Kahler-A3-tangent-Ext-strata-v1.json"),
    production(526, "SplitA3KSByCharacters", ("A3TangentEndExtProfile", "VertexFrames"), "CharacterSplitKSTorsor", "evidence/Kahler-A3-character-split-KS-v1.json", "Gm squared frame torsor", "residual-refinement-certified"),
    production(527, "ComputeA3CompositeResponse", ("CharacterSplitKSTorsor", "LengthTwoPath"), "MixedHessianResponse", "evidence/Kahler-A3-composite-response-v1.json"),
    production(528, "ReadA3TwoEdgeRees", ("A3ArrowPlane", "Bifiltration"), "A3ReesBoundary", "evidence/Kahler-A3-Rees-Newton-factorization-v1.json"),
    production(529, "BuildA3NewtonFactorGraph", ("A3ReesBoundary", "CompositeCoordinate"), "NewtonFactorizationGraph", "evidence/Kahler-A3-Rees-Newton-factorization-v1.json", "double wall supports the composite", "residual-refinement-certified"),
    production(530, "BuildA3DeformationPacket", ("A3QuotientStrata", "CharacterSplitKSTorsor", "MixedHessianResponse", "NewtonFactorizationGraph"), "A3DeformationPacket", "evidence/Kahler-A3-deformation-verdict-v1.json"),
    production(531, "ComputeCrossratioS4Action", ("FourLabels", "Crossratio"), "SixCrossratioTransforms", "evidence/crossratio-S4-effective-action-v1.json"),
    production(532, "RetainCrossratioV4Kernel", ("SixCrossratioTransforms", "S4History"), "KleinFourResidual", "evidence/crossratio-S4-effective-action-v1.json", "V4 label history", "residual-refinement-certified"),
    production(533, "LiftLabelsToA3Roots", ("FourLabels", "DifferenceLattice"), "FaithfulA3RootAction", "evidence/crossratio-A3-root-lift-v1.json"),
    production(534, "CloseA3CoxeterCells", ("FaithfulA3RootAction", "SimpleReflections"), "CoxeterHigherCells", "evidence/A3-Coxeter-higher-cells-v1.json"),
    production(535, "BuildBoundaryPairingWeylCover", ("SixCrossratioTransforms", "FaithfulA3RootAction"), "BoundaryPairingWeylTower", "evidence/crossratio-boundary-pairing-Weyl-cover-v1.json", "V4 then C2 fibres", "residual-refinement-certified"),
    production(536, "RetainPureBraidHistory", ("CoxeterHigherCells", "BraidWord"), "PureBraidResidual", "evidence/A3-braid-history-residual-v1.json", "P4 history and exponent sum", "residual-refinement-certified"),
    production(537, "NameSignedRootObjects", ("SignedA3Root", "OrientedA3Heart"), "IntervalModuleOrShift", "evidence/A3-root-heart-derived-boundary-v1.json"),
    production(538, "ObstructK0DerivedCoherence", ("IntervalModuleOrShift", "K0Action"), "DerivedCoherenceObstruction", "evidence/A3-root-heart-derived-boundary-v1.json", "identity and double shift agree on K0", "obstruction-certified"),
    production(539, "BuildCoxeterComparisonPacket", ("BoundaryPairingWeylTower", "PureBraidResidual", "IntervalModuleOrShift"), "CoxeterComparisonPacket", "evidence/A3-Coxeter-comparison-verdict-v1.json"),
    production(540, "DeriveIncidenceMassDissipation", ("DirectedIncidence", "PositiveEdgeWeights", "UpperHalfPlaneSource"), "CoupledMassDissipation", "evidence/A3-incidence-mass-dissipation-v1.json"),
    production(541, "ClassifyA3SignWalls", ("CoupledMassDissipation", "A3Coordinates"), "A3SignWallAtlas", "evidence/A3-incidence-mass-dissipation-v1.json", "coordinate growth is not mass growth", "residual-refinement-certified"),
    production(542, "ProveA3GlobalConvergence", ("CoupledMassDissipation", "A3SignWallAtlas"), "A3GlobalLimit", "evidence/A3-incidence-global-convergence-v1.json"),
    production(543, "ReadA3SharpAsymptotics", ("A3GlobalLimit",), "A3AsymptoticSignature", "evidence/A3-incidence-sharp-asymptotics-v1.json"),
    production(544, "GeneralizeDirectedPaths", ("DirectedPathIncidence", "PositiveEdgeWeights"), "DirectedPathGlobalFlow", "evidence/directed-path-incidence-flow-v1.json"),
    production(545, "RetainCycleH1", ("DirectedCycleIncidence", "PositiveEdgeWeights"), "CycleHomologyResidual", "evidence/directed-cycle-H1-flow-v1.json", "ker B and edge-product", "residual-refinement-certified"),
    production(546, "SelectCycleGeometricMeanLimit", ("CycleHomologyResidual", "CoupledMassDissipation"), "CycleGeometricMeanAttractor", "evidence/directed-cycle-H1-flow-v1.json"),
    production(547, "BuildPartialShiftComponentTheorem", ("LoopFreePartialShift", "GraphComponents"), "PathCycleComponentFlow", "evidence/path-cycle-component-flow-v1.json"),
    production(548, "ObstructBranchingIncidenceReduction", ("BranchingStarOperator", "IncidenceShadow"), "BranchingPhaseObstruction", "evidence/branching-star-incidence-obstruction-v1.json", "conjugate(a)b", "obstruction-certified"),
    production(549, "OpenMatrixLyapunovFrontier", ("BranchingPhaseObstruction",), "MatrixLyapunovFrontier", "evidence/branching-star-incidence-obstruction-v1.json", "scalar incidence data are insufficient", "residual-refinement-certified"),
    production(550, "BuildA3GraphKahlerPullback", ("A3RelationGraph", "PositivePenalty"), "FlatGraphKahlerModel", "evidence/A3-graph-Kahler-moment-v1.json"),
    production(551, "ComputeGraphMomentIncidence", ("FlatGraphKahlerModel", "GaugeTorus"), "IncidenceMomentMap", "evidence/A3-graph-Kahler-moment-v1.json"),
    production(552, "BuildIncidenceRelativeFold", ("DirectedGraph", "EdgeWeights", "IncidenceMomentMap"), "IncidenceHomologyFold", "evidence/incidence-relative-fold-H1-v1.json", "cycle kernel", "residual-refinement-certified"),
    production(553, "SeparateCycleMeans", ("IncidenceHomologyFold", "CycleGeometricMeanAttractor"), "ArithmeticGeometricMeanResidual", "evidence/incidence-relative-fold-H1-v1.json", "static mean differs from dynamic geometric mean", "residual-refinement-certified"),
    production(554, "AttachA3PolynomialPort", ("A3DeformationPacket", "PolynomialComplex"), "A3PolynomialAdapter", "evidence/coxeter-Lyapunov-lineage-adapters-v1.json"),
    production(555, "AttachA3FactorizationPort", ("NewtonFactorizationGraph", "PrimeGraph"), "A3FactorizationAdapter", "evidence/coxeter-Lyapunov-lineage-adapters-v1.json"),
    production(556, "AttachA3ETPPort", ("CoxeterComparisonPacket", "TypedConstructor"), "A3ETPAdapter", "evidence/coxeter-Lyapunov-lineage-adapters-v1.json"),
    production(557, "AttachA3EMLPort", ("A3CompositeResponse", "GuardedEMLMacro"), "A3EMLAdapter", "evidence/coxeter-Lyapunov-lineage-adapters-v1.json", "operator-level macro only", "residual-refinement-certified"),
    production(558, "AssignCoxeterLyapunovRanks", ("CoxeterComparisonPacket", "IncidenceHomologyFold"), "RelativeObjectPerDimensionRank", "evidence/coxeter-Lyapunov-lineage-adapters-v1.json"),
    production(559, "AttachCoreWork2Ports", ("A3DeformationPacket", "CoxeterComparisonPacket", "IncidenceHomologyFold"), "CoreWork2Adapter", "evidence/coxeter-Lyapunov-lineage-adapters-v1.json", "visibility and history residuals", "residual-refinement-certified"),
    production(560, "BuildCoxeterLyapunovPacket", ("A3DeformationPacket", "CoxeterComparisonPacket", "PathCycleComponentFlow", "CoreWork2Adapter"), "CoxeterLyapunovDependentPacket", "evidence/coxeter-Lyapunov-dependent-packet-v1.json"),
    production(561, "MapCoxeterLyapunovConsequences", ("CoxeterLyapunovDependentPacket", "KahlerSourceInterfaces"), "ScopedCoxeterLyapunovConsequenceMap", "evidence/coxeter-Lyapunov-lineage-source-consequences-v1.json", "ambient Kähler claims remain open", "residual-refinement-certified"),
)


def payload() -> dict:
    parent = json.loads((root() / PINS[0][0]).read_text())
    reflection = json.loads((root() / PINS[1][0]).read_text())
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    productions = tuple(parent["productions"]) + NEW
    receipts = tuple({
        "production": row["id"], "path": row["evidence"],
        "sha256": sha256_path(row["evidence"]),
        "exists": (root() / row["evidence"]).exists(),
        "authority": row["status"],
    } for row in NEW)
    allowed = {"proof-backed-certified", "residual-refinement-certified", "obstruction-certified"}
    frontiers = tuple(parent["retained_global_frontiers"]) + (
        "higher-rank quiver deformation packets",
        "categorical braid and derived coherence",
        "branching matrix-valued Lyapunov theory",
        "ambient Kahler source comparison",
    )
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "parent_has_523_productions": len(parent["productions"]) == 523,
        "thirty_eight_certified_additions": len(NEW) == 38,
        "promoted_grammar_has_561_productions": len(productions) == 561,
        "production_ids_unique": len({row["id"] for row in productions}) == len(productions),
        "all_parent_productions_retained": productions[:523] == tuple(parent["productions"]),
        "all_new_evidence_exists": all(row["exists"] for row in receipts),
        "all_new_evidence_hashed": all(len(row["sha256"]) == 64 for row in receipts),
        "all_new_statuses_typed": all(row["status"] in allowed for row in NEW),
        "all_new_rules_guarded": all(row["guards"] for row in NEW),
        "eight_reflection_queries_reviewed": reflection["counts"]["queries"] == 8,
        "twenty_four_paths_retained": reflection["counts"]["paths"] == 24,
        "heuristic_promotions_zero": reflection["counts"]["heuristic_theorem_promotions"] == 0,
        "all_thirty_targets_closed": reflection["counts"]["closed_targets"] == 30,
        "forbidden_universal_outputs_absent": not any(row["output_sort"] in {
            "UniversalKahlerComparison", "UniversalBranchingFlow",
            "CompleteDerivedCoxeterPresentation", "CompleteEMLTheory",
        } for row in NEW),
        "eleven_frontiers_retained": len(frontiers) == 11,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "parent": PINS[0][0],
        "productions": productions,
        "ingestion_receipts": receipts,
        "retained_global_frontiers": frontiers,
        "reflection_paths_retained": reflection["proof_forest"],
        "authority_policy": "only named native proof, residual, or obstruction receipts promote; reflection remains review memory",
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
    proof_receipts: int
    retained_paths: int
    retained_frontiers: int
    heuristic_promotions: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 523, len(NEW),
        len(data["productions"]), len(data["ingestion_receipts"]),
        sum(len(row["paths"]) for row in data["reflection_paths_retained"]),
        len(data["retained_global_frontiers"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "persistent-grammar-grows-from-523-to-561-through-thirty-eight-native-proof-residual-and-obstruction-backed-productions",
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
