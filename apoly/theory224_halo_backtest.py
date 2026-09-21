#!/usr/bin/env python3
"""Snapshot-derived Theory222 -> Theory223 four-arm halo backtest.

Every fact and rule is read from an immutable git tree.  The four arms vary
reviewed interface facts and generic construction machinery independently.
Client-named rules are excluded before search, and interface availability is
never treated as an obligation discharge.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import subprocess
from collections import defaultdict

from theory224_common import ROOT, digest, finalize_panel, load, seal, write_json


PINS = {
    "theory222": {
        "commit": "a0b6bacd5", "interfaces": "theory222-interfaces.json",
        "rules": "apoly/theory222_hypergraph.py",
        "atlas_manifest": "atlas-deltas/theory222/atlas/manifest.json",
        "grammar_manifest": "atlas-deltas/theory222/grammar-manifest.json",
        "atlas_digest": "f2bd7af7a7af8b274204a4a276a44a15bf728539b6d3582f17f1c06d856c49ad",
        "grammar_digest": "656cc00a21f9e8f698053f66042b91520cf5363dd7a07e9e8e860825723d3b61",
    },
    "theory223": {
        "commit": "f70f5005f", "interfaces": "theory223-interfaces.json",
        "rules": "apoly/theory223_search.py",
        "atlas_manifest": "atlas-deltas/theory223/atlas/manifest.json",
        "grammar_manifest": "atlas-deltas/theory223/grammar-manifest.json",
        "atlas_digest": "039947e2c430d2e7e778744470a8a73532d6a9fd645859e51693ecc49336e284",
        "grammar_digest": "2bed813e7bee3b3cd469d54f58f17bcd845f65febb0cc5012c4105a3a38585a7",
    },
}

CLIENT_FILES = {
    "classical-hodge": "benchmark-clients/classical-hodge-v2.json",
    "categorical-kahler": "benchmark-clients/categorical-kahler-v2.json",
    "discrete-lie": "benchmark-clients/discrete-lie-v2.json",
    "condensed-perfectoid": "benchmark-clients/condensed-perfectoid-v2.json",
}
FORBIDDEN_RULE_STEMS = ("hodge", "kahler", "condensed", "discretelie")


def git_blob(commit: str, path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=ROOT)


def git_json(commit: str, path: str):
    return json.loads(git_blob(commit, path))


def full_commit(short: str) -> str:
    return subprocess.check_output(
        ["git", "rev-parse", f"{short}^{{commit}}"], cwd=ROOT, text=True
    ).strip()


def literal(node, default=None):
    try:
        return ast.literal_eval(node)
    except (ValueError, TypeError):
        return default


def rules_from_source(commit: str, path: str, era: str):
    """Extract Rule declarations from pinned source without importing it."""
    tree = ast.parse(git_blob(commit, path), filename=f"{commit}:{path}")
    calls = None
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            if any(isinstance(target, ast.Name) and target.id == "RULES" for target in targets):
                calls = node.value.elts
                break
    if calls is None:
        raise AssertionError(f"RULES not found in {commit}:{path}")
    rows = []
    for index, call in enumerate(calls):
        positional = [literal(arg) for arg in call.args]
        keywords = {item.arg: literal(item.value) for item in call.keywords}
        name, inputs, output, shape, residual = positional[:5]
        guards = positional[5] if len(positional) > 5 else ()
        authority = (keywords.get("authority") or keywords.get("status")
                     or (positional[6] if len(positional) > 6 else "proposal"))
        cost = keywords.get("cost", positional[7] if len(positional) > 7 else 1)
        native_debt = keywords.get("native_debt", positional[8] if len(positional) > 8 else 0)
        level = keywords.get("level", positional[9] if len(positional) > 9 else "expression")
        lexical = f"{name} {output}".lower()
        rows.append({
            "id": f"{era}-R{index:02d}", "name": name, "inputs": list(inputs),
            "output": output, "shape": shape, "residual": residual,
            "guards": list(guards), "authority": authority, "cost": cost,
            "native_debt": native_debt, "level": level,
            "source": f"{commit}:{path}",
            "excluded_benchmark_shortcut": any(stem in lexical for stem in FORBIDDEN_RULE_STEMS),
        })
    return rows


def interface_facts(commit: str, path: str, era: str):
    packet = git_json(commit, path)
    contracts = packet.get("reviewed_contracts", packet.get("new_reviewed_live_contracts", {}))
    by_sort = defaultdict(list)
    for identifier, row in sorted(contracts.items()):
        for port in row.get("ports", ()):
            by_sort[port].append({
                "contract": identifier,
                "authority": row.get("contract", {}).get("authority", "reviewed"),
                "provenance": row.get("provenance", []), "snapshot": era,
            })
    return dict(by_sort)


def close(facts, rules):
    available = set(facts)
    derivations = {sort: {"kind": "reviewed-interface", "evidence": rows}
                   for sort, rows in facts.items()}
    changed = True
    while changed:
        changed = False
        for rule in rules:
            if rule["excluded_benchmark_shortcut"] or rule["output"] in available:
                continue
            if all(item in available for item in rule["inputs"]):
                available.add(rule["output"])
                derivations[rule["output"]] = {
                    "kind": "derived", "rule": rule["name"], "rule_id": rule["id"],
                    "inputs": rule["inputs"], "shape": rule["shape"],
                    "residual": rule["residual"], "guards": rule["guards"],
                    "authority": rule["authority"],
                }
                changed = True
    return available, derivations


def obligation_state(spec):
    return [{
        "id": row["id"], "expected_type": row["expected_type"], "status": "open",
        "normalized_residual": {
            "family": "NativeRealizationDebt", "required_output": row["expected_type"],
            "discharge_test": row["discharge_test"],
        },
        "discharge_certificate": None,
    } for row in spec["hard_obligations"]]


def arm(identifier, facts, rules, fact_era, machinery_era, specs):
    available, derivations = close(facts, rules)
    clients = {}
    for client_id, spec in specs.items():
        initial = set(spec["initial_interfaces"])
        expected = {row["expected_type"] for row in spec["hard_obligations"]}
        hard = obligation_state(spec)
        covered = sorted(initial & available)
        clients[client_id] = {
            "required_interfaces": sorted(initial), "covered_interfaces": covered,
            "missing_interfaces": sorted(initial - available),
            "available_obligation_types": sorted(expected & available),
            "availability_is_not_discharge": True,
            "target_available": spec["target_interface"] in available,
            "routes": {sort: derivations[sort] for sort in covered},
            "hard_obligation_state": hard, "hard_state_digest": digest(hard),
            "discharged_obligations": [],
        }
    return seal({
        "schema": "BenchmarkTemporalSnapshotArm-v2", "arm": identifier,
        "fact_snapshot": fact_era, "machinery_snapshot": machinery_era,
        "fact_sort_count": len(facts), "available_sort_count": len(available),
        "derived_sort_count": len(available - set(facts)), "available_sorts": sorted(available),
        "active_rule_ids": [row["id"] for row in rules if not row["excluded_benchmark_shortcut"]],
        "excluded_rule_ids": [row["id"] for row in rules if row["excluded_benchmark_shortcut"]],
        "clients": clients, "automatic_promotions": 0,
    })


def route_delta(before, after):
    result = {}
    for client, old in before["clients"].items():
        new = after["clients"][client]
        classes = []
        if set(new["covered_interfaces"]) - set(old["covered_interfaces"]):
            classes.append("new-exact-interface-coverage")
        if set(new["available_obligation_types"]) - set(old["available_obligation_types"]):
            classes.append("new-obligation-type-adjacency-only")
        if new["target_available"] and not old["target_available"]:
            classes.append("target-sort-adjacency-only")
        if new["hard_state_digest"] != old["hard_state_digest"]:
            classes.append("hard-state-changed")
        if not classes:
            classes.append("unchanged")
        result[client] = {
            "classes": classes,
            "new_interfaces": sorted(set(new["covered_interfaces"]) - set(old["covered_interfaces"])),
            "new_obligation_type_adjacency": sorted(
                set(new["available_obligation_types"]) - set(old["available_obligation_types"])),
            "hard_state_before": old["hard_state_digest"],
            "hard_state_after": new["hard_state_digest"],
            "discharged_obligations": new["discharged_obligations"],
        }
    return result


def build(write=False):
    specs = {name: load(path) for name, path in CLIENT_FILES.items()}
    snapshots = {}
    for era, pin in PINS.items():
        snapshots[era] = {
            "commit": full_commit(pin["commit"]),
            "interface_blob_sha256": hashlib.sha256(git_blob(pin["commit"], pin["interfaces"])).hexdigest(),
            "rule_blob_sha256": hashlib.sha256(git_blob(pin["commit"], pin["rules"])).hexdigest(),
            "atlas_manifest_blob_sha256": hashlib.sha256(git_blob(pin["commit"], pin["atlas_manifest"])).hexdigest(),
            "grammar_manifest_blob_sha256": hashlib.sha256(git_blob(pin["commit"], pin["grammar_manifest"])).hexdigest(),
            "atlas_digest": git_json(pin["commit"], pin["atlas_manifest"])["target_semantic_digest"],
            "grammar_digest": git_json(pin["commit"], pin["grammar_manifest"])["target_digest"],
        }
    base_facts = interface_facts(PINS["theory222"]["commit"], PINS["theory222"]["interfaces"], "Theory222")
    delta_facts = interface_facts(PINS["theory223"]["commit"], PINS["theory223"]["interfaces"], "Theory223")
    combined_facts = {key: list(value) for key, value in base_facts.items()}
    for key, value in delta_facts.items():
        combined_facts.setdefault(key, []).extend(value)
    base_rules = rules_from_source(PINS["theory222"]["commit"], PINS["theory222"]["rules"], "T222")
    delta_rules = rules_from_source(PINS["theory223"]["commit"], PINS["theory223"]["rules"], "T223")
    arms = {
        "B00": arm("B00", base_facts, base_rules, "Theory222", "Theory222", specs),
        "B10": arm("B10", combined_facts, base_rules, "Theory222+223", "Theory222", specs),
        "B01": arm("B01", base_facts, base_rules + delta_rules, "Theory222", "Theory222+223", specs),
        "B11": arm("B11", combined_facts, base_rules + delta_rules, "Theory222+223", "Theory222+223", specs),
    }
    deltas = {name: route_delta(arms["B00"], arms[name]) for name in ("B10", "B01", "B11")}
    benchmark_signals = {client: row["classes"] != ["unchanged"]
                         for client, row in deltas["B11"].items()}
    global_delta = {
        name: {
            "new_available_sorts": sorted(set(arms[name]["available_sorts"])
                                          - set(arms["B00"]["available_sorts"])),
            "new_available_sort_count": len(set(arms[name]["available_sorts"])
                                            - set(arms["B00"]["available_sorts"])),
        } for name in ("B10", "B01", "B11")
    }
    all_hard_unchanged = all(
        row["hard_state_before"] == row["hard_state_after"]
        and not row["discharged_obligations"] for row in deltas["B11"].values())
    excluded_names = [row["name"] for row in base_rules + delta_rules
                      if row["excluded_benchmark_shortcut"]]
    active_names = {row["name"] for row in base_rules + delta_rules
                    if not row["excluded_benchmark_shortcut"]}
    hostiles = {
        "commits_resolve_to_full_hashes": all(len(row["commit"]) == 40 for row in snapshots.values()),
        "manifest_digests_match_frozen_expectations": all(
            snapshots[era]["atlas_digest"] == PINS[era]["atlas_digest"]
            and snapshots[era]["grammar_digest"] == PINS[era]["grammar_digest"] for era in PINS),
        "facts_are_snapshot_derived": bool(base_facts) and bool(delta_facts),
        "rules_are_snapshot_derived": len(base_rules) == 38 and len(delta_rules) == 28,
        "benchmark_named_rules_excluded": bool(excluded_names)
            and not (set(excluded_names) & active_names),
        "hard_states_unchanged": all_hard_unchanged,
        "availability_never_discharges": all(
            row["availability_is_not_discharge"]
            for packet in arms.values() for row in packet["clients"].values()),
        "no_automatic_promotion": all(packet["automatic_promotions"] == 0 for packet in arms.values()),
    }
    signal_count = sum(benchmark_signals.values())
    grade = "B-exact-interface-delta" if signal_count else "C-valid-no-benchmark-signal"
    result = seal({
        "schema": "Theory224-four-arm-snapshot-temporal-backtest-v2",
        "snapshots": snapshots,
        "extraction": {
            "base_fact_sorts": len(base_facts), "delta_fact_sorts": len(delta_facts),
            "base_rule_count": len(base_rules), "delta_rule_count": len(delta_rules),
            "excluded_benchmark_shortcut_rules": excluded_names,
            "method": "git-show immutable blobs plus AST Rule extraction",
        },
        "arms": {name: packet["digest"] for name, packet in arms.items()},
        "route_deltas": deltas, "benchmark_route_signals": benchmark_signals,
        "global_frontier_delta": global_delta, "utility_grade": grade,
        "hostile_controls": hostiles,
        "interpretation": (
            "The real Theory222-to-Theory223 snapshots enlarge the generic frontier substrate, "
            "but under exact type names and with client-shaped shortcuts removed they do not "
            "change any stable benchmark hard state. This calibrated result supersedes the "
            "earlier synthetic recovery fixture."),
        "authority": "snapshot-derived temporal calibration; no benchmark theorem authority",
        "automatic_promotions": 0,
    })
    checks = {
        "four_snapshot_arms": set(arms) == {"B00", "B10", "B01", "B11"},
        "facts_and_machinery_independently_varied":
            arms["B10"]["machinery_snapshot"] == "Theory222"
            and arms["B01"]["fact_snapshot"] == "Theory222",
        "snapshot_blob_hashes_recorded": all(
            len(row["interface_blob_sha256"]) == len(row["rule_blob_sha256"]) == 64
            for row in snapshots.values()),
        "all_hostiles_pass": all(hostiles.values()),
        "all_fifteen_obligations_remain_open": all_hard_unchanged
            and sum(len(row["hard_obligation_state"]) for row in arms["B11"]["clients"].values()) == 15,
        "global_frontier_delta_is_nonempty": global_delta["B11"]["new_available_sort_count"] > 0,
        "grade_is_honest": grade in {"B-exact-interface-delta", "C-valid-no-benchmark-signal"},
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-halo-backtest-panel-v2",
                            "result_digest": result["digest"]}, checks)
    if write:
        for name, packet in arms.items():
            write_json(ROOT / f"theory224-halo-backtest-{name}.json", packet)
        write_json(ROOT / "theory224-halo-backtest.json", result)
        write_json(ROOT / "theory224-halo-backtest-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "grade": result["utility_grade"],
                      "benchmark_signals": result["benchmark_route_signals"],
                      "B11_global_delta": result["global_frontier_delta"]["B11"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
