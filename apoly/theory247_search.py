#!/usr/bin/env python3
"""Driven, bounded Theory247 Hodge search on the published Theory246 atlas.

The four visibility arms are (1) Theory246 literature-blind, (2) the new
finite response only, (3) response plus Wave33 source-target proposals, and
(4) a separately conditioned explicit quotient--graph--join construction.
Overlay records are not inserted into the authoritative atlas.  Retrieval,
typed plan completion, and mathematical proof are deliberately distinct.
"""
from __future__ import annotations

import argparse
from dataclasses import replace

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory245_sketch_v3 import Chart, Constructor, Rule, Seed, port, sort_of
from theory241_common import ROOT, digest, file_digest, load, seal, write_json


BASELINE_COMMIT = "839b274c119c2d335946982b7ae54ee26ab72b5e"
PARENT_ATLAS = "atlas-deltas/theory246/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory246/grammar-manifest.json"
X = "Fermat-X8"
N = "none"


def p(sort: str, obj: str = X, coefficient: str = "Q", realization: str = "native"):
    return port(sort, coefficient=coefficient, branch=N, obj=obj, realization=realization)


BASE_FIBER = {
    "carrier": "Theory247-preview", "coefficient": "Q", "object": X,
    "orientation": "retained", "receiver": "Hodge", "authority": "proposal",
    "scale": "fixed-Fermat", "effectivity": "unpromoted",
}


def node(identifier, name, features, **axes):
    return {
        "id": identifier, "collection": "nodes", "name": name,
        "lineage": "theory247-search-preview", "features": features,
        "fiber": {**BASE_FIBER, **axes}, "status": "search-overlay-only",
    }


INTERNAL_OVERLAY = (
    node("t247-preview-residual-response",
         "fixed Fermat residual curve join Jacobian IVHS response detects all 1251 tangent monomials",
         ["Hodge", "Fermat", "residual", "join", "IVHS", "Jacobian", "response", "1251"],
         authority="finite-exact-plus-receiver-local-interpretation"),
    {"id": "t247-preview-response-horn", "collection": "higher_cells",
     "name": "fixed Fermat join Hodge response incidence proposal",
     "lineage": "theory247-search-preview",
     "features": ["Hodge", "Fermat", "join", "IVHS", "response"],
     "fiber": BASE_FIBER,
     "incidence": ["t246-client-hodge", "t246-client-ivhs",
                   "t247-preview-residual-response"],
     "status": "retrieval-incidence-only"},
)


WAVE_OVERLAY = (
    node("w33-preview-pridham-target", "Pridham rational cyclic Jp target",
         ["Hodge", "Deligne", "negative", "cyclic", "regulator", "semiregularity"],
         coefficient="Q", receiver="rational-cyclic-target", authority="source-scoped-target"),
    node("w33-preview-klm-current", "Kerr Lewis integral Deligne current regulator target",
         ["Hodge", "Deligne", "integral", "current", "regulator", "higher", "Chow"],
         coefficient="Z", receiver="integral-Deligne-target", authority="source-scoped-target"),
    node("w33-preview-fermat-locus", "near Fermat plane locus codimension source",
         ["Hodge", "Fermat", "locus", "codimension", "plane", "dense", "open"],
         receiver="near-Fermat-source", authority="source-scoped-target"),
    node("w33-preview-fermat-period", "Fermat surface line period source calibration",
         ["Hodge", "Fermat", "period", "surface", "line", "calibration"],
         receiver="surface-period-source", authority="source-scoped-target"),
    {"id": "t247-preview-db-horn", "collection": "higher_cells",
     "name": "DB cyclic integral regulator missing comparison horn",
     "lineage": "theory247-search-preview",
     "features": ["Hodge", "Deligne", "cyclic", "regulator", "missing"],
     "fiber": {**BASE_FIBER, "receiver": "DB-regulator"},
     "incidence": ["t230-client-db-transgression", "t235-coord-DB-character",
                   "w33-preview-pridham-target", "w33-preview-klm-current",
                   "t247-unconstructed-integral-cyclic-map"],
     "status": "open-retrieval-horn"},
    {"id": "t247-preview-relative-chow-horn", "collection": "higher_cells",
     "name": "near Fermat Hodge locus to relative Chow missing native cycle",
     "lineage": "theory247-search-preview",
     "features": ["Hodge", "Fermat", "locus", "IVHS", "Chow", "missing"],
     "fiber": BASE_FIBER,
     "incidence": ["t246-client-hodge", "t247-preview-residual-response",
                   "w33-preview-fermat-locus", "t247-unconstructed-relative-cycle"],
     "status": "open-retrieval-horn"},
    {"id": "t247-preview-period-horn", "collection": "higher_cells",
     "name": "Fermat surface line periods and same-X fourfold comparison",
     "lineage": "theory247-search-preview",
     "features": ["Hodge", "Fermat", "period", "same", "surface", "fourfold"],
     "fiber": BASE_FIBER,
     "incidence": ["t246-client-period", "w33-preview-fermat-period"],
     "status": "source-comparison-only"},
)


EXPLICIT_OVERLAY = (
    node("t247-preview-quotient-fold", "two degree eight C8 to genus three D quotient folds",
         ["Fermat", "fold", "quotient", "genus", "three", "degree", "eight"],
         object="Fermat-C8xC8", receiver="genus-three-quotient",
         authority="advisory-receiver-local-construction"),
    node("t247-preview-graph-automorphism", "genus three quotient automorphism graph j",
         ["Fermat", "graph", "automorphism", "quotient", "differential", "swap"],
         object="Genus3-D", receiver="graph-correspondence",
         authority="advisory-receiver-local-construction"),
    node("t247-preview-rational-projector", "rational four character orbit projector and S6 closure",
         ["Fermat", "rational", "orbit", "projector", "45", "180"],
         object="Fermat-C8xC8", receiver="character-projector",
         authority="finite-exact-plus-advisory-proof"),
    node("t247-preview-explicit-residual-cycle", "explicit residual curve divisor and Ran joined Chow surface",
         ["Hodge", "Fermat", "fold", "graph", "join", "Chow", "residual", "180"],
         receiver="fixed-Fermat-Chow", authority="advisory-receiver-local-proof"),
    {"id": "t247-preview-explicit-residual-horn", "collection": "higher_cells",
     "name": "quotient graph projector Ran join fixed Fermat construction",
     "lineage": "theory247-search-preview",
     "features": ["Hodge", "Fermat", "fold", "graph", "projector", "join", "Chow"],
     "fiber": BASE_FIBER,
     "incidence": ["t247-preview-quotient-fold", "t247-preview-graph-automorphism",
                   "t247-preview-rational-projector", "t247-preview-explicit-residual-cycle",
                   "t246-client-hodge"],
     "status": "advisory-composition-horn"},
    {"id": "t247-preview-explicit-relative-horn", "collection": "higher_cells",
     "name": "explicit special fibre cycle to restricted relative Chow native holes",
     "lineage": "theory247-search-preview",
     "features": ["Hodge", "Fermat", "graph", "relative", "Chow", "IVHS", "missing"],
     "fiber": {**BASE_FIBER, "receiver": "relative-Chow"},
     "incidence": ["t247-preview-explicit-residual-cycle",
                   "t247-preview-residual-response",
                   "t247-unconstructed-compatible-Hodge-locus",
                   "t247-unconstructed-relative-graph-family",
                   "t247-unconstructed-native-relative-join"],
     "status": "open-retrieval-horn"},
)


FROZEN_PRIOR_ARM_DIGESTS = {
    "blind": "9aead0c2b075898f8dac91f88b1238530e81017af124fdb4c9d73d0a64b268a0",
    "internal": "b2be0724dc67e46ad9061e90ae9a288a6385585856be406b20dc86129c70dd72",
    "wave33": "1f4d43bab391c8ab692c937497890bc9e9572f8a1756c1b1679776f03569475c",
}


def query(name, channels, required, optional, expected, checker):
    return AtlasSearchQueryV3.from_dict({
        "name": name, "channels": [[x] for x in channels],
        "required_tokens": required, "optional_tokens": optional,
        "hops": 2, "beam_width": 12, "top_per_channel": 2,
        "max_inputs": 4, "horn_first": True, "mask_labels": True,
        "expected_targets": expected, "external_checker": checker,
        "max_relaxed_axes": 0,
    })


QUERIES = {
    "blind": (
        query("T246-blind-join-response-period",
              ("t246-client-hodge", "t246-client-ivhs", "t246-client-period",
               "t245-client-join"),
              ("Hodge", "Fermat"), ("join", "IVHS", "period"),
              ("t246-cell-ivhs", "t246-cell-dual-join"),
              "published Theory246 join/IVHS/period receiver-local proofs"),
        query("T246-blind-DB-character",
              ("t230-client-db-transgression", "t235-coord-DB-character",
               "t246-client-period"),
              ("Deligne", "Hodge"), ("DB", "character", "regulator", "period"),
              (), "receiver-local DB, torsion and same-X coefficient guards"),
    ),
    "internal": (
        query("T247-response-three-input",
              ("t246-client-hodge", "t246-client-ivhs",
               "t247-preview-residual-response"),
              ("Hodge", "Fermat", "response"), ("residual", "IVHS", "join"),
              ("t247-preview-response-horn",),
              "Theory247 finite response plus receiver-local Hodge interpretation"),
    ),
    "wave33": (
        query("W33-DB-cyclic-regulator-four-input",
              ("t230-client-db-transgression", "t235-coord-DB-character",
               "w33-preview-pridham-target", "w33-preview-klm-current"),
              ("Deligne", "regulator"), ("cyclic", "integral", "Hodge"),
              ("t247-preview-db-horn",),
              "no native integral-to-rational/two-primary regulator comparison exists"),
        query("W33-near-Fermat-relative-Chow",
              ("t246-client-hodge", "t247-preview-residual-response",
               "w33-preview-fermat-locus"),
              ("Hodge", "Fermat"), ("locus", "IVHS", "Chow", "plane"),
              ("t247-preview-relative-chow-horn",),
              "dense-open Fermat inclusion and native relative Chow cycle required"),
        query("W33-surface-period-fourfold-calibration",
              ("t246-client-period", "w33-preview-fermat-period"),
              ("Hodge", "Fermat", "period"), ("surface", "fourfold", "line"),
              ("t247-preview-period-horn",),
              "source surface normalization is not a fourfold period matrix"),
    ),
    "explicit": (
        query("T247-explicit-quotient-graph-projector-join",
              ("t247-preview-quotient-fold", "t247-preview-graph-automorphism",
               "t247-preview-rational-projector", "t247-preview-explicit-residual-cycle"),
              ("Fermat", "graph", "join"), ("fold", "quotient", "Chow", "projector"),
              ("t247-preview-explicit-residual-horn",),
              "receiver-local quotient graph pairing, rational projector and Ran join"),
        query("T247-explicit-cycle-relative-transport-hole",
              ("t247-preview-explicit-residual-cycle", "t247-preview-residual-response",
               "t246-client-ivhs", "t246-client-period"),
              ("Hodge", "Fermat", "relative"), ("Chow", "graph", "IVHS", "period"),
              ("t247-preview-explicit-relative-horn",),
              "native relative graph family and compatible Hodge locus still absent"),
    ),
}


def atlas_arm(name, overlay):
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, PARENT_ATLAS, overlay)
    try:
        raw = driver.run_manifest(QUERIES[name])
        rows = []
        for row in raw["queries"]:
            rows.append({
                "query": row["query"]["name"], "raw_digest": row["digest"],
                "strict_routes": [x["ids"] for x in row["strict"]],
                "adapter_relaxed_routes": [x["ids"] for x in row["adapter_relaxed"]],
                "multi_input_routes": [x["ids"] for x in row["multi_input"]],
                "horns": [{k: h[k] for k in ("id", "incidence", "matched_faces",
                                             "missing_faces", "complete", "status")}
                          for h in row["horns"]],
                "relaxation_strata": row["relaxation_strata"],
                "residual_followups": [{k: r.get(k) for k in ("id", "residual", "status")}
                                       for r in row["residual_followups"]],
                "bounds": {"hops": row["query"]["hops"],
                           "beam_width": row["query"]["beam_width"],
                           "max_inputs": row["query"]["max_inputs"],
                           "max_relaxed_axes": row["query"]["max_relaxed_axes"]},
                "authority": "retrieval only, with full raw route digest",
            })
        pinned = {}
        for identifier in ("t246-client-hodge", "t246-client-period", "t246-client-ivhs",
                           "t230-client-db-transgression", "t235-coord-DB-character"):
            pointer = driver.atlas.handle(identifier)
            payload = driver.atlas.load(pointer)
            pinned[identifier] = {"payload_digest": pointer.payload_digest,
                                  "actual_digest": digest(payload),
                                  "source_digest": pointer.source_digest}
    finally:
        driver.close()
    return {"arm": name, "driver": raw["driver"], "manifest": raw["manifest"],
            "atlas_root": raw["atlas_root"], "overlay_digest": digest(list(overlay)),
            "raw_manifest_digest": raw["digest"], "queries": rows,
            "loaded_parent_payloads": pinned,
            "automatic_promotions": 0}


SEEDS = {
    "residual": Seed("residual", p("ResidualJoinHodgeSubspace180"),
                     "theory246-fermat-join-closure.md", "receiver-local-rational-proof"),
    "response": Seed("response", p("ResidualJacobianResponse1251", realization="finite-exact"),
                     "theory247-hodge-response.json", "finite-exact"),
    "db-class": Seed("db-class", p("TwoPrimaryDBAJClass", obj="T235-DB", coefficient="Z"),
                     "theory235-DB_regulator-result.md", "receiver-local-integral"),
    "pridham": Seed("pridham", p("PridhamCyclicJpTarget", obj="DB-target",
                                 coefficient="Q", realization="source-target"),
                     "arXiv:1208.3111v4", "source-scoped-target"),
    "klm": Seed("klm", p("KLMIntegralDeligneTarget", obj="DB-target",
                             coefficient="Z", realization="source-target"),
                 "arXiv:math/0409116v1", "source-scoped-target"),
    "near-fermat": Seed("near-fermat", p("NearFermatHodgeLocusBound", realization="source-target"),
                        "arXiv:1411.1766v2", "source-scoped-near-Fermat"),
    "quotient-pair": Seed("quotient-pair", p("TwoGenus3QuotientFolds", obj="Fermat-C8xC8"),
                          "theory247-orthogonal.md", "advisory-receiver-local-proof"),
    "graph": Seed("graph", p("Genus3AutomorphismGraph", obj="Genus3-D"),
                  "theory247-orthogonal.md", "advisory-receiver-local-proof"),
    "projector": Seed("projector", p("RationalOrbitProjector45", obj="Fermat-C8xC8",
                                    realization="finite-exact"),
                      "theory247-explicit-residual.json", "finite-exact-plus-advisory-proof"),
    "ran": Seed("ran", p("RanJoinInjection"),
                "theory246-fermat-join-closure.md", "source-verified-primary-theorem"),
}


RULES = (
    Rule("ResidualFirstOrderDetection",
         (p("ResidualJoinHodgeSubspace180"),
          p("ResidualJacobianResponse1251", realization="finite-exact")),
         p("FixedFermatFirstOrderDetection"), "Jacobian-response-comparison",
         "theory247-residual-response.md", "receiver-local-plus-finite",
         ("same-Fermat-X", "Q-complexification", "R8-monomial-check")),
    Rule("SeekNonsplitReplacement",
         (p("FixedFermatFirstOrderDetection"),
          p("NewHodgeTarget", obj="general-X"),
          p("NativeReplacementCycle", obj="general-X"),
          p("SameObjectFilteredComparison", obj="general-X")),
         p("GeneralOcticChowRealization", obj="general-X"),
         "open-four-input-native-horn", "theory246-nonsplit-ivhs.md",
         "proposal-only", (), ("not-flat-continuation-of-labelled-class",),
         "native-nonsplit-target-and-cycle-unconstructed"),
    Rule("RequestIntegralDBCyclicBridge",
         (p("TwoPrimaryDBAJClass", obj="T235-DB", coefficient="Z"),
          p("PridhamCyclicJpTarget", obj="DB-target", coefficient="Q",
            realization="source-target"),
          p("KLMIntegralDeligneTarget", obj="DB-target", coefficient="Z",
            realization="source-target"),
          p("TorsionSensitiveNativeComparison", obj="T235-DB", coefficient="Z")),
         p("IntegralDBCyclicComparison", obj="T235-DB", coefficient="Z"),
         "open-regulator-comparison-horn", "theory247-plan.md", "proposal-only",
         (), ("Q-linear-Pridham-cannot-detect-order-two",),
         "integral-two-primary-map-unconstructed"),
    Rule("ApplyNearFermatLocusToFixedFibre",
         (p("NearFermatHodgeLocusBound", realization="source-target"),
          p("FixedFermatFirstOrderDetection")),
         p("FixedFermatLocusIdentification"), "source-transport",
         "arXiv:1411.1766v2", "source-scoped-only",
         ("Fermat-in-paper-dense-open",)),
    Rule("PullbackGenus3Graph",
         (p("TwoGenus3QuotientFolds", obj="Fermat-C8xC8"),
          p("Genus3AutomorphismGraph", obj="Genus3-D")),
         p("CurveProductGraphDivisor", obj="Fermat-C8xC8"),
         "fold-graph-pullback", "theory247-orthogonal.md", "advisory-receiver-local-proof",
         ("quotient-degree-eight", "graph-orientation-nonzero")),
    Rule("ProjectRationalResidualOrbits",
         (p("CurveProductGraphDivisor", obj="Fermat-C8xC8"),
          p("RationalOrbitProjector45", obj="Fermat-C8xC8", realization="finite-exact")),
         p("ExplicitResidualDivisors45", obj="Fermat-C8xC8"),
         "rational-character-projection", "theory247-orthogonal.md",
         "advisory-proof-plus-finite-orbits",
         ("rational-idempotent", "nonzero-graph-pairing", "S6-closure-45")),
    Rule("RanJoinExplicitResidualDivisors",
         (p("ExplicitResidualDivisors45", obj="Fermat-C8xC8"),
          p("RanJoinInjection")),
         p("ExplicitResidualChowImage180"), "resolved-3+3-join",
         "theory247-orthogonal.md", "advisory-receiver-local-proof",
         ("same-Fermat-X", "Ran-join-source-checked")),
    Rule("SeekRestrictedRelativeResidualCycle",
         (p("ExplicitResidualChowImage180"),
          p("ResidualJacobianResponse1251", realization="finite-exact"),
          p("CompatibleHodgeLocus", obj="restricted-family-X"),
          p("RelativeGraphFamily", obj="restricted-family-X"),
          p("NativeRelativeJoin", obj="restricted-family-X")),
         p("RelativeResidualChowCycle", obj="restricted-family-X"),
         "open-restricted-relative-horn", "theory247-orthogonal.md", "proposal-only",
         (), ("selected-orbit-flat-class-fails-off-Hodge-locus",),
         "fixed-fibre-explicit-does-not-provide-relative-cycle"),
)


CHARTS = (
    Chart("fixed-Fermat-residual-detection", p("FixedFermatFirstOrderDetection"),
          ("residual", "response"),
          ("same-Fermat-X", "Q-complexification", "R8-monomial-check"),
          "typed plan for independently proved fixed-Fermat response"),
    Chart("general-octic-native-hole", p("GeneralOcticChowRealization", obj="general-X"),
          ("residual", "response"),
          ("same-Fermat-X", "Q-complexification", "R8-monomial-check"),
          "non-flat labelled class requires a new target and native cycle"),
    Chart("integral-DB-cyclic-hole", p("IntegralDBCyclicComparison", obj="T235-DB", coefficient="Z"),
          ("db-class", "pridham", "klm"), (),
          "source targets alone supply no integral two-primary comparison"),
    Chart("near-Fermat-dense-open-hostile", p("FixedFermatLocusIdentification"),
          ("residual", "response", "near-fermat"),
          ("same-Fermat-X", "Q-complexification", "R8-monomial-check"),
          "source dense-open may exclude the fixed Fermat point"),
    Chart("explicit-fixed-Fermat-residual-Chow", p("ExplicitResidualChowImage180"),
          ("quotient-pair", "graph", "projector", "ran"),
          ("quotient-degree-eight", "graph-orientation-nonzero", "rational-idempotent",
           "nonzero-graph-pairing", "S6-closure-45", "same-Fermat-X",
           "Ran-join-source-checked"),
          "advisory fixed-Fermat native cycle construction pending main adjudication"),
    Chart("explicit-restricted-relative-hole",
          p("RelativeResidualChowCycle", obj="restricted-family-X"),
          ("quotient-pair", "graph", "projector", "ran", "response"),
          ("quotient-degree-eight", "graph-orientation-nonzero", "rational-idempotent",
           "nonzero-graph-pairing", "S6-closure-45", "same-Fermat-X",
           "Ran-join-source-checked"),
          "compatible Hodge locus and native relative quotient graph/join remain open"),
)


def typed_chart(chart, seeds=SEEDS):
    constructor = Constructor([seeds[x] for x in chart.seed_ids], RULES,
                              chart.certified_guards)
    rows = constructor.solve(chart.target)
    return {
        "name": chart.name, "target": sort_of(chart.target),
        "candidate_count": len(rows),
        "complete_count": sum(not r["holes"] and not r["debt"] for r in rows),
        "partial_count": sum(bool(r["holes"]) for r in rows),
        "routes": [{"rules": [s["rule"] for s in r["steps"]],
                    "sources": sorted({s.id for s in r["leaves"]}),
                    "missing_sorts": sorted({sort_of(h["expected"]) for h in r["holes"]}),
                    "guard_debt": sorted(set(r["debt"])),
                    "residuals": sorted(set(r["residuals"])),
                    "authority": "typed plan; manual checker required"}
                   for r in rows],
        "hard_rejections": constructor.rejections[:16],
        "bounds": {"depth": 8, "holes": 3, "routes": 24,
                   "constructor_calls": constructor.calls},
    }


def build(write=False):
    arms = {
        "blind": atlas_arm("blind", ()),
        "internal": atlas_arm("internal", INTERNAL_OVERLAY),
        "wave33": atlas_arm("wave33", INTERNAL_OVERLAY + WAVE_OVERLAY),
        "explicit": atlas_arm("explicit", INTERNAL_OVERLAY + EXPLICIT_OVERLAY),
    }
    charts = {x.name: typed_chart(x) for x in CHARTS}
    wrong = dict(SEEDS)
    wrong["residual"] = replace(SEEDS["residual"],
                                term=p("ResidualJoinHodgeSubspace180", obj="other-X"),
                                authority="hostile-wrong-object")
    wrong_chart = typed_chart(CHARTS[0], wrong)
    no_q_complexification = typed_chart(replace(
        CHARTS[0], certified_guards=("same-Fermat-X", "R8-monomial-check")))
    no_graph_orientation = typed_chart(replace(
        CHARTS[4], certified_guards=tuple(x for x in CHARTS[4].certified_guards
                                          if x != "graph-orientation-nonzero")))
    checks = {
        "published_T246_atlas": load(PARENT_ATLAS)["target_semantic_digest"] ==
                                "30c40e6279fc17f6fd98979075d0ed632c6eefa296fc113e8beb35483cfef0ce",
        "published_T246_grammar": load(PARENT_GRAMMAR)["target_digest"] ==
                                  "eea50906212a51cdfcb4415dbb4ef3f3fb2f8f0e074914114aae451779e14401",
        "common_V3_driven_in_four_arms": all(a["driver"] == "common-atlas-search/v3"
                                              for a in arms.values()),
        "prior_arm_digests_preserved": all(
            arms[name]["raw_manifest_digest"] == expected
            for name, expected in FROZEN_PRIOR_ARM_DIGESTS.items()),
        "all_parent_payloads_content_addressed": all(
            p["payload_digest"] == p["actual_digest"]
            for arm in arms.values() for p in arm["loaded_parent_payloads"].values()),
        "response_receipt_exact": load("theory247-hodge-response.json")["failures"] == 0,
        "explicit_quotient_receipt_exact": load("theory247-explicit-residual.json")["failures"] == 0 and
            load("theory247-explicit-residual.json")["rational_orbit_count"] == 45,
        "fixed_Fermat_typed_plan_complete": charts["fixed-Fermat-residual-detection"]["complete_count"] > 0,
        "general_octic_native_holes": charts["general-octic-native-hole"]["complete_count"] == 0 and
            any({"NewHodgeTarget", "NativeReplacementCycle", "SameObjectFilteredComparison"}
                <= set(r["missing_sorts"]) for r in charts["general-octic-native-hole"]["routes"]),
        "DB_integral_native_hole": charts["integral-DB-cyclic-hole"]["complete_count"] == 0 and
            any("TorsionSensitiveNativeComparison" in r["missing_sorts"]
                for r in charts["integral-DB-cyclic-hole"]["routes"]),
        "dense_open_guard_rejected": charts["near-Fermat-dense-open-hostile"]["complete_count"] == 0 and
            any(r["reason"] == "hard-guard-unmet"
                for r in charts["near-Fermat-dense-open-hostile"]["hard_rejections"]),
        "wrong_object_rejected": wrong_chart["complete_count"] == 0 and
                                 bool(wrong_chart["hard_rejections"]),
        "Q_complexification_guard_rejected": no_q_complexification["complete_count"] == 0 and
            any(r["reason"] == "hard-guard-unmet" for r in no_q_complexification["hard_rejections"]),
        "explicit_fixed_Fermat_plan_complete": charts["explicit-fixed-Fermat-residual-Chow"]["complete_count"] > 0,
        "explicit_relative_native_holes": charts["explicit-restricted-relative-hole"]["complete_count"] == 0 and
            any({"CompatibleHodgeLocus", "RelativeGraphFamily", "NativeRelativeJoin"}
                <= set(r["missing_sorts"])
                for r in charts["explicit-restricted-relative-hole"]["routes"]),
        "graph_orientation_guard_rejected": no_graph_orientation["complete_count"] == 0 and
            any(r["reason"] == "hard-guard-unmet" for r in no_graph_orientation["hard_rejections"]),
        "explicit_incidence_horn_visible": any(
            h["id"] == "t247-preview-explicit-residual-horn" and h["complete"]
            for q in arms["explicit"]["queries"] for h in q["horns"]),
        "explicit_relative_horn_open": any(
            h["id"] == "t247-preview-explicit-relative-horn" and not h["complete"]
            for q in arms["explicit"]["queries"] for h in q["horns"]),
        "zero_automatic_promotions": all(a["automatic_promotions"] == 0 for a in arms.values()),
    }
    if not all(checks.values()):
        raise AssertionError([k for k, v in checks.items() if not v])
    receipt = seal({
        "schema": "Theory247-driven-common-atlas-V3-v1",
        "baseline_commit": BASELINE_COMMIT,
        "parent_atlas": PARENT_ATLAS, "parent_atlas_sha256": file_digest(PARENT_ATLAS),
        "parent_grammar": PARENT_GRAMMAR, "parent_grammar_sha256": file_digest(PARENT_GRAMMAR),
        "wave33_inventory_digest": load("theory247-wave33-inventory.json")["digest"],
        "response_digest": load("theory247-hodge-response.json")["digest"],
        "explicit_residual_digest": load("theory247-explicit-residual.json")["digest"],
        "explicit_note_sha256": file_digest("theory247-orthogonal.md"),
        "arms": arms, "charts": charts,
        "hostiles": {"wrong_object": wrong_chart,
                     "uncertified_Q_complexification": no_q_complexification,
                     "missing_graph_orientation": no_graph_orientation},
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": 0, "manual_adjudication_required": True,
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory247-search.json", receipt)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print({"checks": result["check_count"], "passed": result["passed"],
           "arms": {name: len(row["queries"]) for name, row in result["arms"].items()},
           "charts": {name: (row["complete_count"], row["partial_count"])
                      for name, row in result["charts"].items()}})
