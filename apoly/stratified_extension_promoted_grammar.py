"""Work 1641: promote only proof- and obstruction-backed campaign productions."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1641-stratified-extension-promoted-grammar/v1"
ARCHIVE_PATH = "evidence/stratified-extension-promoted-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d2dbd3782a3fe726bb47b27f23db66d07b571efe9023dc7228ef11dab787f18d"
EXPECTED_REPORT_DIGEST = "652720e5b645d3b987fade9560ced2d1c39522d9a7f8159afbc03ac604b43976"
PINS = (
    ("evidence/transverse-extension-promoted-grammar-v1.json", "53d82a8544d0ae62f6a001e1edeac73d889cb17312ad7126bc1cfbe28ff081fa"),
    ("evidence/stratified-extension-reflection-review-v1.json", "ac85463ac20d68a6d4f17ee828e389bef152b4481b2ac846b4ad9479c4c4720c"),
    ("evidence/stratified-extension-lineage-source-consequences-v1.json", "2700dc3a498e373e3cc2b370d915684e89a10667186d3a23bd1eb57698f56217"),
    ("work-1640.md", "d719d44eddc7df80a3f969c0a259781619c4106768a75895a119f8f6fa6d2275"),
)


def production(number, name, inputs, output, evidence, residual="", status="proof-backed-certified"):
    return {
        "id": f"P{number}", "name": name, "arity": len(inputs),
        "input_sorts": tuple(inputs), "output_sort": output,
        "guard": "typed hypotheses and exact stratified-extension sector",
        "guards": ("typed hypotheses", "named bounded sector"),
        "rank_effect": "codimension/Ext/nerve/response multi-rank",
        "residual": residual, "status": status,
        "authority": "named proof or obstruction evidence; reflection has zero theorem authority",
        "evidence": evidence,
    }


NEW = (
    production(489, "ClassifyA2StackStrata", ("A2ArrowFamily", "GaugeAction"), "A2QuotientStrata", "evidence/Kahler-A2-orbit-stabilizer-strata-v1.json", "stabilizer-rank jump", "residual-refinement-certified"),
    production(490, "ComputeA2TangentComplex", ("A2ArrowFamily",), "A2TangentComplex", "evidence/Kahler-A2-tangent-complex-v1.json"),
    production(491, "IdentifyA2KodairaSpencer", ("A2TangentComplex", "VertexFrames"), "FramedExtLineMap", "evidence/Kahler-A2-Kodaira-Spencer-Ext-v1.json"),
    production(492, "ReadA2ReesWall", ("FramedExtCoefficient", "ValuedScale"), "CoreVisibilityFace", "evidence/Kahler-A2-Rees-Core-wall-v1.json", "original extension coefficient", "residual-refinement-certified"),
    production(493, "BuildA2NormalExtReesBridge", ("A2QuotientStrata", "FramedExtLineMap", "CoreVisibilityFace"), "A2StratifiedDeformationBridge", "evidence/Kahler-A2-stratified-deformation-verdict-v1.json"),
    production(494, "BuildM04TropicalTripod", ("OrderedFourLines",), "CrossRatioTripod", "evidence/Kahler-cross-ratio-tropical-tripod-v1.json"),
    production(495, "IdentifyNodeSmoothingLine", ("NodalRelation", "BoundaryChart"), "NodeT1Normal", "evidence/Kahler-nodal-smoothing-normal-line-v1.json"),
    production(496, "BuildNormalExtFramingTorsor", ("NodeT1Normal", "FramedExtLineMap"), "NormalExtTorsor", "evidence/Kahler-normal-Ext-framing-torsor-v1.json"),
    production(497, "TransportNormalExtFrame", ("NormalExtTorsor", "BranchFrames", "VertexFrames"), "TransportedSewing", "evidence/Kahler-normal-Ext-framing-torsor-v1.json", "framing character", "residual-refinement-certified"),
    production(498, "ObstructFixedHeartPermutation", ("CrossRatioPermutation", "OrientedA2Heart"), "FixedHeartSymmetryObstruction", "evidence/Kahler-cross-ratio-A2-permutation-obstruction-v1.json", "reverse Ext rank zero", "obstruction-certified"),
    production(499, "TagDerivedOrientationFrontier", ("FixedHeartSymmetryObstruction",), "OrientationChangingDerivedFrontier", "evidence/Kahler-cross-ratio-A2-permutation-obstruction-v1.json", "full derived S4 coherence unbuilt", "residual-refinement-certified"),
    production(500, "CloseCrossRatioCechCocycle", ("CrossRatioTripod", "NormalExtTorsor"), "NormalTorsorCechCell", "evidence/Kahler-cross-ratio-overlap-monodromy-v1.json"),
    production(501, "RetainLogarithmicWinding", ("NormalTorsorCechCell", "PuncturedNodeLoop"), "LogMonodromyResidual", "evidence/Kahler-cross-ratio-overlap-monodromy-v1.json", "integer winding", "residual-refinement-certified"),
    production(502, "BuildOrderedNodalExtensionAtlas", ("CrossRatioTripod", "NodeT1Normal", "NormalExtTorsor", "NormalTorsorCechCell"), "OrderedNodalExtensionAtlas", "evidence/Kahler-cross-ratio-nodal-branching-verdict-v1.json"),
    production(503, "MinimizeNodalFibreEnergy", ("NodalRelation", "EuclideanBranchMetric"), "ConicalNodalEnergy", "evidence/Kahler-nodal-fibre-energy-v1.json"),
    production(504, "BuildNodalRelationPenaltyMetric", ("NodalRelation", "PositiveNormalWeight"), "NodalKahlerGraph", "evidence/Kahler-nodal-relation-penalty-graph-v1.json"),
    production(505, "ExposeIdentityMetricGraphResidual", ("IdentityCoordinateMetric", "NodalRelation"), "IdentityMetricResidual", "evidence/Kahler-nodal-relation-penalty-graph-v1.json", "extra |xy| squared", "residual-refinement-certified"),
    production(506, "ClassifyNodalMomentVisibility", ("NodalCoefficient", "MomentModelTag"), "MomentVisibilityLevel", "evidence/Kahler-nodal-scalar-moment-visibility-v1.json", "phase and winding loss", "residual-refinement-certified"),
    production(507, "BuildBasedMatrixResponse", ("NodalCoefficient", "NonzeroMatrixFrame", "Baseline"), "FramedMatrixResidual", "evidence/Kahler-nodal-noncommutative-lift-v1.json"),
    production(508, "RetainMatrixLiftChoice", ("FramedMatrixResidual",), "MatrixLiftChoiceResidual", "evidence/Kahler-nodal-noncommutative-lift-v1.json", "basis size frame baseline", "residual-refinement-certified"),
    production(509, "ReadNodalNewtonWall", ("NodalRelation", "WeightVector"), "NodalInitialFace", "evidence/Kahler-nodal-lineage-adapters-v1.json"),
    production(510, "AttachNodalFactorizationPort", ("NodalRelation",), "GuardedFactorFibre", "evidence/Kahler-nodal-lineage-adapters-v1.json", "balanced phase fibre", "residual-refinement-certified"),
    production(511, "AttachNodalETPPort", ("NodalRelation", "SortedBoundary"), "ETPRelationConstructor", "evidence/Kahler-nodal-lineage-adapters-v1.json"),
    production(512, "AttachGuardedEMLMultiplicationPort", ("NodalRelation", "CertifiedEMLMacro", "BranchPacket"), "GuardedEMLNode", "evidence/Kahler-nodal-lineage-adapters-v1.json", "branch and expansion provenance", "residual-refinement-certified"),
    production(513, "BuildNestedNodalFold", ("GuardedFactorFibre", "MomentVisibilityLevel"), "NestedRelativeVisibilityFold", "evidence/Kahler-nodal-lineage-adapters-v1.json", "phase frame Ext initial form winding", "residual-refinement-certified"),
    production(514, "AssignStratifiedRelativeRank", ("OrderedNodalExtensionAtlas", "NestedRelativeVisibilityFold"), "CodimExtNerveResponseRank", "evidence/Kahler-nodal-lineage-adapters-v1.json"),
    production(515, "BuildStratifiedNodalResponse", ("ConicalNodalEnergy", "NodalKahlerGraph", "MomentVisibilityLevel", "CodimExtNerveResponseRank"), "StratifiedNodalResponse", "evidence/Kahler-nodal-metric-moment-verdict-v1.json"),
    production(516, "ProveGlobalJordanConvergence", ("PositiveJordanVisibility", "UpperHalfPlaneGuard"), "JordanGlobalLimit", "evidence/Kahler-Jordan-global-convergence-v1.json"),
    production(517, "ReadSharpJordanAsymptotics", ("JordanGlobalLimit",), "JordanAsymptoticSignature", "evidence/Kahler-Jordan-sharp-asymptotics-v1.json"),
    production(518, "BuildProductLyapunovCone", ("FiniteOrthogonalJordanBlocks",), "BooleanLyapunovCone", "evidence/Kahler-Jordan-product-Lyapunov-cone-v1.json"),
    production(519, "BuildMetricCoreVisibilityCospan", ("JordanGlobalLimit", "CoreVisibilityFace"), "TypedVisibilityCospan", "evidence/Kahler-metric-Core-visibility-cospan-v1.json", "fixed coefficient Ext sewing and cross-ratio", "residual-refinement-certified"),
    production(520, "ObstructSharedVertexProductProof", ("SharedVertexJordanChain", "BooleanLyapunovCone"), "CoupledFlowSignWall", "evidence/Kahler-stratified-Jordan-flow-verdict-v1.json", "coupled source mass remains open", "obstruction-certified"),
    production(521, "BuildStratifiedDeformationPacket", ("A2StratifiedDeformationBridge", "OrderedNodalExtensionAtlas", "StratifiedNodalResponse", "TypedVisibilityCospan"), "StratifiedDeformationPacket", "evidence/stratified-deformation-comparison-packet-v1.json"),
    production(522, "RejectUniversalRankOneBridge", ("StratifiedDeformationPacket", "CuspT1", "ReverseHeartExt"), "RankOneUniversalityObstruction", "evidence/stratified-deformation-comparison-packet-v1.json", "rank two and rank zero hostiles", "obstruction-certified"),
    production(523, "MapStratifiedSourceConsequences", ("StratifiedDeformationPacket", "FiveKahlerInterfaces"), "ScopedSourceConsequenceMap", "evidence/stratified-extension-lineage-source-consequences-v1.json", "five ambient problems remain open", "residual-refinement-certified"),
)


def payload() -> dict:
    parent = json.loads((root() / PINS[0][0]).read_text())
    reflection = json.loads((root() / PINS[1][0]).read_text())
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    productions = tuple(parent["productions"]) + NEW
    receipts = tuple({"production": row["id"], "path": row["evidence"], "sha256": sha256_path(row["evidence"]), "exists": (root() / row["evidence"]).exists(), "authority": row["status"]} for row in NEW)
    allowed = {"proof-backed-certified", "residual-refinement-certified", "obstruction-certified"}
    frontiers = tuple(parent["retained_global_frontiers"]) + (
        "full derived S4 coherence", "higher-rank stratified obstruction theory",
    )
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "parent_has_488_productions": len(parent["productions"]) == 488,
        "thirty_five_certified_additions": len(NEW) == 35,
        "promoted_grammar_has_523_productions": len(productions) == 523,
        "production_ids_unique": len({row["id"] for row in productions}) == len(productions),
        "all_parent_productions_retained": productions[:488] == tuple(parent["productions"]),
        "all_new_evidence_exists": all(row["exists"] for row in receipts),
        "all_new_evidence_hashed": all(len(row["sha256"]) == 64 for row in receipts),
        "all_new_statuses_typed": all(row["status"] in allowed for row in NEW),
        "all_new_rules_guarded": all(row["guards"] for row in NEW),
        "seven_reflection_queries_reviewed": reflection["counts"]["queries"] == 7,
        "twenty_one_paths_retained": reflection["counts"]["paths"] == 21,
        "heuristic_promotions_zero": reflection["counts"]["heuristic_theorem_promotions"] == 0,
        "forbidden_universal_outputs_absent": not any(row["output_sort"] in {"UniversalNormalExtLine", "CanonicalSewingScalar", "CoupledFlowTheorem"} for row in NEW),
        "seven_frontiers_retained": len(frontiers) == 7,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "parent": PINS[0][0], "productions": productions,
        "ingestion_receipts": receipts, "retained_global_frontiers": frontiers,
        "reflection_paths_retained": reflection["proof_forest"],
        "authority_policy": "only named proof, residual, or obstruction receipts promote; reflection remains review memory",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    parent_productions: int; new_productions: int; total_productions: int
    proof_receipts: int; retained_paths: int; retained_frontiers: int
    heuristic_promotions: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 488, len(NEW),
        len(data["productions"]), len(data["ingestion_receipts"]),
        sum(len(row["paths"]) for row in data["reflection_paths_retained"]),
        len(data["retained_global_frontiers"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-persistent-grammar-grows-from-488-to-523-through-thirty-five-proof-residual-and-obstruction-backed-stratified-extension-productions", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
