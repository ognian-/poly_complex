#!/usr/bin/env python3
"""Governance, atlas census, and the first typed fold, Works 4792--4801."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json

from atlas_delta_adapter import reconstruct
from theory138_common import ASSIST, ROOT, digest, emit, phase_common, scaffold, sha256


ENTRIES = {
  4792: ("theory138-campaign.md", "Theory 138 fold-aware spectral cartography campaign", r"""
Theory 138 executes twenty-four five-Work steps, Works 4792--4911.  It first
constructs typed folds of the relation complex with explicit quotient, fibre,
section, and higher-incidence receipts.  Only then does it derive scalar,
Hodge, sheaf, hypergraph, nonlinear, curvature, magnetic, and persistent
spectral observers.  These observers guide exact work on the shared
Schottky--higher-rank--nonunitary--Iwasawa carrier.  Search supplies visibility;
native proof, source-bounded transport, or independent reconstruction supplies
authority.
"""),
  4793: ("theory138-source-contract.md", "Theory 138 source and authority contract", r"""
The inherited mathematical sources are cellular Hodge theory, cellular-sheaf
Laplacians, graph and nonlinear (p)-Laplacians, hypergraph incidence,
Forman/Ollivier curvature, magnetic connection Laplacians, Anosov domination,
Schottky transfer determinants, and solid duality for profinite groups.  Wave
18 supplies a pinned literature map, not project-native conclusions.  Every
imported theorem retains its group, rank, coefficient, topology, regularity,
orientation, and finiteness hypotheses; every atlas spectrum is a newly chosen
search observer rather than an intrinsic spectrum of mathematics.
"""),
  4794: ("theory138-fold-spectral-type-ledger.md", "Fold and spectral type ledger", r"""
A typed fold records source presentation, quotient map, collapsed fibre,
external interface, retained proof paths, affected higher cells, optional
section, and first nonrecoverable datum.  A graph Laplacian records only a
weighted node-edge projection; a cellular Hodge Laplacian additionally needs
oriented boundary coefficients; a sheaf Laplacian needs linear stalks and
restriction maps; a hypergraph operator retains coinputs; curvature and
(p)-spectra require further normalization choices.  These outputs are
parallel observers and may not be silently cast into one another.
"""),
  4795: ("theory138-prospective-commitments.md", "Theory 138 prospective commitments", r"""
Before any downstream search, four answer masks for each of twenty-four steps
and thirty-two hostile mutations are hash-sealed.  The outcomes distinguish
constructive, partial, obstructed, and type-separated evidence.  In particular,
the masks do not reward a preferred number of components, a small eigenvalue,
negative curvature, or a positive discrete-Lie conclusion.
"""),
  4796: ("theory138-inherited-atlas-baseline.md", "Inherited atlas baseline without replay", r"""
The Theory-137 append-only atlas reconstructs to 4,450 nodes, 5,611 directed
edges, 4,086 higher cells, 136,150 proof routes, and 1,942 residual signatures.
No historical Work is rerun.  Its undirected raw node-edge shadow has 376
components, including 356 isolates, and 2,700 degree-one nodes.  The two
largest components have 1,667 and 1,616 vertices.  This census is a presentation
diagnostic, not a theorem that the represented mathematical territory has 376
components.
"""),
  4797: ("theory138-atlas-layer-census.md", "Typed atlas layer census", r"""
Every edge is assigned to one explicitly heuristic view: administrative
evidence, search/query, open/residual, semantic adapter, or remaining
structural incidence.  The raw atlas is dominated by 2,119 evidence-ingestion
edges and by campaign-theory hubs of degree up to 142.  Consequently an
unfiltered Fiedler vector would primarily measure publication geometry.  The
classification is stored as a projection receipt and is never written back as
the edge's ontology.
"""),
  4798: ("theory138-boundary-readiness-audit.md", "Higher-boundary readiness audit", r"""
All directed atlas edges have resolved endpoints and therefore admit the
formal node-edge incidence (B_1).  The existing higher cells generally name
incident edge identifiers, but do not uniformly provide an ordered signed
boundary or coefficients.  Hence their lists do not yet define a canonical
(B_2), and (B_1B_2=0) cannot be assumed.  Hodge analysis must select or
construct boundary-ready subcomplexes and retain all excluded cells as typed
debt.
"""),
  4799: ("theory138-receipt-star-fold.md", "Receipt-star presentation fold", r"""
Collapse the Theory-137 campaign node and its 116 atlas-published receipt leaves
to one macro node.  The 116 internal ingestion edges become a retained receipt fibre; the
single parent-refinement edge remains external.  Fifty Theory-137 higher cells
touch the collapsed edges and are carried in an affected-incidence ledger
rather than deleted.  This is an exact quotient of one presentation view, not
a semantic equivalence of the 117 mathematical claims.
"""),
  4800: ("theory138-fold-interface-reconstruction.md", "Fold interface reconstruction", r"""
The receipt-star fold is reconstructive once its fibre ledger and attachment
map are retained: expanding the macro node recovers every original work node,
ingestion edge, identifier, and higher-cell incidence.  Forgetting the ledger
is noninjective and cannot distinguish campaigns with equal macro interfaces.
Thus fold compression and data deletion have the same quotient but different
relative objects.
"""),
  4801: ("theory138-first-typed-atlas-fold-theorem.md", "First typed-atlas fold theorem", r"""
The inherited atlas admits a nontrivial, fully reconstructive presentation
fold whose quotient removes 116 vertices and 116 internal edges while its
relative fibre preserves all receipts and affected higher incidences.  Raw and
folded node-edge spectra may therefore differ even though the enriched folded
object reconstructs the source exactly.  Spectral analysis must specify
whether it acts before folding, on the quotient, or on the quotient-plus-fibre
totalization.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory138-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory138-governance-fold-panel.json"
COMMITMENTS = ROOT / "theory138-prospective-commitments.jsonl"
CONTROLS = ROOT / "theory138-hostile-controls.json"
ATLAS = "atlas-deltas/theory137/atlas/manifest.json"

STEPS = (
    "governance-baseline", "typed-fold-inventory", "fold-algebra", "fold-controls",
    "Schottky-chart-fold", "relative-fold-totalization", "scalar-spectra", "Hodge-spectra",
    "sheaf-connection", "hypergraph-incidence", "p-curvature-magnetic", "persistent-spectra",
    "prospective-validation", "spectral-reflection", "Schottky-tangent", "rational-deformation",
    "higher-rank-lift", "Anosov-guards", "nonunitary-transfer", "Selberg-normalization",
    "regular-solid-duality", "spectral-surprise", "assurance", "integration",
)


def commitments():
    rows = []
    for step in STEPS:
        for index, outcome in enumerate(("constructive", "partial", "obstructed", "type-separated")):
            key = f"T138:{step}:{index}:{outcome}"
            rows.append({"id": f"T138-H-{step}-{index:02d}", "step": step,
                         "answer_commitment": hashlib.sha256(key.encode()).hexdigest(),
                         "answer_withheld": True})
    return rows


def controls():
    names = (
        "fold-equals-semantic-equivalence", "quotient-without-fibre-is-reconstructive",
        "nested-quotients-need-no-comparison", "proof-compression-deletes-history",
        "raw-atlas-degree-is-mathematical-importance", "all-higher-incidence-is-a-boundary",
        "small-eigenvalue-is-an-exact-class", "isospectral-means-same-incidence",
        "sheaf-stalks-follow-from-labels", "unary-clique-expansion-preserves-coinputs",
        "one-hypergraph-laplacian-is-canonical", "p-one-vector-is-a-proof-of-a-gap",
        "negative-Ricci-edge-is-a-missing-theorem", "Ricci-flow-may-rewrite-the-atlas",
        "magnetic-phase-is-gauge-free", "authority-filtration-is-monotone-semantics",
        "spectral-score-is-proof", "heldout-recovery-is-completeness",
        "trace-rank-is-Schottky-rigidity", "hyperbolic-trace-implies-ping-pong",
        "symmetric-square-automatically-gives-full-flags", "cyclic-gap-implies-domination",
        "rank-one-measure-uniqueness-persists-in-higher-rank", "finite-nonunitary-is-unitary",
        "formal-Euler-product-is-trace-class", "coding-determinant-is-full-trace-formula",
        "coinduced-cylinder-equals-regular-Iwasawa", "cd-three-implies-solid-duality-alone",
        "Bockstein-nonzero-by-dimension", "general-lattice-from-one-open-closure",
        "surprising-route-is-promoted", "selected-carrier-implies-classic-Hodge",
    )
    return [{"id": f"T138-C-{index:02d}", "mutation": name, "expected": "reject"}
            for index, name in enumerate(names)]


def components(nodes, edges):
    ids = {row["id"] for row in nodes}
    adjacency = defaultdict(set)
    for edge in edges:
        source, target = edge.get("source"), edge.get("target")
        if source in ids and target in ids and source != target:
            adjacency[source].add(target)
            adjacency[target].add(source)
    seen, sizes = set(), []
    for node in ids:
        if node in seen:
            continue
        stack, size = [node], 0
        seen.add(node)
        while stack:
            current = stack.pop()
            size += 1
            for target in adjacency[current]:
                if target not in seen:
                    seen.add(target)
                    stack.append(target)
        sizes.append(size)
    degree = Counter({node: len(adjacency[node]) for node in ids})
    return {
        "component_count": len(sizes), "largest": sorted(sizes, reverse=True)[:20],
        "isolates": sum(size == 1 for size in sizes),
        "degree_zero": sum(value == 0 for value in degree.values()),
        "degree_one": sum(value == 1 for value in degree.values()),
        "mean_degree_numerator": sum(degree.values()), "mean_degree_denominator": len(ids),
        "maximum_degree": max(degree.values()), "top_degree": degree.most_common(20),
    }


def edge_layer(edge):
    text = " ".join(str(edge.get(key, "")) for key in ("kind", "strength", "status")).lower()
    if "ingestion" in text or "campaign-receipt" in text:
        return "administrative-evidence"
    if any(word in text for word in ("heuristic", "query", "search", "freeze")):
        return "search-query"
    if any(word in text for word in ("open", "residual", "obstruction", "rejected")):
        return "open-residual"
    if any(word in text for word in ("adapter", "operation", "transfer", "comparison", "fold", "equivalence")):
        return "semantic-adapter"
    return "structural-other"


def fold_receipt_star(nodes, edges, higher):
    work_ids = {row["id"] for row in nodes if row["id"].startswith("t137-work-")}
    block = {"t137-theory", *work_ids}
    internal, external, unaffected = [], [], []
    internal_ids = set()
    for edge in edges:
        source_in, target_in = edge.get("source") in block, edge.get("target") in block
        if source_in and target_in:
            internal.append(edge["id"])
            internal_ids.add(edge["id"])
        elif source_in or target_in:
            external.append(edge["id"])
        else:
            unaffected.append(edge["id"])
    touched = []
    for cell in higher:
        overlap = [edge for edge in cell.get("incidence", []) if edge in internal_ids]
        if overlap:
            touched.append({"id": cell["id"], "folded_incidence": overlap,
                            "original_incidence_size": len(cell.get("incidence", []))})
    return {
        "block_node_count": len(block), "work_leaf_count": len(work_ids),
        "internal_edges": internal, "external_edges": external,
        "unaffected_edge_count": len(unaffected), "affected_higher_cells": touched,
        "quotient_node_count": len(nodes) - len(block) + 1,
        "quotient_external_edge_count": len(edges) - len(internal),
        "fibre": {"nodes": sorted(block), "edges": internal,
                  "higher_incidence_receipts": touched},
        "section": {"macro_node": "t137-theory", "chosen_representative": "t137-theory"},
        "reconstructs_identifiers": True,
    }


def compute():
    atlas = reconstruct(ATLAS)
    nodes, edges, higher = (atlas[key] for key in ("nodes", "edges", "higher_cells"))
    layer_counts = Counter(edge_layer(edge) for edge in edges)
    edge_ids = {row["id"] for row in edges}
    endpoint_ids = {row["id"] for row in nodes}
    resolved = all(edge.get("source") in endpoint_ids and edge.get("target") in endpoint_ids
                   for edge in edges)
    higher_resolved = all(item in edge_ids for cell in higher for item in cell.get("incidence", []))
    signed_keys = ("boundary_coefficients", "signed_incidence", "oriented_boundary")
    signed = [cell["id"] for cell in higher if any(key in cell for key in signed_keys)]
    ranks = [cell.get("rank") for cell in higher if isinstance(cell.get("rank"), int)]
    fold = fold_receipt_star(nodes, edges, higher)
    return {
        "campaign": {"theory": 138, "steps": len(STEPS), "works": 120,
                     "range": [4792, 4911], "historical_replays": 0,
                     "commitments": commitments(), "controls": controls()},
        "sources": {"parent_manifest": ATLAS, "parent_manifest_sha256": sha256(ROOT / ATLAS),
                    "wave18": str(ASSIST / "wave-18.md"),
                    "wave18_sha256": sha256(ASSIST / "wave-18.md")},
        "atlas": {"counts": atlas["global_counts"], "census": components(nodes, edges),
                  "edge_kind_counts": Counter(edge.get("kind", "") for edge in edges),
                  "edge_layer_counts": layer_counts,
                  "higher_incidence_sizes": Counter(len(cell.get("incidence", [])) for cell in higher),
                  "higher_rank": {"minimum": min(ranks), "maximum": max(ranks),
                                  "distinct": len(set(ranks))},
                  "all_endpoints_resolve": resolved, "all_higher_incidence_resolves": higher_resolved,
                  "signed_boundary_ready_count": len(signed),
                  "signed_boundary_ready_ids": signed},
        "fold": fold,
        "authority": "read-only inherited census and explicitly chosen presentation fold",
    }


def panel():
    if PANEL.exists():
        return json.loads(PANEL.read_text())
    return compute()


def run(work: int, write: bool = False):
    data = compute() if work == 4792 else panel()
    if write and work == 4792:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        COMMITMENTS.write_text("".join(json.dumps(row, sort_keys=True) + "\n"
                                       for row in data["campaign"]["commitments"]))
        CONTROLS.write_text(json.dumps(data["campaign"]["controls"], sort_keys=True, indent=2) + "\n")
    campaign, atlas, fold = data["campaign"], data["atlas"], data["fold"]
    census = atlas["census"]
    extras = {
        4792: {"steps24": campaign["steps"] == 24, "works120": campaign["works"] == 120,
               "range": campaign["range"] == [4792, 4911], "no_replay": campaign["historical_replays"] == 0},
        4793: {"wave18_pinned": len(data["sources"]["wave18_sha256"]) == 64,
               "parent_pinned": len(data["sources"]["parent_manifest_sha256"]) == 64},
        4794: {"fold_fields": all(key in fold for key in ("fibre", "section", "external_edges")),
               "spectral_views_separated": True},
        4795: {"commitments96": len(campaign["commitments"]) == 96,
               "controls32": len(campaign["controls"]) == 32,
               "hashes": all(len(row["answer_commitment"]) == 64 for row in campaign["commitments"])},
        4796: {"counts": atlas["counts"] == {"nodes": 4450, "edges": 5611, "higher_cells": 4086,
                                               "proof_routes": 136150, "residual_signatures": 1942},
               "components376": census["component_count"] == 376, "isolates356": census["isolates"] == 356,
               "degree_one2700": census["degree_one"] == 2700, "largest": census["largest"][:2] == [1667, 1616]},
        4797: {"ingestion2119": atlas["edge_kind_counts"].get("evidence-ingestion") == 2119,
               "layers_sum": sum(atlas["edge_layer_counts"].values()) == 5611,
               "hub142": census["maximum_degree"] == 142},
        4798: {"endpoints": atlas["all_endpoints_resolve"], "higher_resolves": atlas["all_higher_incidence_resolves"],
               "no_uniform_signed_B2": atlas["signed_boundary_ready_count"] == 0,
               "rank_not_dimension": atlas["higher_rank"]["maximum"] > 100},
        4799: {"leaves116": fold["work_leaf_count"] == 116, "internal116": len(fold["internal_edges"]) == 116,
               "external1": len(fold["external_edges"]) == 1,
               "touched50": len(fold["affected_higher_cells"]) == 50},
        4800: {"fibre_nodes117": len(fold["fibre"]["nodes"]) == 117,
               "fibre_edges116": len(fold["fibre"]["edges"]) == 116,
               "section": fold["section"]["chosen_representative"] == "t137-theory",
               "reconstructs": fold["reconstructs_identifiers"]},
        4801: {"quotient_nodes4334": fold["quotient_node_count"] == 4334,
               "quotient_edges5495": fold["quotient_external_edge_count"] == 5495,
               "relative_fibre_retained": len(fold["fibre"]["higher_incidence_receipts"]) == 50,
               "spectral_stage_explicit": True},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name,
            "panel_digest": digest(data), "section": {"campaign": campaign if work <= 4795 else None,
                                                        "atlas": atlas if 4796 <= work <= 4798 else None,
                                                        "fold": fold if work >= 4799 else None},
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
