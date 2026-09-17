#!/usr/bin/env python3
"""Theory 181, Claims 209--232: campaign and external-benchmark integration."""
from __future__ import annotations

import argparse

from theory181_common import ROOT, digest, finalize_panel, load, write_claims, write_json


PANEL = ROOT / "theory181-integration-panel.json"
THEOREM = ROOT / "theory181-integrated-theorem.json"
BENCHMARKS = ROOT / "theory181-benchmark-status.json"
CONSEQUENCES = ROOT / "theory181-cross-lineage-consequences.json"
CELLS = ROOT / "theory181-integration-higher-cells.json"
NEGATIVE = ROOT / "theory181-negative-ledger.json"

ROWS = (
    (12737, "integration-task", "Theory 181 integration task", "Fermat incidence, POT excess, fifth transfer, cyclic curvature, free solid completion, and recursive reflection are integrated without collapsing their receivers."),
    (12738, "integrated-successor-theorem", "Theory 181 integrated successor theorem", "Seven scoped exact advances coexist with explicit authority, coefficient, rank, and completion guards."),
    (12739, "classic-Hodge-benchmark-update", "Classic Hodge benchmark update", "A selected homologically trivial Fermat cycle now has genuine POT and higher-Chow realizations, but its Chow nontriviality and the global Hodge span remain open."),
    (12740, "Fermat-relation-benchmark-update", "Fermat relation benchmark update", "The 686-term selected relation is promoted from a coefficient ledger to a proper finite-etale incidence correspondence with localization lift."),
    (12741, "categorical-Kahler-benchmark-update", "Categorical Kahler benchmark update", "The corrected arity-five response metric supplies a richer exact wall client, while the paper's global comparison conjectures remain open."),
    (12742, "discrete-Lie-benchmark-update", "Discrete-Lie benchmark update", "No new equivariant lattice comparison or arithmeticity theorem is produced in this campaign."),
    (12743, "factorization-benchmark-update", "Factorization benchmark update", "The xy factorization now reaches a cyclic product-totalized twisted de Rham receiver with rank-one Jacobian homology."),
    (12744, "condensed-benchmark-update", "Condensed benchmark update", "The one-point profinite client now realizes an actual free-solid product; perfectoid finite stages close while the global tensor-limit map remains open."),
    (12745, "Work2-vanishing-update", "Work2 vanishing update", "Observer vanishing, ambient virtual vanishing, and existence of a native intrinsic incidence correspondence remain three distinct statements."),
    (12746, "fold-POT-excess-update", "Fold POT excess update", "Intrinsic and ambient POT presentations on common support are related by rank-27 excess, not by a presentation-forgetting fold."),
    (12747, "fold-next-coherence-update", "Fold next-coherence update", "A higher fold stage detects a lower comparison-gauge error invisible to the lower defining identity."),
    (12748, "poly-CDGA-arity-update", "Poly/CDGA arity update", "The regular twelve-class contraction carries corrected m4/F4 and exact nontrivial m5/F5 tables over Q[t]."),
    (12749, "ETP-incidence-update", "ETP incidence update", "Finite-etale POT push, excess comparison, twisted differential, and solid inverse limit enlarge ETP into a guarded multi-operation constraint calculus."),
    (12750, "EML-status-update", "EML status update", "No new EML generator theorem is claimed; coefficient expressions remain encodable while geometric and completion guards stay external."),
    (12751, "object-per-dimension-update", "Object-per-dimension update", "Virtual ranks -27, 0, and 2, arity shifts, charge slices, and completion depth become interoperable relative-rank decorations."),
    (12752, "metric-integration-update", "Metric integration update", "Next-coherence removes the spurious three-quarter wall and the fifth stage adds exact walls at three-tenths and one."),
    (12753, "search-integration-update", "Search integration update", "Recursive exact closure, relaxed similarity, abduction, masking, and receiver-local checking act through one typed driver."),
    (12754, "search-discovery-ingestion", "Search discovery ingestion", "POT excess, next-coherence repair, and product-shape correspondence enter only after independent local checks."),
    (12755, "path-integral-status-update", "Path-integral status update", "Virtual integration gains a sharper incidence/excess example but no analytic path-integral measure."),
    (12756, "RDIC-status-update", "RDIC status update", "No new fractional carrier is built; charge and solid products become possible future spectral clients with types retained."),
    (12757, "integration-higher-cells", "Theory 181 integration higher cells", "Fourteen excess, comparison, localization, fold, completion, and proposal-check cells connect the campaign carriers."),
    (12758, "integration-negative-ledger", "Theory 181 integration negative ledger", "Eighteen forbidden global conclusions remain first-class queryable residuals."),
    (12759, "roadmap-frontier-update", "Roadmap frontier update", "The next frontier prioritizes a nontriviality detector for rho, the global solid tensor comparison, arity six, and broader cyclic clients."),
    (12760, "integration-synthesis", "Theory 181 integration synthesis", "The campaign closes its scoped internal targets and advances external interfaces without claiming an external conjecture solved."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    phase_names = (
        "theory181-governance-panel.json", "theory181-Fano-POT-panel.json",
        "theory181-relation-lift-panel.json", "theory181-arity-five-transfer-panel.json",
        "theory181-cyclic-curved-panel.json", "theory181-condensed-solid-panel.json",
        "theory181-recursive-search-panel.json",
    )
    phases = [load(name) for name in phase_names]
    fano = load("theory181-Fano-POT-higher-Chow-interface.json")
    relation = load("theory181-selected-Chow-lift.json")
    excess = load("theory181-two-POT-excess-comparison.json")
    repair = load("theory181-arity-four-coherence-repair.json")
    m5 = load("theory181-m5-table.json")
    f5 = load("theory181-F5-comparison.json")
    walls = load("theory181-arity-five-wall-fan.json")
    cyclic = load("theory181-xy-twisted-de-Rham.json")
    charge = load("theory181-curved-second-kind-charge-completion.json")
    solid = load("theory181-free-solid-coordinate-model.json")
    completed = load("theory181-free-solid-derived-completion.json")
    perfectoid = load("theory181-solid-perfectoid-finite-client.json")
    search = load("theory181-search-checked-relations.json")
    theorem_rows = [
        "the selected 686-plane Fermat cycle is produced by a proper finite-etale POT correspondence and the Theory136 localization lift",
        "intrinsic and ambient POTs on the selected support differ by a rank-27 excess obstruction and are not the same virtual K class",
        "next-coherence repairs 120 quaternary inputs and all 24617 fifth obstructions and comparisons close",
        "the coherent arity-five response fan has rational walls 0, 1/4, 3/10, 1/2, and 1",
        "the xy curved client has twisted homology Q[[u]] dx^dy and a product-totalized second-kind receiver",
        "the reduced free-solid one-point client is a full countable product, strictly beyond c0 after 2-completion",
        "recursive search yields three independently checked cross-lineage relations with no automatic promotion",
    ]
    theorem = seal({
        "schema": "Theory181-integrated-theorem-v1", "theorem": theorem_rows,
        "scopes": ["selected Fermat two-packet carrier", "common-support POT excess",
                   "persisted twelve-class polynomial SDR", "W=xy affine curved client",
                   "one-point profinite free-solid client", "finite perfectoid stages",
                   "Theory181 recursive rule complex"],
        "not_claimed": ["rho nonzero or zero in Chow", "classic Hodge conjecture",
                        "categorical Kahler conjectures", "discrete-Lie arithmeticity",
                        "global curved HKR", "global solid tensor-limit equivalence",
                        "arity-six coherence"],
    })
    benchmark_rows = [
        {"name": "classic Hodge", "gain": "actual selected Chow-cycle constructor with POT and higher-Chow routes",
         "missing": ["rho nontriviality detector", "arbitrary rational Hodge-class producer", "global span/surjectivity"], "status": "open"},
        {"name": "categorical Kahler paper", "gain": "coherence-corrected response metric and richer exact wall stratification",
         "missing": ["same-object arrow/moment comparison", "global nonlinear correspondence", "remaining conjecture-specific hypotheses"], "status": "open"},
        {"name": "discrete subgroups of Lie groups", "gain": "typed POT and completion ports remain available",
         "missing": ["equivariant lattice chain map", "arithmeticity/globalization theorem"], "status": "open-unchanged"},
        {"name": "curved factorization", "gain": "cyclic twisted de Rham and second-kind product receiver for xy",
         "missing": ["general curved algebra client", "sheafified/global comparison"], "status": "scoped-advanced"},
        {"name": "condensed-perfectoid", "gain": "free-solid product theorem and exact finite perfectoid base change",
         "missing": ["completed tensor/inverse-limit theorem", "instantiated v-descent comparison"], "status": "scoped-advanced"},
    ]
    benchmarks = seal({
        "schema": "Theory181-benchmark-status-v1", "benchmarks": benchmark_rows,
        "external_conjectures_solved": 0, "internal_exact_advances": len(theorem_rows),
        "classic_Hodge_gap_count": len(benchmark_rows[0]["missing"]),
    })
    lineage_rows = [
        ("poly/CDGA", "coherence-corrected m4/F4 and exact m5/F5", "arity six open"),
        ("factorization", "xy cyclic second-kind receiver", "global curved client open"),
        ("ETP", "POT/incidence/excess/completion multi-operation constraints", "guards remain nonscalar"),
        ("EML", "exact coefficient formulas remain representable", "no generator advance"),
        ("fold", "POT excess separator and next-coherence detector", "neither is arbitrary equivalence"),
        ("Work2", "three-way vanishing/native-correspondence distinction", "rho nontriviality open"),
        ("object-per-dimension", "virtual/arity/charge/completion relative ranks", "no rank collapse"),
        ("metrics", "corrected five-wall response geometry", "client-specific pullback metric"),
        ("reflection", "three checked cross-lineage proposals", "search has no theorem authority"),
        ("classic Hodge", "selected Chow-cycle production", "global span open"),
        ("condensed", "source-native full-product client", "global perfectoid comparison open"),
        ("higher Chow", "localization lift equals POT-produced rho", "zero/nonzero unresolved"),
        ("RDIC", "future charge/product spectral ports", "no new realization"),
        ("path integral", "incidence/excess virtual integration client", "no analytic measure"),
    ]
    consequences = seal({
        "schema": "Theory181-cross-lineage-consequences-v1",
        "lineages": [{"lineage": name, "gain": gain, "limit": limit}
                     for name, gain, limit in lineage_rows],
    })
    cell_rows = [
        ("Fano-zero-locus-POT", "triangle", "section, cotangent map, virtual class"),
        ("intrinsic-ambient-excess", "comparison-cell", "rank-27 obstruction"),
        ("selected-incidence-push", "correspondence-cell", "gamma to rho"),
        ("localization-square", "square", "beta boundary equals rho"),
        ("Fourier-projector", "three-axis cell", "six diagonal characters"),
        ("next-coherence-audit", "higher-cell", "R5 detects old middle sign"),
        ("m4-repair", "gauge-cell", "reverse internal F2F2 split"),
        ("m5-F5", "higher-cell", "dF5=R5-i m5"),
        ("wall-continuation", "metric-cell", "five rational strata"),
        ("curved-HKR", "comparison-cell", "MF xy to twisted forms"),
        ("charge-product", "completion-cell", "sum versus product"),
        ("free-solid-limit", "pro-cell", "finite tails to full product"),
        ("perfectoid-finite-square", "square", "finite free base change"),
        ("search-proposal-check", "two-stage-cell", "heuristic then receiver checker"),
    ]
    cells = seal({
        "schema": "Theory181-integration-higher-cells-v1",
        "cells": [{"name": name, "shape": shape, "meaning": meaning}
                  for name, shape, meaning in cell_rows],
    })
    forbidden = [
        "negative virtual dimension is a Chow relation", "ambient POT equals intrinsic etale POT",
        "ambient virtual zero erases the ordinary incidence cycle", "homologically zero means Chow zero",
        "higher-Chow lift proves nonzero", "selected relation proves classic Hodge",
        "local R4 identity guarantees next coherence", "old three-quarter wall remains intrinsic",
        "three fibres determine a polynomial transfer", "arity five implies arity six",
        "ordinary trace replaces supertrace", "finite charge windows equal product completion",
        "xy client globalizes to every curved algebra", "derived completion is solidification",
        "c0 equals the full solid product", "finite perfectoid base change commutes with inverse limit",
        "v-descent closes an unverified comparison", "search score is proof",
    ]
    negative = seal({"schema": "Theory181-negative-ledger-v1", "forbidden": forbidden})
    checks = {
        "all_parent_phases_green": all(phase["failures"] == 0 for phase in phases),
        "seven_theorem_rows": len(theorem_rows) == 7,
        "seven_scopes": len(theorem["scopes"]) == 7,
        "seven_nonclaims": len(theorem["not_claimed"]) == 7,
        "five_benchmarks": len(benchmark_rows) == 5,
        "external_solved_zero": benchmarks["external_conjectures_solved"] == 0,
        "selected_support_686": fano["coefficient_zero_cycle"]["support_occurrences"] == 686,
        "two_routes_agree": relation["two_routes_agree"],
        "excess_rank_27": excess["excess_obstruction_rank"] == 27,
        "repair_120": repair["changed_ordered_quadruples"] == 120,
        "m5_638": m5["nonzero_entries"] == 638,
        "F5_542": f5["nonzero_entries"] == 542,
        "five_walls": walls["rational_walls"] == ["0", "1/4", "3/10", "1/2", "1"],
        "twisted_global_Q_u": cyclic["global_proof"]["conclusion"] == "H(Omega[[u]],dW wedge+u d)=Q[[u]] dx^dy",
        "charge_sum_product_separated": charge["history_in_product"] and not charge["history_in_sum"],
        "solid_coordinate_formula": solid["reduced_module"] == "product_(i>=1) Z",
        "completion_strict": completed["strict_chain"],
        "perfectoid_global_open": perfectoid["comparison_status"].startswith("open"),
        "three_checked_search_relations": len(search["checked_relations"]) == 3,
        "fourteen_lineages": len(lineage_rows) == 14,
        "fourteen_higher_cells": len(cell_rows) == 14,
        "eighteen_negatives": len(forbidden) == 18,
    }
    panel = finalize_panel({
        "schema": "Theory181-integration-panel-v1", "theory": 181,
        "claim_range": [209, 232], "work_range": [12737, 12760],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((THEOREM, theorem), (BENCHMARKS, benchmarks),
                       (CONSEQUENCES, consequences), (CELLS, cells), (NEGATIVE, negative))},
        "headline": "seven internal advances; selected Fermat relation and two external clients materially sharpened; zero external conjectures claimed solved",
        "automatic_promotions": 0, "historical_work_replays": 0,
    }, checks)
    return panel, theorem, benchmarks, consequences, cells, negative


def write_outputs(values):
    for path, value in zip((PANEL, THEOREM, BENCHMARKS, CONSEQUENCES, CELLS, NEGATIVE), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=209, phase="benchmark-integration",
                 panel_path=PANEL, panel=values[0])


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
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
