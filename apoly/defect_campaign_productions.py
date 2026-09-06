"""Proof-linked grammar overlay admitted by Work 1513."""
from __future__ import annotations


def production(number, name, inputs, output, evidence, status="proof-backed-certified", guards=(), residual=""):
    return {"id": f"P{number}", "name": name, "arity": len(inputs), "input_sorts": tuple(inputs),
            "output_sort": output, "guards": tuple(guards), "guard": " and ".join(guards),
            "rank_effect": "typed defect/correspondence relative rank", "residual": residual,
            "status": status, "authority": "routes the named native proof; search itself has zero theorem authority",
            "evidence": evidence}


PRODUCTIONS = (
    production(388, "BuildPrescribedMarginalComplex", ("FiniteBipartiteSupport",), "PrescribedMarginalComplex", "evidence/prescribed-marginal-complex-v1.json", guards=("finite typed bipartite support",)),
    production(389, "TestLinearMarginalCompatibility", ("PrescribedMarginalComplex", "RationalMarginals"), "LinearMarginalVerdict", "evidence/prescribed-marginal-complex-v1.json"),
    production(390, "ComputeHallFarkasCertificate", ("PrescribedMarginalComplex", "RationalMarginals"), "HallFarkasCertificate", "evidence/hall-farkas-receiver-v1.json"),
    production(391, "EnumerateTransportationVertices", ("HallFarkasCertificate", "RationalMarginals"), "TransportationVertexSet", "evidence/natural-transport-barycenter-v1.json", guards=("Hall feasible",)),
    production(392, "AverageTransportationVertices", ("TransportationVertexSet",), "NaturalTransportSelector", "evidence/natural-transport-barycenter-v1.json", guards=("nonempty rational transportation polytope",)),
    production(393, "ComposeTransportJointHistory", ("NaturalTransportSelector", "NaturalTransportSelector"), "JointHistoryCorrespondence", "evidence/prescribed-marginal-composition-v1.json", guards=("matching intermediate marginal",)),
    production(394, "MeasureSelectorCurvature", ("JointHistoryCorrespondence", "NaturalTransportSelector"), "RelativeCurvatureCell", "evidence/receiver-defect-coherence-v1.json", residual="vertex-barycenter selector need not be functorial"),
    production(395, "ComputeReceiverInformationResidual", ("NaturalTransportSelector",), "ReceiverInformationResidual", "evidence/prescribed-marginal-information-v1.json"),
    production(396, "CertifyUnimodularMarkedStability", ("MarkedGroveSupport", "UnimodularMinorCertificate"), "StableMarkedGrove", "evidence/unimodular-marked-grove-stability-v1.json"),
    production(397, "RefuteMarkedStabilityByRayleigh", ("MarkedGroveSupport", "NegativeRayleighWitness"), "UnstableMarkedGrove", "evidence/marked-grove-stability-boundary-v1.json"),
    production(398, "FactorRescaledSlowFastBlock", ("RescaledFredholmBlock", "FastInverse"), "AbstractBlockParametrix", "evidence/rescaled-block-parametrix-v1.json"),
    production(399, "ReducePALINToSchurGap", ("PALINResidual",), "ReducedSchurGapObstruction", "evidence/painted-Schur-gap-audit-v1.json", status="residual-refinement-certified", residual="selected reduced Schur gap unknown"),
    production(400, "ReducePANLToNewtonPacket", ("PANLResidual",), "PaintedNonlinearPacket", "evidence/painted-quantitative-Newton-v1.json", status="residual-refinement-certified", residual="four selected-family constants open"),
    production(401, "SplitPAZ2IsotypicGap", ("PAZ2Residual",), "SignedIsotypicGapObstruction", "evidence/painted-isotypic-gap-v1.json", status="residual-refinement-certified", residual="minimum signed gap and character open"),
    production(402, "MakeDET5Executable", ("DET5Residual",), "ExecutableDET5Contract", "evidence/painted-DET5-checker-v1.json", status="residual-refinement-certified", residual="twenty actual transition matrices absent"),
    production(403, "AssemblePaintedPrimaryDependencies", ("PALINResidual", "PANLResidual", "PAZ2Residual", "DET5Residual"), "PaintedPrimaryDependencyComplex", "evidence/painted-primary-dependency-complex-v1.json", status="residual-refinement-certified"),
    production(404, "AttemptPaintedFillerGuardedly", ("PaintedClosureFrontier", "PaintedPrimaryDependencyComplex"), "PaintedPrismHorn", "evidence/painted-filler-attempt-v1.json", status="proof-backed-certified", residual="ten native leaves; no filler output"),
    production(405, "ExtractSecondaryGaugeInvariant", ("SecondaryComparisonCube",), "SecondaryGaugeInvariant", "evidence/secondary-framing-boundary-v1.json", residual="SEC-DM and SEC-MF geometric values open"),
    production(406, "ExposeStableFramingBoundary", ("OrientedChainComplex", "PaintedMod2Count"), "StableFramingObstruction", "evidence/secondary-framing-boundary-v1.json", residual="compact cornered framed flow category absent"),
    production(407, "ExtractMarginalTwoTermComplex", ("PrescribedMarginalComplex",), "FiniteTwoTermComplex", "evidence/equivariant-determinant-core-v1.json"),
    production(408, "PackageTypedDefect", ("FiniteTwoTermComplex", "GroupAction", "RelativeBoundary"), "TypedDefectPacket", "evidence/typed-defect-packet-v1.json", status="typed-interface"),
    production(409, "ExtractEquivariantDeterminantCore", ("FiniteTwoTermComplex", "GroupAction"), "EquivariantDeterminantCore", "evidence/equivariant-determinant-core-v1.json"),
    production(410, "RoutePresentationCurvatureReview", ("PresentationCandidateBatch", "EquivariantDeterminantCore", "RelativeBoundary"), "RelativeCurvatureReviewRequest", "evidence/defect-correspondence-boundary-v1.json", status="review-request-only", residual="native presentation-level curvature proof"),
    production(411, "CompareTypedDefectPackets", ("TypedDefectPacket", "TypedDefectPacket"), "DefectCorrespondenceBoundary", "evidence/defect-correspondence-boundary-v1.json"),
    production(412, "RejectAdmissibilityFromLinearCore", ("EquivariantDeterminantCore", "HallFarkasCertificate"), "AdmissibilityMismatch", "evidence/defect-correspondence-boundary-v1.json"),
)
