#!/usr/bin/env python3
"""Drive common Atlas V3 and typed ConstructionSketch on Theory246 seams.

The atlas and constructor expose routes and holes; receiver-local documents
decide every mathematical claim.  No search output promotes a theorem.
"""
from __future__ import annotations

import argparse
from dataclasses import replace

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory245_sketch_v3 import Chart, Constructor, Rule, Seed, port, sort_of
from theory241_common import ROOT, digest, file_digest, load, seal, write_json


PARENT_ATLAS = "atlas-deltas/theory245/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory245/grammar-manifest.json"
X = "Fermat-X8"
N = "none"


def p(sort: str, obj: str = X, realization: str = "native"):
    return port(sort, branch=N, obj=obj, realization=realization)


SEEDS = {
    "pair-image": Seed("pair-image", p("AllPairJoinImage5701"),
                       "theory246-fermat-join-closure.md", "receiver-local-special-fibre-proof"),
    "curve-divisor": Seed("curve-divisor", p("CurveProductH11Divisors180"),
                         "theory246-fermat-join-closure.md", "Lefschetz-11-existential"),
    "ran-join": Seed("ran-join", p("RanJoinInjection"),
                    "theory246-fermat-join-closure.md", "source-verified-primary-theorem"),
    "census": Seed("census", p("FermatCharacterCensus5881"),
                   "theory246-fermat-characters.json", "finite-exact"),
    "comparison": Seed("comparison", p("SameXFilteredComparison"),
                       "theory246-same-x-period.md", "receiver-local-functorial-proof"),
    "ivhs-separator": Seed("ivhs-separator", p("NonsplitIVHSSeparator"),
                           "theory246-nonsplit-ivhs.md", "first-order-exact"),
    "prime-tower": Seed("prime-tower", p("VirtualPrimePolynomialTower", obj="prime-tower"),
                        "theory246-prime-tower-adapters.md", "algebraic-schema"),
    "prime-transfer": Seed("prime-transfer", p("AddressedBoundaryTransfer", obj="prime-tower"),
                           "theory246-prime-transfer.md", "conditional-elementary-proof"),
    "gamma-ratio": Seed("gamma-ratio", p("GammaRatioMacrocell", obj="prime-tower"),
                        "theory246-prime-tower-adapters.md", "finite-stage-identity"),
}


RULES = (
    Rule("RanCurveJoin", (p("CurveProductH11Divisors180"), p("RanJoinInjection")),
         p("CurveJoinCH2Image180"), "proper-push-pull", "theory246-fermat-join-closure.md",
         "receiver-local-special-fibre-proof", ("same-Fermat-X", "rational-H11", "Ran-injection")),
    Rule("PairCurveClosure", (p("AllPairJoinImage5701"), p("CurveJoinCH2Image180"),
                              p("FermatCharacterCensus5881")),
         p("FullFermatHodgeSpan"), "three-input-span", "theory246-fermat-join-closure.md",
         "receiver-local-special-fibre-proof", ("same-Fermat-X", "rational-character-orbits")),
    Rule("FilteredFermatSquare", (p("FullFermatHodgeSpan"), p("SameXFilteredComparison")),
         p("SameXFermatChowFilteredSpan"), "commuting-square", "theory246-same-x-period.md",
         "receiver-local-comparison", ("same-Fermat-X", "Q2-Tate-normalization")),
    Rule("RequestNonsplitLift", (p("FullFermatHodgeSpan"), p("NonsplitHodgePersistence"),
                                p("NativeReplacementCycle")),
         p("GeneralOcticChow", obj="general-X"), "open-three-input-horn",
         "theory246-nonsplit-ivhs.md", "proposal-only", (),
         ("IVHS-label-specific-separator", "general-X-full-coverage-open"),
         "native-nonsplit-cycle-unconstructed"),
    Rule("AdaptivePrimeNormality", (p("VirtualPrimePolynomialTower", obj="prime-tower"),
                                     p("AddressedBoundaryTransfer", obj="prime-tower"),
                                     p("UniformExceptionalMassCertificate", obj="prime-tower")),
         p("AdaptivePrimeTowerNormality", obj="prime-tower"), "conditional-three-input",
         "theory246-prime-transfer.md", "conditional-theorem-only",
         ("fixed-base", "height-exp-Ck2", "gamma-below-half"),
         ("uniform-exceptional-mass-unproved",), "analytic-certificate-missing"),
    Rule("GammaTowerEncoding", (p("VirtualPrimePolynomialTower", obj="prime-tower"),
                                p("GammaRatioMacrocell", obj="prime-tower")),
         p("RisingFactorialTower", obj="prime-tower"), "virtual-iteration",
         "theory246-prime-tower-adapters.md", "finite-algebraic-identity",
         ("positive-integer-prime-input",), residual="no-digit-normality-from-gamma"),
)


CHARTS = (
    Chart("same-X-Fermat-closure", p("SameXFermatChowFilteredSpan"),
          ("pair-image", "curve-divisor", "ran-join", "census", "comparison"),
          ("same-Fermat-X", "rational-H11", "Ran-injection", "rational-character-orbits",
           "Q2-Tate-normalization"), "special Fermat rational Hodge span and same-X square"),
    Chart("general-octic-native-hole", p("GeneralOcticChow", obj="general-X"),
          ("pair-image", "curve-divisor", "ran-join", "census", "ivhs-separator"),
          ("same-Fermat-X", "rational-H11", "Ran-injection", "rational-character-orbits"),
          "nonsplit labelled-class separator and open replacement"),
    Chart("prime-adaptive-hole", p("AdaptivePrimeTowerNormality", obj="prime-tower"),
          ("prime-tower", "prime-transfer", "gamma-ratio"),
          ("fixed-base", "height-exp-Ck2", "gamma-below-half"),
          "uniform exceptional-mass theorem deliberately absent"),
    Chart("rising-factorial-encoding", p("RisingFactorialTower", obj="prime-tower"),
          ("prime-tower", "gamma-ratio"), ("positive-integer-prime-input",),
          "exact gamma ratio and virtual attachment only"),
)


def typed_chart(chart: Chart, seeds=SEEDS):
    constructor = Constructor([seeds[x] for x in chart.seed_ids], RULES, chart.certified_guards)
    rows = constructor.solve(chart.target)
    return {
        "name": chart.name, "target": sort_of(chart.target),
        "candidate_count": len(rows),
        "complete_count": sum(not row["holes"] and not row["debt"] for row in rows),
        "partial_count": sum(bool(row["holes"]) for row in rows),
        "routes": [{"rules": [step["rule"] for step in row["steps"]],
                    "sources": sorted({leaf.id for leaf in row["leaves"]}),
                    "missing_sorts": sorted({sort_of(hole["expected"]) for hole in row["holes"]}),
                    "guard_debt": sorted(set(row["debt"])),
                    "residuals": sorted(set(row["residuals"])),
                    "authority": "typed plan; manual checker required"}
                   for row in rows],
        "hard_rejections": constructor.rejections[:16],
        "bounds": {"depth": 8, "holes": 3, "routes": 24,
                   "constructor_calls": constructor.calls},
    }


def overlay_rows():
    base = {"carrier": "Theory246-proposal-chart", "coefficient": "Q", "object": X,
            "orientation": "retained", "receiver": "special-Fermat-octic",
            "authority": "proposal", "scale": "same-X", "effectivity": "unpromoted"}
    def node(identifier, name, features, **axes):
        return {"id": identifier, "collection": "nodes", "name": name,
                "lineage": "theory246-preview", "features": features,
                "fiber": {**base, **axes}, "status": "search-overlay-only"}
    return [
        node("t246-preview-curves", "curve-product H11 divisor joins on Fermat X",
             ["Hodge", "Fermat", "curve", "join", "Chow", "180"]),
        node("t246-preview-comparison", "same X Chow Betti de Rham comparison",
             ["Hodge", "same", "filtered", "period", "comparison"]),
        node("t246-preview-prime", "adaptive prime polynomial numeral tower",
             ["prime", "polynomial", "digit", "normality", "boundary"],
             coefficient="Z", object="prime-tower", receiver="prime-normality"),
        node("t246-preview-uniform-missing", "growing degree uniform exceptional mass missing",
             ["prime", "polynomial", "uniform", "missing", "normality"],
             coefficient="Z", object="prime-tower", receiver="prime-normality",
             authority="open-input"),
        {"id": "t246-preview-hodge-horn", "collection": "higher_cells",
         "name": "same X pair curve period join horn", "lineage": "theory246-preview",
         "features": ["Hodge", "Fermat", "join", "same", "comparison"],
         "fiber": base,
         "incidence": ["t245-client-join", "t246-preview-curves", "t246-preview-comparison"],
         "status": "retrieval-incidence-only"},
        {"id": "t246-preview-prime-horn", "collection": "higher_cells",
         "name": "prime tower missing analytic certificate horn", "lineage": "theory246-preview",
         "features": ["prime", "polynomial", "normality", "uniform", "missing"],
         "fiber": {**base, "coefficient": "Z", "object": "prime-tower", "receiver": "prime-normality"},
         "incidence": ["t189-theory", "t213-theory", "t246-preview-prime",
                       "t246-unconstructed-uniform-mass"],
         "status": "open-retrieval-horn"},
    ]


def atlas_retrieval():
    queries = [
        {"name": "same-X-pair-curve-comparison", "channels": [["t245-client-join"],
          ["t246-preview-curves"], ["t246-preview-comparison"]],
         "required_tokens": ["Hodge", "join", "same"],
         "optional_tokens": ["Fermat", "curve", "filtered"],
         "hops": 2, "beam_width": 12, "top_per_channel": 2, "max_inputs": 3,
         "horn_first": True, "mask_labels": True,
         "expected_targets": ["t246-preview-hodge-horn"],
         "external_checker": "Theory246 same-X join and period argument"},
        {"name": "prime-factor-Fox-boundary", "channels": [["t189-theory"],
          ["t213-theory"], ["t246-preview-prime"]],
         "required_tokens": ["prime", "polynomial", "normality"],
         "optional_tokens": ["Fox", "gamma", "boundary", "uniform"],
         "hops": 2, "beam_width": 12, "top_per_channel": 2, "max_inputs": 3,
         "horn_first": True, "mask_labels": True,
         "expected_targets": ["t246-preview-prime-horn"],
         "external_checker": "Theory246 conditional transfer and source audit"},
    ]
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, PARENT_ATLAS, overlay_rows())
    try:
        raw = driver.run_manifest([AtlasSearchQueryV3.from_dict(q) for q in queries])
        receipts = []
        for row in raw["queries"]:
            receipts.append({"query": row["query"]["name"], "strict": [x["ids"] for x in row["strict"]],
                             "multi_input": [x["ids"] for x in row["multi_input"]],
                             "horns": row["horns"], "relaxation_strata": row["relaxation_strata"],
                             "residual_followups": row["residual_followups"],
                             "digest": row["digest"]})
        parent = {}
        for identifier in ("t245-client-join", "t189-theory", "t213-theory"):
            pointer = driver.atlas.handle(identifier)
            payload = driver.atlas.load(pointer)
            parent[identifier] = {"payload_digest": pointer.payload_digest,
                                  "actual_digest": digest(payload),
                                  "source_digest": pointer.source_digest,
                                  "carrier": payload.get("carrier"),
                                  "status": payload.get("status")}
    finally:
        driver.close()
    return {"driver": raw["driver"], "manifest": raw["manifest"],
            "manifest_sha256": file_digest(PARENT_ATLAS),
            "grammar_sha256": file_digest(PARENT_GRAMMAR),
            "overlay_digest": digest(overlay_rows()), "queries": receipts,
            "loaded_parent_payloads": parent,
            "authority": "retrieval only; typed constructor and manual proof separate"}


def build(write: bool = False):
    atlas = atlas_retrieval()
    charts = {chart.name: typed_chart(chart) for chart in CHARTS}
    wrong = dict(SEEDS)
    wrong["curve-divisor"] = replace(SEEDS["curve-divisor"],
                                      term=p("CurveProductH11Divisors180", obj="other-X"),
                                      authority="hostile-wrong-object")
    wrong_chart = typed_chart(CHARTS[0], wrong)
    no_same_guard = typed_chart(replace(CHARTS[0], certified_guards=tuple(
        x for x in CHARTS[0].certified_guards if x != "same-Fermat-X")))
    checks = {
        "common_V3_pinned": atlas["driver"] == "common-atlas-search/v3" and
                            atlas["manifest"] == PARENT_ATLAS,
        "parent_payloads_content_addressed": all(x["payload_digest"] == x["actual_digest"]
                                                 for x in atlas["loaded_parent_payloads"].values()),
        "same_X_typed_plan_complete": charts["same-X-Fermat-closure"]["complete_count"] > 0,
        "prime_uniform_mass_hole": charts["prime-adaptive-hole"]["complete_count"] == 0 and
             any("UniformExceptionalMassCertificate" in row["missing_sorts"]
                 for row in charts["prime-adaptive-hole"]["routes"]),
        "general_octic_remains_partial": charts["general-octic-native-hole"]["complete_count"] == 0,
        "rising_factorial_encoding_complete": charts["rising-factorial-encoding"]["complete_count"] > 0,
        "wrong_object_rejected": wrong_chart["complete_count"] == 0 and
                                 bool(wrong_chart["hard_rejections"]),
        "same_X_guard_rejected": no_same_guard["complete_count"] == 0 and
                                 bool(no_same_guard["hard_rejections"]),
    }
    if not all(checks.values()):
        raise AssertionError([k for k, v in checks.items() if not v])
    row = seal({"schema": "Theory246-driven-ConstructionSketch-V3-v1",
                "parent_synthesis_digest": load("theory245-synthesis.json")["digest"],
                "atlas": atlas, "charts": charts,
                "hostiles": {"wrong_object": wrong_chart,
                             "uncertified_same_X": no_same_guard},
                "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
                "failures": 0, "manual_adjudication_required": True,
                "automatic_promotions": 0})
    if write:
        write_json(ROOT / "theory246-sketch-v3.json", row)
    return row


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print({"checks": result["check_count"], "passed": result["passed"],
           "charts": {k: (v["complete_count"], v["partial_count"])
                      for k, v in result["charts"].items()},
           "atlas_queries": len(result["atlas"]["queries"])})
