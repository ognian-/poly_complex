#!/usr/bin/env python3
"""Theory 180, Claims 217--240: benchmark and cross-lineage integration."""
from __future__ import annotations

import argparse

from theory180_common import ROOT, digest, finalize_panel, load, write_claims, write_json


PANEL = ROOT / "theory180-integration-panel.json"
THEOREM = ROOT / "theory180-integrated-theorem.json"
BENCHMARKS = ROOT / "theory180-benchmark-status.json"
CONSEQUENCES = ROOT / "theory180-cross-lineage-consequences.json"
CELLS = ROOT / "theory180-integration-higher-cells.json"
NEGATIVE = ROOT / "theory180-negative-ledger.json"

ROWS = (
    (12489, "integration-task", "Theory 180 integration task", "Virtual geometry, curved/mixed comparison, arity-four metrics, recursive search, spatial Morita, RDIC, and profinite completion are integrated without collapsing their receivers."),
    (12490, "integrated-successor-theorem", "Theory 180 integrated successor theorem", "Five exact advances coexist: conditional virtual-Hodge production, arity-four metric walls, checked cross-lineage zero loci, nonproduct RDIC, and typed completion separation."),
    (12491, "classic-Hodge-benchmark-update", "Classic Hodge benchmark update", "The missing cycle producer becomes a conditional POT-correspondence constructor, while arbitrary-class span and universal surjectivity remain open."),
    (12492, "Fermat-Hodge-benchmark-update", "Fermat Hodge benchmark update", "Plane POTs reproduce rank 1,860 with zero novel rank and retain the 1,380-dimensional Chow-relation frontier."),
    (12493, "categorical-Kahler-benchmark-update", "Categorical Kahler benchmark update", "Spatial kernel transport and a positive response metric strengthen the metric rung only on finite guarded clients; Conjecture 5.8 remains open."),
    (12494, "discrete-Lie-benchmark-update", "Discrete-Lie benchmark update", "Virtual quotient-stack and spectral carriers add possible ports but no equivariant lattice chain map or arithmeticity theorem."),
    (12495, "factorization-benchmark-update", "Factorization benchmark update", "The curved separator advances to a curvature-marked endomorphism DG algebra and a checked critical cycle, while the full curved bar remains open."),
    (12496, "condensed-benchmark-update", "Condensed benchmark update", "A genuine profinite topological shadow and restricted-product law replace total deferral, but no solid or perfectoid descent theorem is claimed."),
    (12497, "Work2-virtual-cycle-update", "Work2 virtual-cycle update", "Intrinsic obstruction data and Chow output refine the observer/formal/native distinction without identifying a virtual class with a point-set filler."),
    (12498, "Work2-wall-divisor-update", "Work2 wall-divisor update", "The four transfer walls form a positive regular-zero-locus client with a native top Chern witness."),
    (12499, "fold-Siebert-update", "Fold Siebert update", "The fold can forget an obstruction morphism under global resolution while retaining E, X-to-B, and the Fulton class."),
    (12500, "fold-nested-transfer-update", "Nested transfer fold update", "Arity two through four and comparison levels two through four form a nested parameterized fold whose new walls appear only at higher arity."),
    (12501, "factorization-critical-update", "Factorization critical update", "The gradient zero locus and endomorphism homology support agree on the rank-one xy factorization client."),
    (12502, "ETP-constraint-update", "ETP constraint update", "POT, cone embedding, Gysin pullback, and proper pushforward become a multi-operation typed constraint complex rather than a scalar evaluator."),
    (12503, "EML-status-update", "EML status update", "No new elementary-function generator theorem is obtained; EML can encode finite coefficient formulas but not the geometric POT guards."),
    (12504, "object-per-dimension-update", "Object-per-dimension update", "Virtual rank, graph rank, Hausdorff rank, spectral rank, and completion depth form a relative multirank vector with no forced equality."),
    (12505, "RDIC-integration-update", "RDIC integration update", "The gasket adds a nonproduct point-set/incidence/spectral client while retaining the finite-graph versus fractional-limit firewall."),
    (12506, "metric-integration-update", "Metric integration update", "Response pullback, wall energy, spatial heat kernels, and fractal spectral scaling become four distinct metric observers."),
    (12507, "search-integration-update", "Search integration update", "Recursive exact closure, abductive repair, relaxed similarity, and spectral tension share one driver but retain separate attribution."),
    (12508, "search-discovery-ingestion", "Search discovery ingestion", "The wall divisor and critical cycle enter the atlas only after independent derivative and Jacobian checks."),
    (12509, "path-integral-update", "Path-integral update", "Virtual integration on stable-map moduli supplies an algebraic enumerative port, not an analytic path-integral measure."),
    (12510, "integration-higher-cells", "Theory 180 integration higher cells", "Twelve squares, triangles, fold cells, and checked proposal cells connect the campaign's major carriers."),
    (12511, "integration-negative-ledger", "Theory 180 integration negative ledger", "Sixteen forbidden global conclusions remain first-class searchable residuals."),
    (12512, "integration-synthesis", "Theory 180 integration synthesis", "The campaign adds several cross-lineage theorems and better benchmark interfaces while solving none of the external global conjectures."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    virtual = load("theory180-virtual-Hodge-panel.json")
    fermat = load("theory180-Fermat-virtual-cycle-probe.json")
    curved = load("theory180-curved-mixed-panel.json")
    transfer = load("theory180-transfer-metric-panel.json")
    walls = load("theory180-higher-transfer-wall-fan.json")
    metric = load("theory180-transfer-response-metric.json")
    search = load("theory180-recursive-search-panel.json")
    promotions = load("theory180-search-promotions.json")
    frontier = load("theory180-frontier-clients-panel.json")
    spectrum = load("theory180-Sierpinski-spectrum.json")
    profinite = load("theory180-profinite-completion.json")
    morita = load("theory180-spatial-Morita-transport.json")
    theorem = seal({
        "schema": "Theory180-integrated-theorem-v1",
        "theorem": [
            "certified proper POT correspondences produce rational Chow and Hodge classes",
            "the regular polynomial SDR has exact m4/F4 tables and four rational support walls",
            "the response feature map carries a positive quadratic pullback metric",
            "transfer walls and the xy critical point are checked regular zero-locus cycles",
            "the nonproduct gasket carries distinct topological, Hausdorff, and spectral ranks",
            "countable profinite completion is strictly between direct sum and full product",
        ],
        "scopes": [
            "rational Chow", "degree-seven Fermat calibration", "rank-one xy factorization",
            "persisted twelve-class polynomial SDR", "Sierpinski self-similar tower",
            "2-adic countable free-module client",
        ],
        "not_claimed": [
            "classic Hodge conjecture", "categorical Kahler Conjecture 5.8",
            "general discrete-Lie arithmeticity", "condensed-perfectoid descent",
            "full curved bar equivalence", "finite fractional-dimensional CW ontology",
        ],
    })
    benchmarks = [
        {"name": "classic Hodge", "gain": "conditional POT-correspondence Chow producer; X7 calibration",
         "missing": "arbitrary-class producer, span theorem, 1380 Chow relations, universal quantifier", "status": "open"},
        {"name": "categorical Kahler Conjecture 5.8", "gain": "guarded spatial kernel transport and positive transfer response metric",
         "missing": "same-object moment/arrow metric and inverse all-Hilbert completion comparison", "status": "open"},
        {"name": "discrete Lie", "gain": "quotient-stack POT port and nonproduct spectral carrier",
         "missing": "equivariant lattice chain map and arithmeticity/globalization theorem", "status": "open"},
        {"name": "singular/factorization", "gain": "curvature-marked EndDG and transverse critical cycle",
         "missing": "full curved second-kind bar and cyclic loop comparison", "status": "scoped-advanced"},
        {"name": "condensed-perfectoid", "gain": "profinite topological shadow and restricted-product separator",
         "missing": "condensed/solid comparison and perfectoid descent client", "status": "scoped-reactivated"},
    ]
    benchmarks_packet = seal({
        "schema": "Theory180-benchmark-status-v1", "benchmarks": benchmarks,
        "external_conjectures_solved": 0,
        "internal_exact_advances": len(theorem["theorem"]),
    })
    consequences_rows = [
        ("poly/CDGA", "m4/F4 polynomial through arity four", "new walls at 1/4 and 3/4"),
        ("factorization", "EndDG and critical cycle", "full curved bar open"),
        ("ETP", "multi-operation POT constraint cell", "geometric guards cannot be scalarized"),
        ("EML", "finite coefficient formulas remain encodable", "no new EML completeness result"),
        ("fold", "Siebert presentation forgetting and nested transfer", "global resolution and arity retained"),
        ("Work2", "regular wall divisor and virtual Chow witness", "virtual is not literal filler"),
        ("object-per-dimension", "five-way relative multirank", "no universal rank collapse"),
        ("RDIC", "nonproduct gasket realization", "not finite fractional CW"),
        ("metrics", "positive response metric and spatial kernel transport", "client-specific"),
        ("reflection", "two independently promoted surprises", "search remains heuristic"),
        ("classic Hodge", "conditional cycle producer", "universal span open"),
        ("condensed", "restricted-product topology", "solidification open"),
    ]
    consequences = seal({
        "schema": "Theory180-cross-lineage-consequences-v1",
        "lineages": [{"lineage": name, "gain": gain, "limit": limit}
                     for name, gain, limit in consequences_rows],
    })
    higher_cells = [
        ("POT-cone-Gysin", "triangle", "obstruction data to Chow"),
        ("virtual-pushforward", "square", "proper base change"),
        ("virtual-composition", "triangle", "compatible triple"),
        ("Siebert-fold", "fold-cell", "phi independence under resolution"),
        ("Fermat-plane-calibration", "square", "regular Gysin equals plane class"),
        ("curved-EndDG", "comparison-cell", "central curvature kills commutator square"),
        ("mixed-HKR", "square", "B intertwines d"),
        ("m4-F4", "higher-cell", "dF4=R4-i m4"),
        ("wall-virtual-divisor", "proposal-check-cell", "four simple roots"),
        ("critical-cycle", "proposal-check-cell", "unit Jacobian"),
        ("RDIC-refinement", "square", "edge to two-edge chain map"),
        ("profinite-double-limit", "open-square", "finite rectangles commute; infinite residual"),
    ]
    cells = seal({
        "schema": "Theory180-integration-higher-cells-v1",
        "cells": [{"name": name, "shape": shape, "meaning": meaning}
                  for name, shape, meaning in higher_cells],
    })
    negatives = [
        "every perfect complex is a POT", "virtual classes are effective fillers",
        "virtual correspondences imply Hodge surjectivity", "X7 proves universal Hodge",
        "cohomological relation is a Chow relation", "rational implies integral saturation",
        "common Morita target is inverse equivalence", "Morita equivalence transports arbitrary kernels",
        "EndDG is the full curved bar", "affine mixed HKR is a global loop/tangent theorem",
        "finite bar windows equal product completion", "profinite completion equals full product",
        "profinite shadow is solidification", "RDIC ranks must coincide",
        "Sierpinski limit is a finite fractional CW complex", "search score is proof",
    ]
    negative = seal({"schema": "Theory180-negative-ledger-v1", "forbidden": negatives})
    checks = {
        "all_parent_phases_green": all(packet["failures"] == 0 for packet in
                                        (virtual, curved, transfer, search, frontier)),
        "six_integrated_theorems": len(theorem["theorem"]) == 6,
        "six_scopes": len(theorem["scopes"]) == 6,
        "six_nonclaims": len(theorem["not_claimed"]) == 6,
        "five_benchmarks": len(benchmarks) == 5,
        "external_solved_zero": benchmarks_packet["external_conjectures_solved"] == 0,
        "X7_novel_rank_zero": fermat["novel_rank_beyond_known_planes"] == 0,
        "four_transfer_walls": walls["rational_walls"] == ["0", "1/4", "1/2", "3/4"],
        "positive_response_metric": metric["positive_on_samples"],
        "two_search_promotions": len(promotions["promotions"]) == 2,
        "M24_spatial_transport": morita["common_size"] == 24,
        "three_RDIC_ranks": len(spectrum["rank_vector"]) == 3,
        "strict_profinite_chain": "<" in profinite["strict_chain"],
        "twelve_lineages": len(consequences_rows) == 12,
        "twelve_higher_cells": len(higher_cells) == 12,
        "sixteen_negatives": len(negatives) == 16,
    }
    panel = finalize_panel({
        "schema": "Theory180-integration-panel-v1", "theory": 180,
        "claim_range": [217, 240], "work_range": [12489, 12512],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((THEOREM, theorem), (BENCHMARKS, benchmarks_packet),
                       (CONSEQUENCES, consequences), (CELLS, cells), (NEGATIVE, negative))},
        "headline": "six internal exact advances; zero external conjectures claimed solved",
        "automatic_promotions": 0,
    }, checks)
    return panel, theorem, benchmarks_packet, consequences, cells, negative


def write_outputs(values):
    panel, theorem, benchmarks, consequences, cells, negative = values
    for path, value in ((PANEL, panel), (THEOREM, theorem), (BENCHMARKS, benchmarks),
                        (CONSEQUENCES, consequences), (CELLS, cells), (NEGATIVE, negative)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=217, phase="benchmark-integration",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        print(values[0]["checks"])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
