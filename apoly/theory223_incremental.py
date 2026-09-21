#!/usr/bin/env python3
"""Persistent dependency-indexed affected-chart resynthesis."""
from __future__ import annotations

import argparse
import json
import sqlite3
from collections import defaultdict, deque

from theory223_common import ROOT, digest, finalize_panel, load, seal, write_json


NODES = {
    "input:markov-memory": {"kind": "input", "version": "rank1-to-rank8"},
    "input:mobius-formula": {"kind": "input", "version": "closed-all-n"},
    "input:annular-relations": {"kind": "input", "version": "cup-cap-v1"},
    "input:contour-residue": {"kind": "input", "version": "FoxH-v1"},
    "input:branch-contract": {"kind": "input", "version": "cover-v2"},
    "input:building-incidence": {"kind": "input", "version": "A2-v1"},
    "input:solid-base-change": {"kind": "input", "version": "finitefree-v1"},
    "adapter:boundary-memory": {"kind": "adapter", "version": "v1"},
    "adapter:kreweras-factor": {"kind": "adapter", "version": "v1"},
    "adapter:dagger-history": {"kind": "adapter", "version": "v1"},
    "adapter:Mellin-residue": {"kind": "adapter", "version": "v1"},
    "adapter:building-globalization": {"kind": "adapter", "version": "v1"},
    "adapter:condensed-comparison": {"kind": "adapter", "version": "v1"},
    "chart:markov-degree3": {"kind": "chart", "version": "v1"},
    "chart:markov-degree4": {"kind": "chart", "version": "v1"},
    "chart:mobius-positivity": {"kind": "chart", "version": "v1"},
    "chart:annular-dagger": {"kind": "chart", "version": "v1"},
    "chart:Fox-contour": {"kind": "chart", "version": "v1"},
    "chart:Hodge-wall": {"kind": "chart", "version": "v1"},
    "chart:Lie-building": {"kind": "chart", "version": "v1"},
    "chart:condensed-perfectoid": {"kind": "chart", "version": "v1"},
    "portfolio:analytic": {"kind": "portfolio", "version": "v1"},
    "portfolio:algebraic": {"kind": "portfolio", "version": "v1"},
    "portfolio:benchmarks": {"kind": "portfolio", "version": "v1"},
}

EDGES = (
    ("input:markov-memory", "adapter:boundary-memory"),
    ("adapter:boundary-memory", "chart:markov-degree3"),
    ("adapter:boundary-memory", "chart:markov-degree4"),
    ("input:annular-relations", "adapter:dagger-history"),
    ("input:markov-memory", "adapter:dagger-history"),
    ("adapter:dagger-history", "chart:annular-dagger"),
    ("input:mobius-formula", "adapter:kreweras-factor"),
    ("adapter:kreweras-factor", "chart:mobius-positivity"),
    ("adapter:kreweras-factor", "chart:Hodge-wall"),
    ("input:contour-residue", "adapter:Mellin-residue"),
    ("input:branch-contract", "adapter:Mellin-residue"),
    ("adapter:Mellin-residue", "chart:Fox-contour"),
    ("input:building-incidence", "adapter:building-globalization"),
    ("adapter:building-globalization", "chart:Lie-building"),
    ("input:solid-base-change", "adapter:condensed-comparison"),
    ("adapter:condensed-comparison", "chart:condensed-perfectoid"),
    ("chart:Fox-contour", "portfolio:analytic"),
    ("chart:annular-dagger", "portfolio:analytic"),
    ("chart:markov-degree3", "portfolio:algebraic"),
    ("chart:markov-degree4", "portfolio:algebraic"),
    ("chart:mobius-positivity", "portfolio:algebraic"),
    ("chart:Hodge-wall", "portfolio:benchmarks"),
    ("chart:Lie-building", "portfolio:benchmarks"),
    ("chart:condensed-perfectoid", "portfolio:benchmarks"),
)


def descendants(changed):
    outgoing = defaultdict(list)
    for source, target in EDGES: outgoing[source].append(target)
    found = set(changed); queue = deque(changed)
    while queue:
        source = queue.popleft()
        for target in outgoing[source]:
            if target not in found: found.add(target); queue.append(target)
    return sorted(found)


def inputs_for(node):
    incoming = defaultdict(list)
    for source, target in EDGES: incoming[target].append(source)
    seen = set()
    def visit(item):
        for source in incoming[item]:
            if source not in seen: seen.add(source); visit(source)
    visit(node); return sorted(seen)


def synthesis_digest(node, versions):
    return digest({"node": node, "self": versions[node],
                   "dependencies": [(item, versions[item]) for item in inputs_for(node)]})


def snapshot(versions):
    return {node: synthesis_digest(node, versions) for node, row in NODES.items()
            if row["kind"] in {"chart", "portfolio"}}


def sqlite_parity(versions, outputs):
    connection = sqlite3.connect(":memory:")
    connection.execute("create table node(id text primary key,kind text,version text,output_digest text)")
    for identifier, row in NODES.items():
        connection.execute("insert into node values(?,?,?,?)",
                           (identifier, row["kind"], versions[identifier], outputs.get(identifier)))
    connection.execute("create table dependency(source text,target text,primary key(source,target))")
    connection.executemany("insert into dependency values(?,?)", EDGES)
    counts = dict(connection.execute("select kind,count(*) from node group by kind").fetchall())
    edge_count = connection.execute("select count(*) from dependency").fetchone()[0]
    chart_digests = dict(connection.execute(
        "select id,output_digest from node where kind in ('chart','portfolio') order by id").fetchall())
    connection.close()
    return {"kind_counts": counts, "dependency_count": edge_count,
            "output_digest_parity": chart_digests == outputs}


def build(write=False):
    parent = load("theory222-automata.json")
    versions0 = {node: row["version"] for node, row in NODES.items()}
    outputs0 = snapshot(versions0)
    events = [
        {"id": "E1", "changed": ["input:markov-memory"], "new_version": "rank1-degree3-rank8-degree4"},
        {"id": "E2", "changed": ["input:mobius-formula"], "new_version": "closed-all-n-verified-n6"},
        {"id": "E3", "changed": ["input:branch-contract", "input:contour-residue"],
         "new_version": "joint-branch-contour-v2"},
    ]
    versions = dict(versions0); outputs = dict(outputs0); event_rows = []
    for event in events:
        before = dict(outputs)
        for changed in event["changed"]: versions[changed] = event["new_version"]
        closure = descendants(event["changed"])
        affected = [node for node in closure if NODES[node]["kind"] in {"chart", "portfolio"}]
        for node in affected: outputs[node] = synthesis_digest(node, versions)
        changed_outputs = sorted(node for node in outputs if outputs[node] != before[node])
        untouched = sorted(node for node in outputs if node not in affected)
        event_rows.append({**event, "dependency_closure": closure, "affected_outputs": affected,
                           "actually_changed_outputs": changed_outputs,
                           "untouched_outputs": untouched,
                           "untouched_digests_preserved": all(outputs[node] == before[node]
                                                               for node in untouched)})
    parity = sqlite_parity(versions, outputs)
    state = seal({"schema": "Theory223-persistent-synthesis-state-v1",
                  "versions": versions, "output_digests": outputs,
                  "event_ids": [row["id"] for row in event_rows]})
    result = seal({
        "schema": "Theory223-incremental-affected-chart-resynthesis-v1",
        "parent": parent["digest"],
        "dependency_nodes": NODES,
        "dependency_edges": EDGES,
        "initial_output_digests": outputs0,
        "events": event_rows,
        "persistent_state": state,
        "derived_SQLite_projection": parity,
        "storage_policy": (
            "The canonical persistent cache is deterministic JSON with content digests. SQLite "
            "is a disposable derived query projection whose row and digest parity is checked."),
        "resynthesis_policy": "only dependency descendants are recomputed; unchanged chart digests survive byte-semantically",
        "automatic_promotions": 0,
    })
    checks = {
        "nontrivial_dependency_graph": len(NODES) == 24 and len(EDGES) >= 20,
        "three_incremental_events": len(event_rows) == 3,
        "every_event_is_selective": all(0 < len(row["affected_outputs"]) < len(outputs)
                                          for row in event_rows),
        "affected_equals_actual_change": all(row["affected_outputs"] == row["actually_changed_outputs"]
                                               for row in event_rows),
        "unaffected_digests_preserved": all(row["untouched_digests_preserved"] for row in event_rows),
        "Markov_event_reaches_annular": "chart:annular-dagger" in event_rows[0]["affected_outputs"],
        "Mobius_event_reaches_Hodge": "chart:Hodge-wall" in event_rows[1]["affected_outputs"],
        "branch_contour_event_stays_analytic": event_rows[2]["affected_outputs"]
            == ["chart:Fox-contour", "portfolio:analytic"],
        "SQLite_projection_has_parity": parity["output_digest_parity"]
            and parity["dependency_count"] == len(EDGES),
        "state_digest_valid": bool(state["digest"]),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-incremental-resynthesis-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-incremental.json", result)
        write_json(ROOT / "theory223-incremental-state.json", state)
        write_json(ROOT / "theory223-incremental-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "events": [(row["id"], row["affected_outputs"])
                                 for row in result["events"]],
                      "sqlite": result["derived_SQLite_projection"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
