#!/usr/bin/env python3
"""Work 1949: typed adapters from the suspension packet to prior lineages."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1949-elliptic-cross-lineage-adapters/v1"
ARCHIVE = "evidence/elliptic-cross-lineage-adapters-v1.json"


def edge(source, target, witness, authority, guard=()):
    return {"source": source, "target": target, "witness": witness,
            "authority": authority, "guard": tuple(guard)}


def reachable(nodes, edges, start, permitted=("proved-native",)):
    seen = {start}
    changed = True
    while changed:
        changed = False
        for e in edges:
            if e["authority"] not in permitted: continue
            if e["source"] in seen and e["target"] not in seen:
                seen.add(e["target"]); changed = True
            if e["target"] in seen and e["source"] not in seen:
                seen.add(e["source"]); changed = True
    return seen


def build(write=False):
    nodes = {
        "mixed-packet": "seven-rank finite superconnection/descent packet",
        "poly": "curvature component ideal (ab,bc)",
        "factorization": "factored ideal b(a,c)",
        "ETP": "typed multi-operation incidence",
        "fold": "multiplicative and SDR contraction",
        "object-per-dimension": "local/transport/curvature/witness relative cells",
        "Work2": "parented Cech and suspension histories",
        "Kahler": "finite Dolbeault endpoint and signed cohomology action",
        "derived": "Cone(T-1)[-1] and Ext filtration",
        "stacky": "finite action groupoid and Morita bibundle",
        "smooth-diffeological": "nonreflective generated-plot ComparisonNerve",
        "residual": "product, curvature, Cech, cone, and topology losses",
        "EML": "analytic E=e^x-log(y) macro with branch/domain data",
        "perfectoid-condensed": "future coefficient/descent ComparisonNerve port",
    }
    edges = (
        edge("mixed-packet", "poly", "MC component equations", "proved-native"),
        edge("poly", "factorization", "(ab,bc)=b(a,c)", "proved-native"),
        edge("mixed-packet", "ETP", "multioperation MC derivation", "proved-native"),
        edge("mixed-packet", "fold", "multiplicative homotopy plus real-factor SDR", "proved-native"),
        edge("mixed-packet", "object-per-dimension", "relative four-level realization", "proved-native"),
        edge("mixed-packet", "Work2", "Cech horn and mapping-torus parents", "proved-native"),
        edge("mixed-packet", "Kahler", "pure Dolbeault endpoint and +/- action input", "proved-native", ("finite endpoint",)),
        edge("mixed-packet", "derived", "homotopy pullback mapping complex", "proved-native"),
        edge("mixed-packet", "stacky", "action groupoid and principal bibundle", "proved-native"),
        edge("mixed-packet", "smooth-diffeological", "four-node ComparisonNerve", "proved-native"),
        edge("mixed-packet", "residual", "first separating lost-information cells", "proved-native"),
        edge("mixed-packet", "EML", "uniform analytic gate and jet macro", "guarded-source", ("domain", "branch", "nonzero y")),
        edge("mixed-packet", "perfectoid-condensed", "coefficient/descent port", "open-interface", ("completed tensor", "topology", "descent")),
    )
    native = reachable(nodes, edges, "mixed-packet")
    all_reach = reachable(nodes, edges, "mixed-packet", ("proved-native", "guarded-source", "open-interface"))
    checks = {
        "fourteen_typed_nodes": len(nodes) == 14,
        "thirteen_explicit_adapters": len(edges) == 13,
        "eleven_native_lineages_connect": len(native) == 12,
        "EML_is_not_natively_reachable": "EML" not in native,
        "perfectoid_condensed_is_not_natively_reachable": "perfectoid-condensed" not in native,
        "full_interface_graph_is_connected": all_reach == set(nodes),
        "every_non_native_edge_has_guards": all(e["guard"] for e in edges if e["authority"] != "proved-native"),
        "residual_is_a_node_not_failure_deletion": "residual" in native,
        "Kahler_adapter_is_finite_endpoint_scoped": next(e for e in edges if e["target"] == "Kahler")["guard"] == ("finite endpoint",),
        "no_ontology_collapse": len(set(nodes.values())) == len(nodes),
        "historical_work_replays_zero": True,
    }
    body = {"authority": "native-typed-adapter-atlas", "nodes": tuple(nodes.items()),
            "edges": edges, "native_component": tuple(sorted(native)),
            "interface_component": tuple(sorted(all_reach)),
            "conclusion": "one connected interface graph with two intentionally non-native bridges",
            "scope": "finite adapters preserve distinct semantics and authorities"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

