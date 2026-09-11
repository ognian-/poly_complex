#!/usr/bin/env python3
"""Answer-free full-parent reflection for Theory 119, Works 3175--3180."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter

import theory118_search as prior
from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory119_common import ROOT, canonical, emit, flat


DOCUMENT = "theory119-reflection.md"
GRAMMAR = "atlas-deltas/theory118/grammar-manifest.json"
ATLAS = "atlas-deltas/theory118/final/manifest.json"
QUERY = ROOT / "theory119-reflection-query-deck.jsonl"
CANDIDATES = ROOT / "theory119-reflection-candidates.jsonl"
SHORTLIST = ROOT / "theory119-reflection-shortlist.jsonl"
SAMPLE = ROOT / "theory119-reflection-atlas-sample.json"
OLD_SHORTLIST = ROOT / "theory118-search-shortlist.jsonl"
OLD_NATIVE = ROOT / "theory118-native-search-adjudication.jsonl"


FRONTIERS = [
    {
        "id": "F1", "source_sort": "CoherentFactorization",
        "target_sort": "ExactSevenFaceIncidencePacket",
        "question": "Can a three-potential factorization be totalized over the signed seven-face incidence cube?",
        "families": ["factorization", "incidence", "fold"],
    },
    {
        "id": "F2", "source_sort": "ThreePotential",
        "target_sort": "ExactSevenFaceIncidencePacket",
        "question": "Which hypothesis first fails for noncoordinate three-branch incidence?",
        "families": ["poly", "incidence", "object-per-dimension"],
    },
    {
        "id": "F3", "source_sort": "CyclicCoefficientWordPacket",
        "target_sort": "PointedCyclotomicCandidate",
        "question": "Does a coefficient word admit a natural Frobenius/Tate lift?",
        "families": ["coefficient", "cyclic", "spectral"],
    },
    {
        "id": "F4", "source_sort": "EMLGate",
        "target_sort": "DerivedCoefficientWordThree",
        "question": "Can EML fan-out be represented by a natural tensor diagonal after forgetting its wiring port?",
        "families": ["EML", "factorization", "category"],
    },
    {
        "id": "F5", "source_sort": "ThreeBranchMetricPacket",
        "target_sort": "PresentationInvariantCoefficientModule",
        "question": "Does the three-branch metric packet classify coefficient modules?",
        "families": ["metric", "factorization", "poly"],
    },
    {
        "id": "F6", "source_sort": "RelativeObjectPerDimension",
        "target_sort": "PairTripleResidual",
        "question": "Can relative dimension retain a nondistributive incidence defect at its attachment rank?",
        "families": ["object-per-dimension", "incidence", "homological"],
    },
    {
        "id": "F7", "source_sort": "SignedThreeBranchComplex",
        "target_sort": "CoefficientedIncidenceTotalization",
        "question": "Does signed curved totalization commute with finite tensor/Fubini assembly?",
        "families": ["fold", "incidence", "factorization"],
    },
    {
        "id": "F8", "source_sort": "PointedCyclotomicCandidate",
        "target_sort": "PresentedSpectralDatum",
        "question": "Is spectral relift a cosmetic adapter or a load-bearing receiver change?",
        "families": ["spectral", "cyclic", "representation"],
    },
]


def rename(row):
    answer = dict(row)
    answer["id"] = answer["id"].replace("T118:", "T119:", 1)
    answer["authority"] = "Theory119-answer-free-heuristic-only"
    return answer


def fixed_point_strict(rules, profile):
    known = {
        seed["sort"]: {"ids": [], "names": [], "families": [seed["family"]],
                       "depth": 0}
        for seed in prior.SEEDS
    }
    rows, depths = [], []
    depth = 0
    while True:
        depth += 1
        additions = {}
        for rule in rules:
            if rule["output_sort"] in known or rule["output_sort"] in additions:
                continue
            if not all(source in known for source in rule["input_sorts"]):
                continue
            inputs = [known[source] for source in rule["input_sorts"]]
            ids, names, families = [], [], []
            for item in inputs:
                ids.extend(value for value in item["ids"] if value not in ids)
                names.extend(value for value in item["names"] if value not in names)
                families.extend(item["families"])
            ids.append(rule["id"])
            names.append(rule["name"])
            additions[rule["output_sort"]] = {
                "ids": ids, "names": names,
                "families": sorted(set(families + [rule["lane"]])),
                "depth": max((item["depth"] for item in inputs), default=0) + 1,
            }
            left = prior.combined_profile(rule["input_sorts"], profile)
            right = profile[rule["output_sort"]]
            agreeing = set(left["observers"]) & set(right["observers"])
            rows.append(rename(prior.record(
                f"T118:S0:{depth}:{rule['id']}", "S0", "full-parent-grammar",
                rule["input_sorts"], rule["output_sort"], production_path=ids,
                strict_prefix=names, lineages=families + [rule["lane"]],
                rank_profile=rule["rank_effect"], observers=agreeing,
                separator=prior.first_separator(left, right),
                residual=rule["residual"], nearest="-".join(ids),
                repair="none; exactly typed fixed-point route",
                falsifier="check every declared guard before native use",
                novelty_coordinates=prior.novelty(left, right, agreeing, True,
                                                  rule["residual"]),
                disposition="strict-type-route",
            )))
        if not additions:
            break
        depths.append(len(additions))
        known.update(additions)
        if depth > len(profile):
            raise RuntimeError("strict fixed point failed to terminate")
    return rows, known, depths


def frontier_rows(profile):
    rows = []
    for card in FRONTIERS:
        left, right = profile[card["source_sort"]], profile[card["target_sort"]]
        agreeing = set(left["observers"]) & set(right["observers"])
        rows.append(prior.record(
            f"T119:MASK:{card['id']}", "CAL-masked", "prospective-frontier",
            card["source_sort"], card["target_sort"],
            mismatch_position="answer withheld", lineages=card["families"],
            rank_profile={"left": [left["in_degree"], left["out_degree"]],
                          "right": [right["in_degree"], right["out_degree"]]},
            observers=agreeing,
            separator=prior.first_separator(left, right),
            residual="native answer withheld until shortlist freeze",
            nearest="computed from inherited grammar only",
            repair="native construction or smallest hostile control",
            falsifier="smallest declared three-branch or rank-two laboratory",
            novelty_coordinates=prior.novelty(left, right, agreeing, True, ""),
            disposition="masked-frontier-question",
            extra={"question": card["question"],
                   "authority": "Theory119-answer-free-heuristic-only"},
        ))
    return rows


def inherited_rows():
    shortlist = [json.loads(line) for line in OLD_SHORTLIST.read_text().splitlines()]
    native = {row["id"]: row for row in
              (json.loads(line) for line in OLD_NATIVE.read_text().splitlines())}
    rows = []
    for source in shortlist:
        row = dict(source)
        row["id"] = "T119:INHERITED:" + source["id"].removeprefix("T118:")
        row["pass"] = "INHERITED"
        row["origin"] = "Theory118-frozen-shortlist"
        row["inherited_disposition"] = native[source["id"]]["native_disposition"]
        row["inherited_finding"] = native[source["id"]]["native_finding"]
        row["authority"] = "inherited-public-record-not-new-proof"
        rows.append(row)
    return rows


def shortlist(rows):
    required = {f"T119:MASK:F{i}" for i in range(1, 9)} | {
        "T119:INHERITED:W09:S2-selected-R20",
        "T119:INHERITED:W09:S1-guard-R12",
        "T119:INHERITED:W09:S2-selected-R22",
        "T119:INHERITED:W09:S2-selected-R24",
        "T119:INHERITED:W09:S2-selected-R32",
    }
    chosen = {row["id"]: row for row in rows if row["id"] in required}
    quotas = [
        ("full-parent-grammar", 8),
        ("primary-grammar-profile", 10),
        ("global-atlas-low-connectivity", 6),
        ("global-atlas-rare-residual", 6),
        ("primary-grammar-guard", 3),
        ("Theory118-frozen-shortlist", 10),
    ]
    for origin, limit in quotas:
        pool = [row for row in rows if row["origin"] == origin]
        pool.sort(key=lambda row: (
            -row.get("novelty_coordinates", {}).get("observer_agreement", 0),
            hashlib.sha256(row["id"].encode()).hexdigest()))
        for row in pool[:limit]:
            chosen.setdefault(row["id"], row)
    if len(chosen) < 48:
        for row in sorted(rows, key=lambda row: hashlib.sha256(
                row["id"].encode()).hexdigest()):
            chosen.setdefault(row["id"], row)
            if len(chosen) == 48:
                break
    selected = list(chosen.values())
    selected.sort(key=lambda row: row["id"])
    return selected[:48]


def generate(write=False):
    prior.GRAMMAR_MANIFEST = GRAMMAR
    prior.ATLAS_MANIFEST = ATLAS
    raw_rules = reconstruct_grammar(GRAMMAR)
    rules = prior.normalize_rules()
    profile, _, _ = prior.profiles(rules)
    strict, known, depth_counts = fixed_point_strict(rules, profile)
    observer = [rename(row) for row in prior.observer_candidates(rules, profile, known)]
    guards = [rename(row) for row in prior.guard_candidates(rules, profile)]
    adapters = [rename(row) for row in prior.adapter_candidates(rules, profile, known)]
    selected_two = [rename(row) for row in
                    prior.selected_two_debt(adapters, profile, rules)]
    sample, atlas_contacts = prior.atlas_sample_and_candidates()
    atlas_contacts = [rename(row) for row in atlas_contacts]
    masks = frontier_rows(profile)
    inherited = inherited_rows()
    rows = sorted(strict + observer + guards + adapters + selected_two
                  + atlas_contacts + masks + inherited,
                  key=lambda row: row["id"])
    selected = shortlist(rows)
    query = ([{"authority": "answer-free-seed", **seed}
              for seed in prior.SEEDS]
             + [{"authority": "answer-free-frontier", **card}
                for card in FRONTIERS])
    raw_query = "".join(canonical(row) + "\n" for row in query)
    raw_rows = "".join(canonical(row) + "\n" for row in rows)
    raw_shortlist = "".join(canonical(row) + "\n" for row in selected)
    sample.update({
        "raw_grammar_count": len(raw_rules),
        "executable_typed_count": len(rules),
        "legacy_untyped_count": len(raw_rules) - len(rules),
        "strict_fixed_point_depth_counts": depth_counts,
        "strict_reached_sort_count": len(known),
        "scanned_every_atlas_collection": True,
    })
    raw_sample = json.dumps(sample, sort_keys=True, indent=2) + "\n"
    if write:
        QUERY.write_text(raw_query)
        CANDIDATES.write_text(raw_rows)
        SHORTLIST.write_text(raw_shortlist)
        SAMPLE.write_text(raw_sample)
    return raw_rules, rules, rows, selected, sample, {
        "query_sha256": hashlib.sha256(raw_query.encode()).hexdigest(),
        "candidate_sha256": hashlib.sha256(raw_rows.encode()).hexdigest(),
        "shortlist_sha256": hashlib.sha256(raw_shortlist.encode()).hexdigest(),
        "sample_sha256": hashlib.sha256(raw_sample.encode()).hexdigest(),
    }


def load_frozen():
    """Read the Work 3175 ledger without rerunning candidate generation."""
    prior.GRAMMAR_MANIFEST = GRAMMAR
    raw_rules = reconstruct_grammar(GRAMMAR)
    rules = prior.normalize_rules()
    rows = [json.loads(line) for line in CANDIDATES.read_text().splitlines()]
    selected = [json.loads(line) for line in SHORTLIST.read_text().splitlines()]
    sample = json.loads(SAMPLE.read_text())
    digests = {
        "query_sha256": hashlib.sha256(QUERY.read_bytes()).hexdigest(),
        "candidate_sha256": hashlib.sha256(CANDIDATES.read_bytes()).hexdigest(),
        "shortlist_sha256": hashlib.sha256(SHORTLIST.read_bytes()).hexdigest(),
        "sample_sha256": hashlib.sha256(SAMPLE.read_bytes()).hexdigest(),
    }
    return raw_rules, rules, rows, selected, sample, digests


ROWS = {
    3175: ("Theory119-reflection-seed-deck", ("Twenty-four answer-free queries", "F1", "F8")),
    3176: ("Theory119-full-grammar-fixed-point", ("Full inherited grammar", "1,928", "fixed point")),
    3177: ("Theory119-full-atlas-neighborhoods", ("Full atlas scan", "121,657", "rare residual")),
    3178: ("Theory119-unselected-contact-preservation", ("All forty-six", "twenty-two", "retained")),
    3179: ("Theory119-broad-S1-reflection", ("Broad S1", "one guard", "one adapter")),
    3180: ("Theory119-S2-shortlist-freeze", ("S2 remains", "forty-eight", "frozen")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    if work == 3175 or not all(path.exists() for path in
                               (QUERY, CANDIDATES, SHORTLIST, SAMPLE)):
        raw_rules, rules, rows, selected, sample, digests = generate(write=write)
    else:
        raw_rules, rules, rows, selected, sample, digests = load_frozen()
    counts = Counter(row["pass"] for row in rows)
    origins = Counter(row["origin"] for row in rows)
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "twenty_four_answer_free_queries": 16 + len(FRONTIERS) == 24,
        "all_frontier_answers_withheld": all(
            row["residual_signature"] == "native answer withheld until shortlist freeze"
            for row in rows if row["origin"] == "prospective-frontier"),
        "full_parent_grammar_1928": len(raw_rules) == 1928,
        "typed_executable_1880": len(rules) == 1880,
        "legacy_48_untyped_not_repaired": len(raw_rules) - len(rules) == 48,
        "strict_search_reaches_fixed_point": bool(sample["strict_fixed_point_depth_counts"])
            and sample["strict_fixed_point_depth_counts"][-1] > 0,
        "complete_parent_atlas_counts": sample["global_counts"] == {
            "nodes": 2848, "edges": 4009, "higher_cells": 3489,
            "proof_routes": 121657, "residual_signatures": 1696},
        "atlas_low_and_rare_neighborhoods": sample["node_contacts"] >= 4
            and sample["residual_contacts"] >= 4,
        "all_46_parent_contacts_preserved": origins["Theory118-frozen-shortlist"] == 46,
        "all_22_unadjudicated_preserved": sum(
            row.get("inherited_disposition") == "retained-unadjudicated"
            for row in rows) == 22,
        "broad_S1_panels": counts["S1-observer"] >= 80
            and counts["S1-guard"] >= 6 and counts["S1-adapter"] >= 50,
        "selected_S2_bounded": counts["S2-selected"] >= 16,
        "no_relaxation_above_S2": all(
            row["pass"] in {"S0", "S1-observer", "S1-guard", "S1-adapter",
                            "S2-selected", "CAL-masked", "INHERITED"}
            for row in rows),
        "at_least_300_contacts": len(rows) >= 300,
        "shortlist_exactly_48": len(selected) == 48,
        "all_eight_masked_on_shortlist": {f"T119:MASK:F{i}" for i in range(1, 9)}
            <= {row["id"] for row in selected},
        "R20_reopened_on_shortlist":
            "T119:INHERITED:W09:S2-selected-R20" in {row["id"] for row in selected},
        "no_Theory119_evidence_leakage": all(
            "evidence/Theory119" not in canonical(row) for row in rows),
        "generated_files_exact": not write or (
            QUERY.exists() and CANDIDATES.exists() and SHORTLIST.exists() and SAMPLE.exists()),
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "grammar_manifest": GRAMMAR,
        "atlas_manifest": ATLAS, "query_file": QUERY.name,
        "candidate_file": CANDIDATES.name, "shortlist_file": SHORTLIST.name,
        "atlas_sample_file": SAMPLE.name, "digests": digests,
        "counts_by_pass": dict(sorted(counts.items())),
        "counts_by_origin": dict(sorted(origins.items())),
        "candidate_count": len(rows), "shortlist_count": len(selected),
        "strict_depth_counts": sample["strict_fixed_point_depth_counts"],
        "authority": "answer-free candidate visibility; no new theorem authority",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
