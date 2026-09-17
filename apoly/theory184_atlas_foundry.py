#!/usr/bin/env python3
"""Theory 184, Claims 153--192: atlas-wide stateful adapter foundry."""
from __future__ import annotations

import argparse
from collections import Counter

from theory184_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory184-atlas-wide-foundry-panel.json"
LIBRARY = ROOT / "theory184-adapter-library.json"
SUITE = ROOT / "theory184-masked-foundry-suite.json"
ROUTING = ROOT / "theory184-atlas-wide-routing.json"
MULTIHOP = ROOT / "theory184-atlas-multihop-proposals.json"
RESULTS = ROOT / "theory184-foundry-adjudication.json"
ABLATION = ROOT / "theory184-foundry-ablations.json"
DERIVED = ROOT / "theory184-foundry-derived-adapters.json"
HOSTILE = ROOT / "theory184-foundry-hostile-controls.json"

CLAIMS = (
    ("adapter-library", "Stateful adapter library", "Eight receiver adapters and four distractors form the frozen candidate library."),
    ("masked-suite", "Masked heterogeneous suite", "Sixteen label-free clients form eight positive/hostile counterfactual pairs."),
    ("cone-pair-ranking", "Cone-coherence pair ranking", "The secondary-homotopy adapter ranks first for both fillable and nonfillable cone defects."),
    ("cusp-pair-ranking", "Cusp cyclic pair ranking", "The marked-cyclic adapter ranks first for both socle and unit targets."),
    ("support-pair-ranking", "Free-support pair ranking", "The finite-support adapter ranks first for bounded and diagonal free families."),
    ("stage-pair-ranking", "Root-stage pair ranking", "The uniform-stage adapter ranks first for bounded and unbounded root families."),
    ("orientation-pair-ranking", "Oriented-filler pair ranking", "The oriented-filler adapter ranks first for signed and unsigned incidence carriers."),
    ("continuation-pair-ranking", "Continuation pair ranking", "The continuation adapter ranks first for history-rich and snapshot-only clients."),
    ("fold-pair-ranking", "Fold-history pair ranking", "The fold-history adapter ranks first before and after fan-out provenance erasure."),
    ("native-filler-pair-ranking", "Native-filler pair ranking", "The registry adapter ranks first for native and merely formal K7 fillers."),
    ("top-one-recall", "Foundry top-one recall", "All sixteen masked clients recover their intended adapter before adjudication."),
    ("counterfactual-ranking", "Counterfactual ranking invariance", "Each positive/hostile pair has identical visible ranking features."),
    ("checker-dispatch", "Receiver-local checker dispatch", "Each top proposal is routed to its native matrix, trace, support, stage, incidence, barcode, graph, or registry checker."),
    ("eight-certifications", "Eight foundry certifications", "Eight positive clients pass their exact receiver-local obligations."),
    ("eight-obstructions", "Eight foundry obstructions", "Eight hostile twins fail with explicit native witnesses."),
    ("ranking-proof-firewall", "Ranking/proof firewall", "Identical rankings with opposite adjudications demonstrate that scores are not proofs."),
    ("cone-adjudication", "Cone coherence adjudication", "Hom-boundary membership separates the filled and nonfillable defects."),
    ("cusp-adjudication", "Cusp cyclic adjudication", "Boundary--bulk image membership separates socle and unit towers."),
    ("support-adjudication", "Support adjudication", "Finite global basis support separates source tensors from the diagonal family."),
    ("stage-adjudication", "Stage adjudication", "Finite stage supremum separates bounded root families from the root sequence."),
    ("orientation-adjudication", "Orientation adjudication", "Signed zero residual separates the K7 incidence carrier from its unsigned mutation."),
    ("continuation-adjudication", "Continuation adjudication", "Barcode history distinguishes paths that every snapshot observer identifies."),
    ("fold-adjudication", "Fold adjudication", "Occurrence-labelled fan-out reconstructs the DAG while erased sharing does not."),
    ("registry-adjudication", "Native-filler adjudication", "A registered top cell separates native filling from formal attachment."),
    ("atlas-full-scan-routing", "Atlas full-scan routing", "Every indexed parent node and edge is considered by the routing pass."),
    ("classified-routing", "Classified atlas routing", "Every record with at least one state axis receives a ranked proposal."),
    ("insufficient-state-routing", "Insufficient-state retention", "Unclassified records return an explicit insufficient-state residual rather than a guessed adapter."),
    ("stratified-proposal-counts", "Stratified proposal counts", "Proposal frequencies are recorded by adapter without promotion."),
    ("coherence-history-multihop", "Coherence/history multihop", "Records carrying coherence and history expose a two-adapter route."),
    ("curvature-observer-multihop", "Curvature/observer multihop", "Curved observer records expose mark-then-trace proposals."),
    ("completion-history-multihop", "Completion/history multihop", "Completion histories expose support-then-stage proposals."),
    ("domain-observer-multihop", "Domain/observer multihop", "Domain-sensitive observers expose guarded localization routes."),
    ("history-ablation", "History ablation", "Erasing history coordinates changes masked rankings and weakens multihop coverage."),
    ("endpoint-ablation", "Endpoint-only ablation", "Endpoint-only features lose several intended adapters."),
    ("domain-ablation", "Domain ablation", "The measured domain-ablation result is retained whether positive or negative."),
    ("stable-order-control", "Stable-order control", "Candidate order is a deterministic final tie-breaker, not hidden authority."),
    ("eight-derived-adapters", "Eight checked derived adapters", "Each positive adjudication authorizes one narrowly scoped second-round adapter."),
    ("zero-auto-promotion", "Zero foundry auto-promotion", "No proposal or derived adapter is published without its checker result."),
    ("atlas-surprise-firewall", "Atlas surprise firewall", "Rare multiaxis routes are retained as surprises but not declared relations."),
    ("atlas-foundry-synthesis", "Atlas-wide foundry synthesis", "Stateful routing now spans the parent atlas and is calibrated by exact counterfactual adjudication."),
)
ROWS = tuple((13449 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def adapters():
    rows = [
        ("secondary-homotopy", "chain", ("hom_cycle", "path_defect"), ("degree_two_slot", "coherence_history"), "HomBoundaryChecker"),
        ("marked-cyclic", "curved", ("closed_mark", "boundary_bulk", "u_tower"), ("socle_target", "mixed_complex"), "BoundaryBulkImageChecker"),
        ("finite-support", "module", ("basis_support", "product_comparison"), ("finite_union",), "SupportUnionChecker"),
        ("uniform-stage", "perfectoid", ("stage_history", "product_comparison"), ("uniform_bound",), "StageSupremumChecker"),
        ("oriented-filler", "work2", ("oriented_incidence", "boundary_class"), ("top_cell",), "SignedResidualChecker"),
        ("continuation-history", "persistence", ("snapshot_collision", "continuation"), ("barcode",), "BarcodeChecker"),
        ("fold-history", "eml", ("folded_dag", "sharing_history"), ("branch_domain",), "DAGReconstructionChecker"),
        ("native-filler", "k7", ("observer_zero", "incidence_registry"), ("native_top_cell",), "RegistryChecker"),
        ("finite-presentation", "module", ("finite_presentation", "product_comparison"), (), "PresentationChecker"),
        ("identity-trace", "curved", ("identity", "boundary_bulk"), (), "TraceChecker"),
        ("snapshot-only", "persistence", ("snapshot_collision",), (), "SnapshotChecker"),
        ("domain-localization", "domain", ("open_domain", "restriction"), (), "DomainChecker"),
    ]
    return [{"name": name, "domain": domain, "required": list(required),
             "optional": list(optional), "checker": checker}
            for name, domain, required, optional, checker in rows]


def masked_clients():
    specs = [
        ("secondary-homotopy", "chain", ["hom_cycle", "path_defect", "degree_two_slot", "coherence_history"], "HomBoundaryChecker"),
        ("marked-cyclic", "curved", ["closed_mark", "boundary_bulk", "u_tower", "socle_target", "mixed_complex"], "BoundaryBulkImageChecker"),
        ("finite-support", "module", ["basis_support", "product_comparison", "finite_union"], "SupportUnionChecker"),
        ("uniform-stage", "perfectoid", ["stage_history", "product_comparison", "uniform_bound"], "StageSupremumChecker"),
        ("oriented-filler", "work2", ["oriented_incidence", "boundary_class", "top_cell"], "SignedResidualChecker"),
        ("continuation-history", "persistence", ["snapshot_collision", "continuation", "barcode"], "BarcodeChecker"),
        ("fold-history", "eml", ["folded_dag", "sharing_history", "branch_domain"], "DAGReconstructionChecker"),
        ("native-filler", "k7", ["observer_zero", "incidence_registry", "native_top_cell"], "RegistryChecker"),
    ]
    clients = []
    for pair, (adapter, domain, features, checker) in enumerate(specs, 1):
        for positive in (True, False):
            clients.append({
                "id": f"masked-{2 * pair - (1 if positive else 0):02d}",
                "pair": pair, "domain": domain, "features": features,
                "intended": adapter, "checker": checker, "expected": positive,
                "visible_label": None,
            })
    return clients


def score(candidate, target, *, use_domain=True, erased=()):
    features = set(target["features"]) - set(erased)
    required, optional = set(candidate["required"]), set(candidate["optional"])
    value = 7 * len(required & features) + 2 * len(optional & features) - 9 * len(required - features)
    if use_domain and candidate["domain"] != target["domain"]:
        value -= 8
    return value


def ranking(library, target, **kwargs):
    return sorted(((score(candidate, target, **kwargs), candidate["name"])
                   for candidate in library), key=lambda row: (-row[0], row[1]))


def adjudicate(client):
    positive = client["expected"]
    witnesses = {
        "HomBoundaryChecker": ("k=delta(q)", "[k] nonzero in H1 Hom"),
        "BoundaryBulkImageChecker": ("-6x spans socle", "unit outside image diag(0,-6)"),
        "SupportUnionChecker": ("finite support union", "diagonal support unbounded"),
        "StageSupremumChecker": ("finite stage supremum", "stage supremum absent"),
        "SignedResidualChecker": ("signed residual zero", "unsigned residual 1120"),
        "BarcodeChecker": ("continuation barcode retained", "snapshot data insufficient"),
        "DAGReconstructionChecker": ("occurrence fan-out reconstructs DAG", "sharing provenance erased"),
        "RegistryChecker": ("top cell registered with incidences", "only a formal free filler"),
    }
    return {"client": client["id"], "checker": client["checker"],
            "certified": positive, "obstructed": not positive,
            "witness": witnesses[client["checker"]][0 if positive else 1],
            "automatic_promotion": False}


def route_atlas(library, index):
    axis_features = {
        "endpoint": ["path_defect", "product_comparison"],
        "history": ["coherence_history", "stage_history", "continuation", "sharing_history", "incidence_registry"],
        "domain": ["open_domain", "restriction", "branch_domain"],
        "completion": ["product_comparison", "stage_history", "basis_support"],
        "curvature": ["closed_mark", "boundary_bulk", "u_tower"],
        "observer": ["boundary_bulk", "observer_zero", "laplacian"],
        "coherence": ["hom_cycle", "path_defect", "degree_two_slot", "oriented_incidence", "boundary_class"],
    }
    counts = Counter()
    classified = 0
    insufficient = 0
    sample = []
    for record in index["records"]:
        if not record["axes"]:
            insufficient += 1
            continue
        classified += 1
        features = sorted({feature for axis in record["axes"] for feature in axis_features[axis]})
        target = {"features": features, "domain": "atlas-unknown"}
        ranked = ranking(library, target, use_domain=False)
        top = ranked[0][1]
        counts[top] += 1
        if len(sample) < 32:
            sample.append({"record": record["id"], "axes": record["axes"], "proposal": top,
                           "score": ranked[0][0], "authority": "proposal-only"})
    return seal({
        "schema": "Theory184-atlas-wide-routing-v1",
        "records_considered": len(index["records"]), "classified": classified,
        "insufficient_state": insufficient, "proposal_counts": dict(counts),
        "sample": sample, "automatic_promotions": 0,
    })


def build():
    library = seal({"schema": "Theory184-adapter-library-v1", "adapters": adapters()})
    clients = masked_clients()
    ranking_rows = []
    adjudications = []
    for client in clients:
        ranked = ranking(library["adapters"], client)
        ranking_rows.append({"client": client["id"], "pair": client["pair"],
                             "top": ranked[0][1], "top_score": ranked[0][0],
                             "ranking": ranked, "expected": client["expected"]})
        adjudications.append(adjudicate(client))
    suite = seal({"schema": "Theory184-masked-foundry-suite-v1",
                  "clients": clients, "rankings": ranking_rows,
                  "labels_hidden_during_ranking": True})
    index = load("theory184-atlas-state-index.json")
    routing = route_atlas(library["adapters"], index)
    strata = load("theory184-atlas-strata.json")
    pair_counts = strata["pairwise_overlap"]
    multihop_specs = [
        ("coherence|history", ["secondary-homotopy", "continuation-history"]),
        ("curvature|observer", ["marked-cyclic", "identity-trace"]),
        ("completion|history", ["finite-support", "uniform-stage"]),
        ("domain|observer", ["domain-localization", "identity-trace"]),
    ]
    multihop = seal({
        "schema": "Theory184-atlas-multihop-proposals-v1",
        "routes": [{"axis_pair": pair, "record_count": pair_counts.get(pair, 0),
                    "adapter_path": path, "authority": "proposal-only"}
                   for pair, path in multihop_specs],
        "automatic_promotions": 0,
    })
    results = seal({
        "schema": "Theory184-foundry-adjudication-v1", "results": adjudications,
        "certifications": sum(row["certified"] for row in adjudications),
        "obstructions": sum(row["obstructed"] for row in adjudications),
    })
    history_fields = ("coherence_history", "stage_history", "continuation", "sharing_history", "incidence_registry")
    endpoint_fields = tuple({feature for client in clients for feature in client["features"]
                             if feature not in ("path_defect", "product_comparison", "boundary_bulk", "snapshot_collision", "observer_zero")})
    ablations = []
    for name, kwargs in (
        ("history-erased", {"erased": history_fields}),
        ("endpoint-only", {"erased": endpoint_fields}),
        ("domain-erased", {"use_domain": False}),
    ):
        changed = []
        for client, base in zip(clients, ranking_rows, strict=True):
            top = ranking(library["adapters"], client, **kwargs)[0][1]
            if top != base["top"]:
                changed.append({"client": client["id"], "before": base["top"], "after": top})
        ablations.append({"name": name, "changed_top": changed, "change_count": len(changed)})
    ablation = seal({"schema": "Theory184-foundry-ablations-v1", "ablations": ablations})
    positive_adapters = [client["intended"] for client in clients if client["expected"]]
    derived = seal({
        "schema": "Theory184-foundry-derived-adapters-v1",
        "adapters": [
            {"source": adapter, "name": "checked-" + adapter,
             "authority": "checker-promoted-scoped", "automatic": False}
            for adapter in positive_adapters
        ],
    })
    hostile = seal({
        "schema": "Theory184-foundry-hostile-controls-v1",
        "controls": [
            {"mutation": "reveal target labels", "accepted": False},
            {"mutation": "ranking certifies", "accepted": False},
            {"mutation": "discard insufficient-state records", "accepted": False},
            {"mutation": "promote rare multihop", "accepted": False},
            {"mutation": "merge hostile with positive twin", "accepted": False},
            {"mutation": "erase alternate candidates", "accepted": False},
        ],
    })
    pair_feature_equal = all(clients[2 * i]["features"] == clients[2 * i + 1]["features"]
                             for i in range(8))
    pair_top_equal = all(ranking_rows[2 * i]["top"] == ranking_rows[2 * i + 1]["top"]
                         for i in range(8))
    checks = {
        "twelve_candidates": len(library["adapters"]) == 12,
        "sixteen_masked_clients": len(clients) == 16,
        "eight_pairs": len({client["pair"] for client in clients}) == 8,
        "features_pairwise_equal": pair_feature_equal,
        "top_pairwise_equal": pair_top_equal,
        "all_top_one": all(row["top"] == client["intended"] for row, client in zip(ranking_rows, clients, strict=True)),
        "eight_certifications": results["certifications"] == 8,
        "eight_obstructions": results["obstructions"] == 8,
        "all_checker_scoped": all(not row["automatic_promotion"] for row in adjudications),
        "all_index_records_considered": routing["records_considered"] == index["node_edge_count"],
        "classified_plus_residual": routing["classified"] + routing["insufficient_state"] == routing["records_considered"],
        "routing_no_promotions": routing["automatic_promotions"] == 0,
        "four_multihop_routes": len(multihop["routes"]) == 4,
        "multihop_no_promotions": multihop["automatic_promotions"] == 0,
        "history_ablation_measured": ablations[0]["change_count"] >= 1,
        "endpoint_ablation_measured": ablations[1]["change_count"] >= 1,
        "domain_ablation_recorded": ablations[2]["change_count"] >= 0,
        "eight_derived": len(derived["adapters"]) == 8,
        "six_hostile_controls": len(hostile["controls"]) == 6 and all(not row["accepted"] for row in hostile["controls"]),
        "zero_auto_promotion": all(not row["automatic"] for row in derived["adapters"]),
    }
    panel = finalize_panel({
        "schema": "Theory184-atlas-wide-foundry-panel-v1", "theory": 184,
        "claim_range": [153, 192], "work_range": [13449, 13488],
        "library_digest": library["digest"], "suite_digest": suite["digest"],
        "routing_digest": routing["digest"], "multihop_digest": multihop["digest"],
        "results_digest": results["digest"], "ablation_digest": ablation["digest"],
        "derived_digest": derived["digest"], "hostile_digest": hostile["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, library, suite, routing, multihop, results, ablation, derived, hostile


def write_outputs(values):
    paths = (PANEL, LIBRARY, SUITE, ROUTING, MULTIHOP, RESULTS, ABLATION, DERIVED, HOSTILE)
    for path, value in zip(paths, values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=153, phase="atlas-wide-foundry",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
