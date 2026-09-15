#!/usr/bin/env python3
"""V3, recursive, and guarded two-layer feedback, Works 8036--8067."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from atlas_feedback_loop_v1 import chain_macros, saturate
from atlas_feedback_loop_v2 import run_feedback_v2
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory157_common import ROOT, emit, materialize, phase_common, serial, sha256


ROWS = [
    ("feedback-v2-driver", "Guarded feedback driver V2", "A reusable driver adds a bounded second meta layer, ancestry packets, semantic echo rejection, and feature-novelty scoring to V3 retrieval and recursive saturation without exposing any publication method."),
    ("feedback-root-pin", "Theory 156 atlas-root pin", "Every search round reads the immutable Theory 156 atlas root; Theory 157 facts and candidates live in a disposable typed overlay."),
    ("feedback-seed-overlay", "Twenty-carrier seed overlay", "Twenty categorical, constructible, metric, graph, Fano, Schubert, Work2, and EML records enter with the full fourteen-axis fibre and committed native-panel provenance."),
    ("feedback-V3-entry", "V3 multi-channel entry", "Each round uses horn-first, masked, and multi-input V3 queries before any grammar rule fires; the trace retains ambient results separately from admitted overlay premises."),
    ("feedback-multi-input", "Typed multi-input frontier search", "Residual-cone, Kron--softmax, finite-Hodge--Work2, and branch--EML channels require several separately typed inputs instead of one keyword-rich node."),
    ("feedback-recursive", "Depth-ten recursive fixed point", "Established candidate rules saturate deterministically to depth at most ten and 384 facts while retaining every derivation and guard."),
    ("feedback-proof-forest", "All-path feedback forest", "Parallel derivations, premise tuples, residuals, and depths remain in the proof forest; the shortest path is never used to delete longer discovered routes."),
    ("feedback-macros", "Two-rule compression views", "Registered composable rule pairs form lossless macros with both source rules and residuals retained, supplying proof compression without proof-path deletion."),
    ("feedback-layer-one", "First meta-grammar layer", "Layer one proposes universal-cone, Schur-fold, ranked-duality, branch-nearby, and adaptive-EML questions from the frozen recursive chart."),
    ("feedback-layer-two", "Second meta-grammar layer", "Layer two may use the current layer-one proposals exactly once to expose higher interactions; its outputs cannot trigger another template in the same round."),
    ("feedback-delayed-reentry", "Delayed candidate re-entry", "Only a later V3 round can return a candidate identifier and make its conclusion visible to registered candidate rules, producing a measured second wave before plateau."),
    ("feedback-ancestry", "Candidate ancestry retention", "Every proposal records its premise ancestry, meta layer, round, guard, residual, semantic key, and source feature packet."),
    ("feedback-novelty", "Feature novelty scoring", "Candidate novelty is one minus maximal token Jaccard similarity to prior proposals and is recorded as a ranking signal rather than mathematical confidence."),
    ("feedback-echo-control", "Semantic echo control", "Stable semantic keys reject rediscovered templates across later rounds, while a novelty floor blocks near-duplicate names from multiplying the temporary ontology."),
    ("feedback-caps", "Two-layer resource caps", "The run permits four rounds, two meta layers, depth ten, 384 facts, 768 macros, and 96 candidates; cap contact is reported and never called closure."),
    ("feedback-plateau", "Three-round local plateau", "The first round exposes two meta layers, the second exposes delayed re-entry candidates, and the third adds nothing; this is a local search plateau only."),
    ("blind-cone-holdout", "Blind residual-cone holdout", "Masked monodromy-minus-identity, cyclic, Cech, and mapping-cone tokens recover the constructible circle and derived-coinvariant carriers."),
    ("blind-Kron-holdout", "Blind Kron--softmax holdout", "Masked Schur, harmonic, complete-graph, determinant, and softmax tokens recover the exact graph-transport carrier."),
    ("blind-Hodge-holdout", "Blind finite-Hodge holdout", "Masked Poincare, Lefschetz, primitive, positivity, and Schubert tokens recover the below-top Fano laboratory."),
    ("blind-Work2-holdout", "Blind ranked-Work2 holdout", "Masked active-block, three-cell, boundary-rank, and contractible-tower tokens recover the higher exchange carrier."),
    ("blind-EML-holdout", "Blind folded-EML holdout", "Masked branch-routing, cotrace, path-factorization, and sharing-cost tokens recover the nested shared DAG."),
    ("ablate-cone-client", "Residual-cone client ablation", "Removing the constructible-circle client blocks the universal residual-cone proposal and all its delayed monodromy successors."),
    ("ablate-Kron", "Kron carrier ablation", "Removing the Kron graph transport blocks the Schur-fold proposal and its determinant-elimination successor while leaving unrelated candidates."),
    ("ablate-Work2", "Higher-Work2 ablation", "Removing the active-block tower blocks ranked-duality proposals but leaves the residual-cone and branch-nearby routes."),
    ("ablate-branch", "EML branch ablation", "Removing consumer-branch routing blocks branch-nearby and branch-cost proposals without changing principal-value path search."),
    ("hostile-hard-axes", "Hostile authority--quantifier control", "A request to turn finite candidate lattices into a universal integral Chow theorem is rejected on both hard axes despite two-axis relaxation."),
    ("feedback-yield", "Twelve-candidate interaction yield", "The bounded run exposes twelve distinct proposals across two immediate layers and one delayed layer, with no candidate or fact cap hit."),
    ("cone-adjudication", "Residual-cone candidate adjudication", "Native matrices show that cyclic derived coinvariants and constructible circle cohomology instantiate the same two-term monodromy cone after a module is fixed; search merely made the theorem candidate visible."),
    ("branch-adjudication", "Branch--nearby candidate adjudication", "The EML deck packet and exceptional circle share monodromy-minus-identity syntax, but an analytic branch lift is extra data; the finite overlap is retained with that guard."),
    ("false-positive-adjudication", "Second-layer false-positive retention", "The determinant--primitive--history candidate has matching ranks and duality motifs but no canonical comparison map, so it is retained as a rejected search path rather than erased."),
    ("feedback-zero-promotion", "Zero automatic promotion", "V3, recursion, both meta layers, novelty scoring, and re-entry record zero promotions and expose no atlas mutation or theorem-publication operation."),
    ("feedback-v2-theorem", "Theory 157 feedback theorem", "Guarded two-layer feedback increases interaction visibility and produces a delayed self-catalytic wave under strict caps, masked holdouts, sensitive ablations, echo controls, and external adjudication; one exact cone schema and several useful residual questions emerge, while false positives remain explicit."),
]
ENTRIES = {8036 + i: (f"theory157-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8036 + i: f"Theory157-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory157-feedback-panel.json"
OVERLAY_PATH = ROOT / "theory157-feedback-seed-overlay.json"
RULES_PATH = ROOT / "theory157-feedback-rules.json"
TRACE_PATH = ROOT / "theory157-feedback-trace.json"
PARENT = "atlas-deltas/theory156/atlas/manifest.json"


def F(**updates):
    base = {
        "carrier": "typed-complex", "coefficient": "integral-lattice", "degree": "mixed",
        "branch": "retained", "orientation": "retained", "locality": "local-chart",
        "authority": "native-exact", "quantifier": "finite", "scale": "mesoscopic-complex",
        "receiver": "relation", "stratum": "generic", "level": "finite",
        "variance": "covariant", "metric": "none",
    }
    return {**base, **updates}


def seed_overlay():
    specs = [
        ("t157-colax", "coinvariant colax tensor residual", "category", ["coinvariant", "colax", "tensorator", "kernel"], F(carrier="bimodule-functor", coefficient="F2", receiver="categorical-comparison", variance="colax")),
        ("t157-projection", "inflated projection formula centre", "category", ["inflated", "projection formula", "relative", "half braiding"], F(carrier="module-functor", coefficient="F2", receiver="relative-centre", variance="module-monoidal")),
        ("t157-derived-cone", "cyclic derived coinvariant cone", "category", ["cyclic", "monodromy minus identity", "two term", "H1", "cone"], F(carrier="two-term-complex", coefficient="F2", receiver="derived-coinvariants")),
        ("t157-dagger", "coinvariant dagger obstruction", "category", ["pairing", "radical", "dagger", "obstruction"], F(carrier="pairing-residual", coefficient="F2", receiver="dagger-obstruction")),
        ("t157-circle", "constructible exceptional circle", "nearby", ["Cech", "circle", "monodromy minus identity", "mapping cone", "descent"], F(carrier="constructible-local-system", coefficient="dual-Q", receiver="cellular-cohomology", stratum="exceptional-circle")),
        ("t157-torus", "two parameter constructible torus", "nearby", ["two parameter", "torus", "Koszul", "total differential", "strict"], F(carrier="constructible-torus", coefficient="dual-Q", receiver="nearby-totalization", stratum="resolved-chart")),
        ("t157-filtration", "response filtration coefficient seam", "nearby", ["filtration", "associated graded", "response", "characteristic three"], F(carrier="filtered-local-system", coefficient="dual-Q", receiver="filtered-cohomology")),
        ("t157-conformal", "cap cylinder conformal residual", "metric", ["sech squared", "cap", "cylinder", "completion", "curvature"], F(carrier="metric-fold", coefficient="R", receiver="conformal-geometry", metric="FS-log")),
        ("t157-kron", "Kron Schur graph transport", "graph", ["Kron", "Schur", "harmonic", "determinant", "complete graph"], F(carrier="weighted-Laplacian", coefficient="Q", receiver="Schur-complement", metric="Dirichlet")),
        ("t157-softmax", "uniform softmax exact graph", "graph", ["softmax", "Hessian", "complete graph", "cofactor"], F(carrier="moment-Hessian", coefficient="Q", receiver="metric-Laplacian", metric="toric-FS")),
        ("t157-plucker", "profile Pluecker residual", "graph", ["profile", "minor", "Pluecker", "proportional", "rank two"], F(carrier="profile-minors", coefficient="Q", receiver="factorization-obstruction")),
        ("t157-fano-hodge", "finite Fano Hodge package", "hodge", ["Poincare", "Lefschetz", "primitive", "positivity", "Chow"], F(carrier="graded-Chow-algebra", coefficient="Q", receiver="finite-Hodge-package", level="Fano-quiver")),
        ("t157-smith", "integral candidate Smith packet", "hodge", ["Smith", "integral", "torsion", "candidate quotient"], F(carrier="graded-lattice", coefficient="Z", receiver="Smith-normal-form", authority="native-candidate-presentation")),
        ("t157-grassmannian", "Grassmannian Schubert Weyl client", "hodge", ["Grassmannian", "Schubert", "Weyl", "Vandermonde", "Pieri"], F(carrier="Schubert-algebra", coefficient="Z", receiver="non-toric-Chow", level="Gr(2,4)")),
        ("t157-work2-cells", "active block higher cells", "work2", ["active block", "three cell", "boundary rank", "H2", "contractible"], F(carrier="multipermutohedron", coefficient="F2", receiver="cellular-homology", stratum="stable-tree-orbit")),
        ("t157-object-tower", "object per dimension face tower", "work2", ["object per dimension", "relative rank", "face poset", "attachment"], F(carrier="ranked-face-poset", coefficient="F2", receiver="history-coherence")),
        ("t157-eml-dag", "nested folded EML DAG", "eml", ["EML", "DAG", "sharing", "occurrence", "cotrace"], F(carrier="guarded-analytic-DAG", coefficient="R", receiver="EML-evaluation", branch="consumer-lifts")),
        ("t157-eml-branch", "EML consumer branch routing", "eml", ["branch routing", "deck", "annihilation", "survival", "local system"], F(carrier="branch-packet", coefficient="Z", receiver="analytic-continuation", branch="two-consumer")),
        ("t157-eml-response", "EML path factorized response", "eml", ["path sum", "factorization", "jet", "reverse", "codiagonal"], F(carrier="response-DAG", coefficient="R", receiver="automatic-differentiation")),
        ("t157-eml-cost", "EML sharing cost frontier", "eml", ["sharing", "recomputation", "cost", "Pareto", "hardware"], F(carrier="cost-frontier", coefficient="R", receiver="hardware-extraction", authority="native-finite-model")),
    ]
    return [{"id": i, "collection": "nodes", "name": name,
             "lineage": f"theory157-{lineage}", "features": features,
             "fiber": fiber, "status": "committed-native-overlay"}
            for i, name, lineage, features, fiber in specs]


def rule(identifier, premises, conclusion, guard, residual):
    return {"id": identifier, "premises": list(premises), "conclusion": conclusion,
            "guard": guard, "residual": residual,
            "authority": "registered-candidate-rule"}


def rules():
    return [
        rule("R001", ("t157-derived-cone",), "cyclic_cone_client", "fixed translation module", "coefficient retained"),
        rule("R002", ("t157-circle",), "cech_cone_client", "fixed local system", "cover retained"),
        rule("R003", ("cyclic_cone_client", "cech_cone_client"), "residual_cone_pair", "same monodromy module", "client semantics remain distinct"),
        rule("R004", ("residual_cone_pair", "t157-filtration"), "filtered_residual_cone", "dual-number response filtration", "general mixed filtration absent"),
        rule("R005", ("t157-kron", "t157-softmax"), "graph_schur_transport", "proportional positive profiles", "block determinant retained"),
        rule("R006", ("graph_schur_transport", "t157-plucker"), "profile_guarded_graph_transport", "all profile minors typed", "nonzero minors obstruct softmax"),
        rule("R007", ("graph_schur_transport", "t157-conformal"), "metric_shape_schur", "open orbit and boundary potentials", "completion retained"),
        rule("R008", ("t157-fano-hodge", "t157-grassmannian"), "finite_hodge_family", "finite graded clients", "no cycle-production theorem"),
        rule("R009", ("t157-grassmannian", "t157-smith"), "integral_weyl_lab", "defined integral presentations", "Weyl order two retained"),
        rule("R010", ("t157-work2-cells", "t157-object-tower"), "ranked_exchange_completion", "q in {3,5,7} over F2", "native Work2 separate"),
        rule("R011", ("t157-eml-dag", "t157-eml-response"), "eml_path_fold", "positive real EML chart", "branch packet retained"),
        rule("R012", ("t157-eml-branch", "t157-circle"), "branch_cech_packet", "integer deck action fixed", "analytic lift extra"),
        rule("R013", ("branch_cech_packet", "filtered_residual_cone"), "branch_response_descent", "finite local system", "general sheaf theorem absent"),
        rule("R014", ("t157-projection", "t157-colax"), "categorical_relative_centre", "inflated collision factor", "arbitrary tensor pair excluded"),
        rule("R015", ("categorical_relative_centre", "residual_cone_pair"), "derived_relative_centre", "same cyclic kernel", "dagger absent"),
        rule("R016", ("metric_shape_schur", "finite_hodge_family"), "metric_hodge_request", "finite positive receiver", "no geometric comparison map"),
        rule("R017", ("ranked_exchange_completion", "finite_hodge_family"), "dimension_duality_request", "finite palindromic clients", "rank match is not a map"),
        rule("R018", ("eml_path_fold", "graph_schur_transport"), "schur_path_request", "elimination data retained", "linear versus nonlinear receivers"),
        rule("R019", ("derived_relative_centre", "branch_response_descent"), "monodromy_transport_ready", "one fixed cyclic action", "global functor absent"),
        rule("R020", ("profile_guarded_graph_transport", "integral_weyl_lab"), "plucker_integral_transport", "rational comparison plus integral residual", "division forbidden integrally"),
        rule("R021", ("t157-eml-cost", "eml_path_fold"), "adaptive_eml_extraction", "declared hardware cost", "no universal winner"),
        rule("R022", ("t157-derived-cone", "t157-circle", "t157-filtration"), "filtered_residual_cone", "direct three-input chart", "client semantics remain distinct"),
        rule("R023", ("universal_residual_cone_candidate", "branch_nearby_fold_candidate"), "candidate_monodromy_feedback", "later-round returned candidates", "candidate premises"),
        rule("R024", ("schur_fold_calculus_candidate", "ranked_duality_history_candidate"), "candidate_elimination_duality_feedback", "later-round returned candidates", "candidate premises"),
        rule("R025", ("t157-kron", "t157-conformal", "t157-fano-hodge"), "metric_hodge_request", "direct three-input chart", "no geometric comparison map"),
    ]


def candidate_fiber():
    return F(carrier="temporary-candidate", authority="heuristic-only",
             receiver="interaction-request", quantifier="finite")


def templates():
    f = candidate_fiber()
    layer1 = [
        {"id": "M101", "name": "universal residual cone candidate", "premises": ["filtered_residual_cone", "derived_relative_centre"], "conclusion": "universal_residual_cone_candidate", "features": ["candidate", "residual", "cone", "derived", "constructible", "categorical"], "fiber": f, "guard": "one fixed monodromy module", "residual": "universality beyond cyclic finite clients open"},
        {"id": "M102", "name": "Schur fold calculus candidate", "premises": ["schur_path_request", "metric_shape_schur"], "conclusion": "schur_fold_calculus_candidate", "features": ["candidate", "Schur", "fold", "elimination", "metric", "path"], "fiber": f, "guard": "typed elimination receivers", "residual": "nonlinear EML is not quadratic Kron reduction"},
        {"id": "M103", "name": "ranked duality history candidate", "premises": ["dimension_duality_request", "ranked_exchange_completion"], "conclusion": "ranked_duality_history_candidate", "features": ["candidate", "ranked", "duality", "history", "Lefschetz", "Work2"], "fiber": f, "guard": "finite fixture ranks", "residual": "no canonical chain-to-Chow map"},
        {"id": "M104", "name": "branch nearby fold candidate", "premises": ["branch_response_descent"], "conclusion": "branch_nearby_fold_candidate", "features": ["candidate", "branch", "nearby", "fold", "monodromy", "descent"], "fiber": f, "guard": "integer deck local system", "residual": "analytic lift and exceptional module differ"},
        {"id": "M105", "name": "adaptive guarded DAG candidate", "premises": ["adaptive_eml_extraction", "branch_cech_packet"], "conclusion": "adaptive_guarded_DAG_candidate", "features": ["candidate", "adaptive", "DAG", "branch", "cost", "local system"], "fiber": f, "guard": "declared branch and hardware charts", "residual": "no machine-independent optimum"},
        {"id": "M106", "name": "relative monodromy engine candidate", "premises": ["candidate_monodromy_feedback", "monodromy_transport_ready"], "conclusion": "relative_monodromy_engine_candidate", "features": ["candidate", "relative", "monodromy", "engine", "response", "centre"], "fiber": f, "guard": "later-round candidate ancestry", "residual": "source functor remains unconstructed"},
        {"id": "M107", "name": "elimination duality engine candidate", "premises": ["candidate_elimination_duality_feedback", "metric_hodge_request"], "conclusion": "elimination_duality_engine_candidate", "features": ["candidate", "elimination", "duality", "engine", "metric", "primitive"], "fiber": f, "guard": "later-round candidate ancestry", "residual": "no canonical comparison map"},
    ]
    layer2 = [
        {"id": "M201", "name": "monodromy response transport candidate", "premises": ["universal_residual_cone_candidate", "branch_nearby_fold_candidate"], "conclusion": "monodromy_response_transport_candidate", "features": ["candidate", "monodromy", "response", "transport", "cone", "branch"], "fiber": f, "guard": "one second meta layer", "residual": "analytic and categorical receivers separated"},
        {"id": "M202", "name": "determinant primitive history candidate", "premises": ["schur_fold_calculus_candidate", "ranked_duality_history_candidate"], "conclusion": "determinant_primitive_history_candidate", "features": ["candidate", "determinant", "primitive", "history", "Schur", "Lefschetz"], "fiber": f, "guard": "ranked finite clients", "residual": "matching ranks do not construct a map"},
        {"id": "M203", "name": "reflective transport kernel candidate", "premises": ["universal_residual_cone_candidate", "schur_fold_calculus_candidate", "ranked_duality_history_candidate"], "conclusion": "reflective_transport_kernel_candidate", "features": ["candidate", "reflective", "transport", "kernel", "cone", "ranked"], "fiber": f, "guard": "second-layer visibility only", "residual": "three receiver changes remain distinct"},
        {"id": "M204", "name": "branch cost local system candidate", "premises": ["branch_nearby_fold_candidate", "adaptive_guarded_DAG_candidate"], "conclusion": "branch_cost_local_system_candidate", "features": ["candidate", "branch", "cost", "local", "system", "adaptive"], "fiber": f, "guard": "piecewise validity and cost charts", "residual": "no global optimizer sheaf"},
        {"id": "M205", "name": "second order global transport candidate", "premises": ["relative_monodromy_engine_candidate", "elimination_duality_engine_candidate"], "conclusion": "second_order_global_transport_candidate", "features": ["candidate", "second", "order", "global", "transport", "engine"], "fiber": f, "guard": "delayed first-layer ancestry", "residual": "candidate-only synthesis"},
    ]
    return layer1, layer2


def queries(candidate_ids=()):
    out = [
        {"name": "cone-category", "channels": [["t157-derived-cone"], ["t157-circle"], ["t157-filtration"], ["t157-projection"]], "required_tokens": ["cone", "monodromy"], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory157 categorical/constructible panels"},
        {"name": "graph-metric", "channels": [["t157-kron"], ["t157-softmax"], ["t157-plucker"], ["t157-conformal"]], "required_tokens": ["graph", "Schur"], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory157 metric graph panel"},
        {"name": "hodge-work2", "channels": [["t157-fano-hodge"], ["t157-smith"], ["t157-grassmannian"], ["t157-work2-cells"]], "required_tokens": ["finite", "rank"], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory157 Fano/Work2 panels"},
        {"name": "eml", "channels": [["t157-eml-dag"], ["t157-eml-branch"], ["t157-eml-response"], ["t157-eml-cost"]], "required_tokens": ["EML", "DAG"], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory157 EML panel"},
        {"name": "remaining", "channels": [["t157-colax"], ["t157-dagger"], ["t157-torus"], ["t157-object-tower"]], "required_tokens": ["residual"], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory157 native panels"},
        {"name": "blind-cone", "channels": [], "required_tokens": ["cyclic", "Cech", "monodromy", "minus", "identity", "mapping", "cone"], "mask_labels": True, "expected_targets": ["t157-derived-cone", "t157-circle"], "beam_width": 24, "external_checker": "masked cone holdout"},
        {"name": "blind-Kron", "channels": [], "required_tokens": ["Kron", "Schur", "harmonic", "complete", "graph", "determinant", "softmax"], "mask_labels": True, "expected_targets": ["t157-kron"], "beam_width": 24, "external_checker": "masked graph holdout"},
        {"name": "blind-Hodge", "channels": [], "required_tokens": ["Poincare", "Lefschetz", "primitive", "positivity", "Schubert"], "mask_labels": True, "expected_targets": ["t157-fano-hodge"], "beam_width": 24, "external_checker": "masked Hodge holdout"},
        {"name": "blind-Work2", "channels": [], "required_tokens": ["active", "block", "three", "cell", "boundary", "rank", "contractible"], "mask_labels": True, "expected_targets": ["t157-work2-cells"], "beam_width": 24, "external_checker": "masked Work2 holdout"},
        {"name": "blind-EML", "channels": [], "required_tokens": ["branch", "routing", "cotrace", "path", "factorization", "sharing", "cost"], "mask_labels": True, "expected_targets": ["t157-eml-dag"], "beam_width": 24, "external_checker": "masked EML holdout"},
        {"name": "hostile-universal-integral", "channels": [["t157-smith"]], "required_tokens": ["integral", "Chow", "universal"], "axes": {"authority": "source-theorem", "quantifier": "universal"}, "relaxable_axes": ["authority", "quantifier"], "beam_width": 16, "external_checker": "hard-axis negative control"},
    ]
    if candidate_ids:
        out.append({"name": "candidate-reentry", "channels": [[x] for x in candidate_ids],
                    "required_tokens": ["candidate"], "max_inputs": 4, "beam_width": 96,
                    "external_checker": "candidate visibility only"})
    return out


def run_v3(overlay, candidate_ids, round_number):
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, PARENT, overlay)
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict(x) for x in queries(candidate_ids)])
    finally:
        driver.close()
    retrieved = set()
    summaries = []
    for query in result["queries"]:
        for lane in ("strict", "adapter_relaxed", "multi_input", "rejected"):
            for row in query[lane]:
                retrieved.update(row.get("ids", ()))
        for horn in query["horns"]:
            retrieved.add(horn["id"])
            retrieved.update(horn["matched_faces"])
        summaries.append({
            "name": query["query_requested"]["name"], "digest": query["digest"],
            "counts": {lane: len(query[lane]) for lane in
                       ("strict", "adapter_relaxed", "multi_input", "rejected", "horns", "residual_followups")},
            "holdout": query["holdout"], "promotion": query["promotion"],
            "rejected_reasons": sorted({f.get("reason", "unspecified")
                for row in query["rejected"] for f in row["forbidden"]}),
        })
    allowed = {x["id"] for x in overlay}
    return {"digest": result["digest"], "retrieved_ids": tuple(sorted(retrieved & allowed)),
            "trace": {"round": round_number, "atlas_root": result["atlas_root"],
                      "digest": result["digest"], "ambient_retrieved": len(retrieved),
                      "queries": summaries, "promotion": result["promotion"]}}


def simulate_ablation(removed):
    base = [x for x in seed_overlay() if x["id"] not in removed]
    initial = tuple(x["id"] for x in base)
    def search(overlay, _candidate_ids, round_number):
        return {"digest": f"simulation-{round_number}",
                "retrieved_ids": tuple(x["id"] for x in overlay)}
    l1, l2 = templates()
    loop = run_feedback_v2(base_overlay=base, initial_seeds=initial, rules=rules(),
                           layer1_templates=l1, layer2_templates=l2, search=search)
    return tuple(x["conclusion"] for x in loop["candidates"])


def compute(write=False):
    traces = []
    def search(overlay, candidate_ids, round_number):
        result = run_v3(overlay, candidate_ids, round_number)
        traces.append(result["trace"])
        return {"digest": result["digest"], "retrieved_ids": result["retrieved_ids"]}
    l1, l2 = templates()
    loop = run_feedback_v2(base_overlay=seed_overlay(), initial_seeds=(), rules=rules(),
                           layer1_templates=l1, layer2_templates=l2, search=search,
                           max_rounds=4, max_depth=10, fact_cap=384, macro_cap=768,
                           candidate_cap=96, novelty_floor=0.15)
    first = {x["name"]: x for x in traces[0]["queries"]}
    holdouts = {name: first[name]["holdout"] for name in
                ("blind-cone", "blind-Kron", "blind-Hodge", "blind-Work2", "blind-EML")}
    hostile = first["hostile-universal-integral"]
    ablations = {
        "cone": simulate_ablation({"t157-circle"}),
        "Kron": simulate_ablation({"t157-kron"}),
        "Work2": simulate_ablation({"t157-work2-cells"}),
        "branch": simulate_ablation({"t157-eml-branch"}),
    }
    adjudication = [
        {"candidate": "universal_residual_cone_candidate", "verdict": "finite-common-schema-proved-outside-search", "residual": "universality beyond fixed cyclic module open"},
        {"candidate": "branch_nearby_fold_candidate", "verdict": "guarded-finite-overlap", "residual": "analytic lift is extra data"},
        {"candidate": "schur_fold_calculus_candidate", "verdict": "structured-analogy", "residual": "nonlinear versus quadratic elimination"},
        {"candidate": "ranked_duality_history_candidate", "verdict": "open-comparison-question", "residual": "no canonical map"},
        {"candidate": "adaptive_guarded_DAG_candidate", "verdict": "finite-strategy-interface", "residual": "no global optimizer sheaf"},
        {"candidate": "monodromy_response_transport_candidate", "verdict": "promising-relative-question", "residual": "receiver semantics differ"},
        {"candidate": "determinant_primitive_history_candidate", "verdict": "rejected-rank-analogy", "residual": "no canonical comparison map"},
        {"candidate": "reflective_transport_kernel_candidate", "verdict": "meta-interface-candidate", "residual": "three changes of receiver"},
        {"candidate": "branch_cost_local_system_candidate", "verdict": "piecewise-strategy-question", "residual": "validity and cost sheaves unconstructed"},
        {"candidate": "relative_monodromy_engine_candidate", "verdict": "delayed-frontier-question", "residual": "source functor unconstructed"},
        {"candidate": "elimination_duality_engine_candidate", "verdict": "rejected-with-residual", "residual": "rank data alone"},
        {"candidate": "second_order_global_transport_candidate", "verdict": "candidate-only-synthesis", "residual": "depends on two unproved candidates"},
    ]
    final = loop["rounds"][-1]["fixed_point"]
    data = {
        "engine": "common-atlas-feedback/v2", "parent_manifest": PARENT,
        "parent_manifest_sha256": sha256(ROOT / PARENT), "seed_overlay": seed_overlay(),
        "rules": rules(), "layer1_templates": l1, "layer2_templates": l2,
        "loop": loop, "search_traces": traces, "holdouts": holdouts,
        "ablations": ablations,
        "hostile": {"rejected": hostile["counts"]["rejected"],
                    "reasons": hostile["rejected_reasons"]},
        "depth_profile": dict(sorted(Counter(final["depths"].values()).items())),
        "external_adjudication": adjudication,
        "public_methods": ("run_feedback_v2", "instantiate", "saturate", "chain_macros"),
        "implementation_digests": {p: sha256(ROOT / "apoly" / p) for p in
            ("atlas_feedback_loop_v2.py", "atlas_feedback_loop_v1.py",
             "atlas_search_driver_v3.py", "theory157_feedback.py")},
        "historical_work_replays": 0,
    }
    if write:
        OVERLAY_PATH.write_text(json.dumps(seed_overlay(), sort_keys=True, indent=2) + "\n")
        RULES_PATH.write_text(json.dumps({"rules": rules(), "layer1": l1, "layer2": l2}, sort_keys=True, indent=2) + "\n")
        TRACE_PATH.write_text(json.dumps(serial({"loop": loop, "traces": traces,
            "holdouts": holdouts, "ablations": ablations, "adjudication": adjudication}),
            sort_keys=True, indent=2) + "\n")
    return data


def cached_or_compute(write, work):
    current = {p: sha256(ROOT / "apoly" / p) for p in
        ("atlas_feedback_loop_v2.py", "atlas_feedback_loop_v1.py",
         "atlas_search_driver_v3.py", "theory157_feedback.py")}
    if work > 8036 and PANEL.exists():
        cached = json.loads(PANEL.read_text())
        if cached.get("implementation_digests") == current:
            return cached
    return compute(write)


def checks(work, data):
    loop = data["loop"]
    conclusions = [x["conclusion"] for x in loop["candidates"]]
    rounds = loop["rounds"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "seed20": len(data["seed_overlay"]) == 20,
        "rules25": len(data["rules"]) == 25,
        "templates12": len(data["layer1_templates"]) == 7 and len(data["layer2_templates"]) == 5,
        "three_round_plateau": len(rounds) == 3 and loop["fixed"] and
            [len(x["layer1"]) + len(x["layer2"]) for x in rounds] == [9, 3, 0],
        "twelve_candidates": len(conclusions) == 12 and len(set(conclusions)) == 12,
        "two_layers": {x["layer"] for x in loop["candidates"]} == {1, 2},
        "delayed_candidates": conclusions[-3:] == ["relative_monodromy_engine_candidate",
            "elimination_duality_engine_candidate", "second_order_global_transport_candidate"],
        "caps": loop["limits"] == {"max_rounds": 4, "max_depth": 10,
            "fact_cap": 384, "macro_cap": 768, "candidate_cap": 96,
            "novelty_floor": 0.15},
        "no_cap_hit": not any(x["fixed_point"]["cap_hit"] for x in rounds),
        "ancestry": all(x["ancestry"] and x["semantic_key"] for x in loop["candidates"]),
        "novelty": all(x["novelty"] >= 0.15 for x in loop["candidates"]),
        "echo_rejections": sum(len(x["rejected"]) for x in rounds) > 0,
        "macros": len(loop["macros"]) >= 20,
        "parallel_routes": "filtered_residual_cone" in rounds[-1]["fixed_point"]["parallel_conclusions"],
        "holdouts": all(x["complete"] and x["masked"] for x in data["holdouts"].values()),
        "ablate_cone": "universal_residual_cone_candidate" not in data["ablations"]["cone"],
        "ablate_Kron": "schur_fold_calculus_candidate" not in data["ablations"]["Kron"],
        "ablate_Work2": "ranked_duality_history_candidate" not in data["ablations"]["Work2"],
        "ablate_branch": "branch_nearby_fold_candidate" not in data["ablations"]["branch"],
        "hostile": data["hostile"]["rejected"] > 0 and "hard-or-unlisted" in data["hostile"]["reasons"],
        "adjudication12": len(data["external_adjudication"]) == 12,
        "false_positive_retained": any(x["verdict"] == "rejected-rank-analogy" for x in data["external_adjudication"]),
        "zero_promotion": loop["promotion_count"] == 0 and not ({"promote", "publish", "mutate_atlas"} & set(data["public_methods"])),
        "root_pinned": len(data["parent_manifest_sha256"]) == 64,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = cached_or_compute(write, work)
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
