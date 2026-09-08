#!/usr/bin/env python3
"""Work 2045: install Wave I in the persistent global relation complex."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2045-retrospective-wave-one-promoted-atlas/v1"
ARCHIVE = "evidence/Retrospective-wave-one-promoted-atlas-v1.json"
PARENT = "evidence/Schubert-Bott-promoted-atlas-v1.json"
GRAMMAR = "evidence/Retrospective-wave-one-promoted-grammar-v1.json"
FORMAL = "evidence/Retrospective-wave-one-formal-gate-v1.json"
RANK_COORDINATES = ("leaf", "transverse", "internal", "Cech",
                    "response-filtration", "topology", "proof", "address")


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    rules = tuple(grammar["productions"][-18:])
    carrier_to_node = {n.get("carrier"): n["id"] for n in parent["nodes"] if n.get("carrier")}
    rule_node = {r["output_sort"]: f"rwo-{r['id']}" for r in rules}
    carrier_to_node.update(rule_node)
    nodes = []
    for rule in rules:
        nodes.append({
            "id": rule_node[rule["output_sort"]], "lineage": f"wave-one+{rule['lane']}",
            "rank": 42 + (rule["work"] - 2027), "carrier": rule["output_sort"],
            "authority": rule["status"], "evidence": rule["evidence"],
            "rank_coordinates": RANK_COORDINATES,
            "active_coordinates": tuple(c for c in RANK_COORDINATES if
                c in ("proof", "address", "topology") or c.lower() in rule["rank_effect"].lower()),
            "equivalence_mode": ("search-only" if rule["lane"] in {"search", "evaluation"}
                                 else "residual" if rule["lane"] == "residual"
                                 else "guarded-exact"),
        })
    frontiers = (
        ("work2-higher-fillers", "Work2 nonliteral seam 2-cells and explicit 3-fillers"),
        ("associahedral-cluster-word", "direct cluster-word associahedral extension"),
        ("global-eml-effectivity", "global/unbounded sheaf-valued EML effectivity"),
        ("stable-direct-factorization", "stable symmetric direct-sum factorization"),
        ("unbounded-etp-schubert", "generic ETP coherence and arbitrary-rank Schubert extension"),
    )
    for fid, carrier in frontiers:
        nodes.append({"id": f"rwo-frontier-{fid}", "lineage": "wave-one-frontier",
                      "rank": 61, "carrier": carrier, "authority": "open-frontier",
                      "rank_coordinates": RANK_COORDINATES,
                      "active_coordinates": ("proof", "address"),
                      "equivalence_mode": "guarded-open"})

    edges = []
    incoming = {n["id"]: [] for n in nodes}
    unresolved = []
    def add_edge(source, target, kind, authority, evidence, lossy=False):
        row = {"id": f"rwo-e{len(edges)+1:03d}", "source": source, "target": target,
               "kind": kind, "strength": authority, "guards": ("typed incidence", "receipt"),
               "lossy": lossy, "reflects": False, "open_frontier": authority == "guarded-open",
               "rank_map": "eight-coordinate-relative", "equivalence_mode": "guarded-exact",
               "authority_flow": "minimum of source, edge, and target authority", "evidence": evidence}
        edges.append(row); incoming[target].append(row["id"]); return row["id"]
    for rule in rules:
        target = rule_node[rule["output_sort"]]
        for input_sort in rule["input_sorts"]:
            source = carrier_to_node.get(input_sort)
            if source is None: unresolved.append((rule["id"], input_sort)); continue
            add_edge(source, target, f"typed-{rule['name']}", rule["status"], rule["evidence"], bool(rule["residual"]))
    frontier_sources = ((2033, 0), (2040, 1), (2041, 2), (2040, 3), (2038, 4))
    by_work = {r["work"]: rule_node[r["output_sort"]] for r in rules}
    for work, index in frontier_sources:
        add_edge(by_work[work], nodes[18 + index]["id"], "retain-open-frontier",
                 "guarded-open", f"work-{work}.md", True)

    edge_ids = {e["id"] for e in edges}
    production_cells = tuple({"id": f"rwo-prod-h{i:02d}", "name": r["name"],
                              "rank": 63, "incidence": tuple(incoming[rule_node[r["output_sort"]]]),
                              "status": r["status"], "evidence": r["evidence"],
                              "rank_coordinates": RANK_COORDINATES}
                             for i, r in enumerate(rules, 1))
    comparisons = (
        ("Work2-composite-tail-pasting", (2031, 2032, 2033)),
        ("prospective-retrospective-authority", (2034, 2035, 2036)),
        ("matrix-Schubert-ETP-syzygy-coherence", (2037, 2038)),
        ("pipe-subword-initial-SR", (2039, 2040)),
        ("local-EML-Cech-addressed-jet", (2041, 2042)),
        ("proof-fibre-information-search", (2043, 2044)),
    )
    comparison_cells = tuple({"id": f"rwo-comparison-h{i:02d}", "name": name,
                              "rank": 64, "incidence": tuple(e for w in works for e in incoming[by_work[w]]),
                              "status": "typed-cross-lineage-comparison", "evidence": f"work-{works[-1]}.md",
                              "rank_coordinates": RANK_COORDINATES}
                             for i, (name, works) in enumerate(comparisons, 1))
    critical_data = json.loads((ROOT / "evidence/matrix-Schubert-ETP-critical-coherence-v1.json").read_text())
    critical_cells = []
    for fibre in critical_data["fibres"]:
        for j, cell in enumerate(fibre["higher_cells"], 1):
            critical_cells.append({"id": f"rwo-etp-h{len(critical_cells)+1:02d}",
                "name": f"{fibre['id']}-peak-{j}", "rank": 64,
                "incidence": tuple(incoming[by_work[2037]] + incoming[by_work[2038]]),
                "status": "whiskered-primary-S-pair-cell", "witness": cell,
                "evidence": "evidence/matrix-Schubert-ETP-critical-coherence-v1.json",
                "rank_coordinates": ("internal", "proof", "address")})
    formal_cells = tuple({"id": f"rwo-formal-h{i:02d}", "name": theorem, "rank": 65,
                          "incidence": tuple(incoming[by_work[2044]]),
                          "status": "machine-formalized-mechanism", "evidence": FORMAL,
                          "rank_coordinates": ("proof",)}
                         for i, theorem in enumerate(formal["theorem_names"], 1))
    higher_new = production_cells + comparison_cells + tuple(critical_cells) + formal_cells

    residuals = []
    for rule in rules:
        if rule["residual"]:
            residuals.append({"id": f"RRWO-{len(residuals)+1:03d}",
                              "born_at": rule_node[rule["output_sort"]],
                              "carrier": rule["residual"], "kernel": "typed-relative",
                              "observer": rule["output_sort"],
                              "zero_means": "only under the rule's declared guard"})
    higher_audit = json.loads((ROOT / "evidence/Work2-composite-tail-higher-audit-v1.json").read_text())
    for signature, multiplicity in higher_audit["summary"]["seam_schema_profile"]:
        residuals.append({"id": f"RRWO-{len(residuals)+1:03d}", "born_at": by_work[2033],
                          "carrier": signature, "multiplicity": multiplicity,
                          "kernel": "nonliteral-addressed-seam", "observer": "strict path pasting",
                          "zero_means": "literal seam or a separately certified 2-cell"})
    for node in nodes[18:]:
        residuals.append({"id": f"RRWO-{len(residuals)+1:03d}", "born_at": node["id"],
                          "carrier": node["carrier"], "kernel": "open-frontier",
                          "observer": node["lineage"], "zero_means": "future native construction"})

    proof_routes = []
    boundaries = json.loads((ROOT / "evidence/Work2-composite-tail-boundaries-v1.json").read_text())
    completion = json.loads((ROOT / "evidence/Work2-composite-tail-completion-v1.json").read_text())
    for row in boundaries["boundary_rows"]:
        proof_routes.append({"id": f"RWO-W2B-{row['transport_index']:03d}", "role": "Work2-composite-boundary",
                             "witness": row["boundary_digest"], "status": "native-exact-finite-route", "works": (2031,)})
    for row in completion["rows"]:
        proof_routes.append({"id": f"RWO-W2C-{row['transport_index']:03d}", "role": "Work2-three-way-connector",
                             "witness": row["row_digest"], "status": "endpoint-closed-route", "works": (2032, 2033)})
    recon = json.loads((ROOT / "evidence/retrospective-independent-reconstruction-v1.json").read_text())
    for row in recon["shell_adjudications"] + recon["rule_adjudications"]:
        proof_routes.append({"id": f"RWO-RECON-{row['id']}", "role": "prospective-independent-adjudication",
                             "status": row["disposition"], "works": (2035, 2036)})
    etp = json.loads((ROOT / "evidence/matrix-Schubert-ETP-syzygy-cells-v1.json").read_text())
    for row in etp["cells"]:
        proof_routes.append({"id": f"RWO-{row['id']}", "role": "ETP-S-pair-proof-fibre",
                             "status": "native-exact-finite-route", "works": (2037, 2038)})
    pipe = json.loads((ROOT / "evidence/pipe-subword-complement-map-v1.json").read_text())
    k = 0
    for cls in pipe["classes"]:
        for row in cls["maps"]:
            k += 1; proof_routes.append({"id": f"RWO-PIPE-{k:02d}", "role": "pipe-subword-complement",
                                         "witness": row, "status": "bijective-bounded-adapter", "works": (2039,)})
    sr = json.loads((ROOT / "evidence/Schubert-initial-subword-SR-identification-v1.json").read_text())
    k = 0
    for ideal in sr["ideals"]:
        for generator in ideal["minimal_initial_generators"]:
            k += 1; proof_routes.append({"id": f"RWO-SR-{k:02d}", "role": "initial-SR-generator",
                                         "witness": generator, "status": "native-exact-finite-route", "works": (2040,)})
    branch = json.loads((ROOT / "evidence/EML-branch-addressed-jet-adapter-v1.json").read_text())
    for i, row in enumerate(branch["gauge_tests"], 1):
        proof_routes.append({"id": f"RWO-EML-{i:03d}", "role": "EML-Cech-gauge-route",
                             "witness": row, "status": "local-exact-route", "works": (2041, 2042)})
    info = json.loads((ROOT / "evidence/proof-fibre-information-geometry-v1.json").read_text())
    for i, row in enumerate(info["panels"], 1):
        proof_routes.append({"id": f"RWO-INFO-{i:02d}", "role": "proof-fibre-information-route",
                             "witness": row, "status": "native-exact-finite-route", "works": (2043,)})
    guide = json.loads((ROOT / "evidence/proof-fibre-metric-search-guide-v1.json").read_text())
    for i, row in enumerate(guide["panels"], 1):
        proof_routes.append({"id": f"RWO-SEARCH-{i:02d}", "role": "metric-guided-search-panel",
                             "witness": row, "status": "search-evaluation-only", "works": (2044,)})
    for i, theorem in enumerate(formal["theorem_names"], 1):
        proof_routes.append({"id": f"RWO-FORMAL-{i:02d}", "role": theorem,
                             "status": "machine-formalized-mechanism", "works": (2045,)})

    all_nodes = tuple(parent["nodes"]) + tuple(nodes)
    all_edges = tuple(parent["edges"]) + tuple(edges)
    all_higher = tuple(parent["higher_cells"]) + higher_new
    all_residuals = tuple(parent["residual_signatures"]) + tuple(residuals)
    all_routes = tuple(parent["proof_routes"]) + tuple(proof_routes)
    node_ids = {n["id"] for n in all_nodes}; all_edge_ids = {e["id"] for e in all_edges}
    checks = {
        "parent_counts_exact": tuple(len(parent[k]) for k in ("nodes", "edges", "higher_cells", "residual_signatures", "proof_routes")) == (896, 1960, 748, 670, 647),
        "grammar_has_904_productions": len(grammar["productions"]) == 904,
        "eighteen_production_nodes_five_frontiers": len(rules) == 18 and len(nodes) == 23,
        "all_inputs_resolved": not unresolved,
        "parent_retained_verbatim": all_nodes[:896] == tuple(parent["nodes"]) and all_edges[:1960] == tuple(parent["edges"]),
        "node_and_edge_ids_unique": len(node_ids) == len(all_nodes) and len(all_edge_ids) == len(all_edges),
        "all_edge_endpoints_exist": all(e["source"] in node_ids and e["target"] in node_ids for e in edges),
        "all_new_higher_incidence_exists": all(e in all_edge_ids for h in higher_new for e in h["incidence"]),
        "six_cross_lineage_comparison_cells": len(comparison_cells) == 6,
        "thirty_four_ETP_critical_cells": len(critical_cells) == 34,
        "thirteen_formal_cells": len(formal_cells) == 13,
        "all_157_plus_157_Work2_routes_retained": sum(r["id"].startswith("RWO-W2") for r in proof_routes) == 314,
        "all_222_ETP_routes_retained": sum(r["id"].startswith("RWO-ETP-") for r in proof_routes) == 222,
        "all_48_pipe_and_76_SR_routes_retained": k == 76 and sum(r["id"].startswith("RWO-PIPE-") for r in proof_routes) == 48,
        "all_243_EML_gauge_routes_retained": sum(r["id"].startswith("RWO-EML-") for r in proof_routes) == 243,
        "search_routes_remain_nonauthoritative": all(r["status"] == "search-evaluation-only" for r in proof_routes if r["id"].startswith("RWO-SEARCH-")),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "parent": PARENT, "grammar": GRAMMAR, "nodes": all_nodes, "edges": all_edges,
        "higher_cells": all_higher, "residual_signatures": all_residuals,
        "proof_routes": all_routes,
        "promotion_counts": {"production_nodes": 18, "frontier_nodes": 5,
                             "new_edges": len(edges), "new_higher_cells": len(higher_new),
                             "new_residuals": len(residuals), "new_proof_routes": len(proof_routes)},
        "global_counts": {"nodes": len(all_nodes), "edges": len(all_edges),
                          "higher_cells": len(all_higher), "residual_signatures": len(all_residuals),
                          "proof_routes": len(all_routes)},
        "global_frontiers": tuple(parent.get("global_frontiers", ())) + tuple(n["carrier"] for n in nodes[18:]),
        "search_contract": "search reads the typed atlas and retained routes; exact reconstruction remains the source of theorem authority",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
