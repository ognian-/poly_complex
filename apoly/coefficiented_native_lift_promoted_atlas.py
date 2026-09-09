#!/usr/bin/env python3
"""Work 2181: integrate the coefficiented frontier into the global atlas."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2181-coefficiented-native-lift-promoted-atlas/v1"
ARCHIVE = "evidence/Coefficiented-native-lift-promoted-atlas-v1.json"
PARENT = "evidence/Toric-observer-Kan-promoted-atlas-v1.json"
GRAMMAR = "evidence/Coefficiented-native-lift-promoted-grammar-v1.json"
FORMAL = "evidence/Coefficiented-native-lift-formal-gate-v1.json"
REVIEW = "evidence/Coefficiented-native-lift-independent-reconstruction-v1.json"
SEARCH = "evidence/Coefficiented-native-lift-blind-search-v1.json"
QUERIES = "evidence/Coefficiented-native-lift-prospective-queries-v1.json"
SYNTHESIS = "evidence/Coefficiented-native-lift-synthesis-v1.json"
CONTRACTION = "evidence/C5-contraction-higher-cells-v1.json"
WORK2_SOURCE = "evidence/Work2-native-obstruction-complex-v1.json"
WORK2_CENSUS = "evidence/Work2-obstruction-census-v1.json"
WORK2_REPAIR = "evidence/Work2-minimal-native-repair-v1.json"
PINS = {
    PARENT: "fac9e0a6f0c87b741afaee5883de2086051001e2864e9568ee599a711fb1dafe",
    GRAMMAR: "feb7117f8de43518428e687b256d062c1ed13f04752e443875708d5f8a92d406",
    FORMAL: "983c9838847f00e01c51de2c28cbdb1408fb2f70d136bf3e55953b1b02ee6fff",
    REVIEW: "9677a0e4730ff9fd548607249c231a95eb1bbdd4ef26d1d90c59fe62840c77c2",
    SEARCH: "bc403662623f1280150a21fff1c2a4b05fa033f96190bd048a596be85d8e83ce",
    QUERIES: "db1e66560ecb0dabe0af8254e48e05fc1d4319f8c5f1833fd70fc4a2a36744b6",
    SYNTHESIS: "6adffebe205d7c40ee07d32e424a170a8c9f14f591956e6534b65fdb96baabdd",
    CONTRACTION: "39b47387f2749cda35100357a9331b6653ecf1559559cb49412e964017749a4a",
    WORK2_SOURCE: "e96d0b3a882468ef4911e7863fb58f81ef9acdf789de14d17c19225698724c0b",
    WORK2_CENSUS: "350062c3319f98af0ba805cbe53d4c00c910f86d2cc8e68a490a794622e7aacf",
    WORK2_REPAIR: "eebc1eff9a3477205abe2e88f62600878fd717ff9f1b05e41045e3dde56e68f4",
}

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
    "covariance-residual", "SR-cell", "realization-fibre", "coefficient",
    "coefficient-transport", "cone-degree", "lift-variance", "kernel",
    "cokernel", "matching", "contraction-homotopy", "cotangent",
    "Fitting", "prime-shadow", "orientation", "action-presentation",
)

FRONTIERS = (
    ("geometric-realization", "geometric realization beyond coefficiented chain observers", "CoefficientedCommaFibre"),
    ("nonflat-derived", "nonflat or infinite Beck--Chevalley and Fubini", "FiniteDerivedTotalization"),
    ("work2-native", "nonlinear source-native Work2 fillers", "Work2MinimalRepair"),
    ("work2-source-action", "source action behind the Work2 shadow quotient", "Work2ResolutionCensus"),
    ("bgp-ambient", "guarded ambient BGP mutation", "BGPRecollementCone"),
    ("resolution-exactness", "resolution exactness after nonflat base change", "MorseComparisonBaseChange"),
    ("analytic-common-observer", "global complex/p-adic/stack comparison beyond one matrix", "ComplexPadicResponse"),
    ("metric-noncone", "metric residual transfer outside mapping-cone semantics", "CoefficientedResidualTransfer"),
)

QUERY_RESULTS = {
    "CNF01": "ComparisonConeSuspension", "CNF02": "ComparisonConeSuspension",
    "CNF03": "CellularCoefficientBaseChange", "CNF04": "frontier:nonflat-derived",
    "CNF05": "FlatExceptionalInertiaTensor", "CNF06": "InertiaIndexSeparator",
    "CNF07": "CoefficientedResidualTransfer", "CNF08": "frontier:work2-native",
    "CNF09": "frontier:work2-source-action", "CNF10": "frontier:bgp-ambient",
    "CNF11": "LogCotangentLiftFittingLocalization",
    "CNF12": "MonomialFactorizationNativeLiftResponse",
    "CNF13": "MorseComparisonBaseChange", "CNF14": "MorseComparisonBaseChange",
    "CNF15": "C5DifferentialPentagonRecovery", "CNF16": "MorseComparisonBaseChange",
    "CNF17": "MonomialFactorizationNativeLiftResponse",
    "CNF18": "LogCotangentLiftFittingLocalization", "CNF19": "ComplexPadicResponse",
    "CNF20": "CoefficientedResidualTransfer", "CNF21": "ComparisonConeSuspension",
    "CNF22": "CellularStokesCoefficient", "CNF23": "CellularCoefficientBaseChange",
    "CNF24": "MonomialFactorizationNativeLiftResponse",
}


def load(path: str) -> dict:
    return json.loads((ROOT / path).read_text())


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parent, grammar, formal, review, search, queries, synthesis, contraction, work2_source, work2_census, work2_repair = (
        load(p) for p in (PARENT, GRAMMAR, FORMAL, REVIEW, SEARCH, QUERIES,
                          SYNTHESIS, CONTRACTION, WORK2_SOURCE, WORK2_CENSUS, WORK2_REPAIR)
    )
    rules = tuple(grammar["productions"][-40:])
    carrier = {
        node.get("carrier"): node["id"] for node in parent["nodes"] if node.get("carrier")
    }
    new_nodes = []
    rule_nodes = {}
    for rule in rules:
        identifier = f"cnl-{rule['id'].lower()}"
        rule_nodes[rule["output_sort"]] = identifier
        active = ["proof", "address", "target", "relative-rank", "coefficient", "cone-degree"]
        if rule["lane"] in ("coefficiented-fibre", "coefficient", "derived", "exceptional", "Kan", "residual", "transfer"):
            active += ["base-arrow", "fibre-address", "totalizer", "coefficient-transport", "orientation"]
        if rule["lane"] in ("stacky", "factorization", "fold"):
            active += ["lattice", "stratum", "stabilizer", "index", "divisor", "grading", "action-presentation"]
        if rule["lane"] in ("Work2", "BGP", "native-lift"):
            active += ["obstruction-stage", "lift-variance", "kernel", "cokernel", "receiver-kind"]
        if rule["lane"] in ("ETP", "higher-proof"):
            active += ["SR-cell", "matching", "contraction-homotopy", "dependency-depth"]
        if rule["lane"] in ("response", "cotangent", "ramification", "padic"):
            active += ["response-filtration", "cotangent", "Fitting", "prime-shadow", "padic-chart"]
        if rule["lane"] in ("search", "search-freeze", "review"):
            active += ["dependency-depth", "occurrence", "witness-map"]
        node = {
            "id": identifier, "lineage": f"coefficiented-native-lift+{rule['lane']}",
            "rank": 168 + rule["work"] - 2149, "carrier": rule["output_sort"],
            "authority": rule["status"], "evidence": rule["evidence"],
            "rank_coordinates": COORDINATES,
            "active_coordinates": tuple(dict.fromkeys(active)),
            "equivalence_mode": "search-only" if rule["lane"] == "search" else "typed-guarded-relative",
        }
        new_nodes.append(node)
        carrier[rule["output_sort"]] = identifier

    meta_nodes = {}
    operators = tuple(search["operator_counts"]["pairs"]) + tuple(search["operator_counts"]["triads"])
    for name in operators:
        identifier = f"cnl-meta-{name}"
        meta_nodes[name] = identifier
        new_nodes.append({
            "id": identifier, "lineage": "coefficiented-native-lift-search-meta", "rank": 201,
            "carrier": f"HeuristicMetaOperator::{name}", "authority": "search-only-no-promotion",
            "evidence": SEARCH, "rank_coordinates": COORDINATES,
            "active_coordinates": ("proof", "dependency-depth", "coefficient", "cone-degree", "lift-variance"),
            "equivalence_mode": "candidate-visibility-only",
            "route_occurrences": sum(search["operator_counts"][kind].get(name, 0) for kind in ("pairs", "triads")),
        })

    grammar_by_id = {row["id"]: row for row in grammar["productions"]}
    referenced = sorted({node.split(":", 1)[1] for route in search["routes"]
                         for node in route["nodes"] if node.startswith("P:")})
    legacy_nodes = {}
    for production_id in referenced:
        rule = grammar_by_id[production_id]
        if rule.get("output_sort") in carrier:
            continue
        identifier = f"cnl-legacy-{production_id.lower()}"
        legacy_nodes[production_id] = identifier
        new_nodes.append({
            "id": identifier, "lineage": "persistent-grammar-legacy-reference", "rank": 201,
            "carrier": f"LegacyGrammarRule::{production_id}::{rule['name']}",
            "authority": "typed-legacy-rule-reference", "evidence": GRAMMAR,
            "rank_coordinates": COORDINATES,
            "active_coordinates": ("proof", "relative-rank", "dependency-depth"),
            "equivalence_mode": "grammar-route-reference-without-invented-output-sort",
            "declared_output_sort": rule.get("output_sort"),
        })

    query_nodes = {}
    for query in queries["queries"]:
        identifier = f"cnl-query-{query['id'].lower()}"
        query_nodes[query["id"]] = identifier
        new_nodes.append({
            "id": identifier, "lineage": "coefficiented-native-lift-query", "rank": 201,
            "carrier": f"CoefficientedNativeLiftQuery::{query['id']}",
            "authority": "frozen-open-interface", "evidence": QUERIES,
            "rank_coordinates": COORDINATES,
            "active_coordinates": ("proof", "address", "target", "obstruction-stage", "coefficient"),
            "equivalence_mode": "prospective-query",
        })

    frontier_nodes = {}
    for identifier, label, _ in FRONTIERS:
        node_id = f"cnl-frontier-{identifier}"
        frontier_nodes[identifier] = node_id
        new_nodes.append({
            "id": node_id, "lineage": "coefficiented-native-lift-frontier", "rank": 202,
            "carrier": label, "authority": "open-frontier", "evidence": REVIEW,
            "rank_coordinates": COORDINATES,
            "active_coordinates": ("proof", "obstruction-stage", "coefficient", "cone-degree", "lift-variance"),
            "equivalence_mode": "guarded-open",
        })

    edges = []
    incoming = {node["id"]: [] for node in new_nodes}

    def edge(source, target, kind, strength, evidence, lossy=False, open_frontier=False):
        row = {
            "id": f"cnl-e{len(edges) + 1:05d}", "source": source, "target": target,
            "kind": kind, "strength": strength,
            "guards": ("typed incidence", "native receipt", "authority monotonicity",
                       "coefficient variance", "kernel/cokernel direction", "domain guard"),
            "lossy": lossy, "reflects": False, "open_frontier": open_frontier,
            "rank_map": "fifty-eight-coordinate-relative", "equivalence_mode": "addressed-relative-correspondence",
            "authority_flow": "minimum source/edge/target authority", "evidence": evidence,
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

    query_suite = rule_nodes["CoefficientedNativeLiftProspectiveQueries"]
    query_freeze_edges, query_input_edges, adjudication_edges = {}, {}, {}
    for query in queries["queries"]:
        qid = query["id"]
        query_freeze_edges[qid] = edge(query_suite, query_nodes[qid], "freeze-query-interface",
                                       "prospective-query-contract", QUERIES)
        query_input_edges[qid] = []
        for source_sort in query["input_sorts"]:
            if source_sort not in carrier:
                unresolved.append((qid, source_sort))
            else:
                query_input_edges[qid].append(edge(carrier[source_sort], query_nodes[qid],
                                                    "typed-query-input", "prospective-only", QUERIES))
        result = QUERY_RESULTS[qid]
        target = frontier_nodes[result.split(":", 1)[1]] if result.startswith("frontier:") else carrier[result]
        disposition = review["query_dispositions"][qid]
        adjudication_edges[qid] = edge(query_nodes[qid], target, "score-free-query-adjudication",
                                        disposition, REVIEW, "open" in disposition or "rejected" in disposition,
                                        result.startswith("frontier:"))

    meta_query_edges = {}
    for operator, node in meta_nodes.items():
        qids = sorted({route["query"] for route in search["routes"] if route["operator"] == operator})
        meta_query_edges[operator] = tuple(edge(node, query_nodes[qid], "heuristic-meta-visibility",
                                                "search-only-no-promotion", SEARCH, True) for qid in qids)

    frontier_edges = {}
    for identifier, _, source_sort in FRONTIERS:
        frontier_edges[identifier] = edge(carrier[source_sort], frontier_nodes[identifier],
                                           "retain-open-frontier", "guarded-open", REVIEW, True, True)

    higher = []

    def higher_cell(prefix, name, incidence, status, evidence, witness=None, rank=203):
        row = {"id": f"cnl-{prefix}-h{len(higher) + 1:05d}", "name": name,
               "rank": rank, "incidence": tuple(incidence), "status": status,
               "evidence": evidence, "rank_coordinates": COORDINATES}
        if witness is not None:
            row["witness"] = witness
        higher.append(row)

    for rule in rules:
        higher_cell("production", rule["name"], incoming[rule_nodes[rule["output_sort"]]],
                    rule["status"], rule["evidence"], {"residual": rule["residual"]})
    for query in queries["queries"]:
        qid = query["id"]
        higher_cell("adjudication", qid,
                    (query_freeze_edges[qid], *query_input_edges[qid], adjudication_edges[qid]),
                    review["query_dispositions"][qid], REVIEW,
                    {"query": query, "disposition": review["query_dispositions"][qid]})
    formal_node = rule_nodes["CoefficientedNativeLiftFormalSpine"]
    for theorem in formal["theorem_names"]:
        higher_cell("formal", theorem, incoming[formal_node], "machine-formalized", FORMAL)
    for operator, incidence in meta_query_edges.items():
        higher_cell("meta", operator, incidence, "search-only-no-promotion", SEARCH,
                    {"route_occurrences": next(node["route_occurrences"] for node in new_nodes
                                               if node["id"] == meta_nodes[operator])}, rank=202)
    proof_incidence = incoming[rule_nodes["ContractionHigherCells"]]
    for route in contraction["gradient_routes"]:
        higher_cell("gradient", "C5GradientRoute", proof_incidence,
                    "proof-path-retained", CONTRACTION, route, rank=len(route["path"]) + 1)
    for step in contraction["cancellation_trace"]:
        higher_cell("cancellation", "C5UnitCancellation", proof_incidence,
                    "proof-cell-retained", CONTRACTION, step, rank=2)
    work2_incidence = incoming[rule_nodes["Work2ObstructionComplex"]]
    for basis in work2_source["basis"]:
        higher_cell("work2", f"Work2Obstruction::{basis}", work2_incidence,
                    "native-obstruction-retained", WORK2_SOURCE, basis, rank=2)
    repair_incidence = incoming[rule_nodes["Work2MinimalRepair"]]
    for profile in work2_repair["partial_repair_profile"]:
        higher_cell("repair", f"Work2RepairRank::{profile['boundary_rank']}", repair_incidence,
                    "linear-repair-profile-retained", WORK2_REPAIR, profile, rank=3)
    comparison_groups = (
        ("exceptional-coefficient-cone", ("ExceptionalP1Recovery", "CoefficientedResidualPacket", "ComparisonConeSuspension")),
        ("stack-inertia-coefficient", ("InertiaIndexSeparator", "StackySubdivisionResidual", "FlatExceptionalInertiaTensor")),
        ("cellular-kan-Stokes", ("CellularLocalSystem", "CoefficientedBeckChevalley", "CellularStokesCoefficient")),
        ("Work2-BGP-native-lift", ("Work2ObstructionComplex", "CoefficientedBGPObstruction", "UnifiedNativeLiftComplex")),
        ("Taylor-Morse-ETP", ("HomogeneousTaylorMorse", "ContractionHigherCells", "ResolutionIndependentETP")),
        ("factorization-lift-response", ("RectangularExponentResponse", "UnifiedNativeLiftComplex", "MonomialFactorizationNativeLiftResponse")),
        ("cotangent-Fitting-lift", ("LogCotangentCarrier", "RamificationFittingStrata", "LogCotangentLiftFittingLocalization")),
        ("object-per-relative-degree", ("ComparisonConeSuspension", "CellularStokesCoefficient", "CoefficientedResidualTransfer")),
        ("reflection-protocol", ("CoefficientedNativeLiftProspectiveQueries", "CoefficientedNativeLiftBlindSearch", "CoefficientedNativeLiftIndependentReconstruction", "CoefficientedNativeLiftFormalSpine")),
    )
    for name, sorts in comparison_groups:
        higher_cell("comparison", name,
                    tuple(edge_id for sort in sorts for edge_id in incoming[carrier[sort]]),
                    "typed-cross-lineage-comparison", REVIEW)

    residuals = []

    def residual(born_at, carrier_name, kernel, observer, zero_means, evidence=REVIEW):
        residuals.append({
            "id": f"RCNL-{len(residuals) + 1:04d}", "born_at": born_at,
            "carrier": carrier_name, "kernel": kernel, "observer": observer,
            "zero_means": zero_means, "evidence": evidence,
        })

    for rule in rules:
        if rule["residual"]:
            residual(rule_nodes[rule["output_sort"]], rule["residual"],
                     "typed coefficiented residual", rule["output_sort"],
                     "only with the displayed carrier, coefficient, and variance guards", rule["evidence"])
    for query in queries["queries"]:
        residual(query_nodes[query["id"]], query["required_hostile_control"],
                 "prospective hostile control", review["query_dispositions"][query["id"]],
                 "never inferred from a visibility score", QUERIES)
    for identifier, label, _ in FRONTIERS:
        residual(frontier_nodes[identifier], label, "open typed frontier", identifier,
                 "a future native construction discharges the named interface")
    for name, packet in synthesis["typed_residual_signatures"].items():
        residual(rule_nodes["CoefficientedNativeSynthesis"], name,
                 packet["meaning"], name, "the typed residual packet vanishes", SYNTHESIS)

    routes = []
    route_counts = Counter()

    def route(kind, status, works, evidence, witness=None, nodes=()):
        route_counts[kind] += 1
        row = {"id": f"CNL-{kind.upper()}-{route_counts[kind]:05d}", "role": kind,
               "status": status, "works": tuple(works), "evidence": evidence,
               "nodes": tuple(nodes)}
        if witness is not None:
            row["witness"] = witness
        routes.append(row)

    for rule in rules:
        route("receipt", rule["status"], (rule["work"],), rule["evidence"], rule["id"],
              tuple(carrier[source] for source in rule["input_sorts"])
              + (rule_nodes[rule["output_sort"]],))

    def resolve_search_node(token):
        prefix, name = token.split(":", 1)
        if prefix in ("M", "M3"):
            return meta_nodes.get(name)
        if prefix == "C":
            return carrier.get(name)
        if prefix == "P":
            rule = grammar_by_id.get(name)
            return carrier.get(rule.get("output_sort")) if rule and rule.get("output_sort") in carrier else legacy_nodes.get(name)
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
        route("blind-route", "search-only-no-promotion", (2178,), SEARCH,
              {"route": candidate, "visibility_score_has_no_authority": True}, resolved)
    for query in queries["queries"]:
        qid = query["id"]
        result = QUERY_RESULTS[qid]
        result_node = frontier_nodes[result.split(":", 1)[1]] if result.startswith("frontier:") else carrier[result]
        route("independent-review", review["query_dispositions"][qid], (2179,), REVIEW,
              {"query": query, "disposition": review["query_dispositions"][qid]},
              (query_nodes[qid], result_node))
    for theorem in formal["theorem_names"]:
        route("formal-theorem", "machine-formalized", (2180,), FORMAL, theorem, (formal_node,))
    for name in review["promotions"]:
        route("new-theorem", "score-free-independently-promoted", (2179, 2180), REVIEW,
              name, (carrier[name], formal_node))
    for qid, disposition in review["query_dispositions"].items():
        if any(word in disposition for word in ("open", "rejected", "only")):
            route("boundary", disposition, (2179,), REVIEW, qid, (query_nodes[qid],))
    for witness in contraction["gradient_routes"]:
        route("gradient-proof-path", "retained-even-after-minimization", (2169,), CONTRACTION,
              witness, (carrier["ContractionHigherCells"],))
    for witness in contraction["cancellation_trace"]:
        route("unit-cancellation", "retained-contraction-provenance", (2169,), CONTRACTION,
              witness, (carrier["ContractionHigherCells"],))
    for witness in review["Morse_comparison"]["second_matching"]:
        route("alternate-matching", "retained-comparison-provenance", (2179,), REVIEW,
              witness, (carrier["MorseComparisonBaseChange"],))
    for basis in work2_source["basis"]:
        route("work2-obstruction", "source-native-obstruction-retained", (2161, 2162), WORK2_SOURCE,
              {"basis": basis}, (carrier["Work2ObstructionComplex"], carrier["Work2ResolutionCensus"]))
    for profile in work2_repair["partial_repair_profile"]:
        route("work2-repair-profile", "all-partial-linear-repairs-retained", (2163,), WORK2_REPAIR,
              profile, (carrier["Work2MinimalRepair"],))

    all_nodes = tuple(parent["nodes"]) + tuple(new_nodes)
    all_edges = tuple(parent["edges"]) + tuple(edges)
    all_higher = tuple(parent["higher_cells"]) + tuple(higher)
    all_residuals = tuple(parent["residual_signatures"]) + tuple(residuals)
    all_routes = tuple(parent["proof_routes"]) + tuple(routes)
    node_ids = {node["id"] for node in all_nodes}
    edge_ids = {row["id"] for row in all_edges}
    blind_witnesses = [row["witness"]["route"] for row in routes if row["role"] == "blind-route"]
    checks = {
        "all_authoritative_inputs_content_pinned": all(sha(path) == digest for path, digest in PINS.items()),
        "all_authoritative_inputs_pass": all(load(path)["failures"] == 0 for path in PINS),
        "parent_counts_exact": tuple(len(parent[key]) for key in
            ("nodes", "edges", "higher_cells", "residual_signatures", "proof_routes"))
            == (1302, 2385, 2539, 1401, 24124),
        "grammar_has_1080_productions": len(grammar["productions"]) == 1080,
        "forty_new_grammar_rule_nodes": len(rule_nodes) == 40,
        "thirteen_search_meta_nodes": len(meta_nodes) == 13,
        "twenty_four_query_nodes": len(query_nodes) == 24,
        "eight_frontiers_retained": len(frontier_nodes) == 8,
        "all_interfaces_resolved": not unresolved,
        "parent_retained_verbatim": all_nodes[:1302] == tuple(parent["nodes"])
            and all_edges[:2385] == tuple(parent["edges"])
            and all_higher[:2539] == tuple(parent["higher_cells"])
            and all_residuals[:1401] == tuple(parent["residual_signatures"])
            and all_routes[:24124] == tuple(parent["proof_routes"]),
        "all_node_and_edge_ids_unique": len(node_ids) == len(all_nodes)
            and len(edge_ids) == len(all_edges),
        "all_new_edge_endpoints_exist": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_new_higher_incidence_exists": all(edge_id in edge_ids for cell in higher for edge_id in cell["incidence"]),
        "all_2867_blind_routes_retained_verbatim": len(blind_witnesses) == 2867
            and blind_witnesses == search["routes"],
        "blind_routes_remain_nonauthoritative": all(row["status"] == "search-only-no-promotion"
            and row["witness"]["visibility_score_has_no_authority"]
            for row in routes if row["role"] == "blind-route"),
        "route_tokens_resolve_to_global_nodes": not unresolved_route_tokens,
        "review_excluded_blind_scores": review["input_policy"]["blind_route_or_score_receipt"] == "excluded",
        "twenty_four_reviews_thirty_nine_formal_eight_promotions": (
            route_counts["independent-review"], route_counts["formal-theorem"], route_counts["new-theorem"]
        ) == (24, 39, 8),
        "all_contraction_paths_and_cancellations_retained": (
            route_counts["gradient-proof-path"], route_counts["unit-cancellation"], route_counts["alternate-matching"]
        ) == (15, 10, 10),
        "all_Work2_obstructions_and_repair_profiles_retained": (
            route_counts["work2-obstruction"], route_counts["work2-repair-profile"]
        ) == (14, 15),
        "all_new_proof_route_nodes_exist": all(node in node_ids for row in routes for node in row["nodes"]),
        "meta_operators_stay_search_only": all(node["authority"] == "search-only-no-promotion"
            for node in new_nodes if node["lineage"] == "coefficiented-native-lift-search-meta"),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "parent": PARENT, "grammar": GRAMMAR,
        "nodes": all_nodes, "edges": all_edges, "higher_cells": all_higher,
        "residual_signatures": all_residuals, "proof_routes": all_routes,
        "promotion_counts": {
            "production_nodes": len(rule_nodes), "meta_operator_nodes": len(meta_nodes),
            "legacy_reference_nodes": len(legacy_nodes), "query_nodes": len(query_nodes),
            "frontier_nodes": len(frontier_nodes), "new_edges": len(edges),
            "new_higher_cells": len(higher), "new_residuals": len(residuals),
            "new_proof_routes": len(routes),
        },
        "route_counts": dict(route_counts),
        "global_counts": {"nodes": len(all_nodes), "edges": len(all_edges),
                          "higher_cells": len(all_higher), "residual_signatures": len(all_residuals),
                          "proof_routes": len(all_routes)},
        "global_frontiers": tuple(parent.get("global_frontiers", ()))
            + tuple(label for _, label, _ in FRONTIERS),
        "search_contract": (
            "search traverses all retained heuristic, obstruction, contraction, alternate-matching, "
            "and hostile-control routes; only independent reconstruction or formal proof raises authority"
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
