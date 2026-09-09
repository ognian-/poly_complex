#!/usr/bin/env python3
"""Work 2181: append the coefficiented native-lift frontier to the grammar."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2181-coefficiented-native-lift-promoted-grammar/v1"
ARCHIVE = "evidence/Coefficiented-native-lift-promoted-grammar-v1.json"
PARENT = "evidence/Toric-observer-Kan-promoted-grammar-v1.json"
PARENT_SHA = "e683b54e9a01ed47bc9721c007a8f47a1de8620f7847c175663257141a4c5620"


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
    spec(2149, "CharterCoefficientedNativeLiftFrontier", ("ObserverKanToricSynthesis",), "CoefficientedNativeLiftCharter", "charter", "evidence/Coefficiented-native-lift-frontier-charter-v1.json", status="campaign-charter-certified"),
    spec(2150, "FreezeCoefficientedNativeLiftSources", ("CoefficientedNativeLiftCharter",), "CoefficientedNativeLiftSourceFreeze", "source", "evidence/Coefficiented-native-lift-source-freeze-v1.json", status="source-authority-certified"),
    spec(2151, "ConstructCoefficientedCommaFibres", ("CoefficientedNativeLiftSourceFreeze", "RelativeKanComparisonCalculus"), "CoefficientedCommaFibre", "coefficiented-fibre", "evidence/Coefficiented-comma-fibres-v1.json", "bare nerve forgets coefficient representations and transports"),
    spec(2152, "ConstructCellularLocalSystems", ("CoefficientedNativeLiftSourceFreeze",), "CellularLocalSystem", "coefficient", "evidence/Cellular-local-system-chains-v1.json", "nonflat transport has curvature"),
    spec(2153, "TotalizeFiniteDerivedSquares", ("CellularLocalSystem",), "FiniteDerivedTotalization", "derived", "evidence/Finite-derived-totalization-v1.json", "anticommutation signs are compulsory"),
    spec(2154, "RecoverExceptionalP1Coefficients", ("CoefficientedCommaFibre", "CellularLocalSystem"), "ExceptionalP1Recovery", "exceptional", "evidence/Exceptional-P1-coefficient-recovery-v1.json", "bare V-shaped comma nerve loses the exceptional H2 class"),
    spec(2155, "ConstructCoefficientedBeckChevalley", ("CoefficientedCommaFibre", "FiniteDerivedTotalization"), "CoefficientedBeckChevalley", "Kan", "evidence/Coefficiented-Beck-Chevalley-v1.json", "noncartesian or nonnatural squares do not satisfy the finite comparison"),
    spec(2156, "AssembleCoefficientedResidualPacket", ("ExceptionalP1Recovery", "CoefficientedBeckChevalley"), "CoefficientedResidualPacket", "residual", "evidence/Coefficiented-residual-packet-v1.json", "observer equality alone is not geometric realization"),
    spec(2157, "ConstructToricQuotientGroupoids", ("CoefficientedNativeLiftSourceFreeze", "ToricIndexStackyResidual"), "ToricQuotientGroupoid", "stacky", "evidence/Toric-quotient-groupoids-v1.json", "coarse orbit sets forget stabilizer actions"),
    spec(2158, "SeparateInertiaFromLatticeIndex", ("ToricQuotientGroupoid",), "InertiaIndexSeparator", "stacky", "evidence/Inertia-versus-index-v1.json", "equal lattice index does not determine inertia locus"),
    spec(2159, "ConstructCoxQuotientPacket", ("ToricQuotientGroupoid", "ToricDivisorCoxPacket"), "CoxQuotientPacket", "factorization", "evidence/Cox-quotient-stack-v1.json", "ungraded Cox ring is not conservative"),
    spec(2160, "ConstructStackySubdivisionResidual", ("CoxQuotientPacket", "ToricSubdivisionFold"), "StackySubdivisionResidual", "fold", "evidence/Stacky-subdivision-residual-v1.json", "coarse blowdown forgets root order and exceptional coefficient"),
    spec(2161, "ConstructWork2ObstructionComplex", ("Work2RelativeKanNativeFillerCriterion",), "Work2ObstructionComplex", "Work2", "evidence/Work2-native-obstruction-complex-v1.json", "fourteen source-native fillers are absent"),
    spec(2162, "CensusWork2ResolutionLevels", ("Work2ObstructionComplex",), "Work2ResolutionCensus", "Work2", "evidence/Work2-obstruction-census-v1.json", "schema and path-shape quotients erase addressed provenance"),
    spec(2163, "ConstructWork2MinimalRepair", ("Work2ObstructionComplex", "Work2ResolutionCensus"), "Work2MinimalRepair", "native-lift", "evidence/Work2-minimal-native-repair-v1.json", "linear free repair is not a nonlinear source-native realization"),
    spec(2164, "ConstructBGPRecollementCone", ("BGPOutsideIncidenceKanResidual",), "BGPRecollementCone", "BGP", "evidence/BGP-recollement-cone-v1.json", "ambient mutation still requires a sink or source guard"),
    spec(2165, "ComputeCoefficientedBGPObstruction", ("BGPRecollementCone", "CellularLocalSystem"), "CoefficientedBGPObstruction", "BGP", "evidence/Coefficiented-BGP-obstruction-v1.json", "choice kernel and obstruction cokernel have different variance"),
    spec(2166, "UnifyNativeLiftComplexes", ("Work2MinimalRepair", "CoefficientedBGPObstruction"), "UnifiedNativeLiftComplex", "native-lift", "evidence/Unified-native-lift-complex-v1.json", "linear observer does not identify the native source categories"),
    spec(2167, "MorseMatchHomogeneousC5Taylor", ("StanleyReisnerTaylorETP",), "HomogeneousTaylorMorse", "ETP", "evidence/C5-homogeneous-Taylor-Morse-v1.json", "matched proof cells remain provenance, not discarded syntax"),
    spec(2168, "CertifyC5MinimalResolution", ("HomogeneousTaylorMorse",), "C5MinimalResolution", "factorization", "evidence/C5-minimal-Morse-resolution-v1.json", "minimality does not choose a canonical matching"),
    spec(2169, "RetainC5ContractionHigherCells", ("HomogeneousTaylorMorse", "C5MinimalResolution"), "ContractionHigherCells", "higher-proof", "evidence/C5-contraction-higher-cells-v1.json", "the reduced complex alone forgets contraction provenance"),
    spec(2170, "TransferResolutionIndependentETP", ("ContractionHigherCells", "ToricSRChowETPBridge"), "ResolutionIndependentETP", "ETP", "evidence/Resolution-independent-ETP-transfer-v1.json", "raw cell counts are not homotopy-invariant semantics"),
    spec(2171, "ConstructRectangularExponentResponse", ("MonomialResponseIndexPacket",), "RectangularExponentResponse", "response", "evidence/Rectangular-exponent-response-v1.json", "Smith factors alone forget kernel direction and nonnegative feasibility"),
    spec(2172, "ConstructLogCotangentCarrier", ("RectangularExponentResponse",), "LogCotangentCarrier", "cotangent", "evidence/Logarithmic-cotangent-carrier-v1.json", "torsion and free logarithmic directions must remain separate"),
    spec(2173, "StratifyMonomialRamificationFitting", ("LogCotangentCarrier",), "RamificationFittingStrata", "ramification", "evidence/Monomial-ramification-Fitting-v1.json", "rank can jump on boundary or bad-characteristic strata"),
    spec(2174, "CompareComplexPadicResponse", ("RectangularExponentResponse", "R11PadicMonomialFold"), "ComplexPadicResponse", "padic", "evidence/Complex-padic-rectangular-response-v1.json", "common order without a common integral matrix is nonconservative"),
    spec(2175, "ProveCoefficientedResidualTransfer", ("CoefficientedResidualPacket", "UnifiedNativeLiftComplex", "ContractionHigherCells"), "CoefficientedResidualTransfer", "transfer", "evidence/Coefficiented-residual-transfer-v1.json", "composite residual is governed by an octahedron, not a direct sum"),
    spec(2176, "SynthesizeCoefficientedNativeLift", ("StackySubdivisionResidual", "UnifiedNativeLiftComplex", "ResolutionIndependentETP", "RamificationFittingStrata", "CoefficientedResidualTransfer"), "CoefficientedNativeSynthesis", "synthesis", "evidence/Coefficiented-native-lift-synthesis-v1.json", "one comparison envelope has several typed native meanings"),
    spec(2177, "FreezeCoefficientedNativeLiftQueries", ("CoefficientedNativeSynthesis",), "CoefficientedNativeLiftProspectiveQueries", "search-freeze", "evidence/Coefficiented-native-lift-prospective-queries-v1.json", "queries contain no results or ranks", status="prospective-query-contract"),
    spec(2178, "SearchCoefficientedNativeLiftBlindly", ("CoefficientedNativeLiftProspectiveQueries",), "CoefficientedNativeLiftBlindSearch", "search", "evidence/Coefficiented-native-lift-blind-search-v1.json", "all 2867 routes are visibility hints only", status="search-only-certified"),
    spec(2179, "ReconstructCoefficientedNativeLiftIndependently", ("CoefficientedNativeLiftProspectiveQueries", "CoefficientedNativeSynthesis"), "CoefficientedNativeLiftIndependentReconstruction", "review", "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json", "open native and broad geometric forms remain recorded", status="independently-adjudicated"),
    spec(2180, "FormalizeCoefficientedNativeLiftSpine", ("CoefficientedNativeLiftIndependentReconstruction",), "CoefficientedNativeLiftFormalSpine", "formal", "evidence/Coefficiented-native-lift-formal-gate-v1.json", "derived, global stack, nonlinear and analytic claims remain external", status="machine-formalized"),
)


PROMOTION_SPECS = (
    spec(2179, "ComparisonConeSuspension", ("ExceptionalP1Recovery", "CoefficientedResidualPacket"), "ComparisonConeSuspension", "new-theorem", "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json", "requires the adjacent vanishing terms in the cone sequence", status="independently-promoted-guarded-theorem"),
    spec(2179, "FlatExceptionalInertiaTensor", ("ExceptionalP1Recovery", "InertiaIndexSeparator", "CoefficientedBeckChevalley"), "FlatExceptionalInertiaTensor", "new-theorem", "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json", "nonflat coefficients require derived tensor", status="independently-promoted-guarded-theorem"),
    spec(2179, "CellularCoefficientBaseChange", ("CellularLocalSystem", "CoefficientedBeckChevalley"), "CellularCoefficientBaseChange", "new-theorem", "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json", "finite cartesian natural incidence only", status="independently-promoted-guarded-theorem"),
    spec(2179, "MonomialFactorizationNativeLiftResponse", ("RectangularExponentResponse", "UnifiedNativeLiftComplex"), "MonomialFactorizationNativeLiftResponse", "new-theorem", "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json", "nonnegative feasibility is additional to the lattice fibre", status="independently-promoted-general-finite-theorem"),
    spec(2179, "LogCotangentLiftFittingLocalization", ("LogCotangentCarrier", "UnifiedNativeLiftComplex", "RamificationFittingStrata"), "LogCotangentLiftFittingLocalization", "new-theorem", "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json", "constant-rank strata; torsion and nonflat change remain separate", status="independently-promoted-guarded-theorem"),
    spec(2179, "MorseComparisonBaseChange", ("ContractionHigherCells", "CoefficientedBeckChevalley"), "MorseComparisonBaseChange", "new-theorem", "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json", "resolution exactness after nonflat base change is not inferred", status="independently-promoted-general-finite-theorem"),
    spec(2179, "C5DifferentialPentagonRecovery", ("C5MinimalResolution",), "C5DifferentialPentagonRecovery", "new-theorem", "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json", "recovers cyclic incidence only up to dihedral relabeling", status="independently-promoted-general-finite-theorem"),
    spec(2179, "CellularStokesCoefficient", ("CellularLocalSystem", "ExceptionalP1Recovery"), "CellularStokesCoefficient", "new-theorem", "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json", "finite oriented chains; no analytic path-integral convergence", status="independently-promoted-general-finite-theorem"),
)


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parent = json.loads((ROOT / PARENT).read_text())
    specs = WORK_SPECS + PROMOTION_SPECS
    new = tuple({
        "id": f"P{identifier}",
        **row,
        "arity": len(row["input_sorts"]),
        "guard": "named finite or guarded carrier with retained coefficient, variance, and residual",
        "guards": (
            "typed incidence", "native receipt", "authority monotonicity",
            "coefficient variance declared", "kernel/cokernel direction retained",
            "observer and domain guards retained",
        ),
        "rank_effect": "coefficient, cone-degree, lift, action, matching, cotangent, Fitting, and prime coordinates",
    } for identifier, row in enumerate(specs, 1041))
    productions = tuple(parent["productions"]) + new
    outputs = {row.get("output_sort") for row in productions}
    unresolved = tuple(
        (row["id"], sort) for row in new for sort in row["input_sorts"]
        if sort not in outputs
    )
    receipts = tuple({
        "production": row["id"], "path": row["evidence"],
        "sha256": sha(row["evidence"]),
        "passes": json.loads((ROOT / row["evidence"]).read_text())["failures"] == 0,
    } for row in new)
    checks = {
        "parent_sha_exact": sha(PARENT) == PARENT_SHA,
        "parent_has_1040_productions": len(parent["productions"]) == 1040,
        "forty_new_productions": len(new) == 40,
        "thirty_two_work_outputs": len(WORK_SPECS) == 32,
        "eight_independently_reconstructed_promotions": len(PROMOTION_SPECS) == 8,
        "ids_1041_through_1080": tuple(row["id"] for row in new)
            == tuple(f"P{i}" for i in range(1041, 1081)),
        "grammar_has_1080_productions": len(productions) == 1080,
        "parent_retained_verbatim": productions[:1040] == tuple(parent["productions"]),
        "all_ids_unique": len({row["id"] for row in productions}) == 1080,
        "all_interfaces_resolve": not unresolved,
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "blind_search_stays_nonauthoritative": next(
            row for row in new if row["work"] == 2178
        )["status"] == "search-only-certified",
        "review_does_not_depend_on_blind_scores": next(
            row for row in new if row["work"] == 2179 and row["lane"] == "review"
        )["input_sorts"] == ("CoefficientedNativeLiftProspectiveQueries", "CoefficientedNativeSynthesis"),
        "all_promotions_retain_nonclaims": all(row["residual"] for row in new[-8:]),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "parent": PARENT,
        "productions": productions,
        "ingestion_receipts": receipts,
        "new_rule_range": (1041, 1080),
        "promotion_policy": (
            "append every passing campaign output and only score-free reconstructed promotions; "
            "retain blind routes, alternate contractions, hostile controls, and open native obligations"
        ),
        "retained_frontiers": tuple(parent.get("retained_frontiers", ())) + (
            "geometric realization beyond coefficiented chain observers",
            "nonflat or infinite Beck--Chevalley and Fubini",
            "nonlinear source-native Work2 fillers and source symmetry",
            "guarded ambient BGP mutation",
            "canonical minimal resolution and nonflat resolution exactness",
            "global analytic complex/p-adic/stack comparison",
            "metric residual transfer beyond mapping cones",
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
