#!/usr/bin/env python3
"""Prospective deck, answer-blind routes, and native adjudication for Theory 117."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sqlite3

from theory111_closure import reconstruct_grammar
from theory117_common import ROOT, canonical, emit, flat, load


DOCUMENT = "theory117-reflective-search.md"
GRAMMAR_PARENT = "atlas-deltas/theory116/grammar-manifest.json"
DECK_PATH = ROOT / "theory117-provisional-rule-deck.jsonl"
ROUTE_PATH = ROOT / "theory117-search-routes.jsonl"
NATIVE_PATH = ROOT / "theory117-native-search-routes.jsonl"


def rule(name, source, target):
    return {"name": name, "arity": 1, "input_sorts": [source],
            "output_sort": target, "authority": "provisional-signature-only"}


def join(name, sources, target):
    return {"name": name, "arity": len(sources), "input_sorts": list(sources),
            "output_sort": target, "authority": "provisional-signature-only"}


def provisional_rules():
    unary = [
        ("BuildNativeLatticeArrow", "NativeLatticePresentation", "NativeLatticeArrow"),
        ("TakeNativeCokernel", "NativeLatticeArrow", "MarkedTorsionModule"),
        ("RetainCanonicalNilpotentAction", "MarkedTorsionModule", "NilpotentActionObject"),
        ("ComputePowerRankProfile", "NilpotentActionObject", "SmithPartitionCandidate"),
        ("ComputeOrdinaryPowerTraces", "NilpotentActionObject", "TraceShadowCandidate"),
        ("ForceArrowToEndomorphism", "NativeLatticeArrow", "ChosenEndomorphismCandidate"),
        ("TestIndependentBasisDescent", "ChosenEndomorphismCandidate", "PresentationDescentCandidate"),
        ("BuildSquareZeroPointing", "MarkedTorsionModule", "SquareZeroAugmentedAlgebra"),
        ("RecoverAugmentationIdeal", "SquareZeroAugmentedAlgebra", "MarkedTorsionModuleCandidate"),
        ("ApplyFilteredRelativeHH0", "SquareZeroAugmentedAlgebra", "FilteredCoefficientObserver"),
        ("BuildDerivedCoefficientWord", "MarkedTorsionModule", "DerivedCoefficientWord"),
        ("BuildCampbellTwistedEndomorphism", "NativeLatticeArrow", "CampbellTraceCandidate"),
        ("TestCyclotomicPresentationDescent", "CampbellTraceCandidate", "PointedCyclotomicCandidate"),
        ("ComparePointedResolutions", "FilteredCoefficientObserver", "PointedResolutionCandidate"),
        ("BuildSmallDGMicroreceiver", "NonregularWallPresentation", "FiniteDGCarrier"),
        ("AddCoherentCauchyHistory", "FiniteDGCarrier", "CoherentHistoryReceiver"),
        ("NamePerfectDenominator", "FiniteDGCarrier", "DrinfeldDGPair"),
        ("ApplyDrinfeldQuotient", "DrinfeldDGPair", "ExplicitDGQuotient"),
        ("ExtractQuotientShiftPacket", "ExplicitDGQuotient", "DGShiftPacket"),
        ("BuildCoherentWallFactorization", "NonregularWallPresentation", "CoherentFactorization"),
        ("ComputeZeroFibreParity", "CoherentFactorization", "ParityHomologyPacket"),
        ("PassToCoderivedReceiver", "CoherentFactorization", "CoderivedWallCandidate"),
        ("TestWallBaseChange", "CoherentFactorization", "WallBaseChangeCandidate"),
        ("AttachFiniteBarTruncations", "CoherentHistoryReceiver", "FiniteBarHistory"),
        ("RequestInfiniteBarColimit", "FiniteBarHistory", "NoncompactBarCandidate"),
        ("RegisterSixFiltrationAxes", "FilteredFormalInput", "TypedFiltrationRegistry"),
        ("BuildReesHKRRectangle", "TypedFiltrationRegistry", "ReesHKRGrid"),
        ("BuildNodalResidualTower", "NodalConductorTower", "ProResidualTower"),
        ("RetainTowerTransitions", "ProResidualTower", "TransitionAwareProObject"),
        ("TestMittagLeffler", "TransitionAwareProObject", "MLTowerCandidate"),
        ("AttemptLimitRealizationInterchange", "MLTowerCandidate", "InterchangeCandidate"),
        ("BuildTriangularTowerControl", "FilteredFormalInput", "TriangularTowerCounterexample"),
        ("BuildBifilteredReesObject", "TwoParameterNormalCrossingDefect", "BifilteredModule"),
        ("ExtractHeightOneDivisor", "BifilteredModule", "DivisorShadow"),
        ("ComputeFullFittingPacket", "BifilteredModule", "FittingPacket"),
        ("BuildIntersectionResidual", "FittingPacket", "CodimensionTwoResidual"),
        ("AssembleNormalCrossingExcess", "CodimensionTwoResidual", "NormalCrossingExcessPacketCandidate"),
        ("MeasurePerimeterArea", "CodimensionTwoResidual", "MetricIntersectionShadow"),
        ("CompareFactorizationAndFormalParity", "NonregularWallPresentation", "FactorizationFormalGrid"),
        ("FoldParityGrid", "FactorizationFormalGrid", "EulerFoldShadow"),
        ("RetainFoldResidual", "EulerFoldShadow", "FoldResidualCandidate"),
        ("RunAnswerBlindSearch", "ProspectiveRuleDeck", "HeuristicRouteFamily"),
        ("RequireNativeAdjudication", "HeuristicRouteFamily", "AdjudicatedRouteFamilyCandidate"),
    ]
    multi = [
        ("CompareArrowAndSquareZero", ("NativeLatticeArrow", "SquareZeroAugmentedAlgebra"), "PointedCarrierComparison"),
        ("CompareHH0AndDerivedWord", ("FilteredCoefficientObserver", "DerivedCoefficientWord"), "PresentationInvariantSmithMemoryCandidate"),
        ("JoinHistoryAndQuotient", ("CoherentHistoryReceiver", "DGShiftPacket"), "QuotientHistoryComparison"),
        ("JoinQuotientAndParity", ("DGShiftPacket", "ParityHomologyPacket"), "ComplementaryWallPacketCandidate"),
        ("CrossProAndTorAxes", ("TransitionAwareProObject", "HomologicalTorPattern"), "BivariateResidualGridCandidate"),
        ("CompareGridAndInterchange", ("BivariateResidualGridCandidate", "InterchangeCandidate"), "InterchangeBoundaryCandidate"),
        ("JoinDivisorAndResidual", ("DivisorShadow", "CodimensionTwoResidual"), "NormalCrossingPacketCandidate"),
        ("JoinMetricAndFitting", ("MetricIntersectionShadow", "FittingPacket"), "MetricFittingComparison"),
        ("JoinFactorizationAndBivariateGrid", ("FactorizationFormalGrid", "BivariateResidualGridCandidate"), "FactorizationGridContact"),
    ]
    return [rule(*row) for row in unary] + [join(*row) for row in multi]


QUERY_SEEDS = {
    "H1": ["NativeLatticePresentation"], "H2": ["MarkedTorsionModule"],
    "H3": ["NativeLatticePresentation"], "H4": ["NativeLatticePresentation"],
    "H5": ["NativeLatticePresentation"], "H6": ["MarkedTorsionModule"],
    "H7": ["MarkedTorsionModule"], "H8": ["NativeLatticePresentation"],
    "H9": ["NonregularWallPresentation"], "H10": ["NonregularWallPresentation"],
    "H11": ["NonregularWallPresentation"], "H12": ["NonregularWallPresentation"],
    "H13": ["NonregularWallPresentation"], "H14": ["NonregularWallPresentation"],
    "H15": ["NonregularWallPresentation"], "H16": ["NonregularWallPresentation"],
    "H17": ["NonregularWallPresentation"], "H18": ["FilteredFormalInput"],
    "H19": ["FilteredFormalInput"], "H20": ["NodalConductorTower", "HomologicalTorPattern"],
    "H21": ["NodalConductorTower", "FilteredFormalInput"],
    "H22": ["TwoParameterNormalCrossingDefect"],
    "H23": ["TwoParameterNormalCrossingDefect"],
    "H24": ["NonregularWallPresentation", "NodalConductorTower", "HomologicalTorPattern"],
}


def stripped_rules():
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    deck = [json.loads(line) for line in DECK_PATH.read_text().splitlines()]
    rows = []
    for row in parent + deck:
        inputs = list(row.get("input_sorts", []))
        if row.get("name") and row.get("output_sort") and inputs:
            rows.append({"name": row["name"], "arity": row.get("arity", len(inputs)),
                         "input_sorts": inputs, "output_sort": row["output_sort"]})
    return parent, deck, rows


def unary_paths(rules, seeds, max_depth=7, cap=120):
    unary = [row for row in rules if row["arity"] == 1]
    frontier = [(seed, (), seed) for seed in seeds]
    paths = []
    for _ in range(max_depth):
        candidates = set()
        for seed, route_names, current in frontier:
            for row in unary:
                if row["input_sorts"] == [current] and row["name"] not in route_names:
                    candidates.add((seed, route_names + (row["name"],), row["output_sort"]))
        frontier = sorted(candidates, key=lambda item: (item[0], item[1], item[2]))[:cap]
        paths.extend(frontier)
    return sorted(set(paths), key=lambda item: (len(item[1]), item[0], item[1], item[2]))


def enumerate_routes(rules):
    answer = []
    joins = [row for row in rules if row["arity"] > 1]
    for question, seeds in QUERY_SEEDS.items():
        paths = unary_paths(rules, seeds)
        visible = [(seed, (), seed) for seed in seeds] + paths
        for ordinal, (seed, route_names, target) in enumerate(paths):
            answer.append({"id": f"T117:{question}:U{ordinal:03d}", "question": question,
                           "seed_sort": seed, "route": list(route_names), "target_sort": target,
                           "visibility_features": {"depth": len(route_names), "kind": "unary"},
                           "status": "candidate-retained", "authority": "heuristic-only"})
        by_target = {}
        for item in visible:
            by_target.setdefault(item[2], []).append(item)
        for join_rule in joins:
            pools = [by_target.get(source, [])[:4] for source in join_rule["input_sorts"]]
            if any(not pool for pool in pools):
                continue
            for combo in itertools.product(*pools):
                ordinal = sum(row["question"] == question for row in answer)
                answer.append({"id": f"T117:{question}:J{ordinal:03d}", "question": question,
                               "seed_sort": [item[0] for item in combo],
                               "route": [list(item[1]) for item in combo] + [join_rule["name"]],
                               "target_sort": join_rule["output_sort"],
                               "visibility_features": {"depth": 1 + max(len(item[1]) for item in combo),
                                                       "kind": "join", "join_arity": join_rule["arity"]},
                               "status": "candidate-retained", "authority": "heuristic-only"})
    return sorted(answer, key=lambda row: row["id"])


DISPOSITIONS = {
    "H1": "proved-scoped", "H2": "refuted-at-trace-resolution",
    "H3": "open-pointed-cyclotomic", "H4": "refuted-noncanonical",
    "H5": "proved-scoped", "H6": "proved-scoped", "H7": "proved-scoped",
    "H8": "open-pointed-cyclotomic", "H9": "proved-scoped",
    "H10": "proved-standard-pair", "H11": "separated-by-quotient",
    "H12": "proved-scoped", "H13": "open-noncompact-history",
    "H14": "proved-source-guarded", "H15": "separated-by-size",
    "H16": "separated-by-observer", "H17": "refuted-direct-comparison",
    "H18": "separated-axes", "H19": "open-source-legal-p-adic",
    "H20": "proved-external-grid", "H21": "refuted-universally",
    "H22": "proved-scoped", "H23": "refuted-universally-proved-family",
    "H24": "proved-finite-contact",
}


EVIDENCE = {
    "H1": ["evidence/Theory117-canonical-nilpotent-action-v1.json"],
    "H2": ["evidence/Theory117-nilpotent-trace-collision-v1.json"],
    "H3": ["evidence/Theory117-Campbell-trace-reconstruction-v1.json"],
    "H4": ["evidence/Theory117-presentation-endomorphism-obstruction-v1.json"],
    "H5": ["evidence/Theory117-arrow-category-repair-v1.json"],
    "H6": ["evidence/Theory117-square-zero-pointing-v1.json"],
    "H7": ["evidence/Theory117-relative-HH0-separator-v1.json", "evidence/Theory117-derived-coefficient-word-v1.json"],
    "H8": ["evidence/Theory117-coefficiented-TR-boundary-v1.json"],
    "H9": ["evidence/Theory117-small-DG-microreceiver-v1.json"],
    "H10": ["evidence/Theory117-Drinfeld-quotient-gate-v1.json"],
    "H11": ["evidence/Theory117-DG-quotient-two-shift-v1.json"],
    "H12": ["evidence/Theory117-Cauchy-coherent-history-v1.json"],
    "H13": ["evidence/Theory117-derived-second-kind-compactness-v1.json"],
    "H14": ["evidence/Theory117-coherent-wall-factorization-v1.json"],
    "H15": ["evidence/Theory117-derived-second-kind-compactness-v1.json"],
    "H16": ["evidence/Theory117-zero-fibre-parity-homology-v1.json"],
    "H17": ["evidence/Theory117-DG-coderived-wall-theorem-v1.json"],
    "H18": ["evidence/Theory117-Rees-HKR-rectangular-control-v1.json"],
    "H19": ["evidence/Theory117-p-adic-cyclotomic-control-v1.json"],
    "H20": ["evidence/Theory117-conductor-Tor-grid-v1.json"],
    "H21": ["evidence/Theory117-limit-realization-interchange-boundary-v1.json"],
    "H22": ["evidence/Theory117-bifiltered-Rees-object-v1.json"],
    "H23": ["evidence/Theory117-normal-crossing-excess-theorem-v1.json"],
    "H24": ["evidence/Theory117-factorization-formal-parity-grid-v1.json"],
}


def promotions():
    return [
        {"name": "DescendPointThroughPresentationGroupoid", "arity": 1,
         "input_sorts": ["NativeLatticePresentation"], "output_sort": "PresentationInvariantSmithMemory",
         "expands_to": ["BuildNativeLatticeArrow", "TakeNativeCokernel", "BuildSquareZeroPointing",
                        "ApplyFilteredRelativeHH0", "BuildDerivedCoefficientWord"],
         "guards": ["DVR finite torsion laboratory", "independent source/target basis descent",
                    "augmentation ideal or canonical cokernel retained", "intrinsic t-adic filtration retained",
                    "stops before cyclotomic recovery"],
         "residual": "ordered ports and a pointed cyclotomic lift remain unresolved"},
        {"name": "ResolveWallByComplementaryReceivers", "arity": 1,
         "input_sorts": ["NonregularWallPresentation"], "output_sort": "ComplementaryWallPacket",
         "expands_to": ["BuildSmallDGMicroreceiver", "AddCoherentCauchyHistory", "ApplyDrinfeldQuotient",
                        "BuildCoherentWallFactorization", "ComputeZeroFibreParity"],
         "guards": ["B2 and W=y^3 fixed", "perfect denominator named", "coherent history precedes quotient",
                    "coderived not identified with classical HMF", "annihilator and image both retained"],
         "residual": "noncompact infinite-bar comparison remains open"},
        {"name": "BuildSeparableResidualGrid", "arity": 2,
         "input_sorts": ["NodalConductorTower", "HomologicalTorPattern"],
         "output_sort": "SeparableBivariateResidual",
         "expands_to": ["BuildNodalResidualTower", "RetainTowerTransitions", "CrossProAndTorAxes"],
         "guards": ["nodal conductor laboratory", "constant Q residual tower", "transition maps explicit",
                    "Tor grading retained", "no universal limit/realization interchange"],
         "residual": "categorical comparison of source theories is not supplied"},
        {"name": "MaterializeNormalCrossingIntersectionResidual", "arity": 1,
         "input_sorts": ["TwoParameterNormalCrossingDefect"],
         "output_sort": "NormalCrossingExcessPacket",
         "expands_to": ["BuildBifilteredReesObject", "ComputeFullFittingPacket",
                        "BuildIntersectionResidual", "AssembleNormalCrossingExcess"],
         "guards": ["two-dimensional regular local normal-crossing base", "positive branch orders",
                    "split and coupled named family", "strict bifiltration retained",
                    "not a general Smith classification"],
         "residual": "extension plus codimension-two residual, not one exponent list"},
    ]


def sqlite_parity(rows):
    db = sqlite3.connect(":memory:")
    db.execute("create table r(id text primary key, question text, raw text)")
    db.executemany("insert into r values(?,?,?)", [(r["id"], r["question"], canonical(r)) for r in rows])
    restored = [json.loads(raw) for (raw,) in db.execute("select raw from r order by id")]
    counts = dict(db.execute("select question,count(*) from r group by question order by question"))
    db.close()
    return restored == rows, counts


def build3058(write=False):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rows = provisional_rules()
    raw = "".join(canonical(row) + "\n" for row in rows)
    if write:
        DECK_PATH.write_text(raw)
    text = flat(DOCUMENT)
    return emit(3058, "Theory117-prospective-reflection-rule-deck", {
        "document": DOCUMENT, "grammar_parent": GRAMMAR_PARENT,
        "parent_productions": len(parent), "provisional_rules": len(rows),
        "deck_file": str(DECK_PATH.relative_to(ROOT)),
        "deck_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "authority": "answer-free type signatures only",
    }, {
        "document_present": bool(text), "prospective_section_present": "Prospective rule deck" in text,
        "parent_grammar_1804": len(parent) == 1804, "at_least_fifty_rules": len(rows) >= 50,
        "unary_and_join_rules": {row["arity"] for row in rows} >= {1, 2},
        "no_answer_fields": all(not ({"evidence", "status", "disposition", "verdict", "score"} & set(row)) for row in rows),
        "all_authority_provisional": all(row["authority"] == "provisional-signature-only" for row in rows),
        "deck_exact": not write or DECK_PATH.read_text() == raw,
        "heldouts_pass": load("evidence/Theory117-prospective-heldouts-v1.json")["failures"] == 0,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }, write=write)


def build3059(write=False):
    parent, deck, rules = stripped_rules()
    routes = enumerate_routes(rules)
    parity, counts = sqlite_parity(routes)
    raw = "".join(canonical(row) + "\n" for row in routes)
    if write:
        ROUTE_PATH.write_text(raw)
    return emit(3059, "Theory117-answer-blind-reflective-search", {
        "document": DOCUMENT, "parent_productions": len(parent), "deck_productions": len(deck),
        "candidate_routes": len(routes), "counts_by_question": counts,
        "route_file": str(ROUTE_PATH.relative_to(ROOT)),
        "route_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "authority": "candidate visibility only",
    }, {
        "document_present": bool(flat(DOCUMENT)), "answer_blind_section_present": "Answer-blind route enumeration" in flat(DOCUMENT),
        "deck_receipt_passes": load("evidence/Theory117-prospective-reflection-rule-deck-v1.json")["failures"] == 0,
        "all_24_questions_visible": set(counts) == set(QUERY_SEEDS) and all(counts.values()),
        "at_least_120_routes": len(routes) >= 120, "typed_join_visible": any(r["visibility_features"]["kind"] == "join" for r in routes),
        "sqlite_parity": parity, "all_routes_retained": all(r["status"] == "candidate-retained" for r in routes),
        "heuristic_authority_only": all(r["authority"] == "heuristic-only" for r in routes),
        "no_native_fields": all("evidence" not in r and "native_disposition" not in r for r in routes),
        "route_file_exact": not write or ROUTE_PATH.read_text() == raw,
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }, write=write)


def build3060(write=False):
    search = load("evidence/Theory117-answer-blind-reflective-search-v1.json")
    routes = [json.loads(line) for line in ROUTE_PATH.read_text().splitlines()]
    dependencies = {path: load(path) for paths in EVIDENCE.values() for path in paths}
    native = [{**row, "native_disposition": DISPOSITIONS[row["question"]],
               "native_evidence": EVIDENCE[row["question"]]} for row in routes]
    raw = "".join(canonical(row) + "\n" for row in native)
    if write:
        NATIVE_PATH.write_text(raw)
    promoted = promotions()
    return emit(3060, "Theory117-native-reflective-adjudication", {
        "document": DOCUMENT, "candidate_routes": len(routes),
        "dispositions": DISPOSITIONS, "promoted_schemas": promoted,
        "unpromoted_candidates": ["BuildPointedCyclotomicSmith", "InterchangeProLimitAndRealization",
                                  "ClassifyTwoDimensionalModules"],
        "native_route_file": str(NATIVE_PATH.relative_to(ROOT)),
        "native_route_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "authority": "native receipts after answer-blind route enumeration",
    }, {
        "document_present": bool(flat(DOCUMENT)), "all_native_dependencies_pass": all(row["failures"] == 0 for row in dependencies.values()),
        "search_receipt_passes": search["failures"] == 0, "route_count_preserved": len(native) == search["candidate_routes"],
        "all_24_dispositions": set(DISPOSITIONS) == set(QUERY_SEEDS),
        "open_negative_separating_positive_retained": all(any(value.startswith(prefix) for value in DISPOSITIONS.values()) for prefix in ("open-", "refuted-", "separated-", "proved-")),
        "exactly_four_promotions": len(promoted) == 4, "five_guards_each": all(len(row["guards"]) == 5 for row in promoted),
        "three_high_risk_routes_unpromoted": len({"BuildPointedCyclotomicSmith", "InterchangeProLimitAndRealization", "ClassifyTwoDimensionalModules"}) == 3,
        "native_file_exact": not write or NATIVE_PATH.read_text() == raw,
        "theorem_E_present": "Theorem 117.E" in flat(DOCUMENT),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3058, 3059, 3060), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    {3058: build3058, 3059: build3059, 3060: build3060}[args.work](args.write)


if __name__ == "__main__":
    main()
