#!/usr/bin/env python3
"""Calibrated multimode search over the enriched Native Receiver halo."""
from __future__ import annotations

import argparse
import itertools
import json
import re
from collections import Counter, defaultdict

from theory154_atlas import fast_materialize
from theory216_core import Port, Production
from theory218_adapter import primitive_registry as parent_registry
from theory220_common import ROOT, finalize_panel, load, seal, write_json
from theory220_interfaces import PARENT_ATLAS, index_atlas


def P(name):
    return Port(name)


def production_registry():
    rows = (
        Production("ConstructResidualCompleteFussFold", (P("TernaryTreeFamily"), P("AlternatingPairingFamily")),
                   P("ResidualCompleteFussFold"), shape="fold", layer="planar",
                   requires=frozenset({"addressed-middle-residual"}), residual_family="fold",
                   authority="exact-client", cost=2),
        Production("LiftRestrictedFussAction", (P("ResidualCompleteFussFold"), P("PlanarTangleAction")),
                   P("RestrictedFussAction"), shape="span", layer="planar",
                   requires=frozenset({"middle-frozen-section"}), residual_family="native-realization",
                   authority="exact-client", native_debt=1, cost=2),
        Production("CompleteFiniteAnnularVonNeumann", (P("AnnularTubeControl"), P("PositiveNormalTrace")),
                   P("VonNeumannCompletion"), shape="trace", layer="operator",
                   requires=frozenset({"finite-action-groupoid"}), authority="exact-client", cost=2),
        Production("CompareFussStandardInvariant",
                   (P("RestrictedFussAction"), P("StandardInvariant"), P("VonNeumannCompletion")),
                   P("StandardInvariantComparison"), shape="cospan", layer="subfactor",
                   requires=frozenset({"full-planar-action", "symmetric-envelope"}),
                   residual_family="native-realization", authority="open", native_debt=3, cost=4),
        Production("BuildSymmetricEnvelope",
                   (P("StandardInvariant"), P("PositiveNormalTrace"), P("VonNeumannCompletion")),
                   P("TubeCompletion"), shape="higher-diagram", layer="subfactor",
                   requires=frozenset({"symmetric-enveloping-inclusion"}),
                   residual_family="native-realization", authority="open", native_debt=2, cost=4),
        Production("TraceSpectrumDeterminant",
                   (P("TraceSpectralMeasure"), P("DeterminantClassCertificate")),
                   P("DeterminantMoment"), shape="trace", layer="spectral",
                   requires=frozenset({"log-integrability"}), authority="analytic-bound", cost=2),
        Production("AssembleL2Torsion",
                   (P("HilbertChainComplex"), P("DeterminantClassCertificate"), P("DeterminantMoment")),
                   P("L2Torsion"), shape="totalizer", layer="spectral",
                   requires=frozenset({"closed-Laplacians", "degreewise-determinant-class"}),
                   residual_family="native-realization", authority="conditional", native_debt=2, cost=4),
        Production("BarcodeRegistryObstruction",
                   (P("RegistryStabilityTower"), P("SeparatorLifetime"), P("NativeFillerCertificate")),
                   P("ObstructionBarcode"), shape="higher-diagram", layer="work2",
                   requires=frozenset({"filtration-label-retained"}), authority="exact-client", cost=3),
        Production("LiftHodgeCycle",
                   (P("SelectedHodgeClass"), P("SelectedChowCycle"), P("SmoothProjectiveTarget")),
                   P("NativeRealizationData"), shape="cospan", layer="hodge",
                   requires=frozenset({"cycle-class-equality", "coefficient-guard"}),
                   residual_family="native-realization", authority="conditional", native_debt=2, cost=4),
        Production("GlobalizeKahlerComparison",
                   (P("KahlerResponse"), P("ResponseJet"), P("SameObjectComparison")),
                   P("NativeRealizationData"), shape="higher-diagram", layer="kahler",
                   requires=frozenset({"off-diagonal-response", "nonlinear-moment-correspondence"}),
                   residual_family="native-realization", authority="open", native_debt=3, cost=5),
        Production("GlobalizeBuildingFiller",
                   (P("BuildingHorn"), P("CartanDefect"), P("BuildingMorphism")),
                   P("NativeRealizationData"), shape="higher-diagram", layer="discrete-Lie",
                   requires=frozenset({"measurable-boundary-map", "apartment-globalization"}),
                   residual_family="native-realization", authority="open", native_debt=3, cost=5),
        Production("MeasuredGroupoidSpectrum",
                   (P("MeasuredActionGroupoid"), P("VonNeumannDimension")),
                   P("TraceSpectralMeasure"), shape="trace", layer="RDIC",
                   requires=frozenset({"semifinite-normal-trace", "closed-incidence-operator"}),
                   authority="conditional", native_debt=1, cost=3),
        Production("ObserverFormalNativeLadder",
                   (P("ObserverVanishing"), P("FormalFiller"), P("NativeRealizationData")),
                   P("NativeReceiverHalo"), shape="higher-diagram", layer="meta",
                   requires=frozenset({"receiver-specific-realization"}),
                   residual_family="native-realization", authority="proposal", native_debt=2, cost=3),
    )
    registry = parent_registry()
    registry.update({row.name: row for row in rows})
    return registry


VIRTUAL_NODES = (
    ("t220-client-fuss-fold", "Residual-complete Fuss fold", "fuss-fold", "exact-client",
     ("ResidualCompleteFussFold", "RestrictedFussAction", "AlternatingPairingFamily")),
    ("t220-client-completion", "Finite positive annular completion", "completion", "exact-client",
     ("PositiveNormalTrace", "VonNeumannCompletion", "AnnularTubeControl")),
    ("t220-client-barcode", "Deep obstruction barcode", "barcode", "finite-exact",
     ("ObstructionBarcode", "RegistryStabilityTower", "SeparatorLifetime")),
    ("t220-client-determinant", "Non-atomic determinant completion", "determinant", "analytic-bound",
     ("DeterminantMoment", "DeterminantClassCertificate", "TraceSpectralMeasure")),
    ("t220-client-benchmarks", "Native receiver benchmark halo", "benchmark", "manual-scoped",
     ("NativeReceiverHalo", "ObserverVanishing", "FormalFiller", "NativeRealizationData")),
)


def enriched_index(atlas):
    typed, by_port, overlay = index_atlas(atlas)
    typed = list(typed); by_port = defaultdict(list, {key: list(value) for key, value in by_port.items()})
    for identifier, name, receiver, status, ports in VIRTUAL_NODES:
        row = {"id": identifier, "name": name, "lineage": "theory220-live-client",
               "status": status, "receiver": receiver, "authority_score": 4,
               "ports": tuple(ports), "contract_provenance": ("Theory220-live-client",),
               "evidence_schema": None}
        typed.append(row)
        for port in ports:
            by_port[port].append(row)
    for rows in by_port.values():
        rows.sort(key=lambda row: (-row["authority_score"], row["id"]))
    return typed, by_port, overlay


def adjacency(atlas):
    graph = defaultdict(set)
    for edge in atlas["edges"]:
        a, b = edge.get("source"), edge.get("target")
        if a and b: graph[a].add(b); graph[b].add(a)
    for cell in atlas["higher_cells"]:
        for a, b in itertools.combinations(cell.get("incidence", ()), 2):
            graph[a].add(b); graph[b].add(a)
    return graph


def distance(graph, source, target, bound=3):
    if source == target: return 0
    seen, frontier = {source}, {source}
    for depth in range(1, bound + 1):
        frontier = {y for x in frontier for y in graph.get(x, ()) if y not in seen}
        if target in frontier: return depth
        seen.update(frontier)
    return None


def cid(prefix, rule, inputs, suffix=""):
    raw = "-".join([rule] + [x["id"] for x in inputs] + ([suffix] if suffix else []))
    return prefix + re.sub(r"[^a-z0-9]+", "-", raw.lower()).strip("-")[:190]


def strict_candidates(atlas, by_port, cap=14):
    graph, out = adjacency(atlas), {}
    for rule in production_registry().values():
        if len(rule.inputs) < 2: continue
        options = [by_port.get(p.sort, ())[:cap] for p in rule.inputs]
        present = [i for i, xs in enumerate(options) if xs]
        for size in range(min(3, len(present)), 1, -1):
            for positions in itertools.combinations(present, size):
                for inputs in itertools.product(*(options[i] for i in positions)):
                    if len({x["id"] for x in inputs}) < len(inputs): continue
                    if len({x["lineage"] for x in inputs}) == 1: continue
                    ds = [distance(graph, a["id"], b["id"]) for a, b in itertools.combinations(inputs, 2)]
                    if ds and all(x is not None for x in ds): continue
                    missing = [p.sort for i, p in enumerate(rule.inputs) if i not in positions]
                    row = {"id": cid("t220-strict-", rule.name, inputs), "rule": rule.name,
                           "shape": rule.shape, "inputs": list(inputs), "input_positions": list(positions),
                           "output_sort": rule.output.sort, "missing_inputs": missing,
                           "guard_debt": sorted(rule.requires), "native_debt": rule.native_debt,
                           "score": sum(x["authority_score"] for x in inputs) + 4*len(inputs)
                                    - 2*len(missing) - len(rule.requires) - 2*rule.native_debt,
                           "status": "strict-structural-proposal-only"}
                    out[(rule.name, tuple(x["id"] for x in inputs), positions)] = row
    return sorted(out.values(), key=lambda x: (-x["score"], x["id"]))


FAMILIES = {
    "analytic": {"EMLTerm", "ExactJetSignature", "BranchChoice", "ResponseJet", "KahlerResponse"},
    "spectral": {"TraceSpectralMeasure", "HeatTrace", "MellinPacket", "DeterminantMoment",
                 "DeterminantClassCertificate", "L2BettiProfile", "L2Torsion", "TubeTrace"},
    "planar": {"TernaryTreeFamily", "AlternatingPairingFamily", "PlanarTangleAction",
               "RestrictedFussAction", "StandardInvariant", "AnnularTubeControl", "PositiveNormalTrace"},
    "fill": {"ObserverVanishing", "FormalFiller", "NativeFillerCertificate", "NativeRealizationData",
             "SeparatorLifetime", "ObstructionBarcode", "BuildingHorn", "CartanDefect"},
    "hodge": {"AlgebraicCycle", "SelectedChowCycle", "SelectedHodgeClass", "HodgeFiltration",
              "SmoothProjectiveTarget", "CycleRelation"},
    "groupoid": {"ActionGroupoid", "MeasuredActionGroupoid", "VonNeumannDimension",
                 "VonNeumannCompletion", "BuildingPacket", "BuildingMorphism"},
}


def family(sort):
    return next((name for name, sorts in FAMILIES.items() if sort in sorts), None)


def relaxed_candidates(atlas, by_port, two_axis=False, cap=5):
    graph, out = adjacency(atlas), {}
    for rule in production_registry().values():
        if len(rule.inputs) < 2: continue
        for i, j in itertools.combinations(range(len(rule.inputs)), 2):
            expected = (rule.inputs[i].sort, rule.inputs[j].sort)
            fs = (family(expected[0]), family(expected[1]))
            if None in fs: continue
            left = [(s, x) for s in sorted(FAMILIES[fs[0]]) for x in by_port.get(s, ())[:cap]]
            right = [(s, x) for s in sorted(FAMILIES[fs[1]]) for x in by_port.get(s, ())[:cap]]
            for (sa, a), (sb, b) in itertools.product(left, right):
                mismatch = (sa != expected[0]) + (sb != expected[1])
                if mismatch != (2 if two_axis else 1): continue
                if a["id"] == b["id"]: continue
                if two_axis and a["receiver"] == b["receiver"]: continue
                if distance(graph, a["id"], b["id"], 2) is not None: continue
                inputs = [a, b]; label = "two-axis" if two_axis else "one-axis"
                row = {"id": cid(f"t220-{label}-", rule.name, inputs, sa+sb), "rule": rule.name,
                       "shape": rule.shape, "inputs": inputs, "input_positions": [i, j],
                       "expected_sorts": list(expected), "actual_sorts": [sa, sb],
                       "output_sort": rule.output.sort,
                       "missing_inputs": [p.sort for k, p in enumerate(rule.inputs) if k not in (i,j)],
                       "guard_debt": sorted(rule.requires), "native_debt": rule.native_debt,
                       "relaxation_axes": ["representation-family"] + (["receiver"] if two_axis else []),
                       "relaxation_debt": mismatch + int(two_axis),
                       "score": a["authority_score"] + b["authority_score"] - 3*mismatch-rule.native_debt,
                       "status": f"{label}-relaxed-proposal-only"}
                out[(rule.name, a["id"], b["id"], sa, sb)] = row
    return sorted(out.values(), key=lambda x: (-x["score"], x["id"]))


def diverse(rows, cap, per_rule=10, per_shape=30):
    rc, sc, out = Counter(), Counter(), []
    for row in rows:
        if rc[row["rule"]] >= per_rule or sc[row["shape"]] >= per_shape: continue
        rc[row["rule"]] += 1; sc[row["shape"]] += 1; out.append(row)
        if len(out) == cap: break
    return out


def recursive_routes(seeds, depth=6, width=160):
    registry = production_registry(); routes = []
    frontier = [{"rules": [x["rule"]], "nodes": [n["id"] for n in x["inputs"]],
                 "output_sort": x["output_sort"], "debt": len(x["missing_inputs"])
                 + len(x["guard_debt"]) + x.get("relaxation_debt", 0),
                 "depth": 1, "origin": x["id"], "status": "quarantined-recursive-route"}
                for x in seeds[:width]]
    routes.extend(frontier)
    for level in range(2, depth+1):
        additions = {}
        for route in frontier:
            for rule in registry.values():
                for position, port in enumerate(rule.inputs):
                    if port.sort != route["output_sort"]: continue
                    row = {"rules": route["rules"]+[rule.name], "nodes": route["nodes"],
                           "output_sort": rule.output.sort, "debt": route["debt"]+len(rule.inputs)-1
                           + len(rule.requires)+rule.native_debt, "depth": level,
                           "joined_input_position": position, "origin": route["origin"],
                           "status": "quarantined-recursive-route"}
                    additions[(tuple(row["rules"]), tuple(row["nodes"]), row["output_sort"])] = row
        frontier = sorted(additions.values(), key=lambda x: (x["debt"], x["rules"], x["nodes"]))[:width]
        routes.extend(frontier)
    return routes


def meta_patterns(routes):
    patterns = {
        "ResidualFoldReceiverCompletion": {"ConstructResidualCompleteFussFold", "LiftRestrictedFussAction"},
        "StandardInvariantCompletion": {"CompareFussStandardInvariant", "BuildSymmetricEnvelope"},
        "TraceDeterminantTorsion": {"TraceSpectrumDeterminant", "AssembleL2Torsion"},
        "ObserverFormalNative": {"ObserverFormalNativeLadder"},
        "HodgeNativeLift": {"LiftHodgeCycle"},
        "BuildingNativeLift": {"GlobalizeBuildingFiller"},
        "RegistryBarcode": {"BarcodeRegistryObstruction"},
    }
    return [{"name": name, "signature": sorted(signature),
             "support_count": sum(signature <= set(row["rules"]) for row in routes),
             "sample_routes": [row["rules"] for row in routes if signature <= set(row["rules"])][:5],
             "status": "quarantined-meta-pattern"} for name, signature in patterns.items()]


def build(write=False):
    atlas = fast_materialize(PARENT_ATLAS); typed, by_port, _ = enriched_index(atlas)
    strict_all = strict_candidates(atlas, by_port)
    one_all = relaxed_candidates(atlas, by_port, False)
    two_all = relaxed_candidates(atlas, by_port, True)
    strict = diverse(strict_all, 144); one = diverse(one_all, 96, 8); two = diverse(two_all, 96, 8)
    routes = recursive_routes(strict + one + two)
    latent = [row for row in strict + one + two if row["missing_inputs"] or row["shape"] in
              {"span", "cospan", "cone", "fibre", "residual-map", "higher-diagram"}][:160]
    spectral_sorts = FAMILIES["spectral"]
    spectral = [row for row in strict+one+two if row["output_sort"] in spectral_sorts
                or any(sort in spectral_sorts for sort in row.get("missing_inputs", ()))][:128]
    meta = meta_patterns(routes)
    result = seal({
        "schema": "Theory220-calibrated-native-receiver-multimode-search-v1",
        "parent_manifest": PARENT_ATLAS, "calibration": load("theory220-calibration.json")["digest"],
        "scan": {k: len(atlas[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},
        "typed_nodes_including_live_clients": len(typed), "indexed_port_sorts": len(by_port),
        "strict_total": len(strict_all), "strict_portfolio": strict,
        "one_axis_relaxed_total": len(one_all), "one_axis_portfolio": one,
        "two_axis_relaxed_total": len(two_all), "two_axis_portfolio": two,
        "recursive_routes": routes, "recursive_depth": max(row["depth"] for row in routes),
        "recursive_requested_depth": 6,
        "recursive_fixed_point": max(row["depth"] for row in routes) < 6,
        "latent_shape_portfolio": latent, "spectral_portfolio": spectral,
        "meta_grammar_patterns": meta,
        "search_modes": ["strict", "one-axis-relaxed", "two-axis-relaxed", "recursive-multi-hop",
                         "latent-shape", "spectral", "meta-grammar"],
        "calibration_scope": "12 masked positive links and 12 hostile controls; local, not global precision/recall",
        "proposal_overlay_only": True, "manual_adjudication_required": True,
        "automatic_promotions": 0,
    })
    checks = {
        "full_Theory219_atlas_scanned": result["scan"]["nodes"] == 25673,
        "live_exact_clients_included": len(typed) == 153,
        "strict_candidates_found": len(strict_all) >= 20,
        "one_axis_candidates_found": len(one_all) > 0,
        "two_axis_candidates_found": len(two_all) > 0,
        "bounded_recursion_reaches_fixed_point": result["recursive_depth"] >= 4
                                                   and result["recursive_fixed_point"],
        "latent_shapes_visible": len(latent) > 0,
        "spectral_routes_visible": len(spectral) > 0,
        "seven_meta_patterns": len(meta) == 7,
        "manual_firewall": result["manual_adjudication_required"] and result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory220-calibrated-native-receiver-search-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory220-search.json", result)
        write_json(ROOT / "theory220-search-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "totals": [result["strict_total"], result["one_axis_relaxed_total"], result["two_axis_relaxed_total"]],
                      "portfolios": [len(result["strict_portfolio"]), len(result["one_axis_portfolio"]), len(result["two_axis_portfolio"])],
                      "routes": len(result["recursive_routes"]), "depth": result["recursive_depth"],
                      "meta": [(x["name"],x["support_count"]) for x in result["meta_grammar_patterns"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k:v for k,v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
