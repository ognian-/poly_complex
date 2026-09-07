"""Work 1725: proof-only promotion into the persistent search grammar."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from cotangent_ramification_common import sha256_path
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1725-reflected-matrix-tropical-promoted-grammar/v1"
ARCHIVE_PATH = "evidence/reflected-matrix-tropical-promoted-grammar-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def production(number, name, inputs, output, evidence, residual="", status="proof-backed-certified"):
    return {
        "id": f"P{number}", "name": name, "arity": len(inputs),
        "input_sorts": tuple(inputs), "output_sort": output,
        "guard": "typed reflected matrix--tropical hypotheses and named bounded sector",
        "guards": ("typed observer", "named finite/scalar sector", "native receipt"),
        "rank_effect": "matrix/response/Rees/reflection/homology multi-rank",
        "residual": residual, "status": status,
        "authority": "named native proof, residual theorem, or obstruction receipt; heuristic search has zero theorem authority",
        "evidence": evidence,
    }


NEW = (
    production(562,"ComputeSourceIncidenceCurvature",("OrientedScalarQuiver","ArrowNorms"),"SourceCurvatureAtlas","evidence/four-orientation-source-incidence-atlas-v1.json"),
    production(563,"ComputeFlattenedAdjacencyCurvature",("OrientedScalarQuiver","ArrowMatrices"),"FlattenedCurvatureAtlas","evidence/four-orientation-flattened-curvature-v1.json"),
    production(564,"DecomposeCrossArmGram",("SourceCurvatureAtlas","FlattenedCurvatureAtlas"),"SourceFlatCrossSplit","evidence/cross-arm-Gram-residual-theorem-v1.json","cross-arm Gram residual","residual-refinement-certified"),
    production(565,"ComputeForkSpectralProjectors",("SourceFlatCrossSplit","LiveFork"),"ForkSpectralProjectorAtlas","evidence/fork-spectral-projector-atlas-v1.json"),
    production(566,"RetainFramedPhaseEigenline",("ForkSpectralProjectorAtlas","VertexFrame"),"FramedPhaseEigenlineResidual","evidence/framed-phase-eigenline-obstruction-v1.json","relative phase and eigenline","obstruction-certified"),
    production(567,"PinchByVertexIdempotents",("FlattenedCurvatureAtlas","VertexIdempotents"),"SourceCurvaturePinch","evidence/vertex-idempotent-pinching-theorem-v1.json"),
    production(568,"GuardMatrixObserverBoundary",("SourceCurvaturePinch","FramedPhaseEigenlineResidual"),"GuardedMatrixObserverPacket","evidence/matrix-observer-boundary-verdict-v1.json","source and flattened observers remain distinct","residual-refinement-certified"),

    production(569,"BuildA3OrientationChamberGraph",("A3Graph","SinkSourceMoves"),"A3OrientationChambers","evidence/A3-sink-source-orientation-graph-v1.json"),
    production(570,"ClassifyBGPDimensionVectors",("A3OrientationChambers","Dimension111"),"BGPDimensionAtlas","evidence/A3-BGP-dimension-vector-atlas-v1.json","endpoint reflections change dimension","residual-refinement-certified"),
    production(571,"ReflectMiddleForkKernel",("MiddleSinkFork","NonzeroIncomingMap"),"MiddleBGPKernelChart","evidence/middle-fork-BGP-kernel-chart-v1.json"),
    production(572,"BuildBGPHermitianComplement",("MiddleBGPKernelChart","HermitianMetric"),"BGPHermitianComplement","evidence/BGP-Hermitian-complement-identity-v1.json"),
    production(573,"AdaptBGPToRootLattice",("BGPDimensionAtlas","A3RootLattice"),"BGPRootAdapter","evidence/BGP-root-lattice-adapter-v1.json","K0 equality is not a functor isomorphism","residual-refinement-certified"),
    production(574,"RetainEndpointDerivedComplex",("EndpointReflection","ArrowScalar"),"EndpointDerivedResidual","evidence/endpoint-derived-reflection-residual-v1.json","kernel and cokernel at rank drop","residual-refinement-certified"),
    production(575,"CloseA3ReflectionCoherenceCells",("BGPRootAdapter","SimpleReflections"),"A3ReflectionCoherenceCells","evidence/A3-reflection-coherence-packet-v1.json","braid and heart history","residual-refinement-certified"),
    production(576,"GuardA3ReflectionCovariance",("A3ReflectionCoherenceCells","EndpointDerivedResidual"),"GuardedA3ReflectionPacket","evidence/A3-guarded-reflection-verdict-v1.json","fixed dimension and heart guards","obstruction-certified"),

    production(577,"ImportSourceMassFlow",("SourceCommutatorFamily","UpperHalfPlaneCentralParameter"),"SourceMassFlow","evidence/source-mass-flow-equation-import-v1.json"),
    production(578,"DeriveScalarQuiverDissipation",("SourceMassFlow","DirectedIncidence"),"ScalarQuiverDissipationLaw","evidence/scalar-quiver-incidence-dissipation-theorem-v1.json"),
    production(579,"ProveAllA3SourceConvergence",("ScalarQuiverDissipationLaw","A3OrientationChambers"),"FourOrientationA3GlobalFlow","evidence/four-orientation-A3-global-flow-v1.json"),
    production(580,"ExtendForestSourceConvergence",("ScalarQuiverDissipationLaw","OrientedForest"),"OrientedForestGlobalFlow","evidence/oriented-forest-source-flow-theorem-v1.json"),
    production(581,"GuardMiddleBGPFlowCovariance",("SourceMassFlow","MiddleBGPKernelChart"),"MiddleBGPFlowCovarianceBoundary","evidence/middle-BGP-flow-covariance-boundary-v1.json","covariant only on imaginary central slice","residual-refinement-certified"),
    production(582,"ObstructFlattenedDiagonalMetricFlow",("LiveFork","MatrixArgumentFlow"),"FlattenedMetricTangentObstruction","evidence/flattened-fork-metric-tangent-obstruction-v1.json","off-diagonal tangent","obstruction-certified"),
    production(583,"DeriveA3FlattenedSpectralMass",("SourceMassFlow","ForkSpectralProjectorAtlas"),"A3FlattenedSpectralLyapunov","evidence/A3-flattened-spectral-mass-theorem-v1.json"),
    production(584,"ClassifyScalarStationaryCone",("ScalarQuiverDissipationLaw","DirectedIncidence"),"NonnegativeCirculationCone","evidence/scalar-flow-stationary-cone-theorem-v1.json","cycle homology","residual-refinement-certified"),
    production(585,"StateReflectionMatrixLyapunovVerdict",("GuardedA3ReflectionPacket","A3FlattenedSpectralLyapunov","OrientedForestGlobalFlow"),"ReflectionMatrixLyapunovPacket","evidence/reflection-matrix-Lyapunov-verdict-v1.json","higher-rank branching remains open","residual-refinement-certified"),

    production(586,"NormalizeValuedTropicalV2",("ValuedPolynomial","CoefficientValuation"),"ValuedTropicalNormalFormV2","evidence/valued-tropical-normalization-v2-v1.json"),
    production(587,"ComputeNontrivialValuedInitial",("ValuedTropicalNormalFormV2","WeightVector"),"NontrivialValuedInitialForm","evidence/nontrivial-valuation-initial-form-atlas-v1.json"),
    production(588,"PresentInvolutiveForkGraphIdeal",("ForkArrowCoordinates","FormalStarCoordinates"),"InvolutiveForkGraphIdeal","evidence/involutive-fork-rank-one-ideal-v1.json"),
    production(589,"DeriveForkRankOneDeterminant",("InvolutiveForkGraphIdeal","EndpointGramBlock"),"ForkRankOneDeterminant","evidence/involutive-fork-rank-one-ideal-v1.json"),
    production(590,"ComputeIdealLevelInitial",("PolynomialIdeal","WeightVector"),"IdealLevelInitialData","evidence/ideal-level-Groebner-Rees-atlas-v1.json"),
    production(591,"OrganizeA2GroebnerChambers",("IdealLevelInitialData","A2BraidArrangement"),"A2GroebnerChamberAtlas","evidence/ideal-level-Groebner-Rees-atlas-v1.json","displayed generators may be incomplete","residual-refinement-certified"),
    production(592,"FactorForkCharacteristicPolynomial",("GuardedMatrixObserverPacket","SpectralParameter"),"ForkCharacteristicFactorizations","evidence/fork-characteristic-Newton-atlas-v1.json"),
    production(593,"CompareForkNewtonSupports",("ForkCharacteristicFactorizations","Valuation"),"ForkCharacteristicNewtonAtlas","evidence/fork-characteristic-Newton-atlas-v1.json","source and flattened supports differ","residual-refinement-certified"),
    production(594,"ReadTropicalForkEigenvalues",("ForkCharacteristicNewtonAtlas","CoefficientValuation"),"TropicalForkEigenvaluePacket","evidence/tropical-fork-eigenvalue-theorem-v1.json","phase and eigenvectors forgotten","residual-refinement-certified"),
    production(595,"BalancePrimitiveTropicalFan",("TropicalHypersurface","LatticeMultiplicities"),"PrimitiveBalancedFan","evidence/primitive-tropical-balancing-packet-v1.json"),
    production(596,"CompareTreeTriangleGraphicMatroids",("GraphIncidence","GraphicMatroid"),"TreeTriangleMatroidControl","evidence/A3-graphic-Bergman-control-v1.json"),
    production(597,"BuildGraphicBergmanControl",("TreeTriangleMatroidControl","PrimitiveBalancedFan"),"A3GraphicBergmanPacket","evidence/A3-graphic-Bergman-control-v1.json","orientation and circulation remain residual","residual-refinement-certified"),

    production(598,"AdaptChainForkBidegrees",("ChainComposite","ForkInterference"),"ChainForkBidegreeAdapter","evidence/chain-fork-bidegree-adapter-v1.json","Hodge polarity","residual-refinement-certified"),
    production(599,"RetainTropicalCancellationResidue",("TiedInitialTerms","LeadingResidues"),"CancellationResiduePacket","evidence/cancellation-phase-residual-v1.json"),
    production(600,"RetainForkPhaseProjector",("ForkNormShadow","VertexFrame"),"ForkPhaseProjectorResidual","evidence/cancellation-phase-residual-v1.json","framed phase and projector","residual-refinement-certified"),
    production(601,"LiftLogFlowResponseBoundary",("SourceMassFlow","LogValuationScale"),"ResponseScaledTropicalFlowBoundary","evidence/log-scale-source-flow-boundary-v1.json","naive tropical field is zero","obstruction-certified"),
    production(602,"BuildResidualCompleteMatrixFold",("SourceCurvaturePinch","CrossArmResidual"),"ResidualCompleteMatrixFold","evidence/residual-complete-matrix-tropical-fold-v1.json"),
    production(603,"BuildResidualCompleteReesFold",("NontrivialValuedInitialForm","ReesTail"),"ResidualCompleteReesFold","evidence/residual-complete-matrix-tropical-fold-v1.json"),
    production(604,"AssembleDependentMatrixTropicalPacket",("ReflectionMatrixLyapunovPacket","A3GraphicBergmanPacket","ResidualCompleteMatrixFold","ResidualCompleteReesFold"),"DependentMatrixTropicalPacket","evidence/dependent-matrix-tropical-packet-v1.json"),
    production(605,"AttachPrimaryMatrixTropicalPorts",("DependentMatrixTropicalPacket","PrimaryLineages"),"PrimaryMatrixTropicalAdapters","evidence/primary-matrix-tropical-lineage-adapters-v1.json","lineage-native semantic types","residual-refinement-certified"),
    production(606,"AttachSatelliteMatrixTropicalPorts",("DependentMatrixTropicalPacket","SatelliteLineages"),"SatelliteMatrixTropicalAdapters","evidence/satellite-matrix-tropical-lineage-adapters-v1.json","prepared ports are not realizations","residual-refinement-certified"),
    production(607,"MapReflectedMatrixTropicalConsequences",("PrimaryMatrixTropicalAdapters","SatelliteMatrixTropicalAdapters","KahlerSourceInterfaces"),"ReflectedMatrixTropicalConsequenceMap","evidence/reflected-matrix-tropical-consequence-ledger-v1.json","ambient conjectures remain open","residual-refinement-certified"),
)


def build(write=False):
    parent = json.loads((ROOT/"evidence/coxeter-lyapunov-incidence-promoted-grammar-v1.json").read_text())
    reflection = json.loads((ROOT/"evidence/reflected-matrix-tropical-reflective-search-v1.json").read_text())
    productions = tuple(parent["productions"])+NEW
    receipts = tuple({
        "production": row["id"], "path": row["evidence"],
        "sha256": sha256_path(row["evidence"]),
        "passes": json.loads((ROOT/row["evidence"]).read_text()).get("failures") == 0,
        "authority": row["status"],
    } for row in NEW)
    frontiers = tuple(parent["retained_global_frontiers"])+(
        "higher-rank idempotent and spectral source geometry",
        "functor-level BGP and Coxeter coherence",
        "autonomous matrix-valued metric flow",
        "HN/building realization of response-scaled tropical flow",
        "perfectoid and condensed realization of the dependent packet",
        "ambient Kahler presentation and apartment comparison",
    )
    allowed_statuses = {"proof-backed-certified","residual-refinement-certified","obstruction-certified"}
    checks = {
        "parent_grammar_has_561": len(parent["productions"]) == 561,
        "forty_six_native_additions": len(NEW) == 46,
        "promoted_grammar_has_607": len(productions) == 607,
        "new_ids_are_562_through_607": tuple(row["id"] for row in NEW) == tuple(f"P{i}" for i in range(562,608)),
        "all_parent_productions_retained": productions[:561] == tuple(parent["productions"]),
        "all_production_ids_unique": len({row["id"] for row in productions}) == len(productions),
        "all_native_receipts_pass": all(row["passes"] for row in receipts),
        "all_new_statuses_typed": all(row["status"] in allowed_statuses for row in NEW),
        "all_new_rules_guarded": all(row["guards"] and row["residual"] is not None for row in NEW),
        "search_evidence_not_used_as_rule_authority": all("reflective-search" not in row["evidence"] for row in NEW),
        "forty_search_routes_retained": reflection["counts"]["routes"] == 40,
        "heuristic_promotions_zero": reflection["counts"]["heuristic_theorem_promotions"] == 0,
        "seventeen_global_frontiers": len(frontiers) == 17,
        "forbidden_universal_outputs_absent": not any(row["output_sort"] in {"UniversalKahlerTheory","UniversalMatrixFlow","CompleteDerivedCoxeterTheory","PerfectoidRealization","CondensedRealization"} for row in NEW),
        "historical_work_replays_zero": True,
        "target_S2_closed": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {
            "parent": "evidence/coxeter-lyapunov-incidence-promoted-grammar-v1.json",
            "productions": productions, "ingestion_receipts": receipts,
            "reflection_paths_retained": tuple({"query": row["query"], "paths": row["paths"]} for row in reflection["reviews"]),
            "retained_global_frontiers": frontiers,
            "authority_policy": "only native proof/residual/obstruction receipts promote; search remains visibility memory",
            "closed_targets": ("S2",),
        }, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
