#!/usr/bin/env python3
"""Metadata-only predecessor inventory and proposed discovery execution order."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
from common import inventory, now, pin, read, write

R = Path(__file__).resolve().parents[3]
B = Path(__file__).resolve().parent
scope = read(R, "planning/after-theory365/scope-v2.json")
parents, facets, operative, candidates = inventory(scope)
routes = scope["retained_pending_cross_line_routes_from_theory365"]["routes"]
proposals = [
    dict(id="CM7-to-standing-targets", terms="primitive cyclotomic CM abelian Hodge tensor Galois divisor correspondence Kuga Satake",
         target_parent_ids=["hodge-cubic329-producer-growth", "hodge-cubic329-target-membership", "compiler-global-retained-choice"],
         guard="A named CM7 carrier/divisor switch supplies no literal329/octic/KS tensor map; coefficients, codimension, Galois field and effectivity remain separate."),
    dict(id="integral-same-open-native-weight", terms="integral blowup localization Gysin weight complex normal crossing cyclic cover torsion",
         target_parent_ids=["poly-snc-integral-weight-comparison", "poly-affine-period-compactification", "affine-pochhammer-full-period-producer"],
         guard="Same affine open and rational MHS do not identify native filtered chain complexes or integral eigensplittings."),
    dict(id="actual-nonuniform-Work2", terms="graph cycle norm polyhedral duality transportation weighted correction finite optimal flow",
         target_parent_ids=["work2-original-nonuniform-radius", "ordered-circuit-work2-relift"],
         guard="Original324/486/85 operands and all18 unequal masses/global84 phases required; no uniform-three-star extrapolation."),
    dict(id="clock-effective-density-and-Mellin", terms="Dirichlet mean gamma mixture Cauchy subordinator Stein density Mellin logarithmic singularity certified quadrature",
         target_parent_ids=["object-variety-law-adapter", "gamma-stein-charts", "foxh-positive-heat-producer"],
         guard="Finite arithmetic maps are not random primitives or analytic evaluators; moment strips/continuation branches stay explicit."),
    dict(id="clock-normal-entropy-reopening", terms="von Neumann subordination quantum entropy uniform integrability relative entropy hypercontractivity",
         target_parent_ids=["376-rdic-smooth-core", "ricci-spectral-rdic-bridge", "gamma-native-finite-ancilla"],
         guard="Normal ancillary cb convergence gives no entropy continuity; exact energy/entropy producer and algebra/state topology required."),
    dict(id="mod3-native-local-system-route", terms="finite index rank one local system cubical cup twisting finite field monodromy Milnor Frobenius",
         target_parent_ids=routes[0]["parents"],
         guard="F3 makes2 a unit; integralZ obstruction stays. Z4/index2 is not a Property-T/building theorem; Milnor grading/variance stays separate."),
    dict(id="closed-moment-relative-Maslov-route", terms="moment Lagrangian relative homotopy Maslov minimal disk monotone common potential Floer",
         target_parent_ids=["categorical-moment-floer-adapter"],
         guard="Actual closed periodic carrier/two fixed components before source criterion; topology/disc indices alone prove neither m0 norHF."),
    dict(id="history-faithful-observer", terms="Magnus completed tensor positive word faithful Chen signature smooth flat germ analytic differential field",
         target_parent_ids=["t356-true-recorder", "eml-generator-completeness-invariant", "376-poly-whole-box-map"],
         guard="Positive words versus free group, full history versus fixed jet, smooth versus analytic and checkpoint decoder remain separate."),
    dict(id="prismatic-finite-characteristic-reopening", terms="finite Nygaard filtered minor valuation positive dimensional formal scheme Milnor characteristic",
         target_parent_ids=["prismatic-filtered-native-receiver", "t356-source-inseparable", "t356-source-filtration"],
         guard="Finite Milnor observers do not realize a positive-dimensional Nygaard complex or infinite-tower/solid tensor adapter.")]
for proposal in proposals:
    if set(proposal["target_parent_ids"]) - set(parents):
        raise ValueError("Unretained proposed parent: " + proposal["id"])
plan = dict(schema="Theory366DiscoverySourceFreezePlan-v1", prepared_utc=now(),
    authority="Metadata planning only. No Source, corpus lookup, constructor or native checker has run.",
    predecessor_complete_scope=pin(R, "planning/after-theory365/scope-v2.json"),
    current_configuration=pin(R, "theory365-search-current-v3.json"), current_manual=pin(R, "theory365-search-manual-v3.md"),
    counts=dict(parents=len(parents), historical_and_current_facet_ids=len(facets),
                facet_record_variants=sum(len(f["record_variants"]) for f in facets.values()),
                operative_facets=len(operative), candidate_extensions=len(candidates), cp_tests=9, prym_tests=9,
                projector_actions=5, pending_cross_line_routes=len(routes),
                requests=len(parents)+len(operative)+len(candidates)+9+9+5+len(routes)),
    planned_scope="campaign-code/theory366/execution-scope-v1.json", planned_baseline="theory366-baseline.json",
    required_order=[
        "Root pins the full execution scope and baseline at a clean committed opening.",
        "Fresh blind four-client packet freezes before literature challenge or actual Source execution.",
        "Root writes LosslessProspectiveOpeningGate-v1 pinning the actual scope, baseline and blind packet.",
        "prepare_portfolio.py freezes all original records and exactly200 proposals; it initializes no Source.",
        "Root reviews exact proposal/context/code pins and writes a separate SearchReady seal explicitly authorizing Source.",
        "All future own/global directories needed during the run already exist. Root prevents new top-level/apoly filenames/commits or pinned ancestor mutations until actual Source closes.",
        "run_portfolio.py runs one actual full backend and Source arms, limit4, zero native checker; every result/allowed literal rejection receives immediate raw and receipt.",
        "seal_execution.py exposes all actual evidence without replay. Fresh source readers/receiver constructors consume it afterward."],
    original_parent_request_policy="Exact original registered question punctuation/terms unchanged; completion test/action and full scope/current operand retained by immutable pointers. Baseline context must resolve one exact parent.",
    nonparent_query_policy="Punctuation-free32-term conventional lexical subsets of explicit remaining operands; full guards/provenance/watches/variants independently frozen. No intent/native input inferred.",
    rejection_policy="Only exact inherited ValueError declared-intent-not-visible/conflicting-declared-intent is a bounded captured branch; unexpected branches freeze and stop. No bypass, reseal or no-path claim.",
    planned_orthogonal_historical_questions=proposals,
    source_first_origin_claim="Prospective question freeze before new source reading or mathematical constructor choice; historical inputs retain their origins.",
    no_source_or_math_execution=True, automatic_promotions=0, native_checker_calls=0,
    code_pins=[pin(R, B / name) for name in ("common.py", "prepare_plan.py", "prepare_portfolio.py", "run_portfolio.py", "seal_execution.py")],
    old_infrastructure_provenance=[pin(R, "campaign-code/theory365/discovery-prep/common.py"),
                                  pin(R, "campaign-code/theory365/discovery-prep/prepare_portfolio.py"),
                                  pin(R, "campaign-code/theory365/root/watch_current.py")],
    inheritance_boundary="common.py is byte-identical lossless metadata infrastructure. New scripts consume the actual complete scope and fresh requests; no old retrieval outcome is copied.",
    metadata_preparation_correction="An initial in-memory plan used a relative directory for relative_to; no artifact or Source existed. This absolute-root generator corrects that path handling.",
    prepared_child_directories=[str(p.relative_to(R)) for p in sorted(B.rglob("*")) if p.is_dir()])
print(write(R, B, "freeze-plan-v1.json", plan), flush=True)
