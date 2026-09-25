"""Read-only deterministic export/check of the Theory273 auxiliary lanes.

--emit prints generated JSON records for apply_patch publication; --check
compares the already-published owned records.  Neither mode writes files,
runs Lean, executes an AC move, trains a model, or edits an authority index.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "9818c18f346d2bcf818899c29c0610f5afb654ae"
ARMS = ("C2-single", "C2-unsigned-eight", "C2-paid-alignment-eight")
COMPILED_SOURCE_SHA256 = "a5547d652aa03f51313b2288193f04ef53b622e8d032a005c243d28b1a474f06"
AXIOM_REPORT = (
    "'Theory273.detector_descends' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
    "'Theory273.descended_detector_retracts' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
    "'Theory273.included_summand_injective' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
    "'Theory273.detector_zero_on_relation' depends on axioms: [propext, Quot.sound]\n"
    "'Theory273.invariant_detector_misses_minus' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
)


def read(path):
    return json.loads((ROOT / path).read_text())


@lru_cache(maxsize=None)
def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def pin(path):
    return {"path": path, "sha256": sha(path)}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def ac_summary():
    data = read("theory273-ac.json")
    freeze = read("theory273-ac-freeze.json")
    review = read("theory273-ac-independent-review.json")
    assert data["baseline_commit"] == BASELINE
    assert data["freeze_sha256"] == sha("theory273-ac-freeze.json")
    assert data["tests_sha256"] == sha("theory273-ac-tests.json")
    assert freeze["limits"] == {
        "max_path_length": 7, "max_total_relator_length": 10, "max_work": 58
    }
    assert freeze["total_native_call_ceiling_per_arm"] == 8192
    fresh = [case for case in data["cases"] if case["fresh"]]
    assert len(fresh) == 12
    summary = {}
    for name in ARMS:
        for case in data["cases"]:
            arm = case["arms"][name]
            assert arm["native_allowance"] == 8192
            assert arm["native_calls_total"] <= 8192
            assert arm["limits"] == freeze["limits"]
            assert arm["target"] == [[1], [2]]
            assert arm["signed_orbit_merging"] is False
        success = [c["id"] for c in fresh if c["arms"][name]["status"] == "found"]
        calls = sum(c["arms"][name]["native_calls_total"] for c in fresh)
        assert len(success) == data["totals"][name]["fresh_found"] == 9
        summary[name] = {
            "fresh_found": len(success), "fresh_cases": len(fresh),
            "success_ids": success, "fresh_native_calls_one_repetition": calls,
            "all_measured_native_calls": data["totals"][name]["all_measured_native_calls"],
        }
    assert [summary[a]["fresh_native_calls_one_repetition"] for a in ARMS] == [26736, 40648, 63428]
    assert all(summary[a]["success_ids"] == summary[ARMS[0]]["success_ids"] for a in ARMS)
    for result in data["pairwise_fresh_outcomes"]:
        assert not result["left_only"] and not result["right_only"]
    selected = {}
    for case in fresh:
        if case["arms"][ARMS[0]]["status"] != "found":
            continue
        costs = {}
        for arm_name in ARMS:
            cert = case["arms"][arm_name]["selected_certificate"]["certificate"]
            costs[arm_name] = [cert[k] for k in ("atomic_length", "peak_total_length", "work")]
        assert costs[ARMS[1]] == costs[ARMS[2]]
        if costs[ARMS[0]] != costs[ARMS[1]]:
            selected[case["id"]] = costs
    assert list(selected) == ["fresh-01"]
    return {
        "evidence": pin("theory273-ac.json"),
        "freeze": pin("theory273-ac-freeze.json"),
        "tests": pin("theory273-ac-tests.json"),
        "native_limits": freeze["limits"], "equal_ceiling": 8192,
        "equal_consumption": False, "per_portfolio_worker_ceiling": 1024,
        "arms": summary, "pairwise_fresh_outcomes": data["pairwise_fresh_outcomes"],
        "selected_cost_differences": selected,
        "cost_improvement_origin": "unsigned swap already present in both portfolio controls",
        "all_measured_author_calls": data["total_measured_author_native_calls"],
        "separate_independent_audit_calls": data["total_independent_certificate_audit_native_calls"],
        "unit_test_author_calls": data["unit_test_author_native_calls"],
        "unit_test_independent_calls": data["unit_test_independent_native_calls"],
        "independent_review": pin("theory273-ac-independent-review.json"),
        "additional_reviewer_native_calls": review["independent_readonly_check"]["reviewer_new_native_steps"],
        "original_native_calls": review["independent_readonly_check"]["total_existing_recorded_calls"],
        "including_separate_reviewer_native_calls": (
            review["independent_readonly_check"]["total_existing_recorded_calls"]
            + review["independent_readonly_check"]["reviewer_new_native_steps"]),
        "prospective_within_lineage_panel": True,
        "learned_policy_test": False, "statistical_significance_claimed": False,
        "quota_stop_is_infeasibility": False,
        "reopening": data["reopening"],
    }


# A step is (action, output interface, guards, residual obligations).
FAMILIES = [
    {
        "id": "endpoint-anticharacter-descent",
        "source": "SameCycleOnFixedComplexRationalSNCModel",
        "target": "SplitEndpointMinusChowSummandWithFourClassLowerBound",
        "origin": "manual native overlap and character construction",
        "terminal": "validated",
        "steps": [
            ("exhaust-endpoint-overlaps", "ActualEndpointPairOverlapList",
             ["fixed smooth-total/SNC-central model", "R=s*q*c retained", "strict Q meets only v3 at each vertex"],
             ["Chow action on actual overlaps"]),
            ("localize-divisor-Chow", "InvariantOverlapChowGroups",
             ["Q coefficients", "stable prime divisors", "toric fibres kept distinct from strict Q"],
             ["all-relations descent"]),
            ("descend-character-projector", "SplitEndpointMinusInclusion",
             ["C4 projector (1-d+d^2-d^3)/4", "full closed-union Chow relation presentation"],
             ["nonzero local endpoint class"]),
            ("transport-same-cycle-by-diagonal-symmetry", "FourIndependentEndpointClasses",
             ["inherited same-cycle nonzero beta", "actual lifted order-four symmetry", "split retractions"],
             ["local Chow groups", "scalar anti-character operational detector", "motivic total cocycle"]),
        ],
        "proofs": ["theory273-hodge.md", "theory273-hodge-independent-review.md",
                   "theory273-hodge-independent-review.json"],
        "checks": ["env-lean/EnvLean/Theory273Core.lean", "theory273-formal.md"],
        "hostile": "Invariant scalar intersections vanish on minus beta; genus and term counts do not prove independence.",
        "reopen": "Supply local endpoint Chow relations or an anti-character operational lift.",
    },
    {
        "id": "native-invisible-completion",
        "source": "FixedSolidE_LocalT_InvertibleCategory",
        "target": "VisibleCellularAndInvisibleCompletionObstruction",
        "origin": "manual compact-object adjunction and native infinite-rank mismatch",
        "terminal": "separator",
        "steps": [
            ("localize-with-actual-unit", "CompactNativeRProbes",
             ["R=E[1/t]", "compactness in N, not S", "Gamma_C refines original derived Gamma"],
             ["unit need not generate"]),
            ("construct-cellular-adjunction", "FullyFaithfulRCellularEmbedding",
             ["compact R", "actual tensor-Hom counit", "D(C) idempotent complete"],
             ["noncellular objects"]),
            ("compare-compact-probe-sections", "NoncompactOrdinarySectionModule",
             ["infinite J", "Gamma G_J=(Z[[t]]^J)[1/t]", "C-linear coordinate projections"],
             ["native invisible quotient"]),
            ("take-counit-cofiber", "NonzeroInvisibleNativeObjectAndMap",
             ["all maps in N", "nonzero q_J", "Gamma vanishes in every degree"],
             ["geometric adapter"]),
            ("split-defect-tests", "JointVisibleAndInvisibleProbeCriterion",
             ["all inherited H_J probes", "mapping spectra in all degrees", "R-cellularity for section-only rule"],
             ["perfectoid input", "effective descent", "ComparisonNerve"]),
        ],
        "proofs": ["theory273-solid.md", "theory273-solid.json",
                   "theory273-solid-independent-review.md", "theory273-solid-independent-review.json"],
        "checks": ["apoly/theory273_solid.py", "apoly/test_theory273_solid.py"],
        "hostile": "E-local t-invertible H_J has Gamma=0 but D(H_J)=H_J[1]!=0; finite J gives zero.",
        "reopen": "Supply R-cellularity or evaluate the invisible quotient for an actual geometric input.",
    },
    {
        "id": "paid-endpoint-alignment-scheduling",
        "source": "FrozenLiteralRankTwoACPanelAndEqualNativeCeilings",
        "target": "BoundedEqualYieldNegativePolicyReceiptWithValidLiteralCertificates",
        "origin": "prospectively frozen symbolic baseline comparison",
        "terminal": "useful-partial",
        "steps": [
            ("freeze-historical-orbit-excluded-panel", "ProspectiveWithinLineagePanel",
             ["no native execution before freeze", "12 new signed source orbits", "literal target"],
             ["native resource comparison"]),
            ("reserve-paid-boundary-costs", "TypedInteriorWorkerCaps",
             ["atoms=7 peak=10 work=58", "8192 ceiling", "1024 per portfolio worker", "no reallocation"],
             ["literal endpoint transport"]),
            ("execute-and-replay-literal-lifts", "AuditedNativeCertificates",
             ["inverse group action", "unsigned target-fixed C2 keys only", "all search and replays charged"],
             ["policy yield versus controls"]),
            ("compare-equal-ceiling-outcomes", "SameNineFreshSuccessesAllArms",
             ["equal ceiling not equal consumption", "signed paths retained", "no full-cap negative oracle"],
             ["new panel or allocation", "statistical independence", "learned temporal and lineage holdouts"]),
        ],
        "proofs": ["theory273-ac.md", "theory273-ac-design.md", "theory273-ac-freeze.json",
                   "theory273-ac.json", "theory273-ac-tests.json",
                   "theory273-ac-independent-review.md", "theory273-ac-independent-review.json"],
        "checks": ["apoly/theory273_ac.py", "apoly/theory273_ac_experiment.py", "apoly/test_theory273_ac.py"],
        "hostile": "Quota stops are not infeasibility; unsigned-worker duplication and measurement repetitions are not independent samples.",
        "reopen": "New frozen panel, caps, worker allocation or native transport theorem.",
    },
    {
        "id": "logarithm-cover-mellin-monodromy",
        "source": "ActualGammaPacketIntegralGermWithBranchAndContour",
        "target": "EntireLogarithmCoverContinuationAndCyclicUnipotentMonodromy",
        "origin": "manual contour functional equation and Frobenius construction",
        "terminal": "validated",
        "steps": [
            ("derive-guarded-native-ODE", "ThirdOrderEntireCoefficientODE",
             ["1<Re(a)<2", "c+1<Re(a)", "normalized upward contours", "open initial strip"],
             ["same-germ global solution"]),
            ("construct-confluent-Frobenius-family", "GlobalBasisWithWronskianTwo",
             ["normal convergence", "only r derivatives 0,1,2 homogeneous", "no simple-pole formula"],
             ["identify original integral germ"]),
            ("match-actual-negative-end-asymptotic", "EntireContinuationOfSameGerm",
             ["actual transfer", "left-contour O(exp(x/2))", "full polynomial asymptotic"],
             ["actual sheet monodromy"]),
            ("compute-native-sheet-action", "CyclicLengthThreeUnipotentResponse",
             ["L->L+2pi*i", "F0 factor retained", "pointwise nonvanishing not claimed"],
             ["general Fox-H slopes", "other regularizations", "EML realization"]),
        ],
        "proofs": ["theory273-mellin.md", "theory273-mellin-independent-review.md",
                   "theory273-mellin-independent-review.json"],
        "checks": ["apoly/theory273_mellin_review.py"],
        "hostile": "Transfer polynomial has constant second response; individual continuation has F0 or F0-1 response.",
        "reopen": "A different packet, regulator or native comparison requires its own germ and convergence proof.",
    },
    {
        "id": "finite-scheme-detectors-not-reconstruction",
        "source": "PinnedProperSchemeTheoremAndActualFiniteDiagonalConstruction",
        "target": "GuardedFiniteDetectionAndObjectValueReconstructionHostile",
        "origin": "post-blind exact-source reading and local independent deductions",
        "terminal": "separator",
        "steps": [
            ("compress-all-perfect-twists", "ChosenThickGeneratorFinitenessTest",
             ["proper noetherian qcqs morphism", "ordinary thick generation, not tensor ideal"],
             ["finite explicit probes"]),
            ("use-actual-diagonal-and-flat-restriction", "FiniteProjectiveBundleProbes",
             ["finite rank", "derived maps retained", "flat restriction", "finite trivializing cover"],
             ["omission controls"]),
            ("construct-P2-omission-table", "EssentialDesignatedProbeFamily",
             ["Euler sequence", "integral Cech line-bundle computation", "all cohomological degrees"],
             ["native reconstruction maps"]),
            ("compare-distinct-skyscraper-supports", "EqualProbeValuesNonisomorphicObjects",
             ["distinct rational support points", "value tuples omit extension/action maps"],
             ["actual enhanced reconstruction diagram", "no other-receiver adapter"]),
        ],
        "proofs": ["theory273-corpus-review.md", "theory273-corpus-review.json"],
        "checks": [],
        "hostile": "Unit full support is not thick generation; equal probe values are not a native reconstruction.",
        "reopen": "Supply actual diagonal/transition maps or a type-correct native adapter.",
    },
]


def trajectory(spec, versions):
    steps = []
    current = spec["source"]
    prefix = []
    for index, (action, target, guards, residual) in enumerate(spec["steps"]):
        prefix.append(action)
        state = {
            "interface": target, "guards": guards,
            "residual_ast": {"op": "retained-obligations", "items": residual},
            "construction_prefix": list(prefix),
        }
        steps.append({
            "node": index, "action": action,
            "depends_on": [] if index == 0 else [index - 1],
            "source_type": current, "target_type": target,
            "substitutions": {}, "state": state, "state_hash": digest(state),
            "checker_request": "receiver-local derivation at pinned proof/review; exact checker only within its declared scope",
            "checker_result": "reviewed mathematical or exact bounded result; not automatic machine proof",
        })
        current = target
    features = {
        "source_type": spec["source"], "target_type": spec["target"],
        "construction_ast": [{k: v for k, v in step.items()
                              if k not in ("checker_request", "checker_result")}
                             for step in steps],
        "hostile": spec["hostile"], "reopening": spec["reopen"],
    }
    return {
        "schema": "AtlasTrajectory-v1", "trajectory_id": "Theory273:" + spec["id"],
        "campaign": "Theory273", "frozen_commit": BASELINE, "family": spec["id"],
        "origin_class": spec["origin"], "versions": versions,
        "initially_visible_atlas_slice": "pinned Theory272 atlas and grammar; no future Theory273 authoritative index assumed",
        "canonical_features": features, "canonical_digest": digest(features),
        "construction_records": steps,
        "dependency_partial_order": [[n - 1, n] for n in range(1, len(steps))],
        "provenance": [pin(p) for p in spec["proofs"]],
        "checker_provenance": [pin(p) for p in spec["checks"]],
        "terminal_class": spec["terminal"],
        "authority_before": "construction proposal or inherited source-scoped input",
        "authority_after": "reviewed local proof or bounded computational evidence; main atlas admission remains external",
        "automatic_promotions": 0,
        "native_execution": spec["id"] == "paid-endpoint-alignment-scheduling",
        "blindness": "frontier-conditioned; final trajectory curation sees outcomes",
        "retrieval_discovered": False, "model": None, "decoding_budget": 0,
        "manual_decision_required": True, "training_admission": "not automatic",
    }


def formal():
    names = ["detector_descends", "descended_detector_retracts",
             "included_summand_injective", "detector_zero_on_relation",
             "invariant_detector_misses_minus"]
    source = "env-lean/EnvLean/Theory273Core.lean"
    assert sha(source) == COMPILED_SOURCE_SHA256, "Lean source changed since captured compilation"
    assert not re.search(r"\bsorry\b", (ROOT / source).read_text())
    environment_paths = ("SETUP.md", "lean-env.sh", "env-lean/lean-toolchain",
                         "env-lean/lakefile.toml", "env-lean/lake-manifest.json")
    axioms = {
        "Theory273." + name: ["propext"] + ([] if name == "detector_zero_on_relation" else ["Classical.choice"]) + ["Quot.sound"]
        for name in names
    }
    return {
        "schema": "Theory273Formal-v1", "baseline_commit": BASELINE,
        "automatic_promotions": 0, "source": pin(source),
        "explanation": pin("theory273-formal.md"),
        "environment": {p: sha(p) for p in environment_paths},
        "compiler": "Lean 4.33.0, commit d8b18978322de05a8f3dba51ef03cf5461676c17",
        "lake": "5.0.0-src+d8b1897",
        "command": "./lean-env.sh lake env lean EnvLean/Theory273Core.lean",
        "returncode": 0, "stdout": AXIOM_REPORT, "stderr": "",
        "receipt_compilations_this_lane": 1,
        "prior_successful_development_compilation_reported_by_main": True,
        "exporter_recompiles": False, "full_project_build_claimed": False,
        "general_variable_theorems": len(names), "theorems": list(axioms),
        "axioms_by_theorem": axioms, "axioms": ["propext", "Classical.choice", "Quot.sound"],
        "contains_sorry": False, "source_changed_for_receipt": False,
        "hypotheses": {
            "quotient_lemmas": "Ring K; K-modules V,W; relation submodule S; linear p; S <= ker p; split-inclusion lemmas also require p.comp i=id",
            "minus_detector": "Q-module A; linear d; d(x)=-x; p.comp d=p",
        },
        "proof_receiver": "module quotient and linear maps; rational invariant/minus detector",
        "scope": "kernel-checked descent, relation annihilation, split quotient injection and invariant scalar blindness",
        "nonclaims": [
            "No Chow groups, actual overlap geometry, fan incidence or finite-union Chow presentation formalized.",
            "No geometric projector, lifted symmetry, or four-class dimension bound formalized.",
            "No solid category, Gamma functor, AC transition, analytic continuation or source theorem formalized.",
        ],
    }


def conditioned():
    old = read("theory272-conditioned-halo.json")
    blind = read("theory273-blind-halo.json")
    blind_clients = {c["client_id"]: c for c in blind["clients"]}
    descriptions = {
        "classical-hodge": (
            "new scoped split Chow route and local residual reduction",
            "Actual overlap Chow invariance yields split eight-endpoint minus summand; same-cycle nonzero beta and diagonal symmetry give dimension >=4.",
            "Local endpoint Chow groups, scalar anti-character detector, motivic total cocycle and all three global standing outputs remain.",
            ["theory273-hodge.md", "theory273-hodge-independent-review.json"]),
        "condensed-perfectoid": (
            "new native separator and split completion residual",
            "Actual nonzero Gamma-invisible E-local t-invertible object; counit reflector/probe family and guarded R-cellular section detection.",
            "Specified perfectoid receiver adapter, native defect evaluation, effective descent and ComparisonNerve remain; E outer exchange remains proved.",
            ["theory273-solid.md", "theory273-solid-independent-review.json"]),
        "categorical-kahler": (
            "unchanged", "No changed native same-carrier response/moment or geometric-arrow input.",
            "All four standing missing-native-output obligations unchanged.", []),
        "discrete-lie": (
            "unchanged", "Finite AC boundary transport gives no ambient equivariant/building/measurable-boundary realization.",
            "All four standing missing-native-output obligations unchanged.", []),
    }
    clients = deepcopy(old["clients"])
    for client in clients:
        identity = client["client_id"]
        b = blind_clients[identity]
        assert client["unchanged_spec_digest"] == b["spec_digest"]
        assert sha(b["spec_path"]) == b["spec_file_sha256"]
        assert all(o["status"] == "open" for o in client["obligations"])
        classification, delta, residual, proofs = descriptions[identity]
        client.update({
            "delta": delta, "route_change_class": classification,
            "blind_result": b["blind_result"], "residual_before": b["residual"],
            "residual_after": residual, "frontier_evidence": [pin(p) for p in proofs],
            "standing_obligation_ASTs_unchanged": True,
            "conditioned_deep_attack": identity in ("classical-hodge", "condensed-perfectoid"),
            "spec_file": pin(b["spec_path"]),
            "authority": "advisory conditioned receipt; authoritative adjudication remains main-owned",
        })
    return {
        "schema": "Theory273ConditionedHalo-v1", "baseline_commit": BASELINE,
        "source": pin("theory273-conditioned-halo.md"),
        "blind_packet_sha256": sha("theory273-blind-halo.json"),
        "parent_conditioned_receipt": pin("theory272-conditioned-halo.json"),
        "role": "fresh blind four-client sentinel followed by typed frontier conditioning and independent reviewers",
        "clients": clients, "registry_unchanged": "benchmark-clients/manifest-v31.json",
        "registry_pin": pin("benchmark-clients/manifest-v31.json"),
        "all_fifteen_hard_gates_remain_open": True, "hard_obligations_discharged": 0,
        "inherited_scoped_exchange_discharge": True, "automatic_promotions": 0,
        "orthogonal_corpus": pin("theory273-corpus-review.json"),
        "corpus_native_standing_adapter_supplied": False,
        "no_change_clients": ["categorical-kahler", "discrete-lie"],
    }


def policy():
    baseline = read("theory273-baseline.json")
    for review_path in ("theory273-hodge-independent-review.json",
                        "theory273-solid-independent-review.json"):
        reviewed = read(review_path)["reviewed"]
        assert sha(reviewed["path"]) == reviewed["sha256"]
    for family in ("mellin", "ac"):
        proof = f"theory273-{family}.md"
        assert sha(proof) == read(f"theory273-{family}-independent-review.json")["pins"][proof]
    versions = {
        key: {"path": path, "sha256": baseline["pins"][path]}
        for key, path in baseline["current"]["data"].items()
    }
    versions.update({
        "benchmark": pin("benchmark-clients/manifest-v31.json"),
        "environment": pin("SETUP.md"),
        "blind": pin("theory273-blind-halo.json"),
        "protocol": pin("atlas-trajectory-synthesis-protocol.md"),
    })
    rows = [trajectory(spec, versions) for spec in FAMILIES]
    raw = sorted({p for s in FAMILIES for p in s["proofs"] + s["checks"]})
    return {
        "schema": "Theory273Policy-v1", "baseline_commit": BASELINE,
        "source": pin("theory273-policy.md"), "exporter": pin("apoly/theory273_auxiliary.py"),
        "trajectories": rows, "families": len(rows), "canonical_records": len(rows),
        "raw_companion_artifacts": len(raw), "raw_companion_pins": [pin(p) for p in raw],
        "action_steps": sum(len(s["steps"]) for s in FAMILIES),
        "effective_independent_sample_size": None,
        "sample_size_interpretation": "five mathematical families, not five statistically independent samples; ESS not estimated",
        "canonicalization": {
            "local_action_addresses": "sequential indices; provenance paths excluded from feature projection",
            "serialization": "sorted compact JSON",
            "companion_quotient_sizes": {s["id"]: len(s["proofs"] + s["checks"]) for s in FAMILIES},
            "independent_proofs_and_hostiles": "retained as attached provenance, never counted as independent training cases",
            "commuting_orders": "not quotienting orders without a supplied coherence certificate",
            "automatic_mathematical_canonicalizer_claimed": False,
        },
        "symbolic_native_comparison": ac_summary(),
        "learning_readiness": {
            "gate": "closed", "training_enabled": False,
            "RL_or_return_conditioned_enabled": False, "weights_written": False,
            "new_model_evaluation": False, "temporal_holdout": False,
            "whole_lineage_holdout": False, "masked_route_evaluation": "not run",
            "hostile_abstention_metric": "not run; no learned proposal policy",
            "calibration": "not run", "useful_partial_constructions": [
                "literal paid AC certificates despite no fresh yield gain",
                "R-cellular positive detection criterion plus retained invisible residue",
                "local Chow reduction without scalar or motivic completion",
            ],
            "deterministic_replay_scope": "stable export hashes and inherited exact AC execution; abstract category proof states are not executed",
            "leakage_audit": "prospective historical-orbit exclusion in AC; same-lineage task and prior theorem visible; final export curated after outcomes",
            "features_exclude": ["campaign/work identifiers", "source filenames", "authority labels", "terminal verdicts"],
            "proposal_time_masking": "not a ready-to-train feature matrix; future states, terminal outcomes and review results must be masked for any prospective learned episode",
            "native_guard_scope": "actual AC input/target/resource tests; written receiver guards for nonexecuted proofs",
            "equal_checker_learned_gain": "not evaluated; symbolic comparison only",
        },
        "lane_minimum": "canonical campaign-local trajectory export and bounded symbolic baseline evaluation",
        "exports_do_not_admit_training_or_atlas_automatically": True,
        "shared_canonical_index_mutated": False,
        "automatic_promotions": 0,
    }


def corpus():
    review = read("theory273-corpus-review.json")
    assert review["blind_packet_sha256"] == sha("theory273-blind-halo.json")
    return {
        "schema": "Theory273Corpus-v1", "baseline_commit": BASELINE,
        "automatic_promotions": 0, "blind_first": pin("theory273-blind-halo.json"),
        "parent_receipt": pin("theory272-corpus.json"),
        "packets": [pin(p) for p in (
            "theory273-corpus-review.json", "theory273-hodge-independent-review.json",
            "theory273-solid-independent-review.json", "theory273-mellin-independent-review.json",
            "theory273-ac-independent-review.json")],
        "pinned_primary_source": deepcopy(review["source"]),
        "source_authority": "properness/all-perfect-twist theorems remain source-scoped; local consequences have separate written derivations",
        "reading_record": "full relevant Sanders mathematical body and proofs; primary Stacks projective-space Cech input; source-scope audits in native solid/Hodge/Mellin review packets",
        "orthogonal_result": "chosen thick-generator detection, finite projective-bundle probes, P2 omission controls and equal-values/nonisomorphic-skyscrapers hostile",
        "retained_source_slips": deepcopy(review["source_slips"]),
        "native_other_receiver_adapter_supplied": False,
        "downloads": 0, "mirror_mutations": 0,
        "inherited_necessary_source_reread_timing": "solid construction reread its already-cited foundational source under express parent authorization before fresh blind freeze; broad new corpus reading followed the freeze",
        "question_retrieval_experiment": "separate campaign lane; not silently included or credited as origin in this corpus receipt",
        "hard_obligations_discharged": 0,
        "main_admission_required": True,
    }


def obligation_cards(halo):
    return sorted(
        [{"client_id": client["client_id"], **deepcopy(obligation)}
         for client in halo["clients"] for obligation in client["obligations"]],
        key=lambda card: (card["client_id"], card["id"]))


def halo_manifest():
    parent = read("theory272-conditioned-halo.json")
    target = read("theory273-conditioned-halo.json")
    before, after = obligation_cards(parent), obligation_cards(target)
    assert before == after
    reconstructed = deepcopy(parent)
    for client in reconstructed["clients"]:
        client["obligations"] = [
            {k: v for k, v in c.items() if k != "client_id"}
            for c in after if c["client_id"] == client["client_id"]]
        original = next(c for c in parent["clients"] if c["client_id"] == client["client_id"])
        assert sorted(client["obligations"], key=lambda x: x["id"]) == sorted(original["obligations"], key=lambda x: x["id"])
    assert obligation_cards(reconstructed) == before
    return {
        "schema": "Theory273HaloManifest-v1", "baseline_commit": BASELINE,
        "parent_manifest": "halo-deltas/theory272/manifest.json",
        "parent_manifest_sha256": sha("halo-deltas/theory272/manifest.json"),
        "parent_conditioned_receipt": pin("theory272-conditioned-halo.json"),
        "conditioned_receipt": pin("theory273-conditioned-halo.json"),
        "packets": [pin(p) for p in ("theory273-blind-halo.json",
            "theory273-conditioned-halo.json", "theory273-corpus.json", "theory273-policy.json")],
        "parent_client_count": len(parent["clients"]), "target_client_count": len(target["clients"]),
        "parent_obligation_count": len(before), "delta_obligation_count": 0,
        "target_obligation_count": len(after), "original_hard_obligation_ids": len(before),
        "conditioned_obligation_cards": after,
        "parent_obligation_digest": digest(before), "target_obligation_digest": digest(after),
        "obligation_roundtrip_validated": True, "all_cards_open": all(c["status"] == "open" for c in after),
        "scoped_advanced_clients": ["classical-hodge", "condensed-perfectoid"],
        "no_change_clients": ["categorical-kahler", "discrete-lie"],
        "global_hard_obligations_discharged": 0,
        "inherited_scoped_exchange_discharge": True, "automatic_promotions": 0,
        "authority": "append-only halo preparation; no inferred global closure; main admission required",
    }


def build(base_only=False):
    records = {
        "theory273-formal.json": formal(),
        "theory273-policy.json": policy(),
        "theory273-conditioned-halo.json": conditioned(),
        "theory273-corpus.json": corpus(),
    }
    if not base_only:
        records["halo-deltas/theory273/manifest.json"] = halo_manifest()
    return records


def self_check(records):
    assert set(records) in ({"theory273-formal.json", "theory273-policy.json",
                            "theory273-conditioned-halo.json", "theory273-corpus.json"},
                           {"theory273-formal.json", "theory273-policy.json",
                            "theory273-conditioned-halo.json", "theory273-corpus.json",
                            "halo-deltas/theory273/manifest.json"})
    assert all(r["automatic_promotions"] == 0 for r in records.values())
    p = records["theory273-policy.json"]
    assert p["families"] == 5 and p["action_steps"] == 21
    assert len({r["canonical_digest"] for r in p["trajectories"]}) == 5
    for row in p["trajectories"]:
        feature = row["canonical_features"]
        assert row["canonical_digest"] == digest(feature)
        for index, step in enumerate(feature["construction_ast"]):
            assert step["node"] == index
            assert step["state_hash"] == digest(step["state"])
            assert all(parent < index for parent in step["depends_on"])
    assert not p["learning_readiness"]["training_enabled"]
    h = records["theory273-conditioned-halo.json"]
    assert len(h["clients"]) == 4
    assert sum(len(c["obligations"]) for c in h["clients"]) == 15
    assert all(c["hard_gate_status"] == "unchanged-open" for c in h["clients"])
    assert len(records["theory273-formal.json"]["axioms_by_theorem"]) == 5
    if "halo-deltas/theory273/manifest.json" in records:
        m = records["halo-deltas/theory273/manifest.json"]
        assert m["parent_client_count"] == m["target_client_count"] == 4
        assert m["parent_obligation_count"] == m["target_obligation_count"] == 15
        assert m["delta_obligation_count"] == 0 and m["obligation_roundtrip_validated"]
    checked_pins = set()
    def walk(value):
        if isinstance(value, dict):
            if "path" in value and "sha256" in value:
                assert sha(value["path"]) == value["sha256"], value["path"]
                checked_pins.add(value["path"])
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)
    walk(records)
    return {
        "schema": "Theory273AuxiliaryCheck-v1", "records": len(records),
        "canonical_families": 5, "canonical_actions": 21,
        "standing_clients": 4, "hard_obligations_retained": 15,
        "unique_provenance_pins_verified": len(checked_pins),
        "parent_target_obligation_counts": [15, 15],
        "obligation_roundtrip_validated": "halo-deltas/theory273/manifest.json" in records,
        "native_moves_executed": 0, "lean_recompiled_by_exporter": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit", action="store_true")
    parser.add_argument("--emit-base", action="store_true",
                        help="first publication stage; emit four base records before byte-pinning them in the halo manifest")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    records = build(base_only=args.emit_base)
    result = self_check(records)
    if args.emit or args.emit_base:
        print(json.dumps(records, sort_keys=True))
    else:
        for path, expected in records.items():
            assert read(path) == expected, f"stale or changed auxiliary artifact: {path}"
        print(json.dumps(result, indent=2, sort_keys=True))
