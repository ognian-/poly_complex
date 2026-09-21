#!/usr/bin/env python3
"""Semantic-spine, evidence-fibre, and reusable-technique registry."""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict

from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory222_common import ROOT, canonical, digest, finalize_panel, load, seal, write_json


PARENT_ATLAS = "atlas-deltas/theory221/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory221/grammar-manifest.json"


def normalized_name(value):
    return re.sub(r"(?:theory|work)[-_ ]?\d+", "", str(value).lower()).strip("-_ ")


def administrative(node):
    status = str(node.get("status", "")).lower()
    lineage = str(node.get("lineage", "")).lower()
    name = str(node.get("name", "")).lower()
    return ("receipt" in status or "work-record" in status or "claim-receipt" in status
            or "work-receipt" in lineage or name.startswith("work "))


def contract(node):
    fibre = node.get("fiber") if isinstance(node.get("fiber"), dict) else {}
    keys = ("carrier", "coefficient", "degree", "grading", "orientation", "variance",
            "branch", "receiver", "stratum", "level", "metric", "scale", "authority")
    return {key: fibre[key] for key in keys if key in fibre}


def build(write=False):
    atlas = fast_materialize(PARENT_ATLAS)
    typed = {row["id"]: row for row in load("theory221-interfaces.json")["typed_index"]}
    states = []; groups = defaultdict(list); roles = Counter(); interface_states = Counter()
    for node in atlas["nodes"]:
        role = "administrative" if administrative(node) else "semantic"
        c = contract(node)
        if node["id"] in typed:
            state = "reviewed"
        elif role == "semantic" and c.get("carrier") and c.get("receiver"):
            state = "provisional"
        else:
            state = "opaque"
        key_packet = {"name": normalized_name(node.get("name", "")),
                      "lineage": node.get("lineage"), "contract": c,
                      "rank": node.get("rank"), "status": node.get("status")}
        key = digest(key_packet)
        groups[key].append(node["id"])
        states.append({"id": node["id"], "role": role, "interface_state": state,
                       "semantic_key": key, "contract": c,
                       "ports": typed.get(node["id"], {}).get("ports", ()),
                       "authority_score": typed.get(node["id"], {}).get("authority_score")})
        roles[role] += 1; interface_states[state] += 1

    state_by_id = {row["id"]: row for row in states}
    spine = []
    for key, identifiers in sorted(groups.items()):
        rows = [state_by_id[identifier] for identifier in identifiers]
        if (all(row["role"] == "administrative" for row in rows)
                or all(row["interface_state"] == "opaque" for row in rows)):
            continue
        representative = min(identifiers)
        spine.append({"semantic_key": key, "representative": representative,
                      "evidence_fibre": sorted(identifiers),
                      "interface_state": min((row["interface_state"] for row in rows),
                                             key=("reviewed", "provisional", "opaque").index),
                      "contract": next(row["contract"] for row in rows if row["id"] == representative)})

    grammar = reconstruct_grammar(PARENT_GRAMMAR)
    aliases = defaultdict(list); ignored = 0
    for rule in grammar:
        inputs = tuple(rule.get("input_sorts", ())); output = rule.get("output_sort")
        if not inputs or not output:
            ignored += 1; continue
        status = str(rule.get("status", "")); lane = str(rule.get("lane", ""))
        if ("receipt" in status or lane.endswith("-receipt") or
                rule.get("name", "").startswith(("Theory", "T222Work")) and not rule.get("semantic_executable")):
            ignored += 1; continue
        packet = {"inputs": inputs, "output": output,
                  "shape": rule.get("shape", "map"), "lane": lane,
                  "guards": tuple(rule.get("guards", ())),
                  "residual": rule.get("residual") or rule.get("residual_family", "none")}
        aliases[digest(packet)].append(rule)
    techniques = []
    for key, rows in sorted(aliases.items()):
        row = rows[-1]
        evidence = sorted({x.get("evidence") for x in rows if x.get("evidence")})
        state = "reviewed" if any(x.get("semantic_executable") for x in rows) else "provisional"
        techniques.append({"signature_id": key, "name": row.get("name"),
            "aliases": sorted({x.get("name") for x in rows}),
            "inputs": row.get("input_sorts", []), "outputs": [row.get("output_sort")],
            "shape": row.get("shape", "map"), "guards": row.get("guards", []),
            "residual_family": row.get("residual_family", row.get("residual", "none")),
            "authority": row.get("status", "proposal"), "interface_state": state,
            "semantic_executable": any(x.get("semantic_executable") for x in rows),
            "evidence": evidence})

    result = seal({
        "schema": "Theory222-semantic-spine-technique-registry-v1",
        "parent_atlas": PARENT_ATLAS, "parent_grammar": PARENT_GRAMMAR,
        "atlas_counts": {key: len(atlas[key]) for key in
                         ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "node_scan_count": len(states), "node_roles": dict(sorted(roles.items())),
        "interface_states": dict(sorted(interface_states.items())),
        "semantic_spine_count": len(spine), "exact_alias_groups": sum(len(x["evidence_fibre"]) > 1 for x in spine),
        "opaque_node_digest": digest(sorted(row["id"] for row in states
                                             if row["interface_state"] == "opaque")),
        "searchable_node_index": [row for row in states if row["interface_state"] != "opaque"],
        "semantic_spine": spine,
        "grammar_rule_count": len(grammar), "ignored_administrative_rules": ignored,
        "technique_signature_count": len(techniques),
        "reviewed_techniques": sum(x["interface_state"] == "reviewed" for x in techniques),
        "techniques": techniques,
        "policy": "the spine guides search; complete append-only proof and history fibres remain authoritative",
        "automatic_promotions": 0,
    })
    checks = {
        "all_parent_nodes_scanned": len(states) == len(atlas["nodes"]) == 25771,
        "reviewed_interfaces_preserved": interface_states["reviewed"] >= 154,
        "provisional_and_opaque_distinct": interface_states["provisional"] > 0 and interface_states["opaque"] > 0,
        "administrative_nodes_not_deleted": roles["administrative"] >= 0 and len(states) == len(atlas["nodes"]),
        "semantic_spine_nontrivial": len(spine) > 1000,
        "technique_registry_substantial": len(techniques) > 1000,
        "executable_techniques_present": result["reviewed_techniques"] > 500,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-semantic-spine-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-spine.json", result)
        write_json(ROOT / "theory222-spine-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "scan": result["node_scan_count"],
                      "states": result["interface_states"], "spine": result["semantic_spine_count"],
                      "techniques": result["technique_signature_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
