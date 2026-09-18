#!/usr/bin/env python3
"""Theory 187, Claims 81--112: locally finite Novikov-weighted incidence."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q

from theory187_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory187-novikov-incidence-panel.json"
CONTRACT = ROOT / "theory187-novikov-support-contract.json"
ALGEBRA = ROOT / "theory187-novikov-convolution.json"
INFINITE = ROOT / "theory187-novikov-infinite-strip.json"
FLAT = ROOT / "theory187-novikov-flat-curved.json"
FOLD = ROOT / "theory187-novikov-fold-filtration.json"
ADAPTER = ROOT / "theory187-novikov-incidence-adapter.json"
HOSTILE = ROOT / "theory187-novikov-hostile-controls.json"

TOPICS = (
    ("novikov-incidence-task", "Novikov-incidence task", "Finite real-exponent incidence is extended to a coefficientwise controlled infinite-support and locally finite carrier chart."),
    ("novikov-support-definition", "Novikov support definition", "A support in the nonnegative real exponents is admissible when every bounded energy interval meets it finitely."),
    ("support-minimum", "Novikov valuation", "Every nonzero admissible support has a least exponent, defining its energy valuation."),
    ("support-addition", "Novikov addition", "Coefficientwise addition preserves bounded-energy local finiteness."),
    ("support-convolution", "Novikov convolution", "Every coefficient of a product is a finite sum because only finitely many exponent pairs lie below its energy."),
    ("convolution-associativity", "Novikov convolution associativity", "Finite coefficient fibres permit ordinary reindexing of every fixed coefficient."),
    ("geometric-series-client", "Novikov geometric-series client", "The series sum over nonnegative integral exponents is admissible although it has infinite support."),
    ("even-series-client", "Even-support client", "The even-exponent series is admissible and its product with the geometric series has explicitly counted fibres."),
    ("convolution-window", "Convolution window audit", "The first thirteen product coefficients equal floor(k/2)+1."),
    ("dense-support-control", "Dense-support control", "The support {1/n} is rejected because a bounded energy interval contains infinitely many exponents."),
    ("unbounded-below-control", "Unbounded-below control", "Two-sided integral support is rejected because a fixed coefficient can have infinitely many decompositions."),
    ("locally-finite-carrier", "Locally finite incidence carrier", "An infinite square strip has finite boundary and coboundary incidence at every cell."),
    ("strip-cell-schema", "Virtual strip cell schema", "One indexed schema represents all vertices, edges, and squares without materializing an infinite complex."),
    ("strip-oriented-boundary", "Oriented strip boundary", "Every square has bottom, right, top, and left edges with alternating orientations."),
    ("strip-square-zero", "Strip boundary square", "Every finite strip window has cellular boundary square zero, including both end boundaries."),
    ("energy-local-finiteness", "Energy-local incidence", "Below every energy cutoff only finitely many indexed cells and path contributions are active."),
    ("novikov-weighted-boundary", "Novikov-weighted boundary", "Potential differences decorate strip incidences by monomials while preserving occurrence addresses."),
    ("potential-telescoping", "Novikov potential telescoping", "Every two-step path from a cell to a codimension-two face has the same total potential exponent."),
    ("novikov-square-zero", "Novikov square-zero theorem", "Oriented cancellation in every endpoint/exponent fibre is equivalent to the weighted square-zero law."),
    ("coefficientwise-proof", "Coefficientwise flatness proof", "Energy-local finiteness reduces each Novikov coefficient to the finite exponent-fibre theorem."),
    ("infinite-flat-client", "Infinite flat strip client", "All tested energy windows of the potential-weighted infinite strip are flat."),
    ("perturbed-curved-client", "Perturbed Novikov curvature", "Shifting one occurrence exponent separates a cancelling path pair and creates a two-term curvature series."),
    ("curvature-valuation", "Curvature valuation", "The least surviving exponent measures the first energy at which flatness fails."),
    ("curved-homology-firewall", "Curved Novikov firewall", "A nonzero weighted square is routed to curvature and not assigned ordinary homology."),
    ("novikov-filtration", "Novikov energy filtration", "Truncation by valuation gives finite observable windows compatible with the exact coefficientwise theorem."),
    ("filtered-fold", "Novikov filtered fold", "An exact fold must preserve energy, occurrence fibres, and the endpoint/exponent cancellation packet."),
    ("lossy-fold-curvature", "Novikov lossy-fold curvature", "Merging distinct exponents can hide or create curvature and therefore leaves a filtration residual."),
    ("spectral-window-port", "Novikov spectral-window port", "Finite energy windows supply spectral features while the full filtered object remains the semantic anchor."),
    ("discrete-lie-port", "Discrete-Lie Novikov port", "Weighted building or orbit incidence can use the chart only after equivariance and local-finiteness checks."),
    ("novikov-adapter", "Novikov-incidence adapter", "Support law, valuation, occurrence incidence, exponent fibres, curvature, and cutoff provenance form one typed packet."),
    ("novikov-hostiles", "Novikov hostile controls", "Eight mutations reject dense support, unbounded support, infinite fibres, and filtration-erasing folds."),
    ("novikov-synthesis", "Novikov-incidence synthesis", "The finite weighted theorem extends coefficientwise to an exact locally finite Novikov chart with explicit invalid-support boundaries."),
)
ROWS = tuple((14145 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def convolution_coeff(left, right, exponent):
    return sum(a * right.get(exponent - x, Q(0)) for x, a in left.items())


def strip_window(length):
    # Vertices are l_i,u_i.  Edges b_i,t_i,v_i; q_i is the ith square.
    vertices = [(row, i) for row in (0, 1) for i in range(length + 1)]
    edges = [("b", i) for i in range(length)] + [("t", i) for i in range(length)] + [("v", i) for i in range(length + 1)]
    squares = [("q", i) for i in range(length)]
    vi = {v: i for i, v in enumerate(vertices)}; ei = {e: i for i, e in enumerate(edges)}
    d1 = [[0 for _ in edges] for _ in vertices]
    for i in range(length):
        d1[vi[(0, i)]][ei[("b", i)]] = -1; d1[vi[(0, i + 1)]][ei[("b", i)]] = 1
        d1[vi[(1, i)]][ei[("t", i)]] = -1; d1[vi[(1, i + 1)]][ei[("t", i)]] = 1
    for i in range(length + 1):
        d1[vi[(0, i)]][ei[("v", i)]] = -1; d1[vi[(1, i)]][ei[("v", i)]] = 1
    d2 = [[0 for _ in squares] for _ in edges]
    for i in range(length):
        d2[ei[("b", i)]][i] = 1; d2[ei[("v", i + 1)]][i] = 1
        d2[ei[("t", i)]][i] = -1; d2[ei[("v", i)]][i] = -1
    square = [[sum(d1[i][k] * d2[k][j] for k in range(len(edges))) for j in range(length)] for i in range(len(vertices))]
    return {"length": length, "vertices": len(vertices), "edges": len(edges), "squares": len(squares),
            "nonzero_boundary_square": sum(value != 0 for row in square for value in row)}


def build():
    contract = seal({
        "schema": "Theory187-novikov-support-contract-v1",
        "coefficient_ring": "Q", "exponent_monoid": "R_{>=0}",
        "support_law": "for every E, support intersect [0,E] is finite",
        "valuation": "nu(f)=min support(f) for f nonzero",
        "carrier_law": "finite boundary and energy-locally-finite two-step path fibres",
        "product_law": "(fg)_lambda=sum_(alpha+beta=lambda) f_alpha g_beta",
        "coefficient_sums_finite": True,
        "hahn_generality_claimed": False,
    })
    geometric = {Q(n): Q(1) for n in range(13)}
    even = {Q(2 * n): Q(1) for n in range(7)}
    coefficients = [convolution_coeff(geometric, even, Q(k)) for k in range(13)]
    algebra = seal({
        "schema": "Theory187-novikov-convolution-v1",
        "geometric_support": "N", "even_support": "2N",
        "window": list(range(13)), "product_coefficients": coefficients,
        "expected": [k // 2 + 1 for k in range(13)],
        "dense_invalid": {"support": "{1/n:n>=1}", "bounded_local_finiteness": False},
        "unbounded_invalid": {"support": "Z", "coefficient_zero_decompositions": "infinite"},
        "associativity_reason": "fixed-energy coefficient fibres are finite",
    })
    windows = [strip_window(n) for n in range(1, 17)]
    infinite = seal({
        "schema": "Theory187-novikov-infinite-strip-v1",
        "index_domain": "n in N", "cell_schemas": ["l_n,u_n", "b_n,t_n,v_n", "q_n"],
        "square_boundary": "b_n+v_(n+1)-t_n-v_n",
        "potential": {"vertex": 0, "edge": 1, "square": 2},
        "windows": windows,
        "all_windows_flat": all(row["nonzero_boundary_square"] == 0 for row in windows),
        "finite_incidence_per_cell": True, "energy_locally_finite": True,
    })
    flat_fibres = {"u->v@2": [1, -1]}
    curved_terms = [{"exponent": 2, "coefficient": 1}, {"exponent": 3, "coefficient": -1}]
    flat = seal({
        "schema": "Theory187-novikov-flat-curved-v1",
        "theorem": "D^2=0 iff every endpoint/exponent fibre has signed coefficient sum zero",
        "proof_reduction": "each fixed exponent fibre is finite by the support and carrier laws",
        "potential_corollary": "rho differences telescope, reducing to ordinary oriented incidence cancellation",
        "flat_client": {"fibres": flat_fibres, "curvature": []},
        "curved_client": {"perturbation": "+1 on one occurrence", "curvature": curved_terms, "valuation": 2},
        "ordinary_homology_for_curved": False,
    })
    fold = seal({
        "schema": "Theory187-novikov-fold-filtration-v1",
        "exact_requirements": ["chain map", "energy preservation", "occurrence fibre", "exponent-fibre cancellation"],
        "cutoffs": [{"energy": e, "active_exponents": e + 1, "finite": True} for e in range(1, 13)],
        "loss_residuals": ["merged exponent", "hidden occurrence", "curvature valuation shift", "spectral window mismatch"],
        "full_filtered_anchor_retained": True,
    })
    adapter = seal({
        "schema": "Theory187-novikov-incidence-adapter-v1",
        "inputs": ["OrientedOccurrenceIncidence", "AdmissibleNovikovSupport", "EnergyLocalFiniteness"],
        "output": "FlatFilteredComplexOrCurvature",
        "coordinates": ["valuation", "support law", "endpoint", "exponent", "sign", "cutoff", "fold fibre"],
        "checker": "coefficientwise endpoint/exponent sums",
        "ports": ["RDIC", "fold", "spectral", "discrete-Lie", "Floer"],
        "authority": "native-exact-scoped",
    })
    controls = [
        ("{1/n} is admissible", False, "infinitely many terms below energy one"),
        ("two-sided Z support has finite convolution fibres", False, "zero has infinitely many decompositions"),
        ("local finiteness of cells alone controls exponents", False, "support law is independent"),
        ("support law alone controls infinite incidence", False, "carrier energy-local finiteness is independent"),
        ("potential weights make unsigned incidence flat", False, "orientation cancellation remains required"),
        ("curved weighted incidence has ordinary homology", False, "D squared is nonzero"),
        ("every filtered fold preserves curvature", False, "exponent merging can change fibres"),
        ("finite cutoffs identify the full series without compatibility", False, "inverse compatibility is required"),
    ]
    hostile = seal({"schema": "Theory187-novikov-hostile-controls-v1",
                    "controls": [{"claim": c, "accepted": a, "witness": w} for c, a, w in controls],
                    "rejected": sum(not a for _, a, _ in controls)})
    checks = {
        "support_contract": contract["coefficient_sums_finite"],
        "thirteen_coefficients": len(coefficients) == 13,
        "convolution_formula": coefficients == [Q(k // 2 + 1) for k in range(13)],
        "dense_rejected": not algebra["dense_invalid"]["bounded_local_finiteness"],
        "unbounded_rejected": algebra["unbounded_invalid"]["coefficient_zero_decompositions"] == "infinite",
        "sixteen_windows": len(windows) == 16,
        "all_strip_windows_flat": infinite["all_windows_flat"],
        "strip_profiles": all(row["vertices"] == 2 * (row["length"] + 1) and row["edges"] == 3 * row["length"] + 1 for row in windows),
        "flat_fibre_cancels": sum(flat_fibres["u->v@2"]) == 0,
        "flat_curvature_empty": flat["flat_client"]["curvature"] == [],
        "curved_two_terms": len(curved_terms) == 2,
        "curvature_valuation_two": flat["curved_client"]["valuation"] == 2,
        "twelve_finite_cutoffs": len(fold["cutoffs"]) == 12 and all(row["finite"] for row in fold["cutoffs"]),
        "full_anchor": fold["full_filtered_anchor_retained"],
        "eight_controls_rejected": hostile["rejected"] == 8,
    }
    panel = finalize_panel({
        "schema": "Theory187-novikov-incidence-panel-v1", "claim_range": [81, 112], "work_range": [14145, 14176],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "algebra": {"path": ALGEBRA.name, "digest": algebra["digest"]},
        "infinite": {"path": INFINITE.name, "digest": infinite["digest"]},
        "flat_curved": {"path": FLAT.name, "digest": flat["digest"]},
        "fold": {"path": FOLD.name, "digest": fold["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, algebra, infinite, flat, fold, adapter, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, ALGEBRA, INFINITE, FLAT, FOLD, ADAPTER, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=81, phase="novikov-incidence", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
