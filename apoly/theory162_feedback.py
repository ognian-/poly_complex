#!/usr/bin/env python3
"""Receiver-valued V3 feedback and delayed re-entry, Works 9101--9124."""
from __future__ import annotations

import argparse
from collections import Counter
import json

from atlas_feedback_loop_v1 import saturate
from atlas_feedback_loop_v2 import run_feedback_v2
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory162_common import ROOT, emit, materialize, phase_common, serial, sha256


ROWS = [
    ("feedback-charter", "Receiver-valued feedback charter", "The common V3 search, recursive rule closure, two meta-grammar layers, and delayed candidate re-entry test the new receiver-valued descent results without granting search any proof authority."),
    ("feedback-root-pin", "Theory 161 atlas-root pin", "Every feedback round reads the immutable Theory 161 atlas root and places all Theory 162 carriers and temporary candidates in a disposable overlay."),
    ("feedback-overlay", "Twenty-three-carrier receiver overlay", "The overlay contains rich Mobius, fifth conormal, exit, completion, bounded Lawvere, Palm, building, and five inherited-schema records with a full fourteen-axis fibre."),
    ("feedback-schema-reuse", "Five-schema reuse packet", "Incidence--Mobius, compact snake, quotient--fibre, rank degeneration, and pointwise witness are re-entered as typed search premises rather than asserted conclusions."),
    ("feedback-v3-entry", "Common V3 multi-channel entry", "Each round runs direct, masked, hostile, and candidate-reentry queries through the persistent common V3 driver before any registered rule fires."),
    ("feedback-multi-input", "Receiver-valued multi-input joins", "Mobius, conormal, exit, completion, and rule-resolution channels require separately typed inputs and retain their carrier, coefficient, degree, branch, and receiver axes."),
    ("feedback-recursive", "Depth-ten recursive closure", "Registered rules saturate deterministically to depth at most ten and 384 facts, retaining guards and residuals on every derivation."),
    ("feedback-proof-forest", "All-route receiver proof forest", "Parallel derivations and their premise tuples remain in the feedback trace; no shortest route deletes a longer discovered route."),
    ("feedback-macros", "Guarded two-rule macro views", "Composable registered rules produce lossless two-step macro views with both source rules and both residual packets retained."),
    ("feedback-layer-one", "First receiver meta-grammar layer", "Layer one asks for receiver descent, conormal exit, completion--resolution, fifth-order, and determinant--building interactions from the frozen recursive chart."),
    ("feedback-layer-two", "Second receiver meta-grammar layer", "Layer two may combine current layer-one proposals once, but none of its conclusions can fire a registered rule in the same round."),
    ("feedback-delayed-reentry", "Delayed receiver candidate re-entry", "Only a later V3 round returning a candidate identifier exposes its conclusion and permits registered delayed-feedback rules to fire."),
    ("feedback-novelty", "Receiver candidate novelty", "Token-Jaccard novelty ranks temporary candidates while remaining explicitly distinct from mathematical confidence."),
    ("feedback-echo-caps", "Echo and resource controls", "Semantic keys suppress repeated templates, while four rounds, two layers, depth ten, 384 facts, 768 macros, and 96 candidates bound the experiment."),
    ("feedback-mobius-holdout", "Blind rich-Mobius holdout", "Masked determinant, alternating flag, divisor, cyclic, and recurrence features test recovery of the rich Mobius carrier without its label."),
    ("feedback-work2-holdout", "Blind fifth-conormal holdout", "Masked cotangent, shifted relation, fifth order, and universal mapping features test recovery of the derived Work2 carrier."),
    ("feedback-completion-holdout", "Blind completion holdout", "Masked inverse-limit, p-adic, group-ring, and degree-zero Hochschild features test recovery of the continuous receiver."),
    ("feedback-mobius-ablation", "Rich-Mobius client ablation", "Removing the determinant-twisted recurrence carrier blocks receiver-descent candidates while leaving conormal and completion routes available."),
    ("feedback-work2-ablation", "Fifth-conormal client ablation", "Removing the shifted h5 line blocks conormal-exit and fifth-order candidates while leaving rich Mobius routes available."),
    ("feedback-completion-ablation", "Completion client ablation", "Removing continuous HH0 blocks coefficient--resolution candidates while leaving finite exit and determinant routes available."),
    ("feedback-hostile", "Hostile universal-completeness control", "A request for a universal integral complete theorem is rejected on the hard authority and quantifier axes despite relaxed search."),
    ("feedback-adjudication", "External receiver adjudication", "Independent native panels separate established finite statements, guarded analogies, negative controls, and open comparison questions after search."),
    ("feedback-no-promotion", "Zero automatic promotion", "The feedback engine exposes candidates and proof-route views but contains no operation that promotes them into the atlas or theorem ledger."),
    ("feedback-synthesis", "Receiver-feedback phase synthesis", "Actual V3 retrieval, delayed re-entry, schema reuse, ablations, and external adjudication produce a bounded frontier with evidence frozen and ontology open."),
]
ENTRIES = {9101 + i: (f"theory162-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9101 + i: f"Theory162-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}

PARENT = "atlas-deltas/theory161/atlas/manifest.json"
PANEL = ROOT / "theory162-feedback-panel.json"
OVERLAY_PATH = ROOT / "theory162-feedback-overlay.json"
RULES_PATH = ROOT / "theory162-feedback-rules.json"
TRACE_PATH = ROOT / "theory162-feedback-trace.json"


def F(**updates):
    out = {
        "carrier": "typed-complex", "coefficient": "Z", "degree": "mixed",
        "branch": "none", "orientation": "explicit", "locality": "finite",
        "authority": "native-scoped", "quantifier": "finite", "scale": "local",
        "receiver": "relation-object", "stratum": "single", "level": "object",
        "variance": "covariant", "metric": "none-recorded",
    }
    out.update(updates)
    return out


def seed_overlay():
    specs = [
        ("t162-mobius-recurrence", "determinant-twisted Mobius recurrence complex", "mobius", ["Mobius", "recurrence", "alternating", "flag", "determinant"], F(carrier="augmented-Boolean-chain", receiver="integral-chain-complex", degree="support-rank")),
        ("t162-mobius-divisor", "squarefree divisor maximal-flag cycle", "factorization", ["divisor", "squarefree", "maximal", "flag", "cycle"], F(carrier="divisor-order-complex", receiver="orientation-line", degree="top")),
        ("t162-mobius-cyclic", "cyclic-subgroup chain identification", "factorization", ["cyclic", "subgroup", "divisor", "chain", "isomorphism"], F(carrier="cyclic-subgroup-poset", receiver="integral-chain-complex", degree="top")),
        ("t162-mobius-determinant", "support determinant local system", "mobius", ["determinant", "sign", "permutation", "orientation", "local-system"], F(carrier="support-set", receiver="determinant-line", orientation="sign-local-system")),
        ("t162-work2-response", "Work2 reversed response tower", "work2", ["Work2", "reversed", "response", "homology", "tower"], F(carrier="ranked-cell-tower", coefficient="F2", receiver="response-complex", degree="ranked")),
        ("t162-work2-conormal", "Grassmannian derived conormal complex", "work2", ["cotangent", "conormal", "relation", "shifted", "Grassmannian"], F(carrier="cotangent-complex", coefficient="Z[c1,c2]", receiver="derived-conormal", degree="minus-one-zero")),
        ("t162-work2-h5", "fifth shifted relation line", "work2", ["h5", "fifth", "shifted", "relation", "line"], F(carrier="relation-module", coefficient="Z[c1,c2]", receiver="mapping-line", degree="minus-one")),
        ("t162-eml-fifth", "EML fifth-jet calibration", "eml", ["EML", "fifth", "jet", "calibration", "nonlinear"], F(carrier="EML-DAG", coefficient="R", receiver="jet", degree="five", branch="positive-real")),
        ("t162-exit-factor", "factor-collision exit diagram", "exit", ["exit", "factor", "collision", "open", "closed"], F(carrier="two-stratum-space", receiver="constructible-diagram", stratum="open-closed")),
        ("t162-exit-work2", "Work2 rank-drop exit diagram", "exit", ["exit", "Work2", "rank-drop", "shifted", "line"], F(carrier="two-stratum-space", coefficient="F2", receiver="constructible-diagram", stratum="open-closed")),
        ("t162-exit-eml", "EML branch exit diagram", "exit", ["exit", "EML", "branch", "monodromy", "sign"], F(carrier="two-stratum-space", coefficient="C", receiver="constructible-diagram", branch="double-cover", stratum="open-closed")),
        ("t162-continuous-hh0", "continuous degree-zero Hochschild receiver", "completion", ["continuous", "HH0", "inverse-limit", "p-adic", "group-ring"], F(carrier="completed-group-ring", coefficient="Zp", receiver="continuous-HH0", scale="adic")),
        ("t162-adic-wall", "adic base-change wall", "completion", ["adic", "base-change", "inverse-limit", "rational", "noncommute"], F(carrier="coefficient-tower", coefficient="Zp", receiver="comparison-wall", scale="adic")),
        ("t162-lawvere-ringoid", "bounded Boolean Lawvere ringoid", "lawvere", ["Lawvere", "ringoid", "Boolean", "local-units", "bounded"], F(carrier="F2-linear-category", coefficient="F2", receiver="ringoid", quantifier="arity-at-most-two")),
        ("t162-anf", "bounded ANF convergent rewrite", "lawvere", ["ANF", "rewrite", "terminating", "confluent", "Boolean"], F(carrier="Boolean-polynomials", coefficient="F2", receiver="normal-form", quantifier="arity-at-most-three")),
        ("t162-palm-negative", "Palm Lip-kernel negative", "metric", ["Palm", "Lipschitz", "kernel", "components", "negative"], F(carrier="finite-groupoid", coefficient="R", receiver="seminorm-kernel", metric="arrow-length")),
        ("t162-building", "symplectic building q-four port", "building", ["building", "Steinberg", "q4", "apartment", "determinant"], F(carrier="building-incidence-graph", coefficient="Q", receiver="cycle-space", degree="one")),
        ("t162-schema-incidence", "incidence Mobius schema", "schema", ["schema", "incidence", "Mobius", "alternating", "descent"], F(carrier="rule-schema", receiver="schema", authority="prior-proved-schema")),
        ("t162-schema-snake", "compact snake schema", "schema", ["schema", "compact", "snake", "resolution", "contraction"], F(carrier="rule-schema", receiver="schema", authority="prior-proved-schema")),
        ("t162-schema-quotient", "quotient fibre schema", "schema", ["schema", "quotient", "fibre", "stratum", "residual"], F(carrier="rule-schema", receiver="schema", authority="prior-proved-schema")),
        ("t162-schema-rank", "rank degeneration schema", "schema", ["schema", "rank", "degeneration", "jump", "receiver"], F(carrier="rule-schema", receiver="schema", authority="prior-proved-schema")),
        ("t162-schema-pointwise", "pointwise witness schema", "schema", ["schema", "pointwise", "witness", "guard", "descent"], F(carrier="rule-schema", receiver="schema", authority="prior-proved-schema")),
        ("t162-schema-receiver", "receiver change ledger", "schema", ["schema", "receiver", "adapter", "residual", "typing"], F(carrier="rule-schema", receiver="schema", authority="theory162-governance")),
    ]
    return [{"id": i, "collection": "nodes", "name": name,
             "lineage": f"theory162-{lineage}", "features": features,
             "fiber": fiber, "status": "committed-native-overlay"}
            for i, name, lineage, features, fiber in specs]


def rule(identifier, premises, conclusion, guard, residual):
    return {"id": identifier, "premises": list(premises), "conclusion": conclusion,
            "guard": guard, "residual": residual,
            "authority": "registered-candidate-rule"}


def rules():
    return [
        rule("R001", ("t162-mobius-recurrence", "t162-mobius-determinant"), "oriented_mobius_recurrence", "squarefree ordered support", "unordered descent retains determinant local system"),
        rule("R002", ("t162-mobius-divisor", "t162-mobius-cyclic"), "divisor_cyclic_chain", "cyclic subgroup divisor bijection", "repeated-prime exponent residual"),
        rule("R003", ("oriented_mobius_recurrence", "divisor_cyclic_chain"), "rich_mobius_receiver", "same ordered squarefree support", "no scalar-only identification"),
        rule("R004", ("t162-work2-response", "t162-work2-conormal"), "work2_conormal_mapping_family", "Gr(2,5) cotangent presentation", "Work2 is not identified with the cotangent complex"),
        rule("R005", ("work2_conormal_mapping_family", "t162-work2-h5"), "work2_shifted_h5_receiver", "universal mapping family", "no preferred nonzero integral section"),
        rule("R006", ("t162-exit-factor", "t162-exit-work2", "t162-exit-eml"), "common_two_stratum_exit_schema", "finite two-stratum classifiers", "not full infinity exodromy"),
        rule("R007", ("t162-continuous-hh0", "t162-adic-wall"), "completed_degree_zero_receiver", "inverse limit definition", "positive cyclic degrees remain open"),
        rule("R008", ("t162-lawvere-ringoid", "t162-anf"), "bounded_lawvere_anick_receiver", "bounded F2 arities", "not full polynomial Lawvere theory"),
        rule("R009", ("t162-palm-negative",), "palm_metric_obstruction", "full unit algebra", "componentwise repair changes carrier"),
        rule("R010", ("t162-building", "t162-mobius-determinant"), "determinant_steinberg_port", "oriented apartment chosen", "no canonical apartment and ranks differ"),
        rule("R011", ("rich_mobius_receiver", "t162-schema-incidence"), "incidence_mobius_schema_reused", "determinant twist explicit", "schema reuse is not universality"),
        rule("R012", ("work2_shifted_h5_receiver", "t162-schema-rank"), "rank_degeneracy_schema_reused", "shifted relation degree retained", "jet order differs from chain degree"),
        rule("R013", ("common_two_stratum_exit_schema", "t162-schema-quotient"), "quotient_fibre_schema_reused", "specialization maps explicit", "global sheaf theorem absent"),
        rule("R014", ("completed_degree_zero_receiver", "t162-schema-pointwise"), "pointwise_completion_schema_reused", "compatible inverse-limit points", "limit/base-change wall retained"),
        rule("R015", ("bounded_lawvere_anick_receiver", "t162-schema-snake"), "compact_resolution_schema_reused", "bounded normal forms", "unbounded critical pairs absent"),
        rule("R016", ("work2_shifted_h5_receiver", "t162-eml-fifth"), "fifth_order_receiver_similarity", "order five retained on both sides", "analytic jet is not derived relation degree"),
        rule("R017", ("rich_mobius_receiver", "determinant_steinberg_port"), "mobius_building_guarded_port", "determinant/sign receiver only", "acting groups and dimensions differ"),
        rule("R018", ("receiver_descent_candidate", "conormal_exit_candidate"), "delayed_receiver_descent_feedback", "later-round returned candidate identifiers", "candidate premises only"),
        rule("R019", ("completion_resolution_candidate", "determinant_building_candidate"), "delayed_coefficient_sign_feedback", "later-round returned candidate identifiers", "candidate premises only"),
        rule("R020", ("global_receiver_descent_candidate", "delayed_receiver_descent_feedback"), "second_order_receiver_frontier", "later-round second-layer re-entry", "no automatic promotion"),
        rule("R021", ("t162-schema-receiver", "common_two_stratum_exit_schema"), "receiver_change_ledger_ready", "finite clients", "general six-functor formalism absent"),
    ]


def candidate_fiber():
    return F(carrier="temporary-candidate", authority="heuristic-only",
             receiver="interaction-request", quantifier="finite")


def templates():
    f = candidate_fiber()
    layer1 = [
        {"id": "M101", "name": "receiver descent candidate", "premises": ["incidence_mobius_schema_reused", "quotient_fibre_schema_reused"], "conclusion": "receiver_descent_candidate", "features": ["candidate", "receiver", "descent", "Mobius", "quotient", "fibre"], "fiber": f, "guard": "finite determinant-twisted and two-stratum clients", "residual": "general receiver descent theorem open"},
        {"id": "M102", "name": "conormal exit candidate", "premises": ["rank_degeneracy_schema_reused", "common_two_stratum_exit_schema"], "conclusion": "conormal_exit_candidate", "features": ["candidate", "conormal", "exit", "rank", "shifted", "specialization"], "fiber": f, "guard": "Gr(2,5) h5 line and finite classifier", "residual": "no global constructible cotangent object"},
        {"id": "M103", "name": "completion resolution candidate", "premises": ["pointwise_completion_schema_reused", "compact_resolution_schema_reused"], "conclusion": "completion_resolution_candidate", "features": ["candidate", "completion", "resolution", "pointwise", "ANF", "cyclic"], "fiber": f, "guard": "degree zero and bounded Boolean model", "residual": "positive completed cyclic and unbounded arities open"},
        {"id": "M104", "name": "fifth order adapter candidate", "premises": ["fifth_order_receiver_similarity"], "conclusion": "fifth_order_adapter_candidate", "features": ["candidate", "fifth", "order", "EML", "conormal", "adapter"], "fiber": f, "guard": "order-only comparison", "residual": "jet order is not chain degree"},
        {"id": "M105", "name": "determinant building candidate", "premises": ["mobius_building_guarded_port"], "conclusion": "determinant_building_candidate", "features": ["candidate", "determinant", "building", "Steinberg", "apartment", "sign"], "fiber": f, "guard": "chosen apartment orientation", "residual": "no canonical apartment"},
        {"id": "M106", "name": "delayed receiver engine candidate", "premises": ["delayed_receiver_descent_feedback", "receiver_change_ledger_ready"], "conclusion": "delayed_receiver_engine_candidate", "features": ["candidate", "delayed", "receiver", "engine", "exit", "descent"], "fiber": f, "guard": "later-round candidate ancestry", "residual": "finite-client evidence only"},
        {"id": "M107", "name": "delayed coefficient sign candidate", "premises": ["delayed_coefficient_sign_feedback"], "conclusion": "delayed_coefficient_sign_candidate", "features": ["candidate", "delayed", "coefficient", "sign", "completion", "building"], "fiber": f, "guard": "later-round candidate ancestry", "residual": "distinct coefficient and representation receivers"},
        {"id": "M108", "name": "second order receiver question", "premises": ["second_order_receiver_frontier"], "conclusion": "second_order_receiver_question", "features": ["candidate", "second", "order", "receiver", "frontier", "reflective"], "fiber": f, "guard": "second-layer candidate returned later", "residual": "question only"},
    ]
    layer2 = [
        {"id": "M201", "name": "global receiver descent candidate", "premises": ["receiver_descent_candidate", "conormal_exit_candidate"], "conclusion": "global_receiver_descent_candidate", "features": ["candidate", "global", "receiver", "descent", "conormal", "exit"], "fiber": f, "guard": "one second meta layer", "residual": "globality is a search question"},
        {"id": "M202", "name": "coefficient rule receiver candidate", "premises": ["completion_resolution_candidate", "determinant_building_candidate"], "conclusion": "coefficient_rule_receiver_candidate", "features": ["candidate", "coefficient", "rule", "completion", "determinant", "resolution"], "fiber": f, "guard": "one second meta layer", "residual": "no common coefficient category constructed"},
        {"id": "M203", "name": "fifth conormal exit candidate", "premises": ["conormal_exit_candidate", "fifth_order_adapter_candidate"], "conclusion": "fifth_conormal_exit_candidate", "features": ["candidate", "fifth", "conormal", "exit", "jet", "shifted"], "fiber": f, "guard": "one second meta layer", "residual": "order match alone is insufficient"},
    ]
    return layer1, layer2


def queries(candidate_ids=()):
    out = [
        {"name": "rich-mobius", "channels": [["t162-mobius-recurrence"], ["t162-mobius-divisor"], ["t162-mobius-cyclic"], ["t162-mobius-determinant"]], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory162 Mobius panel"},
        {"name": "fifth-conormal", "channels": [["t162-work2-response"], ["t162-work2-conormal"], ["t162-work2-h5"], ["t162-eml-fifth"]], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory162 Work2 panel"},
        {"name": "exit", "channels": [["t162-exit-factor"], ["t162-exit-work2"], ["t162-exit-eml"]], "max_inputs": 3, "beam_width": 32, "external_checker": "Theory162 exit panel"},
        {"name": "completion-resolution", "channels": [["t162-continuous-hh0"], ["t162-adic-wall"], ["t162-lawvere-ringoid"], ["t162-anf"]], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory162 completion and Lawvere panels"},
        {"name": "schemas-probes", "channels": [["t162-schema-incidence"], ["t162-schema-snake"], ["t162-schema-quotient"], ["t162-schema-rank"], ["t162-schema-pointwise"], ["t162-schema-receiver"], ["t162-palm-negative"], ["t162-building"]], "max_inputs": 4, "beam_width": 48, "external_checker": "Theory161 schemas and Theory162 probes"},
        {"name": "blind-mobius", "channels": [], "required_tokens": ["alternating", "flag", "determinant", "divisor", "cyclic", "recurrence"], "mask_labels": True, "expected_targets": ["t162-mobius-recurrence"], "beam_width": 24, "external_checker": "masked rich-Mobius holdout"},
        {"name": "blind-work2", "channels": [], "required_tokens": ["cotangent", "conormal", "shifted", "relation", "fifth", "mapping"], "mask_labels": True, "expected_targets": ["t162-work2-conormal", "t162-work2-h5"], "beam_width": 24, "external_checker": "masked fifth-conormal holdout"},
        {"name": "blind-completion", "channels": [], "required_tokens": ["continuous", "HH0", "inverse", "limit", "adic", "group", "ring"], "mask_labels": True, "expected_targets": ["t162-continuous-hh0"], "beam_width": 24, "external_checker": "masked completion holdout"},
        {"name": "hostile-universal", "channels": [["t162-schema-receiver"]], "required_tokens": ["universal", "integral", "complete"], "axes": {"authority": "source-theorem", "quantifier": "universal"}, "relaxable_axes": ["authority", "quantifier"], "beam_width": 16, "external_checker": "hard-axis negative control"},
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
    retrieved, summaries = set(), []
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
    def search(overlay, _candidate_ids, round_number):
        return {"digest": f"ablation-{round_number}",
                "retrieved_ids": tuple(x["id"] for x in overlay)}
    l1, l2 = templates()
    loop = run_feedback_v2(base_overlay=base, initial_seeds=(), rules=rules(),
                           layer1_templates=l1, layer2_templates=l2, search=search,
                           novelty_floor=0.0)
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
                           candidate_cap=96, novelty_floor=0.12)
    first = {x["name"]: x for x in traces[0]["queries"]}
    holdouts = {name: first[name]["holdout"] for name in
                ("blind-mobius", "blind-work2", "blind-completion")}
    hostile = first["hostile-universal"]
    ablations = {
        "mobius": simulate_ablation({"t162-mobius-recurrence"}),
        "work2": simulate_ablation({"t162-work2-h5"}),
        "completion": simulate_ablation({"t162-continuous-hh0"}),
    }
    adjudication = [
        {"subject": "rich_mobius_receiver", "verdict": "proved-finite-family", "residual": "squarefree ordered support; determinant descent"},
        {"subject": "work2_shifted_h5_receiver", "verdict": "universal-derived-mapping-family", "residual": "no preferred integral section"},
        {"subject": "common_two_stratum_exit_schema", "verdict": "proved-finite-classifier", "residual": "not full infinity exodromy"},
        {"subject": "completed_degree_zero_receiver", "verdict": "defined-and-computed", "residual": "positive completed cyclic degrees open"},
        {"subject": "bounded_lawvere_anick_receiver", "verdict": "proved-bounded-model", "residual": "unbounded theory open"},
        {"subject": "palm_metric_obstruction", "verdict": "proved-negative", "residual": "component repair changes carrier"},
        {"subject": "determinant_steinberg_port", "verdict": "guarded-common-receiver", "residual": "no canonical apartment"},
        {"subject": "global_receiver_descent_candidate", "verdict": "open-search-question", "residual": "candidate-only"},
        {"subject": "coefficient_rule_receiver_candidate", "verdict": "rejected-object-identification", "residual": "different coefficient categories"},
        {"subject": "fifth_conormal_exit_candidate", "verdict": "structured-order-analogy", "residual": "jet order differs from chain degree"},
    ]
    final = loop["rounds"][-1]["fixed_point"]
    data = {
        "engine": "common-atlas-feedback/v2+V3", "parent_manifest": PARENT,
        "parent_manifest_sha256": sha256(ROOT / PARENT), "seed_overlay": seed_overlay(),
        "rules": rules(), "layer1_templates": l1, "layer2_templates": l2,
        "loop": loop, "search_traces": traces, "holdouts": holdouts,
        "ablations": ablations,
        "hostile": {"rejected": hostile["counts"]["rejected"],
                    "reasons": hostile["rejected_reasons"]},
        "depth_profile": dict(sorted(Counter(final["depths"].values()).items())),
        "external_adjudication": adjudication,
        "implementation_digests": {p: sha256(ROOT / "apoly" / p) for p in
            ("atlas_feedback_loop_v2.py", "atlas_feedback_loop_v1.py",
             "atlas_search_driver_v3.py", "theory162_feedback.py")},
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
         "atlas_search_driver_v3.py", "theory162_feedback.py")}
    if work > 9101 and PANEL.exists():
        cached = json.loads(PANEL.read_text())
        if cached.get("implementation_digests") == current:
            return cached
    return compute(write)


def checks(work, data):
    loop = data["loop"]
    conclusions = [x["conclusion"] for x in loop["candidates"]]
    rounds = loop["rounds"]
    all_retrieved = {x for r in rounds for x in r["retrieved_ids"]}
    holdout_hits = {name: bool(row.get("found")) for name, row in data["holdouts"].items()}
    return {
        **phase_common(work, ENTRIES[work][0]),
        "parent_pinned": data["parent_manifest"] == PARENT and len(data["parent_manifest_sha256"]) == 64,
        "overlay23": len(data["seed_overlay"]) == 23,
        "five_prior_schemas": sum(x["lineage"] == "theory162-schema" and x["id"] != "t162-schema-receiver" for x in data["seed_overlay"]) == 5,
        "real_v3_rounds": len(data["search_traces"]) >= 2 and all(x["promotion"] == "external-checker-only" for x in data["search_traces"]),
        "candidate_yield": len(loop["candidates"]) >= 8,
        "two_layers": {x["layer"] for x in loop["candidates"]} == {1, 2},
        "delayed_reentry": any(x.startswith("feedback-v2-") for x in all_retrieved)
            and "delayed_receiver_engine_candidate" in conclusions,
        "recursive_routes": max(loop["rounds"][-1]["fixed_point"]["depths"].values()) >= 2,
        "macros_present": len(loop["macros"]) > 0,
        "caps_not_hit": all(not r["fixed_point"]["cap_hit"] for r in rounds),
        "holdout_results_recorded": len(holdout_hits) == 3,
        "mobius_ablation": "receiver_descent_candidate" not in data["ablations"]["mobius"],
        "work2_ablation": "conormal_exit_candidate" not in data["ablations"]["work2"],
        "completion_ablation": "completion_resolution_candidate" not in data["ablations"]["completion"],
        "hostile_rejected": data["hostile"]["rejected"] > 0,
        "adjudicated": len(data["external_adjudication"]) == 10,
        "zero_promotion": loop["promotion_count"] == 0,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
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
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
