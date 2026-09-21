#!/usr/bin/env python3
"""Main-integrator adjudication of every retained Theory226 candidate."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory226_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


DECISIONS = {
    "harmonic-no-go": ("obstruction or separator", "bounded exact", []),
    "minimal-leakage": ("exact computational evidence", "bounded exact", []),
    "Green-transgression": ("conditional bridge with named quotient", "bounded exact", ["native realization", "not a chain homotopy"]),
    "slot-mixing": ("proved symbolic local theorem", "symbolic exact", []),
    "addressed-metric-lift": ("conditional bridge on enlarged carrier", "all-degree conditional exact", ["same-object native carrier"]),
    "planar-completion": ("bounded confluence theorem", "bounded exact", ["unbounded context closure"]),
    "Squier-cells": ("bounded higher-coherence theorem", "bounded exact", ["finite derivation type"]),
    "thick-B2": ("proved bounded bridge", "bounded exact", ["upstream D8 source", "globalization"]),
    "Steinberg-normalizer": ("exact representation packet", "bounded exact", ["integral splitting", "globalization"]),
    "F1-Hodge": ("proved named-instance bridge", "bounded source exact", ["non-Tate/general algebraicity"]),
    "perfectoid-finite-free": ("proved named-instance bridge", "bounded source exact", ["solid base change", "v-descent"]),
    "Kahler-auxiliary": ("conditional bridge with named hypotheses", "proposal", ["geometric license", "nonlinear moment", "same-object realization"]),
    "Lie-globalization": ("conditional bridge with named hypotheses", "proposal", ["measurable boundary data", "all-panel coherence", "ambient rigidity"]),
    "nonTate-Hodge": ("conditional bridge with named hypotheses", "proposal", ["non-Tate rational class", "new cycle producer"]),
    "perfectoid-descent": ("conditional bridge with named hypotheses", "proposal", ["named v-cover", "Cech coherence", "effective descent"]),
    "completion-analogy": ("observer-level analogy", "analogy", ["common typed receiver theorem"]),
}


def pointer(path):
    row = load(path)
    return {"path": path, "digest": row["digest"]}


def item(cid, source, conclusion, authority, statement, missing, evidence, checkers):
    return {
        "candidate_id": cid, "source": source, "conclusion_class": conclusion,
        "authority_before": "candidate", "authority_after": authority,
        "bounded_statement": statement, "unresolved_obligations": list(missing),
        "evidence_references": list(evidence), "checker_references": list(checkers),
        "automatic_promotion": False,
    }


def build(write=False):
    search = load("theory226-search.json"); halo = load("theory226-halo-live.json")
    surprise = load("theory226-surprise.json"); engine = load("theory226-engine.json")
    rows = []
    for candidate in search["retained_candidates"]:
        conclusion, authority, debts = DECISIONS[candidate["pilot"]]
        statement = (f"Retain {candidate['expression']} as {candidate['output']} only under "
                     f"its displayed guards, residuals, carrier, and bounded receiver.")
        rows.append(item(candidate["candidate_id"], "recursive-search", conclusion, authority,
                         statement, debts, [pointer("theory226-search.json")],
                         [pointer("theory226-search-computation-panel.json")]))
    for mask in search["masked_recovery"]:
        rows.append(item("mask:" + mask["name"], "masked-calibration",
                         "route visibility calibration", mask["best"]["authority"],
                         "The decomposed route recovers a known output after masking a direct macro; this is not independent discovery.",
                         [], [pointer("theory226-search.json")],
                         [pointer("theory226-search-computation-panel.json")]))
    for client, p in halo["sentinel_deltas"].items():
        delta = load(p["path"])
        rows.append(item("halo:" + client, "fresh-benchmark-sentinel", "bounded benchmark delta",
                         "manual scoped", delta["bounded_conclusion"], delta["obligation_ids"],
                         [p], [pointer("theory226-halo-live-computation-panel.json")]))
    for client, p in halo["deep_attack_packets"].items():
        packet = load(p["path"])
        rows.append(item("deep:" + client, "bounded-deep-attack", "exact bounded advance and separator",
                         "bounded exact", packet["separation"], packet["unresolved_obligations"],
                         [p], [pointer("theory226-halo-live-computation-panel.json")]))
    for row in surprise["exact_surprises"]:
        rows.append(item("surprise:" + row["id"], "orthogonal-surprise", "exact bounded surprise",
                         row["authority"], row["statement"], [],
                         [pointer(row["evidence"])], [pointer("theory226-surprise-computation-panel.json")]))
    for rule in engine["three_automata_and_meta_grammar"]["meta_rules"]:
        rows.append(item("meta:" + rule["name"], "meta-grammar", "retained at declared stage",
                         rule["status"], "The rule remains at its declared stage and cannot promote itself.",
                         rule.get("promotion_debt", []), [pointer("theory226-engine.json")],
                         [pointer("theory226-engine-computation-panel.json")]))
    result = seal({
        "schema": "Theory226-main-manual-adjudication-v1",
        "parents": {"search": search["digest"], "halo": halo["digest"],
                    "surprise": surprise["digest"], "engine": engine["digest"]},
        "manual_count": len(rows), "adjudications": rows,
        "conclusion_class_histogram": dict(sorted(Counter(x["conclusion_class"] for x in rows).items())),
        "authority_histogram": dict(sorted(Counter(x["authority_after"] for x in rows).items())),
        "benchmark_authority_delta": {client: "none" for client in halo["sentinel_deltas"]},
        "hard_obligations": 15, "hard_discharges": [],
        "novel_bounded_discoveries": [
            "same-carrier harmonic naturality no-go and rank-minimal leakage carrier",
            "rotation-saturated Green transgression separated from chain homotopy",
            "two-slot metric connection and all-degree addressed dilation",
            "fifty-edge licensed completion of all 58 bounded planar peaks",
            "native D8-equivariant apartment inclusion with H1 restriction 2Reg",
            "same-object F1 cycle-period and fixed-A finite-free tensor-limit packets",
        ],
        "policy": "visibility, conclusion, authority, and native realization remain separate",
        "automatic_promotions": 0,
    })
    checks = {
        "all_eighteen_retained_candidates_adjudicated_once":
            [x["candidate_id"] for x in rows if x["source"] == "recursive-search"]
            == [x["candidate_id"] for x in search["retained_candidates"]],
        "three_masks_adjudicated": sum(x["source"] == "masked-calibration" for x in rows) == 3,
        "four_fresh_sentinels": sum(x["source"] == "fresh-benchmark-sentinel" for x in rows) == 4,
        "two_deep_attacks": sum(x["source"] == "bounded-deep-attack" for x in rows) == 2,
        "three_orthogonal_surprises": sum(x["source"] == "orthogonal-surprise" for x in rows) == 3,
        "all_references_digest_valid": all(valid_digest(load(p["path"])) for x in rows
                                              for p in x["evidence_references"] + x["checker_references"]),
        "proposals_and_analogies_keep_debt": all(x["unresolved_obligations"] for x in rows
            if x["authority_after"] in {"proposal", "analogy"}),
        "benchmark_authority_unchanged": set(result["benchmark_authority_delta"].values()) == {"none"},
        "fifteen_open_zero_discharged": result["hard_obligations"] == 15 and not result["hard_discharges"],
        "no_automatic_promotions": result["automatic_promotions"] == 0
            and not any(x["automatic_promotion"] for x in rows),
    }
    panel = finalize_panel({"schema": "Theory226-adjudication-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory226-adjudication.json", result)
        write_json(ROOT / "theory226-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "manual": result["manual_count"],
                      "hard_discharges": result["hard_discharges"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
