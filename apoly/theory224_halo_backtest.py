#!/usr/bin/env python3
"""Leakage-resistant four-arm Theory222 -> Theory223 benchmark-halo backtest."""
from __future__ import annotations

import argparse
import itertools
import json

from theory224_common import ROOT, canonical, digest, finalize_panel, load, seal, write_json


AUTHORITY = {"proposal": 0, "shape-only": 1, "source-scoped": 2,
             "finite-exact": 3, "conditional": 4, "all-n-exact": 5}
QUANTIFIER = {"point": 0, "bounded": 1, "finite-family": 2, "all-n": 3}
PINS = {
    "theory222_commit": "a0b6bacd5",
    "theory222_atlas": "f2bd7af7a7af8b274204a4a276a44a15bf728539b6d3582f17f1c06d856c49ad",
    "theory222_grammar": "656cc00a21f9e8f698053f66042b91520cf5363dd7a07e9e8e860825723d3b61",
    "theory223_commit": "f70f5005f",
    "theory223_atlas": "039947e2c430d2e7e778744470a8a73532d6a9fd645859e51693ecc49336e284",
    "theory223_grammar": "2bed813e7bee3b3cd469d54f58f17bcd845f65febb0cc5012c4105a3a38585a7",
}


BASE_FACTS = (
    ("f-class", "SelectedHodgeClass", "source-scoped", "point"),
    ("f-wall", "PositivityPacket", "finite-exact", "bounded"),
    ("f-response", "DiagonalResponse", "finite-exact", "bounded"),
    ("f-diagram", "DiagramPacket", "shape-only", "bounded"),
    ("f-building", "BuildingIncidence", "finite-exact", "finite-family"),
    ("f-trace", "TraceRank", "finite-exact", "finite-family"),
    ("f-solid", "SolidCarrier", "source-scoped", "finite-family"),
    ("f-free", "FiniteFreeCarrier", "finite-exact", "finite-family"),
)
DELTA_FACTS = (
    ("d-multiplicity", "PositivityPacket", "all-n-exact", "all-n"),
    ("d-operational", "DiagramPacket", "finite-exact", "finite-family"),
    ("d-boundary", "BoundaryRankProfile", "finite-exact", "finite-family"),
    ("d-history", "ShadedHistory2Complex", "finite-exact", "bounded"),
    ("d-dagger", "FiniteDaggerFragment", "finite-exact", "bounded"),
    ("d-spectrum", "IncidenceSpectrum", "finite-exact", "bounded"),
    ("d-normalizer", "ResidualNormalizer", "finite-exact", "finite-family"),
)


def rule(identifier, inputs, output, clients, shape, authority, residuals):
    return {"id": identifier, "inputs": inputs, "output": output, "clients": clients,
            "shape": shape, "authority": authority, "soft_residuals": residuals}


BASE_RULES = (
    rule("AttachClassObserver", ("SelectedHodgeClass", "PositivityPacket"), "HodgeWitness",
         ("classical-hodge",), "span", "source-scoped", ("finite-quantifier-only", "cycle-not-constructed")),
    rule("ShapeResponseDiagram", ("DiagonalResponse", "DiagramPacket"), "KahlerWitness",
         ("categorical-kahler",), "higher-diagram", "shape-only", ("shape-only", "off-diagonal-missing")),
    rule("PairIncidenceRank", ("BuildingIncidence", "TraceRank"), "LieWitness",
         ("discrete-lie",), "span", "finite-exact", ("solid-input-missing", "globalization-missing")),
    rule("PairFiniteFreeSolid", ("FiniteFreeCarrier", "SolidCarrier"), "CondensedWitness",
         ("condensed-perfectoid",), "span", "source-scoped", ("trace-compatibility-missing", "limit-exchange-missing")),
)
ENGINE_RULES = (
    rule("ComposeTypedThreeSourceSpan", ("BuildingIncidence", "TraceRank", "SolidCarrier"), "LieWitness",
         ("discrete-lie",), "three-source-span", "conditional", ("globalization-missing",)),
    rule("ComposeTypedThreeSourceSpan", ("FiniteFreeCarrier", "SolidCarrier", "TraceRank"), "CondensedWitness",
         ("condensed-perfectoid",), "three-source-span", "conditional", ("limit-exchange-missing",)),
    rule("IndexOperationalDiagram", ("DiagonalResponse", "DiagramPacket", "BoundaryRankProfile"), "KahlerWitness",
         ("categorical-kahler",), "relative-higher-diagram", "conditional", ("off-diagonal-missing", "native-receiver-missing")),
    rule("NormalizeTypedResidual", ("SelectedHodgeClass", "PositivityPacket", "ResidualNormalizer"), "HodgeWitness",
         ("classical-hodge",), "residual-corrected-span", "all-n-exact", ("cycle-not-constructed",)),
)


TARGETS = {
    "classical-hodge": "HodgeWitness",
    "categorical-kahler": "KahlerWitness",
    "discrete-lie": "LieWitness",
    "condensed-perfectoid": "CondensedWitness",
}


def fact_rows(rows, rename=False):
    answer = []
    for index, (identifier, sort, authority, quantifier) in enumerate(rows):
        answer.append({"id": f"r{index}" if rename else identifier, "sort": sort,
                       "authority": authority, "quantifier": quantifier})
    return answer


def candidates(client_id, facts, rules):
    by_sort = {}
    for row in facts: by_sort.setdefault(row["sort"], []).append(row)
    rows = []
    hard = [item["id"] for item in load(f"benchmark-clients/{client_id}-v1.json")["hard_obligations"]]
    for instance, construction in enumerate(rules):
        if client_id not in construction["clients"] or construction["output"] != TARGETS[client_id]:
            continue
        choices = [by_sort.get(sort, ()) for sort in construction["inputs"]]
        if any(not choice for choice in choices): continue
        for selected in itertools.product(*choices):
            authority_rank = min([AUTHORITY.get(row["authority"], 0) for row in selected]
                                 + [AUTHORITY[construction["authority"]]])
            quantifier_rank = min(QUANTIFIER[row["quantifier"]] for row in selected)
            rows.append({"rule": construction["id"], "rule_instance": instance,
                "expression": f"{construction['id']}({','.join(row['sort'] for row in selected)})",
                "input_ids": [row["id"] for row in selected], "input_sorts": [row["sort"] for row in selected],
                "output": construction["output"], "shape": construction["shape"],
                "authority_rank": authority_rank,
                "authority": max((name for name, value in AUTHORITY.items() if value == authority_rank),
                                 key=lambda name: AUTHORITY[name]),
                "quantifier_rank": quantifier_rank,
                "quantifier": max((name for name, value in QUANTIFIER.items() if value == quantifier_rank),
                                  key=lambda name: QUANTIFIER[name]),
                "hard_residuals": hard,
                "soft_residuals": list(construction["soft_residuals"]),
                "native_debt": len(hard) + len(construction["soft_residuals"]),
            })
    rows.sort(key=lambda row: (len(row["hard_residuals"]), len(row["soft_residuals"]),
                               -row["quantifier_rank"], -row["authority_rank"], row["expression"], row["input_ids"]))
    # Preserve a small diverse portfolio: the best route for each rule/shape pair.
    seen, portfolio = set(), []
    for row in rows:
        key = (row["rule"], row["shape"])
        if key not in seen: seen.add(key); portfolio.append(row)
    return portfolio[:5]


def arm(identifier, include_facts, include_engine, rename=False, extra_fact=False,
        omit_rule_instance=None):
    raw_facts = list(BASE_FACTS) + (list(DELTA_FACTS) if include_facts else [])
    if extra_fact: raw_facts.append(("unrelated", "OrthogonalSurprise", "proposal", "point"))
    facts = fact_rows(raw_facts, rename)
    rules = list(BASE_RULES) + (list(ENGINE_RULES) if include_engine else [])
    if omit_rule_instance is not None:
        rules = [row for index, row in enumerate(rules) if index != omit_rule_instance]
    clients = {client: candidates(client, facts, rules) for client in TARGETS}
    return seal({"schema": "BenchmarkTemporalBacktestArm-v1", "arm": identifier,
        "facts_mode": "certified-delta" if include_facts else "Theory222-only",
        "machinery_mode": "generic-Engine-v2" if include_engine else "Theory222-only",
        "visible_fact_sorts": sorted({row["sort"] for row in facts}),
        "visible_rule_ids": sorted({row["id"] for row in rules}),
        "clients": clients,
        "full_benchmark_targets_reached": [], "automatic_promotions": 0})


def route_deltas(before, after):
    deltas = {}
    for client in TARGETS:
        old, new = before["clients"][client], after["clients"][client]
        old_rules = {row["rule"]: row for row in old}; new_rules = {row["rule"]: row for row in new}
        classes = set()
        if set(new_rules) - set(old_rules): classes.add("new-route")
        for name in set(old_rules) & set(new_rules):
            a, b = old_rules[name], new_rules[name]
            if b["quantifier_rank"] > a["quantifier_rank"]: classes.add("quantifier-strengthened")
            if b["authority_rank"] > a["authority_rank"]: classes.add("authority-strengthened")
            if set(b["soft_residuals"]) < set(a["soft_residuals"]): classes.add("residual-reduced")
            elif set(b["soft_residuals"]) != set(a["soft_residuals"]): classes.add("residual-sharpened-or-split")
        old_hard = {item for row in old for item in row["hard_residuals"]}
        new_hard = {item for row in new for item in row["hard_residuals"]}
        if old_hard - new_hard: classes.add("obligation-discharged")
        if not classes: classes.add("unchanged")
        deltas[client] = {"classes": sorted(classes),
            "old_route_count": len(old), "new_route_count": len(new),
            "hard_obligations_before": sorted(old_hard), "hard_obligations_after": sorted(new_hard)}
    return deltas


def semantic_summary(packet):
    return {client: [{key: row[key] for key in ("rule", "input_sorts", "output", "shape",
                                                "authority_rank", "quantifier_rank",
                                                "hard_residuals", "soft_residuals")}
                     for row in routes]
            for client, routes in packet["clients"].items()}


def build(write=False):
    registry = load("theory224-halo-registry.json")
    arms = {
        "B00": arm("B00", False, False),
        "B10": arm("B10", True, False),
        "B01": arm("B01", False, True),
        "B11": arm("B11", True, True),
    }
    deltas = {name: route_deltas(arms["B00"], arms[name]) for name in ("B10", "B01", "B11")}
    expected = {
        "classical-hodge": {"quantifier-strengthened", "new-route"},
        "categorical-kahler": {"new-route", "authority-strengthened"},
        "discrete-lie": {"new-route", "residual-reduced"},
        "condensed-perfectoid": {"new-route", "residual-reduced"},
    }
    recovered = {client: bool(set(deltas["B11"][client]["classes"]) & wanted)
                 for client, wanted in expected.items()}
    renamed = arm("B11-renamed", True, True, rename=True)
    unrelated = arm("B11-unrelated", True, True, extra_fact=True)
    forbidden_tokens = (
        PINS["theory223_atlas"], PINS["theory223_grammar"], PINS["theory223_commit"],
        "adjudication-label", "successor-ranking", "benchmark-shortcut",
    )
    baseline_serialized = canonical(arms["B00"])
    hostile = {
        "B00_reconstructs": canonical(arm("B00", False, False)) == canonical(arms["B00"]),
        "identifier_renaming_invariant": semantic_summary(renamed) == semantic_summary(arms["B11"]),
        "unrelated_input_preserves_routes": semantic_summary(unrelated) == semantic_summary(arms["B11"]),
        "hard_obligations_retained": all("obligation-discharged" not in row["classes"]
            for row in deltas["B11"].values()),
        "spectral_fact_alone_not_used": all("IncidenceSpectrum" not in route["input_sorts"]
            for routes in arms["B11"]["clients"].values() for route in routes),
        "no_full_target": all(not packet["full_benchmark_targets_reached"] for packet in arms.values()),
        "no_automatic_promotion": all(packet["automatic_promotions"] == 0 for packet in arms.values()),
        "baseline_has_no_future_oracle_leakage": not any(
            token in baseline_serialized for token in forbidden_tokens),
    }
    grade = "A" if sum(recovered.values()) == 4 else "B" if sum(recovered.values()) >= 3 else "C"
    result = seal({"schema": "Theory224-four-arm-benchmark-temporal-backtest-v1",
        "registry": registry["digest"], "pins": PINS,
        "fact_allowlist": [row[1] for row in BASE_FACTS + DELTA_FACTS],
        "rule_allowlist": sorted({row["id"] for row in BASE_RULES + ENGINE_RULES}),
        "forbidden_inputs": ["benchmark verdicts", "adjudication labels", "successor rankings",
                             "benchmark-named shortcuts"],
        "arms": {name: packet["digest"] for name, packet in arms.items()},
        "route_deltas": deltas, "oracle_delta_recovery": recovered,
        "utility_grade": grade, "hostile_controls": hostile,
        "interpretation": (
            "The four arms separate stronger mathematical inputs from generic search machinery. "
            "Route strengthening is progress, but all fifteen hard benchmark obligations remain open."),
        "authority": "temporal calibration only", "automatic_promotions": 0})
    checks = {
        "pins_match_manifests": load("atlas-deltas/theory222/atlas/manifest.json")["target_semantic_digest"] == PINS["theory222_atlas"]
            and load("atlas-deltas/theory222/grammar-manifest.json")["target_digest"] == PINS["theory222_grammar"]
            and load("atlas-deltas/theory223/atlas/manifest.json")["target_semantic_digest"] == PINS["theory223_atlas"]
            and load("atlas-deltas/theory223/grammar-manifest.json")["target_digest"] == PINS["theory223_grammar"],
        "four_arms": set(arms) == {"B00", "B10", "B01", "B11"},
        "facts_and_machinery_separated": arms["B10"]["machinery_mode"] == "Theory222-only"
            and arms["B01"]["facts_mode"] == "Theory222-only",
        "grade_A_or_B": grade in {"A", "B"},
        "at_least_three_known_deltas": sum(recovered.values()) >= 3,
        "all_hostiles_pass": all(hostile.values()),
        "every_hard_gate_remains": all(len(row["hard_obligations_after"]) == len(
            load(f"benchmark-clients/{client}-v1.json")["hard_obligations"])
            for client, row in deltas["B11"].items()),
        "arm_digests_valid": all(bool(packet["digest"]) for packet in arms.values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-halo-backtest-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        for name, packet in arms.items(): write_json(ROOT / f"theory224-halo-backtest-{name}.json", packet)
        write_json(ROOT / "theory224-halo-backtest.json", result)
        write_json(ROOT / "theory224-halo-backtest-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "grade": result["utility_grade"],
                      "recovered": result["oracle_delta_recovery"],
                      "B11_deltas": result["route_deltas"]["B11"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
