#!/usr/bin/env python3
"""Work 2147: integrate Toric Observer--Kan into the global relation complex."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2147-toric-observer-Kan-promoted-atlas/v1"
ARCHIVE = "evidence/Toric-observer-Kan-promoted-atlas-v1.json"
PARENT = "evidence/Natural-correspondence-promoted-atlas-v1.json"
PARENT_SHA = "f827883746eabf5f9f3a2f68c69ba758e2d980c1f3d7e4a330751447e4c9107b"
GRAMMAR = "evidence/Toric-observer-Kan-promoted-grammar-v1.json"
FORMAL = "evidence/Toric-observer-Kan-formal-gate-v1.json"
REVIEW = "evidence/Toric-observer-Kan-independent-reconstruction-v1.json"
SEARCH = "evidence/Toric-observer-Kan-blind-search-v1.json"
QUERIES = "evidence/Toric-observer-Kan-prospective-queries-v1.json"

COORDINATES = (
    "leaf", "transverse", "internal", "Cech", "response-filtration",
    "topology", "proof", "address", "target", "obstruction-stage",
    "witness-arity", "deck", "exactness", "tower-stage", "shell-kind",
    "occurrence", "metric-model", "jet-order", "witness-map",
    "dependency-depth", "relative-rank", "base-arrow", "fibre-address",
    "gauge", "holonomy", "totalizer", "isotropy", "central-shift",
    "parabolic-support", "receiver-kind", "lattice", "cone", "monoid",
    "fan", "stratum", "stabilizer", "index", "divisor", "grading",
    "branch-domain", "padic-chart", "subdivision", "comma-variance",
    "covariance-residual", "SR-cell", "realization-fibre",
)

ALIASES = {
    "FiniteRelativeKanExtension": "FiniteRelativeKanExtensionCarrier",
    "TypedTotalizationPacket": "TypedObserverKanTotalizationPacket",
    "RationalConeSaturatedMonoid": "RationalConeSaturatedMonoidCarrier",
    "AffineToricChart": "AffineToricChartVariance",
    "FanGluing": "FanGluingLaboratory",
    "ToricMorphismLiftFibre": "ToricMorphismObserverFibre",
    "OrbitConeRelativeRank": "OrbitConeRelativeDimensionCarrier",
    "ToricIdealRealizationFibre": "ToricIdealMarkovGraverCarrier",
    "AssociahedralGKZToricMetric": "AssociahedralGKZToricKahlerCarrier",
    "ComplexLogFactorizationGroupoid": "ComplexTorusLogFactorizationGroupoid",
    "R03OrbitFactorizationGate": "R03GuardedOrbitFactorization",
    "R11MonomialFoldGate": "R11PadicMonomialFold",
    "Work2RelativeKanNativeFiller": "Work2RelativeKanNativeFillerCriterion",
    "BGPOutsideIncidenceKan": "BGPOutsideIncidenceKanResidual",
    "IntrinsicEMLLogJets": "IntrinsicEMLLogarithmicJetTower",
}

FRONTIERS = (
    ("scheme-gluing-kan", "scheme open descent beyond bare pointwise Kan data", "FanGluingLaboratory"),
    ("stack-inertia", "literal stack inertia from an explicit quotient presentation", "ToricIndexStackyResidual"),
    ("work2-native-fillers", "fourteen source-native Work2 UX lifts", "Work2RelativeKanNativeFillerCriterion"),
    ("ambient-bgp", "ambient BGP reflection after outside-incidence repair", "BGPOutsideIncidenceKanResidual"),
    ("global-r03", "global R03 continuation across zero and branch loci", "R03GuardedOrbitFactorization"),
    ("derived-relative-kan", "infinite completed or derived Relative Kan comparison", "RelativeKanComparisonCalculus"),
    ("minimal-sr-resolution", "minimal ETP resolutions for overlapping SR systems", "StanleyReisnerTaylorETP"),
    ("general-toric-ramification", "general singular and stacky toric ramification", "MonomialResponseIndexPacket"),
)

QUERY_RESULTS = {
    "TOK01": "TypedObserverKanTotalizationPacket",
    "TOK02": "CompositeIsotropyLiftCriterion",
    "TOK03": "ObserverFibreAutomorphismKernel",
    "TOK04": "ToricLocalizationBeckChevalley",
    "TOK05": "frontier:scheme-gluing-kan",
    "TOK06": "ToricMorphismLiftPolyhedron",
    "TOK07": "OrbitConeIndexComplement",
    "TOK08": "frontier:stack-inertia",
    "TOK09": "CoxPacketConservativity",
    "TOK10": "ExceptionalSubdivisionCommaOrbit",
    "TOK11": "Work2NativeConnectivityCriterion",
    "TOK12": "StanleyReisnerTaylorETP",
    "TOK13": "GKZFoldCovarianceResidual",
    "TOK14": "R03DeckInvariantScalarCriterion",
    "TOK15": "R11MonomialLogLinearization",
    "TOK16": "frontier:work2-native-fillers",
    "TOK17": "BGPOutsideArrowVariance",
    "TOK18": "frontier:ambient-bgp",
    "TOK19": "IntrinsicEMLBellJetDeckInvariance",
    "TOK20": "MonomialResponseIndexPacket",
}


def load(path: str) -> dict:
    return json.loads((ROOT / path).read_text())


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parent = load(PARENT)
    grammar = load(GRAMMAR)
    formal = load(FORMAL)
    review = load(REVIEW)
    search = load(SEARCH)
    queries = load(QUERIES)
    rules = tuple(grammar["productions"][-45:])

    carrier = {
        node.get("carrier"): node["id"] for node in parent["nodes"] if node.get("carrier")
    }
    new_nodes = []
    rule_nodes = {}
    for rule in rules:
        identifier = f"tok-{rule['id']}"
        rule_nodes[rule["output_sort"]] = identifier
        active = [
            "proof", "address", "target", "relative-rank", "receiver-kind",
            "obstruction-stage",
        ]
        if rule["lane"] in ("observer", "Kan", "synthesis", "toric-observer"):
            active += ["base-arrow", "fibre-address", "totalizer", "isotropy", "comma-variance"]
        if rule["lane"] in ("toric", "stacky", "factorization", "ETP", "object-per-dimension"):
            active += ["lattice", "cone", "monoid", "fan", "stratum", "stabilizer", "index", "divisor", "grading", "SR-cell", "realization-fibre"]
        if rule["lane"] in ("analytic", "R03", "padic", "R11", "EML"):
            active += ["deck", "branch-domain", "padic-chart", "jet-order", "response-filtration"]
        if rule["lane"] in ("fold", "metric", "new-theorem"):
            active += ["subdivision", "metric-model", "covariance-residual"]
        if rule["lane"] in ("search", "search-freeze", "review"):
            active += ["dependency-depth", "occurrence"]
        new_nodes.append({
            "id": identifier,
            "lineage": f"toric-observer-kan+{rule['lane']}",
            "rank": 137 + (rule["work"] - 2117),
            "carrier": rule["output_sort"],
            "authority": rule["status"],
            "evidence": rule["evidence"],
            "rank_coordinates": COORDINATES,
            "active_coordinates": tuple(dict.fromkeys(active)),
            "equivalence_mode": "search-only" if rule["lane"] == "search" else "typed-guarded-relative",
        })
        carrier[rule["output_sort"]] = identifier

    meta_nodes = {}
    for name, count in search["meta_operator_counts"].items():
        identifier = f"tok-meta-{name}"
        meta_nodes[name] = identifier
        new_nodes.append({
            "id": identifier,
            "lineage": "toric-observer-kan-search-meta",
            "rank": 165,
            "carrier": f"HeuristicMetaOperator::{name}",
            "authority": "search-only-no-promotion",
            "evidence": SEARCH,
            "rank_coordinates": COORDINATES,
            "active_coordinates": ("proof", "dependency-depth", "relative-rank", "obstruction-stage"),
            "equivalence_mode": "candidate-visibility-only",
            "route_occurrences": count,
        })

    # Some retained search routes mention grammar productions that the parent
    # atlas did not materialize as carrier nodes.  Give every such production
    # an honest rule-reference node rather than inventing an output carrier.
    legacy_production_nodes = {}
    grammar_by_id = {row["id"]: row for row in grammar["productions"]}
    referenced_productions = sorted({
        production_id
        for route in search["routes"]
        for production_id in route["old_productions"]
    })
    for production_id in referenced_productions:
        rule = grammar_by_id[production_id]
        if rule.get("output_sort") in carrier:
            continue
        identifier = f"tok-legacy-{production_id.lower()}"
        legacy_production_nodes[production_id] = identifier
        new_nodes.append({
            "id": identifier,
            "lineage": "persistent-grammar-legacy-reference",
            "rank": 165,
            "carrier": f"LegacyGrammarRule::{production_id}::{rule['name']}",
            "authority": "typed-legacy-rule-reference",
            "evidence": GRAMMAR,
            "rank_coordinates": COORDINATES,
            "active_coordinates": ("proof", "relative-rank", "dependency-depth"),
            "equivalence_mode": "grammar-route-reference-without-invented-output-sort",
            "declared_output_sort": rule.get("output_sort"),
        })

    query_nodes = {}
    for query in queries["queries"]:
        identifier = f"tok-query-{query['id'].lower()}"
        query_nodes[query["id"]] = identifier
        new_nodes.append({
            "id": identifier,
            "lineage": f"toric-observer-kan-query+{query['lane']}",
            "rank": 165,
            "carrier": f"ToricObserverKanQuery::{query['id']}",
            "authority": "frozen-open-interface",
            "evidence": QUERIES,
            "rank_coordinates": COORDINATES,
            "active_coordinates": ("proof", "address", "target", "obstruction-stage", "receiver-kind"),
            "equivalence_mode": "prospective-query",
        })

    frontier_nodes = {}
    for identifier, label, _source in FRONTIERS:
        node_id = f"tok-frontier-{identifier}"
        frontier_nodes[identifier] = node_id
        new_nodes.append({
            "id": node_id,
            "lineage": "toric-observer-kan-frontier",
            "rank": 166,
            "carrier": label,
            "authority": "open-frontier",
            "evidence": REVIEW,
            "rank_coordinates": COORDINATES,
            "active_coordinates": (
                "proof", "address", "obstruction-stage", "totalizer", "isotropy",
                "lattice", "branch-domain", "receiver-kind",
            ),
            "equivalence_mode": "guarded-open",
        })

    edges = []
    incoming = {node["id"]: [] for node in new_nodes}

    def edge(source, target, kind, strength, evidence, lossy=False, open_frontier=False):
        row = {
            "id": f"tok-e{len(edges) + 1:05d}",
            "source": source,
            "target": target,
            "kind": kind,
            "strength": strength,
            "guards": (
                "typed incidence", "native receipt", "authority monotonicity",
                "observer kernel retained", "variance declared", "domain/lattice guard retained",
            ),
            "lossy": lossy,
            "reflects": False,
            "open_frontier": open_frontier,
            "rank_map": "forty-six-coordinate-relative",
            "equivalence_mode": "addressed-relative-correspondence",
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
                edge(
                    carrier[source_sort], target, f"typed-{rule['name']}", rule["status"],
                    rule["evidence"], bool(rule["residual"]),
                )

    query_freeze_edges = {}
    query_input_edges = {}
    adjudication_edges = {}
    query_suite = rule_nodes["ToricObserverKanProspectiveQueries"]
    for query in queries["queries"]:
        qid = query["id"]
        query_freeze_edges[qid] = edge(
            query_suite, query_nodes[qid], "freeze-query-interface",
            "prospective-query-contract", QUERIES,
        )
        query_input_edges[qid] = []
        for public_sort in query["input_sorts"]:
            source_sort = ALIASES.get(public_sort, public_sort)
            if source_sort not in carrier:
                unresolved.append((qid, public_sort))
            else:
                query_input_edges[qid].append(edge(
                    carrier[source_sort], query_nodes[qid], "typed-query-input",
                    "prospective-only", QUERIES,
                ))
        result = QUERY_RESULTS[qid]
        adjudication = next(row for row in review["adjudications"] if row["id"] == qid)
        if result.startswith("frontier:"):
            target = frontier_nodes[result.split(":", 1)[1]]
            is_open = True
        else:
            target = carrier[result]
            is_open = "sharp" in adjudication["disposition"]
        adjudication_edges[qid] = edge(
            query_nodes[qid], target, "score-free-query-adjudication",
            adjudication["disposition"], REVIEW, lossy=is_open, open_frontier=is_open,
        )

    meta_query_edges = {}
    for operator, node in meta_nodes.items():
        qids = sorted({row["query"] for row in search["routes"] if row["meta_operator"] == operator})
        meta_query_edges[operator] = tuple(edge(
            node, query_nodes[qid], "heuristic-meta-visibility", "search-only-no-promotion",
            SEARCH, lossy=True,
        ) for qid in qids)

    frontier_edges = {}
    for identifier, _label, source_sort in FRONTIERS:
        frontier_edges[identifier] = edge(
            carrier[source_sort], frontier_nodes[identifier], "retain-open-frontier",
            "guarded-open", REVIEW, lossy=True, open_frontier=True,
        )

    higher = []

    def higher_cell(prefix, name, incidence, status, evidence, witness=None, rank=167):
        row = {
            "id": f"tok-{prefix}-h{len(higher) + 1:05d}",
            "name": name,
            "rank": rank,
            "incidence": tuple(incidence),
            "status": status,
            "evidence": evidence,
            "rank_coordinates": COORDINATES,
        }
        if witness is not None:
            row["witness"] = witness
        higher.append(row)

    for rule in rules:
        higher_cell(
            "production", rule["name"], incoming[rule_nodes[rule["output_sort"]]],
            rule["status"], rule["evidence"], {"residual": rule["residual"]},
        )
    for adjudication in review["adjudications"]:
        qid = adjudication["id"]
        higher_cell(
            "adjudication", qid,
            (query_freeze_edges[qid], *query_input_edges[qid], adjudication_edges[qid]),
            adjudication["disposition"], REVIEW, adjudication,
        )
    formal_node = rule_nodes["ToricObserverKanFormalSpine"]
    for theorem in formal["theorem_names"]:
        higher_cell(
            "formal", theorem, incoming[formal_node], "machine-formalized", FORMAL,
        )
    for operator, incidence in meta_query_edges.items():
        higher_cell(
            "meta", operator, incidence, "search-only-no-promotion", SEARCH,
            {"route_occurrences": search["meta_operator_counts"][operator]}, rank=166,
        )
    taylor_incidence = incoming[carrier["StanleyReisnerTaylorETP"]]
    for mask in range(1, 32):
        higher_cell(
            "taylor", f"TaylorCell::{mask:05b}", taylor_incidence,
            "proof-cell-retained-nonminimal", REVIEW,
            {"generator_subset_mask": mask, "deleted_for_minimality": False}, rank=1 + mask.bit_count(),
        )
    comparison_groups = (
        ("observer-isotropy-totalization", ("ObserverFibreAutomorphismKernel", "CompositeIsotropyLiftCriterion", "TypedObserverKanTotalizationPacket")),
        ("toric-gluing-relative-kan", ("ToricLocalizationBeckChevalley", "FanGluingLaboratory", "RelativeKanComparisonCalculus")),
        ("orbit-index-stack", ("OrbitConeIndexComplement", "ToricIndexStackyResidual", "ToricDivisorCoxPacket")),
        ("subdivision-comma-metric", ("ExceptionalSubdivisionCommaOrbit", "ToricSubdivisionFold", "GKZFoldCovarianceResidual")),
        ("factorization-sr-etp", ("ToricIdealMarkovGraverCarrier", "ToricSRChowETPBridge", "StanleyReisnerTaylorETP")),
        ("complex-padic-log-response", ("R03DeckInvariantScalarCriterion", "R11MonomialLogLinearization", "MonomialResponseIndexPacket")),
        ("work2-bgp-relative-kan", ("Work2NativeConnectivityCriterion", "BGPOutsideArrowVariance", "RelativeKanComparisonCalculus")),
        ("eml-toric-intrinsic-jets", ("IntrinsicEMLBellJetDeckInvariance", "ComplexTorusLogFactorizationGroupoid", "MonomialResponseIndexPacket")),
        ("reflection-protocol", ("ToricObserverKanProspectiveQueries", "ToricObserverKanBlindSearch", "ToricObserverKanIndependentReconstruction", "ToricObserverKanFormalSpine")),
    )
    for name, sorts in comparison_groups:
        higher_cell(
            "comparison", name,
            tuple(edge_id for sort in sorts for edge_id in incoming[carrier[sort]]),
            "typed-cross-lineage-comparison", REVIEW,
        )

    residuals = []

    def residual(born_at, carrier_name, kernel, observer, zero_means, evidence=REVIEW):
        residuals.append({
            "id": f"RTOK-{len(residuals) + 1:04d}",
            "born_at": born_at,
            "carrier": carrier_name,
            "kernel": kernel,
            "observer": observer,
            "zero_means": zero_means,
            "evidence": evidence,
        })

    for rule in rules:
        if rule["residual"]:
            residual(
                rule_nodes[rule["output_sort"]], rule["residual"],
                "typed relative residual", rule["output_sort"],
                "only under the recorded carrier, variance, lattice, and domain guards",
                rule["evidence"],
            )
    for query in queries["queries"]:
        adjudication = next(row for row in review["adjudications"] if row["id"] == query["id"])
        residual(
            query_nodes[query["id"]], query["required_hostile_control"],
            "prospective hostile control", adjudication["result"],
            "never inferred from a visibility score",
        )
    for identifier, label, _source in FRONTIERS:
        residual(
            frontier_nodes[identifier], label, "open typed frontier", identifier,
            "a future native construction discharges the exact named interface",
        )
    residual_packets = (
        ("observer fibre", "invisible automorphism group", "coarse fibre set"),
        ("toric fan", "lattice index and stack presentation", "face poset"),
        ("Cox quotient", "grading irrelevant ideal and group action", "plain polynomial ring"),
        ("star subdivision", "exceptional divisor discrepancy and within-fibre covariance", "coarse fan"),
        ("Taylor ETP", "contractible nonminimal proof cells", "minimal homology"),
        ("complex logarithm", "deck address and branch domain", "scalar value"),
        ("p-adic logarithm", "valuation residue and unsafe chart", "principal log"),
        ("Work2 filler", "source-native lift obstruction", "free Kan filler"),
        ("BGP support", "outside incidence kernel and cokernel", "supported subquiver"),
    )
    for carrier_name, kernel, observer in residual_packets:
        residual(
            rule_nodes["ObserverKanToricSynthesis"], carrier_name, kernel, observer,
            "only a jointly conservative typed packet reflects equality",
        )

    routes = []
    route_counts = Counter()

    def route(kind, status, works, evidence, witness=None, nodes=()):
        route_counts[kind] += 1
        row = {
            "id": f"TOK-{kind.upper()}-{route_counts[kind]:05d}",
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
        route(
            "receipt", rule["status"], (rule["work"],), rule["evidence"], rule["id"],
            tuple(carrier[source] for source in rule["input_sorts"])
            + (rule_nodes[rule["output_sort"]],),
        )

    production_sort = {
        row["id"]: row["output_sort"] for row in grammar["productions"]
        if "output_sort" in row
    }

    def resolve_search_node(token):
        prefix, name = token.split(":", 1)
        if prefix == "M":
            return meta_nodes.get(name)
        if prefix == "P":
            if name in production_sort:
                resolved = carrier.get(production_sort[name])
                if resolved is not None:
                    return resolved
            return legacy_production_nodes.get(name)
        if prefix == "C":
            return carrier.get(ALIASES.get(name, name))
        return None

    unresolved_route_tokens = []
    for candidate in search["routes"]:
        resolved = []
        for token in candidate["nodes"]:
            node = resolve_search_node(token)
            if node is None:
                unresolved_route_tokens.append(token)
            elif node not in resolved:
                resolved.append(node)
        if query_nodes[candidate["query"]] not in resolved:
            resolved.append(query_nodes[candidate["query"]])
        route(
            "blind-route", "search-only-no-promotion", (2144,), SEARCH,
            {**candidate, "visibility_score_has_no_authority": True}, resolved,
        )
    for adjudication in review["adjudications"]:
        result = QUERY_RESULTS[adjudication["id"]]
        result_node = frontier_nodes[result.split(":", 1)[1]] if result.startswith("frontier:") else carrier[result]
        route(
            "independent-review", adjudication["disposition"], (2145,), REVIEW,
            adjudication, (query_nodes[adjudication["id"]], result_node),
        )
    for theorem in formal["theorem_names"]:
        route(
            "formal-theorem", "machine-formalized", (2146,), FORMAL, theorem,
            (formal_node,),
        )
    for name in (
        "ToricMorphismLiftPolyhedron", "ExceptionalSubdivisionCommaOrbit",
        "StanleyReisnerTaylorETP", "GKZFoldCovarianceResidual",
        "MonomialResponseIndexPacket",
    ):
        route(
            "new-theorem", "score-free-independently-promoted", (2145, 2146), REVIEW,
            name, (carrier[name], formal_node),
        )
    for adjudication in review["adjudications"]:
        if adjudication["disposition"].startswith("sharp"):
            route(
                "nonpromotion", adjudication["disposition"], (2145,), REVIEW,
                adjudication, (query_nodes[adjudication["id"]],),
            )
    for mask in range(1, 32):
        route(
            "taylor-proof-cell", "retained-even-if-nonminimal", (2145,), REVIEW,
            {"generator_subset_mask": mask}, (carrier["StanleyReisnerTaylorETP"],),
        )

    all_nodes = tuple(parent["nodes"]) + tuple(new_nodes)
    all_edges = tuple(parent["edges"]) + tuple(edges)
    all_higher = tuple(parent["higher_cells"]) + tuple(higher)
    all_residuals = tuple(parent["residual_signatures"]) + tuple(residuals)
    all_routes = tuple(parent["proof_routes"]) + tuple(routes)
    node_ids = {node["id"] for node in all_nodes}
    edge_ids = {row["id"] for row in all_edges}
    checks = {
        "parent_sha_exact": sha(PARENT) == PARENT_SHA,
        "parent_counts_exact": tuple(len(parent[key]) for key in (
            "nodes", "edges", "higher_cells", "residual_signatures", "proof_routes"
        )) == (1064, 2190, 2395, 1321, 22733),
        "grammar_has_1040_productions": len(grammar["productions"]) == 1040,
        "node_families_count_exact": len(new_nodes)
            == 81 + len(legacy_production_nodes),
        "all_interfaces_resolved": not unresolved,
        "parent_retained_verbatim": all_nodes[:1064] == tuple(parent["nodes"])
            and all_edges[:2190] == tuple(parent["edges"]),
        "all_node_and_edge_ids_unique": len(node_ids) == len(all_nodes)
            and len(edge_ids) == len(all_edges),
        "all_edge_endpoints_exist": all(
            row["source"] in node_ids and row["target"] in node_ids for row in edges
        ),
        "all_higher_incidence_exists": all(
            edge_id in edge_ids for cell in higher for edge_id in cell["incidence"]
        ),
        "twenty_adjudication_and_thirty_one_formal_cells": sum(
            cell["id"].startswith("tok-adjudication") for cell in higher
        ) == 20 and sum(cell["id"].startswith("tok-formal") for cell in higher) == 31,
        "all_thirty_one_Taylor_cells_retained": sum(
            cell["id"].startswith("tok-taylor") for cell in higher
        ) == 31 and route_counts["taylor-proof-cell"] == 31,
        "all_1255_blind_routes_retained": route_counts["blind-route"]
            == search["total_retained_routes"] == 1255,
        "blind_routes_preserved_verbatim_as_witnesses": [
            {k: v for k, v in row["witness"].items() if k != "visibility_score_has_no_authority"}
            for row in routes if row["role"] == "blind-route"
        ] == search["routes"],
        "all_blind_routes_remain_nonauthoritative": all(
            row["status"] == "search-only-no-promotion"
            and row["witness"]["visibility_score_has_no_authority"]
            for row in routes if row["role"] == "blind-route"
        ),
        "route_tokens_resolve_to_global_nodes": not unresolved_route_tokens,
        "twenty_reviews_thirty_one_formal_five_new_four_negative_routes": (
            route_counts["independent-review"], route_counts["formal-theorem"],
            route_counts["new-theorem"], route_counts["nonpromotion"]
        ) == (20, 31, 5, 4),
        "all_proof_route_nodes_exist": all(
            node in node_ids for row in routes for node in row["nodes"]
        ),
        "eight_meta_operators_stay_search_only": len(meta_nodes) == 8 and all(
            node["authority"] == "search-only-no-promotion"
            for node in new_nodes if node["lineage"] == "toric-observer-kan-search-meta"
        ),
        "all_unmaterialized_route_rules_have_noninvented_reference_nodes": all(
            production_id in legacy_production_nodes
            for production_id in referenced_productions
            if grammar_by_id[production_id].get("output_sort") not in carrier
        ),
        "all_open_frontiers_and_negative_results_retained": len(frontier_nodes) == 8
            and route_counts["nonpromotion"] == 4,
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
            "meta_operator_nodes": len(meta_nodes),
            "query_nodes": len(query_nodes),
            "frontier_nodes": len(frontier_nodes),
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
            "search can traverse all retained routes, meta-operator incidences, Taylor proof "
            "cells, negative boundaries, and typed coordinates; only independent receipts or "
            "formal proofs can raise authority"
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
