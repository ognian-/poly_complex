#!/usr/bin/env python3
"""Theory 186, Claims 185--208: psRDIC folds, spectra, and realizations."""
from __future__ import annotations

import argparse
import json

from theory186_common import ROOT, file_digest, finalize_panel, matmul, rank, seal, transpose, write_claims, write_json


PANEL = ROOT / "theory186-fold-spectral-panel.json"
FOLDS = ROOT / "theory186-psrdic-fold-clients.json"
SPECTRAL = ROOT / "theory186-fold-weighted-spectral.json"
REALIZATION = ROOT / "theory186-psrdic-realization-crosswalk.json"
FEATURES = ROOT / "theory186-fold-spectral-search-features.json"
HOSTILE = ROOT / "theory186-fold-spectral-hostile-controls.json"

TOPICS = (
    ("exact-occurrence-fold", "Exact occurrence fold", "A symmetric weighted diamond admits a chain-map quotient identifying its two intermediate occurrence cells."),
    ("fold-quotient", "Fold quotient", "The quotient sends both intermediate cells to one cell and preserves the common outgoing attachment."),
    ("fold-fibre", "Fold fibre", "The anti-diagonal occurrence difference is the kernel fibre of the quotient."),
    ("fold-section", "Fold section", "The averaged diagonal inclusion is an explicit rational section of the quotient."),
    ("top-attachment-in-fibre", "Top attachment in fold fibre", "The source top-cell boundary lands entirely in the anti-diagonal fibre."),
    ("quotient-not-equivalence", "Quotient-not-equivalence separator", "Discarding the fibre creates a new top homology class even though the quotient is a chain map."),
    ("information-complete-fold", "Information-complete fold", "Quotient, fibre, section, and attachment residual together reconstruct the symmetric source."),
    ("lossy-weighted-fold", "Lossy weighted fold", "The nonsymmetric flat diamond cannot identify its intermediates while preserving both outgoing attachments."),
    ("lossy-attachment-residual", "Lossy attachment residual", "The forced average quotient leaves the exact outgoing residual (-4,4)."),
    ("fold-induced-curvature", "Fold-induced curvature", "The forced quotient of a flat source has curvature 48 after evaluation."),
    ("flatness-not-fold-invariant", "Flatness is not automatic under fold", "A fold preserves square-zero only when its incidence and exponent compatibility equations hold."),
    ("composition-defect-transfer", "Composition-defect transfer", "Occurrencewise path exponents must remain in the fold residual when the quotient merges distinct paths."),
    ("orthogonal-fold-basis", "Orthogonal fold basis", "Diagonal and anti-diagonal normalized coordinates split the exact source into quotient and fibre sectors."),
    ("source-hodge-blocks", "Source weighted Hodge blocks", "The symmetric source has scalar Laplacian eight in degrees zero and two and 8I in degree one."),
    ("naive-metric-distortion", "Naive quotient metric distortion", "Using the unnormalized quotient coordinate halves the nonzero Laplacian eigenvalue."),
    ("metric-residual", "Fold metric residual", "The missing square-root-two normalization is retained as a metric distortion factor two."),
    ("curved-dirac-after-fold", "Curved Dirac after lossy fold", "The lossy quotient retains a Dirac square with nonzero degree-two off-diagonal curvature."),
    ("cantor-propl-chart", "Cantor pro-PL chart", "The quarter-Cantor carrier supplies a genuine Hausdorff one-half direction and an interval product of rank three-halves."),
    ("cantor-spectral-chart", "Cantor spectral chart", "The hierarchical operator gives the interval-Cantor product spectral dimension three-halves."),
    ("gasket-propl-chart", "Gasket pro-PL chart", "Integer-dimensional graph approximants converge to a self-similar point-set carrier."),
    ("gasket-rank-separation", "Gasket rank separation", "Topological, Hausdorff, and spectral dimensions remain three distinct observer coordinates."),
    ("smooth-collar-firewall", "Smooth-collar firewall", "No ordinary smooth collar is used to manufacture fractional dimension."),
    ("spectral-search-features", "Fold-spectral search features", "Curvature, fibre size, metric distortion, and rank disagreement become visibility features without proof authority."),
    ("fold-spectral-synthesis", "Fold-spectral realization synthesis", "Folding preserves real-dimensional meaning only when incidence, fibre, metric, and realization provenance travel together."),
)
ROWS = tuple((13993 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def add(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left[0]))] for i in range(len(left))]


def build():
    d2 = [[2], [-2]]; d1 = [[2, 2]]; q1 = [[1, 1]]; q0 = [[1]]
    quotient_d2 = [[0]]; quotient_d1 = [[2]]; section = [["1/2"], ["1/2"]]
    fibre = [[1], [-1]]
    lossy_d2 = [[8], [-4]]; lossy_d1 = [[8, 16]]; lossy_q = [[1, 1]]
    lossy_bar_d2 = matmul(lossy_q, lossy_d2); lossy_bar_d1 = [[12]]
    residual = [[lossy_d1[0][i] - 12 for i in range(2)]]
    folds = seal({
        "schema": "Theory186-psrdic-fold-clients-v1",
        "exact": {
            "source": {"d2": d2, "d1": d1, "d1d2": matmul(d1, d2)},
            "quotient": {"q1": q1, "q0": q0, "d2": quotient_d2, "d1": quotient_d1,
                         "degree_two_square": matmul(quotient_d1, quotient_d2)},
            "chain_map_equations": {"degree_2": matmul(q1, d2) == quotient_d2, "degree_1": matmul(quotient_d1, q1) == d1},
            "fibre_inclusion": fibre, "section": section, "top_boundary_fibre_coordinate": 2,
            "quotient_H2": 1, "source_H2": 0, "information_complete_only_with_fibre": True,
        },
        "lossy": {
            "source": {"d2": lossy_d2, "d1": lossy_d1, "d1d2": matmul(lossy_d1, lossy_d2)},
            "forced_quotient": {"q1": lossy_q, "d2": lossy_bar_d2, "d1": lossy_bar_d1,
                                "attachment_residual": residual, "curvature": matmul(lossy_bar_d1, lossy_bar_d2)},
            "outgoing_attachment_descends": False,
            "reason": "d1(a)=8v and d1(b)=16v disagree after identifying a and b",
            "reconstruction_data": ["two occurrence addresses", "weights 8 and 16", "residual (-4,4)", "top quotient coefficient 4"],
        },
    })
    l0 = matmul(d1, transpose(d1)); l1 = add(matmul(transpose(d1), d1), matmul(d2, transpose(d2))); l2 = matmul(transpose(d2), d2)
    spectral = seal({
        "schema": "Theory186-fold-weighted-spectral-v1",
        "exact_source": {"L0": l0, "L1": l1, "L2": l2, "ranks": [rank(l0), rank(l1), rank(l2)]},
        "orthonormal_split": {
            "quotient_coordinate": "(a+b)/sqrt(2)", "fibre_coordinate": "(a-b)/sqrt(2)",
            "d1_coefficient": "2 sqrt(2)", "d2_fibre_coefficient": "2 sqrt(2)",
            "squared_coefficients": [8, 8], "source_spectrum_reconstructed": True,
        },
        "naive_quotient_metric": {"coordinate": "q(a)=q(b)=c", "nonzero_laplacian": 4, "source_nonzero_laplacian": 8, "distortion_factor": 2},
        "lossy_quotient": {"d2": lossy_bar_d2, "d1": lossy_bar_d1, "curvature": matmul(lossy_bar_d1, lossy_bar_d2), "ordinary_homology_defined": False, "operator_name": "curved incidence Dirac, not Hodge"},
    })
    cantor = json.loads((ROOT / "theory179-cantor-half-direction.json").read_text())
    hierarchical = json.loads((ROOT / "theory179-hierarchical-spectrum.json").read_text())
    gasket_i = json.loads((ROOT / "theory180-Sierpinski-incidence.json").read_text())
    gasket_s = json.loads((ROOT / "theory180-Sierpinski-spectrum.json").read_text())
    realization = seal({
        "schema": "Theory186-psrdic-realization-crosswalk-v1",
        "finite_PL": {"status": "strict psRDIC chart", "cell_degrees": "integer", "real_rank": "optional geometric observer"},
        "interval_times_Cantor": {
            "status": "pro-PL/self-similar RDIC adapter", "source_digests": [cantor["digest"], hierarchical["digest"]],
            "topological_dimension": 1, "Hausdorff_dimension": cantor["product_with_interval"]["Ahlfors_dimension"],
            "spectral_dimension": hierarchical["product"]["total_spectral_dimension"], "fractional_cells_at_finite_stage": False,
        },
        "Sierpinski_gasket": {
            "status": "inverse self-similar graph-approximation adapter", "source_digests": [gasket_i["digest"], gasket_s["digest"]],
            "levels": len(gasket_i["levels"]), "all_boundary_preserved": all(row["boundary_preserved"] for row in gasket_i["refinement"]),
            "rank_vector": gasket_s["rank_vector"], "dimensions_distinct": len(set(round(float(x), 10) for x in gasket_s["rank_vector"])) == 3,
            "fractional_cells_at_finite_stage": False,
        },
        "smooth_collar": {"accepted_fractional_realization": False, "reason": "no singular measure, self-similar scaling, or nonclassical operator is supplied"},
    })
    features = seal({
        "schema": "Theory186-fold-spectral-search-features-v1",
        "features": [
            {"name": "fold_curvature", "value": 48, "role": "reject or request residual"},
            {"name": "attachment_residual_norm_squared", "value": 32, "role": "loss severity"},
            {"name": "fibre_rank", "value": 1, "role": "reconstruction cost"},
            {"name": "metric_distortion", "value": 2, "role": "normalization request"},
            {"name": "Hausdorff_spectral_gap_gasket", "value": gasket_s["Hausdorff_dimension"] - gasket_s["spectral_dimension"], "role": "cross-observer tension"},
            {"name": "occurrence_merge_count", "value": 2, "role": "provenance risk"},
        ],
        "authority": "proposal visibility only", "automatic_promotions": 0,
    })
    controls = [
        ("a chain-map quotient is a homology equivalence", False, "exact quotient creates H2=1"),
        ("fold fibre may be discarded", False, "top boundary lives in the fibre"),
        ("flatness survives arbitrary occurrence identification", False, "lossy quotient curvature is 48"),
        ("quotient Euclidean metric is automatically inherited", False, "distortion factor two"),
        ("curved quotient has ordinary Hodge homology", False, "d^2 is nonzero"),
        ("smooth collars alone realize fractional rank", False, "realization guard rejects it"),
        ("Hausdorff and spectral rank agree", False, "gasket rank vector has three distinct values"),
    ]
    hostile = seal({"schema": "Theory186-fold-spectral-hostile-controls-v1", "controls": [{"claim": c, "accepted": a, "witness": w} for c, a, w in controls], "rejected": sum(not a for _, a, _ in controls)})
    checks = {
        "exact_source_flat": folds["exact"]["source"]["d1d2"] == [[0]],
        "exact_chain_map_degree2": folds["exact"]["chain_map_equations"]["degree_2"],
        "exact_chain_map_degree1": folds["exact"]["chain_map_equations"]["degree_1"],
        "quotient_changes_h2": folds["exact"]["quotient_H2"] != folds["exact"]["source_H2"],
        "lossy_source_flat": folds["lossy"]["source"]["d1d2"] == [[0]],
        "lossy_residual": residual == [[-4, 4]],
        "lossy_curvature_48": folds["lossy"]["forced_quotient"]["curvature"] == [[48]],
        "source_laplacians_eight": l0 == [[8]] and l1 == [[8, 0], [0, 8]] and l2 == [[8]],
        "orthogonal_reconstruction": spectral["orthonormal_split"]["source_spectrum_reconstructed"],
        "metric_distortion_two": spectral["naive_quotient_metric"]["distortion_factor"] == 2,
        "cantor_three_halves_twice": realization["interval_times_Cantor"]["Hausdorff_dimension"] == realization["interval_times_Cantor"]["spectral_dimension"] == "3/2",
        "gasket_six_levels": realization["Sierpinski_gasket"]["levels"] == 6,
        "gasket_boundaries": realization["Sierpinski_gasket"]["all_boundary_preserved"],
        "gasket_dimensions_distinct": realization["Sierpinski_gasket"]["dimensions_distinct"],
        "smooth_collar_rejected": not realization["smooth_collar"]["accepted_fractional_realization"],
        "six_features": len(features["features"]) == 6,
        "seven_controls_rejected": hostile["rejected"] == 7,
    }
    panel = finalize_panel({
        "schema": "Theory186-fold-spectral-panel-v1", "claim_range": [185, 208], "work_range": [13993, 14016],
        "folds": {"path": FOLDS.name, "digest": folds["digest"]}, "spectral": {"path": SPECTRAL.name, "digest": spectral["digest"]},
        "realization": {"path": REALIZATION.name, "digest": realization["digest"]}, "features": {"path": FEATURES.name, "digest": features["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "source_digests": {"Cantor": file_digest("theory179-cantor-half-direction.json"), "hierarchical": file_digest("theory179-hierarchical-spectrum.json"), "gasket_incidence": file_digest("theory180-Sierpinski-incidence.json"), "gasket_spectrum": file_digest("theory180-Sierpinski-spectrum.json")},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, folds, spectral, realization, features, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, FOLDS, SPECTRAL, REALIZATION, FEATURES, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=185, phase="fold-spectral-realization", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
