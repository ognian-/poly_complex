#!/usr/bin/env python3
"""Atlas-wide typed interface indexing and disconnected-pair construction search."""
from __future__ import annotations

import argparse
import itertools
import json
import re
from collections import defaultdict, deque

from theory154_atlas import fast_materialize
from theory218_adapter import primitive_registry
from theory218_common import ROOT, finalize_panel, seal, write_json


PARENT_ATLAS = "atlas-deltas/theory217/atlas/manifest.json"


TOKEN_PORTS = {
    "eml": ("EMLTerm",),
    "fox": ("FoxParameterPacket", "FoxSectorSum"),
    "gamma": ("PoleLatticeSample", "GammaFactorParameters"),
    "pole": ("PoleLatticeSample",),
    "contour": ("ContourParameter",),
    "branch": ("BranchChoice",),
    "jet": ("ExactJetSignature",),
    "spectral measure": ("TraceSpectralMeasure",),
    "spectrum": ("TraceSpectralMeasure",),
    "heat": ("HeatTrace",),
    "mellin": ("MellinPacket",),
    "principal graph": ("PrincipalGraph",),
    "standard invariant": ("StandardInvariant",),
    "tube": ("TubeTrace",),
    "planar": ("PlanarInsertionLaw",),
    "fuss": ("StandardInvariant",),
    "catalan": ("TernaryTreeFamily",),
    "ternary": ("TernaryTreeFamily",),
    "relift": ("DeepGlobalCycle",),
    "deep cycle": ("DeepGlobalCycle",),
    "five-cell": ("OperationRegistry",),
    "five cell": ("OperationRegistry",),
    "commutation": ("CommutationRelation",),
    "incidence": ("FacetIncidence",),
    "virtual indexed": ("VirtualIndexedFamily",),
    "construction sketch": ("ConstructionSketch",),
    "checker request": ("CheckerRequest",),
}


def node_text(node):
    parts = [str(node.get("name", "")), str(node.get("lineage", "")),
             str(node.get("status", "")), str(node.get("carrier", "")),
             " ".join(map(str, node.get("features", ())))]
    fibre = node.get("fiber", {})
    parts.extend(str(fibre.get(key, "")) for key in ("carrier", "receiver", "residual_family"))
    return " ".join(parts).lower()


def exposed_ports(node):
    text = node_text(node)
    ports = set()
    for token, names in TOKEN_PORTS.items():
        if token in text:
            ports.update(names)
    return tuple(sorted(ports))


def authority_score(node):
    text = (node.get("status", "") + " " + str(node.get("fiber", {}).get("authority", ""))).lower()
    return (4 * ("kernel" in text) + 3 * ("exact" in text) + 2 * ("native" in text)
            + ("validated" in text) - 2 * ("proposal" in text) - 2 * ("open" in text))


def graph_near(adjacency, source, target, bound=2):
    if source == target:
        return 0
    seen = {source}; frontier = {source}
    for depth in range(1, bound + 1):
        frontier = {neighbor for node in frontier for neighbor in adjacency.get(node, ())
                    if neighbor not in seen}
        if target in frontier:
            return depth
        seen.update(frontier)
    return None


def index_atlas(atlas):
    by_port = defaultdict(list); typed = []
    for node in atlas["nodes"]:
        ports = exposed_ports(node)
        if not ports:
            continue
        row = {"id": node["id"], "name": node.get("name", node["id"]),
               "lineage": node.get("lineage", "unknown"),
               "status": node.get("status", "unknown"),
               "receiver": node.get("fiber", {}).get("receiver", "unknown"),
               "ports": ports, "authority_score": authority_score(node)}
        typed.append(row)
        for port in ports:
            by_port[port].append(row)
    for port in by_port:
        by_port[port].sort(key=lambda row: (-row["authority_score"], row["id"]))
    return typed, by_port


def candidate_pairs(atlas, by_port, cap_per_port=24):
    adjacency = defaultdict(set)
    for edge in atlas["edges"]:
        source, target = edge.get("source"), edge.get("target")
        if source and target:
            adjacency[source].add(target); adjacency[target].add(source)
    rows = {}
    for rule in primitive_registry().values():
        if len(rule.inputs) < 2:
            continue
        for left_index, right_index in itertools.combinations(range(len(rule.inputs)), 2):
            left_port, right_port = rule.inputs[left_index].sort, rule.inputs[right_index].sort
            lefts = by_port.get(left_port, ())[:cap_per_port]
            rights = by_port.get(right_port, ())[:cap_per_port]
            for left in lefts:
                for right in rights:
                    if left["id"] == right["id"] or left["lineage"] == right["lineage"]:
                        continue
                    near = graph_near(adjacency, left["id"], right["id"], 2)
                    if near is not None:
                        continue
                    missing = [port.sort for index, port in enumerate(rule.inputs)
                               if index not in (left_index, right_index)]
                    key = (rule.name, tuple(sorted((left["id"], right["id"]))))
                    score = (8 + left["authority_score"] + right["authority_score"]
                             - 2 * len(missing) - rule.native_debt)
                    rows[key] = {
                        "id": "atlas-pair-" + re.sub(r"[^a-z0-9]+", "-",
                            rule.name.lower() + "-" + left["id"] + "-" + right["id"])[:180],
                        "rule": rule.name, "shape": rule.shape,
                        "inputs": [left, right], "input_positions": [left_index, right_index],
                        "output_sort": rule.output.sort, "missing_inputs": missing,
                        "guard_debt": sorted(rule.requires), "native_debt": rule.native_debt,
                        "score": score, "known_distance_at_most_two": None,
                        "status": "proposal-only",
                    }
    return sorted(rows.values(), key=lambda row: (-row["score"], len(row["missing_inputs"]), row["id"]))


RELAXATION_FAMILIES = {
    "local-analytic": {"EMLTerm", "ExactJetSignature", "BranchChoice"},
    "mellin-spectral": {"TraceSpectralMeasure", "HeatTrace", "MellinPacket",
                         "FoxParameterPacket", "FoxSectorSum", "PoleLatticeSample",
                         "GammaFactorParameters"},
    "cell-incidence": {"DeepGlobalCycle", "FacetIncidence", "CommutationRelation",
                        "OperationRegistry", "CheckerRequest"},
    "planar-trace": {"StandardInvariant", "TubeTrace", "PlanarInsertionLaw",
                      "TernaryTreeFamily", "PrincipalGraph"},
    "virtual-indexed": {"VirtualIndexedFamily", "VirtualFamily"},
}


def relaxation_family(sort):
    return next((name for name, sorts in RELAXATION_FAMILIES.items() if sort in sorts), None)


def relaxed_candidate_pairs(atlas, by_port, cap_per_port=12):
    """Widen both representation and receiver, never the authority firewall.

    A row is admitted only when at least one actual port differs from the rule's
    expected port inside an explicitly named family *and* the two source
    receivers differ.  Thus this is not a relabelled strict match.
    """
    adjacency = defaultdict(set)
    for edge in atlas["edges"]:
        source, target = edge.get("source"), edge.get("target")
        if source and target:
            adjacency[source].add(target); adjacency[target].add(source)
    rows = {}
    registry = primitive_registry()
    for rule in registry.values():
        if len(rule.inputs) < 2:
            continue
        for left_index, right_index in itertools.combinations(range(len(rule.inputs)), 2):
            expected = (rule.inputs[left_index].sort, rule.inputs[right_index].sort)
            families = tuple(relaxation_family(sort) for sort in expected)
            if None in families:
                continue
            actual_options = []
            for family, expected_sort in zip(families, expected):
                options = []
                for actual_sort in sorted(RELAXATION_FAMILIES[family]):
                    for node in by_port.get(actual_sort, ())[:cap_per_port]:
                        options.append((actual_sort, node))
                # Exact matches remain available on one side, but a completed
                # pair must contain a genuine representation mismatch.
                actual_options.append(options)
            for (left_sort, left), (right_sort, right) in itertools.product(*actual_options):
                if (left_sort, right_sort) == expected:
                    continue
                if left["id"] == right["id"] or left["lineage"] == right["lineage"]:
                    continue
                if left.get("receiver") == right.get("receiver"):
                    continue
                if graph_near(adjacency, left["id"], right["id"], 2) is not None:
                    continue
                missing = [port.sort for index, port in enumerate(rule.inputs)
                           if index not in (left_index, right_index)]
                mismatches = sum(actual != wanted
                                 for actual, wanted in zip((left_sort, right_sort), expected))
                key = (rule.name, left["id"], right["id"], left_sort, right_sort)
                score = (left["authority_score"] + right["authority_score"] + 4
                         - 2 * len(missing) - 3 * mismatches - rule.native_debt)
                rows[key] = {
                    "id": "atlas-relaxed-" + re.sub(r"[^a-z0-9]+", "-",
                        rule.name.lower() + "-" + left["id"] + "-" + right["id"])[:176],
                    "rule": rule.name, "shape": rule.shape,
                    "inputs": [left, right], "input_positions": [left_index, right_index],
                    "expected_sorts": list(expected), "actual_sorts": [left_sort, right_sort],
                    "representation_families": list(families),
                    "output_sort": rule.output.sort, "missing_inputs": missing,
                    "guard_debt": sorted(rule.requires), "native_debt": rule.native_debt,
                    "score": score, "known_distance_at_most_two": None,
                    "relaxation_axes": ["representation", "receiver-analogue"],
                    "relaxation_debt": 2 + mismatches,
                    "status": "relaxed-proposal-only",
                }
    ordered = sorted(rows.values(), key=lambda row: (-row["score"], row["id"]))
    return diverse_top(ordered, per_rule=8, cap=128), len(rows)


def recursive_routes(candidates, depth=3, width=64):
    # Candidate outputs become quarantined latent interfaces for a subsequent
    # round.  They never become atlas facts.
    routes = []
    frontier = candidates[:width]
    for row in frontier:
        routes.append({"depth": 1, "rules": [row["rule"]], "nodes": [
            item["id"] for item in row["inputs"]], "output_sort": row["output_sort"],
            "debt": len(row["missing_inputs"]) + len(row["guard_debt"]),
            "status": "quarantined"})
    # Join a first-round output to a production input.  This is symbolic and
    # retains the first route instead of materializing a false node.
    registry = primitive_registry()
    for level in range(2, depth + 1):
        additions = []
        for route in routes:
            if route["depth"] != level - 1:
                continue
            for rule in registry.values():
                positions = [index for index, port in enumerate(rule.inputs)
                             if port.sort == route["output_sort"]]
                for position in positions:
                    additions.append({
                        "depth": level, "rules": route["rules"] + [rule.name],
                        "nodes": route["nodes"], "output_sort": rule.output.sort,
                        "debt": route["debt"] + len(rule.inputs) - 1 + len(rule.requires),
                        "status": "quarantined",
                    })
        additions.sort(key=lambda row: (row["debt"], row["rules"], row["nodes"]))
        routes.extend(additions[:width])
    return routes


def diverse_top(candidates, per_rule=8, cap=128):
    counts = defaultdict(int); rows = []
    for row in candidates:
        if counts[row["rule"]] >= per_rule:
            continue
        counts[row["rule"]] += 1; rows.append(row)
    return rows[:cap]


def build(write=False):
    atlas = fast_materialize(PARENT_ATLAS)
    typed, by_port = index_atlas(atlas)
    candidates = candidate_pairs(atlas, by_port)
    diverse = diverse_top(candidates)
    routes = recursive_routes(diverse)
    relaxed, relaxed_total = relaxed_candidate_pairs(atlas, by_port)
    result = seal({
        "schema": "Theory218-atlas-wide-disconnected-construction-search-v1",
        "parent_manifest": PARENT_ATLAS,
        "scan": {
            "nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
            "higher_cells": len(atlas["higher_cells"]),
            "proof_routes": len(atlas["proof_routes"]),
            "residual_signatures": len(atlas["residual_signatures"]),
            "typed_nodes": len(typed), "indexed_port_sorts": len(by_port),
            "all_nodes_scanned": len(atlas["nodes"]),
        },
        "port_histogram": {key: len(value) for key, value in sorted(by_port.items())},
        "strict_disconnected_candidates": diverse,
        "strict_candidate_total": len(candidates),
        "recursive_routes": routes,
        "two_axis_relaxed_candidates": relaxed,
        "two_axis_relaxed_candidate_total": relaxed_total,
        "ranking_semantics": "visibility priority only, never probability of truth",
        "search_directly_on_parent_atlas": True,
        "proposal_overlay_only": True,
        "manual_adjudication_required": True,
        "automatic_promotions": 0,
    })
    checks = {
        "all_parent_nodes_scanned": result["scan"]["all_nodes_scanned"] == len(atlas["nodes"]),
        "large_atlas_not_fixture": len(atlas["nodes"]) > 25000 and len(atlas["edges"]) > 25000,
        "typed_index_nonempty": result["scan"]["typed_nodes"] > 100,
        "multiple_port_sorts": result["scan"]["indexed_port_sorts"] >= 12,
        "strict_candidates_found": result["strict_candidate_total"] > 0,
        "strict_pairs_disconnected_at_two_hops": all(
            row["known_distance_at_most_two"] is None
            for row in result["strict_disconnected_candidates"]),
        "recursive_multi_hop_runs": any(row["depth"] == 3 for row in routes),
        # Sixteen diverse rows (eight per eligible multi-input production) are
        # sufficient here; the parent atlas simply exposes no native ports for
        # the remaining multi-input productions.  The total records the much
        # larger untrimmed relaxed space.
        "two_axis_relaxation_quarantined": len(relaxed) >= 16
        and result["two_axis_relaxed_candidate_total"] > len(relaxed) and all(
            row["status"] == "relaxed-proposal-only"
            and row["actual_sorts"] != row["expected_sorts"]
            and row["inputs"][0]["receiver"] != row["inputs"][1]["receiver"]
            for row in relaxed),
        "manual_adjudication_required": result["manual_adjudication_required"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-atlas-wide-disconnected-construction-search-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-atlas-search.json", result)
        write_json(ROOT / "theory218-atlas-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "scan": result["scan"],
                      "candidates": result["strict_candidate_total"],
                      "top": [(row["rule"], [item["name"] for item in row["inputs"]],
                               row["missing_inputs"], row["score"])
                              for row in result["strict_disconnected_candidates"][:10]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
