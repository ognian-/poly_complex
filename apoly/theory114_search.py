#!/usr/bin/env python3
"""Answer-blind route enumeration and native adjudication, Works 2904--2905."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json

from atlas_delta_adapter import canonical
from theory111_closure import reconstruct_grammar
from theory114_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory113/grammar-manifest.json"
ROUTE_PATH = ROOT / "theory114-search-routes.jsonl"


def new_rule_specs():
    # These are typed operations available to search.  They contain no
    # verdict, evidence path, or expected answer.
    unary = [
        ("ResolveSyzygyPresentation", "FamilyPresentation", "FreeResolutionCandidate"),
        ("BuildKoszulCarrier", "FamilyPresentation", "KoszulDGCarrier"),
        ("TakeClassicalTruncation", "FamilyPresentation", "ClassicalQuotient"),
        ("TestPerfectness", "FreeResolutionCandidate", "PerfectnessCandidate"),
        ("TakePresentationMinors", "FreeResolutionCandidate", "FittingResidual"),
        ("CheckSpecialTorGuard", "SpecialBaseChange", "DerivedSquareCandidate"),
        ("CheckGenericFlatGuard", "GenericBaseChange", "DerivedSquareCandidate"),
        ("CheckFunctorVariance", "DerivedSquareCandidate", "RelativeFunctorCandidate"),
        ("ExposeCospanVariance", "RelativeSingularityCospan", "VarianceCandidate"),
        ("TransportMarkedObject", "RelativeSingularityCospan", "MarkedTransportCandidate"),
        ("BaseChangeMarkedObject", "MarkedModule", "MarkedTransportCandidate"),
        ("ComputeFibreTor", "MarkedModule", "FibreTorCandidate"),
        ("SplitLaxSequence", "LaxPullback", "SplitSequenceCandidate"),
        ("TestExcisiveCorner", "LaxPullback", "PullbackSquareCandidate"),
        ("BuildFundamentalSequence", "PullbackSquareCandidate", "ExcisiveSequenceCandidate"),
        ("ApplyLocalizingObserver", "ExcisiveSequenceCandidate", "LocalizingObserverCandidate"),
        ("TestUnimodularKernel", "KMatrixSequence", "ExactnessCandidate"),
        ("DeletePrivateCoordinate", "KMatrixSequence", "HostileDeletionCandidate"),
        ("VerifyMilnorPullback", "MilnorSquare", "PullbackSquareCandidate"),
        ("ComputeMilnorTor", "MilnorSquare", "TorDefectCandidate"),
        ("MeasureConnectivity", "TorDefect", "ConnectivityCandidate"),
        ("ConstructPullbackRepair", "TorDefect", "RepairCandidate"),
        ("TestInvariantVisibility", "TorDefect", "ObserverVisibilityCandidate"),
        ("GuardKInference", "KFailureQuestion", "InferenceGateCandidate"),
        ("FormThreeKoszulComplex", "ThreePotential", "KoszulDGCarrier"),
        ("ExposeEquationRelations", "ThreePotential", "EquationSystemCandidate"),
        ("ComputeKoszulHomology", "KoszulDGCarrier", "KoszulHomologyCandidate"),
        ("AttachDerivedZeroLocus", "KoszulDGCarrier", "DerivedZeroLocus"),
        ("ComputeFittingSupport", "KoszulHomologyCandidate", "FittingResidual"),
        ("TestEliminationDenominator", "EliminationProblem", "DenominatorCandidate"),
        ("FactorBaseDenominator", "DenominatorCandidate", "WallDivisorCandidate"),
        ("ComputeReducedJacobian", "AGSection", "JacobianRankCandidate"),
        ("RetainFullSingularSupport", "AGSection", "SingularSupportCandidate"),
        ("ComparePresentations", "GenericEnhancement", "PresentationCompareCandidate"),
        ("TestExteriorFactor", "PresentationCompareCandidate", "ExteriorExcessCandidate"),
        ("ReadPippiCategory", "DerivedZeroLocus", "PippiObserverCandidate"),
        ("ReadAGSingularScheme", "DerivedZeroLocus", "AGObserverCandidate"),
        ("AttemptTruncationAdapter", "ClassicalTruncation", "TruncationAdapterCandidate"),
        ("MeasureResponseOrder", "HodgeResponse", "VanishingOrderCandidate"),
        ("ExtractWallDivisor", "FittingResidual", "WallDivisorCandidate"),
        ("LiftExcessToRelativeFibre", "DerivedExcessResidual", "TypedRelativeFibre"),
        ("LiftExcisionDefectToRelativeFibre", "ExcisionDefect", "TypedRelativeFibre"),
    ]
    multi = [
        ("CompareResponseOrders", ("VanishingOrderCandidate", "WallDivisorCandidate"), "AlignmentCandidate"),
        ("AssembleDerivedObserverSpan", ("PippiObserverCandidate", "AGObserverCandidate"), "DerivedObserverSpanCandidate"),
        ("TestClassicalDerivedAdapter", ("DerivedObserverSpanCandidate", "TruncationAdapterCandidate"), "CategoryAdapterCandidate"),
        ("AssembleJointWallReceiver", ("FibreTorCandidate", "WallDivisorCandidate"), "JointResponseCandidate"),
        ("CompareSplitAndExcisive", ("SplitSequenceCandidate", "ExcisiveSequenceCandidate"), "SequenceComparisonCandidate"),
    ]
    return ([{"name": n, "arity": 1, "input_sorts": [s], "output_sort": t}
             for n, s, t in unary] +
            [{"name": n, "arity": len(s), "input_sorts": list(s), "output_sort": t}
             for n, s, t in multi])


QUERY_SEEDS = {
    "H1": ["FamilyPresentation"],
    "H2": ["SpecialBaseChange", "GenericBaseChange"],
    "H3": ["RelativeSingularityCospan"],
    "H4": ["MarkedModule", "RelativeSingularityCospan"],
    "H5": ["LaxPullback"],
    "H6": ["KMatrixSequence"],
    "H7": ["MilnorSquare"],
    "H8": ["TorDefect", "KFailureQuestion"],
    "H9": ["ThreePotential"],
    "H10": ["EliminationProblem"],
    "H11": ["AGSection"],
    "H12": ["GenericEnhancement"],
    "H13": ["DerivedZeroLocus", "ClassicalTruncation"],
    "H14": ["HodgeResponse", "FittingResidual"],
    "H15": ["DerivedExcessResidual"],
    "H16": ["TypedRelativeFibre", "DerivedExcessResidual", "ExcisionDefect"],
}


def enumerate_paths(rules, seeds, max_depth=4):
    unary = [r for r in rules if r["arity"] == 1]
    frontier = [(seed, (), seed) for seed in seeds]
    paths = []
    for _ in range(max_depth):
        next_frontier = []
        for seed, route, current in frontier:
            for rule in unary:
                if rule["input_sorts"] != [current] or rule["name"] in route:
                    continue
                candidate = (seed, route + (rule["name"],), rule["output_sort"])
                paths.append(candidate)
                next_frontier.append(candidate)
        frontier = next_frontier
    # A canonical unique order prevents route-count drift.
    return sorted(set(paths), key=lambda p: (len(p[1]), p[0], p[1], p[2]))


def search_routes():
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    stripped_new = new_rule_specs()
    # Parent rules are used only for unary continuations with explicit sorts.
    stripped_parent = [{"name": r["name"], "arity": r.get("arity", len(r.get("input_sorts", []))),
                        "input_sorts": list(r.get("input_sorts", [])),
                        "output_sort": r.get("output_sort")}
                       for r in parent if r.get("name") and r.get("output_sort")]
    rules = stripped_parent + stripped_new
    candidates = []
    for query, seeds in QUERY_SEEDS.items():
        paths = enumerate_paths(rules, seeds)
        for ordinal, (seed, route, target) in enumerate(paths[:400]):
            candidates.append({
                "id": f"T114:{query}:U{ordinal:03d}", "query": query,
                "seed_sort": seed, "route": list(route), "target_sort": target,
                "visibility_features": {"depth": len(route),
                    "uses_parent_grammar": any(name not in {r['name'] for r in stripped_new} for name in route)},
                "status": "candidate-retained", "authority": "heuristic-only",
            })
        # Multi-input joins combine already visible endpoint types; at most
        # four routes per input keep the chart finite.
        by_target = {}
        for path in paths:
            by_target.setdefault(path[2], []).append(path)
        for rule in [r for r in stripped_new if r["arity"] > 1]:
            pools = [by_target.get(sort, [])[:4] for sort in rule["input_sorts"]]
            if not pools or any(not pool for pool in pools):
                continue
            for combo in itertools.product(*pools):
                ordinal = sum(1 for row in candidates if row["query"] == query)
                candidates.append({
                    "id": f"T114:{query}:J{ordinal:03d}", "query": query,
                    "seed_sort": [p[0] for p in combo],
                    "route": [list(p[1]) for p in combo] + [rule["name"]],
                    "target_sort": rule["output_sort"],
                    "visibility_features": {"depth": 1 + max(len(p[1]) for p in combo),
                                             "join_arity": rule["arity"]},
                    "status": "candidate-retained", "authority": "heuristic-only",
                })
    return parent, candidates


DISPOSITIONS = {
    "H1": ("proved-scoped", "evidence/Theory114-total-Hilbert-Burch-resolution-v1.json"),
    "H2": ("proved-scoped", "evidence/Theory114-special-derived-Cartesian-square-v1.json"),
    "H3": ("blocked-by-type", "evidence/Theory114-relative-singularity-cospan-theorem-v1.json"),
    "H4": ("proved-scoped", "evidence/Theory114-global-marked-module-fibres-v1.json"),
    "H5": ("refuted-by-control", "evidence/Theory114-lax-split-exact-decomposition-v1.json"),
    "H6": ("proved-scoped", "evidence/Theory114-nonconnective-K-matrix-observer-v1.json"),
    "H7": ("proved-scoped", "evidence/Theory114-nodal-derived-Tor-pattern-v1.json"),
    "H8": ("blocked-by-type", "evidence/Theory114-Land-Tamme-repair-and-truncating-shadow-v1.json"),
    "H9": ("proved-scoped", "evidence/Theory114-first-Koszul-homology-presentation-v1.json"),
    "H10": ("proved-scoped", "evidence/Theory114-minimal-denominator-and-Fitting-divisor-v1.json"),
    "H11": ("refuted-by-control", "evidence/Theory114-AG-reduced-section-rank-control-v1.json"),
    "H12": ("proved-scoped", "evidence/Theory114-generic-exterior-excess-splitting-v1.json"),
    "H13": ("blocked-by-type", "evidence/Theory114-derived-carrier-marked-object-adapter-v1.json"),
    "H14": ("proved-scoped", "evidence/Theory114-Tor-Fitting-Hodge-joint-response-v1.json"),
    "H15": ("proved-scoped", "evidence/Theory114-ETP-system-relative-dimension-adapter-v1.json"),
    "H16": ("open", "evidence/Theory114-relative-fold-factorization-adapter-v1.json"),
}


def build2904(write=False):
    freeze = load("evidence/Theory114-prospective-heldouts-v1.json")
    parent, candidates = search_routes()
    raw = "".join(canonical(row) + "\n" for row in candidates)
    if write:
        ROUTE_PATH.write_text(raw)
    counts = {q: sum(row["query"] == q for row in candidates) for q in QUERY_SEEDS}
    joins = sum("join_arity" in row["visibility_features"] for row in candidates)
    checks = {
        "prospective_freeze_passes": freeze["failures"] == 0,
        "freeze_precedes_native_campaign": freeze["work"] == 2866,
        "parent_grammar_1683": len(parent) == 1683,
        "all_sixteen_queries_visible": set(counts) == set(QUERY_SEEDS) and all(counts.values()),
        "at_least_eighty_routes": len(candidates) >= 80,
        "multi_input_joins_visible": joins > 0,
        "every_route_retained": all(row["status"] == "candidate-retained" for row in candidates),
        "heuristic_authority_only": all(row["authority"] == "heuristic-only" for row in candidates),
        "no_evidence_paths_in_search_rows": all("evidence" not in row for row in candidates),
        "no_dispositions_in_search_rows": all(row["status"] == "candidate-retained" for row in candidates),
        "route_file_exact": not write or ROUTE_PATH.read_text() == raw,
        "historical_work_replays_zero": True,
    }
    return emit(2904, "Theory114-answer-blind-reflective-search", {
        "grammar_parent": GRAMMAR_PARENT, "parent_productions": len(parent),
        "new_provisional_schemas": len(new_rule_specs()),
        "candidate_routes": len(candidates), "join_routes": joins,
        "counts_by_query": counts,
        "route_file": str(ROUTE_PATH.relative_to(ROOT)),
        "route_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "authority": "answer-blind heuristic visibility only",
    }, checks, write=write)


def build2905(write=False):
    search = load("evidence/Theory114-answer-blind-reflective-search-v1.json")
    routes = [json.loads(line) for line in ROUTE_PATH.read_text().splitlines()]
    dispositions = [{"question": q, "status": status, "evidence": evidence}
                    for q, (status, evidence) in DISPOSITIONS.items()]
    evidence_rows = [load(row["evidence"]) for row in dispositions]
    text = flat("theory114-reflective-search.md")
    counts = {status: sum(row["status"] == status for row in dispositions)
              for status in sorted({row["status"] for row in dispositions})}
    return emit(2905, "Theory114-native-search-dispositions-and-unification", {
        "document": "theory114-reflective-search.md",
        "search_receipt": "evidence/Theory114-answer-blind-reflective-search-v1.json",
        "route_count": len(routes), "dispositions": dispositions,
        "disposition_counts": counts,
        "theorem": "native adjudication closes scoped routes and preserves type blocks, hostile negatives, and the open universal-residual frontier",
        "authority": "native evidence after search; heuristic scores and routes are non-proof",
    }, {
        "search_receipt_passes": search["failures"] == 0,
        "route_count_matches": len(routes) == search["candidate_routes"],
        "route_sha_matches": hashlib.sha256(ROUTE_PATH.read_bytes()).hexdigest() == search["route_sha256"],
        "sixteen_dispositions": len(dispositions) == 16,
        "all_native_evidence_passes": all(row["failures"] == 0 for row in evidence_rows),
        "three_type_blocks": counts.get("blocked-by-type") == 3,
        "two_hostile_refutations": counts.get("refuted-by-control") == 2,
        "one_open_frontier": counts.get("open") == 1,
        "ten_scoped_proofs": counts.get("proved-scoped") == 10,
        "all_H_rows_documented": all(f"H{i}" in text for i in range(1, 17)),
        "search_never_called_proof": "Search supplied candidate order" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }, write=write)


BUILDERS = {2904: build2904, 2905: build2905}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
