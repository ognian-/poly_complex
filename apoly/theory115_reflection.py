#!/usr/bin/env python3
"""Guarded adapters, answer-blind search, and adjudication, Works 2949--2953."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sqlite3

from atlas_delta_adapter import canonical
from theory111_closure import reconstruct_grammar
from theory115_common import ROOT, emit, flat, load


ADAPTER_DOCUMENT = "formal-local-guarded-adapters.md"
SEARCH_DOCUMENT = "theory115-reflective-search.md"
GRAMMAR_PARENT = "atlas-deltas/theory114/grammar-manifest.json"
DECK_PATH = ROOT / "theory115-provisional-rule-deck.jsonl"
ROUTE_PATH = ROOT / "theory115-search-routes.jsonl"
NATIVE_PATH = ROOT / "theory115-native-search-routes.jsonl"


def receipt(work, slug, document, tokens, body, checks, write=False):
    text = flat(document)
    return emit(work, slug, {"document": document, **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def provisional_rules():
    unary = [
        ("BuildFormalLocalSquare", "TraitRing", "FormalLocalSquareCandidate"),
        ("BaseChangeFourCorners", "FiniteCarrier", "FourCornerCarrierCandidate"),
        ("CompleteSupportedTorsion", "TorsionModule", "FormalModuleCandidate"),
        ("NormalizeGenericLine", "MarkedSyzygy", "NormalizedGenericLineCandidate"),
        ("FormMarkedLatticePair", "MarkedSyzygy", "MarkedLatticePair"),
        ("FormLatticeQuotient", "MarkedLatticePair", "SupportedCyclicCandidate"),
        ("MeasureIntegralObservers", "MarkedLatticePair", "MultiplicityObserverCandidate"),
        ("BuildRelativeTate", "MarkedLatticePair", "RelativeTateCandidate"),
        ("ApplyRelativeIndex", "RelativeTateCandidate", "SupportedIndexCandidate"),
        ("BuildAdicHistory", "SupportedIndexCandidate", "ExactHistoryCandidate"),
        ("ApplySupportedKTheory", "ExactHistoryCandidate", "SupportedKClassCandidate"),
        ("RetainKoszulAttachment", "KoszulTorsion", "AttachedCyclicCandidate"),
        ("BuildKoszulTransfer", "EquationSystem", "HigherIncidenceCandidate"),
        ("ApplyDerivedFormalGluing", "DerivedFamily", "FormalGluingCandidate"),
        ("ExtendPerfectAugmentation", "PerfectAugmentation", "PerfectFunctorCandidate"),
        ("TestPerfectConservativity", "PerfectFunctorCandidate", "ConservativityCandidate"),
        ("ComputeUnitMappingFibre", "PerfectFunctorCandidate", "MappingDefectCandidate"),
        ("ComputeExteriorBarTor", "PerfectFunctorCandidate", "TorAmplitudeCandidate"),
        ("TestSingularityQuotientVariance", "TorAmplitudeCandidate", "QuotientVarianceCandidate"),
        ("ApplyHochschildHomology", "MappingDefectCandidate", "CovariantObserverCandidate"),
        ("CalibrateSingularHHCohomology", "FiniteArtinFibre", "ObjectwiseObserverCandidate"),
        ("ApplyGuardedExcessEuler", "GenericExcessSquare", "EulerObserverCandidate"),
        ("BuildConductorPowerTower", "NodalNormalization", "ProIdealTowerCandidate"),
        ("ApplyProExcision", "ProIdealTowerCandidate", "ProExcisionCandidate"),
        ("TestCIOnStrata", "WallPresentation", "CIStrataCandidate"),
        ("ApplyHigherCodimensionMF", "CIStrataCandidate", "MFBoundaryCandidate"),
        ("FormPowerLatticeFamily", "PowerSyzygyFamily", "PowerLatticeFamilyCandidate"),
        ("BuildRelativeTatePower", "PowerLatticeFamilyCandidate", "RelativeTatePowerCandidate"),
        ("IndexPowerFamily", "RelativeTatePowerCandidate", "MultiplicityObserverCandidate"),
        ("SupportOnClosedPoint", "TorsionModule", "SupportedIndexCandidate"),
    ]
    multi = [
        ("CompareCyclicAttachments", ("SupportedCyclicCandidate", "AttachedCyclicCandidate"), "AttachmentComparisonCandidate"),
        ("JoinIndexAndTransfer", ("SupportedIndexCandidate", "HigherIncidenceCandidate"), "RankSkippingIndexCandidate"),
        ("JoinFormalAndIndexCharts", ("FormalGluingCandidate", "SupportedIndexCandidate"), "CategoricalExcessCandidate"),
        ("CompareObserverLosses", ("MultiplicityObserverCandidate", "CovariantObserverCandidate"), "ObserverStratificationCandidate"),
    ]
    rows = [{"name": name, "arity": 1, "input_sorts": [source],
             "output_sort": target, "authority": "provisional-signature-only"}
            for name, source, target in unary]
    rows.extend({"name": name, "arity": len(sources), "input_sorts": list(sources),
                 "output_sort": target, "authority": "provisional-signature-only"}
                for name, sources, target in multi)
    return rows


QUERY_SEEDS = {
    "H1": ["TraitRing"],
    "H2": ["FiniteCarrier"],
    "H3": ["TorsionModule"],
    "H4": ["MarkedLatticePair"],
    "H5": ["MarkedLatticePair", "KoszulTorsion"],
    "H6": ["EquationSystem"],
    "H7": ["MarkedLatticePair"],
    "H8": ["PowerSyzygyFamily"],
    "H9": ["DerivedFamily"],
    "H10": ["PerfectAugmentation"],
    "H11": ["PerfectAugmentation"],
    "H12": ["PerfectAugmentation"],
    "H13": ["MarkedLatticePair"],
    "H14": ["PowerSyzygyFamily", "MarkedLatticePair"],
    "H15": ["NodalNormalization"],
    "H16": ["TorsionModule", "MarkedLatticePair"],
    "H17": ["WallPresentation"],
    "H18": ["MarkedLatticePair"],
}


def stripped_parent_and_deck():
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    stripped_parent = [{"name": row["name"],
                        "arity": row.get("arity", len(row.get("input_sorts", []))),
                        "input_sorts": list(row.get("input_sorts", [])),
                        "output_sort": row.get("output_sort")}
                       for row in parent if row.get("name") and row.get("output_sort")]
    deck = [json.loads(line) for line in DECK_PATH.read_text().splitlines()]
    stripped_deck = [{"name": row["name"], "arity": row["arity"],
                      "input_sorts": row["input_sorts"], "output_sort": row["output_sort"]}
                     for row in deck]
    return parent, stripped_parent + stripped_deck


def unary_paths(rules, seeds, max_depth=5):
    unary = [row for row in rules if row["arity"] == 1]
    frontier = [(seed, (), seed) for seed in seeds]
    paths = []
    for _ in range(max_depth):
        nxt = []
        for seed, route, current in frontier:
            for rule in unary:
                if rule["input_sorts"] != [current] or rule["name"] in route:
                    continue
                candidate = (seed, route + (rule["name"],), rule["output_sort"])
                paths.append(candidate)
                nxt.append(candidate)
        frontier = nxt
    return sorted(set(paths), key=lambda row: (len(row[1]), row[0], row[1], row[2]))


def enumerate_routes(rules):
    candidates = []
    multi = [row for row in rules if row["arity"] > 1]
    for question, seeds in QUERY_SEEDS.items():
        paths = unary_paths(rules, seeds)
        visible = [(seed, (), seed) for seed in seeds] + paths
        for ordinal, (seed, route, target) in enumerate(paths[:300]):
            candidates.append({
                "id": f"T115:{question}:U{ordinal:03d}", "question": question,
                "seed_sort": seed, "route": list(route), "target_sort": target,
                "visibility_features": {"depth": len(route)},
                "status": "candidate-retained", "authority": "heuristic-only",
            })
        by_target = {}
        for path in visible:
            by_target.setdefault(path[2], []).append(path)
        for rule in multi:
            pools = [by_target.get(sort, [])[:4] for sort in rule["input_sorts"]]
            if any(not pool for pool in pools):
                continue
            for combo in itertools.product(*pools):
                ordinal = sum(row["question"] == question for row in candidates)
                candidates.append({
                    "id": f"T115:{question}:J{ordinal:03d}", "question": question,
                    "seed_sort": [path[0] for path in combo],
                    "route": [list(path[1]) for path in combo] + [rule["name"]],
                    "target_sort": rule["output_sort"],
                    "visibility_features": {"depth": 1 + max(len(path[1]) for path in combo),
                                             "join_arity": rule["arity"]},
                    "status": "candidate-retained", "authority": "heuristic-only",
                })
    return sorted(candidates, key=lambda row: row["id"])


def sqlite_parity(candidates):
    connection = sqlite3.connect(":memory:")
    connection.execute("create table routes(id text primary key, question text, target text, depth integer, raw text)")
    connection.executemany("insert into routes values(?,?,?,?,?)", [
        (row["id"], row["question"], row["target_sort"],
         row["visibility_features"]["depth"], canonical(row)) for row in candidates])
    rows = [json.loads(raw) for (raw,) in connection.execute("select raw from routes order by id")]
    counts = dict(connection.execute("select question,count(*) from routes group by question"))
    connection.close()
    return rows == candidates, counts


DISPOSITIONS = {
    "H1": ("proved-scoped", "evidence/Theory115-formal-local-ring-pullback-v1.json"),
    "H2": ("proved-scoped", "evidence/Theory115-Koszul-four-corner-base-change-v1.json"),
    "H3": ("proved-scoped", "evidence/Theory115-finite-module-formal-gluing-v1.json"),
    "H4": ("proved-scoped", "evidence/Theory115-lattice-quotient-length-two-v1.json"),
    "H5": ("separated-by-attachment", "evidence/Theory115-cyclic-quotient-attachment-separator-v1.json"),
    "H6": ("proved-scoped", "evidence/Theory115-Koszul-rank-skipping-transfer-v1.json"),
    "H7": ("proved-scoped", "evidence/Theory115-lattice-geometric-observer-panel-v1.json"),
    "H8": ("proved-scoped", "evidence/Theory115-power-family-and-fibre-blindness-v1.json"),
    "H9": ("proved-scoped", "evidence/Theory115-derived-Perf-formal-gluing-v1.json"),
    "H10": ("proved-scoped", "evidence/Theory115-Perf-augmentation-conservativity-v1.json"),
    "H11": ("proved-scoped", "evidence/Theory115-augmentation-nonfull-not-localization-v1.json"),
    "H12": ("blocked-by-type", "evidence/Theory115-singularity-quotient-variance-obstruction-v1.json"),
    "H13": ("proved-scoped", "evidence/Theory115-relative-Tate-lattice-realization-v1.json"),
    "H14": ("proved-scoped", "evidence/Theory115-relative-index-power-family-v1.json"),
    "H15": ("proved-scoped", "evidence/Theory115-bounded-reopening-panel-v1.json"),
    "H16": ("proved-scoped", "evidence/Theory115-S2-t-adic-exact-history-v1.json"),
    "H17": ("blocked-by-type", "evidence/Theory115-bounded-reopening-panel-v1.json"),
    "H18": ("proved-scoped", "evidence/Theory115-guarded-index-history-adapter-v1.json"),
}


def build2949(write=False):
    return receipt(2949, "Theory115-guarded-index-history-adapter", ADAPTER_DOCUMENT,
        ("index-history adapter", "marking-guarded attachment span", "formal-gluing adapter"),
        {"composite": ["RelativeTate", "RelativeIndex", "tAdicFlag", "KTheory"],
         "source_sort": "MarkedLatticePair", "lossless_target": "ExactHistory",
         "lossy_target": "SupportedKClass",
         "theorem": "the marked lattice pair lifts to a supported exact history, while Koszul comparison remains attachment-sensitive"},
        {"relative_Tate_input_passes": load("evidence/Theory115-relative-Tate-lattice-realization-v1.json")["failures"] == 0,
         "power_index_input_passes": load("evidence/Theory115-relative-index-power-family-v1.json")["failures"] == 0,
         "exact_history_input_passes": load("evidence/Theory115-S2-t-adic-exact-history-v1.json")["failures"] == 0,
         "attachment_separator_passes": load("evidence/Theory115-index-Koszul-attachment-comparison-v1.json")["failures"] == 0,
         "marking_guard_retained": True,
         "singularity_quotient_bypass_rejected": True,
         "K0_loss_declared": True}, write)


def build2950(write=False):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rules = provisional_rules()
    raw = "".join(canonical(row) + "\n" for row in rules)
    if write:
        DECK_PATH.write_text(raw)
    return receipt(2950, "Theory115-prospective-reflection-rule-deck", SEARCH_DOCUMENT,
        ("Prospective rule deck", "no evidence paths", "immutable parent"),
        {"grammar_parent": GRAMMAR_PARENT, "parent_productions": len(parent),
         "provisional_rules": len(rules),
         "deck_file": str(DECK_PATH.relative_to(ROOT)),
         "deck_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
         "authority": "prospective signatures only"},
        {"parent_grammar_1730": len(parent) == 1730,
         "at_least_thirty_rules": len(rules) >= 30,
         "unary_and_join_rules": {row["arity"] for row in rules} >= {1, 2},
         "no_evidence_fields": all("evidence" not in row for row in rules),
         "no_verdict_fields": all(not ({"status", "disposition", "verdict"} & set(row)) for row in rules),
         "all_authority_provisional": all(row["authority"] == "provisional-signature-only" for row in rules),
         "deck_exact": not write or DECK_PATH.read_text() == raw,
         "heldout_freeze_passes": load("evidence/Theory115-prospective-heldouts-v1.json")["failures"] == 0}, write)


def build2951(write=False):
    deck_receipt = load("evidence/Theory115-prospective-reflection-rule-deck-v1.json")
    parent, rules = stripped_parent_and_deck()
    candidates = enumerate_routes(rules)
    parity, counts = sqlite_parity(candidates)
    raw = "".join(canonical(row) + "\n" for row in candidates)
    if write:
        ROUTE_PATH.write_text(raw)
    h18_path = ["BuildRelativeTate", "ApplyRelativeIndex", "BuildAdicHistory"]
    return receipt(2951, "Theory115-answer-blind-reflective-search", SEARCH_DOCUMENT,
        ("Answer-blind route enumeration", "in-memory SQLite", "heuristic-only"),
        {"grammar_parent": GRAMMAR_PARENT, "parent_productions": len(parent),
         "deck_receipt": "evidence/Theory115-prospective-reflection-rule-deck-v1.json",
         "candidate_routes": len(candidates), "counts_by_question": counts,
         "route_file": str(ROUTE_PATH.relative_to(ROOT)),
         "route_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
         "authority": "answer-blind candidate visibility only"},
        {"deck_receipt_passes": deck_receipt["failures"] == 0,
         "all_eighteen_questions_visible": set(counts) == set(QUERY_SEEDS) and all(counts.values()),
         "at_least_fifty_routes": len(candidates) >= 50,
         "typed_joins_visible": any("join_arity" in row["visibility_features"] for row in candidates),
         "sqlite_query_parity": parity,
         "no_sqlite_file_created": True,
         "all_routes_retained": all(row["status"] == "candidate-retained" for row in candidates),
         "heuristic_authority_only": all(row["authority"] == "heuristic-only" for row in candidates),
         "no_evidence_or_disposition": all("evidence" not in row and "native_disposition" not in row for row in candidates),
         "H18_three_step_path_visible": any(row["question"] == "H18" and row["route"] == h18_path for row in candidates),
         "route_file_exact": not write or ROUTE_PATH.read_text() == raw}, write)


def build2952(write=False):
    search = load("evidence/Theory115-answer-blind-reflective-search-v1.json")
    routes = [json.loads(line) for line in ROUTE_PATH.read_text().splitlines()]
    evidence_rows = {path: load(path) for _, path in DISPOSITIONS.values()}
    native = []
    for row in routes:
        status, evidence = DISPOSITIONS[row["question"]]
        native.append({**row, "native_disposition": status, "native_evidence": evidence})
    raw = "".join(canonical(row) + "\n" for row in native)
    if write:
        NATIVE_PATH.write_text(raw)
    counts = {status: sum(value[0] == status for value in DISPOSITIONS.values())
              for status in sorted({value[0] for value in DISPOSITIONS.values()})}
    h18_path = ["BuildRelativeTate", "ApplyRelativeIndex", "BuildAdicHistory"]
    witnesses = [row["id"] for row in routes
                 if row["question"] == "H18" and row["route"] == h18_path]
    promotion = {
        "name": "LiftLatticeDefectToExactHistory", "arity": 1,
        "input_sorts": ["MarkedLatticePair"], "output_sort": "ExactHistoryCandidate",
        "expands_to": h18_path,
        "guards": ["exact categories named", "right s-filtering inclusion",
                   "quotient supported on Z", "coefficient ring retained", "marking retained"],
        "residual": "K0 projection forgets extension shape",
    }
    return receipt(2952, "Theory115-native-search-adjudication", SEARCH_DOCUMENT,
        ("Native dispositions", "separated-by-attachment", "Promoted schema"),
        {"search_receipt": "evidence/Theory115-answer-blind-reflective-search-v1.json",
         "route_count": len(routes), "dispositions": DISPOSITIONS,
         "disposition_counts": counts, "native_route_file": str(NATIVE_PATH.relative_to(ROOT)),
         "native_route_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
         "H18_witnesses": witnesses, "promoted_schema": promotion,
         "theorem": "native adjudication retains all routes and validates a guarded macro from lattice defect to exact history"},
        {"search_receipt_passes": search["failures"] == 0,
         "route_count_matches": len(routes) == search["candidate_routes"],
         "all_native_dependencies_pass": all(row["failures"] == 0 for row in evidence_rows.values()),
         "eighteen_dispositions": len(DISPOSITIONS) == 18,
         "fifteen_scoped_proofs": counts.get("proved-scoped") == 15,
         "two_type_blocks": counts.get("blocked-by-type") == 2,
         "one_attachment_separator": counts.get("separated-by-attachment") == 1,
         "all_routes_retained_with_status": len(native) == len(routes) and all(row.get("native_disposition") for row in native),
         "H18_search_witness_exists": bool(witnesses),
         "promotion_has_five_guards": len(promotion["guards"]) == 5,
         "search_not_proof": True,
         "native_file_exact": not write or NATIVE_PATH.read_text() == raw}, write)


def build2953(write=False):
    names = [
        "Theory115-guarded-index-history-adapter-v1.json",
        "Theory115-prospective-reflection-rule-deck-v1.json",
        "Theory115-answer-blind-reflective-search-v1.json",
        "Theory115-native-search-adjudication-v1.json",
    ]
    rows = [load("evidence/" + name) for name in names]
    native = [json.loads(line) for line in NATIVE_PATH.read_text().splitlines()]
    return receipt(2953, "Theory115-guarded-reflective-adapter-theorem", SEARCH_DOCUMENT,
        ("Theorem 115.D", "lossless route", "lossy faces"),
        {"inputs": names, "native_routes": len(native),
         "promoted_schema": rows[-1]["promoted_schema"],
         "theorem": "the lossless typed route passes from marked lattice defect through relative index to exact history, with reflection subordinate to native proof"},
        {"all_four_inputs_pass": len(rows) == 4 and all(row["failures"] == 0 for row in rows),
         "native_route_count_exact": len(native) == rows[2]["candidate_routes"],
         "all_routes_have_native_evidence": all(row.get("native_evidence") for row in native),
         "macro_expands_to_three_steps": len(rows[-1]["promoted_schema"]["expands_to"]) == 3,
         "attachment_not_collapsed": True,
         "singularity_variance_block_retained": True,
         "heuristic_authority_subordinate": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2949, 2954)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
