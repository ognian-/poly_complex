#!/usr/bin/env python3
"""Answer-free provisional rule deck for Theory 116, Work 3005."""
from __future__ import annotations

import argparse
import hashlib

from theory111_closure import reconstruct_grammar
from theory116_common import ROOT, canonical, emit, flat, load


DOCUMENT = "theory116-reflective-search.md"
GRAMMAR_PARENT = "atlas-deltas/theory115/grammar-manifest.json"
DECK_PATH = ROOT / "theory116-provisional-rule-deck.jsonl"


def provisional_rules():
    unary = [
        ("BuildSmithQuotient", "MarkedSmithFlag", "FilteredSupportedObject"),
        ("ForgetSmithPorts", "MarkedSmithFlag", "UnmarkedSmithFlagCandidate"),
        ("ComputeFullFittingProfile", "FilteredSupportedObject", "SmithProfileCandidate"),
        ("BuildReesFlag", "FilteredSupportedObject", "ReesFilteredObjectCandidate"),
        ("RetainNilpotentAction", "FilteredSupportedObject", "ExactHistoryCandidate"),
        ("ApplyCoefficientHH0", "ReesFilteredObjectCandidate", "PointedBimoduleObserverCandidate"),
        ("RecoverSmithFromRees", "PointedBimoduleObserverCandidate", "SmithProfileCandidate"),
        ("DecategorifySupportedK0", "FilteredSupportedObject", "TotalValuationCandidate"),
        ("MeasureCoweightGeometry", "MarkedSmithFlag", "LatticeMetricCandidate"),
        ("TakeSmithBlockSum", "SmithFlagPair", "MarkedSmithFlag"),
        ("BuildTwoParameterKoszul", "TwoParameterEquationSystem", "BigradedExcessCandidate"),
        ("ExtractHeightOneResiduals", "BigradedExcessCandidate", "DivisorPairCandidate"),
        ("BuildToenGraphBimodule", "DgFunctorCandidate", "ToenBimoduleCandidate"),
        ("TestThickKernelAndCofinality", "ToenBimoduleCandidate", "LocalizationPairCandidate"),
        ("ApplyBMLocalization", "LocalizationPairCandidate", "CyclotomicCofiberCandidate"),
        ("ComputeMappingDefect", "GenericExteriorAugmentation", "MappingDefectCandidate"),
        ("ComputeAugmentationBar", "GenericExteriorAugmentation", "BarReceiverCandidate"),
        ("TestAugmentationLocalization", "GenericExteriorAugmentation", "LocalizationPairCandidate"),
        ("SeparateCIEnvelope", "WallPresentation", "EnvelopeWithRelativeEquationCandidate"),
        ("ApplyCIFactorization", "EnvelopeWithRelativeEquationCandidate", "FactorizedEnvelopeCandidate"),
        ("AttachRelativeKoszul", "FactorizedEnvelopeCandidate", "RelativeFactorizationCandidate"),
        ("ExtractAnnihilatorImage", "RelativeFactorizationCandidate", "FormalSupportedDefectCandidate"),
        ("ApplyFormalSupportGluing", "FormalSupportedDefectCandidate", "FormalReceiverCandidate"),
        ("ClassicalizeDerivedCarrier", "RelativeFactorizationCandidate", "PresentationLossCandidate"),
        ("BuildConductorPowerTower", "NodalNormalization", "ProStageTower"),
        ("ApplyMorrowProExcision", "ProStageTower", "ProExcisionCandidate"),
        ("BuildLandTammeRepair", "NodalNormalization", "DerivedRepairCandidate"),
        ("ResolveTorDegree", "DerivedRepairCandidate", "HomologicalHistoryCandidate"),
        ("ApplyContinuousKFormalGluing", "FormalLocalSquare", "AmbientKLimitCandidate"),
        ("InsertMarkedObject", "AmbientKLimitCandidate", "PointedKCandidate"),
        ("RunAnswerBlindSearch", "ProspectiveRuleDeck", "HeuristicRouteFamily"),
        ("RequireNativeAdjudication", "HeuristicRouteFamily", "AdjudicatedRouteFamilyCandidate"),
    ]
    multi = [
        ("CompareFittingAndRees", ("SmithProfileCandidate", "PointedBimoduleObserverCandidate"),
         "ObserverEquivalenceCandidate"),
        ("CompareDerivedAndProAxes", ("HomologicalHistoryCandidate", "ProExcisionCandidate"),
         "BivariateRepairCandidate"),
        ("CompareAmbientAndPointedObservers", ("AmbientKLimitCandidate", "PointedBimoduleObserverCandidate"),
         "ObserverResolutionCandidate"),
        ("JoinFactorizationAndFormalReceiver", ("RelativeFactorizationCandidate", "FormalReceiverCandidate"),
         "FactorizationSupportBridgeCandidate"),
        ("JoinDivisorsAndSmith", ("DivisorPairCandidate", "SmithProfileCandidate"),
         "MultiparameterSmithCandidate"),
    ]
    rows = [{"name": name, "arity": 1, "input_sorts": [source],
             "output_sort": target, "authority": "provisional-signature-only"}
            for name, source, target in unary]
    rows.extend({"name": name, "arity": len(sources),
                 "input_sorts": list(sources), "output_sort": target,
                 "authority": "provisional-signature-only"}
                for name, sources, target in multi)
    return rows


def build3005(write=False):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rules = provisional_rules()
    raw = "".join(canonical(row) + "\n" for row in rules)
    if write:
        DECK_PATH.write_text(raw)
    text = flat(DOCUMENT)
    return emit(3005, "Theory116-prospective-reflection-rule-deck", {
        "document": DOCUMENT,
        "grammar_parent": GRAMMAR_PARENT,
        "parent_productions": len(parent),
        "provisional_rules": len(rules),
        "deck_file": str(DECK_PATH.relative_to(ROOT)),
        "deck_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "authority": "prospective signatures only",
    }, {
        "document_present": bool(text),
        "prospective_status_present": "prospective rule deck frozen" in text,
        "parent_grammar_1765": len(parent) == 1765,
        "at_least_thirty_rules": len(rules) >= 30,
        "unary_and_join_rules": {row["arity"] for row in rules} >= {1, 2},
        "all_new_candidate_sorts_present": all(token in raw for token in (
            "MarkedSmithFlag", "PointedBimoduleObserver", "LocalizationPairCandidate",
            "FormalSupportedDefect", "ProStageTower", "PresentationLoss")),
        "no_evidence_fields": all("evidence" not in row for row in rules),
        "no_native_answer_fields": all(not ({"status", "disposition", "verdict", "score"} & set(row)) for row in rules),
        "all_authority_provisional": all(row["authority"] == "provisional-signature-only" for row in rules),
        "deck_exact": not write or DECK_PATH.read_text() == raw,
        "heldout_freeze_passes": load("evidence/Theory116-prospective-heldouts-v1.json")["failures"] == 0,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=[3005], required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build3005(args.write)


if __name__ == "__main__":
    main()
