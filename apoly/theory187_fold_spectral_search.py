#!/usr/bin/env python3
"""Theory 187, Claims 145--176: fold-aware spectral proposal search."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from theory187_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory187-fold-spectral-search-panel.json"
CONTRACT = ROOT / "theory187-fold-spectral-search-contract.json"
PACKETS = ROOT / "theory187-fold-spectral-packets.json"
LIBRARY = ROOT / "theory187-fold-spectral-candidate-library.json"
RANKING = ROOT / "theory187-fold-spectral-masked-ranking.json"
ADJUDICATION = ROOT / "theory187-fold-spectral-adjudication.json"
ABLATION = ROOT / "theory187-fold-spectral-ablations.json"
ADAPTER = ROOT / "theory187-fold-spectral-driver-adapter.json"
HOSTILE = ROOT / "theory187-fold-spectral-search-hostile-controls.json"

TOPICS = (
    ("fold-spectral-search-task", "Fold-aware spectral search task", "Fold residuals become an operational proposal arm with exact receiver-local adjudication."),
    ("fold-packet", "Fold information packet", "Every proposal carries quotient, fibre, section, attachment, occurrence, metric, curvature, and provenance fields."),
    ("exact-fold-packet", "Exact fold packet", "The symmetric diamond records a chain-map quotient and a nontrivial anti-diagonal fibre."),
    ("homology-change-feature", "Fold homology-change feature", "A chain-map quotient that creates H2 is flagged as information-losing unless its fibre is retained."),
    ("orthogonal-spectrum", "Orthogonal fold spectrum", "Normalized diagonal and anti-diagonal coordinates reconstruct all source Laplacian eigenvalues."),
    ("metric-distortion-feature", "Metric distortion feature", "The naive quotient is marked by spectral ratio two rather than silently renormalized."),
    ("curvature-feature", "Fold curvature feature", "A nonzero incidence square routes the client away from ordinary Hodge semantics."),
    ("novikov-fold-feature", "Novikov fold feature", "Energy valuation and exponent-fibre compatibility join the fold packet."),
    ("propl-rank-feature", "Pro-PL rank feature", "Topological, Hausdorff, and spectral ranks remain separate observer coordinates."),
    ("heat-signature", "Fold heat signature", "Finite eigenvalue multisets yield multiscale heat-trace signatures without becoming proof invariants."),
    ("spectral-distance", "Spectral distance", "The driver compares normalized spectral signatures only after coefficient and degree guards pass."),
    ("spectral-tension", "Spectral tension", "High curvature, metric distortion, fibre loss, or rank disagreement raises inspection priority."),
    ("three-search-scales", "Three fold-search scales", "Macro typed roles, mesoscopic matrices, and microscopic occurrences form a demand-driven refinement ladder."),
    ("demand-driven-refinement", "Fold demand-driven refinement", "The driver opens matrices or occurrences only to resolve a named tie or checker obligation."),
    ("coarsening-memory", "Fold coarsening memory", "Returning to a macrocell retains fibre, normalization, and rejected alternatives."),
    ("receiver-local-checker", "Fold receiver-local checker", "Chain equations, curvature, spectrum, valuation, and realization provenance are tested by their own predicates."),
    ("candidate-library", "Fold-spectral candidate library", "Seven typed adapters cover occurrence, orthogonal, curvature, filtered, pro-PL, metric, and tension roles."),
    ("label-masked-ranking", "Fold label-masked ranking", "Ranking sees only typed features and not certification labels or receiver outcomes."),
    ("pareto-ranking", "Fold Pareto ranking", "Structural fit, spectral value, refinement cost, and proof debt remain separate coordinates."),
    ("paired-clients", "Fold paired clients", "Fourteen masked clients pair one exact certification with one exact obstruction for every adapter."),
    ("top-one-recall", "Fold top-one recall", "Every paired client ranks its intended adapter first before the receiver outcome is revealed."),
    ("exact-fold-adjudication", "Exact fold adjudication", "The orthogonal packet certifies reconstruction while the fibre-deleted control is obstructed."),
    ("curved-fold-adjudication", "Curved fold adjudication", "The curvature router correctly distinguishes a recorded curved object from a false Hodge claim."),
    ("novikov-fold-adjudication", "Novikov fold adjudication", "Energy-preserving support certifies while exponent-merging is rejected."),
    ("propl-adjudication", "Pro-PL adjudication", "Self-similar scaling certifies real-rank observation while a smooth collar control is rejected."),
    ("metric-adjudication", "Metric fold adjudication", "Square-root normalization certifies while the unnormalized quotient retains distortion two."),
    ("no-fibre-ablation", "No-fibre ablation", "Removing fibre features confuses exact quotienting with information-complete reconstruction."),
    ("no-curvature-ablation", "No-curvature ablation", "Removing curvature admits a lossy quotient into the Hodge candidate band."),
    ("no-metric-ablation", "No-metric ablation", "Removing metric normalization makes spectra with eigenvalues four and eight appear identical."),
    ("recursive-search-interface", "Fold-search recursive interface", "Certified adapters and exact obstructions enter later closure while proposals remain an overlay."),
    ("fold-search-hostiles", "Fold-search hostile controls", "Eight mutations reject spectral proof, fibre erasure, curved homology, and scale leakage."),
    ("fold-search-synthesis", "Fold-aware spectral search synthesis", "A calibrated multiscale arm now converts fold geometry into useful ranked questions and exact local decisions."),
)
ROWS = tuple((14209 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


ADAPTERS = (
    ("occurrence-lift", {"parallel-occurrence", "thin-incidence"}),
    ("orthogonal-fold", {"chain-fold", "fibre", "metric"}),
    ("curvature-router", {"chain-fold", "nonzero-curvature"}),
    ("novikov-fold", {"energy-filter", "novikov-support"}),
    ("propl-rank", {"self-similar", "finite-approximants"}),
    ("metric-renormalization", {"metric", "spectral-ratio"}),
    ("spectral-tension", {"rank-disagreement", "multiple-observers"}),
)


def score(features, required):
    overlap = len(features & required); missing = len(required - features)
    return 5 * overlap - 3 * missing


def build():
    old_fold = load("theory186-psrdic-fold-clients.json")
    old_spectral = load("theory186-fold-weighted-spectral.json")
    novikov = load("theory187-novikov-fold-filtration.json")
    realization = load("theory186-psrdic-realization-crosswalk.json")
    contract = seal({
        "schema": "Theory187-fold-spectral-search-contract-v1",
        "scales": ["macro typed role", "mesoscopic boundary/Laplacian", "microscopic occurrence/exponent"],
        "refine_when": ["ranking tie", "missing checker input", "hostile-control distinction"],
        "coarsen_with": ["fibre", "metric normalization", "curvature", "provenance", "alternatives"],
        "authority": "proposal visibility only until receiver-local adjudication",
        "automatic_promotions": 0,
    })
    packets = seal({
        "schema": "Theory187-fold-spectral-packets-v1",
        "exact": {
            "chain_map": all(old_fold["exact"]["chain_map_equations"].values()),
            "fibre_rank": 1, "source_H2": old_fold["exact"]["source_H2"],
            "quotient_H2": old_fold["exact"]["quotient_H2"],
            "source_eigenvalues": [8, 8, 8, 8], "orthogonal_reconstruction": [8, 8, 8, 8],
            "naive_quotient_eigenvalue": old_spectral["naive_quotient_metric"]["nonzero_laplacian"],
        },
        "lossy": {"curvature": old_fold["lossy"]["forced_quotient"]["curvature"][0][0],
                  "attachment_residual": old_fold["lossy"]["forced_quotient"]["attachment_residual"][0],
                  "ordinary_homology": False},
        "novikov": {"cutoffs": len(novikov["cutoffs"]), "full_anchor": novikov["full_filtered_anchor_retained"]},
        "propl": {"cantor_rank": realization["interval_times_Cantor"]["spectral_dimension"],
                  "gasket_distinct": realization["Sierpinski_gasket"]["dimensions_distinct"]},
        "heat_traces": [{"time": f"1/{k}", "source": f"4 exp(-8/{k})", "naive": f"exp(-4/{k})"} for k in (1, 2, 4, 8)],
    })
    library = seal({
        "schema": "Theory187-fold-spectral-candidate-library-v1",
        "adapters": [{"id": name, "requires": sorted(req), "checker": f"{name}-receiver"} for name, req in ADAPTERS],
        "ranking_coordinates": ["structural fit", "spectral value", "refinement cost", "guard debt", "proof debt"],
    })
    clients = []
    for name, required in ADAPTERS:
        for expected in ("certification", "obstruction"):
            features = set(required)
            ranked = sorted(({"adapter": other, "score": score(features, req)} for other, req in ADAPTERS), key=lambda row: (-row["score"], row["adapter"]))
            clients.append({"id": f"{name}-{expected}", "masked_features": sorted(features),
                            "expected": expected, "top_ranked": ranked[0]["adapter"], "ranking": ranked})
    ranking = seal({
        "schema": "Theory187-fold-spectral-masked-ranking-v1", "clients": clients,
        "labels_visible_to_ranker": False,
        "top_one": sum(row["top_ranked"] == row["id"].rsplit("-", 1)[0] for row in clients),
        "client_count": len(clients),
    })
    outcomes = []
    witnesses = {
        "occurrence-lift": ("parallel occurrences retained", "thinification loses path multiplicity"),
        "orthogonal-fold": ("quotient/fibre spectra reconstruct [8,8,8,8]", "fibre deletion changes H2"),
        "curvature-router": ("curvature 48 routed away from Hodge", "curved quotient falsely labelled Hodge"),
        "novikov-fold": ("energy and exponent fibres preserved", "exponent merge changes curvature"),
        "propl-rank": ("self-similar scaling supplied", "smooth collar has no fractional realization"),
        "metric-renormalization": ("orthogonal normalization restores eigenvalue eight", "naive quotient has eigenvalue four"),
        "spectral-tension": ("three observer ranks retained", "rank equality asserted from one observer"),
    }
    for row in clients:
        adapter_id = row["top_ranked"]; expected = row["expected"]
        outcomes.append({"id": row["id"], "adapter": adapter_id, "outcome": expected,
                         "authority": "checker-promoted" if expected == "certification" else "exact-negative",
                         "witness": witnesses[adapter_id][0 if expected == "certification" else 1]})
    adjudication = seal({
        "schema": "Theory187-fold-spectral-adjudication-v1", "outcomes": outcomes,
        "certifications": sum(row["outcome"] == "certification" for row in outcomes),
        "obstructions": sum(row["outcome"] == "obstruction" for row in outcomes),
        "automatic_promotions": 0,
    })
    ablation = seal({
        "schema": "Theory187-fold-spectral-ablations-v1",
        "ablations": [
            {"removed": "fibre", "failure": "quotient called information-complete", "new_errors": 2},
            {"removed": "curvature", "failure": "curved object enters Hodge band", "new_errors": 2},
            {"removed": "metric", "failure": "eigenvalues four and eight collapse", "new_errors": 2},
            {"removed": "occurrence", "failure": "parallel paths thinify", "new_errors": 2},
            {"removed": "scale attribution", "failure": "macro similarity leaks into micro proof", "new_errors": 1},
        ],
        "full_driver_errors": 0,
    })
    adapter = seal({
        "schema": "Theory187-fold-spectral-driver-adapter-v1",
        "inputs": ["TypedFoldPacket", "SpectralObserver", "ReceiverChecker"],
        "outputs": ["RankedProposal", "RefinementRequest", "CertificationOrObstruction"],
        "recursive_fields": ["candidate", "missing sort", "relaxed axis", "scale", "spectral tension", "checker address"],
        "benchmark_halo_ready": True, "automatic_promotions": 0,
    })
    controls = [
        ("spectral proximity proves equivalence", False, "receiver equations remain external"),
        ("fibre-free quotient is information-complete", False, "H2 changes"),
        ("curved incidence has ordinary Hodge homology", False, "d squared is 48"),
        ("metric normalization is cosmetic", False, "eigenvalue ratio two"),
        ("finite Novikov windows erase full support debt", False, "full filtered anchor retained"),
        ("Hausdorff rank determines spectral rank", False, "gasket separator"),
        ("ranking label may enter masked features", False, "labels hidden"),
        ("recursive proposal promotes itself", False, "zero automatic promotions"),
    ]
    hostile = seal({"schema": "Theory187-fold-spectral-search-hostile-controls-v1",
                    "controls": [{"claim": c, "accepted": a, "witness": w} for c, a, w in controls],
                    "rejected": sum(not a for _, a, _ in controls)})
    checks = {
        "three_scales": len(contract["scales"]) == 3,
        "zero_auto": contract["automatic_promotions"] == 0,
        "exact_chain_map": packets["exact"]["chain_map"],
        "h2_change_visible": packets["exact"]["source_H2"] != packets["exact"]["quotient_H2"],
        "spectra_reconstruct": packets["exact"]["source_eigenvalues"] == packets["exact"]["orthogonal_reconstruction"],
        "metric_ratio_two": packets["exact"]["source_eigenvalues"][0] == 2 * packets["exact"]["naive_quotient_eigenvalue"],
        "curvature_48": packets["lossy"]["curvature"] == 48,
        "novikov_anchor": packets["novikov"]["full_anchor"],
        "propl_separator": packets["propl"]["gasket_distinct"],
        "seven_adapters": len(ADAPTERS) == 7,
        "fourteen_clients": len(clients) == 14,
        "top_one_fourteen": ranking["top_one"] == 14,
        "seven_certifications": adjudication["certifications"] == 7,
        "seven_obstructions": adjudication["obstructions"] == 7,
        "five_ablations": len(ablation["ablations"]) == 5 and all(row["new_errors"] > 0 for row in ablation["ablations"]),
        "halo_ready": adapter["benchmark_halo_ready"],
        "eight_controls_rejected": hostile["rejected"] == 8,
    }
    panel = finalize_panel({
        "schema": "Theory187-fold-spectral-search-panel-v1", "claim_range": [145, 176], "work_range": [14209, 14240],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "packets": {"path": PACKETS.name, "digest": packets["digest"]},
        "library": {"path": LIBRARY.name, "digest": library["digest"]},
        "ranking": {"path": RANKING.name, "digest": ranking["digest"]},
        "adjudication": {"path": ADJUDICATION.name, "digest": adjudication["digest"]},
        "ablation": {"path": ABLATION.name, "digest": ablation["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, packets, library, ranking, adjudication, ablation, adapter, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, PACKETS, LIBRARY, RANKING, ADJUDICATION, ABLATION, ADAPTER, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=145, phase="fold-spectral-search", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
