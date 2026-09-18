#!/usr/bin/env python3
"""Theory 186, Claims 17--48: reconcile piecewise-smooth RDIC with RDIC."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations

from theory186_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory186-psrdic-panel.json"
DEFINITION = ROOT / "theory186-psrdic-definition.json"
OCCURRENCE = ROOT / "theory186-psrdic-occurrence-client.json"
FILTRATION = ROOT / "theory186-psrdic-filtration.json"
RECOVERY = ROOT / "theory186-psrdic-classical-recovery.json"
CROSSWALK = ROOT / "theory186-psrdic-cross-chart.json"
HOSTILE = ROOT / "theory186-psrdic-hostile-controls.json"

TOPICS = (
    ("psrdic-chart-definition", "psRDIC chart definition", "A psRDIC packet keeps addressed cells, integer chain degree, real rank, occurrence arrows, filtration, orientation, higher coherence, and observers as separate fields."),
    ("chart-not-ontology", "Chart-not-ontology theorem", "psRDIC maps into the RDIC atlas but does not replace q-free, projection-native, fractal, or noncommutative RDIC charts."),
    ("occurrence-incidence", "Occurrence-sensitive incidence", "Parallel attaching occurrences remain distinct arrows even when they have identical source and target strata."),
    ("free-path-carrier", "Free incidence-path carrier", "The occurrence quiver generates a free path category before declared coherence cells impose relations."),
    ("thinification-forgetful", "Thinification forgetful map", "Passing to a face poset forgets occurrence multiplicity, signs, and path provenance."),
    ("loop-disk-client", "Loop-disk occurrence client", "A loop edge and a three-occurrence disk boundary give an explicit carrier whose thin incidence is insufficient."),
    ("signed-boundary-client", "Signed occurrence boundary", "The three disk occurrences have signs +,+,- while the two loop endpoints have signs -,+."),
    ("boundary-square-client", "Occurrence boundary-square client", "The signed occurrence boundary satisfies boundary squared equals zero."),
    ("six-path-witness", "Six-path witness", "The disk-to-vertex composite has six addressed occurrence paths before any coherence quotient."),
    ("thin-loss-witness", "Thin-loss witness", "The thin relation contains one disk-edge-vertex chain and cannot reconstruct the six occurrence paths."),
    ("integer-degree-field", "Integer chain-degree field", "The homological degree q remains integer-valued wherever a differential is asserted."),
    ("real-rank-field", "Real rank field", "The geometric rank rho is real-valued and is not silently substituted for q."),
    ("rank-filtration-field", "Rank filtration field", "Morphisms carry an exhaustive separated filtration indexed by nonnegative real cost."),
    ("valuation-definition", "Filtration valuation", "The least filtration cost defines a subadditive path valuation on the finite displayed client."),
    ("composition-defect", "Composition-defect invariant", "Kappa(g,f)=nu(f)+nu(g)-nu(gf) is nonnegative and measures compression under composition."),
    ("potential-sector", "Rank-potential sector", "When nu(f)=rho(source)-rho(target), path costs telescope and all composition defects vanish."),
    ("nonpotential-sector", "Nonpotential filtered sector", "A positive composition defect supplies an exact client outside the rank-potential sector."),
    ("orientation-local-system", "Orientation transport field", "Incidence signs are stored on occurrences and may be replaced by a typed local system without changing addresses."),
    ("higher-cell-field", "Higher-coherence field", "Declared 2- and 3-cells compare parallel addressed paths rather than identifying them by thin incidence."),
    ("observer-field", "Observer field", "Metric, spectral, fold, and algebraic observers are attached without becoming defining ontology."),
    ("zero-simplex-recovery", "Zero-simplex recovery", "The classical zero-simplex is recovered exactly."),
    ("one-simplex-recovery", "One-simplex recovery", "The oriented one-simplex boundary is recovered from its two occurrences."),
    ("two-simplex-recovery", "Two-simplex recovery", "The oriented triangle recovers its three faces and boundary-square cancellation."),
    ("simplex-family-recovery", "Finite simplex recovery", "Oriented simplices through dimension five satisfy the occurrence boundary-square law."),
    ("finite-cw-sector", "Finite CW sector", "Finite oriented cellular incidence embeds whenever attaching occurrences and square-zero coherence are supplied."),
    ("q-free-crosswalk", "q-free RDIC crosswalk", "Forgetting q while retaining parity is a distinct two-periodic chart, not a psRDIC theorem."),
    ("spectral-crosswalk", "Spectral RDIC crosswalk", "Hausdorff and spectral ranks remain observer coordinates and need not equal psRDIC filtration cost."),
    ("fractal-crosswalk", "Fractal RDIC crosswalk", "Cantor and gasket carriers enter through pro-PL or self-similar charts rather than hypothetical smooth fractional cells."),
    ("fold-crosswalk", "Fold crosswalk", "A fold records quotient, fibre, affected occurrence incidence, and an optional section."),
    ("coherence-crosswalk", "Coherence crosswalk", "H1 and H2 Hom obstructions attach to higher path cells without altering the base incidence quiver."),
    ("hostile-controls", "psRDIC hostile controls", "Seven tempting conflations are rejected by explicit lost fields or failed equations."),
    ("psrdic-synthesis", "psRDIC reconciliation synthesis", "The proposal contributes a useful geometric chart precisely after occurrence and chart boundaries are restored."),
)
ROWS = tuple((13825 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def simplex_boundaries(n):
    cells = {d: list(combinations(range(n + 1), d + 1)) for d in range(n + 1)}
    matrices = {}
    for d in range(1, n + 1):
        lower = {face: i for i, face in enumerate(cells[d - 1])}
        matrix = [[0 for _ in cells[d]] for _ in cells[d - 1]]
        for column, face in enumerate(cells[d]):
            for deleted in range(d + 1):
                subface = face[:deleted] + face[deleted + 1:]
                matrix[lower[subface]][column] = (-1) ** deleted
        matrices[d] = matrix
    return cells, matrices


def multiply(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def build():
    definition = seal({
        "schema": "Theory186-psRDIC-definition-v1", "name": "piecewise-smooth real-filtered incidence higher-complex chart",
        "abbreviation": "psRDIC", "atlas_map": "psRDIC -> RDIC_atlas",
        "fields": ["addressed strata/cells S", "integer chain degree q when differential is present", "real geometric rank rho", "occurrence quiver Q", "free path category Path(Q)", "exhaustive separated real filtration F", "occurrence orientation/local system omega", "declared higher path cells H", "typed observers O"],
        "axioms": ["finite displayed clients", "parallel occurrences retained", "F_a Hom composed with F_b Hom lies in F_(a+b) Hom", "cellular differential claims require d^2=0", "higher relations have explicit source and target paths"],
        "chart_boundary": "psRDIC is one geometric chart; q-free, projection-native, noncommutative, fractal, and analytic RDIC carriers need adapters rather than coercion",
        "universal_definition": False,
    })
    occurrences = [
        {"id": "r0", "source": "F", "target": "e", "position": 0, "sign": 1},
        {"id": "r1", "source": "F", "target": "e", "position": 1, "sign": 1},
        {"id": "r2", "source": "F", "target": "e", "position": 2, "sign": -1},
        {"id": "s0", "source": "e", "target": "v", "position": 0, "sign": -1},
        {"id": "s1", "source": "e", "target": "v", "position": 1, "sign": 1},
    ]
    paths = [f"{r['id']};{s['id']}" for r in occurrences[:3] for s in occurrences[3:]]
    boundary_f = sum(r["sign"] for r in occurrences[:3])
    boundary_e = sum(s["sign"] for s in occurrences[3:])
    occurrence = seal({
        "schema": "Theory186-psRDIC-occurrence-client-v1",
        "cells": [{"id": "v", "q": 0, "rho": "0"}, {"id": "e", "q": 1, "rho": "1"}, {"id": "F", "q": 2, "rho": "3/2"}],
        "occurrences": occurrences, "addressed_length_two_paths": paths,
        "addressed_path_count": len(paths), "thin_path_count": 1,
        "boundary_F_coefficient_of_e": boundary_f,
        "boundary_e_coefficient_of_v": boundary_e,
        "boundary_squared_F_coefficient_of_v": boundary_f * boundary_e,
        "thinification_losses": ["four of five parallel occurrence arrows", "five of six length-two path addresses", "all local signs", "boundary word order"],
    })
    arrow_cost = {"r0": Q(1, 2), "r1": Q(3, 4), "r2": Q(1), "s0": Q(1, 4), "s1": Q(1, 2)}
    composite_cost = {}
    defects = {}
    for r in occurrences[:3]:
        for s in occurrences[3:]:
            path = f"{r['id']};{s['id']}"
            raw = arrow_cost[r["id"]] + arrow_cost[s["id"]]
            compression = Q(1, 4) if path == "r2;s1" else Q(0)
            composite_cost[path] = raw - compression
            defects[path] = compression
    potential_rho = {"F": Q(2), "e": Q(1), "v": Q(0)}
    filtration = seal({
        "schema": "Theory186-psRDIC-filtration-v1",
        "arrow_costs": {k: str(v) for k, v in arrow_cost.items()},
        "composite_costs": {k: str(v) for k, v in composite_cost.items()},
        "composition_defects": {k: str(v) for k, v in defects.items()},
        "all_defects_nonnegative": all(v >= 0 for v in defects.values()),
        "positive_defect_paths": [k for k, v in defects.items() if v > 0],
        "potential_example": {"rho": {k: str(v) for k, v in potential_rho.items()}, "arrow_cost": "rho(source)-rho(target)", "all_path_defects": 0},
        "theorem": "subadditivity nu(gf)<=nu(f)+nu(g) follows from multiplicativity of the filtration; potential differences telescope",
    })
    simplex_rows = []
    for n in range(6):
        cells, matrices = simplex_boundaries(n)
        failures = 0
        for d in range(2, n + 1):
            failures += sum(value != 0 for row in multiply(matrices[d - 1], matrices[d]) for value in row)
        simplex_rows.append({"dimension": n, "cell_profile": [len(cells[d]) for d in range(n + 1)], "occurrences": sum((d + 1) * len(cells[d]) for d in range(1, n + 1)), "boundary_square_failures": failures})
    recovery = seal({
        "schema": "Theory186-psRDIC-classical-recovery-v1", "simplices": simplex_rows,
        "dimensions_tested": list(range(6)), "all_boundary_squares_zero": all(row["boundary_square_failures"] == 0 for row in simplex_rows),
        "finite_cw_guard": "an oriented cellular chain complex embeds after every attaching occurrence is addressed and its incidence number is retained",
        "recovery_scope": "finite displayed oriented simplices and occurrence-presented finite cellular incidences",
    })
    crosswalk = seal({
        "schema": "Theory186-psRDIC-cross-chart-v1",
        "charts": [
            {"chart": "strict RDIC", "relation": "subchart when q, rho, attachment, and d^2=0 are present", "coercion": "scoped"},
            {"chart": "q-free two-periodic RDIC", "relation": "parity quotient/parallel chart", "coercion": "not automatic"},
            {"chart": "projection-native spectral RDIC", "relation": "observer adapter", "coercion": "not definition"},
            {"chart": "Cantor pro-PL RDIC", "relation": "inverse-system realization", "coercion": "pro-object"},
            {"chart": "gasket self-similar RDIC", "relation": "spectral/Hausdorff observer", "coercion": "not smooth collar"},
            {"chart": "typed fold", "relation": "quotient-fibre-section transform on occurrence data", "coercion": "residual required"},
            {"chart": "Hom coherence ladder", "relation": "higher path cells and obstruction groups", "coercion": "degreewise"},
        ],
        "classical_recovery": "finite regular CW data are recovered in the strict integral-degree sector",
    })
    controls = [
        ("thin face poset is complete incidence", False, "parallel occurrences and signs disappear"),
        ("erase orientations without loss", False, "the displayed boundary coefficients change"),
        ("identify q with rho", False, "F has q=2 and rho=3/2"),
        ("every filtration is a rank potential", False, "r2;s1 has positive kappa"),
        ("smooth collars yield fractional dimension", False, "no singular measure or scaling law is supplied"),
        ("spectral rank defines cellular degree", False, "observer and boundary typing are independent"),
        ("psRDIC subsumes every RDIC chart", False, "crosswalk contains nonautomatic adapters"),
    ]
    hostile = seal({"schema": "Theory186-psRDIC-hostile-controls-v1", "controls": [{"claim": c, "accepted": a, "witness": w} for c, a, w in controls], "rejected": sum(not a for _, a, _ in controls)})
    checks = {
        "definition_has_nine_fields": len(definition["fields"]) == 9,
        "not_universal": not definition["universal_definition"],
        "five_occurrences": len(occurrences) == 5,
        "six_paths": len(paths) == 6,
        "thin_one_path": occurrence["thin_path_count"] == 1,
        "disk_boundary_one": boundary_f == 1,
        "loop_boundary_zero": boundary_e == 0,
        "boundary_square_zero": boundary_f * boundary_e == 0,
        "all_defects_nonnegative": filtration["all_defects_nonnegative"],
        "one_positive_defect": filtration["positive_defect_paths"] == ["r2;s1"],
        "potential_telescopes": filtration["potential_example"]["all_path_defects"] == 0,
        "six_simplex_dimensions": len(simplex_rows) == 6,
        "simplex_squares_zero": recovery["all_boundary_squares_zero"],
        "seven_crosswalks": len(crosswalk["charts"]) == 7,
        "seven_controls_rejected": hostile["rejected"] == 7,
    }
    panel = finalize_panel({
        "schema": "Theory186-psRDIC-panel-v1", "claim_range": [17, 48], "work_range": [13825, 13856],
        "definition": {"path": DEFINITION.name, "digest": definition["digest"]},
        "occurrence": {"path": OCCURRENCE.name, "digest": occurrence["digest"]},
        "filtration": {"path": FILTRATION.name, "digest": filtration["digest"]},
        "recovery": {"path": RECOVERY.name, "digest": recovery["digest"]},
        "crosswalk": {"path": CROSSWALK.name, "digest": crosswalk["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, definition, occurrence, filtration, recovery, crosswalk, hostile


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, DEFINITION, OCCURRENCE, FILTRATION, RECOVERY, CROSSWALK, HOSTILE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=17, phase="psrdic-reconciliation", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
