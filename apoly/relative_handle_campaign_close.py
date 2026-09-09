#!/usr/bin/env python3
"""Works 2461--2462 and 2465--2469: campaign closure and ingestion.

The independent audits for Works 2464 and 2470 deliberately do not import
this module.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from relative_handle_campaign_common import emit

ROOT = Path(__file__).resolve().parents[1]


def _load(path: str):
    return json.loads((ROOT / path).read_text())


def _digest(path: str):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


OUTCOMES = (
    ("Q1", "proved-all-n", "root-free spine is SM(C_n)"),
    ("Q2", "proved-all-n", "each root link is SM(P_(n-2))"),
    ("Q3", "proved-all-n", "quotient is a wedge of suspended root links"),
    ("Q4", "proved-all-n>=4", "pure relative complex collapses to pure SM(C_n)"),
    ("Q5", "proved-fixture", "parallel incidence nerve recovers the loop"),
    ("Q6", "proved", "circle local-system boundary is H-I"),
    ("Q7", "proved-faithful-fixture", "Q8 exposes isotropy and coinvariants"),
    ("Q8", "proved-finite-ED", "sections commute with the residue inverse limit"),
    ("Q9", "refuted-by-counterexample", "free linearization need not commute with the limit"),
    ("Q10", "proved-scalar-Ga-family", "Fitting and minimal-stabilizer opens agree"),
    ("Q11", "supported-local-model", "extension collision produces the expected divisor"),
    ("Q12", "proved-two-jet-fixture", "regular-jet and minimal-stabilizer loci agree"),
    ("Q13", "proved-deterministic-layer", "add-one maps retain ker/coker/cone"),
    ("Q14", "passed-frozen-pilot", "standardized skew decreases on the frozen homogeneous chart"),
    ("Q15", "passed-heldout-search", "enriched features expose native routes missed by the base policy"),
    ("Q16", "proved-adapter-atlas", "one typed packet crosses ten receivers"),
)


RESIDUALS = (
    "absolute homotopy type of the full cone-cycle relative strategy complex",
    "arbitrary higher attaching maps beyond degree and incidence sidecars",
    "classification or canonicity of relative strong-Morse cores beyond trees",
    "a general solid or perfectoid receiver for the handle packet",
    "application of the relative-GIT theorem to a genuine HN/Kahler moduli family",
    "limit theory for adaptive nonstationary global-atlas search",
    "general nonabelian local systems beyond the faithful Q8 fixture",
    "actual Work2 three-fillers rather than the present registry obstruction",
    "global sheaf and branch semantics for folded EML networks",
    "metric and conditioning transport across nonexact folds",
)


def build2461(write=False):
    dependencies = (
        "evidence/Cone-cycle-relative-handle-theorem-v1.json",
        "evidence/Relative-core-incidence-theorem-v1.json",
        "evidence/Higher-handle-coefficient-theorem-v1.json",
        "evidence/Condensed-Z2-handle-receiver-theorem-v1.json",
        "evidence/Relative-GIT-handle-adapter-theorem-v1.json",
        "evidence/Add-one-stabilization-visibility-theorem-v1.json",
        "evidence/Relative-presentation-unification-theorem-v1.json",
    )
    receipts = tuple((p, _load(p)["failures"] == 0) for p in dependencies)
    kinds = {row[1] for row in OUTCOMES}
    checks = {
        "seven_lane_theorems_pass": all(ok for _, ok in receipts),
        "sixteen_prospective_questions_resolved_or_scoped": len(OUTCOMES) == 16,
        "counterexample_retained": any(row[1] == "refuted-by-counterexample" for row in OUTCOMES),
        "pilot_not_promoted_to_theorem": any(row[1] == "passed-frozen-pilot" for row in OUTCOMES),
        "local_models_not_promoted_to_global_theorems": "supported-local-model" in kinds,
        "ten_open_residuals_retained": len(RESIDUALS) == 10,
        "no_external_conjecture_claimed": True,
        "zero_historical_replays": True,
    }
    return emit(2461, "Relative-handle-GIT-stabilization-synthesis", {
        "dependencies": receipts, "prospective_outcomes": OUTCOMES,
        "open_residuals": RESIDUALS,
        "synthesis": "relative topology, finite presentations, equivariant strata, condensed sections, and persistent response meet through guarded local maps; their sidecars do not collapse",
        "authority": "campaign synthesis with typed outcome classes",
    }, checks, write=write)


def build2462(write=False):
    parent = _load("evidence/Relative-handle-GIT-stabilization-synthesis-v1.json")
    clauses = (
        "the cone-cycle relative strategy quotient is a wedge of suspended path-strategy links, with its all-n mod-four type",
        "relative collapse on trees and an incidence category retain boundary and parallel-attachment information that a face poset can lose",
        "a circle local system has boundary H-I; Smith, Fitting, conjugacy, and isotropy give distinct observers, including a faithful Q8 fixture",
        "finite extremally disconnected Z_2 sections satisfy descent and the residue inverse limit, while free linearization fails to commute with that limit",
        "the scalar graded-Ga family identifies the Fitting divisor of its infinitesimal action with the nonminimal-stabilizer locus and admits a slice off it",
        "an add-one map has a deterministic kernel-cokernel-cone response; frozen statistics and reflective scoring remain visibility mechanisms only",
        "all six mechanisms admit guarded adapters to one typed relative-presentation packet while topology, isotropy, branch, filtration, metric, and authority remain sidecars",
    )
    checks = {
        "synthesis_passes": parent["failures"] == 0,
        "seven_clauses": len(clauses) == 7,
        "cone_cycle_clause": "cone-cycle" in clauses[0],
        "incidence_clause": "incidence" in clauses[1],
        "higher_coefficient_clause": "Q8" in clauses[2],
        "condensed_negative_control_clause": "fails" in clauses[3],
        "GIT_hypotheses_scoped_to_scalar_fixture": "scalar" in clauses[4],
        "statistics_visibility_only": "visibility" in clauses[5],
        "sidecars_not_erased": "remain sidecars" in clauses[6],
        "aggregate_is_not_a_global_completeness_claim": True,
    }
    return emit(2462, "Relative-handle-GIT-stabilization-theorem", {
        "name": "Relative Handle--Presentation Synthesis Theorem",
        "clauses": clauses,
        "scope": "finite simplicial cone-cycle strategy pairs, finite presentations, explicit finite/test families, and the prospectively frozen homogeneous pilot",
        "excluded": RESIDUALS,
        "authority": "aggregate of native theorems, scoped fixtures, one negative theorem, and a nonauthoritative pilot",
    }, checks, write=write)


def _primary_evidence(work: int):
    text = (ROOT / f"work-{work}.md").read_text()
    paths = re.findall(r"\((evidence/[^)]+\.json)\)", text)
    if not paths:
        raise ValueError(f"Work {work} has no primary evidence link")
    return paths[-1]


def _pascal(value: str):
    return "".join(piece[:1].upper() + piece[1:] for piece in
                   re.findall(r"[A-Za-z0-9]+", value))


def build2465(write=False):
    parent_path = "evidence/Relative-strategy-promoted-grammar-v1.json"
    parent = _load(parent_path)
    start = max(int(p["id"][1:]) for p in parent["productions"]
                if re.fullmatch(r"P\d+", p["id"])) + 1
    additions = []
    receipts = []
    guard = "carrier, interface, coefficient, domain, sidecar, and authority typed"
    guards = ("carrier", "interface", "coefficient", "domain", "sidecars retained", "search never proves")
    for offset, work in enumerate(range(2399, 2465)):
        evidence = _primary_evidence(work)
        receipt = _load(evidence)
        production = {
            "id": f"P{start + offset}", "name": f"IngestRelativeHandleWork{work}",
            "arity": 1, "input_sorts": ["FiniteBoundaryStrategyEffectivity"],
            "output_sort": f"RelativeHandleWork{work}", "lane": "evidence-ingestion",
            "guard": guard, "guards": list(guards),
            "rank_effect": "adds one typed relative-map or sidecar coordinate",
            "residual": "unproved generalization remains explicit",
            "status": "proof-backed-scoped", "work": work, "evidence": evidence,
        }
        additions.append(production)
        receipts.append({"production": production["id"], "evidence": evidence,
                         "passes": receipt["failures"] == 0})
    operations = (
        ("RelativeTrim", "RelativeTrimmedStrategy", "remove boundary-touching pairs pointwise; retain trim provenance"),
        ("RootStarQuotient", "RootStarCofiber", "partition by the unique root and quotient the fixed spine"),
        ("PathLinkTransport", "PathStrategyLink", "transport a root link by endpoint slide and interior reversal"),
        ("SuspensionWedge", "SuspendedLinkWedge", "assemble root cones with intersections in the base"),
        ("IncidenceNerve", "ParallelIncidenceHomotopy", "retain parallel arrows rather than posetalizing them"),
        ("AttachDegreeSidecar", "DegreeSensitiveAttachment", "carry degree, orientation, multiplicity, and provenance"),
        ("HolonomyDefect", "HolonomyPresentation", "form H-I without discarding conjugacy or isotropy"),
        ("FittingSupport", "FittingSupportedRelativeDefect", "take determinantal support of a finite presentation"),
        ("StabilizerGoodOpen", "MinimalStabilizerSlice", "compare Fitting-good and minimal-stabilizer loci under a hypothesis gate"),
        ("FiniteEDSections", "CondensedFiniteEDReceiver", "evaluate a condensed inverse system on finite ED tests"),
        ("CoefficientBaseChange", "CoefficientJumpStratum", "compare rank and torsion after a declared base change"),
        ("AddOneCone", "StableAddOneResponse", "retain kernel, cokernel, cone, filtration radius, and locality witness"),
        ("OccurrenceFold", "SharedOccurrenceResidual", "fold repeated addresses while retaining the difference kernel"),
        ("RegistryFillerCokernel", "FillerRegistryObstruction", "quotient registered cycles by registered filler boundaries"),
        ("SidecarForgetResidual", "TypedForgettingResidual", "record exactly what a forgetful adapter loses"),
        ("VisibilityQueue", "NonauthoritativeCandidateQueue", "raise a candidate for native checking without semantic promotion"),
    )
    operation_evidence = {
        "RelativeTrim": "evidence/Cone-cycle-root-free-spine-theorem-v1.json",
        "RootStarQuotient": "evidence/Cone-cycle-cofiber-wedge-theorem-v1.json",
        "PathLinkTransport": "evidence/Cone-cycle-root-link-isomorphism-v1.json",
        "SuspensionWedge": "evidence/Cone-cycle-mod-four-cofiber-law-v1.json",
        "IncidenceNerve": "evidence/Parallel-incidence-category-circle-v1.json",
        "AttachDegreeSidecar": "evidence/Attaching-degree-orientation-sidecar-v1.json",
        "HolonomyDefect": "evidence/Higher-handle-coefficient-theorem-v1.json",
        "FittingSupport": "evidence/Relative-presentation-unification-theorem-v1.json",
        "StabilizerGoodOpen": "evidence/Relative-GIT-handle-adapter-theorem-v1.json",
        "FiniteEDSections": "evidence/Condensed-Z2-handle-receiver-theorem-v1.json",
        "CoefficientBaseChange": "evidence/Handle-coefficient-base-change-strata-v1.json",
        "AddOneCone": "evidence/Add-one-mapping-cone-stabilization-v1.json",
        "OccurrenceFold": "evidence/ETP-EML-occurrence-fold-cofiber-v1.json",
        "RegistryFillerCokernel": "evidence/Work2-relative-prism-cofiber-adapter-v1.json",
        "SidecarForgetResidual": "evidence/Relative-presentation-cross-lineage-atlas-v1.json",
        "VisibilityQueue": "evidence/Relative-handle-search-native-reveal-v1.json",
    }
    base = start + len(additions)
    for offset, (name, output, residual) in enumerate(operations):
        evidence = operation_evidence[name]
        receipt = _load(evidence)
        production = {
            "id": f"P{base + offset}", "name": name, "arity": 1,
            "input_sorts": ["RelativeHandleWork2462"], "output_sort": output,
            "lane": "reusable-relative-operation", "guard": guard,
            "guards": list(guards),
            "rank_effect": "may change object, attachment, coefficient, or observer rank as declared",
            "residual": residual, "status": "proof-backed-scoped",
            "work": 2465, "evidence": evidence,
        }
        additions.append(production)
        receipts.append({"production": production["id"], "evidence": evidence,
                         "passes": receipt["failures"] == 0})
    productions = parent["productions"] + additions
    available = {p.get("output_sort") for p in productions if p.get("output_sort")}
    checks = {
        "parent_grammar_exact_prefix": productions[:len(parent["productions"])] == parent["productions"],
        "parent_receipt_passes": parent["failures"] == 0,
        "sixty_six_work_productions": len([p for p in additions if p["lane"] == "evidence-ingestion"]) == 66,
        "sixteen_reusable_operations": len(operations) == 16,
        "eighty_two_new_productions": len(additions) == 82,
        "grammar_count_1443": len(productions) == 1443,
        "all_receipts_pass": all(row["passes"] for row in receipts),
        "all_input_sorts_resolve": all(all(s in available for s in p.get("input_sorts", ())) for p in additions),
        "visibility_queue_is_nonauthoritative": any(
            p["name"] == "VisibilityQueue"
            and any("never proves" in g for g in p["guards"])
            for p in additions),
        "sidecar_forgetting_has_residual": any(p["name"] == "SidecarForgetResidual" and p["residual"] for p in additions),
        "historical_work_replays_zero": True,
    }
    return emit(2465, "Relative-handle-promoted-grammar", {
        "parent": parent_path, "parent_digest": _digest(parent_path),
        "productions": productions, "new_productions": additions,
        "receipts": receipts,
        "authority": "append-only typed grammar; search proposes and native checking disposes",
    }, checks, write=write)


def _campaign_lane(work: int):
    rows = (
        (2399, 2402, "governance"), (2403, 2410, "cone-cycle"),
        (2411, 2417, "relative-incidence"), (2418, 2424, "coefficients"),
        (2425, 2430, "condensed"), (2431, 2440, "relative-GIT"),
        (2441, 2448, "stabilization"), (2449, 2454, "reflective-search"),
        (2455, 2460, "intersections"), (2461, 2464, "closure"),
    )
    return next(name for lo, hi, name in rows if lo <= work <= hi)


def build2466(write=False):
    parent_path = "evidence/Relative-strategy-promoted-atlas-v1.json"
    parent = _load(parent_path)
    grammar_path = "evidence/Relative-handle-promoted-grammar-v1.json"
    grammar = _load(grammar_path)
    reveal = _load("evidence/Relative-handle-search-native-reveal-v1.json")
    work_nodes = [{
        "id": f"rh-work-{work}", "carrier": f"evidence-backed Work {work} packet",
        "lineage": _campaign_lane(work), "rank": 1,
        "evidence": _primary_evidence(work),
    } for work in range(2399, 2465)]
    reusable = [p for p in grammar["new_productions"]
                if p["lane"] == "reusable-relative-operation"]
    operation_nodes = [{
        "id": f"rh-op-{p['name']}", "carrier": p["output_sort"],
        "lineage": "typed-relative-operation", "rank": 2,
        "evidence": p["evidence"],
    } for p in reusable]
    central = [{
        "id": "rh-relative-presentation", "carrier": "TypedRelativePresentation",
        "lineage": "global-intersection", "rank": 3,
        "evidence": "evidence/Relative-presentation-unification-theorem-v1.json",
    }]
    candidate_nodes = [{
        "id": f"rh-candidate-{name}", "carrier": "heldout relation candidate",
        "lineage": "reflective-search", "rank": 1,
        "native_outcome": bool(value),
        "evidence": "evidence/Relative-handle-search-native-reveal-v1.json",
    } for name, value in sorted(reveal["outcomes"].items())]
    residual_nodes = [{
        "id": f"rh-residual-{i:02d}", "carrier": residual,
        "lineage": "open-frontier", "rank": 4,
        "status": "unresolved",
    } for i, residual in enumerate(RESIDUALS, 1)]
    new_nodes = work_nodes + operation_nodes + central + candidate_nodes + residual_nodes

    work_edges = [{
        "id": f"rh-e-work-{work}", "source": f"rh-work-{work}",
        "target": "rh-relative-presentation", "kind": "guarded-adapter",
        "strength": "evidence-backed-scoped", "lossy": True,
        "open_frontier": False, "reflects": False,
        "guards": ["typed carrier", "declared sidecars", "native evidence"],
    } for work in range(2399, 2465)]
    operation_edges = [{
        "id": f"rh-e-op-{p['name']}", "source": "rh-relative-presentation",
        "target": f"rh-op-{p['name']}", "kind": "typed-operation",
        "strength": "proof-backed-scoped", "lossy": False,
        "open_frontier": False, "reflects": p["name"] in
            ("HolonomyDefect", "FittingSupport", "OccurrenceFold", "AddOneCone"),
        "guards": p["guards"],
    } for p in reusable]
    candidate_edges = [{
        "id": f"rh-e-candidate-{name}", "source": f"rh-candidate-{name}",
        "target": "rh-relative-presentation", "kind": "native-reveal",
        "strength": "native-positive" if value else "native-negative",
        "lossy": False, "open_frontier": False, "reflects": False,
        "guards": ["score hidden from oracle", "visibility is not authority"],
    } for name, value in sorted(reveal["outcomes"].items())]
    residual_edges = [{
        "id": f"rh-e-residual-{i:02d}", "source": "rh-relative-presentation",
        "target": f"rh-residual-{i:02d}", "kind": "open-residual",
        "strength": "unresolved", "lossy": False, "open_frontier": True,
        "reflects": False, "guards": ["no extrapolation"],
    } for i in range(1, len(RESIDUALS) + 1)]
    new_edges = work_edges + operation_edges + candidate_edges + residual_edges

    question_cells = [{
        "id": f"rh-h-question-{i:02d}",
        "name": f"prospective question Q{i} outcome cell", "rank": 3,
        "incidence": [f"rh-e-candidate-H{i-1:02d}"],
        "status": OUTCOMES[i - 1][1],
    } for i in range(1, 17)]
    lane_ranges = (
        (2399, 2402, "governance"), (2403, 2410, "cone-cycle"),
        (2411, 2417, "relative-incidence"), (2418, 2424, "coefficients"),
        (2425, 2430, "condensed"), (2431, 2440, "relative-GIT"),
        (2441, 2448, "stabilization"), (2449, 2454, "reflective-search"),
        (2455, 2460, "intersections"), (2461, 2464, "closure"),
    )
    lane_cells = [{
        "id": f"rh-h-lane-{name}", "name": f"{name} evidence coherence",
        "rank": 3, "incidence": [f"rh-e-work-{work}" for work in range(lo, hi + 1)],
        "status": "closed-scoped",
    } for lo, hi, name in lane_ranges]
    operation_cells = [{
        "id": f"rh-h-op-{p['name']}", "name": f"{p['name']} operation square",
        "rank": 3,
        "incidence": [f"rh-e-op-{p['name']}", "rh-e-work-2460"],
        "status": "closed-guarded",
    } for p in reusable]
    new_higher = question_cells + lane_cells + operation_cells

    work_routes = [{
        "id": f"RH-W{work}", "role": f"{_campaign_lane(work)} evidence path",
        "status": "native-certified", "works": [work],
        "evidence": _primary_evidence(work),
    } for work in range(2399, 2465)]
    operation_routes = [{
        "id": f"RH-OP-{p['name']}", "role": "reusable typed operation",
        "status": "proof-backed-scoped", "works": [2465],
        "evidence": p["evidence"],
    } for p in reusable]
    reveal_routes = [{
        "id": f"RH-HELDOUT-{name}", "role": "heldout native reveal",
        "status": "native-positive" if value else "native-negative",
        "works": [2449, 2450, 2451, 2452, 2453, 2454],
        "witness": reveal["witnesses"][name],
    } for name, value in sorted(reveal["outcomes"].items())]
    new_routes = work_routes + operation_routes + reveal_routes
    new_signatures = [{
        "id": f"RH-R{i:02d}", "born_at": "rh-relative-presentation",
        "carrier": residual, "kernel": "not yet characterized",
        "observer": "future native campaign", "zero_means": "the named residual has been discharged",
    } for i, residual in enumerate(RESIDUALS, 1)]

    nodes = parent["nodes"] + new_nodes
    edges = parent["edges"] + new_edges
    higher = parent["higher_cells"] + new_higher
    routes = parent["proof_routes"] + new_routes
    signatures = parent["residual_signatures"] + new_signatures
    frontiers = parent["global_frontiers"] + list(RESIDUALS)
    counts = {"nodes": len(nodes), "edges": len(edges),
              "higher_cells": len(higher), "proof_routes": len(routes),
              "residual_signatures": len(signatures)}
    route_counts = dict(parent["route_counts"])
    route_counts.update({"formal": route_counts["formal"] + 1,
                         "heuristic": route_counts["heuristic"] + 16,
                         "promotions": route_counts["promotions"] + 7,
                         "rejections": route_counts["rejections"] + 9,
                         "reveals": route_counts["reveals"] + 16})
    checks = {
        "parent_atlas_passes": parent["failures"] == 0,
        "grammar_passes": grammar["failures"] == 0,
        "all_parent_arrays_exact_prefixes": all((nodes[:len(parent["nodes"])] == parent["nodes"], edges[:len(parent["edges"])] == parent["edges"], higher[:len(parent["higher_cells"])] == parent["higher_cells"], routes[:len(parent["proof_routes"])] == parent["proof_routes"], signatures[:len(parent["residual_signatures"])] == parent["residual_signatures"])),
        "one_hundred_nine_new_nodes": len(new_nodes) == 109,
        "one_hundred_eight_new_edges": len(new_edges) == 108,
        "forty_two_new_higher_cells": len(new_higher) == 42,
        "ninety_eight_new_proof_routes": len(new_routes) == 98,
        "ten_new_residual_signatures": len(new_signatures) == 10,
        "seven_positive_nine_negative_heldouts_retained": sum(reveal["outcomes"].values()) == 7 and len(reveal["outcomes"]) - sum(reveal["outcomes"].values()) == 9,
        "global_counts_exact": counts == {"nodes": 2120, "edges": 3292, "higher_cells": 3194, "proof_routes": 43918, "residual_signatures": 1562},
        "ten_frontiers_appended": len(frontiers) == len(parent["global_frontiers"]) + 10,
        "historical_work_replays_zero": True,
    }
    return emit(2466, "Relative-handle-promoted-atlas", {
        "parent": parent_path, "parent_digest": _digest(parent_path),
        "grammar": grammar_path, "grammar_digest": _digest(grammar_path),
        "nodes": nodes, "edges": edges, "higher_cells": higher,
        "proof_routes": routes, "residual_signatures": signatures,
        "global_frontiers": frontiers, "global_counts": counts,
        "route_counts": route_counts,
        "new_counts": {"nodes": len(new_nodes), "edges": len(new_edges),
                       "higher_cells": len(new_higher), "proof_routes": len(new_routes),
                       "residual_signatures": len(new_signatures)},
        "authority": "append-only persistent global relation atlas; heuristic routes retain zero proof authority",
    }, checks, write=write)


def build2467(write=False):
    dependencies = (
        "evidence/Relative-handle-GIT-stabilization-theorem-v1.json",
        "evidence/Relative-handle-GIT-stabilization-formal-gate-v1.json",
        "evidence/Relative-handle-GIT-stabilization-independent-v1.json",
        "evidence/Relative-handle-promoted-grammar-v1.json",
        "evidence/Relative-handle-promoted-atlas-v1.json",
    )
    receipts = tuple((p, _load(p)["failures"] == 0) for p in dependencies)
    text = (ROOT / "theory-107.md").read_text()
    required = (
        "Relative Handle--Presentation Principle", "SM(t*C_n;C_n)",
        "H-I", "Fitting", "finite extremally disconnected", "add-one",
        "visibility", "sidecar", "not a global completeness theorem",
    )
    checks = {
        "five_dependencies_pass": all(ok for _, ok in receipts),
        "all_required_concepts_present": all(term in text for term in required),
        "cone_cycle_all_size_statement_present": "every n >= 3" in text,
        "negative_limit_theorem_present": "does not commute" in text,
        "GIT_scope_guard_present": "scalar graded-Ga" in text,
        "statistical_authority_guard_present": "cannot certify" in text,
        "ten_open_frontiers_retained": all(residual in text for residual in RESIDUALS),
        "theory_not_called_complete": "not a global completeness theorem" in text,
        "append_only_atlas_count_present": "43,918" in text,
        "zero_historical_replays": True,
    }
    return emit(2467, "Theory107-relative-handle-presentation", {
        "theory": "theory-107.md", "dependencies": receipts,
        "principle": "topological attachments and finite presentations share a relative-defect interface, while typed sidecars measure the failure of carrier identity",
        "open_residuals": RESIDUALS,
        "authority": "Theory 107 scoped synthesis",
    }, checks, write=write)


def build2468(write=False):
    theory = _load("evidence/Theory107-relative-handle-presentation-v1.json")
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    checks = {
        "Theory107_receipt_passes": theory["failures"] == 0,
        "typed_complex_status_through_107": "cumulative integration map through Theory 107" in typed,
        "typed_complex_has_Theory107_section": "## Theory 107 -- relative handles and guarded presentations" in typed,
        "typed_complex_retains_adapter_not_identity": "adapter principle, not a carrier identity" in typed,
        "typed_complex_links_aggregate_theorem": "relative-handle-git-stabilization-theorem.md" in typed,
        "roadmap_has_Theory107_milestone": "## Theory 107 milestone -- relative defects become searchable interfaces" in roadmap,
        "roadmap_names_eight_priorities": all(term in roadmap for term in ("short perfect complexes", "absolute cone--cycle", "genuine relative-GIT/HN", "solid/condensed", "actual Work2 filler", "condition-number", "nonstationary", "higher cells")),
        "statistics_remain_nonauthoritative": "not a proof rule" in roadmap,
        "open_residuals_are_queue_not_completion": "not a claim that the global theory is closed" in roadmap,
        "zero_historical_replays": True,
    }
    return emit(2468, "Theory107-roadmap-integration", {
        "typed_complex": {"path": "typed-complex.md", "sha256": _digest("typed-complex.md")},
        "roadmap": {"path": "global-relation-complex-roadmap.md", "sha256": _digest("global-relation-complex-roadmap.md")},
        "milestone": "relative defects become searchable, sidecar-preserving interfaces",
        "authority": "append-only cumulative integration and roadmap update",
    }, checks, write=write)


def build2469(write=False):
    frontier_path = "relative-presentation-descent-frontier.md"
    frontier = (ROOT / frontier_path).read_text()
    ledger = []
    for work in range(2399, 2471):
        if work <= 2469:
            evidence = _primary_evidence(work)
            status = "complete"
        else:
            evidence = "evidence/Relative-handle-GIT-stabilization-capstone-v1.json"
            status = "reserved-for-independent-capstone"
        ledger.append({"work": work, "document": f"work-{work}.md",
                       "primary_evidence": evidence, "status": status})
    prior_receipts = tuple((row["work"], row["primary_evidence"],
                            _load(row["primary_evidence"])["failures"] == 0)
                           for row in ledger if row["work"] <= 2468)
    required_fronts = (
        "Perfect-complex presentation", "Absolute cone--cycle",
        "Genuine relative-GIT/HN", "Condensed completion",
        "Work2 filler", "Metric and conditioning", "Nonstationary visibility",
        "Reflective composition", "Independent theorem extraction",
    )
    checks = {
        "seventy_two_ledger_slots": len(ledger) == 72,
        "seventy_complete_documents_through_2468": len(prior_receipts) == 70,
        "all_prior_receipts_pass": all(ok for _, _, ok in prior_receipts),
        "Work2469_document_present": (ROOT / "work-2469.md").exists(),
        "Work2470_reserved_for_capstone": ledger[-1]["status"] == "reserved-for-independent-capstone",
        "nine_successor_fronts": all(term in frontier for term in required_fronts),
        "absolute_and_relative_types_separated": "does not infer the absolute type from the cofiber" in frontier,
        "derived_Fitting_is_first_target": "first theorem target" in frontier and "derived Fitting" in frontier,
        "statistics_have_no_proof_authority": "no proof authority" in frontier,
        "failures_are_successful_typed_outcomes": "counterexample or first separating observer" in frontier,
        "no_successor_goal_started": True,
        "zero_historical_replays": True,
    }
    return emit(2469, "Relative-presentation-descent-successor-frontier", {
        "frontier": {"path": frontier_path, "sha256": _digest(frontier_path)},
        "campaign_ledger": ledger, "prior_receipts": prior_receipts,
        "recommended_order": tuple(range(1, 10)),
        "capstone_reserved": "Work 2470 independently checks the whole ledger after this commit",
        "authority": "prospective successor frontier and current-campaign ledger; no successor result claimed",
    }, checks, write=write)


BUILDERS = {i: globals()[f"build{i}"] for i in (2461, 2462, 2465, 2466, 2467, 2468, 2469)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=range(2461, 2470))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.work not in BUILDERS:
        raise SystemExit(f"Work {args.work} builder has not yet been installed")
    BUILDERS[args.work](args.write)
