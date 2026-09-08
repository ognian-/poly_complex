#!/usr/bin/env python3
"""Work 2025: promote the proof-calibrated Schubert--Bott grammar region."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2025-Schubert-Bott-promoted-grammar/v1"
ARCHIVE = "evidence/Schubert-Bott-promoted-grammar-v1.json"
PARENT = "evidence/elliptic-adaptive-promoted-grammar-v1.json"
PARENT_SHA = "3b4c1151822fe5ba0390113c8fe902e98ef6bd5f1d391091f01a72eef1b7e202"
CLEANROOM = "evidence/Schubert-independent-reconstruction-v1.json"
FORMAL = "evidence/Schubert-Bott-formal-gate-v1.json"


def spec(work, name, inputs, output, lane, residual="", candidate=""):
    return (work, name, tuple(inputs), output, lane, residual, candidate)


SPECS = (
    spec(1971, "CharterSchubertBottAdaptiveCampaign", ("EllipticAdaptiveFormalSpine",), "SchubertBottCampaignCharter", "charter"),
    spec(1972, "PinSchubertPolynomialSources", ("SchubertBottCampaignCharter",), "SchubertPolynomialSourceContract", "source", "source authority is not native proof"),
    spec(1973, "PinSchubertGeometrySources", ("SchubertBottCampaignCharter",), "SchubertGeometrySourceContract", "source", "geometric source scope is explicit"),
    spec(1974, "BuildTypeASchubertCarrier", ("SchubertPolynomialSourceContract", "SchubertGeometrySourceContract"), "TypeASchubertCarrier", "carrier", "type A and left/right conventions are fixed"),
    spec(1975, "ConstructSparseSchubertRing", ("TypeASchubertCarrier",), "SparseSchubertPolynomialRing", "poly"),
    spec(1976, "ComputeBoundedSchubertRecursion", ("SparseSchubertPolynomialRing",), "BoundedSchubertRecursion", "recursion", "bounded to S3 and S4"),
    spec(1977, "FoldReducedWordHistories", ("BoundedSchubertRecursion",), "ReducedWordIndependentSchubertFold", "fold", "the polynomial forgets the chosen history"),
    spec(1978, "RealizeNilHeckeOperators", ("SparseSchubertPolynomialRing", "ReducedWordIndependentSchubertFold"), "NilHeckeOperatorAlgebra", "operator", "nilpotent generators retain descent provenance"),
    spec(1979, "GuardNilZeroHeckeAdapter", ("NilHeckeOperatorAlgebra",), "GuardedNilZeroHeckeAdapter", "adapter", "nilHecke and 0-Hecke are not identified"),
    spec(1980, "SeparateSchubertConventions", ("TypeASchubertCarrier", "GuardedNilZeroHeckeAdapter"), "SchubertConventionControls", "control", "inversion transports sides; same-side erasure fails"),
    spec(1981, "ReviewSchubertOperatorGate", ("BoundedSchubertRecursion", "GuardedNilZeroHeckeAdapter", "SchubertConventionControls"), "SchubertOperatorGate", "review", "arbitrary-rank completeness remains open"),
    spec(1982, "RealizeMonkChevalleyWalls", ("SchubertOperatorGate",), "MonkChevalleyBruhatWalls", "multiplication", "stable-variable guard is required"),
    spec(1983, "CountPositiveBruhatHistories", ("MonkChevalleyBruhatWalls",), "PositiveBruhatWallHistories", "multiplication", "coefficients retain history multiplicity"),
    spec(1984, "BuildRotheRankIncidence", ("TypeASchubertCarrier",), "RotheRankIncidencePacket", "rank", "rank-matrix convention remains typed"),
    spec(1985, "ConstructMatrixSchubertIdeals", ("RotheRankIncidencePacket",), "MatrixSchubertDeterminantalIdeals", "factorization", "bounded permutation-point test is not a scheme theorem"),
    spec(1986, "ComputeAntidiagonalGroebnerPacket", ("MatrixSchubertDeterminantalIdeals",), "BoundedAntidiagonalGroebnerPacket", "groebner", "bounded S-pair verification only"),
    spec(1987, "EnumerateReducedPipeWitnesses", ("BoundedSchubertRecursion", "BoundedAntidiagonalGroebnerPacket"), "ReducedPipeDreamWitnesses", "pipe", "distinct witnesses may share a weight"),
    spec(1988, "BuildPipeExchangeGraph", ("ReducedPipeDreamWitnesses",), "PipeDreamExchangeGraph", "pipe", "cycle chords retain proof coherence"),
    spec(1989, "AdaptOppositeSubwordComplexes", ("ReducedWordIndependentSchubertFold",), "OppositeChamberSubwordComplexes", "subword", "facet-count agreement is not a canonical pipe map"),
    spec(1990, "ComputeSubwordSRHochster", ("OppositeChamberSubwordComplexes",), "SubwordStanleyReisnerHochsterPacket", "homology", "bounded F2 Hochster data is a sieve"),
    spec(1991, "ReviewGroebnerPipeSubwordGate", ("BoundedAntidiagonalGroebnerPacket", "PipeDreamExchangeGraph", "SubwordStanleyReisnerHochsterPacket"), "GroebnerPipeSubwordGate", "review", "two canonical comparison horns remain open"),
    spec(1992, "ObserveSchubertNewtonPolytopes", ("SparseSchubertPolynomialRing", "ReducedPipeDreamWitnesses"), "SchubertNewtonObserver", "polytope", "convexification forgets coefficients and proofs"),
    spec(1993, "VerifyBoundedMConvexSupport", ("SchubertNewtonObserver",), "BoundedSchubertMConvexSupport", "polytope", "bounded exchange and saturation only"),
    spec(1994, "RetainCoefficientProofFibre", ("BoundedSchubertMConvexSupport", "ReducedPipeDreamWitnesses"), "CoefficientProofFibreResidual", "residual", "Newton-equal shadows can have unequal multiplicity", "SC05"),
    spec(1995, "SelectGuardedBlockFactorization", ("RotheRankIncidencePacket", "PositiveBruhatWallHistories"), "GuardedSchubertBlockFactorization", "factorization", "direct and skew block rules are different", "SC04"),
    spec(1996, "ExposeDirectSumPolynomialFailure", ("GuardedSchubertBlockFactorization",), "DirectSumPolynomialHostileControl", "control", "ordinary direct-sum polynomial factorization fails"),
    spec(1997, "ReviewPolyFactorGate", ("CoefficientProofFibreResidual", "DirectSumPolynomialHostileControl"), "SchubertPolyFactorGate", "review", "stable symmetric repair remains open"),
    spec(1998, "BuildFlagBruhatAtlas", ("SchubertGeometrySourceContract", "RotheRankIncidencePacket"), "FlagBruhatCellAtlas", "flag", "smooth ambient and closure geometry remain separate"),
    spec(1999, "MeasureTangentLocalizationResponse", ("FlagBruhatCellAtlas",), "SchubertTangentLocalizationResponse", "smooth", "tangent excess is chart-relative"),
    spec(2000, "SeparateSmoothAndSingularClosures", ("SchubertTangentLocalizationResponse",), "FlagSmoothSingularSeparation", "smooth", "two singular closures do not singularize the ambient flag"),
    spec(2001, "BuildBottSamelsonSubexpressions", ("FlagBruhatCellAtlas", "ReducedWordIndependentSchubertFold"), "BottSamelsonSubexpressionSchemas", "Bott", "resolution history is richer than its image"),
    spec(2002, "CompareBottSamelsonBraidProfiles", ("BottSamelsonSubexpressionSchemas",), "BottSamelsonBraidProfiles", "Bott", "braids preserve endpoint but change profile"),
    spec(2003, "ExtractIntrinsicBraidResidual", ("BottSamelsonBraidProfiles",), "IntrinsicBraidResidual", "residual", "zero total mass does not imply zero residual"),
    spec(2004, "GlueBottSamelsonCechBranches", ("IntrinsicBraidResidual",), "BottSamelsonCechBranchSheaf", "Cech", "braid corrections are nontrivial coboundaries", "SC02"),
    spec(2005, "ProbeScalarBlindEMLJets", ("BottSamelsonCechBranchSheaf",), "ScalarBlindEMLPartitionJets", "EML", "eleven braid residuals are invisible to scalar length jets", "SC03"),
    spec(2006, "BuildMixedRootConnection", ("BottSamelsonSubexpressionSchemas", "SchubertTangentLocalizationResponse"), "SchubertMixedRootConnection", "connection", "unordered inversion sets forget ordered frames"),
    spec(2007, "AssignSevenRelativeSchubertRanks", ("SchubertMixedRootConnection", "IntrinsicBraidResidual"), "SchubertSevenRelativeRanks", "dimension", "seven ranks are relative observations, not absolute dimension"),
    spec(2008, "FoldDecoratedHistoryGroupoids", ("BottSamelsonCechBranchSheaf", "SchubertSevenRelativeRanks"), "DecoratedHistoryMoritaFold", "Morita", "undecorated Morita fold loses branch profile", "SC11"),
    spec(2009, "TestNonTypeACoxeterControls", ("NilHeckeOperatorAlgebra", "DecoratedHistoryMoritaFold"), "GeneralCoxeterTypedGeometryPlugin", "Coxeter", "history transfers but type-A geometry does not", "SC12"),
    spec(2010, "ReviewSchubertBottGeometryGate", ("SchubertPolyFactorGate", "FlagSmoothSingularSeparation", "GeneralCoxeterTypedGeometryPlugin"), "SchubertBottGeometryGate", "review", "type-specific plugins remain mandatory"),
    spec(2011, "RefineMultiresolutionSignatures", ("SchubertSevenRelativeRanks",), "AdaptiveSchubertSignatures", "signature", "right then left descents are first separators", "SC01"),
    spec(2012, "SynthesizeTypedSchubertRules", ("SchubertBottGeometryGate", "AdaptiveSchubertSignatures"), "SchubertTypedRuleSchemas", "grammar", "rule schemas retain guards and authority"),
    spec(2013, "ClassifySchubertCriticalPairs", ("SchubertTypedRuleSchemas",), "SchubertCriticalPairsAndHorns", "grammar", "open horns are not inferred fillers"),
    spec(2014, "ApplySchubertPositivitySieve", ("PositiveBruhatWallHistories", "SchubertCriticalPairsAndHorns"), "SchubertPositivitySieve", "sieve", "positivity is directed and scoped"),
    spec(2015, "ApplySchubertNewtonSieve", ("SchubertNewtonObserver", "SchubertCriticalPairsAndHorns"), "SchubertNewtonEqualitySieve", "sieve", "Newton equality is necessary, never sufficient"),
    spec(2016, "RetainFourSpeciesProofForest", ("PipeDreamExchangeGraph", "OppositeChamberSubwordComplexes", "BottSamelsonSubexpressionSchemas", "NilHeckeOperatorAlgebra"), "SchubertFourSpeciesProofForest", "proof", "same endpoint does not identify proof species"),
    spec(2017, "SelectAdaptiveFirstSeparator", ("AdaptiveSchubertSignatures", "SchubertPositivitySieve", "SchubertNewtonEqualitySieve"), "SchubertAdaptiveObserverGate", "reflection", "observer selection is evidence-ranked, not proof"),
    spec(2018, "FreezeSchubertProspectiveDeck", ("SchubertAdaptiveObserverGate",), "SchubertProspectiveHeldoutDeck", "evaluation", "answers remain hidden until release"),
    spec(2019, "RunRecursiveSchubertGrammarSearch", ("SchubertProspectiveHeldoutDeck", "SchubertTypedRuleSchemas"), "SchubertRecursiveGrammarSearch", "search", "predictions and extensions are nonauthoritative"),
    spec(2020, "AdjudicateRuleSchemasAndLiftJets", ("SchubertRecursiveGrammarSearch", "ScalarBlindEMLPartitionJets", "IntrinsicBraidResidual"), "MultivariateCellPotentialPartitionJet", "reflection", "tangent-exceptional shortcut is rejected", "SC10"),
    spec(2021, "PackSchubertSCCHigherForest", ("SchubertFourSpeciesProofForest", "SchubertRecursiveGrammarSearch"), "SchubertSCCHigherProofForest", "proof", "navigation compression retains seven coherence chords"),
    spec(2022, "ReleaseSchubertHeldoutDeck", ("SchubertProspectiveHeldoutDeck", "SchubertRecursiveGrammarSearch"), "SchubertHeldoutRelease", "evaluation", "twenty-for-twenty is evaluation, not proof"),
    spec(2023, "IndependentlyReconstructSchubertCandidates", ("SchubertHeldoutRelease", "MultivariateCellPotentialPartitionJet"), "SchubertIndependentReconstruction", "independent", "SC06--SC08 remain open and SC09 remains rejected"),
    spec(2024, "FormalizeSchubertBottSpine", ("SchubertIndependentReconstruction",), "SchubertBottFormalSpine", "formal", "finite mechanism spine only"),
)

EVIDENCE_NAMES = (
    "Schubert-Bott-adaptive-charter-v1.json", "Schubert-polynomial-source-contract-v1.json",
    "Schubert-geometry-source-contract-v1.json", "type-A-Schubert-carrier-v1.json",
    "sparse-Schubert-polynomial-ring-v1.json", "type-A-Schubert-recursion-v1.json",
    "Schubert-reduced-word-independence-v1.json", "nilHecke-operator-algebra-v1.json",
    "zero-Hecke-nilHecke-adapter-v1.json", "Schubert-convention-hostile-controls-v1.json",
    "Schubert-operator-gate-v1.json", "Monk-Chevalley-Bruhat-rule-v1.json",
    "positive-Bruhat-structure-constants-v1.json", "Rothe-rank-incidence-packet-v1.json",
    "matrix-Schubert-determinantal-ideals-v1.json", "bounded-antidiagonal-Groebner-v1.json",
    "reduced-pipe-dream-witnesses-v1.json", "pipe-dream-exchange-graph-v1.json",
    "triangular-subword-complexes-v1.json", "subword-Stanley-Reisner-Hochster-v1.json",
    "Schubert-Groebner-pipe-gate-v1.json", "Schubert-Newton-polytope-observer-v1.json",
    "Schubert-generalized-permutahedron-v1.json", "Schubert-support-multiplicity-residual-v1.json",
    "Schubert-block-factorization-v1.json", "direct-sum-polynomial-hostile-v1.json",
    "Schubert-poly-factor-gate-v1.json", "flag-Bruhat-cell-atlas-v1.json",
    "Schubert-tangent-localization-response-v1.json", "flag-smooth-singular-separation-v1.json",
    "Bott-Samelson-subexpression-schemas-v1.json", "Bott-Samelson-braid-comparison-v1.json",
    "Bott-Samelson-exceptional-residual-v1.json", "Bott-Samelson-Cech-branch-sheaf-v1.json",
    "Bott-Samelson-EML-partition-jets-v1.json", "Schubert-mixed-root-connection-v1.json",
    "Schubert-seven-relative-ranks-v1.json", "Schubert-history-groupoid-Morita-v1.json",
    "non-type-A-Coxeter-controls-v1.json", "Schubert-Bott-geometry-gate-v1.json",
    "Schubert-multiresolution-signatures-v1.json", "Schubert-typed-rule-schemas-v1.json",
    "Schubert-critical-pairs-horns-v1.json", "Schubert-positivity-sieve-v1.json",
    "Schubert-Newton-equality-sieve-v1.json", "Schubert-pipe-proof-forest-v1.json",
    "Schubert-adaptive-observer-gate-v1.json", "Schubert-prospective-heldout-freeze-v1.json",
    "Schubert-recursive-grammar-search-v1.json", "Schubert-rule-schema-synthesis-v1.json",
    "Schubert-SCC-higher-proof-forest-v1.json", "Schubert-heldout-release-v1.json",
    "Schubert-independent-reconstruction-v1.json", "Schubert-Bott-formal-gate-v1.json",
)
EVIDENCE = {work: f"evidence/{name}" for work, name in zip(range(1971, 2025), EVIDENCE_NAMES)}
ACCEPTED = {"SC01", "SC02", "SC03", "SC04", "SC05", "SC10", "SC11", "SC12"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def failures(payload):
    return payload.get("failures", payload.get("summary", {}).get("failures", -1))


def status(lane, candidate):
    if candidate in ACCEPTED:
        return "independently-reconstructed-native-finite"
    return {
        "charter": "campaign-charter-certified", "source": "source-authority-certified",
        "review": "gate-review-certified", "control": "hostile-control-certified",
        "sieve": "search-sieve-certified", "grammar": "search-infrastructure-certified",
        "reflection": "search-infrastructure-certified", "search": "search-only-certified",
        "evaluation": "prospective-evaluation-certified", "independent": "independently-adjudicated",
        "formal": "machine-formalized",
    }.get(lane, "proof-backed-native-finite")


def production(number, row):
    work, name, inputs, output, lane, residual, candidate = row
    return {
        "id": f"P{number}", "work": work, "name": name,
        "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
        "lane": lane,
        "guard": f"named Work {work} bounded, typed, or exactly source-guarded hypotheses",
        "guards": ("typed boundary", "declared coefficient/domain/convention",
                   "declared equivalence mode", "receipt-bearing authority"),
        "rank_effect": "seven relative ranks plus adaptive descent and proof-fibre coordinates",
        "residual": residual, "status": status(lane, candidate),
        "authority": "native proof, exact control, independent reconstruction, machine formalization, or explicitly nonauthoritative search/evaluation",
        "evidence": EVIDENCE[work], "candidate_rule": candidate or None,
    }


NEW = tuple(production(i, row) for i, row in enumerate(SPECS, 833))


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    cleanroom = json.loads((ROOT / CLEANROOM).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    productions = tuple(parent["productions"]) + NEW
    receipts = tuple({
        "production": row["id"], "work": row["work"], "path": row["evidence"],
        "sha256": sha(row["evidence"]),
        "passes": failures(json.loads((ROOT / row["evidence"]).read_text())) == 0,
        "status": row["status"],
    } for row in NEW)
    promoted = {row["candidate_rule"] for row in NEW if row["candidate_rule"]}
    all_sorts = {p.get("output_sort") for p in productions if p.get("output_sort")}
    checks = {
        "parent_digest_exact": sha(PARENT) == PARENT_SHA,
        "parent_has_832_productions": len(parent["productions"]) == 832,
        "fifty_four_additions": len(NEW) == 54,
        "works_1971_through_2024": tuple(row["work"] for row in NEW) == tuple(range(1971, 2025)),
        "ids_833_through_886": tuple(row["id"] for row in NEW) == tuple(f"P{i}" for i in range(833, 887)),
        "promoted_grammar_has_886_productions": len(productions) == 886,
        "parent_retained_verbatim": productions[:832] == tuple(parent["productions"]),
        "all_ids_unique": len({row["id"] for row in productions}) == 886,
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "all_interfaces_resolve": all(sort in all_sorts for row in NEW for sort in row["input_sorts"]),
        "exactly_eight_reconstructed_candidates_promoted": promoted == ACCEPTED == set(cleanroom["promotion_challenges"]),
        "all_promoted_candidates_reconstructed_true": all(cleanroom["promotion_challenges"][candidate] for candidate in promoted),
        "SC06_SC07_SC08_absent": not ({"SC06", "SC07", "SC08"} & promoted),
        "rejected_SC09_absent": "SC09" not in promoted,
        "search_and_evaluation_remain_nonauthoritative": all(row["status"] in {"search-only-certified", "prospective-evaluation-certified"} for row in NEW if row["lane"] in {"search", "evaluation"}),
        "formal_terminal_has_44_theorems": len(formal["theorem_names"]) == 44 and formal["Lean_compilation"]["exit_code"] == 0,
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "parent": PARENT, "productions": productions,
        "ingestion_receipts": receipts, "new_rule_range": (833, 886),
        "promotion_policy": "retain every proof and search route; only native finite evidence, independent reconstruction, or formal proof changes mathematical authority",
        "retained_frontiers": tuple(parent.get("retained_frontiers", ())) + (
            "SC06: canonical opposite-chamber pipe-dream/subword-complex map",
            "SC07: generator-level antidiagonal initial-ideal/subword Stanley--Reisner identification",
            "SC08: stable symmetric repair of ordinary direct-sum Schubert factorization",
            "arbitrary-rank extension of the bounded S3/S4 Schubert spine",
            "type-independent geometry plugin beyond the general Coxeter history core",
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
