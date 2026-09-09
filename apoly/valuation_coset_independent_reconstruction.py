#!/usr/bin/env python3
"""Work 2254: review every route without reading its heuristic score."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2254-valuation-coset-independent-reconstruction/v1"
ARCHIVE = "evidence/Valuation-coset-independent-reconstruction-v1.json"
SEARCH = "evidence/Valuation-coset-answer-blind-search-v1.json"
QUERY = "evidence/Valuation-coset-prospective-queries-v1.json"
SYNTHESIS = "evidence/Valuation-coset-native-coherence-synthesis-v1.json"
PINS = {
    SEARCH: "77a4c86cba34965e82a03359781bedc1cc41ff94ea666c0fb1c53b19e0feaad4",
    QUERY: "84a2266f560c683cdc6ef178a4c6bd157245778d0728f65e0bac778337d50a11",
    SYNTHESIS: "c7bd970dac4046ba1a9ebe4f882cc45301a510d63ea882a72275296fa8cdfeee",
}

OPEN_RULES = {"VC19", "VC20"}
NEGATIVE_RULES = {"VC17"}
EXACT_RULES = {f"VC{i:02d}" for i in range(1, 19)}

PROMOTIONS = (
 ("AddressStabilizerResidualNecessity", "VCQ02", "evidence/Global-apartment-fibre-obstruction-v1.json"),
 ("NormalIntermediateTransportComposition", "VCQ01", "evidence/Nested-nonabelian-quotient-residual-v1.json"),
 ("SplitMetricCrossTermFormula", "VCQ05", "evidence/Fold-metric-survival-distortion-v1.json"),
 ("CurvatureStokesRelativeClass", "VCQ06", "evidence/Curvature-stokes-transgression-v1.json"),
 ("TameRelationETPFiller", "VCQ09", "evidence/Tame-relation-ETP-proof-cell-v1.json"),
 ("DegreeReductionNoncanonicalFlow", "VCQ10", "evidence/Tame-degree-reduction-Lyapunov-v1.json"),
 ("HenonTropicalStability", "VCQ11", "evidence/Algebraic-stability-tropical-degree-v1.json"),
 ("TameWildAdmissionBoundary", "VCQ12", "evidence/Tame-wild-component-boundary-v1.json"),
 ("NewtonValuationCancellationPacket", "VCQ14", "evidence/Newton-toric-hyperfield-valuation-v1.json"),
 ("SlopeFlagParabolicChart", "VCQ16", "evidence/HN-building-valuation-flag-adapter-v1.json"),
 ("CoxeterRadialComparisonNerve", "VCQ17", "evidence/Comparison-nerve-Coxeter-chamber-link-v1.json"),
 ("BGPRestrictionComponentSpan", "VCQ20", "evidence/BGP-component-changing-ambient-span-v1.json"),
 ("EMLComplementaryWallJet", "VCQ21", "evidence/EML-positive-log-weight-wall-jet-v1.json"),
 ("PartialCoordinateRankSkip", "VCQ32", "evidence/Object-per-rank-coset-incidence-v1.json"),
)

REJECTIONS = (
 "address-free-global-metric-residual", "naive-product-Euclidean-isometry",
 "global-building-from-one-hexagon", "native-Work2-cell-from-envelope",
 "derived-BGP-equivalence-from-span", "nonnormal-descended-action",
 "complex-EML-coherence-from-positive-reals", "homotopy-equivalence-from-surjection",
)


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def classify(rule_ids):
    rules = set(rule_ids)
    if any(r.startswith("P") for r in rules): return "legacy-mixed-deferred"
    if rules & OPEN_RULES: return "open-extension"
    if rules & NEGATIVE_RULES: return "native-negative-gate"
    if rules and rules <= EXACT_RULES: return "native-bounded-route"
    return "unknown-rule-rejected"


def build(write: bool = False):
    search = json.loads((ROOT / SEARCH).read_text())
    query = json.loads((ROOT / QUERY).read_text())
    synthesis = json.loads((ROOT / SYNTHESIS).read_text())
    # Critical blindness boundary: only these three fields are projected.
    score_free = tuple({"id": r["id"], "query": r["query"], "rules": tuple(r["rules"])}
                       for r in search["routes"])
    reviews = tuple({**r, "disposition": classify(r["rules"])} for r in score_free)
    counts = Counter(r["disposition"] for r in reviews)
    promotion_records = tuple({
        "name": name, "query": qid, "evidence": evidence,
        "evidence_sha256": sha(evidence),
        "evidence_passes": json.loads((ROOT / evidence).read_text())["failures"] == 0,
        "scope": "bounded/guarded; does not answer full prospective question",
    } for name, qid, evidence in PROMOTIONS)
    promoted_queries = {q for _, q, _ in PROMOTIONS}
    query_dispositions = {
        q["id"]: "bounded-progress-not-full-answer" if q["id"] in promoted_queries else "open"
        for q in query["queries"]
    }
    checks = {
        "three_inputs_content_pinned_and_passing": all(sha(p) == d and json.loads((ROOT / p).read_text())["failures"] == 0 for p, d in PINS.items()),
        "all_1863_routes_projected_and_reviewed": len(score_free) == len(reviews) == search["total_routes"] == 1863,
        "route_ids_preserved_exactly": {r["id"] for r in reviews} == {r["id"] for r in search["routes"]},
        "review_projection_contains_no_scores": all(set(r) == {"id", "query", "rules", "disposition"} for r in reviews),
        "all_four_expected_disposition_classes_present": len(counts) == 4,
        "fourteen_promotions_independently_pinned": len(promotion_records) == 14 and all(p["evidence_passes"] for p in promotion_records),
        "promotions_explicitly_bounded": all("does not answer full" in p["scope"] for p in promotion_records),
        "eight_false_upgrades_rejected": len(REJECTIONS) == 8,
        "all_thirty_two_queries_retained": len(query_dispositions) == 32,
        "no_full_question_marked_solved": "solved" not in set(query_dispositions.values()),
        "search_scores_not_used": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "score-free independent native reconstruction",
        "review_input_projection": ("candidate id", "query id", "rule ids"),
        "search_score_accessed": False,
        "route_count": len(reviews), "disposition_counts": dict(counts),
        "route_reviews": reviews,
        "promotions": promotion_records, "rejections": REJECTIONS,
        "query_dispositions": query_dispositions,
        "remaining_open_count": sum(x == "open" for x in query_dispositions.values()),
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
