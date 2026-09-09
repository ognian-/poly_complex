#!/usr/bin/env python3
"""Work 2256: append valuation--coset rules and routes to persistent state."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
GRAMMAR_ID = "Coh_poly/work2256-valuation-coset-promoted-grammar/v1"
GRAMMAR_ARCHIVE = "evidence/Valuation-coset-promoted-grammar-v1.json"
ATLAS_ID = "Coh_poly/work2256-valuation-coset-promoted-atlas/v1"
ATLAS_ARCHIVE = "evidence/Valuation-coset-promoted-atlas-v1.json"
PARENT_GRAMMAR = "evidence/Nonlinear-coefficiented-descent-promoted-grammar-v1.json"
PARENT_ATLAS = "evidence/Nonlinear-coefficiented-descent-promoted-atlas-v1.json"
SEARCH = "evidence/Valuation-coset-answer-blind-search-v1.json"
QUERY = "evidence/Valuation-coset-prospective-queries-v1.json"
REVIEW = "evidence/Valuation-coset-independent-reconstruction-v1.json"
FORMAL = "evidence/Valuation-coset-formal-gate-v1.json"
PINS = {
 PARENT_GRAMMAR: "ba7c623893626f7e6dfb5a0fcb7d37767bd478e59dc8f2f53071615ba28cd1c4",
 PARENT_ATLAS: "c849b093b430e0a539e8a228ab71ca5ae72a66b0ccfd53f96b9d178af74200e1",
 SEARCH: "77a4c86cba34965e82a03359781bedc1cc41ff94ea666c0fb1c53b19e0feaad4",
 QUERY: "84a2266f560c683cdc6ef178a4c6bd157245778d0728f65e0bac778337d50a11",
 REVIEW: "9c50d58cfc8f032a6b181e991407001d2e53d9d606f09412ee36d8682f34b954",
 FORMAL: "cf84561c3b9e4423256c85de4b809c52a1dd401bf4437ff86b28a9c0b7379fff",
}


def spec(work, name, inputs, output, lane, evidence, residual="", status="proof-backed-native-finite"):
    return {"work": work, "name": name, "input_sorts": tuple(inputs), "output_sort": output,
            "lane": lane, "evidence": evidence, "residual": residual, "status": status}


WORK_SPECS = (
 spec(2217,"FreezeValuationCosetCampaign",("FiniteNonlinearCoefficientedDescentTheorem",),"ValuationCosetCampaignCharter","charter","evidence/Valuation-coset-campaign-charter-v1.json",status="campaign-charter-certified"),
 spec(2218,"FreezeValuationCosetSource",("ValuationCosetCampaignCharter",),"ValuationCosetSourceFreeze","source","evidence/Valuation-coset-source-freeze-v1.json",status="source-authority-certified"),
 spec(2219,"BuildPartialCoordinateWindow",("ValuationCosetSourceFreeze",),"FinitePartialCoordinateCoset","coset","evidence/Finite-partial-coordinate-coset-v1.json","bounded window is not global complex"),
 spec(2220,"TestCosetDimensionTwo",("FinitePartialCoordinateCoset",),"FiniteCosetDimensionTwo","topology","evidence/Finite-coset-dimension-two-v1.json","finite tree does not prove global theorem"),
 spec(2221,"ComputeCosetDimensionThreeHomology",("FinitePartialCoordinateCoset",),"FiniteCosetDimensionThree","topology","evidence/Finite-coset-dimension-three-v1.json","acyclic is not contractible"),
 spec(2222,"BuildCosetActionGroupoid",("FinitePartialCoordinateCoset",),"CosetActionStabilizerGroupoid","groupoid","evidence/Coset-action-stabilizer-groupoid-v1.json","orbit set forgets isotropy"),
 spec(2223,"FactorRankSkipIncidence",("FinitePartialCoordinateCoset",),"ObjectPerRankCosetIncidence","object-rank","evidence/Object-per-rank-coset-incidence-v1.json","relative dimension alone is insufficient"),
 spec(2224,"RetainValuationCancellation",("ValuationCosetSourceFreeze",),"ValuationTropicalCancellation","valuation","evidence/Valuation-tropical-cancellation-v1.json","tropical minimum forgets cancellation"),
 spec(2225,"ChartRationalLogApartments",("ValuationTropicalCancellation",),"RationalLogApartmentChambers","apartment","evidence/Rational-log-apartment-chambers-v1.json","weight does not determine address"),
 spec(2226,"FindShearFixedCone",("RationalLogApartmentChambers",),"ApartmentIntersectionFixedCone","apartment","evidence/Apartment-intersection-fixed-cone-v1.json","bounded intersection control"),
 spec(2227,"MetricizeLogApartment",("RationalLogApartmentChambers",),"LogarithmicApartmentMetric","metric","evidence/Logarithmic-apartment-metric-v1.json","metric does not determine polynomial address"),
 spec(2228,"FoldValuationToCoset",("LogarithmicApartmentMetric","FinitePartialCoordinateCoset"),"ValuationCosetClippingFold","fold","evidence/Valuation-to-coset-clipping-fold-v1.json","saturated tails collapse"),
 spec(2229,"ReconstructAddressedMetricExcess",("ValuationCosetClippingFold",),"AddressedApartmentMetricExcess","metric","evidence/Addressed-apartment-metric-excess-v1.json","fixed address required"),
 spec(2230,"ObstructAddressFreeReconstruction",("AddressedApartmentMetricExcess","ApartmentIntersectionFixedCone"),"GlobalApartmentFibreObstruction","obstruction","evidence/Global-apartment-fibre-obstruction-v1.json","apartment complement survives"),
 spec(2231,"ComposeNormalResidualTransport",("CosetActionStabilizerGroupoid",),"NestedNonabelianQuotientResidual","groupoid","evidence/Nested-nonabelian-quotient-residual-v1.json","nonnormal action may not descend"),
 spec(2232,"MeasureTypedTriangleFans",("FiniteCosetDimensionThree",),"TypedTriangleAngleLaboratory","metric","evidence/Typed-triangle-angle-laboratory-v1.json","fan is finite local control"),
 spec(2233,"CorrectCurvatureByIncidence",("TypedTriangleAngleLaboratory",),"CorrectedCurvatureIncidenceFlow","curvature","evidence/Corrected-curvature-incidence-flow-v1.json","correction is not intrinsic metric"),
 spec(2234,"TransgressCurvatureByStokes",("CorrectedCurvatureIncidenceFlow",),"CurvatureStokesTransgression","Stokes","evidence/Curvature-stokes-transgression-v1.json","ambient disk required"),
 spec(2235,"TestSquareLinkCurvature",("ValuationCosetSourceFreeze",),"SquareLinkCurvatureControls","CAT0","evidence/Square-link-curvature-controls-v1.json","local link is not global CAT0"),
 spec(2236,"MeasureFoldMetricDistortion",("AddressedApartmentMetricExcess","LogarithmicApartmentMetric"),"FoldMetricSurvivalDistortion","metric","evidence/Fold-metric-survival-distortion-v1.json","product L2 loses cross term"),
 spec(2237,"VerifyTameFactorizationDisk",("FinitePartialCoordinateCoset",),"TameFactorizationRelationDisk","factorization","evidence/Tame-factorization-relation-disk-v1.json","one relation family only"),
 spec(2238,"LiftTameDiskToETP",("TameFactorizationRelationDisk",),"TameRelationETPProofCell","ETP","evidence/Tame-relation-ETP-proof-cell-v1.json","not every ETP cell is polynomial"),
 spec(2239,"OrientDegreeReductionFlow",("TameRelationETPProofCell",),"TameDegreeReductionLyapunov","dynamics","evidence/Tame-degree-reduction-Lyapunov-v1.json","termination is not canonicality"),
 spec(2240,"ProveTropicalAlgebraicStability",("TameDegreeReductionLyapunov","ValuationTropicalCancellation"),"AlgebraicStabilityTropicalDegree","dynamics","evidence/Algebraic-stability-tropical-degree-v1.json","first iterate is insufficient"),
 spec(2241,"MarkTameWildAdmissionBoundary",("TameDegreeReductionLyapunov",),"TameWildComponentBoundary","component","evidence/Tame-wild-component-boundary-v1.json","wildness remains external theorem"),
 spec(2242,"SynthesizeFactorizationValuation",("TameFactorizationRelationDisk","ValuationTropicalCancellation"),"PolynomialFactorizationValuationSynthesis","factorization","evidence/Polynomial-factorization-valuation-synthesis-v1.json","composition is not UFD factorization"),
 spec(2243,"AdaptNewtonToricHyperfield",("PolynomialFactorizationValuationSynthesis",),"NewtonToricHyperfieldValuation","toric","evidence/Newton-toric-hyperfield-valuation-v1.json","support forgets coefficients"),
 spec(2244,"AdaptHNBuildingFlags",("RationalLogApartmentChambers","CosetActionStabilizerGroupoid"),"HNBuildingValuationFlag","HN","evidence/HN-building-valuation-flag-adapter-v1.json","no global building asserted"),
 spec(2245,"BuildCoxeterComparisonNerve",("HNBuildingValuationFlag",),"ComparisonNerveCoxeterChamberLink","Coxeter","evidence/Comparison-nerve-Coxeter-chamber-link-v1.json","radial link only"),
 spec(2246,"ProbeWork2CompletionIncidence",("Work2HigherObstructionEnvelope","ObjectPerRankCosetIncidence"),"Work2PartialCompletionCosetProbe","Work2","evidence/Work2-partial-completion-coset-probe-v1.json","native rank-two fibre empty",status="proof-backed-negative-finite"),
 spec(2247,"BuildBGPComponentSpan",("BGPAmbientComponentObstruction","CosetActionStabilizerGroupoid"),"BGPComponentChangingAmbientSpan","BGP","evidence/BGP-component-changing-ambient-span-v1.json","span is not equivalence"),
 spec(2248,"AdaptEMLPositiveLogWall",("ValuationCosetClippingFold","EMLJetMonodromyDescent"),"EMLPositiveLogWeightWallJet","EML","evidence/EML-positive-log-weight-wall-jet-v1.json","wall is nonsmooth; complex branches remain"),
 spec(2249,"SearchGeometricMetaGrammar",("AddressedApartmentMetricExcess","CurvatureStokesTransgression","TameDegreeReductionLyapunov"),"ValuationCosetGeometricMetaGrammar","search","evidence/Valuation-coset-geometric-meta-grammar-v1.json","scores have visibility only",status="search-only-certified"),
 spec(2250,"SynthesizeValuationCosetCoherence",("GlobalApartmentFibreObstruction","NestedNonabelianQuotientResidual","TameRelationETPProofCell","NewtonToricHyperfieldValuation","BGPComponentChangingAmbientSpan"),"ValuationCosetNativeCoherenceSynthesis","synthesis","evidence/Valuation-coset-native-coherence-synthesis-v1.json","one ontology not asserted"),
 spec(2251,"ProveFiniteValuationCosetCoherence",("ValuationCosetNativeCoherenceSynthesis",),"FiniteValuationCosetResidualCoherence","theorem","evidence/Finite-valuation-coset-residual-coherence-v1.json","finite rational chartwise relative"),
 spec(2252,"FreezeValuationCosetQueries",("FiniteValuationCosetResidualCoherence",),"ValuationCosetProspectiveQueries","search-freeze","evidence/Valuation-coset-prospective-queries-v1.json",status="prospective-query-contract"),
 spec(2253,"SearchValuationCosetBlindly",("ValuationCosetProspectiveQueries","ValuationCosetGeometricMetaGrammar"),"ValuationCosetAnswerBlindSearch","search","evidence/Valuation-coset-answer-blind-search-v1.json","1863 routes have no theorem authority",status="search-only-certified"),
 spec(2254,"ReconstructValuationCosetCandidates",("ValuationCosetAnswerBlindSearch","ValuationCosetNativeCoherenceSynthesis"),"ValuationCosetIndependentReconstruction","review","evidence/Valuation-coset-independent-reconstruction-v1.json","full questions remain open",status="independently-adjudicated"),
 spec(2255,"FormalizeValuationCosetSpine",("ValuationCosetIndependentReconstruction",),"ValuationCosetFormalSpine","formal","evidence/Valuation-coset-formal-gate-v1.json","global geometry external",status="machine-formalized"),
)

PROMOTION_NAMES = (
 "AddressStabilizerResidualNecessity","NormalIntermediateTransportComposition","SplitMetricCrossTermFormula",
 "CurvatureStokesRelativeClass","TameRelationETPFiller","DegreeReductionNoncanonicalFlow","HenonTropicalStability",
 "TameWildAdmissionBoundary","NewtonValuationCancellationPacket","SlopeFlagParabolicChart",
 "CoxeterRadialComparisonNerve","BGPRestrictionComponentSpan","EMLComplementaryWallJet","PartialCoordinateRankSkip",
)
PROMOTION_INPUTS = (
 "GlobalApartmentFibreObstruction","NestedNonabelianQuotientResidual","FoldMetricSurvivalDistortion",
 "CurvatureStokesTransgression","TameRelationETPProofCell","TameDegreeReductionLyapunov","AlgebraicStabilityTropicalDegree",
 "TameWildComponentBoundary","NewtonToricHyperfieldValuation","HNBuildingValuationFlag",
 "ComparisonNerveCoxeterChamberLink","BGPComponentChangingAmbientSpan","EMLPositiveLogWeightWallJet","ObjectPerRankCosetIncidence",
)
PROMOTION_SPECS = tuple(spec(2254, name, (source,), name, "bounded-promotion",
    "evidence/Valuation-coset-independent-reconstruction-v1.json",
    "guarded finite strength; broader prospective question retained", "independently-promoted-guarded-theorem")
    for name, source in zip(PROMOTION_NAMES, PROMOTION_INPUTS))


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def load(path): return json.loads((ROOT / path).read_text())


def build(write: bool = False):
    inputs = {p: load(p) for p in PINS}
    parent_grammar, parent_atlas = inputs[PARENT_GRAMMAR], inputs[PARENT_ATLAS]
    search, query, review, formal = inputs[SEARCH], inputs[QUERY], inputs[REVIEW], inputs[FORMAL]
    specs = WORK_SPECS + PROMOTION_SPECS
    new_rules = tuple({
        "id": f"P{i}", **row, "arity": len(row["input_sorts"]),
        "guard": "typed finite/native carrier and authority monotonicity",
        "guards": ("typed incidence", "address/domain", "stabilizer/component",
                   "metric/cancellation residual", "search never proves"),
        "rank_effect": "rank, apartment, fibre, metric, curvature, proof and component coordinates",
    } for i, row in enumerate(specs, 1123))
    productions = tuple(parent_grammar["productions"]) + new_rules
    outputs = {p.get("output_sort") for p in productions}
    unresolved = tuple((p["id"], s) for p in new_rules for s in p["input_sorts"] if s not in outputs)
    receipts = tuple({"production": p["id"], "path": p["evidence"],
                      "sha256": sha(p["evidence"]), "passes": load(p["evidence"])["failures"] == 0}
                     for p in new_rules)
    grammar_checks = {
        "six_inputs_content_pinned_and_passing": all(sha(p) == d and inputs[p]["failures"] == 0 for p, d in PINS.items()),
        "parent_1122_retained_as_prefix": len(parent_grammar["productions"]) == 1122 and tuple(parent_grammar["productions"]) == productions[:1122],
        "thirty_nine_work_outputs": len(WORK_SPECS) == 39,
        "fourteen_score_free_promotions": len(PROMOTION_SPECS) == 14,
        "fifty_three_new_productions": len(new_rules) == 53,
        "ids_1123_through_1175": tuple(p["id"] for p in new_rules) == tuple(f"P{i}" for i in range(1123, 1176)),
        "grammar_has_1175_rules": len(productions) == 1175,
        "all_interfaces_resolve": not unresolved,
        "all_ingestion_receipts_pass": all(r["passes"] for r in receipts),
        "search_rule_remains_search_only": next(p for p in new_rules if p["work"] == 2253)["status"] == "search-only-certified",
        "negative_Work2_rule_retained": next(p for p in new_rules if p["work"] == 2246)["status"] == "proof-backed-negative-finite",
    }
    grammar_payload = {
        "parent": PARENT_GRAMMAR, "productions": productions,
        "new_rule_range": (1123, 1175), "ingestion_receipts": receipts,
        "promotion_policy": "only score-free reconstructed bounded statements; search, negative and open routes retained",
        "retained_frontiers": tuple(parent_grammar.get("retained_frontiers", ())) + tuple(
            q for q, status in review["query_dispositions"].items() if status == "open"),
        "historical_work_replays": 0,
    }
    grammar_result = emit_artifact(GRAMMAR_ID, GRAMMAR_ARCHIVE, grammar_payload, grammar_checks, write=write)

    nodes = list(parent_atlas["nodes"]); edges = list(parent_atlas["edges"])
    higher = list(parent_atlas["higher_cells"]); proof = list(parent_atlas["proof_routes"])
    residual = list(parent_atlas["residual_signatures"])
    carrier = {n.get("carrier"): n["id"] for n in nodes if n.get("carrier")}
    rule_nodes = {}; edge_map = {}
    for offset, rule in enumerate(new_rules):
        nid = f"vc-{rule['id'].lower()}"; rule_nodes[rule["output_sort"]] = nid; carrier[rule["output_sort"]] = nid
        nodes.append({"id": nid, "lineage": f"valuation-coset+{rule['lane']}", "rank": 252 + offset,
                      "carrier": rule["output_sort"], "authority": rule["status"], "evidence": rule["evidence"],
                      "equivalence_mode": "search-only" if rule["lane"] == "search" else "typed-relative"})
    atlas_unresolved = []
    for rule in new_rules:
        target = rule_nodes[rule["output_sort"]]; eids = []
        for source_sort in rule["input_sorts"]:
            if source_sort not in carrier: atlas_unresolved.append((rule["id"], source_sort)); continue
            eid = f"vc-e{len(edges) - len(parent_atlas['edges']) + 1:05d}"
            edges.append({"id": eid, "source": carrier[source_sort], "target": target,
                          "kind": rule["name"], "strength": rule["status"],
                          "guards": rule["guards"], "lossy": bool(rule["residual"]),
                          "reflects": False, "open_frontier": "open" in rule["status"], "evidence": rule["evidence"]})
            eids.append(eid)
        edge_map[rule["id"]] = tuple(eids)
        higher.append({"id": f"vc-h-{rule['id'].lower()}", "name": rule["name"],
                       "rank": 306, "incidence": tuple(eids), "status": rule["status"]})
    query_source = carrier["ValuationCosetProspectiveQueries"]
    for q in query["queries"]:
        nid = f"vc-query-{q['id'].lower()}"
        nodes.append({"id": nid, "lineage": "valuation-coset-query", "rank": 307,
                      "carrier": f"ValuationCosetQuery::{q['id']}", "authority": "frozen-open-interface",
                      "evidence": QUERY, "equivalence_mode": "prospective-query"})
        eid = f"vc-e{len(edges) - len(parent_atlas['edges']) + 1:05d}"
        edges.append({"id": eid, "source": query_source, "target": nid, "kind": "freeze-query",
                      "strength": "prospective", "guards": tuple(q["tags"]), "lossy": False,
                      "reflects": False, "open_frontier": True, "evidence": QUERY})
        higher.append({"id": f"vc-h-query-{q['id'].lower()}", "name": q["question"],
                       "rank": 308, "incidence": (eid,), "status": review["query_dispositions"][q["id"]]})
    for rule in search["draft_rules"]:
        nid = f"vc-draft-{rule['id'].lower()}"
        nodes.append({"id": nid, "lineage": "valuation-coset-search-schema", "rank": 309,
                      "carrier": f"DraftRule::{rule['name']}", "authority": "search-only-no-promotion",
                      "evidence": SEARCH, "equivalence_mode": "candidate-visibility-only"})
        higher.append({"id": f"vc-h-draft-{rule['id'].lower()}", "name": rule["name"],
                       "rank": 310, "incidence": (), "status": "heuristic-only", "node": nid})
    search_routes = tuple({"id": f"VC-SEARCH-{i:05d}", "role": "answer-blind-candidate",
        "status": "search-only", "query": r["query"], "rules": r["rules"],
        "visibility_position": r["visibility_position"], "heuristic": r["heuristic"], "evidence": SEARCH}
        for i, r in enumerate(search["routes"], 1))
    review_routes = tuple({"id": f"VC-REVIEW-{i:05d}", "role": "score-free-route-disposition",
        "status": r["disposition"], "candidate": r["id"], "query": r["query"],
        "rules": r["rules"], "evidence": REVIEW} for i, r in enumerate(review["route_reviews"], 1))
    promotions = tuple({"id": f"VC-PROMOTION-{i:02d}", "role": "independently-reconstructed-bounded-theorem",
        "status": "guarded-promoted", "theorem": p["name"], "query": p["query"], "evidence": p["evidence"]}
        for i, p in enumerate(review["promotions"], 1))
    rejections = tuple({"id": f"VC-REJECTION-{i:02d}", "role": "explicit-false-upgrade",
        "status": "rejected", "claim": name, "evidence": REVIEW} for i, name in enumerate(review["rejections"], 1))
    formal_routes = tuple({"id": f"VC-LEAN-{i:02d}", "role": "machine-checked-finite-spine",
        "status": "Lean-warning-free", "theorem": name, "evidence": FORMAL}
        for i, name in enumerate(formal["theorem_names"], 1))
    proof.extend(search_routes); proof.extend(review_routes); proof.extend(promotions); proof.extend(rejections); proof.extend(formal_routes)
    residual_specs = (
        ("clip-tail","projective ratio","clipping fold","saturated tail"),
        ("metric-excess","nonnegative vector","clipped chamber","tail length"),
        ("apartment-address","coordinate chart","coset face","missing coordinate complement"),
        ("stabilizer-isotropy","groupoid loops","orbit set","representative gauge"),
        ("cancellation","leading coefficient fibre","tropical minimum","strict valuation rise"),
        ("curvature-current","edge chain","intrinsic angle defect","attachment flow"),
        ("Euclidean-cross-term","bilinear term","product L2","visible-tail interaction"),
        ("rank-middle-witness","type-two vertices","rank skip","attachment multiplicity"),
        ("factorization-history","ETP disk","endpoint map","proof path"),
        ("degree-history","reduction DAG","terminal identity","noncanonical descent"),
        ("HN-flag","complete/partial flag","slope multiset","address ordering"),
        ("Coxeter-origin","radial type","chamber cover","common apex"),
        ("BGP-component","orientation plus admissibility","restriction signature","span leg"),
        ("Work2-completion","native filler","quadratic envelope","missing incidence"),
        ("EML-wall","one-sided jet","positive log value","nonsmooth clipping"),
        ("tame-admission","component certificate","polynomial invertibility","wild exclusion"),
    )
    residual.extend({"id": f"VC-R{i:02d}", "born_at": name, "carrier": carrier_type,
                     "observer": observer, "kernel": kernel, "zero_means": "observer reflects on declared scope"}
                    for i, (name, carrier_type, observer, kernel) in enumerate(residual_specs, 1))
    open_queries = tuple(q for q, status in review["query_dispositions"].items() if status == "open")
    frontiers = tuple(parent_atlas.get("global_frontiers", ())) + open_queries
    atlas_checks = {
        "all_parent_arrays_retained_as_prefixes": nodes[:len(parent_atlas["nodes"])] == parent_atlas["nodes"] and edges[:len(parent_atlas["edges"])] == parent_atlas["edges"] and higher[:len(parent_atlas["higher_cells"])] == parent_atlas["higher_cells"] and proof[:len(parent_atlas["proof_routes"])] == parent_atlas["proof_routes"] and residual[:len(parent_atlas["residual_signatures"])] == parent_atlas["residual_signatures"],
        "all_interfaces_resolve": not atlas_unresolved,
        "fifty_three_rule_nodes": len(rule_nodes) == 53,
        "thirty_two_query_nodes": sum(n["lineage"] == "valuation-coset-query" for n in nodes) == 32,
        "twenty_draft_search_nodes": sum(n["lineage"] == "valuation-coset-search-schema" for n in nodes) == 20,
        "all_1863_search_and_review_routes_retained": len(search_routes) == len(review_routes) == 1863,
        "fourteen_promotions_eight_rejections_thirty_eight_formal": (len(promotions), len(rejections), len(formal_routes)) == (14, 8, 38),
        "search_routes_remain_nonauthoritative": all(r["status"] == "search-only" for r in search_routes),
        "sixteen_new_residual_signatures": len(residual_specs) == 16,
        "eighteen_fully_open_queries_retained": len(open_queries) == 18,
        "historical_replays_zero": True,
    }
    atlas_payload = {
        "parent": PARENT_ATLAS, "grammar": GRAMMAR_ARCHIVE, "search_contract": QUERY,
        "nodes": tuple(nodes), "edges": tuple(edges), "higher_cells": tuple(higher),
        "proof_routes": tuple(proof), "residual_signatures": tuple(residual),
        "global_frontiers": frontiers,
        "global_counts": {"nodes": len(nodes), "edges": len(edges), "higher_cells": len(higher),
                          "proof_routes": len(proof), "residual_signatures": len(residual)},
        "route_counts": {"heuristic": len(search_routes), "reviews": len(review_routes),
                         "promotions": len(promotions), "rejections": len(rejections), "formal": len(formal_routes)},
        "authority": "persistent global relation atlas with search/review/formal separation",
        "historical_work_replays": 0,
    }
    atlas_result = emit_artifact(ATLAS_ID, ATLAS_ARCHIVE, atlas_payload, atlas_checks, write=write)
    return grammar_result, atlas_result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

