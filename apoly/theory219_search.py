#!/usr/bin/env python3
"""Structural strict, relaxed, recursive, multi-hop and meta-grammar search."""
from __future__ import annotations

import argparse
import itertools
import json
import re
from collections import defaultdict, deque

from theory154_atlas import fast_materialize
from theory216_core import Production
from theory218_adapter import primitive_registry as parent_registry
from theory218_language import PORTS
from theory219_common import ROOT, finalize_panel, seal, write_json
from theory219_interfaces import PARENT_ATLAS, index_atlas


def production_registry():
    """Parent grammar plus quarantined Theory219 search schemas."""
    P = PORTS
    rows = (
        Production("RouteOccurrenceBranches",
                   (P["EMLTerm"], P["OccurrenceRegistry"], P["BranchChoice"]),
                   P["EMLBranchTerm"], shape="higher-diagram", layer="eml",
                   requires=frozenset({"occurrence-indexed-branch", "descent"}),
                   residual_family="descent", authority="conditional", cost=3),
        Production("TraceMeasureMellinTransform", (P["TraceSpectralMeasure"],),
                   P["MellinPacket"], shape="trace", layer="fox",
                   requires=frozenset({"zero-mode-subtracted", "Fubini-Tonelli"}),
                   authority="analytic-bound", cost=2),
        Production("MellinGammaContourSynthesis",
                   (P["MellinPacket"], P["GammaFactorParameters"],
                    P["ContourParameter"], P["BranchChoice"]),
                   P["FoxSectorSum"], shape="cospan", layer="fox",
                   requires=frozenset({"pole-separation", "convergence-sector"}),
                   residual_family="fox", authority="conditional", cost=4),
        Production("CompleteAlternatingPairingAction",
                   (P["PlanarInsertionLaw"], P["CapCupAction"],
                    P["AnnularRotation"], P["TraceCompatibility"]),
                   P["PlanarTangleAction"], shape="higher-diagram", layer="planar",
                   requires=frozenset({"alternating-pairing-receiver", "bounded-coherence"}),
                   authority="exact-client", cost=4),
        Production("TransferAlternatingToFuss",
                   (P["PlanarTangleAction"], P["ColoredPlanarBasis"]),
                   P["StandardInvariant"], shape="span", layer="planar",
                   requires=frozenset({"Fuss-receiver-transfer"}),
                   residual_family="native-realization", authority="open", native_debt=2, cost=3),
        Production("TestSeparatorExtension",
                   (P["DeepGlobalCycle"], P["DeepFiveCellRegistry"]),
                   P["NativeFillerCertificate"], shape="residual-map", layer="atlas",
                   requires=frozenset({"nested-registry", "exact-span"}),
                   residual_family="chain", authority="exact-client", cost=2),
    )
    registry = parent_registry()
    registry.update({row.name: row for row in rows})
    return registry


def adjacency(atlas):
    graph = defaultdict(set)
    for edge in atlas["edges"]:
        source, target = edge.get("source"), edge.get("target")
        if source and target:
            graph[source].add(target); graph[target].add(source)
    for cell in atlas["higher_cells"]:
        members = list(cell.get("incidence", ()))
        for left, right in itertools.combinations(members, 2):
            graph[left].add(right); graph[right].add(left)
    return graph


def distance_at_most(graph, source, target, bound=3):
    if source == target:
        return 0
    seen, frontier = {source}, {source}
    for depth in range(1, bound + 1):
        frontier = {neighbor for node in frontier for neighbor in graph.get(node, ())
                    if neighbor not in seen}
        if target in frontier:
            return depth
        seen.update(frontier)
    return None


def candidate_id(prefix, rule, inputs):
    text = "-".join([rule] + [row["id"] for row in inputs])
    return prefix + re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:180]


def strict_candidates(atlas, by_port, cap_per_sort=20):
    graph = adjacency(atlas); rows = {}
    for rule in production_registry().values():
        if len(rule.inputs) < 2:
            continue
        options = [by_port.get(port.sort, ())[:cap_per_sort] for port in rule.inputs]
        present = [index for index, values in enumerate(options) if values]
        for size in range(min(len(present), 3), 1, -1):
            for positions in itertools.combinations(present, size):
                for inputs in itertools.product(*(options[index] for index in positions)):
                    if len({row["id"] for row in inputs}) != len(inputs):
                        continue
                    if len({row["lineage"] for row in inputs}) == 1:
                        continue
                    distances = [distance_at_most(graph, left["id"], right["id"], 3)
                                 for left, right in itertools.combinations(inputs, 2)]
                    if distances and all(value is not None for value in distances):
                        continue
                    missing = [port.sort for index, port in enumerate(rule.inputs)
                               if index not in positions]
                    key = (rule.name, tuple(row["id"] for row in inputs), positions)
                    rows[key] = {
                        "id": candidate_id("t219-strict-", rule.name, inputs),
                        "rule": rule.name, "shape": rule.shape,
                        "inputs": list(inputs), "input_positions": list(positions),
                        "output_sort": rule.output.sort, "missing_inputs": missing,
                        "guard_debt": sorted(rule.requires),
                        "native_debt": rule.native_debt,
                        "pair_distances_at_most_three": distances,
                        "score": (sum(row["authority_score"] for row in inputs)
                                  + 4 * len(inputs) - 2 * len(missing)
                                  - len(rule.requires) - 2 * rule.native_debt),
                        "status": "structural-proposal-only",
                    }
    return sorted(rows.values(), key=lambda row: (-row["score"], row["id"]))


RELAXATION_FAMILIES = {
    "local-analytic": {"EMLTerm", "ExactJetSignature", "BranchChoice"},
    "mellin-spectral": {"TraceSpectralMeasure", "HeatTrace", "MellinPacket",
                         "FoxParameterPacket", "FoxSectorSum", "PoleLatticeSample",
                         "GammaFactorParameters", "AtomicSpectralPacket"},
    "cell-incidence": {"DeepGlobalCycle", "FacetIncidence", "CommutationRelation",
                        "OperationRegistry", "DeepFiveCellRegistry"},
    "planar-trace": {"StandardInvariant", "TubeTrace", "PlanarInsertionLaw",
                      "TernaryTreeFamily", "ColoredPlanarBasis"},
    "search-control": {"CheckerRequest", "CounterexamplePacket", "DisconnectedAtlasPair",
                       "ParetoPortfolio", "MetaRuleProposal"},
}


def family(sort):
    return next((name for name, sorts in RELAXATION_FAMILIES.items() if sort in sorts), None)


def relaxed_candidates(atlas, by_port, cap_per_sort=8):
    graph = adjacency(atlas); rows = {}
    for rule in production_registry().values():
        if len(rule.inputs) < 2:
            continue
        for i, j in itertools.combinations(range(len(rule.inputs)), 2):
            expected = (rule.inputs[i].sort, rule.inputs[j].sort)
            families = (family(expected[0]), family(expected[1]))
            if None in families:
                continue
            left_options = [(sort, row) for sort in sorted(RELAXATION_FAMILIES[families[0]])
                            for row in by_port.get(sort, ())[:cap_per_sort]]
            right_options = [(sort, row) for sort in sorted(RELAXATION_FAMILIES[families[1]])
                             for row in by_port.get(sort, ())[:cap_per_sort]]
            for (left_sort, left), (right_sort, right) in itertools.product(left_options, right_options):
                if (left_sort, right_sort) == expected:
                    continue
                if left["id"] == right["id"] or left["receiver"] == right["receiver"]:
                    continue
                if distance_at_most(graph, left["id"], right["id"], 2) is not None:
                    continue
                mismatches = sum(a != b for a, b in zip((left_sort, right_sort), expected))
                inputs = [left, right]
                key = (rule.name, left["id"], right["id"], left_sort, right_sort)
                rows[key] = {
                    "id": candidate_id("t219-relaxed-", rule.name, inputs)
                          + "-" + re.sub(r"[^a-z0-9]+", "-",
                                         (left_sort + "-" + right_sort).lower()),
                    "rule": rule.name, "shape": rule.shape, "inputs": inputs,
                    "input_positions": [i, j], "expected_sorts": list(expected),
                    "actual_sorts": [left_sort, right_sort],
                    "representation_families": list(families),
                    "output_sort": rule.output.sort,
                    "missing_inputs": [port.sort for k, port in enumerate(rule.inputs)
                                       if k not in (i, j)],
                    "guard_debt": sorted(rule.requires), "native_debt": rule.native_debt,
                    "relaxation_axes": ["representation-family", "receiver"],
                    "relaxation_debt": 2 + mismatches,
                    "score": (left["authority_score"] + right["authority_score"]
                              - 3 * mismatches - rule.native_debt),
                    "status": "two-axis-relaxed-proposal-only",
                }
    return sorted(rows.values(), key=lambda row: (-row["score"], row["id"]))


def diverse(rows, cap=160, per_rule=12, per_shape=40):
    rule_counts, shape_counts, answer = defaultdict(int), defaultdict(int), []
    for row in rows:
        if rule_counts[row["rule"]] >= per_rule or shape_counts[row["shape"]] >= per_shape:
            continue
        rule_counts[row["rule"]] += 1; shape_counts[row["shape"]] += 1
        answer.append(row)
        if len(answer) == cap:
            break
    return answer


def recursive_routes(seeds, depth=5, width=128):
    registry = production_registry(); routes = []
    frontier = [{"rules": [row["rule"]], "nodes": [n["id"] for n in row["inputs"]],
                 "output_sort": row["output_sort"],
                 "debt": len(row["missing_inputs"]) + len(row["guard_debt"])
                         + row.get("relaxation_debt", 0),
                 "depth": 1, "origin": row["id"]} for row in seeds[:width]]
    routes.extend(frontier)
    for level in range(2, depth + 1):
        additions = {}
        for route in frontier:
            for rule in registry.values():
                for position, port in enumerate(rule.inputs):
                    if port.sort != route["output_sort"]:
                        continue
                    row = {
                        "rules": route["rules"] + [rule.name], "nodes": route["nodes"],
                        "output_sort": rule.output.sort,
                        "debt": route["debt"] + len(rule.inputs) - 1 + len(rule.requires)
                                + rule.native_debt,
                        "depth": level, "joined_input_position": position,
                        "origin": route["origin"], "status": "quarantined-recursive-route",
                    }
                    key = (tuple(row["rules"]), tuple(row["nodes"]), row["output_sort"])
                    additions[key] = row
        frontier = sorted(additions.values(), key=lambda row: (row["debt"], row["rules"], row["nodes"]))[:width]
        routes.extend(frontier)
    return routes


def meta_patterns(routes):
    proposals = []
    patterns = {
        "TransformCheckDischarge": {"CheckCandidateBody", "AdjudicateCandidate"},
        "CounterexampleRefineRecheck": {"RunCounterexampleFeedback", "RefineVirtualIndexedFamily"},
        "SeparatorCompletion": {"TestSeparatorExtension", "SolveDeepBoundary"},
        "MellinFactorResidue": {"TraceMeasureMellinTransform", "MellinGammaContourSynthesis"},
        "PlanarReceiverTransfer": {"CompleteAlternatingPairingAction", "TransferAlternatingToFuss"},
    }
    for name, signature in patterns.items():
        supporting = [row for row in routes if signature <= set(row["rules"])]
        proposals.append({
            "name": name, "signature": sorted(signature),
            "support_count": len(supporting),
            "sample_routes": [row["rules"] for row in supporting[:6]],
            "status": "quarantined-meta-pattern",
        })
    return proposals


def build(write=False):
    atlas = fast_materialize(PARENT_ATLAS)
    typed, by_port, _overlay = index_atlas(atlas)
    strict_all = strict_candidates(atlas, by_port)
    relaxed_all = relaxed_candidates(atlas, by_port)
    strict = diverse(strict_all); relaxed = diverse(relaxed_all, cap=128, per_rule=8)
    routes = recursive_routes(strict + relaxed, depth=5)
    meta = meta_patterns(routes)
    result = seal({
        "schema": "Theory219-structural-multimode-atlas-search-v1",
        "parent_manifest": PARENT_ATLAS,
        "scan": {key: len(atlas[key]) for key in
                 ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "structural_typed_nodes": len(typed), "indexed_port_sorts": len(by_port),
        "strict_candidate_total": len(strict_all), "strict_portfolio": strict,
        "two_axis_relaxed_total": len(relaxed_all), "relaxed_portfolio": relaxed,
        "recursive_routes": routes, "recursive_depth": max(row["depth"] for row in routes),
        "meta_grammar_patterns": meta,
        "search_modes": ["strict", "two-axis-relaxed", "recursive", "multi-hop", "meta-grammar"],
        "strict_input_authority": "structural contracts only",
        "proposal_overlay_only": True, "manual_adjudication_required": True,
        "automatic_promotions": 0,
    })
    checks = {
        "full_Theory218_atlas_scanned": result["scan"]["nodes"] == 25626,
        "structural_index_used": result["structural_typed_nodes"] >= 30,
        "strict_candidates_found": len(strict_all) >= 10,
        "strict_portfolio_diverse": len({row["rule"] for row in strict}) >= 3,
        "two_axis_relaxation_genuine": len(relaxed_all) > 0 and all(
            row["actual_sorts"] != row["expected_sorts"]
            and row["inputs"][0]["receiver"] != row["inputs"][1]["receiver"]
            for row in relaxed),
        "five_hop_recursion_runs": any(row["depth"] == 5 for row in routes),
        "meta_patterns_retained": len(meta) == 5,
        "manual_adjudication_required": result["manual_adjudication_required"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-structural-multimode-atlas-search-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-search.json", result)
        write_json(ROOT / "theory219-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "strict": [result["strict_candidate_total"], len(result["strict_portfolio"])],
                      "relaxed": [result["two_axis_relaxed_total"], len(result["relaxed_portfolio"])],
                      "routes": len(result["recursive_routes"]),
                      "depth": result["recursive_depth"],
                      "meta": [(x["name"], x["support_count"]) for x in result["meta_grammar_patterns"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
