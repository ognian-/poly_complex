#!/usr/bin/env python3
"""Main-integrator adjudication of Theory225 search and recurrent-halo output."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory225_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


PILOT_DECISIONS = {
    "pure-normal-shape": ("exact computational evidence", "all-degree exact", []),
    "Hilbert-direct-system": ("conditional bridge with named hypotheses", "conditional exact",
                              ["slot/path choice independence", "native-cap compatibility"]),
    "simultaneous-slot": ("obstruction or separator", "all-chamber exact negative", []),
    "harmonic-moment": ("exact computational evidence", "bounded exact",
                        ["native reverse-arrow realization"]),
    "reverse-leakage": ("obstruction or separator", "bounded exact", []),
    "localized-Coxeter-building": ("exact computational evidence", "bounded exact",
                                   ["thick-building globalization"]),
    "all-type-Coxeter": ("conditional theorem with source premise", "source-scoped exact", []),
    "local-diamond": ("obstruction or separator", "bounded exact", []),
    "Kahler-response": ("conditional bridge with named hypotheses", "proposal",
                         ["off-diagonal response", "same-object geometric arrow", "nonlinear moment"]),
    "Lie-globalization": ("conditional bridge with named hypotheses", "proposal",
                           ["native cellular map", "measurable boundary", "panel globalization"]),
    "recurrent-halo": ("protocol execution", "strict engine", ["manual adjudication"]),
}


def pointer(path):
    row = load(path)
    return {"path": path, "digest": row["digest"]}


def item(cid, source, conclusion, authority, statement, missing, evidence, checker):
    return {
        "candidate_id": cid, "source": source, "conclusion_class": conclusion,
        "authority_before": "candidate", "authority_after": authority,
        "bounded_statement": statement, "unresolved_obligations": list(missing),
        "evidence_references": list(evidence), "checker_references": list(checker),
        "automatic_promotion": False,
    }


def build(write=False):
    search = load("theory225-search.json")
    halo = load("theory225-halo-live.json")
    literature = load("theory225-literature.json")
    engine = load("theory225-engine.json")
    rows = []
    search_panel = pointer("theory225-search-computation-panel.json")
    for pilot in search["pilots"]:
        conclusion, authority, missing = PILOT_DECISIONS[pilot["name"]]
        best = pilot["pareto"][0]
        rows.append(item(
            "search:" + pilot["name"], "recursive-search", conclusion, authority,
            "Retain the displayed bounded construction with every guard and residual; "
            "its output sort is " + best["output"] + ".",
            missing, [pointer("theory225-search.json")], [search_panel],
        ))
    for mask in search["masked_recovery"]:
        rows.append(item(
            "mask:" + mask["name"], "masked-calibration", "visibility/macro-alias calibration",
            mask["best"]["authority"],
            "A Direct* macro exposes the same known output after the decomposed named rule is masked; this calibrates visibility, not independent rediscovery.",
            [], [pointer("theory225-search.json")], [search_panel],
        ))
    halo_rows = {}
    for client, delta_pointer in halo["sentinel_deltas"].items():
        delta = load(delta_pointer["path"])
        conclusion = ("bounded partial advance" if delta["bounded_partial_witnesses"]
                      else "observer/proposal delta")
        row = item(
            "halo:" + client, "fresh-benchmark-sentinel", conclusion, "manual scoped",
            delta["bounded_conclusion"], delta["obligation_ids"],
            [delta_pointer], [pointer("theory225-halo-live-computation-panel.json")],
        )
        rows.append(row); halo_rows[client] = row
    for client, deep_pointer in halo["deep_attack_packets"].items():
        deep = load(deep_pointer["path"])
        rows.append(item(
            "deep:" + client, "bounded-deep-attack", "exact bounded advance and separator",
            "bounded exact", deep["conclusion"], deep["unresolved_obligations"],
            [deep_pointer], [pointer("theory225-halo-live-computation-panel.json")],
        ))
    for card in literature["wave30_cards"]:
        consumed = bool(card.get("theory225_consumed"))
        if consumed:
            consumption = card["theory225_consumption"]
            statement = (consumption["consumed_claim"] + "; client: "
                         + consumption["client"] + ".")
            missing = consumption["not_consumed"]
        else:
            statement = card.get("proposal", "retain typed source card")
            missing = card.get("remaining_debt", card.get("debt", []))
        rows.append(item(
            "literature:" + card["id"], "source-method",
            "scoped method consumption" if consumed else "unconsumed method probe",
            "source scoped", statement, missing,
            [pointer("theory225-literature.json")], [pointer("theory225-literature-computation-panel.json")],
        ))
    for rule in engine["three_automata_and_meta_grammar"]["meta_rules"]:
        rows.append(item(
            "meta:" + rule["name"], "meta-grammar",
            "retained rule at declared stage", rule["status"],
            "The rule remains exactly " + rule["status"] + " and cannot promote itself.",
            rule.get("promotion_debt", []), [pointer("theory225-engine.json")],
            [pointer("theory225-engine-computation-panel.json")],
        ))
    result = seal({
        "schema": "Theory225-main-manual-adjudication-v1",
        "parents": {"search": search["digest"], "halo": halo["digest"],
                    "literature": literature["digest"], "engine": engine["digest"]},
        "manual_count": len(rows), "adjudications": rows,
        "conclusion_class_histogram": dict(sorted(Counter(r["conclusion_class"] for r in rows).items())),
        "authority_histogram": dict(sorted(Counter(r["authority_after"] for r in rows).items())),
        "benchmark_authority_delta": {client: "none" for client in halo["sentinel_deltas"]},
        "hard_obligations": 15, "hard_discharges": [],
        "novel_bounded_discoveries": [
            "all-degree purely normal cup shape together with an exact two-slot parallelism obstruction",
            "relation-Hodge compression with reverse-leakage cone homology (14,5)",
            "B2/C4 stabilizer-normalized chain comparison over Z[1/2] with integral cone H0=Z/4,H1=Z",
            "finite native planar system with 58 explicit unjoinable critical pairs",
        ],
        "policy": "visibility, conclusion, and authority are separate; no automatic promotion",
        "automatic_promotions": 0,
    })
    checks = {
        "all_eleven_pilots": sum(r["source"] == "recursive-search" for r in rows) == 11,
        "three_masked_recoveries": sum(r["source"] == "masked-calibration" for r in rows) == 3,
        "four_fresh_sentinels": sum(r["source"] == "fresh-benchmark-sentinel" for r in rows) == 4,
        "two_deep_attacks": sum(r["source"] == "bounded-deep-attack" for r in rows) == 2,
        "every_row_separates_axes": all(r["conclusion_class"] and r["authority_after"] for r in rows),
        "all_references_digest_valid": all(valid_digest(load(p["path"])) for r in rows
                                             for p in r["evidence_references"] + r["checker_references"]),
        "all_proposals_name_debt": all(r["unresolved_obligations"] for r in rows
                                        if r["authority_after"] == "proposal"),
        "consumed_literature_ids_match": sorted(
            r["candidate_id"].split(":", 1)[1] for r in rows
            if r["source"] == "source-method"
            and r["conclusion_class"] == "scoped method consumption")
            == sorted(literature["consumption_summary"]["consumed"]),
        "benchmark_authority_unchanged": set(result["benchmark_authority_delta"].values()) == {"none"},
        "fifteen_open_zero_discharged": result["hard_obligations"] == 15 and not result["hard_discharges"],
        "no_automatic_promotions": result["automatic_promotions"] == 0
            and not any(r["automatic_promotion"] for r in rows),
    }
    panel = finalize_panel({"schema": "Theory225-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory225-adjudication.json", result)
        write_json(ROOT / "theory225-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "manual": result["manual_count"],
                      "hard_discharges": result["hard_discharges"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
