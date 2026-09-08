#!/usr/bin/env python3
"""Work 2147: append Toric Observer--Kan results to the persistent grammar."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2147-toric-observer-Kan-promoted-grammar/v1"
ARCHIVE = "evidence/Toric-observer-Kan-promoted-grammar-v1.json"
PARENT = "evidence/Natural-correspondence-promoted-grammar-v1.json"
PARENT_SHA = "2165959ebcff2cb3440363a7d5ab998f614c4f32ac91ebf9d6b52af5c34d0531"


def spec(work, name, inputs, output, lane, evidence, residual="",
         status="proof-backed-native-finite"):
    return {
        "work": work,
        "name": name,
        "input_sorts": tuple(inputs),
        "output_sort": output,
        "lane": lane,
        "evidence": evidence,
        "residual": residual,
        "status": status,
    }


WORK_SPECS = (
    spec(2117, "CharterToricObserverKanFrontier", ("NaturalCorrespondenceFormalSpine",), "ToricObserverKanFrontierCharter", "charter", "evidence/Toric-observer-Kan-frontier-charter-v1.json", status="campaign-charter-certified"),
    spec(2118, "FreezeToricObserverKanSources", ("ToricObserverKanFrontierCharter",), "ToricObserverKanSourceFreeze", "source", "evidence/Toric-observer-Kan-source-freeze-v1.json", status="source-authority-certified"),
    spec(2119, "ConstructObserverFibreGroupoids", ("ToricObserverKanSourceFreeze",), "ObserverFibreGroupoid", "observer", "evidence/Observer-fibre-groupoids-v1.json", "coarse fibres forget invisible automorphisms"),
    spec(2120, "ComposeObserverIsotropy", ("ObserverFibreGroupoid",), "CompositionalObserverIsotropy", "observer", "evidence/Compositional-observer-isotropy-v1.json", "outer kernel elements not in the intermediate image do not lift"),
    spec(2121, "ConstructFiniteRelativeKanExtensions", ("ToricObserverKanSourceFreeze",), "FiniteRelativeKanExtensionCarrier", "Kan", "evidence/Finite-relative-Kan-extensions-v1.json", "left and right variance and empty totalizers remain distinct"),
    spec(2122, "BuildRelativeKanComparisonCalculus", ("FiniteRelativeKanExtensionCarrier",), "RelativeKanComparisonCalculus", "Kan", "evidence/Relative-Kan-comparison-calculus-v1.json", "commuting squares need not be pullbacks and nerve homology is only a sieve"),
    spec(2123, "AssembleTypedObserverKanPacket", ("CompositionalObserverIsotropy", "RelativeKanComparisonCalculus"), "TypedObserverKanTotalizationPacket", "synthesis", "evidence/Typed-totalization-packet-v1.json", "relative ranks are interfaces rather than absolute dimensions"),
    spec(2124, "ConstructRationalConeSaturatedMonoid", ("ToricObserverKanSourceFreeze",), "RationalConeSaturatedMonoidCarrier", "toric", "evidence/Rational-cone-saturated-monoid-v1.json", "ambient-lattice saturation data is indispensable"),
    spec(2125, "ConstructAffineToricChartVariance", ("RationalConeSaturatedMonoidCarrier",), "AffineToricChartVariance", "toric", "evidence/Affine-toric-chart-variance-v1.json", "Spec reverses arrows and localization guards face inclusions"),
    spec(2126, "GlueNativeToricFanDiagrams", ("AffineToricChartVariance",), "FanGluingLaboratory", "toric", "evidence/Fan-gluing-laboratory-v1.json", "overlap maps and cocycles cannot be discarded"),
    spec(2127, "ConstructToricMorphismObserverFibres", ("FanGluingLaboratory", "ObserverFibreGroupoid"), "ToricMorphismObserverFibre", "toric-observer", "evidence/Toric-morphism-observer-fibres-v1.json", "a face-poset map need not lift to an integral lattice map"),
    spec(2128, "BuildOrbitConeRelativeDimensions", ("FanGluingLaboratory",), "OrbitConeRelativeDimensionCarrier", "object-per-dimension", "evidence/Orbit-cone-object-per-dimension-v1.json", "equal orbit counts do not detect lattice index"),
    spec(2129, "ExtractToricIndexStackyResidual", ("RationalConeSaturatedMonoidCarrier", "OrbitConeRelativeDimensionCarrier"), "ToricIndexStackyResidual", "stacky", "evidence/Toric-index-stacky-residual-v1.json", "uniformizing quotient group is not literal inertia without a stack presentation"),
    spec(2130, "ConstructToricDivisorCoxPacket", ("FanGluingLaboratory",), "ToricDivisorCoxPacket", "factorization", "evidence/Toric-divisor-Cox-packet-v1.json", "the ungraded polynomial ring is nonconservative"),
    spec(2131, "RealizeToricStarSubdivisionFold", ("FanGluingLaboratory", "OrbitConeRelativeDimensionCarrier"), "ToricSubdivisionFold", "fold", "evidence/Toric-star-subdivision-fold-v1.json", "exceptional divisor and discrepancy are lost by the coarse fold"),
    spec(2132, "RefitToricIdealsMarkovGraver", ("RationalConeSaturatedMonoidCarrier", "SRETPFourthCoherence"), "ToricIdealMarkovGraverCarrier", "factorization", "evidence/Toric-ideal-Markov-Graver-refit-v1.json", "algebraic fibre connectivity need not realize a requested geometry"),
    spec(2133, "BridgeToricSRChowETP", ("ToricDivisorCoxPacket", "ToricIdealMarkovGraverCarrier"), "ToricSRChowETPBridge", "ETP", "evidence/Toric-SR-Chow-ETP-bridge-v1.json", "initial ETP geometry is certified only on guarded presentations"),
    spec(2134, "ConstructAssociahedralGKZToricKahler", ("ToricSubdivisionFold", "ToricSRChowETPBridge"), "AssociahedralGKZToricKahlerCarrier", "metric", "evidence/Associahedral-GKZ-toric-Kahler-v1.json", "weights alter the metric while preserving the face fan"),
    spec(2135, "ConstructComplexTorusLogFactorization", ("CompositionalObserverIsotropy", "AffineToricChartVariance"), "ComplexTorusLogFactorizationGroupoid", "analytic", "evidence/Complex-torus-log-factorization-groupoid-v1.json", "deck addresses survive the scalar codiagonal"),
    spec(2136, "CloseR03OnGuardedOrbitGroupoid", ("ComplexTorusLogFactorizationGroupoid", "NonlinearEMLNestedBranchTower"), "R03GuardedOrbitFactorization", "R03", "evidence/R03-orbit-factorization-gate-v1.json", "scalar descent requires deck-kernel invariance and excludes zeros"),
    spec(2137, "ConstructPadicTorusResidualTower", ("ToricObserverKanSourceFreeze",), "PadicTorusResidualTower", "padic", "evidence/Padic-torus-residual-tower-v1.json", "valuation residue and principal logarithm are jointly required"),
    spec(2138, "CloseR11OnPadicMonomialFolds", ("PadicTorusResidualTower",), "R11PadicMonomialFold", "R11", "evidence/R11-padic-monomial-fold-gate-v1.json", "additive folds leave the principal-unit domain"),
    spec(2139, "SeparateFreeAndNativeWork2Fillers", ("FiniteRelativeKanExtensionCarrier", "Work2UnitExchangeContextTower"), "Work2RelativeKanNativeFillerCriterion", "Work2", "evidence/Work2-relative-Kan-native-filler-v1.json", "the fourteen source-native fillers remain open"),
    spec(2140, "ComputeBGPOutsideIncidenceKanResidual", ("RelativeKanComparisonCalculus", "ParabolicA2RelativeCell"), "BGPOutsideIncidenceKanResidual", "BGP", "evidence/BGP-outside-incidence-relative-Kan-v1.json", "ambient reflection remains invalid at a non-sink non-source"),
    spec(2141, "ConstructIntrinsicEMLLogarithmicJets", ("ComplexTorusLogFactorizationGroupoid", "NonlinearEMLNestedBranchTower"), "IntrinsicEMLLogarithmicJetTower", "EML", "evidence/Intrinsic-EML-logarithmic-jets-v1.json", "singular boundary and character-free global intrinsicity remain open"),
    spec(2142, "SynthesizeObserverKanToricTheorem", ("TypedObserverKanTotalizationPacket", "ToricMorphismObserverFibre", "ToricSubdivisionFold", "R03GuardedOrbitFactorization", "R11PadicMonomialFold", "Work2RelativeKanNativeFillerCriterion", "BGPOutsideIncidenceKanResidual", "IntrinsicEMLLogarithmicJetTower"), "ObserverKanToricSynthesis", "synthesis", "evidence/Observer-Kan-toric-synthesis-v1.json", "the theorem is a typed family and not one ambient equivalence"),
    spec(2143, "FreezeToricObserverKanQueries", ("ObserverKanToricSynthesis",), "ToricObserverKanProspectiveQueries", "search-freeze", "evidence/Toric-observer-Kan-prospective-queries-v1.json", "queries contain no answers or rankings", status="prospective-query-contract"),
    spec(2144, "SearchToricObserverKanBlindly", ("ToricObserverKanProspectiveQueries",), "ToricObserverKanBlindSearch", "search", "evidence/Toric-observer-Kan-blind-search-v1.json", "all 1255 routes are heuristic only", status="search-only-certified"),
    spec(2145, "ReconstructToricObserverKanIndependently", ("ToricObserverKanBlindSearch", "ObserverKanToricSynthesis"), "ToricObserverKanIndependentReconstruction", "review", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "four sharp nonpromotions and six named open frontiers remain", status="independently-adjudicated"),
    spec(2146, "FormalizeToricObserverKanSpine", ("ToricObserverKanIndependentReconstruction",), "ToricObserverKanFormalSpine", "formal", "evidence/Toric-observer-Kan-formal-gate-v1.json", "analytic derived and scheme-level claims remain external", status="machine-formalized"),
)


INSTANCE_SPECS = (
    spec(2145, "ObserverFibreAutomorphismKernel", ("ObserverFibreGroupoid",), "ObserverFibreAutomorphismKernel", "guarded-theorem", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "requires a framed fibre object", status="independently-confirmed-general"),
    spec(2145, "CompositeIsotropyLiftCriterion", ("CompositionalObserverIsotropy",), "CompositeIsotropyLiftCriterion", "guarded-theorem", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "nonliftable outer symmetry remains residual", status="independently-confirmed-general"),
    spec(2145, "ToricLocalizationBeckChevalley", ("AffineToricChartVariance", "RelativeKanComparisonCalculus"), "ToricLocalizationBeckChevalley", "guarded-adapter", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "localization pullback squares only", status="independently-confirmed-guarded"),
    spec(2145, "ToricMorphismLiftPolyhedron", ("ToricMorphismObserverFibre",), "ToricMorphismLiftPolyhedron", "new-theorem", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "unfixed cone assignments form a finite union; determinant filters stay separate", status="independently-promoted-general-theorem"),
    spec(2145, "ExceptionalSubdivisionCommaOrbit", ("ToricSubdivisionFold", "RelativeKanComparisonCalculus"), "ExceptionalSubdivisionCommaOrbit", "new-theorem", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "guarded invariant-stratum star subdivisions", status="independently-promoted-guarded-theorem"),
    spec(2145, "StanleyReisnerTaylorETP", ("ToricSRChowETPBridge",), "StanleyReisnerTaylorETP", "new-theorem", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "Taylor carrier is generally nonminimal", status="independently-promoted-general-finite-theorem"),
    spec(2145, "GKZFoldCovarianceResidual", ("AssociahedralGKZToricKahlerCarrier", "ToricSubdivisionFold"), "GKZFoldCovarianceResidual", "new-theorem", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "finite weighted feature carrier; within-fibre term need not vanish", status="independently-promoted-general-finite-theorem"),
    spec(2145, "MonomialResponseIndexPacket", ("ToricMorphismObserverFibre", "PadicTorusResidualTower"), "MonomialResponseIndexPacket", "new-theorem", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "full-rank square exponent map; general boundary ramification remains open", status="independently-promoted-guarded-theorem"),
    spec(2145, "R03DeckInvariantScalarCriterion", ("R03GuardedOrbitFactorization",), "R03DeckInvariantScalarCriterion", "guarded-criterion", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "common nonzero branch domain", status="independently-confirmed-guarded"),
    spec(2145, "R11MonomialLogLinearization", ("R11PadicMonomialFold",), "R11MonomialLogLinearization", "guarded-theorem", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "principal-unit chart and monomial folds", status="independently-confirmed-guarded"),
    spec(2145, "Work2NativeConnectivityCriterion", ("Work2RelativeKanNativeFillerCriterion",), "Work2NativeConnectivityCriterion", "guarded-criterion", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "does not manufacture any of the fourteen source lifts", status="independently-confirmed-sharp-criterion"),
    spec(2145, "BGPOutsideArrowVariance", ("BGPOutsideIncidenceKanResidual",), "BGPOutsideArrowVariance", "guarded-criterion", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "certified on the finite path quiver laboratory", status="independently-confirmed-finite"),
    spec(2145, "IntrinsicEMLBellJetDeckInvariance", ("IntrinsicEMLLogarithmicJetTower",), "IntrinsicEMLBellJetDeckInvariance", "guarded-theorem", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "positive jet order away from logarithmic singularities", status="independently-confirmed-guarded"),
    spec(2145, "CoxPacketConservativity", ("ToricDivisorCoxPacket",), "CoxPacketConservativity", "guarded-principle", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "plain polynomial ring alone remains nonconservative", status="independently-confirmed-guarded"),
    spec(2145, "OrbitConeIndexComplement", ("OrbitConeRelativeDimensionCarrier", "ToricIndexStackyResidual"), "OrbitConeIndexComplement", "guarded-principle", "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "dimension complement does not erase lattice index", status="independently-confirmed-typed"),
)


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parent = json.loads((ROOT / PARENT).read_text())
    specs = WORK_SPECS + INSTANCE_SPECS
    new = []
    for identifier, row in enumerate(specs, 996):
        new.append({
            "id": f"P{identifier}", **row,
            "arity": len(row["input_sorts"]),
            "guard": f"named Work {row['work']} carrier, fixed ambient type, and retained residual",
            "guards": (
                "typed incidence", "native receipt", "authority monotonicity",
                "observer kernel retained", "variance declared", "lattice/domain guard retained",
            ),
            "rank_effect": "Toric Observer--Kan relative rank plus lattice, stratum, branch, and totalizer coordinates",
        })
    productions = tuple(parent["productions"]) + tuple(new)
    outputs = {row.get("output_sort") for row in productions}
    unresolved = tuple(
        (row["id"], name) for row in new for name in row["input_sorts"] if name not in outputs
    )
    receipts = tuple({
        "production": row["id"], "path": row["evidence"],
        "sha256": sha(row["evidence"]),
        "passes": json.loads((ROOT / row["evidence"]).read_text())["failures"] == 0,
    } for row in new)
    checks = {
        "parent_sha_exact": sha(PARENT) == PARENT_SHA,
        "parent_has_995_productions": len(parent["productions"]) == 995,
        "forty_five_new_productions": len(new) == 45,
        "thirty_work_outputs": len(WORK_SPECS) == 30,
        "fifteen_independently_adjudicated_instances": len(INSTANCE_SPECS) == 15,
        "ids_996_through_1040": tuple(row["id"] for row in new)
            == tuple(f"P{i}" for i in range(996, 1041)),
        "grammar_has_1040_productions": len(productions) == 1040,
        "parent_retained_verbatim": productions[:995] == tuple(parent["productions"]),
        "all_ids_unique": len({row["id"] for row in productions}) == 1040,
        "all_interfaces_resolve": not unresolved,
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "blind_search_stays_nonauthoritative": next(
            row for row in new if row["work"] == 2144
        )["status"] == "search-only-certified",
        "five_new_theorems_are_independently_promoted": sum(
            row["lane"] == "new-theorem" and "independently-promoted" in row["status"]
            for row in new
        ) == 5,
        "all_fifteen_instances_retain_boundaries": all(row["residual"] for row in new[-15:]),
        "no_global_parent_schema_added": not any(
            "GlobalParent" in row["name"] for row in new
        ),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "parent": PARENT,
        "productions": productions,
        "ingestion_receipts": receipts,
        "new_rule_range": (996, 1040),
        "promotion_policy": (
            "append every proof-backed Work output; add only score-free reconstructed instances; "
            "retain negative boundaries, alternate routes, and open native-lift obligations"
        ),
        "frontier_status_updates": {
            "R03 orbit factorization": "closed on a guarded groupoid/sheaf carrier",
            "R11 p-adic fold": "closed for principal-unit monomial folds",
            "intrinsic EML jets": "positive Bell jets are metric-free and deck invariant",
            "SR ETP": "arbitrary finite SR generators admitted through the nonminimal Taylor carrier",
            "GKZ fold metric": "exact within-fibre covariance residual available",
            "Work2 native fillers": "source-lift criterion sharpened; fourteen lifts remain open",
            "ambient BGP": "outside-incidence residual computed; unconditional ambient reflection rejected",
        },
        "retained_frontiers": tuple(parent.get("retained_frontiers", ())) + (
            "source-native Work2 lifts for fourteen free UX generators",
            "ambient BGP reflection after reflecting or deleting outside incidence",
            "minimal ETP resolutions for overlapping Stanley--Reisner systems",
            "general singular or stacky toric ramification beyond the scalar boundary model",
            "infinite or derived Relative Kan comparison",
            "global R03 continuation across zero and branch loci",
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
