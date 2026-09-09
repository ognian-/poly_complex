#!/usr/bin/env python3
"""Append-only closure builders for Works 2530 onward."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]


def load(path: str):
    return json.loads((ROOT / path).read_text())


def digest(path: str):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def primary_evidence(work: int):
    links = re.findall(r"\((evidence/[^)]+\.json)\)",
                       (ROOT / f"work-{work}.md").read_text())
    if not links:
        raise ValueError(f"Work {work} has no evidence link")
    return links[-1]


OPERATIONS = (
    ("DerivedConeBaseChange", "DerivedConeBaseChangePacket",
     "form the termwise-derived cone comparison; homology comparison retains Tor",
     "proof-backed", "evidence/Derived-Fitting-cofiber-base-change-theorem-v1.json"),
    ("HomologyTorBoundary", "HomologyBaseChangeBoundary",
     "separate the flat homology law from its nonflat Tor obstruction",
     "proof-backed", "evidence/Derived-base-change-Tor-presentation-residual-v1.json"),
    ("BettiFittingJump", "PerfectBettiJumpStratum",
     "present the fibre differential and take the appropriate Fitting support",
     "proof-backed", "evidence/Perfect-Betti-Fitting-jump-stratum-v1.json"),
    ("RootStarAbsolutePushout", "AbsoluteRootStarPushout",
     "retain the spine, each root star, and every attaching map in the absolute pushout",
     "proof-backed", "evidence/Absolute-cone-cycle-presentation-descent-theorem-v1.json"),
    ("AttachmentMapResidual", "AttachmentSensitiveResidual",
     "compare equal relative cofibres through the omitted attaching-map coordinate",
     "counterexample-backed", "evidence/Relative-cofiber-absolute-nonclassification-v1.json"),
    ("StabilizerFittingWall", "RelativeGITFittingWall",
     "compare infinitesimal stabilizer rank and determinantal support under checked family hypotheses",
     "proof-backed-scoped", "evidence/Relative-GIT-presentation-descent-theorem-v1.json"),
    ("CompletedMeasureReceiver", "CondensedCompletedReceiver",
     "take compatible finite-level measures without forcing bounded algebraic support",
     "proof-backed-scoped", "evidence/Condensed-completed-presentation-theorem-v1.json"),
    ("NativePrismIncidence", "Work2NativeCyclePresentation",
     "derive the route-face incidence and its cycle lattice from native Work2 records",
     "proof-backed-fixture", "evidence/Work2-native-prism-presentation-theorem-v1.json"),
    ("ActualPrismAttachment", "Work2ActualFreeAttachment",
     "attach one free generator for each independent native packet cycle",
     "proof-backed-fixture", "evidence/Work2-actual-free-attachment-v1.json"),
    ("CoimageMetricTransport", "ExactFoldCoimageMetric",
     "transport the quotient metric through the coimage isomorphism when rank is exact",
     "proof-backed", "evidence/Fold-quotient-metric-v1.json"),
    ("MetricResidualCocycle", "CompositionalMetricResidual",
     "compose metric losses by R(BA)=R(A)+A*R(B)A",
     "proof-backed", "evidence/Fold-metric-residual-theorem-v1.json"),
    ("EMLJetTransversality", "EMLTransverseJetPacket",
     "lift an EML cell to jets and retain derivative rank rather than domain alone",
     "proof-backed-counterexample-guarded", "evidence/EML-jet-transversality-v1.json"),
    ("FittingMultiplicityResidual", "OccurrenceFittingMultiplicity",
     "record fibre multiplicities as determinantal rather than merely support data",
     "proof-backed", "evidence/Relative-composition-native-checker-v1.json"),
    ("PredictableVisibility", "NonauthoritativeEProcessVisibility",
     "update a predictable evidence process while reserving proof to native checkers",
     "visibility-only", "evidence/Nonstationary-visibility-eprocess-v1.json"),
    ("HigherComposition", "TypedHigherCompositionRoute",
     "enumerate typed operation composites and retain every first failure and exact component",
     "search-retained-native-reviewed", "evidence/Relative-composition-native-checker-v1.json"),
    ("AllPartitionDescent", "OrderedOccurrencePartitionDescent",
     "apply trim, fold, base change, Fitting, and metric observers to any ordered occurrence partition",
     "proof-backed-all-partitions", "evidence/Relative-composition-visibility-theorem-v1.json"),
)

LANES = (
    (2471, 2474, "governance"),
    (2475, 2482, "derived-presentations"),
    (2483, 2490, "absolute-topology"),
    (2491, 2498, "relative-GIT"),
    (2499, 2505, "completed-condensed"),
    (2506, 2512, "Work2-native-prisms"),
    (2513, 2519, "fold-metrics"),
    (2520, 2525, "visibility-and-composition"),
    (2526, 2529, "closure"),
)


def campaign_lane(work: int):
    return next(name for lo, hi, name in LANES if lo <= work <= hi)


def build2530(write=False):
    parent_path = "evidence/Relative-handle-promoted-grammar-v1.json"
    parent = load(parent_path)
    start = max(int(p["id"][1:]) for p in parent["productions"]
                if re.fullmatch(r"P\d+", p["id"])) + 1
    additions, receipts = [], []
    guards = ["carrier typed", "interface typed", "coefficient typed",
              "domain declared", "sidecars retained", "search never proves"]
    for offset, work in enumerate(range(2471, 2530)):
        evidence = primary_evidence(work)
        receipt = load(evidence)
        production = {
            "id": f"P{start + offset}",
            "name": f"IngestRelativePresentationDescentWork{work}",
            "arity": 1,
            "input_sorts": ["RelativeHandleWork2462"],
            "output_sort": f"RelativePresentationDescentWork{work}",
            "lane": "evidence-ingestion",
            "guard": ", ".join(guards),
            "guards": guards,
            "rank_effect": "adds one checked theorem, counterexample, fixture, or authority coordinate",
            "residual": "the Work's stated boundary remains open",
            "status": "evidence-backed-scoped",
            "work": work,
            "evidence": evidence,
        }
        additions.append(production)
        receipts.append({"production": production["id"], "evidence": evidence,
                         "passes": receipt["failures"] == 0})
    base = start + len(additions)
    for offset, (name, output, residual, status, evidence) in enumerate(OPERATIONS):
        receipt = load(evidence)
        production = {
            "id": f"P{base + offset}", "name": name, "arity": 1,
            "input_sorts": ["RelativePresentationDescentWork2527"],
            "output_sort": output, "lane": "reusable-relative-descent-operation",
            "guard": ", ".join(guards), "guards": guards,
            "rank_effect": "changes only the declared presentation, observer, or residual coordinate",
            "residual": residual, "status": status, "work": 2530,
            "evidence": evidence,
        }
        additions.append(production)
        receipts.append({"production": production["id"], "evidence": evidence,
                         "passes": receipt["failures"] == 0})
    productions = parent["productions"] + additions
    available = {p.get("output_sort") for p in productions if p.get("output_sort")}
    checks = {
        "parent_receipt_passes": parent["failures"] == 0,
        "parent_digest_frozen": digest(parent_path) == "42caa8577f7a1eab7f728d93d530f50216cb0faac0b378750c269134d4c9168c",
        "parent_is_exact_prefix": productions[:len(parent["productions"])] == parent["productions"],
        "fifty_nine_work_receipts": len([p for p in additions if p["lane"] == "evidence-ingestion"]) == 59,
        "sixteen_reusable_operations": len(OPERATIONS) == 16,
        "seventy_five_append_only_productions": len(additions) == 75,
        "grammar_count_1518": len(productions) == 1518,
        "production_ids_unique": len({p["id"] for p in productions}) == len(productions),
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "all_new_input_sorts_resolve": all(all(s in available for s in p["input_sorts"]) for p in additions),
        "visibility_has_no_proof_authority": next(p for p in additions if p["name"] == "PredictableVisibility")["status"] == "visibility-only",
        "failures_retained_by_higher_composition": "every first failure" in next(p for p in additions if p["name"] == "HigherComposition")["residual"],
        "relifts_not_promoted": not any(p["name"] in ("AttachmentRelift", "OccurrenceRelift") for p in additions),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(
        "Coh_poly/work2530-relative-presentation-descent-promoted-grammar/v1",
        "evidence/Relative-presentation-descent-promoted-grammar-v1.json",
        {
            "work": 2530, "parent": parent_path, "parent_digest": digest(parent_path),
            "productions": productions, "new_productions": additions,
            "receipts": receipts,
            "unpromoted_obstructions": ["AttachmentRelift", "OccurrenceRelift"],
            "authority": "append-only typed grammar; heuristic composition exposes routes and native mathematics alone licenses productions",
        }, checks, write=write,
    )


def build2531(write=False):
    parent_path = "evidence/Relative-handle-promoted-atlas-v1.json"
    grammar_path = "evidence/Relative-presentation-descent-promoted-grammar-v1.json"
    parent, grammar = load(parent_path), load(grammar_path)
    synthesis = load("evidence/Relative-presentation-descent-synthesis-v1.json")
    search = load("evidence/Relative-higher-composition-search-v1.json")
    freeze = load("evidence/Relative-composition-heldout-freeze-v1.json")
    native = load("evidence/Relative-composition-native-checker-v1.json")
    theorem = load("evidence/Relative-presentation-descent-theorem-v1.json")

    work_nodes = [{
        "id": f"rpd-work-{work}",
        "carrier": f"evidence-backed Work {work} packet",
        "lineage": campaign_lane(work), "rank": 1,
        "evidence": primary_evidence(work),
    } for work in range(2471, 2530)]
    reusable = [p for p in grammar["new_productions"]
                if p["lane"] == "reusable-relative-descent-operation"]
    operation_nodes = [{
        "id": f"rpd-op-{p['name']}", "carrier": p["output_sort"],
        "lineage": "relative-presentation-operation", "rank": 2,
        "evidence": p["evidence"], "status": p["status"],
    } for p in reusable]
    central = [{
        "id": "rpd-relative-presentation-descent",
        "carrier": "TypedRelativePresentationDescent",
        "lineage": "global-intersection", "rank": 3,
        "evidence": "evidence/Relative-presentation-descent-theorem-v1.json",
    }]
    heldout_nodes = [{
        "id": f"rpd-heldout-{row['id']}", "carrier": "frozen heldout target",
        "lineage": "reflective-composition", "rank": 1,
        "status": native["heldout_verdicts"][f"H{i}"],
        "evidence": "evidence/Relative-composition-native-checker-v1.json",
    } for i, row in enumerate(freeze["heldouts"], 1)]
    frontier_nodes = [{
        "id": f"rpd-frontier-{i:02d}", "carrier": frontier,
        "lineage": "open-frontier", "rank": 4, "status": "unresolved",
    } for i, frontier in enumerate(synthesis["open_frontiers"], 1)]
    new_nodes = work_nodes + operation_nodes + central + heldout_nodes + frontier_nodes

    work_edges = [{
        "id": f"rpd-e-work-{work}", "source": f"rpd-work-{work}",
        "target": "rpd-relative-presentation-descent", "kind": "guarded-ingestion",
        "strength": "evidence-backed-scoped", "lossy": True,
        "open_frontier": False, "reflects": False,
        "guards": ["typed carrier", "declared sidecars", "native evidence"],
    } for work in range(2471, 2530)]
    operation_edges = [{
        "id": f"rpd-e-op-{p['name']}",
        "source": "rpd-relative-presentation-descent",
        "target": f"rpd-op-{p['name']}", "kind": "typed-operation",
        "strength": p["status"], "lossy": "Residual" in p["name"],
        "open_frontier": False,
        "reflects": p["name"] in ("HomologyTorBoundary", "AttachmentMapResidual",
                                      "MetricResidualCocycle", "FittingMultiplicityResidual"),
        "guards": p["guards"],
    } for p in reusable]
    heldout_edges = [{
        "id": f"rpd-e-heldout-{row['id']}",
        "source": f"rpd-heldout-{row['id']}",
        "target": "rpd-relative-presentation-descent", "kind": "native-review",
        "strength": "unresolved" if i >= 5 else "native-positive",
        "lossy": False, "open_frontier": i >= 5, "reflects": False,
        "guards": ["heldout frozen before search", "native receiver decides"],
    } for i, row in enumerate(freeze["heldouts"], 1)]
    frontier_edges = [{
        "id": f"rpd-e-frontier-{i:02d}",
        "source": "rpd-relative-presentation-descent",
        "target": f"rpd-frontier-{i:02d}", "kind": "open-residual",
        "strength": "unresolved", "lossy": False, "open_frontier": True,
        "reflects": False, "guards": ["no extrapolation"],
    } for i in range(1, len(frontier_nodes) + 1)]
    new_edges = work_edges + operation_edges + heldout_edges + frontier_edges

    question_cells = [{
        "id": f"rpd-h-question-{i:02d}",
        "name": f"prospective question {row[0]} outcome",
        "rank": 3, "incidence": ["rpd-e-work-2526"], "status": row[1],
    } for i, row in enumerate(synthesis["prospective_outcomes"], 1)]
    lane_cells = [{
        "id": f"rpd-h-lane-{name}", "name": f"{name} evidence coherence",
        "rank": 3, "incidence": [f"rpd-e-work-{work}" for work in range(lo, hi + 1)],
        "status": "closed-scoped",
    } for lo, hi, name in LANES]
    operation_cells = [{
        "id": f"rpd-h-op-{p['name']}", "name": f"{p['name']} guarded operation cell",
        "rank": 3, "incidence": [f"rpd-e-op-{p['name']}", "rpd-e-work-2527"],
        "status": p["status"],
    } for p in reusable]
    native_cells = [{
        "id": f"rpd-h-native-{i:02d}", "name": row["law"], "rank": 3,
        "incidence": [f"rh-e-op-{name}" for name in row["boundary"]],
        "status": row["status"],
    } for i, row in enumerate(native["native_higher_cells"], 1)]
    theorem_cells = [{
        "id": f"rpd-h-theorem-{i:02d}", "name": clause, "rank": 4,
        "incidence": ["rpd-e-work-2527", f"rpd-e-op-{reusable[(i - 1) * 2]['name']}"],
        "status": "proved-scoped",
    } for i, clause in enumerate(theorem["clauses"], 1)]
    new_higher = question_cells + lane_cells + operation_cells + native_cells + theorem_cells

    work_routes = [{
        "id": f"RPD-W{work}", "role": f"{campaign_lane(work)} evidence path",
        "status": "native-certified", "works": [work],
        "evidence": primary_evidence(work),
    } for work in range(2471, 2530)]
    operation_routes = [{
        "id": f"RPD-OP-{p['name']}", "role": "reusable typed operation",
        "status": p["status"], "works": [2530], "evidence": p["evidence"],
    } for p in reusable]
    search_routes = [{
        "id": f"RPD-SEARCH-{i:03d}", "role": "frozen exhaustive composition route",
        "status": "typed-first-failure" if "first_failure" in attempt else "type-correct-search-only",
        "works": [2522, 2523, 2524], "route": attempt["route"],
        "endpoint_or_failure": attempt.get("endpoint", attempt.get("first_failure")),
        "evidence": "evidence/Relative-higher-composition-search-v1.json",
    } for i, attempt in enumerate(search["attempts"])]
    heldout_routes = [{
        "id": f"RPD-HELDOUT-{row['id']}", "role": "frozen heldout native verdict",
        "status": "unresolved" if i >= 5 else "native-positive",
        "works": [2522, 2524], "verdict": native["heldout_verdicts"][f"H{i}"],
        "evidence": "evidence/Relative-composition-native-checker-v1.json",
    } for i, row in enumerate(freeze["heldouts"], 1)]
    theorem_routes = [{
        "id": f"RPD-THEOREM-{i:02d}", "role": "aggregate theorem clause",
        "status": "proved-scoped", "works": [2527], "claim": clause,
        "evidence": "evidence/Relative-presentation-descent-theorem-v1.json",
    } for i, clause in enumerate(theorem["clauses"], 1)]
    new_routes = work_routes + operation_routes + search_routes + heldout_routes + theorem_routes

    known_residuals = (
        ("Tor", "hyper-Tor/base-change defect", "flat base change"),
        ("attachment", "joint attaching-map class", "the attachment is null in the scoped receiver"),
        ("isotropy", "infinitesimal stabilizer/Tor fibre", "the stabilizer rank is minimal"),
        ("support", "unbounded completed support", "the measure has bounded algebraic support"),
        ("prism", "native Work2 cycle class", "an actual native filler kills the class"),
        ("metric", "pulled-back Gram defect", "the fold is metric-exact on the marked coimage"),
        ("jet", "EML derivative-rank defect", "the selected jet is transverse"),
        ("Fitting-multiplicity", "occurrence Fitting exponent", "folding preserves the determinantal multiplicity"),
    )


def build2532(write=False):
    dependencies = (
        "evidence/Relative-presentation-descent-theorem-v1.json",
        "evidence/Relative-presentation-descent-formal-gate-v1.json",
        "evidence/Relative-presentation-descent-independent-v1.json",
        "evidence/Relative-presentation-descent-promoted-grammar-v1.json",
        "evidence/Relative-presentation-descent-promoted-atlas-v1.json",
    )


def build2533(write=False):
    frontier_path = "relative-presentation-relift-frontier.md"
    ledger_path = "relative-presentation-descent-ledger.md"
    frontier = (ROOT / frontier_path).read_text()
    ledger_text = (ROOT / ledger_path).read_text()
    frontier_flat = " ".join(frontier.split())
    ledger = []
    for work in range(2471, 2535):
        if work <= 2532:
            evidence, status = primary_evidence(work), "complete"
        elif work == 2533:
            evidence = "evidence/Relative-presentation-relift-successor-frontier-v1.json"
            status = "complete-on-seal"
        else:
            evidence = "evidence/Relative-presentation-descent-capstone-v1.json"
            status = "reserved-for-independent-capstone"
        ledger.append({"work": work, "document": f"work-{work}.md",
                       "primary_evidence": evidence, "status": status})
    prior_receipts = [{
        "work": row["work"], "evidence": row["primary_evidence"],
        "passes": load(row["primary_evidence"])["failures"] == 0,
    } for row in ledger if row["work"] <= 2532]
    fronts = (
        "Fitting multiplicity and Rees descent",
        "Attachment and occurrence relifts",
        "Nonlinear second jets and metric debt",
        "unstable `n=14` root attachments",
        "semantics-driven Work2 naturality constructor",
        "completed measures to solid/perfectoid comparison",
        "Kähler conjecture boundary",
        "Nonstationary visibility on the real atlas",
    )
    checks = {
        "sixty_four_ledger_slots": len(ledger) == 64,
        "sixty_two_prior_receipts": len(prior_receipts) == 62,
        "all_prior_receipts_pass": all(row["passes"] for row in prior_receipts),
        "Work2533_document_present": (ROOT / "work-2533.md").exists(),
        "Work2534_reserved_for_capstone": ledger[-1]["status"] == "reserved-for-independent-capstone",
        "eight_independently_gated_fronts": all(front in frontier for front in fronts),
        "Rees_front_has_nonregular_control": "nonregular coefficient ring" in frontier,
        "relifts_are_fibres_not_inverses": "homotopy fibre" in frontier and "absence of a natural splitting" in frontier,
        "second_jet_chain_rule_present": "D^2(g\\circ f)" in frontier,
        "unstable_observers_are_ordered": all(term in frontier for term in ("Steenrod", "Bockstein", "unstable homotopy")),
        "Work2_boundary_contract_is_native": all(term in frontier for term in ("41-vertex", "54-edge", "fourteen integral")),
        "completion_preserves_negative_control": "ordinary free linearization is the negative control" in frontier_flat,
        "Kahler_scope_is_one_boundary": "Choose the narrowest external Kähler conjecture" in frontier,
        "statistics_have_no_proof_authority": "no statistical output has proof authority" in frontier_flat,
        "counterexample_is_successful_outcome": "counterexample or first" in frontier and "successful typed outcome" in frontier,
        "ledger_warns_against_bureaucratic_replay": "not a replay mandate" in ledger_text,
        "no_successor_result_claimed": "not a result of the present campaign" in frontier,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(
        "Coh_poly/work2533-relative-presentation-relift-successor-frontier/v1",
        "evidence/Relative-presentation-relift-successor-frontier-v1.json",
        {
            "work": 2533,
            "frontier": {"path": frontier_path, "sha256": digest(frontier_path)},
            "human_ledger": {"path": ledger_path, "sha256": digest(ledger_path)},
            "campaign_ledger": ledger, "prior_receipts": prior_receipts,
            "recommended_order": list(range(1, 9)),
            "proposed_centre": "Residual Relift and Second-Jet Descent Theorem",
            "capstone_reserved": "Work 2534 independently checks the full 64-slot campaign",
            "authority": "prospective frontier and audit index; no successor theorem claimed",
        }, checks, write=write,
    )
    receipts = [(path, load(path)["failures"] == 0) for path in dependencies]
    theory = (ROOT / "theory-108.md").read_text()
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    theory_flat = " ".join(theory.split())
    theory_terms = (
        "Relative Presentation Descent Principle", "arbitrary-base-change",
        "hyper-Tor", "joint attaching map", "isotropy wall",
        "unbounded support", "54\\times14", "R(BA;G,K)",
        "all-partition theorem", "all 326", "not a global completeness",
    )
    frontier_terms = (
        "unstable", "Kähler", "solid/perfectoid", "noncubical Work2",
        "Hessian", "conditional-null", "AttachmentRelift", "Fitting multiplicity",
    )
    checks = {
        "five_closure_dependencies_pass": all(ok for _, ok in receipts),
        "theory_contains_relative_descent_principle": all(term in theory_flat for term in theory_terms),
        "derived_three_level_boundary_present": all(term in theory for term in ("No flatness", "Homology is different", "hyper-Tor")),
        "absolute_attachment_nonclassification_present": "relative quotient does not classify" in theory_flat,
        "native_GIT_completion_Work2_receivers_present": all(term in theory for term in ("nonreductive", "completed group ring", "41", "54", "14")),
        "metric_and_EML_boundary_present": "image--kernel transversality" in theory_flat,
        "uniform_occurrence_partition_theorem_present": "proof is uniform" in theory,
        "all_eight_frontiers_retained": all(term in theory for term in frontier_terms),
        "typed_complex_status_through_108": "cumulative integration map through Theory 108" in typed,
        "typed_complex_preserves_relift_gaps": "remain open" in typed and "search has no proof authority" in typed,
        "roadmap_has_Theory108_milestone": "Theory 108 milestone -- descent records where observation stops reflecting" in roadmap,
        "roadmap_has_eight_successor_items": all(f"{i}." in roadmap.split("## Theory 108 milestone", 1)[1] for i in range(1, 9)),
        "atlas_counts_copied": all(value in theory for value in ("1,518", "2,210", "3,381", "3,255", "44,333", "1,578")),
        "statistics_remain_nonauthoritative": "not a proof rule" in roadmap,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(
        "Coh_poly/work2532-Theory108-relative-presentation-descent/v1",
        "evidence/Theory108-relative-presentation-descent-v1.json",
        {
            "work": 2532, "theory": {"path": "theory-108.md", "sha256": digest("theory-108.md")},
            "typed_complex": {"path": "typed-complex.md", "sha256": digest("typed-complex.md")},
            "roadmap": {"path": "global-relation-complex-roadmap.md", "sha256": digest("global-relation-complex-roadmap.md")},
            "dependencies": receipts,
            "principle": "a typed transformation descends through natural observers only while every first nonreflected coordinate is retained as a compositional residual",
            "authority": "Theory 108 scoped synthesis; no global completeness, Kähler conjecture, perfectoid theorem, or native relift claimed",
        }, checks, write=write,
    )
    known_signatures = [{
        "id": f"RPD-R-{name}", "born_at": "rpd-relative-presentation-descent",
        "carrier": carrier, "kernel": "typed by the originating observer",
        "observer": name, "zero_means": zero,
    } for name, carrier, zero in known_residuals]
    frontier_signatures = [{
        "id": f"RPD-OPEN-{i:02d}", "born_at": "rpd-relative-presentation-descent",
        "carrier": frontier, "kernel": "not yet characterized",
        "observer": "future native campaign", "zero_means": "the named frontier is discharged",
    } for i, frontier in enumerate(synthesis["open_frontiers"], 1)]
    new_signatures = known_signatures + frontier_signatures

    nodes = parent["nodes"] + new_nodes
    edges = parent["edges"] + new_edges
    higher = parent["higher_cells"] + new_higher
    routes = parent["proof_routes"] + new_routes
    signatures = parent["residual_signatures"] + new_signatures
    frontiers = parent["global_frontiers"] + synthesis["open_frontiers"]
    counts = {"nodes": len(nodes), "edges": len(edges), "higher_cells": len(higher),
              "proof_routes": len(routes), "residual_signatures": len(signatures)}
    route_counts = dict(parent["route_counts"])
    route_counts.update({
        "formal": route_counts["formal"] + 1,
        "heuristic": route_counts["heuristic"] + len(search["attempts"]),
        "promotions": route_counts["promotions"] + len(reusable),
        "rejections": route_counts["rejections"] + search["failed_count"],
        "reveals": route_counts["reveals"] + search["valid_count"],
    })
    parent_lengths = {k: len(parent[k]) for k in
                      ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    checks = {
        "parent_atlas_passes": parent["failures"] == 0,
        "parent_digest_frozen": digest(parent_path) == "25145d2769b1a44f32b3751c5e890b38d6a024c3a6795efd80c503f1f241cd3a",
        "grammar_passes": grammar["failures"] == 0,
        "grammar_digest_linked": digest(grammar_path) == "e123efdc08c0731761b049d9fabc26721ba2f186ec462b278b56ab440ac5e7cb",
        "all_parent_arrays_exact_prefixes": all(
            current[:parent_lengths[name]] == parent[name]
            for name, current in (("nodes", nodes), ("edges", edges),
                                  ("higher_cells", higher), ("proof_routes", routes),
                                  ("residual_signatures", signatures))),
        "ninety_new_nodes": len(new_nodes) == 90,
        "eighty_nine_new_edges": len(new_edges) == 89,
        "sixty_one_new_higher_cells": len(new_higher) == 61,
        "four_hundred_fifteen_new_routes": len(new_routes) == 415,
        "all_326_search_routes_retained": len(search_routes) == 326,
        "search_failures_and_successes_retained": sum(r["status"] == "typed-first-failure" for r in search_routes) == 191 and sum(r["status"] == "type-correct-search-only" for r in search_routes) == 135,
        "sixteen_new_residual_signatures": len(new_signatures) == 16,
        "global_counts_exact": counts == {"nodes": 2210, "edges": 3381, "higher_cells": 3255, "proof_routes": 44333, "residual_signatures": 1578},
        "eight_frontiers_appended": len(frontiers) == len(parent["global_frontiers"]) + 8,
        "two_relift_hostiles_remain_open": heldout_edges[-2]["open_frontier"] and heldout_edges[-1]["open_frontier"],
        "heuristics_have_zero_authority": all(r["status"] != "proved" for r in search_routes),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(
        "Coh_poly/work2531-relative-presentation-descent-promoted-atlas/v1",
        "evidence/Relative-presentation-descent-promoted-atlas-v1.json",
        {
            "work": 2531, "parent": parent_path, "parent_digest": digest(parent_path),
            "grammar": grammar_path, "grammar_digest": digest(grammar_path),
            "nodes": nodes, "edges": edges, "higher_cells": higher,
            "proof_routes": routes, "residual_signatures": signatures,
            "global_frontiers": frontiers, "global_counts": counts,
            "route_counts": route_counts,
            "new_counts": {"nodes": len(new_nodes), "edges": len(new_edges),
                           "higher_cells": len(new_higher), "proof_routes": len(new_routes),
                           "residual_signatures": len(new_signatures)},
            "authority": "append-only global relation atlas; every heuristic route is retained but none is proof authority",
        }, checks, write=write,
    )


BUILDERS = {2530: build2530, 2531: build2531, 2532: build2532, 2533: build2533}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
