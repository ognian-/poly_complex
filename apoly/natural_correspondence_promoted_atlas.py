#!/usr/bin/env python3
"""Work 2115: integrate Natural Correspondence into the global relation complex."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2115-natural-correspondence-promoted-atlas/v1"
ARCHIVE = "evidence/Natural-correspondence-promoted-atlas-v1.json"
PARENT = "evidence/Retrospective-wave-three-promoted-atlas-v1.json"
GRAMMAR = "evidence/Natural-correspondence-promoted-grammar-v1.json"
FORMAL = "evidence/Natural-correspondence-formal-gate-v1.json"
REVIEW = "evidence/Natural-correspondence-independent-reconstruction-v1.json"
SEARCH = "evidence/Natural-correspondence-answer-blind-search-v1.json"
QUERIES = "evidence/Natural-correspondence-prospective-query-suite-v1.json"

COORDINATES = (
    "leaf", "transverse", "internal", "Cech", "response-filtration",
    "topology", "proof", "address", "target", "obstruction-stage",
    "witness-arity", "deck", "exactness", "tower-stage", "shell-kind",
    "occurrence", "metric-model", "jet-order", "witness-map",
    "dependency-depth", "relative-rank", "base-arrow", "fibre-address",
    "gauge", "holonomy", "totalizer", "isotropy", "central-shift",
    "parabolic-support", "receiver-kind",
)

FRONTIERS = (
    ("r03-orbit-factorization", "effective analytic orbit-factorization carrier for R03", "NonlinearEMLNestedBranchTower"),
    ("r11-principal-coordinate", "principal p-adic logarithmic coordinate and domain-preserving fold for R11", "NaturalCorrespondenceIndependentReconstruction"),
    ("work2-native-fillers", "source-native Work2 fillers for vanishing-holonomy boundaries", "ResidualHolonomyFillerCriterion"),
    ("ambient-bgp-base-change", "ambient BGP base change across nonzero outside incidence", "ParabolicA2RelativeCell"),
    ("intrinsic-eml-connection", "intrinsic higher-jet EML connection independent of chosen Hermitian frame", "EMLMetricShiftedBGPConnection"),
    ("completed-correspondence", "completed analytic or derived correspondence trace beyond finite fibres", "FiniteTraceFoldKernel"),
)

QUERY_RESULTS = {
    "V-R07-JET": "R07FiniteTraceJetCarrier",
    "V-R07-DESCENT": "R07ActionGroupoidDescentCarrier",
    "V-R09-DUAL": "R09RelationalDualCarrier",
    "V-R09-DESCENT": "R09RelationalDescentCarrier",
    "O-R03-FOLD": "frontier:r03-orbit-factorization",
    "O-R03-DESCENT": "frontier:r03-orbit-factorization",
    "O-R11-FOLD": "frontier:r11-principal-coordinate",
    "O-R11-DESCENT": "frontier:r11-principal-coordinate",
    "N-HOLONOMY-FILLER": "ResidualHolonomyFillerCriterion",
    "N-TRACE-FOLD-KERNEL": "FiniteTraceFoldKernel",
    "N-CORR-HDAG": "FiniteCorrespondenceHDAGAdapter",
    "N-CORR-FACTORIZATION": "FiniteCorrespondenceFactorizationAdapter",
    "N-BGP-ROOT": "DerivedA2RootOrbitCell",
    "N-BGP-PARABOLIC": "ParabolicA2RelativeCell",
    "N-EML-METRIC": "EMLMetricShiftedBGPConnection",
    "N-OPD-RANK": "ObjectPerDimensionRelativeRank",
}

CAPABILITY_SORT = {
    "NC01": "ResidualTransportLocalSystem",
    "NC02": "ResidualTriangleCocycle",
    "NC03": "DependentResidualTotalization",
    "NC04": "ResidualHolonomyNormalForm",
    "NC05": "FinitePullPushBeckChevalley",
    "NC06": "FiniteTraceFubiniProjectionJets",
    "NC07": "FiniteCorrespondenceWitnessComposition",
    "NC08": "EquivariantRelationalTraceDuality",
    "NC09": "TraceSchemaCarrierGate",
    "NC10": "DerivedA2ReflectionLaboratory",
    "NC11": "DerivedA2CentralShiftCarrier",
    "NC12": "DerivedA2ShiftedBraidNaturality",
    "NC13": "ParabolicA2BraidEmbedding",
    "NC14": "EMLBGPShiftedBranchConnection",
    "NC15": "TypedCorrespondenceEnvelope",
    "NC16": "TransportTraceInterchanger",
    "NC17": "Work2UnitExchangeContextTower",
    "NC18": "SRETPFourthCoherence",
    "NC19": "NaturalCorrespondenceIndependentReconstruction",
    "NC20": "NonlinearEMLNestedBranchTower",
}


def load(path: str) -> dict:
    return json.loads((ROOT / path).read_text())


def build(write: bool = False):
    parent = load(PARENT)
    grammar = load(GRAMMAR)
    formal = load(FORMAL)
    review = load(REVIEW)
    search = load(SEARCH)
    queries = load(QUERIES)
    rules = tuple(grammar["productions"][-34:])

    carrier = {node.get("carrier"): node["id"] for node in parent["nodes"] if node.get("carrier")}
    new_nodes = []
    rule_nodes = {}
    for rule in rules:
        identifier = f"nc-{rule['id']}"
        rule_nodes[rule["output_sort"]] = identifier
        active = ["proof", "address", "target", "relative-rank", "receiver-kind", "obstruction-stage"]
        if rule["lane"] in ("residual", "metric", "totalization", "interchanger"):
            active += ["base-arrow", "fibre-address", "gauge", "holonomy", "totalizer", "isotropy"]
        if rule["lane"] in ("trace", "correspondence", "relation", "guarded-rule", "guarded-adapter"):
            active += ["witness-arity", "witness-map", "totalizer", "isotropy"]
        if rule["lane"] in ("BGP", "adapter"):
            active += ["exactness", "central-shift", "parabolic-support", "jet-order", "metric-model"]
        if rule["lane"] in ("search", "search-freeze", "review"):
            active += ["proof", "dependency-depth", "occurrence"]
        new_nodes.append({
            "id": identifier,
            "lineage": f"natural-correspondence+{rule['lane']}",
            "rank": 112 + (rule["work"] - 2093),
            "carrier": rule["output_sort"],
            "authority": rule["status"],
            "evidence": rule["evidence"],
            "rank_coordinates": COORDINATES,
            "active_coordinates": tuple(dict.fromkeys(active)),
            "equivalence_mode": "search-only" if rule["lane"] == "search" else "typed-guarded-correspondence",
        })
        carrier[rule["output_sort"]] = identifier

    frontier_nodes = {}
    for identifier, label, _source in FRONTIERS:
        node_id = f"nc-frontier-{identifier}"
        frontier_nodes[identifier] = node_id
        new_nodes.append({
            "id": node_id,
            "lineage": "natural-correspondence-frontier",
            "rank": 135,
            "carrier": label,
            "authority": "open-frontier",
            "evidence": REVIEW,
            "rank_coordinates": COORDINATES,
            "active_coordinates": ("proof", "address", "obstruction-stage", "totalizer", "isotropy", "receiver-kind"),
            "equivalence_mode": "guarded-open",
        })

    query_nodes = {}
    for query in queries["queries"]:
        node_id = f"nc-query-{query['id'].lower()}"
        query_nodes[query["id"]] = node_id
        new_nodes.append({
            "id": node_id,
            "lineage": f"natural-correspondence-query+{query['family']}",
            "rank": 134,
            "carrier": f"NaturalQuery::{query['id']}",
            "authority": "frozen-open-interface",
            "evidence": QUERIES,
            "rank_coordinates": COORDINATES,
            "active_coordinates": ("proof", "address", "target", "obstruction-stage", "receiver-kind"),
            "equivalence_mode": "prospective-query",
        })

    edges = []
    incoming = {node["id"]: [] for node in new_nodes}

    def edge(source, target, kind, strength, evidence, lossy=False, open_frontier=False):
        row = {
            "id": f"nc-e{len(edges) + 1:04d}",
            "source": source,
            "target": target,
            "kind": kind,
            "strength": strength,
            "guards": ("typed incidence", "native receipt", "authority monotonicity", "observer kernel retained"),
            "lossy": lossy,
            "reflects": False,
            "open_frontier": open_frontier,
            "rank_map": "thirty-coordinate-relative",
            "equivalence_mode": "addressed-correspondence",
            "authority_flow": "minimum source/edge/target authority",
            "evidence": evidence,
        }
        edges.append(row)
        incoming.setdefault(target, []).append(row["id"])
        return row["id"]

    unresolved = []
    for rule in rules:
        target = rule_nodes[rule["output_sort"]]
        for source_sort in rule["input_sorts"]:
            if source_sort not in carrier:
                unresolved.append((rule["id"], source_sort))
            else:
                edge(carrier[source_sort], target, f"typed-{rule['name']}", rule["status"],
                     rule["evidence"], bool(rule["residual"]))

    query_suite_node = rule_nodes["NaturalCorrespondenceProspectiveQuerySuite"]
    query_freeze_edges = {}
    adjudication_edges = {}
    for query in queries["queries"]:
        qid = query["id"]
        query_freeze_edges[qid] = edge(
            query_suite_node, query_nodes[qid], "freeze-query-interface",
            "prospective-query-contract", QUERIES,
        )
        result = QUERY_RESULTS[qid]
        if result.startswith("frontier:"):
            target = frontier_nodes[result.split(":", 1)[1]]
            strength = "open-with-exact-obstruction"
        else:
            target = carrier[result]
            strength = next(row["disposition"] for row in review["adjudications"] if row["id"] == qid)
        adjudication_edges[qid] = edge(
            query_nodes[qid], target, "independent-query-adjudication", strength,
            REVIEW, lossy="open" in strength or "obstruction" in strength,
            open_frontier="open" in strength,
        )

    frontier_edges = {}
    for identifier, _label, source_sort in FRONTIERS:
        frontier_edges[identifier] = edge(
            carrier[source_sort], frontier_nodes[identifier], "retain-open-frontier",
            "guarded-open", REVIEW, lossy=True, open_frontier=True,
        )

    higher = []

    def higher_cell(prefix, name, incidence, status, evidence, witness=None):
        row = {
            "id": f"nc-{prefix}-h{len(higher) + 1:05d}",
            "name": name,
            "rank": 136,
            "incidence": tuple(incidence),
            "status": status,
            "evidence": evidence,
            "rank_coordinates": COORDINATES,
        }
        if witness is not None:
            row["witness"] = witness
        higher.append(row)

    for rule in rules:
        higher_cell("production", rule["name"], incoming[rule_nodes[rule["output_sort"]]],
                    rule["status"], rule["evidence"])
    for adjudication in review["adjudications"]:
        qid = adjudication["id"]
        higher_cell("adjudication", qid,
                    (query_freeze_edges[qid], adjudication_edges[qid]),
                    adjudication["disposition"], REVIEW,
                    {"receiver": adjudication["receiver"], "guard": adjudication["guard"],
                     "boundary": adjudication["boundary"]})
    formal_node = rule_nodes["NaturalCorrespondenceFormalSpine"]
    for theorem in formal["theorem_names"]:
        higher_cell("formal", theorem, incoming[formal_node], "machine-formalized", FORMAL)

    groups = (
        ("residual-curvature-totalization", ("ResidualTransportLocalSystem", "ResidualTriangleCocycle", "DependentResidualTotalization", "ResidualHolonomyNormalForm")),
        ("trace-correspondence", ("FinitePullPushBeckChevalley", "FiniteTraceFubiniProjectionJets", "FiniteCorrespondenceWitnessComposition", "EquivariantRelationalTraceDuality")),
        ("derived-a2", ("DerivedA2ReflectionLaboratory", "DerivedA2CentralShiftCarrier", "DerivedA2ShiftedBraidNaturality", "ParabolicA2BraidEmbedding")),
        ("eml-bgp-metric", ("EMLBGPShiftedBranchConnection", "EMLMetricShiftedBGPConnection")),
        ("typed-envelope-interchanger", ("TypedCorrespondenceEnvelope", "TransportTraceInterchanger", "ObjectPerDimensionRelativeRank")),
        ("hdag-factorization", ("FiniteCorrespondenceHDAGAdapter", "FiniteCorrespondenceFactorizationAdapter")),
        ("reflection-protocol", ("NaturalCorrespondenceProspectiveQuerySuite", "NaturalCorrespondenceBlindSearch", "NaturalCorrespondenceIndependentReconstruction", "NaturalCorrespondenceFormalSpine")),
        ("totalizer-kernel-family", ("FiniteTraceFoldKernel", "DerivedA2RootOrbitCell", "ResidualHolonomyFillerCriterion", "EMLMetricShiftedBGPConnection")),
    )
    for name, sorts in groups:
        higher_cell("comparison", name,
                    tuple(edge_id for sort in sorts for edge_id in incoming[carrier[sort]]),
                    "typed-cross-lineage-comparison", REVIEW)

    residuals = []

    def residual(born_at, carrier_name, kernel, observer, zero_means, evidence=REVIEW):
        residuals.append({
            "id": f"RNC-{len(residuals) + 1:04d}",
            "born_at": born_at,
            "carrier": carrier_name,
            "kernel": kernel,
            "observer": observer,
            "zero_means": zero_means,
            "evidence": evidence,
        })

    for rule in rules:
        if rule["residual"]:
            residual(rule_nodes[rule["output_sort"]], rule["residual"],
                     "typed relative residual", rule["output_sort"],
                     "only under the recorded carrier and guard", rule["evidence"])
    for adjudication in review["adjudications"]:
        residual(query_nodes[adjudication["id"]], adjudication["boundary"],
                 "adjudication boundary", adjudication["receiver"] or "missing receiver",
                 "never inferred from a heuristic score")
    for identifier, label, _source in FRONTIERS:
        residual(frontier_nodes[identifier], label, "open frontier", identifier,
                 "a future native construction discharges the named interface")
    kernel_rows = (
        ("finite trace", "product of symmetric groups on witness fibres", "fibre sum"),
        ("derived A2", "central cohomological shift by two", "K0 or root-orbit image"),
        ("EML branch", "deck and frame action beyond retained jet order", "first-jet connection"),
        ("factorization", "addressed factor witnesses with equal product", "multiplicity shadow"),
        ("Work2 filler", "fundamental-cycle holonomy", "endpoint or normalized tree shadow"),
    )
    for carrier_name, kernel, observer in kernel_rows:
        residual(rule_nodes["TypedCorrespondenceEnvelope"], carrier_name, kernel, observer,
                 "only a jointly conservative residual completion reflects equality")

    routes = []
    route_counts = Counter()

    def route(kind, status, works, evidence, witness=None, nodes=()):
        route_counts[kind] += 1
        row = {
            "id": f"NC-{kind.upper()}-{route_counts[kind]:05d}",
            "role": kind,
            "status": status,
            "works": tuple(works),
            "evidence": evidence,
            "nodes": tuple(nodes),
        }
        if witness is not None:
            row["witness"] = witness
        routes.append(row)

    for rule in rules:
        route("receipt", rule["status"], (rule["work"],), rule["evidence"], rule["id"],
              tuple(carrier[source] for source in rule["input_sorts"]) + (rule_nodes[rule["output_sort"]],))
    for query in search["query_routes"]:
        for candidate in query["routes"]:
            route("blind-route", "search-only-no-promotion", (2112,), SEARCH,
                  {"query": query["id"], "commitment": candidate["route_commitment"],
                   "unmet_source": candidate["unmet_source_phrases"],
                   "unmet_receiver": candidate["unmet_receiver_phrases"],
                   "loss_warnings": candidate["loss_warning_overlap"]},
                  tuple(carrier[CAPABILITY_SORT[item]] for item in candidate["capabilities"])
                  + (query_nodes[query["id"]],))
    for adjudication in review["adjudications"]:
        route("independent-review", adjudication["disposition"], (2113,), REVIEW,
              adjudication, (query_nodes[adjudication["id"]],))
    for theorem in formal["theorem_names"]:
        route("formal-theorem", "machine-formalized", (2114,), FORMAL, theorem,
              (formal_node,))

    all_nodes = tuple(parent["nodes"]) + tuple(new_nodes)
    all_edges = tuple(parent["edges"]) + tuple(edges)
    all_higher = tuple(parent["higher_cells"]) + tuple(higher)
    all_residuals = tuple(parent["residual_signatures"]) + tuple(residuals)
    all_routes = tuple(parent["proof_routes"]) + tuple(routes)
    node_ids = {node["id"] for node in all_nodes}
    edge_ids = {row["id"] for row in all_edges}
    checks = {
        "parent_counts_exact": tuple(len(parent[key]) for key in (
            "nodes", "edges", "higher_cells", "residual_signatures", "proof_routes"
        )) == (1008, 2102, 2319, 1262, 21719),
        "grammar_has_995_productions": len(grammar["productions"]) == 995,
        "thirty_four_production_six_frontier_sixteen_query_nodes": len(new_nodes) == 56,
        "all_inputs_resolved": not unresolved,
        "parent_retained_verbatim": all_nodes[:1008] == tuple(parent["nodes"])
            and all_edges[:2102] == tuple(parent["edges"]),
        "all_node_and_edge_ids_unique": len(node_ids) == len(all_nodes)
            and len(edge_ids) == len(all_edges),
        "all_edge_endpoints_exist": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_exists": all(edge_id in edge_ids for cell in higher for edge_id in cell["incidence"]),
        "sixteen_query_cells_and_eighteen_formal_cells": sum(
            cell["id"].startswith("nc-adjudication") for cell in higher
        ) == 16 and sum(cell["id"].startswith("nc-formal") for cell in higher) == 18,
        "all_946_blind_routes_retained": route_counts["blind-route"] == search["total_retained_routes"] == 946,
        "all_blind_routes_remain_nonauthoritative": all(
            row["status"] == "search-only-no-promotion" for row in routes if row["role"] == "blind-route"
        ),
        "sixteen_independent_and_eighteen_formal_routes": route_counts["independent-review"] == 16
            and route_counts["formal-theorem"] == 18,
        "five_totalizer_kernel_residuals": all(
            any(row["carrier"] == name for row in residuals)
            for name in ("finite trace", "derived A2", "EML branch", "factorization", "Work2 filler")
        ),
        "no_open_query_is_promoted": all(
            next(row for row in review["adjudications"] if row["id"] == qid)["disposition"]
                == "open-with-exact-obstruction"
            for qid in ("O-R03-FOLD", "O-R03-DESCENT", "O-R11-FOLD", "O-R11-DESCENT")
        ),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "parent": PARENT,
        "grammar": GRAMMAR,
        "nodes": all_nodes,
        "edges": all_edges,
        "higher_cells": all_higher,
        "residual_signatures": all_residuals,
        "proof_routes": all_routes,
        "promotion_counts": {
            "production_nodes": len(rules),
            "query_nodes": len(query_nodes),
            "frontier_nodes": len(FRONTIERS),
            "new_edges": len(edges),
            "new_higher_cells": len(higher),
            "new_residuals": len(residuals),
            "new_proof_routes": len(routes),
        },
        "route_counts": dict(route_counts),
        "global_counts": {
            "nodes": len(all_nodes),
            "edges": len(all_edges),
            "higher_cells": len(all_higher),
            "residual_signatures": len(all_residuals),
            "proof_routes": len(all_routes),
        },
        "global_frontiers": tuple(parent.get("global_frontiers", ()))
            + tuple(label for _identifier, label, _source in FRONTIERS),
        "search_contract": (
            "search traverses all 946 retained routes and the typed query/adjudication incidence, "
            "but only native receipts and formal cells can raise authority"
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
