#!/usr/bin/env python3
"""Freeze actual research receipts; never synthesize native state-action data."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
BASELINE = "7fdd0a186207189e31b72009c031509e562cad83"
T = "campaign-code/theory440/"


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    data = (ROOT / path).read_bytes()
    return {"path": path, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}


def pins(paths):
    return [pin(path) for path in paths]


SPECS = [
    {
        "key": "k3", "family": "t435-k3-smooth-family", "publication_family": "t435-k3-paper-family",
        "cluster": "k3-cyclic-three-quotient", "commitment": "paper-detour-k3-explicit-nikulin-abelian-bridge",
        "question": T + "root/k3-question-freeze-v1.json", "proposal": T + "root/k3/proposal-v1.json",
        "feedback": T + "root/k3/feedback-v1.json", "facets": T + "root/k3/facet-handoff-v1.json",
        "sources": T + "root/k3/source-adapters-v1.json",
        "review": T + "review-k3/manifest-v2.json", "checker": T + "review-k3/receiver-review-v1.json",
        "source_interface": "Actual smooth Y_a, specified diagonal rational three-torsion quotient Aminus, and marked product-curve correspondence over Q(a).",
        "target_interface": "Actual sextic Kummer function field, radical-free Ytw correspondence, and good-reduction arithmetic separator.",
        "actions": [
            ("remove-radicals-with-exact-scalar-twist", "root/k3/twist-probe-v1.json", "Computational verification of actual map; no arithmetic isomorphism inferred."),
            ("derive-diagonal-S3-quotient-function-field", "root/k3/quotient-probe-v1.json", "Universal resolvent check accompanies the fixed-field generation proof."),
            ("compare-good-reduction-total-H2-counts", "root/k3/arithmetic-quotient-proof-v2.md", "Written good-reduction proof and 96 versus 56 at a=2,p=5; generic conclusion uses lisse families."),
            ("independently-reconstruct-maps-and-counts", "review-k3/independent-reconstruction-v1.json", "Seven finite instances independently enumerated; unchanged identities need no replay.")
        ],
        "guards": ["Characteristic zero and a(a^2-1) nonzero for geometry", "Finite receiver: prime 5..101 and smooth reduced integer parameter", "Retain quadratic sign, degree, de Rham factor 3 and inherited integral factor 2", "CM transcendental rank is recomputed after removing extra algebraic classes", "Integral action on T is weaker than an integral Chow correspondence"],
        "hostiles": ["Wrong scalar sign fails the rational-map identity", "Wrong resolvent sign fails the universal identity", "Integral transcendental comparison does not imply arithmetic isomorphism: 96 versus 56", "Boolean, composite, nonfinite, duplicate, unsupported and singular requests reject"],
        "useful_partial": "The actual specified Kummer function field and rational correspondence are explicit. The scalar correction still fails arithmetic isomorphism, so the next producer must include divisor Galois data.",
        "authority": "Independently reconstructed written proof and bounded exact receiver; root admission is separate."
    },
    {
        "key": "octic", "family": "t435-octic-residual-class", "publication_family": "t435-octic-paper-family",
        "cluster": "octic-residual-and-curved-continuation", "commitment": "paper-detour-octic-orbit-lattice-marking",
        "question": T + "octic/question-proposal-freeze-v1.json", "proposal": T + "octic/question-proposal-freeze-v1.json",
        "feedback": T + "octic/question-probe-feedback-v1.json", "facets": T + "octic/facet-handoff-v1.json",
        "sources": T + "octic/source-manifest-v1.json", "review": T + "octic/advisory-v1.json",
        "checker": T + "octic/service-validation-v2.json",
        "source_interface": "Actual 512 planes of one fixed partition, signed phases, Gal(Q(zeta16)/Q) action and retained orthogonal Aoki marking.",
        "target_interface": "Primitive rank44 arithmetic extension, source-known primitive rank344 plane module, rank35 integral fixed module and actual rational orbit cycle.",
        "actions": [
            ("compute-plane-arithmetic-and-integral-fixed-image", "octic/plane-arithmetic-output-v2.json", "Actual integral calculation; 64 orbit cycles span rank35 fixed plane module with index1."),
            ("construct-correlated-rational-cycle-and-tangent-separator", "octic/plane-arithmetic-proof-v1.md", "Literal reduced rational degree8 ideal, primitive square336, first-order curved-direction obstruction."),
            ("retain-refined-excess-and-source-priority-controls", "octic/receiver-controls-output-v1.json", "Line excess -6 and source reconstruction guards; rank344 primitivity retains prior-source authority."),
            ("reject-changed-finite-receiver-guards", "octic/service-validation-v2.json", "Author service validation, not an independent mathematical review.")
        ],
        "guards": ["Only this fixed partition's 512 literal planes", "Arithmetic plane-scheme action retains signed phases", "Line excess -6, point 1 and self43", "Plane sector is orthogonal to Aoki sector; its index1 does not repair Aoki index256", "First-order two-parameter tangent test does not settle higher-order or different-class moving supports", "Rank344 primitivity is source-known reconstruction"],
        "hostiles": ["Positive line degree1 gives the wrong refined Gram", "Wrong Omega, basis, receiver, arithmetic action and authority override reject", "Correlated rational primitive cycle fails the retained curved tangent direction", "Complementary plane coordinates cannot be relabeled as missing Aoki coordinates"],
        "useful_partial": "An actual new rational complementary cycle and full fixed-partition integral invariant realization are supplied. Mixed plane/Aoki gluing, missing Aoki coordinates and other partitions remain pending.",
        "authority": "Author written proof, source-scoped reconstruction and finite checks; independent/root mathematical admission remains separate."
    },
    {
        "key": "moving", "family": "t435-separated-cylinder", "publication_family": "t435-moving-paper-family",
        "cluster": "octic-residual-and-curved-continuation", "commitment": "paper-detour-curved-octic-integral-descent-extension",
        "question": T + "moving/question-proposal-freeze-v1.json", "proposal": T + "moving/question-proposal-freeze-v1.json",
        "additional_freeze": T + "moving/additional-probes-freeze-v1.json",
        "feedback": T + "moving/question-probe-feedback-v1.json", "facets": T + "moving/facet-handoff-v1.json",
        "sources": T + "moving/sources/source-pins-v1.json", "review": T + "moving/advisory-v1.json",
        "checker": T + "moving/service-validation-v1.json",
        "source_interface": "Actual resolved degree64 inverse, original marked integral 8v1/8v2 classes and retained eight sheets on the smooth sector.",
        "target_interface": "Integral exceptional-block vanishing, source divisor-coordinate operand, and bounded local singular-sector analysis.",
        "actions": [
            ("compute-equivariant-exceptional-block-vanishing", "moving/exceptional-coefficients-output-v1.json", "Actual two sign symmetries kill all80 surface H2 blocks and1024 Tate coefficients on the selected torsion-free sector."),
            ("compute-source-line-integral-subgroup", "moving/source-line-lattice-output-v1.json", "Actual64 lines give16 Z^2 in D coordinates, not full Picard saturation."),
            ("test-local-Milnor-sector-and-ramified-monodromy", "moving/singular-eigenprobe-output-v1.json", "Local selected rank16 survives; fourth-power monodromy is identity but no regular model follows."),
            ("track-source-arithmetic-marking", "moving/source-arithmetic-output-v1.json", "Actual character transport retains source field and Chow descent obligations.")
        ],
        "guards": ["Selected smooth marked sector with both sign symmetries and torsion-free integral modules", "Zero Betti exceptional coefficients are not Chow equality or integral source algebraicity", "Actual line span is not full Picard saturation", "Pointwise4096 multiple bound does not improve the inherited128 recipe or16 bound for8v_i", "Local monodromy triviality is not a regular model or global cycle specialization", "Repeated-root boundary t^2=4 remains rejected"],
        "hostiles": ["Ambient h^2 cannot be falsely killed by one sign", "Torsionful abstract modules cannot justify integral sign cancellation", "Wrong marking, component, domain, numeric type and false authority reject", "New octic correlated cycle remains obstructed along the curved direction"],
        "useful_partial": "The exceptional-coefficient operand is removed on the actual smooth sector. The next missing producer is an integral algebraic product-source class with marked divisor representatives; singular models and higher-order total-class supports remain pending.",
        "authority": "Author receiver-local written proofs and finite exact checks; independent/root mathematical admission remains separate."
    }
]


def environment():
    config = read("theory439-search-current-v2.json")
    blind = read(T + "blind-halo/question-freeze-v1.json")
    return {
        "configuration": pin("theory439-search-current-v2.json"),
        "atlas": config["current_written_atlas"], "grammar": config["current_written_grammar"],
        "coordinates": config["current_written_coordinates"],
        "environment": pin("apoly/current_atlas_search_qualified_435.py"),
        "benchmark_protocol": pin("benchmark-halo-protocol.md"),
        "benchmark_initial_packet": pin(T + "blind-halo/question-freeze-v1.json"),
        "benchmarks": next(p for p in blind["inputs"] if p["path"] == "benchmark-clients/manifest-v31.json"),
        "initial_visibility": "Inherited Theory439v2 current search and prior Theory435-439 source/result packets; no captured native state hash."
    }


def record(spec, env):
    facets = read(spec["facets"])["facets"]
    result = {
        "schema": "AtlasTrajectoryResearchExport-v2", "campaign": "theory440", "frozen_commit": BASELINE,
        "trajectory_id": "theory440-" + spec["key"] + "-research-receipts",
        "canonical_family": spec["family"], "publication_family_alias": spec["publication_family"],
        "conservative_lineage_group": spec["cluster"], "commitment_id": spec["commitment"],
        "origin_class": "manual-source-adapter-and-receiver-local-checks", "environment": env,
        "source_interface": spec["source_interface"], "target_interface": spec["target_interface"],
        "question": pin(spec["question"]), "proposal": pin(spec["proposal"]),
        "feedback": pin(spec["feedback"]), "source_mechanisms": pin(spec["sources"]),
        "authority_before": "candidate-and-inherited-source-scoped-inputs", "authority_after": spec["authority"],
        "review_or_author_advisory": pin(spec["review"]), "manual_root_adjudication": None,
        "review_is_root_admission": False, "terminal_class": "useful-partial", "useful_partial": spec["useful_partial"],
        "guards": spec["guards"], "hostile_witnesses": spec["hostiles"], "checker_receipt": pin(spec["checker"]),
        "construction_record": {
            "kind": "compressed-research-receipt-collection", "native_AST": None,
            "captured_native_state_transition": False, "native_dependency_DAG": None,
            "ordering": "Reading order only; these records do not assert causal dependency or captured environment states.",
            "actions": [{"operation": operation, "evidence": pin(T + path), "scope": scope,
                         "kind": "written-derivation-or-bounded-exact-probe", "native_AST": None,
                         "state_before_hash": None, "state_after_hash": None}
                        for operation, path, scope in spec["actions"]]
        },
        "residuals": [{"facet": f["facet"], "status": "pending", "remaining_operand": f["residual"],
                       "next_test": f.get("next_test", f.get("next_producer")), "parent_closed": False}
                      for f in facets],
        "residual_AST": None, "facet_handoff": pin(spec["facets"]),
        "blindness": {"questions_prospective": True, "sources_and_predecessor_outputs_exposed": True,
                      "export_and_outcome_labels_retrospective": True, "predictive_holdout": False},
        "model": None, "decoding_budget": 0, "native_execution_trace": False,
        "training_eligible": False, "automatic_promotions": 0
    }
    if "additional_freeze" in spec:
        result["additional_prospective_probes"] = pin(spec["additional_freeze"])
    return result


def evidence_counts():
    k = read(T + "review-k3/receiver-review-v1.json")
    o = read(T + "octic/service-validation-v2.json")
    m = read(T + "moving/service-validation-v1.json")
    return [
        {"family": SPECS[0]["family"], "accepted": k["accepted"], "rejected": k["rejected"], "independent": True, "receipt": pin(SPECS[0]["checker"])},
        {"family": SPECS[1]["family"], "accepted": sum(r["status"] == "checked" for r in o["runs"]), "rejected": sum(r["status"] == "guard-rejected" for r in o["runs"]), "independent": False, "receipt": pin(SPECS[1]["checker"])},
        {"family": SPECS[2]["family"], "accepted": m["valid"], "rejected": m["hostile"], "independent": False, "receipt": pin(SPECS[2]["checker"])}
    ]


def write_new(path, value):
    data = (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()
    if path.exists():
        raise ValueError("Additive output already exists: " + str(path))
    path.write_bytes(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", type=int, required=True)
    args = parser.parse_args()
    if args.version < 1:
        raise ValueError("positive additive version required")
    suffix = "v" + str(args.version)
    export_path = HERE / ("trajectory-research-export-" + suffix + ".jsonl")
    evaluation_path = HERE / ("trajectory-evaluation-" + suffix + ".json")
    if export_path.exists() or evaluation_path.exists():
        raise ValueError("Refusing to rewrite frozen output")
    rows = [record(s, environment()) for s in SPECS]
    export_path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows))
    export_pin = pin(str(export_path.relative_to(ROOT)))
    evaluation = {
        "schema": "Theory440TrajectoryEvaluation-v1", "status": "BOUNDED-RESEARCH-EXPORT-AND-NO-TRAINING-EVALUATION",
        "automatic_promotions": 0, "root_adjudicated": False,
        "prospective_plan": pin(T + "continuity/trajectory-plan-v1.json"),
        "implementation": pin(str(Path(__file__).relative_to(ROOT))), "research_export": export_pin,
        "prior_export_boundary": pin("campaign-code/theory439/continuity/trajectory-evaluation-v2.json"),
        "canonical_dataset_installation": False, "raw_research_family_records": len(rows),
        "canonical_family_records": 3, "conservative_lineage_groups": 2,
        "independent_new_family_samples": 0, "holdout_eligible_samples": 0,
        "effective_sample_size_for_learned_evaluation": 0,
        "effective_sample_description": "Three ancestral mathematical families in two correlated lineage clusters; zero independent new or holdout-eligible learned-evaluation samples.",
        "research_action_receipts": sum(len(r["construction_record"]["actions"]) for r in rows),
        "captured_native_action_steps": 0,
        "duplicate_quotient_rule": "Parameters, planes, characters, sheets, source variants, hostile cases, manuscript versions and companion checks remain in their ancestral family. Octic/moving share classes, sources, tangent tests and researcher context.",
        "canonicalization": {"family_ids": [r["canonical_family"] for r in rows],
                             "publication_aliases_are_same_families": True,
                             "sorted_serialization_is_not_AST_canonicalization": True,
                             "native_alpha_equivalence_or_coherence_quotient": "unavailable without native ASTs"},
        "hostile_abstention": {"kind": "recorded deterministic guard rejection, not learned abstention", "by_family": evidence_counts(), "case_counts_are_not_sample_counts": True},
        "useful_partial_constructions": [{"family": r["canonical_family"], "outcome": r["useful_partial"], "residuals": r["residuals"]} for r in rows],
        "temporal_holdout": {"available": False, "score": None, "reason": "Proposals were frozen, but source and predecessor exposure and retrospective selection do not create a predeclared predictive train/test comparison."},
        "whole_lineage_holdout": {"available": False, "score": None, "reason": "All three families are Theory435 descendants exposed through Theory439; octic and moving form one correlated cluster."},
        "leakage_audit": {"initial_environment": environment(),
                          "frozen_blind_benchmark": pin(T + "blind-halo/manifest-v1.json"),
                          "benchmark_packet_is_training_holdout": False,
                          "feature_export_disabled": True,
                          "excluded_features": ["claim IDs", "work IDs", "filenames", "successor prose", "benchmark verdicts", "final proof conclusions"],
                          "all_outcome_labels_retrospective": True,
                          "pin_hashes_are_evidence_hashes_not_native_state_hashes": True,
                          "unknown_or_unexecuted_questions_are_negative_labels": False},
        "symbolic_manual_baseline": {"status": "Actual deterministic finite receivers and written receiver-local adjudication observed", "evaluation_only_no_new_checker_replays": True, "claims_of_search_optimality": False},
        "equal_checker_budget_comparison": {"status": "NOT-RUN", "learned_policy": None, "predeclared_shared_checker_budget": None, "learned_ranking_gain": None, "reason": "No trained ranker, clean holdout or prospective equal-budget experiment exists; existing heterogeneous check counts are not an equal-budget comparison."},
        "metrics": {name: None for name in ["top_k_action_recovery", "complete_route_recovery", "learned_valid_action_rate", "expansions_to_first_useful_result", "learned_guard_retention", "learned_abstention_quality", "learned_portfolio_diversity"]},
        "training_run": False, "training_readiness_gate_opened": False, "return_conditioning": False,
        "reinforcement_training": False, "new_weights": 0, "native_additions": 0, "formal_kernel_claims": 0,
        "deferred_commitments": {"count": 275, "execution_credit": 0, "training_labels_created": 0, "status": "Preserved pending under authorized detour; no substantive-pass credit from this policy export."},
        "reopening_conditions": ["Fresh masked receivers with a predeclared symbolic baseline and equal checker budget", "Captured native typed ASTs, stable state hashes and exact guard replay", "Sufficient independent families and justified temporal/whole-lineage splits", "Versioned root adjudication before any proposed training inclusion"]
    }
    write_new(evaluation_path, evaluation)
    print(json.dumps({"export": export_pin, "evaluation": pin(str(evaluation_path.relative_to(ROOT)))}))


if __name__ == "__main__":
    main()
