#!/usr/bin/env python3
"""Theory 182, Claims 225--232: integrated theorem and benchmark audit."""
from __future__ import annotations

import argparse
import json

from theory182_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory182-integration-panel.json"
THEOREM = ROOT / "theory182-integrated-theorem.json"
BENCHMARKS = ROOT / "theory182-benchmark-status.json"
CONSEQUENCES = ROOT / "theory182-cross-lineage-consequences.json"
NEGATIVE = ROOT / "theory182-integration-negative-ledger.json"

ROWS = (
    (13009, "Theory182-integrated-theorem", "Theory 182 integrated theorem", "Six exact advances and one checked reflective layer coexist with explicit coefficient, completion, rank, and authority guards."),
    (13010, "classic-Hodge-benchmark", "Classic Hodge benchmark", "The selected Fermat cycle is isolated in a rank-one anti-invariant sector, but all six primary detectors remain blind and nontriviality is open."),
    (13011, "categorical-Kahler-benchmark", "Categorical Kahler benchmark", "Exact transfer now reaches m6 and F6 with a richer response fan, while the paper's global comparison conjectures remain open."),
    (13012, "discrete-Lie-benchmark", "Discrete-Lie benchmark", "No new arithmeticity, lattice rigidity, or equivariant comparison theorem is produced in this campaign."),
    (13013, "factorization-benchmark", "Factorization benchmark", "The curved client expands from a Morse point to a length-two cusp with two towers and an explicit marked-trace residual."),
    (13014, "condensed-perfectoid-benchmark", "Condensed-perfectoid benchmark", "A concrete integral perfectoid product comparison is disproved by unbounded mod-two coordinate span, sharply delimiting valid tensor-limit claims."),
    (13015, "RDIC-benchmark", "RDIC benchmark", "Strict real-rank incidence homology and a q-free parity multi-rank core pass classical recovery, torsion, product, and novelty tests."),
    (13016, "Theory182-integration-synthesis", "Theory 182 integration synthesis", "The campaign closes every internal scope, solves no external conjecture, and opens four sharply typed successor frontiers."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def load(name):
    return json.loads((ROOT / name).read_text())


def build():
    phase_names = [
        "theory182-governance-panel.json", "theory182-selected-cycle-detector-panel.json",
        "theory182-solid-tensor-limit-panel.json", "theory182-arity-six-transfer-panel.json",
        "theory182-broader-curved-panel.json", "theory182-RDIC-homology-panel.json",
        "theory182-recursive-integration-panel.json",
    ]
    phases = [load(name) for name in phase_names]
    symmetry = load("theory182-selected-cycle-symmetry.json")
    detectors = load("theory182-selected-cycle-detector-audit.json")
    solid = load("theory182-tensor-product-obstruction.json")
    derived = load("theory182-solid-derived-comparison-audit.json")
    m6 = load("theory182-m6-table.json")
    f6 = load("theory182-F6-comparison.json")
    walls = load("theory182-arity-six-wall-fan.json")
    twisted = load("theory182-cusp-twisted-de-Rham.json")
    trace = load("theory182-cusp-factorization-trace.json")
    rdic = load("theory182-RDIC-homology-panel.json")
    novelty = load("theory182-RDIC-novelty-separators.json")
    search = load("theory182-recursive-search.json")
    checker = load("theory182-external-checker.json")

    theorem_rows = [
        "the selected Fermat rho spans a rank-one anti-invariant packet sector, while degree, cycle class, intersection, classical Abel-Jacobi, fixed-locus restriction, and quotient push are all exactly blind",
        "for the displayed integral perfectoid A and P=product Z2, the completed tensor-to-product comparison is not surjective; its mod-two image has finite coordinate span while the root sequence has unbounded span",
        "all 155245 degree-admissible sixth obstructions are closed and satisfy dF6=R6-i(m6), producing exact nonzero m6 and F6 tables over Q[t]",
        "for W=x^3+y^2, twisted de Rham homology is Q{1,x}[[u]] dxdy and its u-adic negative-cyclic/second-kind charge-product receiver has two separated towers with the Connes comparison guard retained",
        "strict real-rank filtered incidence homology exactly recovers displayed integral cellular chains, including Moore torsion, and separates equal ordinary/rank/spectral shadows by continuation",
        "a q-free two-periodic RDIC core retains parity, orientation, multi-rank, square-zero attachment, and Moore torsion without postulating real suspension objects",
        "nineteen multi-input rules reach five benchmark targets and five independent witness checkers pass with zero automatic promotions",
    ]
    theorem = seal({
        "schema": "Theory182-integrated-theorem-v1", "theorem": theorem_rows,
        "scopes": ["selected Fermat two-packet cycle", "displayed 2-adic perfectoid root tower",
                   "persisted twelve-class polynomial SDR", "weighted affine cusp W=x^3+y^2",
                   "finite strict RDIC subcategory", "q-free two-periodic RDIC receiver",
                   "Theory182 typed recursive rule complex"],
        "not_claimed": ["rho nonzero or zero in Chow", "classic Hodge conjecture",
                        "categorical Kahler conjectures", "discrete-Lie arithmeticity",
                        "global solid tensor comparison", "global curved HKR or nonzero cusp identity Chern character",
                        "real-graded suspension theory"],
    })
    benchmark_rows = [
        {"name": "classic Hodge", "gain": "rank-one anti-invariant localization of rho and exact census of six blind primary detectors",
         "missing": ["nonzero higher regulator or independent Chow detector", "cycle-pass from arbitrary Hodge class", "global span/surjectivity"], "status": "open-sharpened"},
        {"name": "categorical Kahler", "gain": "complete m6/F6 transfer, next-coherence audit, and 21-wall response atlas",
         "missing": ["conjecture-specific same-object comparison", "global nonlinear moment correspondence", "geometric realization of response walls"], "status": "open-advanced-client"},
        {"name": "discrete-Lie", "gain": "existing atlas ports remain queryable but no campaign-specific theorem",
         "missing": ["equivariant lattice comparison", "arithmeticity/rigidity theorem"], "status": "open-unchanged"},
        {"name": "curved factorization", "gain": "length-two Jacobian cusp, two negative-cyclic/second-kind towers, explicit Connes authority, and zero-identity-density separator",
         "missing": ["closed marked endomorphism with nonzero boundary-bulk class", "standalone MF Connes/periodic comparison", "sheafified/global comparison"], "status": "scoped-advanced"},
        {"name": "condensed-perfectoid", "gain": "explicit negative completed tensor-limit theorem and finite-coordinate-span image criterion",
         "missing": ["positive repair hypotheses", "v-descent comparison beyond the displayed counterexample"], "status": "scoped-advanced-negative"},
        {"name": "RDIC", "gain": "strict filtered homology, q-free core, integral torsion, product client, and two novelty separators",
         "missing": ["spatial projection realization", "general coherent-attachment/Kunneth theory", "real suspension objects"], "status": "new-theory-scoped"},
    ]
    benchmarks = seal({
        "schema": "Theory182-benchmark-status-v1", "benchmarks": benchmark_rows,
        "external_conjectures_solved": 0, "internal_exact_advances": len(theorem_rows),
        "three_ongoing_benchmark_tracks": ["classic Hodge", "categorical Kahler", "discrete-Lie"],
    })
    lineage_rows = [
        ("poly/CDGA", "complete m6/F6 and first next-coherence audit of arity five", "arity seven open"),
        ("factorization", "weighted cusp with length-two Jacobi sector and typed negative-cyclic/Connes receiver", "marked trace, periodic comparison, and globalization open"),
        ("condensed/perfectoid", "explicit tensor-product obstruction", "positive repair theorem open"),
        ("RDIC", "strict and q-free homology receivers", "spatial/higher-coherent realization open"),
        ("fold", "nested fold now reaches operations and comparisons through arity six", "no universal residual transfer inferred"),
        ("Work2", "observer vanishing, native filling, filtered attachment, and holonomy are now separately testable in strict RHI", "no universal spatial real-rank filler inferred"),
        ("ETP", "local coefficient objects, oriented attachments, parity differentials, and product totalization enlarge the typed constraint vocabulary", "no unrestricted finite-limit-to-spatial realization theorem"),
        ("EML", "branch-aware expression folds can feed q-free parity and continuation features through typed adapters", "no new universal generator or semantic-completeness theorem"),
        ("object-per-dimension", "parity and real multi-rank separate homological role from geometric rank", "real suspension remains residual"),
        ("metrics", "21-wall derivative-square response and persistent-Laplacian nonfaithfulness", "metrics remain observer dependent"),
        ("spectral", "equal persistent-Laplacian snapshots are proved nonfaithful to continuation", "spectrum does not identify incidence or barcode"),
        ("reflection", "five checked routes and four guarded cross-lineage proposals", "search is not theorem authority"),
        ("classic Hodge", "anti-invariant detector localization", "rho nontriviality open"),
        ("categorical Kahler", "higher response client through arity six", "paper conjectures open"),
        ("discrete-Lie", "no new result", "benchmark intentionally unchanged"),
    ]
    consequences = seal({
        "schema": "Theory182-cross-lineage-consequences-v1",
        "lineages": [{"lineage": name, "gain": gain, "limit": limit}
                     for name, gain, limit in lineage_rows],
        "successor_frontiers": [
            "evaluate one anti-invariant higher regulator for rho",
            "classify positive hypotheses repairing completed tensor/product comparison",
            "construct a closed marked cusp endomorphism with nonzero boundary-bulk class",
            "build a spatial projection-valued RDIC and homotopy-coherent attachment totalization",
        ],
    })
    forbidden = [
        "six blind detectors prove rho zero", "anti-invariant projection proves Chow nontriviality",
        "finite tensor stages imply the infinite product comparison", "flatness repairs failed surjectivity",
        "arity-six closure implies arity seven", "twenty-one response walls are intrinsic moduli walls",
        "zero identity density erases cusp twisted homology", "one cusp globalizes curved HKR",
        "persistence supplies a native boundary", "trace rank equals incidence rank",
        "snapshot Laplacian spectra determine continuation", "parity reconstructs integer grading",
        "multi-rank can be scalarized without loss", "filtered homology proves real suspension objects",
        "cross-lineage analogy is an exact adapter", "recursive reachability is proof",
    ]
    negative = seal({"schema": "Theory182-integration-negative-ledger-v1", "forbidden": forbidden})
    checks = {
        "all_seven_phases_green": len(phases) == 7 and all(row["failures"] == 0 for row in phases),
        "seven_theorem_rows": len(theorem_rows) == 7,
        "seven_scopes": len(theorem["scopes"]) == 7,
        "seven_nonclaims": len(theorem["not_claimed"]) == 7,
        "six_benchmarks": len(benchmark_rows) == 6,
        "external_solved_zero": benchmarks["external_conjectures_solved"] == 0,
        "anti_rank_one": symmetry["minus_rank"] == 1 and symmetry["rho_eigenvalue"] == -1,
        "primary_detectors_blind": detectors["all_primary_blind"] and len(detectors["primary_detectors"]) == 6,
        "solid_not_surjective": not solid["completed_comparison_surjective"] and not derived["infinite_product_truth"],
        "all_R6": m6["closed_R6"] == 155245,
        "all_F6": f6["identity_matches"] == 155245,
        "twenty_one_walls": len(walls["rational_walls"]) == 21,
        "cusp_two_generators": twisted["Jacobian_quotient"] == "Q[x,y]/(x^2,y)=Q{1,x}",
        "cusp_trace_residual": trace["identity_density_zero"],
        "RDIC_promoted_two": len(rdic["promoted"]) == 2,
        "RDIC_novelty": novelty["promotion_gate_passed"],
        "search_four_cross": len(search["cross_outputs"]) == 4,
        "checker_five": len(checker["accepted"]) == 5 and not checker["failures"],
        "fifteen_lineages": len(lineage_rows) == 15,
        "four_successors": len(consequences["successor_frontiers"]) == 4,
        "sixteen_negatives": len(forbidden) == 16,
    }
    panel = finalize_panel({
        "schema": "Theory182-integration-panel-v1", "theory": 182,
        "claim_range": [225, 232], "work_range": [13009, 13016],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((THEOREM, theorem), (BENCHMARKS, benchmarks),
                       (CONSEQUENCES, consequences), (NEGATIVE, negative))},
        "headline": "seven internal exact advances, one new scoped RDIC theory, sharper Hodge and Kahler routes, and zero external conjectures claimed solved",
        "automatic_promotions": 0, "historical_work_replays": 0,
    }, checks)
    return panel, theorem, benchmarks, consequences, negative


def write_outputs(values):
    for path, value in zip((PANEL, THEOREM, BENCHMARKS, CONSEQUENCES, NEGATIVE), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=225, phase="benchmark-integration",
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
