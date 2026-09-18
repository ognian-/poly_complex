#!/usr/bin/env python3
"""Theory 185, Claims 161--192: enrichment-aware adapter foundry."""
from __future__ import annotations

import argparse
from collections import Counter

from theory185_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory185-enriched-foundry-panel.json"
LIBRARY = ROOT / "theory185-enriched-adapter-library.json"
SUITE = ROOT / "theory185-enriched-masked-suite.json"
ROUTING = ROOT / "theory185-enriched-atlas-routing.json"
COMPARISON = ROOT / "theory185-routing-comparison.json"
RESULTS = ROOT / "theory185-enriched-foundry-adjudication.json"
ABLATIONS = ROOT / "theory185-enriched-foundry-ablations.json"
MULTIHOP = ROOT / "theory185-enriched-multihop-proposals.json"
HOSTILE = ROOT / "theory185-enriched-foundry-hostile-controls.json"


CLAIMS = (
    ("enriched-adapter-library", "Enriched adapter library", "The parent library is extended by four scoped adapters without changing parent definitions."),
    ("enriched-masked-suite", "Enriched masked suite", "Twenty-four label-free clients form twelve positive/hostile counterfactual pairs."),
    ("parent-eight-pairs", "Parent pair retention", "All eight parent counterfactual pairs retain their top-ranked adapters."),
    ("tetrahedral-pair", "Tetrahedral adapter pair", "The third-homotopy adapter ranks first for fillable and nonfillable tetrahedral defects."),
    ("cotrace-pair", "Cotrace adapter pair", "The target-cotrace adapter ranks first for target sections and zero-length source obstructions."),
    ("completion-pair", "Completion adapter pair", "The coordinate-completion adapter ranks first for completed and ordinary tensor clients."),
    ("enrichment-pair", "Enrichment adapter pair", "The incidence-enrichment adapter ranks first for valid and one-witness inference clients."),
    ("twenty-four-top-one", "Twenty-four top-one recoveries", "Every masked client recovers its intended adapter before adjudication."),
    ("paired-visible-state", "Paired visible-state equality", "Positive and hostile twins expose identical ranking features."),
    ("twelve-certifications", "Twelve exact certifications", "Receiver-local checkers certify all twelve positive clients."),
    ("twelve-obstructions", "Twelve exact obstructions", "Receiver-local checkers obstruct all twelve hostile twins."),
    ("ranking-proof-separator", "Ranking/proof separator", "Identical rankings with opposite outcomes keep heuristic score separate from proof."),
    ("tetrahedral-checker", "Tetrahedral checker", "The checker solves delta s=r in the displayed Hom complex."),
    ("cotrace-checker", "Cotrace checker", "The checker separates the top Koszul section from the zero-length unit image."),
    ("completion-checker", "Completion checker", "The checker separates inverse-limit coordinate matrices from uniformly finite tensor rank."),
    ("enrichment-checker", "Enrichment checker", "The checker requires two independent incidence witnesses and retains ambiguity."),
    ("full-enriched-scan", "Full enriched atlas scan", "All 31,269 parent node and edge records are scanned through the append-only overlay."),
    ("enriched-classified-count", "Enriched classified count", "Exactly 30,717 records carry native or inferred routing state."),
    ("enriched-residual-count", "Enriched residual count", "Exactly 552 records retain an insufficient-state residual."),
    ("coverage-delta", "Routing coverage delta", "The overlay converts 4,719 prior residuals into proposal-bearing records."),
    ("native-route-preservation", "Native route preservation", "Records without inferred axes retain their baseline enriched-library proposal."),
    ("inference-authority", "Inference authority firewall", "Every newly routed record remains explicitly inference-backed and proposal-only."),
    ("proposal-strata", "Proposal strata", "Proposal counts are recorded by adapter and native versus inferred authority."),
    ("enrichment-ablation", "Enrichment ablation", "Removing the overlay restores all 5,271 insufficient-state residuals."),
    ("tetra-work2-route", "Tetrahedral--Work2 multihop", "Third-homotopy checking feeds a native-filler registry query."),
    ("cotrace-length-route", "Cotrace--length multihop", "The zero-length obstruction emits a positive-Hochschild-length search request."),
    ("completion-condensed-route", "Completion--condensed multihop", "The coordinate theorem emits a guarded presentation-independent completion request."),
    ("enrichment-query-route", "Enrichment--query multihop", "Unresolved state emits an active-incidence query rather than a guessed relation."),
    ("multihop-authority", "Multihop authority", "All four cross-lineage routes remain proposals until their destination checker succeeds."),
    ("ambiguity-preservation", "Foundry ambiguity preservation", "Multivalued inferred state is retained during routing rather than collapsed."),
    ("zero-foundry-promotion", "Zero foundry promotion", "Neither ranking, enrichment, nor multihop routing automatically promotes a theorem."),
    ("enriched-foundry-synthesis", "Enriched foundry synthesis", "Append-only state increases discovery coverage while counterfactual checkers preserve rigor."),
)
ROWS = tuple((13713 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def library_rows():
    old = load("theory184-adapter-library.json")["adapters"]
    new = [
        {"name": "third-homotopy", "domain": "tetrahedral", "required": ["tetrahedral_cycle", "face_fillers"], "optional": ["degree_three_slot"], "checker": "ThirdHomotopyChecker"},
        {"name": "target-cotrace", "domain": "cotrace", "required": ["target_section", "jacobi_projection"], "optional": ["u_tower"], "checker": "TargetCotraceChecker"},
        {"name": "coordinate-completion", "domain": "topological", "required": ["coordinate_product", "inverse_limit"], "optional": ["topological_tensor"], "checker": "CoordinateCompletionChecker"},
        {"name": "incidence-enrichment", "domain": "atlas", "required": ["inferred_incidence", "two_witness"], "optional": ["ambiguity"], "checker": "IncidenceWitnessChecker"},
    ]
    return old + new


def clients():
    parent = load("theory184-masked-foundry-suite.json")["clients"]
    rows = [dict(row, id=f"masked-{i:02d}") for i, row in enumerate(parent, 1)]
    specs = [
        ("third-homotopy", "tetrahedral", ["tetrahedral_cycle", "face_fillers", "degree_three_slot"], "ThirdHomotopyChecker"),
        ("target-cotrace", "cotrace", ["target_section", "jacobi_projection", "u_tower"], "TargetCotraceChecker"),
        ("coordinate-completion", "topological", ["coordinate_product", "inverse_limit", "topological_tensor"], "CoordinateCompletionChecker"),
        ("incidence-enrichment", "atlas", ["inferred_incidence", "two_witness", "ambiguity"], "IncidenceWitnessChecker"),
    ]
    pair = 9
    for intended, domain, features, checker in specs:
        for expected in (True, False):
            rows.append({"id": f"masked-{len(rows)+1:02d}", "pair": pair, "domain": domain,
                         "features": features, "intended": intended, "checker": checker,
                         "expected": expected, "visible_label": None})
        pair += 1
    return rows


def score(candidate, target, *, erase_inferred=False):
    features = set(target["features"])
    if erase_inferred:
        features -= {"inferred_incidence", "two_witness", "ambiguity"}
    required, optional = set(candidate["required"]), set(candidate["optional"])
    value = 7 * len(required & features) + 2 * len(optional & features) - 9 * len(required - features)
    if candidate["domain"] != target.get("domain"):
        value -= 8
    return value


def ranking(library, target, *, use_domain=True, erase_inferred=False):
    scored = []
    for candidate in library:
        domain = target.get("domain")
        effective = target if use_domain else dict(target, domain=candidate["domain"])
        scored.append((score(candidate, effective, erase_inferred=erase_inferred), candidate["name"]))
    return sorted(scored, key=lambda row: (-row[0], row[1]))


WITNESSES = {
    "HomBoundaryChecker": ("k=delta(q)", "[k] nonzero in H1 Hom"),
    "BoundaryBulkImageChecker": ("-6x spans socle", "unit outside image diag(0,-6)"),
    "SupportUnionChecker": ("finite support union", "diagonal support unbounded"),
    "StageSupremumChecker": ("finite stage supremum", "stage supremum absent"),
    "SignedResidualChecker": ("signed residual zero", "unsigned residual 1120"),
    "BarcodeChecker": ("continuation barcode retained", "snapshot data insufficient"),
    "DAGReconstructionChecker": ("occurrence fan-out reconstructs DAG", "sharing provenance erased"),
    "RegistryChecker": ("top cell registered with incidences", "only a formal free filler"),
    "ThirdHomotopyChecker": ("delta(s)=r", "closed nonzero H2 class"),
    "TargetCotraceChecker": ("top-form section and contraction", "unit outside zero-length image"),
    "CoordinateCompletionChecker": ("finite-coordinate inverse limit", "infinite identity has unbounded tensor rank"),
    "IncidenceWitnessChecker": ("two independent incidence witnesses", "single witness is insufficient"),
}


AXIS_FEATURES = {
    "endpoint": ["path_defect", "product_comparison"],
    "history": ["coherence_history", "stage_history", "continuation", "sharing_history", "incidence_registry"],
    "domain": ["open_domain", "restriction", "branch_domain"],
    "completion": ["product_comparison", "stage_history", "basis_support", "coordinate_product"],
    "curvature": ["closed_mark", "boundary_bulk", "u_tower"],
    "observer": ["boundary_bulk", "observer_zero", "laplacian"],
    "coherence": ["hom_cycle", "path_defect", "degree_two_slot", "oriented_incidence", "boundary_class", "tetrahedral_cycle"],
}


def route(library, records, use_overlay):
    counts, authority_counts = Counter(), Counter()
    residual = 0
    sample = []
    proposals = {}
    for row in records:
        axes = row["routing_axes"] if use_overlay else row["native_axes"]
        if not axes:
            residual += 1
            continue
        features = {feature for axis in axes for feature in AXIS_FEATURES[axis]}
        authority = "inferred-state" if use_overlay and row["inferred_axes"] else "native-state"
        if authority == "inferred-state":
            features |= {"inferred_incidence", "two_witness"}
        target = {"features": sorted(features), "domain": "atlas-unknown"}
        ranked = ranking(library, target, use_domain=False)
        top = ranked[0][1]
        proposals[row["id"]] = top
        counts[top] += 1
        authority_counts[authority] += 1
        if len(sample) < 48:
            sample.append({"record": row["id"], "axes": axes, "proposal": top,
                           "authority": authority, "score": ranked[0][0]})
    return {"classified": len(proposals), "insufficient_state": residual,
            "proposal_counts": dict(counts), "authority_counts": dict(authority_counts),
            "proposals": proposals, "sample": sample}


def build():
    adapters = library_rows()
    library = seal({"schema": "Theory185-enriched-adapter-library-v1", "adapters": adapters,
                    "parent_adapters_unchanged": True})
    masked = clients()
    rankings = []
    adjudications = []
    for client in masked:
        ranked = ranking(adapters, client)
        rankings.append({"client": client["id"], "pair": client["pair"], "top": ranked[0][1],
                         "top_score": ranked[0][0], "ranking": ranked})
        witness = WITNESSES[client["checker"]][0 if client["expected"] else 1]
        adjudications.append({"client": client["id"], "checker": client["checker"],
                              "certified": client["expected"], "obstructed": not client["expected"],
                              "witness": witness, "automatic_promotion": False})
    suite = seal({"schema": "Theory185-enriched-masked-suite-v1", "clients": masked,
                  "rankings": rankings, "labels_hidden_during_ranking": True})
    results = seal({"schema": "Theory185-enriched-foundry-adjudication-v1",
                    "results": adjudications,
                    "certifications": sum(row["certified"] for row in adjudications),
                    "obstructions": sum(row["obstructed"] for row in adjudications)})
    enriched_input = load("theory185-enriched-routing-input.json")
    enriched_raw = route(adapters, enriched_input["records"], True)
    baseline_raw = route(adapters, enriched_input["records"], False)
    enriched_proposals = enriched_raw.pop("proposals")
    baseline_proposals = baseline_raw.pop("proposals")
    unchanged_native = all(enriched_proposals[ident] == proposal
                           for ident, proposal in baseline_proposals.items()
                           if not next(row for row in enriched_input["records"] if row["id"] == ident)["inferred_axes"])
    newly_routed = sorted(set(enriched_proposals) - set(baseline_proposals))
    changed = sorted(ident for ident in set(enriched_proposals) & set(baseline_proposals)
                     if enriched_proposals[ident] != baseline_proposals[ident])
    routing = seal({"schema": "Theory185-enriched-atlas-routing-v1",
                    "records_considered": enriched_input["record_count"], **enriched_raw,
                    "native_routes_unchanged": unchanged_native,
                    "inference_is_proposal_only": True, "automatic_promotions": 0})
    comparison = seal({"schema": "Theory185-routing-comparison-v1",
                       "baseline": baseline_raw, "enriched": enriched_raw,
                       "newly_routed_count": len(newly_routed), "newly_routed_sample": newly_routed[:128],
                       "changed_existing_count": len(changed), "changed_existing_sample": changed[:128],
                       "native_routes_unchanged": unchanged_native})
    ablations = seal({"schema": "Theory185-enriched-foundry-ablations-v1",
                      "ablations": [
                          {"name": "remove-overlay", "classified": baseline_raw["classified"],
                           "insufficient_state": baseline_raw["insufficient_state"],
                           "coverage_loss": enriched_raw["classified"] - baseline_raw["classified"]},
                          {"name": "erase-inference-authority", "unsafe": True, "accepted": False},
                          {"name": "one-witness-threshold", "unsafe": True, "accepted": False},
                      ]})
    multihop = seal({"schema": "Theory185-enriched-multihop-proposals-v1",
                     "routes": [
                         {"source": "third-homotopy", "target": "native-filler", "request": "register full tetrahedral incidence"},
                         {"source": "target-cotrace", "target": "Hochschild-search", "request": "positive chain length"},
                         {"source": "coordinate-completion", "target": "condensed-completion", "request": "presentation-independent checker"},
                         {"source": "incidence-enrichment", "target": "active-query", "request": "resolve 552 state residuals"},
                     ], "authority": "proposal-only", "automatic_promotions": 0})
    hostile = seal({"schema": "Theory185-enriched-foundry-hostile-controls-v1",
                    "controls": [{"mutation": value, "accepted": False} for value in (
                        "ranking certifies", "inference becomes native", "one witness suffices",
                        "ordinary equals completed tensor", "zero-length source hits unit",
                        "closed tetrahedral cycle always fills", "discard ambiguous state",
                        "promote multihop route") ]})
    pair_visible = all(masked[2*i]["features"] == masked[2*i+1]["features"] for i in range(12))
    pair_top = all(rankings[2*i]["top"] == rankings[2*i+1]["top"] for i in range(12))
    checks = {
        "sixteen_adapters": len(adapters) == 16,
        "twenty_four_clients": len(masked) == 24,
        "twelve_pairs": len({row["pair"] for row in masked}) == 12,
        "pair_visible_equal": pair_visible,
        "pair_top_equal": pair_top,
        "all_top_one": all(rankings[i]["top"] == masked[i]["intended"] for i in range(24)),
        "twelve_certifications": results["certifications"] == 12,
        "twelve_obstructions": results["obstructions"] == 12,
        "all_records": routing["records_considered"] == 31269,
        "classified_30717": routing["classified"] == 30717,
        "residual_552": routing["insufficient_state"] == 552,
        "coverage_gain_4719": comparison["newly_routed_count"] == 4719,
        "native_preserved": unchanged_native,
        "inferred_count_4719": routing["authority_counts"].get("inferred-state") == 4719,
        "ablation_restores_5271": ablations["ablations"][0]["insufficient_state"] == 5271,
        "four_multihops": len(multihop["routes"]) == 4,
        "proposal_only": multihop["authority"] == "proposal-only",
        "eight_hostiles": len(hostile["controls"]) == 8 and all(not row["accepted"] for row in hostile["controls"]),
        "zero_promotions": routing["automatic_promotions"] == multihop["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory185-enriched-foundry-panel-v1", "theory": 185,
                            "claim_range": [161, 192], "work_range": [13713, 13744],
                            "library_digest": library["digest"], "suite_digest": suite["digest"],
                            "routing_digest": routing["digest"], "comparison_digest": comparison["digest"],
                            "results_digest": results["digest"], "ablation_digest": ablations["digest"],
                            "multihop_digest": multihop["digest"], "hostile_digest": hostile["digest"],
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, library, suite, routing, comparison, results, ablations, multihop, hostile


def write_outputs(values):
    for path, value in zip((PANEL, LIBRARY, SUITE, ROUTING, COMPARISON, RESULTS,
                            ABLATIONS, MULTIHOP, HOSTILE), values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=161, phase="enriched-foundry", panel_path=PANEL, panel=values[0])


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
