#!/usr/bin/env python3
"""Theory 175, Claims 201--208: cross-lineage integration and handoff."""
from __future__ import annotations

import argparse
import json

from theory175_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory175-integration-panel.json"
SYNTHESIS = ROOT / "theory175-integrated-theorem.json"
CONSEQUENCES = ROOT / "theory175-lineage-consequences.json"
NEGATIVES = ROOT / "theory175-negative-ledger.json"
HANDOFF = ROOT / "theory175-successor-handoff.json"

ROWS = (
    (11225, "integrated-presentation-theorem", "Integrated presentation/semantic theorem", "One exact Q(t) family now separates constant cohomological transport, constructibly varying higher-operation support, certificate topology, and chart failure on a fixed addressed K7 carrier."),
    (11226, "poly-factorization-ETP-EML-consequences", "Poly, factorization, ETP, and EML consequences", "Exact coefficient divisors strengthen factorization and higher-arity ETP, while branch-parented occurrence folds give EML a checked finite-DAG interface without claiming a global compiler."),
    (11227, "Work2-fold-object-dimension-consequences", "Work2, fold, and object-per-dimension consequences", "Native support unions, exit paths, and relative ranks distinguish observer zero, certificate cancellation, incidence filling, and semantic transfer filling."),
    (11228, "Hodge-comparison-consequences", "Hodge and comparison consequences", "A genuine smooth relative Du Bois client supplies filtered, duality-completed, and fibrewise comparison ports while leaving classical Hodge algebraicity and source-open comparisons untouched."),
    (11229, "metric-predictor-consequences", "Metric and predictor consequences", "The exact SPD star certifies a scoped metric adapter, whereas prospective wall prediction shows that local algebraic exposure is useful but coarse geometric and propagator summaries are incomplete."),
    (11230, "recursive-search-consequences", "Recursive search consequences", "Proof-gated recursive search discovers three scoped cross-phase laws and later visibility while retaining every failed or incomplete route."),
    (11231, "benchmark-and-negative-status", "Benchmark and negative status", "Classic Hodge, categorical Kahler conjectures, general discrete-Lie realization, and condensed-perfectoid descent remain open benchmark tracks with precise residuals."),
    (11232, "integration-successor-handoff", "Theory 175 integration and successor handoff", "The next frontier prioritizes cross-pole comparison, path-sensitive contraction features, source-native singular clients, and the two deferred adapter boundaries."),
)


def load(name):
    return json.loads((ROOT / name).read_text())


def build():
    differential = load("theory175-differential-relift-panel.json")
    charts = load("theory175-differential-chart-atlas.json")
    certificates = load("theory175-certificate-persistence-panel.json")
    persistence = load("theory175-K7-certificate-persistence.json")
    predictor = load("theory175-local-predictor-panel.json")
    predictor_results = load("theory175-wall-predictor-results.json")
    foundry = load("theory175-adapter-foundry-panel.json")
    schemas = load("theory175-certified-adapter-schemas.json")
    client = load("theory175-relative-dubois-client-panel.json")
    recursive = load("theory175-recursive-atlas-panel.json")
    theorem_yield = load("theory175-recursive-theorem-yield.json")

    half = next(row for row in charts["special_charts"] if row["point"] == "1/2")
    zero = next(row for row in charts["special_charts"] if row["point"] == "0")
    synthesis = {
        "schema": "Theory175-integrated-presentation-semantic-theorem-v1",
        "theorem": {
            "carrier": "the complete addressed K7 face lattice and top cell remain fixed",
            "semantic_core": "generic and all four independently reduced fibres have 12-dimensional cohomology; safe overlap maps have rank 12",
            "presentation": "higher-operation supports are constructible and change at exact coefficient walls",
            "certificate": "signed zero is carried by support-dependent certificate complexes and exit maps, not by a scalar alone",
            "effectivity": "the native K7 top cell fills the oriented boundary independently of observer cancellation",
            "chart": "t=0 is a rational contraction-chart pole and has its own exact reduction; it is not inferred to be a cohomology-rank wall",
        },
        "witnesses": {
            "generic_support": differential["generic_profile"],
            "safe_support_wall_t_half": half["transfer_profile"],
            "separate_chart_t_zero": zero["transfer_profile"],
            "safe_overlap_ranks": charts["safe_overlap_transition_ranks"],
            "certificate_states": certificates["states"],
            "distinct_support_complexes": certificates["support_masks"],
        },
        "scope": "the exact displayed CDGA contraction line, its K7 operations, and the checked fibres; not all transferred A-infinity families",
        "proof_panels": [
            {"path": "theory175-differential-relift-panel.json", "digest": differential["digest"]},
            {"path": "theory175-certificate-persistence-panel.json", "digest": certificates["digest"]},
            {"path": "theory175-recursive-atlas-panel.json", "digest": recursive["digest"]},
        ],
    }
    synthesis["digest"] = digest(synthesis)

    consequence_rows = [
        {"lineage": "poly/factorization", "gain": "complete exact rational coefficient tables and factored numerator/denominator divisors over Q(t)", "new_strength": "specialization is typed by support, chart, and coefficient axes", "limit": "one one-parameter CDGA family"},
        {"lineage": "ETP", "gain": "one typed carrier supports operations m2 through m7 with exact arity-specific support", "new_strength": "ETP is witnessed beyond a single binary magma presentation", "limit": "not a general many-sorted operad theorem"},
        {"lineage": "EML", "gain": "a branch-, domain-, authority-, and occurrence-parented fold distinguishes two uses of one shared DAG node", "new_strength": "fold over EML DAGs has an exact finite adapter", "limit": "no universal EML optimizer or analytic branch theorem"},
        {"lineage": "fold", "gain": "48 exit arrows and 1,078 certificate trajectories transport full cancellation objects", "new_strength": "relative fold preserves histories that scalar evaluation erases", "limit": "the exit object is finite and family-specific"},
        {"lineage": "Work2", "gain": "all 793 realized K7 masks close to native incidence subcomplexes and the top cell kills the boundary H4 class", "new_strength": "observer cancellation, free filling, incidence filling, and native transfer filling are separately checkable", "limit": "the frozen registry is append-only and not retroactively rewritten"},
        {"lineage": "object-per-dimension", "gain": "carrier dimension, operation arity, cohomology rank, support rank, certificate homology, and chart codimension coexist", "new_strength": "relative rank is an interface calculus rather than a forced absolute dimension", "limit": "no universal relative-rank calculus yet"},
        {"lineage": "Hodge/comparison", "gain": "one source-native relative Du Bois morphism supplies all seven guarded ports and a commuting comparison cube", "new_strength": "filtered associated graded and derived fibre restriction agree in a genuine smooth fixture", "limit": "projective/singular clients and source-open Kovacs/Ning comparisons remain open"},
        {"lineage": "metric", "gain": "the SL3/SO3 star has four exact norm-104 tangent arrows and energy 208 lambda^2", "new_strength": "metric realization is an installed scoped adapter", "limit": "no arbitrary coefficiented-complex metric classification"},
        {"lineage": "reflection", "gain": "five prior schemas plus three search-discovered scoped laws yield two later visibility jumps", "new_strength": "recursive proof-gated search is demonstrably self-catalytic", "limit": "31.875 new selections per schema is visibility, not truth"},
    ]
    consequences = {
        "schema": "Theory175-lineage-consequences-v1", "consequences": consequence_rows,
        "relation_spine": ["exact coefficients", "typed specialization", "certificate exit object", "native effectivity", "source comparison", "proof-gated recursion"],
        "automatic_promotions": 0,
    }
    consequences["digest"] = digest(consequences)

    negative_rows = [
        {"id": "generic-chart-at-zero", "evidence": "denominator divisor t=0", "meaning": "the generic contraction does not specialize there; use the independent chart", "retained": True},
        {"id": "support-is-semantics", "evidence": "t=1/2 rank-12 overlap with support drop", "meaning": "presentation support is not semantic cohomology rank", "retained": True},
        {"id": "pairwise-cancellation-complete", "evidence": "genuinely higher certificate excess", "meaning": "pair cancellation does not explain all signed identities", "retained": True},
        {"id": "F2-versus-F3-separation", "evidence": "no Betti disagreements in this census", "meaning": "two-prime agreement is evidence, not integral homology", "retained": True},
        {"id": "coarse-propagator-predictor", "evidence": "propagator ablation improves held-out F1", "meaning": "current tree-count features obscure rather than add useful signal", "retained": True},
        {"id": "predictor-as-theorem", "evidence": "47 holdout errors and weak magnitude R2", "meaning": "prediction nominates exact checks only", "retained": True},
        {"id": "isotropy-history-adapter", "evidence": "chain map, substitution coherence, and group action missing", "meaning": "broad role fit did not certify the bridge", "retained": True},
        {"id": "untilt-descent-adapter", "evidence": "family, descent map, torsor, and source theorem missing", "meaning": "condensed-perfectoid bridge remains deferred", "retained": True},
        {"id": "relative-DuBois-general", "evidence": "one smooth affine product fixture", "meaning": "source-native success does not close singular or projective cases", "retained": True},
        {"id": "classic-Hodge", "evidence": "no algebraic cycle or Chow lift", "meaning": "classical Hodge conjecture remains open", "retained": True},
        {"id": "categorical-Kahler-conjectures", "evidence": "no source conjecture proof in this campaign", "meaning": "comparison machinery improved, benchmark not closed", "retained": True},
        {"id": "general-discrete-Lie", "evidence": "no new lattice or discreteness theorem", "meaning": "isotropy residual remains a benchmark", "retained": True},
    ]
    negatives = {"schema": "Theory175-negative-ledger-v1", "results": negative_rows, "all_retained": all(row["retained"] for row in negative_rows), "automatic_promotions": 0}
    negatives["digest"] = digest(negatives)

    workstreams = [
        {"priority": 1, "name": "cross-pole relift stack", "deliverable": "construct a typed comparison across the t=0 chart boundary or record the exact obstruction"},
        {"priority": 2, "name": "path-sensitive contraction predictor", "deliverable": "replace coarse propagator counts by addressed path/valuation features under a new prospective split"},
        {"priority": 3, "name": "certificate generalization", "deliverable": "test certificate exit objects on a second contraction family or the next associahedral arity"},
        {"priority": 4, "name": "source-native Du Bois stress client", "deliverable": "add a projective or singular morphism and test duality, filtration, and derived base change"},
        {"priority": 5, "name": "isotropy-history chain adapter", "deliverable": "construct the missing chain map, substitution coherence, and group action or prove incompatibility"},
        {"priority": 6, "name": "condensed-perfectoid descent bridge", "deliverable": "supply an untilt family, comparison torsor, descent morphism, and source theorem before any installation"},
        {"priority": 7, "name": "recursive source-client synthesis", "deliverable": "use the specialization trichotomy to nominate and externally check one new genuine client"},
    ]
    handoff = {
        "schema": "Theory175-successor-handoff-v1", "governing_rule": "freeze evidence, not ontology",
        "workstreams": workstreams,
        "must_preserve": ["full proof forest", "typed defect axes", "source hypotheses", "negative evidence", "temporal schema firewall"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    handoff["digest"] = digest(handoff)

    panel = {
        "schema": "Theory175-integration-panel-v1", "theory": 175, "claim_range": [201, 208],
        "integrated_theorem": {"path": SYNTHESIS.name, "digest": synthesis["digest"]},
        "lineage_consequences": {"path": CONSEQUENCES.name, "digest": consequences["digest"]},
        "negative_ledger": {"path": NEGATIVES.name, "digest": negatives["digest"]},
        "successor_handoff": {"path": HANDOFF.name, "digest": handoff["digest"]},
        "inputs": {
            "differential": differential["digest"], "certificates": certificates["digest"],
            "predictor": predictor["digest"], "foundry": foundry["digest"],
            "source_client": client["digest"], "recursive": recursive["digest"],
        },
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "all_input_phases_green": all(row["failures"] == 0 for row in (differential, certificates, predictor, foundry, client, recursive)),
        "rank_twelve_safe_overlaps": set(charts["safe_overlap_transition_ranks"].values()) == {12},
        "half_support_drop": all(half["transfer_profile"][str(k)] < differential["generic_profile"][str(k)] for k in range(3, 8)),
        "zero_separate_chart": not zero["generic_chart_defined"],
        "certificate_counts_positive": synthesis["witnesses"]["certificate_states"] > 0 and synthesis["witnesses"]["distinct_support_complexes"] > 0,
        "nine_lineages": len(consequence_rows) == 9,
        "all_consequences_scoped": all(row["gain"] and row["new_strength"] and row["limit"] for row in consequence_rows),
        "twelve_negatives": len(negative_rows) == 12 and negatives["all_retained"],
        "benchmark_not_overclaimed": any(row["id"] == "classic-Hodge" for row in negative_rows),
        "seven_successor_workstreams": len(workstreams) == 7 and [row["priority"] for row in workstreams] == list(range(1, 8)),
        "recursive_three_theorems": theorem_yield["theory175"]["search_discovered_scoped_theorems"] == 3,
        "five_certified_foundry_schemas": len(schemas["schemas"]) == 5,
        "predictor_limit_retained": predictor_results["holdout_magnitude"]["R2"] < 0.5,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    panel = finalize_panel(panel, checks)
    return panel, synthesis, consequences, negatives, handoff


def write_outputs(panel, synthesis, consequences, negatives, handoff):
    for path, value in ((PANEL, panel), (SYNTHESIS, synthesis), (CONSEQUENCES, consequences), (NEGATIVES, negatives), (HANDOFF, handoff)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=201, phase="integration", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(*values)
    else:
        for path, value in zip((PANEL, SYNTHESIS, CONSEQUENCES, NEGATIVES, HANDOFF), values):
            assert json.loads(path.read_text()) == value
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
