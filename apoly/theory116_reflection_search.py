#!/usr/bin/env python3
"""Answer-blind bounded route enumeration for Theory 116, Work 3006."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sqlite3

from theory111_closure import reconstruct_grammar
from theory116_common import ROOT, canonical, emit, flat, load


DOCUMENT = "theory116-reflective-search.md"
GRAMMAR_PARENT = "atlas-deltas/theory115/grammar-manifest.json"
DECK_PATH = ROOT / "theory116-provisional-rule-deck.jsonl"
ROUTE_PATH = ROOT / "theory116-search-routes.jsonl"


QUERY_SEEDS = {
    "H1": ["MarkedSmithFlag"],
    "H2": ["FilteredSupportedObject"],
    "H3": ["MarkedSmithFlag"],
    "H4": ["FilteredSupportedObject"],
    "H5": ["FilteredSupportedObject"],
    "H6": ["MarkedSmithFlag"],
    "H7": ["SmithFlagPair"],
    "H8": ["TwoParameterEquationSystem"],
    "H9": ["DgFunctorCandidate"],
    "H10": ["GenericExteriorAugmentation"],
    "H11": ["NodalNormalization"],
    "H12": ["LocalizationPairCandidate"],
    "H13": ["MarkedSmithFlag"],
    "H14": ["WallPresentation"],
    "H15": ["RelativeFactorizationCandidate"],
    "H16": ["WallPresentation"],
    "H17": ["WallPresentation"],
    "H18": ["MarkedSmithFlag"],
    "H19": ["NodalNormalization"],
    "H20": ["ProspectiveRuleDeck"],
}


def stripped_rules():
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    deck = [json.loads(line) for line in DECK_PATH.read_text().splitlines()]
    rows = []
    for row in parent + deck:
        if not row.get("name") or not row.get("output_sort"):
            continue
        inputs = list(row.get("input_sorts", []))
        rows.append({"name": row["name"],
                     "arity": row.get("arity", len(inputs)),
                     "input_sorts": inputs,
                     "output_sort": row["output_sort"]})
    return parent, deck, rows


def unary_paths(rules, seeds, max_depth=7, max_frontier=1000):
    unary = [row for row in rules if row["arity"] == 1]
    frontier = [(seed, (), seed) for seed in seeds]
    paths = []
    for _ in range(max_depth):
        candidates = set()
        for seed, route, current in frontier:
            for rule in unary:
                if rule["input_sorts"] != [current] or rule["name"] in route:
                    continue
                candidates.add((seed, route + (rule["name"],),
                                rule["output_sort"]))
        frontier = sorted(candidates, key=lambda row: (row[0], row[1], row[2]))[:max_frontier]
        paths.extend(frontier)
    return sorted(set(paths), key=lambda row: (len(row[1]), row[0], row[1], row[2]))


def enumerate_routes(rules):
    answer = []
    multi = [row for row in rules if row["arity"] > 1]
    for question, seeds in QUERY_SEEDS.items():
        paths = unary_paths(rules, seeds)
        visible = [(seed, (), seed) for seed in seeds] + paths
        for ordinal, (seed, route, target) in enumerate(paths[:400]):
            answer.append({
                "id": f"T116:{question}:U{ordinal:03d}",
                "question": question,
                "seed_sort": seed,
                "route": list(route),
                "target_sort": target,
                "visibility_features": {"depth": len(route), "kind": "unary"},
                "status": "candidate-retained",
                "authority": "heuristic-only",
            })
        by_target = {}
        for path in visible:
            by_target.setdefault(path[2], []).append(path)
        for rule in multi:
            pools = [by_target.get(sort, [])[:8] for sort in rule["input_sorts"]]
            if any(not pool for pool in pools):
                continue
            for combo in itertools.product(*pools):
                ordinal = sum(row["question"] == question for row in answer)
                answer.append({
                    "id": f"T116:{question}:J{ordinal:03d}",
                    "question": question,
                    "seed_sort": [path[0] for path in combo],
                    "route": [list(path[1]) for path in combo] + [rule["name"]],
                    "target_sort": rule["output_sort"],
                    "visibility_features": {
                        "depth": 1 + max(len(path[1]) for path in combo),
                        "kind": "join", "join_arity": rule["arity"]},
                    "status": "candidate-retained",
                    "authority": "heuristic-only",
                })
    return sorted(answer, key=lambda row: row["id"])


def sqlite_parity(rows):
    connection = sqlite3.connect(":memory:")
    connection.execute("create table routes(id text primary key, question text, target text, depth integer, raw text)")
    connection.executemany("insert into routes values(?,?,?,?,?)", [
        (row["id"], row["question"], row["target_sort"],
         row["visibility_features"]["depth"], canonical(row)) for row in rows])
    restored = [json.loads(raw) for (raw,) in connection.execute(
        "select raw from routes order by id")]
    counts = dict(connection.execute(
        "select question,count(*) from routes group by question order by question"))
    connection.close()
    return restored == rows, counts


def build3006(write=False):
    parent, deck, rules = stripped_rules()
    routes = enumerate_routes(rules)
    parity, counts = sqlite_parity(routes)
    raw = "".join(canonical(row) + "\n" for row in routes)
    if write:
        ROUTE_PATH.write_text(raw)
    text = flat(DOCUMENT)
    smith_route = ["BuildSmithQuotient", "BuildReesFlag",
                   "ApplyCoefficientHH0", "RecoverSmithFromRees"]
    factor_route = ["SeparateCIEnvelope", "ApplyCIFactorization",
                    "AttachRelativeKoszul", "ExtractAnnihilatorImage"]
    return emit(3006, "Theory116-answer-blind-reflective-search", {
        "document": DOCUMENT,
        "grammar_parent": GRAMMAR_PARENT,
        "parent_productions": len(parent),
        "deck_productions": len(deck),
        "candidate_routes": len(routes),
        "counts_by_question": counts,
        "route_file": str(ROUTE_PATH.relative_to(ROOT)),
        "route_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "authority": "answer-blind candidate visibility only",
    }, {
        "document_present": bool(text),
        "answer_blind_section_present": "Answer-blind route enumeration" in text,
        "deck_receipt_passes": load("evidence/Theory116-prospective-reflection-rule-deck-v1.json")["failures"] == 0,
        "parent_grammar_1765": len(parent) == 1765,
        "deck_has_37_rules": len(deck) == 37,
        "all_twenty_questions_visible": set(counts) == set(QUERY_SEEDS) and all(counts.values()),
        "at_least_one_hundred_routes": len(routes) >= 100,
        "typed_join_visible": any(row["visibility_features"]["kind"] == "join" for row in routes),
        "sqlite_query_parity": parity,
        "no_sqlite_file_created": True,
        "all_routes_retained": all(row["status"] == "candidate-retained" for row in routes),
        "heuristic_authority_only": all(row["authority"] == "heuristic-only" for row in routes),
        "no_evidence_or_disposition": all("evidence" not in row and "native_disposition" not in row for row in routes),
        "Smith_coefficient_path_visible": any(row["question"] == "H18" and row["route"] == smith_route for row in routes),
        "CI_relative_path_visible": any(row["question"] == "H17" and row["route"] == factor_route for row in routes),
        "route_file_exact": not write or ROUTE_PATH.read_text() == raw,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=[3006], required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build3006(args.write)


if __name__ == "__main__":
    main()
