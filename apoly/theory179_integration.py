#!/usr/bin/env python3
"""Theory 179, Claims 249--260: guarded cross-lineage integration."""
from __future__ import annotations

import argparse
import json

from theory179_common import (ROOT, canonical, digest, finalize_panel,
                              valid_digest, write_claims, write_json)


PANEL = ROOT / "theory179-integration-panel.json"
THEOREM = ROOT / "theory179-integrated-successor-theorem.json"
INTERACTIONS = ROOT / "theory179-cross-lineage-interactions.json"
CELLS = ROOT / "theory179-higher-cell-ledger.json"
ROUTES = ROOT / "theory179-proof-route-forest.json"
NEGATIVE = ROOT / "theory179-negative-ledger.json"
CONSEQUENCES = ROOT / "theory179-lineage-consequences.json"

ROWS = (
    (12233, "integration-task", "Theory 179 integration task", "Nine construction and benchmark panels are integrated without collapsing their carriers, authority levels, or negative boundaries."),
    (12234, "extended-relative-multirank", "Extended relative multirank", "Point-set, spectral, heat, topological, homological, coefficient, attachment, operation, filtration, and authority ranks remain independent typed coordinates."),
    (12235, "fractional-Morita-bridge", "Fractional/Morita bridge", "The half-measure Cantor split and half-projection trace share a normalized coefficient but remain separated by spectrum, topology, and marked K-theory."),
    (12236, "heat-shape-separator", "Heat-shape separator", "Equal heat exponent does not determine off-diagonal positivity, response Hessian, or metric shape; these data form additional observer coordinates."),
    (12237, "toric-transfer-wall-bridge", "Toric/transfer-wall bridge", "The polynomial m3 support family yields a rational saturated wall arrangement whose chamberwise support descends through a common Boolean apartment."),
    (12238, "automata-search-bridge", "Automata/search bridge", "A typed partial residual automaton transports six masked proposals while receiver-local exact checkers decide three certificates and three obstructions."),
    (12239, "Koszul-transfer-history-bridge", "Koszul/transfer-history bridge", "The full exterior bar and the ternary transfer comparison preserve unbounded and finite higher histories without identifying linear, curved, mixed, or filtered receivers."),
    (12240, "Work2-fold-update", "Work2 fold update", "Safe typed folding is a chain map with retained fibres, whereas coarse rank-erasing folding collides inequivalent cells."),
    (12241, "ETP-EML-factorization-update", "ETP/EML/factorization update", "Typed transport can carry coefficient refinements, analytic response macros, and quotient-first factorization while preserving domain and receiver separators."),
    (12242, "integration-higher-cells", "Integration higher cells", "Seven commuting comparison cells and five explicit noncommuting controls organize the new operations."),
    (12243, "proof-forest-negative-ledger", "Proof forest and negative ledger", "Decisive alternate routes, hostile controls, and sixteen open or refuted claims remain first-class searchable records."),
    (12244, "integrated-successor-theorem", "Theory 179 integrated successor theorem", "A native filtered three-halves carrier, anisotropic heat geometry, common coefficient refinements, repaired toric descent, prospective typed automata, explicit higher transfer, guarded unbounded Koszul duality, and spectral fold search coexist in one proof-gated typed complex."),
)

PHASE_PANELS = (
    "theory179-fractional-realization-panel.json",
    "theory179-offdiagonal-heat-panel.json",
    "theory179-Morita-refinement-panel.json",
    "theory179-dependent-toric-panel.json",
    "theory179-prospective-automata-panel.json",
    "theory179-regular-higher-transfer-panel.json",
    "theory179-koszul-loop-formal-panel.json",
    "theory179-spectral-fold-search-panel.json",
    "theory179-benchmark-reactivation-panel.json",
)


def load(name):
    return json.loads((ROOT / name).read_text())


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    panels = [load(path) for path in PHASE_PANELS]
    fractional = load("theory179-fractional-realization-comparison.json")
    jets = load("theory179-response-jets.json")
    kernels = load("theory179-metric-shape-transport.json")
    span = load("theory179-common-amplification-span.json")
    toric = load("theory179-dependent-root-descent.json")
    obstruction = load("theory179-toric-obstruction-classes.json")
    automata = load("theory179-prospective-partial-automaton.json")
    adjudication = load("theory179-prospective-adjudication.json")
    transfer = load("theory179-higher-transfer-fibres.json")
    transfer_hostile = load("theory179-higher-transfer-hostile-controls.json")
    bar = load("theory179-full-bar-reopening.json")
    mixed = load("theory179-circle-mixed-Hodge-probe.json")
    fold = load("theory179-typed-fold.json")
    spectral = load("theory179-relation-spectral-probe.json")
    walls = load("theory179-transfer-wall-subdivision.json")
    benchmark = load("theory179-external-benchmark-status.json")

    multirank = {
        "coordinates": [
            "point-set Hausdorff rank", "topological covering rank",
            "spectral rank", "heat/trace rank", "homological degree",
            "coefficient or Morita rank", "attachment or relative rank",
            "operator order and arity", "coherence degree",
            "filtration or scale", "proof authority",
        ],
        "law": "coordinates compose only through typed adapters; equality of one coordinate never identifies whole objects",
    }
    exact = [
        {"id": "T179-INT-FRACTIONAL-REALIZE", "inputs": ["interval", "quarter-scale binary Cantor"], "output": "filtered incidence carrier", "law": "Hausdorff and spectral rank 3/2, topological rank 1"},
        {"id": "T179-INT-HEAT-SHAPE", "inputs": ["quadratic circle", "quartic circle"], "output": "anisotropic kernel and response jet", "law": "heat exponent 3/4 with diagonal Hessian and signed quartic kernel"},
        {"id": "T179-INT-COMMON-AMPLIFY", "inputs": ["M2", "M4", "M6", "M8"], "output": "marked M24 span", "law": "all half projections map to rank 12; source K0 marks remain distinct"},
        {"id": "T179-INT-TORIC-REPAIR", "inputs": ["dependent-root map", "target walls", "flag decoration"], "output": "quotient descent or obstruction", "law": "fibre constancy is decisive; stacky torsion alone is not"},
        {"id": "T179-INT-PROSPECTIVE", "inputs": ["masked target", "typed partial automaton"], "output": "proposal plus receiver adjudication", "law": "six top-ranked candidates split into three exact certificates and three obstructions"},
        {"id": "T179-INT-HIGHER-TRANSFER", "inputs": ["polynomial SDR", "three inputs"], "output": "m3 and F3", "law": "590 closed comparison identities over Q[t] with fibrewise base change"},
        {"id": "T179-INT-KOSZUL-BAR", "inputs": ["linear exterior factor", "locally finite unbounded complex"], "output": "full bar/polynomial dual", "law": "one relative class in every bar degree; curved and mixed lifts excluded"},
        {"id": "T179-INT-TYPED-FOLD", "inputs": ["typed relation complex", "safe fibre key"], "output": "quotient chain complex", "law": "boundary square remains zero and provenance fibres are retained"},
        {"id": "T179-INT-TRANSFER-WALL", "inputs": ["m3 coefficient table", "support observer"], "output": "two-wall rational fan", "law": "roots 0 and 1/2; support is constant on all three open chambers"},
    ]
    shared = [
        {"schema": "GuardedFibreDescent", "instances": ["toric flag quotient", "Markov lumping", "Fourier alias quotient"], "guard": "observer is constant on every fibre"},
        {"schema": "CommonReceiverWithoutEquivalence", "instances": ["M24 amplification", "target-wall subdivision", "formal stack comparison"], "guard": "directed comparison does not manufacture inverse legs"},
        {"schema": "SupportWallConstructibility", "instances": ["m3 coefficient roots", "toric fan chambers", "automata guard strata"], "guard": "support constancy is weaker than metric continuation"},
        {"schema": "HigherHistoryRetention", "instances": ["bar words", "ternary tree homotopy", "fold provenance"], "guard": "coarsening retains the addressed history fibre"},
        {"schema": "ObserverSeparatedRank", "instances": ["Hausdorff/topological/spectral", "trace/kernel shape", "marked K0/Morita"], "guard": "observer agreement is not object equality"},
    ]
    interactions = seal({
        "schema": "Theory179-cross-lineage-interactions-v1",
        "multirank": multirank, "exact": exact, "shared_schemas": shared,
        "proposals": [
            {"id": "fractional-CW", "status": "sharply-obstructed-in-classical-finite-CW", "next": "retain filtered self-similar receiver"},
            {"id": "curved-Koszul", "status": "open", "next": "bar of second kind retaining W"},
            {"id": "mixed-Hodge-lift", "status": "open", "next": "S1-equivariant filtered comparison"},
            {"id": "external-Hodge-Kahler", "status": "open", "next": "cycle producer and inverse completion comparisons"},
        ],
    })

    commuting = [
        {"id": "cylinder-refine-x-incidence-boundary", "witness": "filtered realization"},
        {"id": "amplify-x-projection-attachment", "witness": "Kronecker chain transport"},
        {"id": "specialize-x-higher-transfer", "witness": "590 direct fibre comparisons"},
        {"id": "subdivide-x-support-observe", "witness": "three chamber checks"},
        {"id": "safe-fold-x-boundary", "witness": "explicit degree-one and degree-two chain maps"},
        {"id": "bar-truncate-x-window-compare", "witness": "local finite window stability"},
        {"id": "automata-propose-x-authority-retain", "witness": "checker remains external"},
    ]
    noncommuting = [
        {"id": "erase-orientation-before-toric-descent", "residual": "polygon curl or fibre variation"},
        {"id": "identify-marked-projections-before-amplify", "residual": "unequal positive K0 classes"},
        {"id": "replace-quartic-kernel-by-positive-kernel", "residual": "off-diagonal negative lobe"},
        {"id": "truncate-full-bar-before-global-claim", "residual": "next nonzero bar class"},
        {"id": "erase-relative-rank-before-fold", "residual": "rank-two/rank-three collision"},
    ]
    cells = seal({"schema": "Theory179-higher-cell-ledger-v1", "commuting": commuting,
                  "noncommuting": noncommuting,
                  "rule": "only explicit witnesses promote a square to a higher cell"})

    route_rows = [
        {"target": "rank 3/2", "routes": ["Hausdorff product", "hierarchical spectral zeta", "product heat exponent"], "identification": "rank coordinate only"},
        {"target": "half direction", "routes": ["equal Cantor child measure", "normalized half projection"], "identification": "trace shadow only"},
        {"target": "common coefficient receiver", "routes": ["LCM amplification", "marked projection rank"], "identification": "directed span, not direct equivalence"},
        {"target": "toric descent", "routes": ["fibre constancy", "common apartment", "obstruction homology"], "identification": "same finite client"},
        {"target": "higher transfer", "routes": ["closed ternary residual", "m3 plus dF3", "rational fibre base change"], "identification": "same comparison identity"},
        {"target": "full Koszul history", "routes": ["normalized bar", "polynomial tangent dual"], "identification": "linear generic receiver"},
        {"target": "relation search", "routes": ["typed fold", "Fiedler tension", "adaptive proposal", "exact checker"], "identification": "only checker proves"},
    ]
    routes = seal({"schema": "Theory179-proof-route-forest-v1", "routes": route_rows,
                   "policy": "all certified and failed paths remain addressable"})

    negatives = [
        {"name": "finite fractional-dimensional CW cell", "status": "obstructed", "reason": "finite CW cells have integer covering dimension"},
        {"name": "spectral rank determines topology", "status": "refuted", "reason": "3/2 carrier has topological dimension one"},
        {"name": "same heat exponent determines kernel", "status": "refuted", "reason": "hierarchical kernel is positive while quartic kernel has negative lobes"},
        {"name": "direct marked Morita equivalence for all denominators", "status": "refuted", "reason": "positive K0 classes differ"},
        {"name": "common target supplies inverse equivalence", "status": "refuted", "reason": "amplification legs are one-way"},
        {"name": "stacky torsion repairs dependent-root descent", "status": "refuted", "reason": "positive-rank fibre variation survives"},
        {"name": "subdivision erases polygon curl", "status": "refuted", "reason": "curl is subdivision invariant"},
        {"name": "partial automaton proves proposals", "status": "forbidden", "reason": "receiver-local checker owns authority"},
        {"name": "higher transfer without endpoint terms", "status": "refuted", "reason": "65 ternary residuals cease to be closed"},
        {"name": "higher transfer without Koszul sign", "status": "refuted", "reason": "four ternary residuals cease to be closed"},
        {"name": "finite bar cutoff is full bar", "status": "refuted", "reason": "one new class occurs in every next degree"},
        {"name": "linear theorem includes curved differential", "status": "refuted", "reason": "delta squared equals xy times identity"},
        {"name": "zero tangent mixed operator is HKR comparison", "status": "refuted", "reason": "Connes B has rank six on the truncated client"},
        {"name": "coarse untyped fold is safe", "status": "refuted", "reason": "it merges relative ranks two and three"},
        {"name": "spectral ranking is proof", "status": "forbidden", "reason": "it is heuristic prioritization only"},
        {"name": "classic Hodge or categorical Kahler solved", "status": "open", "reason": "cycle and inverse-completion ports remain absent"},
    ]
    negative = seal({"schema": "Theory179-negative-ledger-v1", "retained": negatives,
                     "count": len(negatives), "automatic_promotions": 0})

    lineage = {
        "RDIC": {"gain": "native filtered interval-times-Cantor 3/2 carrier with incidence and spectrum", "limit": "not a finite fractional CW complex"},
        "metrics": {"gain": "off-diagonal kernels, Hessian response, refinement and completion shape transport", "limit": "spectral rank does not fix positivity or metric shape"},
        "object_per_dimension": {"gain": "eleven-coordinate relative multirank and safe fold key", "limit": "coordinates are deliberately not totalized"},
        "Morita_factorization": {"gain": "full-object common M24 coefficient span", "limit": "no direct marked equivalence or spatial transport"},
        "toric": {"gain": "repair ladder, stacky index, fibre obstruction, and transfer support fan", "limit": "curl and positive-rank fibre variation persist"},
        "automata": {"gain": "prospective unrelated-target 3-positive/3-negative adjudication", "limit": "proposal-only authority"},
        "poly_CDGA": {"gain": "explicit m2/F2/m3/F3 polynomial comparison through arity three", "limit": "selected contraction is noncanonical"},
        "Koszul_loop_formal": {"gain": "guarded unbounded locally finite and full-bar receiver", "limit": "curved, S1, mixed, and filtered lifts remain open"},
        "Work2_fold": {"gain": "typed quotient chain maps and retained provenance fibres", "limit": "coarse rank erasure is unsafe"},
        "ETP_EML": {"gain": "new typed refinement, response-jet, and history ports", "limit": "analytic macros are not identified with incidence carriers"},
        "reflection_search": {"gain": "folded spectral tension produced an exact transfer-wall/toric theorem", "limit": "spectral score remains heuristic"},
        "external_benchmarks": {"gain": "finite normalized Hodge invariance and constructible wall client", "limit": "all three global external clients remain open"},
    }
    consequences = seal({"schema": "Theory179-lineage-consequences-v1", "lineages": lineage,
                         "strongest_theorems": ["native filtered 3/2 realization", "kernel-shape separator", "marked M24 common span", "76-entry m3 wall fan", "full linear bar"],
                         "self_catalytic_result": "spectral tension on the folded atlas exposed the exact higher-transfer/toric wall adapter"})

    theorem = seal({
        "schema": "Theory179-integrated-successor-theorem-v1",
        "components": {
            "fractional": "I times a quarter-scale binary Cantor set is a native filtered incidence carrier of Hausdorff and spectral rank 3/2 but topological rank 1",
            "heat": "equal dimension coordinates admit distinct signed kernels and response shapes",
            "coefficient": "M2, M4, M6, and M8 half-projection presentations have a common marked M24 amplification span but no direct positive marked equivalence",
            "toric": "dependent-root descent is governed by saturation, pulled-back walls, and fibre constancy; obstruction classes survive failed repairs",
            "higher": "the polynomial SDR supplies exact m2/F2/m3/F3 comparison data on 590 admissible triples and a two-wall support fan",
            "Koszul": "the source theorem and explicit full bar close the linear locally finite receiver while curved and mixed lifts remain residuals",
            "search": "typed fold plus spectral tension proposes; receiver-local reconstruction promotes",
        },
        "schemas": [row["schema"] for row in shared],
        "authority": "native calculations, source-scoped theorem ingestion, heuristic proposals, and external benchmarks remain separately typed",
        "external_conjectures_solved": 0,
    })

    panel = {
        "schema": "Theory179-integration-panel-v1", "theory": 179,
        "claim_range": [249, 260],
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "interactions": {"path": INTERACTIONS.name, "digest": interactions["digest"]},
        "higher_cells": {"path": CELLS.name, "digest": cells["digest"]},
        "proof_routes": {"path": ROUTES.name, "digest": routes["digest"]},
        "negative": {"path": NEGATIVE.name, "digest": negative["digest"]},
        "consequences": {"path": CONSEQUENCES.name, "digest": consequences["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "nine_prior_panels_green": len(panels) == 9 and all(row["failures"] == 0 for row in panels),
        "all_prior_panels_valid": all(valid_digest(row) for row in panels),
        "eleven_multirank_coordinates": len(multirank["coordinates"]) == 11,
        "nine_exact_interactions": len(exact) == 9,
        "five_shared_schemas": len(shared) == 5,
        "seven_commuting_cells": len(commuting) == 7,
        "five_noncommuting_controls": len(noncommuting) == 5,
        "seven_proof_route_targets": len(route_rows) == 7,
        "sixteen_negative_boundaries": len(negatives) == 16,
        "twelve_lineages": len(lineage) == 12,
        "fractional_separator_retained": len(fractional["separators"]) == 4,
        "mixed_response_zero": jets["mixed_response"] == 0,
        "shape_not_curvature_overclaim": not kernels["curvature_claim"],
        "common_amplification_24": span["common_size"] == 24 and span["common_projection_rank"] == 12,
        "toric_positive_and_negative": toric["repairable"]["fibre_constant"] and not toric["incompatible"]["fibre_constant"],
        "positive_rank_obstruction": obstruction["fibre_class"]["incompatible_rank"] == 2,
        "partial_automaton_no_sink": automata["sink_state"] is None,
        "prospective_split_balanced": adjudication["positive_count"] == adjudication["negative_count"] == 3,
        "transfer_three_fibres": len(transfer["fibres"]) == 3 and all(row["direct_comparison_matches"] == 590 for row in transfer["fibres"]),
        "hostile_transfer_controls_reject": transfer_hostile["all_rejected"],
        "full_bar_unbounded": bar["Tor_rank_formula"].endswith("n>=0"),
        "mixed_lift_open": mixed["S1_lift_status"].startswith("open"),
        "fold_chain_map": fold["quotient_boundary_square_zero"] and fold["provenance_retained"],
        "spectral_only_heuristic": spectral["authority"] == "heuristic prioritization only",
        "two_transfer_walls": walls["roots"] == ["0", "1/2"],
        "no_external_conjecture_claim": benchmark["external_conjectures_solved"] == theorem["external_conjectures_solved"] == 0,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return (finalize_panel(panel, checks), theorem, interactions, cells,
            routes, negative, consequences)


def write_outputs(values):
    panel, *items = values
    for path, value in zip((PANEL, THEOREM, INTERACTIONS, CELLS, ROUTES,
                            NEGATIVE, CONSEQUENCES), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=249, phase="integration",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    else:
        for path, value in zip((PANEL, THEOREM, INTERACTIONS, CELLS, ROUTES,
                                NEGATIVE, CONSEQUENCES), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]},
                     sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
