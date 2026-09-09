#!/usr/bin/env python3
"""Work 2339: append the campaign to the persistent grammar and atlas."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
PARENT_GRAMMAR = "evidence/Valued-apartment-promoted-grammar-v1.json"
PARENT_ATLAS = "evidence/Valued-apartment-promoted-atlas-v1.json"
GRAMMAR_ARCHIVE = "evidence/Witt-Cech-promoted-grammar-v1.json"
ATLAS_ARCHIVE = "evidence/Witt-Cech-promoted-atlas-v1.json"
REVIEW = "evidence/Witt-Cech-independent-reconstruction-v1.json"
SEARCH = "evidence/Witt-Cech-reflective-search-v1.json"
QUERY = "evidence/Witt-Cech-strong-Morse-prospective-questions-v1.json"
FORMAL = "evidence/Witt-Cech-strong-Morse-formal-gate-v1.json"

ROWS = (
    (2297, "FreezeWittCechStrongMorseCampaign", "WittCechCampaignCharter", "evidence/Witt-Cech-strong-Morse-campaign-charter-v1.json", "charter"),
    (2298, "FreezeWittCechStrongMorseSources", "WittCechSourceContract", "evidence/Witt-Cech-strong-Morse-source-contract-v1.json", "source"),
    (2299, "FreezeWittCechQuestions", "WittCechProspectiveQuestions", QUERY, "search-freeze"),
    (2300, "BuildWittCechLaboratory", "WittCechExactLaboratory", "evidence/Witt-Cech-strong-Morse-exact-laboratory-v1.json", "laboratory"),
    (2301, "BuildQuaternionCrossedModule", "QuaternionCrossedModule", "evidence/Quaternion-crossed-module-v1.json", "nonabelian"),
    (2302, "ComputeQuaternionCarry", "QuaternionSectionCarry", "evidence/Quaternion-section-carry-coherence-v1.json", "coherence"),
    (2303, "SeparateEffectivity", "FiniteEffectivitySeparation", "evidence/Finite-effectivity-separation-v1.json", "descent"),
    (2304, "GateGroupoidEffectivity", "ActionGroupoidEffectivityGate", "evidence/Action-groupoid-effectivity-gate-v1.json", "groupoid"),
    (2305, "ComputeSmithRefinement", "SmithFillingRefinement", "evidence/Smith-filling-refinement-v1.json", "integral"),
    (2306, "TypeCoefficientHomology", "CoefficientTypedHomology", "evidence/Coefficient-typed-homology-v1.json", "homology"),
    (2307, "TotalizeCechIncidence", "IntegralCechIncidenceTotal", "evidence/Integral-Cech-incidence-total-v1.json", "bicomplex"),
    (2308, "ExposeTorsionSpectralD2", "TorsionSpectralD2", "evidence/Torsion-spectral-d2-v1.json", "spectral"),
    (2309, "BuildIntegralTotalizationSieve", "IntegralTotalizationSieve", "evidence/Integral-totalization-sieve-v1.json", "sieve"),
    (2310, "BuildProperConeCover", "ProperConePartialApartment", "evidence/Proper-cone-partial-apartment-v1.json", "apartment"),
    (2311, "ComputePartialPathMetric", "PartialApartmentPathMetric", "evidence/Partial-apartment-path-metric-v1.json", "metric"),
    (2312, "ComputePartialHolonomy", "PartialApartmentLoopHolonomy", "evidence/Partial-apartment-loop-holonomy-v1.json", "holonomy"),
    (2313, "RetainCompletionBoundary", "PartialApartmentCompletionBoundary", "evidence/Partial-apartment-completion-boundary-v1.json", "completion"),
    (2314, "TransportMetricResidual", "MetricResidualCovariance", "evidence/Metric-residual-covariance-v1.json", "metric-tensor"),
    (2315, "AdaptCoxeterHNPartialFan", "CoxeterHNPartialFanAdapter", "evidence/Coxeter-HN-partial-fan-adapter-v1.json", "adapter"),
    (2316, "ProvePartialApartmentTheorem", "PartialApartmentHolonomyTheorem", "evidence/Partial-apartment-holonomy-theorem-v1.json", "theorem"),
    (2317, "BuildFiniteWittRing", "FiniteWittRing", "evidence/Finite-Witt-ring-v1.json", "Witt"),
    (2318, "ExposeWittAdditionCarry", "WittAdditionCarry", "evidence/Witt-addition-carry-v1.json", "Witt"),
    (2319, "TypeTruncatedGhosts", "TruncatedGhostCongruence", "evidence/Truncated-ghost-congruence-v1.json", "Witt"),
    (2320, "FoldHenselCorrection", "FiniteHenselRelativeFold", "evidence/Finite-Hensel-relative-fold-v1.json", "Hensel"),
    (2321, "FoldAngularAddition", "AngularAdditiveFold", "evidence/Angular-additive-fold-v1.json", "fold"),
    (2322, "ProveWittHenselTheorem", "WittHenselAdditiveReconstruction", "evidence/Witt-Hensel-additive-reconstruction-v1.json", "theorem"),
    (2323, "BuildStrongMorseStrategyEngine", "StrongMorseStrategyEngine", "evidence/Strong-Morse-strategy-engine-v1.json", "strong-Morse"),
    (2324, "CheckStrongMorsePathsCycles", "StrongMorseSourceControls", "evidence/Strong-Morse-source-controls-v1.json", "source-control"),
    (2325, "CheckStrongMorseFamilies", "StrongMorseFamilyControls", "evidence/Strong-Morse-family-controls-v1.json", "source-control"),
    (2326, "SeparateFullPureAllMorse", "StrongMorseFullPureComparison", "evidence/Strong-Morse-full-pure-Morse-comparison-v1.json", "strategy"),
    (2327, "LiftGrammarToStrongMorse", "GrammarStrongMorseComplex", "evidence/Grammar-strong-Morse-complex-v1.json", "meta-grammar"),
    (2328, "SieveStrategyHomology", "StrongMorseHomologicalSieve", "evidence/Strong-Morse-homological-sieve-v1.json", "search-policy"),
    (2329, "IntegrateStrongMorseReflection", "StrongMorseReflectiveIntegration", "evidence/Strong-Morse-reflective-integration-v1.json", "theorem"),
    (2330, "ComputeFiniteDerivedProCech", "FiniteDerivedProCech", "evidence/Finite-derived-pro-Cech-v1.json", "derived-port"),
    (2331, "GuardPadicEML", "GuardedPadicEML", "evidence/Guarded-padic-EML-v1.json", "EML"),
    (2332, "JoinWittFactorizationETP", "WittFactorizationETP", "evidence/Witt-factorization-ETP-v1.json", "factorization"),
    (2333, "ConnectWittCechLineages", "WittCechCrossLineageAdapters", "evidence/Witt-Cech-cross-lineage-adapters-v1.json", "adapter"),
    (2334, "SynthesizeWittCechStrongMorse", "WittCechStrongMorseSynthesis", "evidence/Witt-Cech-strong-Morse-synthesis-v1.json", "synthesis"),
    (2335, "ProveFiniteWittCechTheorem", "FiniteWittCechEffectivityTheorem", "evidence/Finite-Witt-Cech-effectivity-theorem-v1.json", "theorem"),
    (2336, "SearchWittCechGrammar", "WittCechReflectiveSearch", SEARCH, "search"),
    (2337, "ReconstructWittCechRoutes", "WittCechIndependentReconstruction", REVIEW, "review"),
    (2338, "FormalizeWittCechSpine", "WittCechStrongMorseFormalSpine", FORMAL, "formal"),
)


def load(path):
    return json.loads((ROOT / path).read_text())


def build(write=False):
    parent_g, parent_a = load(PARENT_GRAMMAR), load(PARENT_ATLAS)
    review, search, query, formal = map(load, (REVIEW, SEARCH, QUERY, FORMAL))
    specs = []
    previous = "FiniteValuedApartmentRelativeFibre"
    for work, name, output, evidence, lane in ROWS:
        if lane == "search": status = "search-only"
        elif lane in ("source", "derived-port", "EML"): status = "source-or-domain-guarded"
        elif lane == "formal": status = "machine-formalized"
        elif lane in ("search-policy",): status = "visibility-policy"
        else: status = "proof-backed-scoped"
        specs.append({"work": work, "name": name, "input_sorts": [previous],
                      "output_sort": output, "lane": lane, "evidence": evidence,
                      "residual": "typed campaign frontier retained", "status": status})
        previous = output
    for name in review["promotions"]:
        specs.append({"work": 2337, "name": name,
                      "input_sorts": ["WittCechStrongMorseSynthesis"],
                      "output_sort": name, "lane": "bounded-promotion",
                      "evidence": REVIEW, "residual": "broader statement open",
                      "status": "independently-promoted-bounded"})

    start = len(parent_g["productions"]) + 1
    new = tuple({"id": f"P{start+i}", **spec, "arity": len(spec["input_sorts"]),
                 "guard": "authority- and carrier-level typed incidence",
                 "guards": ["coefficient", "effectivity", "domain", "carrier level", "search never proves"],
                 "rank_effect": "Cech, incidence, spectral, metric, Witt, strategy, and proof ranks"}
                for i, spec in enumerate(specs))
    productions = tuple(parent_g["productions"]) + new
    outputs = {p.get("output_sort") for p in productions}
    receipts = tuple({"production": p["id"], "evidence": p["evidence"],
                      "passes": load(p["evidence"])["failures"] == 0} for p in new)
    gchecks = {
        "parent_grammar_exact_prefix": tuple(parent_g["productions"]) == productions[:len(parent_g["productions"])],
        "forty_two_work_rules": len(ROWS) == 42,
        "eighteen_review_promotions": len(review["promotions"]) == 18,
        "sixty_new_productions": len(new) == 60,
        "grammar_count_1284": len(productions) == 1284,
        "all_input_sorts_resolve": all(s in outputs for p in new for s in p["input_sorts"]),
        "all_evidence_receipts_pass": all(r["passes"] for r in receipts),
        "search_rule_nonauthoritative": next(p for p in new if p["work"] == 2336)["status"] == "search-only",
        "strategy_sieve_visibility_only": next(p for p in new if p["work"] == 2328)["status"] == "visibility-policy",
    }
    grammar = {"parent": PARENT_GRAMMAR, "productions": productions,
               "new_productions": new, "receipts": receipts,
               "authority": "append-only persistent typed grammar"}
    gres = emit_artifact("Coh_poly/work2339-Witt-Cech-promoted-grammar/v1",
                         GRAMMAR_ARCHIVE, grammar, gchecks, write=write)

    nodes = list(parent_a["nodes"]); edges = list(parent_a["edges"])
    higher = list(parent_a["higher_cells"]); proof = list(parent_a["proof_routes"])
    residual = list(parent_a["residual_signatures"])
    carrier = {n.get("carrier"): n["id"] for n in nodes if n.get("carrier")}
    new_node_ids = []
    for i, p in enumerate(new, 1):
        nid = f"wcs-{p['id'].lower()}"; new_node_ids.append(nid)
        source = carrier[p["input_sorts"][0]]
        carrier[p["output_sort"]] = nid
        nodes.append({"id": nid, "lineage": f"Witt-Cech+{p['lane']}",
                      "rank": 430 + i, "carrier": p["output_sort"],
                      "authority": p["status"], "evidence": p["evidence"],
                      "equivalence_mode": "typed-relative"})
        eid = f"wcs-e{i:04d}"
        edges.append({"id": eid, "source": source, "target": nid,
                      "kind": p["name"], "strength": p["status"],
                      "guards": p["guards"], "lossy": bool(p["residual"]),
                      "reflects": False, "open_frontier": p["status"] in
                      ("search-only", "source-or-domain-guarded", "visibility-policy"),
                      "evidence": p["evidence"]})
        higher.append({"id": f"wcs-h{i:04d}", "name": p["name"],
                       "rank": 500 + i, "incidence": [eid], "status": p["status"]})

    query_root = carrier["WittCechProspectiveQuestions"]
    for i, q in enumerate(query["questions"], 1):
        nid = f"wcs-query-{q['id'].lower()}"
        nodes.append({"id": nid, "lineage": "Witt-Cech-query", "rank": 570,
                      "carrier": f"WittCechQuery::{q['id']}",
                      "authority": "frozen-open-interface", "evidence": QUERY,
                      "equivalence_mode": "prospective"})
        eid = f"wcs-qe{i:03d}"
        edges.append({"id": eid, "source": query_root, "target": nid,
                      "kind": "freeze-query", "strength": "prospective",
                      "guards": [q["success"], q["falsifier"]], "lossy": False,
                      "reflects": False, "open_frontier": True, "evidence": QUERY})
        higher.append({"id": f"wcs-qh{i:03d}", "name": q["question"],
                       "rank": 571, "incidence": [eid], "status": "open"})

    search_routes = tuple({"id": f"WCS-SEARCH-{i:04d}", "role": "heuristic-candidate",
                           "status": "search-only", "signature": row["signature"],
                           "question": row["question"], "strategy_profile": row["strategy_profile"],
                           "evidence": SEARCH} for i, row in enumerate(search["routes"], 1))
    review_routes = tuple({"id": f"WCS-REVIEW-{i:04d}", "role": "score-free-disposition",
                           "status": row["verdict"], "signature": row["signature"],
                           "question": row["question"], "evidence": REVIEW}
                          for i, row in enumerate(review["routes"], 1))
    promotion_routes = tuple({"id": f"WCS-PROMOTION-{i:02d}", "role": "bounded-promotion",
                              "status": "promoted", "theorem": name, "evidence": REVIEW}
                             for i, name in enumerate(review["promotions"], 1))
    rejection_routes = tuple({"id": f"WCS-REJECTION-{i:02d}", "role": "false-upgrade",
                              "status": "rejected", "claim": name, "evidence": REVIEW}
                             for i, name in enumerate(review["rejected_upgrades"], 1))
    formal_routes = tuple({"id": f"WCS-LEAN-{i:02d}", "role": "machine-formalized",
                           "status": "Lean-warning-free", "theorem": name,
                           "evidence": FORMAL} for i, name in enumerate(formal["theorem_names"], 1))
    proof.extend(search_routes); proof.extend(review_routes); proof.extend(promotion_routes)
    proof.extend(rejection_routes); proof.extend(formal_routes)

    residual_types = (
        ("nonabelian-section", "central C2 carry", "V4 quotient"),
        ("effectivity", "global-object fibre", "coherent local datum"),
        ("Smith-torsion", "integral invariant factor", "rational rank"),
        ("spectral-page", "nonzero d2", "total homology"),
        ("partial-holonomy", "GL2 loop product", "local isometry"),
        ("completion", "missing metric endpoint", "finite stage"),
        ("metric-connection", "transported bilinear form", "fixed frame"),
        ("Witt-carry", "ranked addition carry", "residue digits"),
        ("ghost-precision", "congruence modulus", "characteristic-p shadow"),
        ("Hensel-correction", "precision bit", "previous root"),
        ("angular-depth", "depth or lower bound", "first residue"),
        ("strategy-executability", "filtration witness", "SM face"),
        ("strategy-homology", "carrier-level Betti class", "semantic rule"),
        ("C4-near-miss", "unresolved source comparison", "promotion"),
        ("derived-limit", "infinite Rlim/lim1", "finite Delta cokernel"),
    )
    residual.extend({"id": f"WCS-R{i:02d}", "born_at": name,
                     "carrier": kind, "observer": observer,
                     "kernel": "typed information loss", "zero_means": "only the declared finite gate closes"}
                    for i, (name, kind, observer) in enumerate(residual_types, 1))
    counts = {"nodes": len(nodes), "edges": len(edges), "higher_cells": len(higher),
              "proof_routes": len(proof), "residual_signatures": len(residual)}
    achecks = {
        "all_parent_arrays_exact_prefixes": nodes[:len(parent_a["nodes"])] == parent_a["nodes"] and edges[:len(parent_a["edges"])] == parent_a["edges"] and higher[:len(parent_a["higher_cells"])] == parent_a["higher_cells"] and proof[:len(parent_a["proof_routes"])] == parent_a["proof_routes"] and residual[:len(parent_a["residual_signatures"])] == parent_a["residual_signatures"],
        "sixty_rule_nodes": len(new_node_ids) == 60,
        "twenty_eight_query_nodes": sum(n.get("lineage") == "Witt-Cech-query" for n in nodes) == 28,
        "all_search_review_routes_retained": len(search_routes) == len(review_routes) == 1960,
        "eighteen_promotions_ten_rejections": (len(promotion_routes), len(rejection_routes)) == (18, 10),
        "all_formal_theorems_retained": len(formal_routes) == formal["theorem_count"],
        "fifteen_new_residual_signatures": len(residual_types) == 15,
        "search_remains_nonauthoritative": all(x["status"] == "search-only" for x in search_routes),
        "C4_near_miss_is_residual_not_promotion": any(x["born_at"] == "C4-near-miss" for x in residual[-15:]) and all("C4" not in x["theorem"] for x in promotion_routes),
    }
    atlas = {"parent": PARENT_ATLAS, "grammar": GRAMMAR_ARCHIVE,
             "nodes": tuple(nodes), "edges": tuple(edges), "higher_cells": tuple(higher),
             "proof_routes": tuple(proof), "residual_signatures": tuple(residual),
             "global_frontiers": tuple(parent_a.get("global_frontiers", ())) + tuple(q["id"] for q in query["questions"]),
             "global_counts": counts,
             "route_counts": {"heuristic": len(search_routes), "reviews": len(review_routes),
                              "promotions": len(promotion_routes), "rejections": len(rejection_routes),
                              "formal": len(formal_routes)},
             "authority": "append-only persistent global relation atlas"}
    ares = emit_artifact("Coh_poly/work2339-Witt-Cech-promoted-atlas/v1",
                         ATLAS_ARCHIVE, atlas, achecks, write=write)
    return gres, ares


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

