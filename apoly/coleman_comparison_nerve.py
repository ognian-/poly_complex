"""Work 1844: build the guarded Coleman ComparisonNerve."""
from __future__ import annotations

import argparse
from collections import Counter

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1844-Coleman-ComparisonNerve/v1"
ARCHIVE = "evidence/Coleman-ComparisonNerve-v1.json"

NODES = (
    ("U", "CyclotomicUnitNormLimit", "multiplicative-derived", "sourced"),
    ("NF", "ColemanNormFixedPowerSeries", "formal-analytic", "sourced"),
    ("TF", "TauMinusIdentityFibre", "additive-derived", "sourced"),
    ("SL", "SyntomicTraceLimitPointR1", "syntomic", "sourced"),
    ("PF", "RelativePrismaticColemanFibre", "prismatic", "sourced"),
    ("TL", "FilteredTHHTransferLimit", "cyclotomic-synthetic", "sourced"),
    ("RT", "RelativeFilteredTHHTensorMIw", "cyclotomic-synthetic", "sourced"),
    ("MI", "MIwSyntheticSpectrum", "Iwasawa-spectral", "sourced"),
    ("TI", "TauInverseLimit", "Iwasawa-algebraic", "sourced"),
    ("AI", "AinfCyclotomicDual", "perfectoid-period", "sourced"),
    ("OF", "FiniteOrbitFactorFamily", "finite-factorization", "native"),
    ("RC", "FiniteReducedColemanOperator", "finite-polynomial", "native"),
    ("LD", "FiniteLogDerivativeOrbitSum", "finite-rational", "native"),
    ("FT", "FiniteTauLiftTree", "finite-fold", "native"),
    ("FL", "FiniteFreeLoopTransfer", "finite-topological", "native"),
    ("TR", "FiniteTracePacket", "finite-algebra", "native"),
    ("SR", "StackyResidualFibration", "finite-groupoid", "native"),
    ("FD", "FrobeniusProjectionDefect", "finite-residual", "native"),
    ("SS", "ShiftedFiniteTower", "finite-tower", "native"),
)


def edge(identifier, source, target, kind, authority, guard):
    return {"id": identifier, "source": source, "target": target,
            "kind": kind, "authority": authority, "guard": guard}


EDGES = (
    edge("e01","U","NF","Coleman equivalence","cited theorem","p-completed norm tower"),
    edge("e02","NF","TF","q d/dq log","cited recovery","nonzero units and completion"),
    edge("e03","U","SL","Zp(1)-Gm identification","cited recovery","point X and r=1"),
    edge("e04","SL","PF","syntomic trace-limit equivalence","cited corollary","proper regular point specialization"),
    edge("e05","PF","TF","shift-minus-id specialization","cited recovery","q-de Rham point computation"),
    edge("e06","TL","RT","filtered THH limit equivalence","cited main theorem","paper hypotheses"),
    edge("e07","RT","MI","completed tensor coefficient","cited main theorem","completion twist and shift"),
    edge("e08","MI","TI","pi0 tau-limit","cited comparison","connective pi0"),
    edge("e09","TI","AI","Ainf continuous dual","cited comparison","cyclotomic perfectoid ring"),
    edge("e10","OF","RC","tau after orbit product","native theorem","finite Q(zeta3) polynomial"),
    edge("e11","OF","LD","dlog orbit-product rule","native theorem","nonzero fraction field"),
    edge("e12","RC","LD","dlog reduced norm response","native derived cell","nonzero finite model"),
    edge("e13","FT","FD","componentwise Frobenius defect","native theorem","finite tau tower"),
    edge("e14","FD","SS","successor-shift repair","native theorem","same inverse system"),
    edge("e15","FT","SS","compatible tail shift","native theorem","truncated boundary retained"),
    edge("e16","FL","SR","lift-labelled transfer fibre","native theorem","finite winding schema"),
    edge("e17","TR","SR","trace witness fibration","native theorem","finite quadratic quotient"),
    edge("a01","RC","NF","Coleman-formula shape","shape adapter","finite-to-complete not asserted"),
    edge("a02","LD","TF","logarithmic-response shape","shape adapter","formal domains separated"),
    edge("a03","FT","TI","inverse-system shape","shape adapter","finite field not Zp completion"),
    edge("a04","FL","TL","free-loop transfer formula","guarded source adapter","spectral theorem imported"),
    edge("a05","TR","PF","trace/projection/base-change shape","shape adapter","F-gauge theorem conditional"),
    edge("a06","SR","MI","residual coefficient shape","open adapter","no spectral groupoid realization"),
)

HIGHER = (
    {"id":"h01", "name":"Coleman recovery face", "boundary":("e01","e02","e05","e04","e03"), "authority":"cited source comparison"},
    {"id":"h02", "name":"finite orbit-norm dlog triangle", "boundary":("e10","e12","e11"), "authority":"native finite proof"},
    {"id":"h03", "name":"finite Frobenius repair triangle", "boundary":("e13","e14","e15"), "authority":"native finite proof"},
    {"id":"h04", "name":"finite trace base-change witness cell", "boundary":("e17",), "authority":"native finite proof with internal square"},
)


def components(nodes, edges):
    parent = {node[0]: node[0] for node in nodes}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b):
        a, b = find(a), find(b)
        if a != b: parent[b] = a
    for row in edges: union(row["source"], row["target"])
    return len({find(x) for x in parent})


def build(write=False):
    ids = {node[0] for node in NODES}
    edge_ids = {row["id"] for row in EDGES}
    components_count = components(NODES, EDGES)
    cycle_rank = len(EDGES) - len(NODES) + components_count
    authorities = Counter(row["authority"] for row in EDGES)
    checks = {
        "nineteen_typed_nodes": len(NODES) == 19 and len(ids) == 19,
        "twenty_three_typed_edges": len(EDGES) == 23 and len(edge_ids) == 23,
        "all_edge_endpoints_exist": all(row["source"] in ids and row["target"] in ids for row in EDGES),
        "four_higher_cells": len(HIGHER) == 4,
        "all_higher_boundaries_exist": all(all(edge in edge_ids for edge in cell["boundary"]) for cell in HIGHER),
        "sourced_and_native_nodes_separate": Counter(node[3] for node in NODES) == {"sourced": 10, "native": 9},
        "shape_adapters_not_equivalences": all("equivalence" not in row["kind"].lower() for row in EDGES if "adapter" in row["authority"]),
        "mixed_finite_spectral_shell_unfilled": any(row["authority"] == "open adapter" for row in EDGES),
        "comparison_graph_has_cycles": cycle_rank > 0,
        "proof_authority_typed": len(authorities) >= 6,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "a guarded 19-node ComparisonNerve joins the sourced Coleman/THH/prismatic face to four native finite higher cells without promoting shape adapters to equivalences",
        "nodes": tuple({"id": a, "name": b, "semantic_category": c, "provenance": d} for a,b,c,d in NODES),
        "edges": EDGES, "higher_cells": HIGHER,
        "graph_counts": {"nodes": len(NODES), "edges": len(EDGES), "components": components_count, "cycle_rank_before_fillers": cycle_rank},
        "edge_authorities": dict(authorities),
        "relative_rank_directions": ("tower", "operation", "filtration", "action", "homotopy", "coefficient", "proof"),
        "open_shells": ("finite stacky residual to MIw spectral realization", "finite trace packet to conditional F-gauge trace", "finite tau lift tree to completed Iwasawa effectivity"),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

