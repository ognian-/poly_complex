#!/usr/bin/env python3
"""Bounded Theory248 V3 search against the published Theory247 atlas.

The preview is a read-only overlay and a *candidate* construction grammar.
Existence of an atlas horn, a typed route, or an adapter witness never proves
the underlying geometric map.  The blind arm is executed before any preview
overlay is made visible to the driver.
"""
from __future__ import annotations

import argparse
from dataclasses import replace

from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory245_sketch_v3 import Chart, Constructor, Rule, Seed, port, sort_of
from theory241_common import ROOT, digest, file_digest, load, seal, valid_digest, write_json


BASELINE_COMMIT = "12fbde9c2298d8b31d03dc9b580a12475364ad7c"
PARENT_ATLAS = "atlas-deltas/theory247/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory247/grammar-manifest.json"
ATLAS_DIGEST = "6a5e16208d99268e069901569e736cf9fb75fc030eca3429552e76163fd6c389"
GRAMMAR_DIGEST = "6d769561ce95d132ba3334206670d7d425f56e611de171fbcc57cd887e25d5f3"
FAMILY = "X8-split-pencil-etale-a"
CURVES = "C_t-times-C_minus_t"
SURFACE = "Fermat-S8"
COLLISION = "X8-ordered-collision"
COVER = "a4h=1:i"
DECK = "r8-mu8-deck"


def p(sort, obj, coefficient="Q", branch="none", realization="native"):
    return port(sort, coefficient=coefficient, branch=branch, obj=obj,
                realization=realization)


BASE_FIBER = {
    "carrier": "Theory248-preview", "coefficient": "Q", "branch": COVER,
    "orientation": "retained", "locality": "restricted-split-pencil",
    "scale": "relative", "authority": "candidate", "quantifier": "selected",
    "effectivity": "unadjudicated", "variance": "declared-per-map",
}


def node(identifier, name, features, *, receiver, **axes):
    return {
        "id": identifier, "collection": "nodes", "name": name,
        "lineage": "theory248-search-preview", "features": features,
        "fiber": {**BASE_FIBER, "receiver": receiver, **axes},
        "status": "preview-candidate-not-atlas-authority",
    }


RELATIVE_OVERLAY = (
    node("t248-preview-relative-fold", "degree-eight relative quotient folds",
         ["relative", "quotient", "fold", "degree-eight", "etale-cover"],
         receiver="curve-quotient"),
    node("t248-preview-reciprocal", "reciprocal D_t to D_minus_t graph",
         ["relative", "reciprocal", "graph", "branch", "quotient"],
         receiver="curve-graph"),
    node("t248-preview-H-projector", "surviving H odd rational projector",
         ["relative", "H-action", "odd", "projector", "four-characters"],
         receiver="curve-graph"),
    node("t248-preview-graph-divisor", "projected relative graph divisor",
         ["relative", "graph", "divisor", "rational", "candidate"],
         receiver="curve-graph"),
    node("t248-preview-relative-join", "restricted split-pencil relative Ran join",
         ["relative", "Ran", "join", "Chow", "split-pencil"],
         receiver="relative-Chow"),
    node("t248-preview-relative-regulator", "decomposable constant-unit regulator",
         ["relative", "higher-Chow", "regulator", "constant-unit", "decomposable"],
         receiver="relative-regulator"),
    {"id": "t248-preview-relative-horn", "collection": "higher_cells",
     "name": "selected split-pencil quotient graph H projector relative join",
     "lineage": "theory248-search-preview",
     "features": ["relative", "graph", "join", "Hodge", "Chow"],
     "fiber": {**BASE_FIBER, "receiver": "relative-Chow"},
     "incidence": ["t247-client-explicit", "t248-preview-relative-fold",
                   "t248-preview-reciprocal", "t248-preview-H-projector",
                   "t248-preview-graph-divisor", "t248-preview-relative-join"],
     "status": "candidate-incidence-not-proof"},
)


NONLINE_OVERLAY = (
    node("t248-preview-surface-graph", "curve graph source for nonline surface divisor",
         ["surface", "graph", "nonline", "Fermat", "pairing"],
         receiver="curve-graph", scale="fixed-Fermat"),
    node("t248-preview-nonline-curve", "explicit C-plus and C-minus octic curves",
         ["surface", "nonline", "divisor", "curve", "quadric"],
         receiver="surface-divisor", scale="fixed-Fermat"),
    node("t248-preview-surface-transfer", "degree-eight graph-to-surface transfer",
         ["surface", "graph", "transfer", "nonzero", "character"],
         receiver="curve-graph", scale="fixed-Fermat"),
    node("t248-preview-nonline-span", "twelve rational nonline divisor orbit recipes",
         ["surface", "nonline", "divisor", "48", "rational"],
         receiver="surface-divisor", scale="fixed-Fermat"),
    {"id": "t248-preview-nonline-horn", "collection": "higher_cells",
     "name": "surface graph transfer to nonline rational span, not Smith saturation",
     "lineage": "theory248-search-preview",
     "features": ["surface", "nonline", "graph", "divisor", "Smith"],
     "fiber": {**BASE_FIBER, "receiver": "surface-divisor", "scale": "fixed-Fermat"},
     "incidence": ["t248-preview-surface-graph", "t248-preview-nonline-curve",
                   "t248-preview-surface-transfer", "t248-preview-nonline-span",
                   "t248-unconstructed-integral-intersection-matrix"],
     "status": "rational-preview-with-integral-hole"},
)


HOLE_OVERLAY = (
    node("t248-preview-semistable-source", "rational unipotent semistable source target",
         ["semistable", "ray", "double-locus", "rational", "deck"],
         receiver="semistable-source", branch=DECK),
    node("t248-preview-db-source", "double DB product and mixed obstruction source target",
         ["DB", "Connes", "mixed", "degree-one", "obstruction"],
         receiver="DB-source", branch="none"),
    {"id": "t248-preview-semistable-horn", "collection": "higher_cells",
     "name": "relative join toward oriented semistable ray exceptional Chow",
     "lineage": "theory248-search-preview",
     "features": ["semistable", "ray", "Chow", "deck", "missing"],
     "fiber": {**BASE_FIBER, "receiver": "semistable-comparison", "branch": DECK},
     "incidence": ["t247-client-semistable", "t248-preview-relative-join",
                   "t248-preview-semistable-source",
                   "t248-unconstructed-same-family-collision-identification",
                   "t248-unconstructed-deck-ray-map",
                   "t248-unconstructed-weight-survival-map"],
     "status": "open-native-comparison-horn"},
    {"id": "t248-preview-db-horn", "collection": "higher_cells",
     "name": "degree-one DB source companion and mixed-complex map missing",
     "lineage": "theory248-search-preview",
     "features": ["DB", "Connes", "mixed", "degree-one", "missing"],
     "fiber": {**BASE_FIBER, "receiver": "DB-mixed", "branch": "none"},
     "incidence": ["t247-client-db", "t248-preview-db-source",
                   "t248-unconstructed-degree-one-companion",
                   "t248-unconstructed-Koszul-signed-mixed-map"],
     "status": "open-native-mixed-map-horn"},
)


ADAPTERS = ({
    "name": "graph-transfer-candidate", "axis": "receiver",
    "source": "curve-graph", "target": "surface-divisor", "cost": 1,
    "guard": "generically-finite-degree-eight-transfer-and-nonzero-pairing",
    "residual": "candidate-transfer-requires-receiver-local-proof",
    "authority": "candidate-only-not-native-adapter",
},)


def query(name, channels, required, optional, expected=(), *, axes=None,
          relax=False, checker="manual-receiver-local"):
    return AtlasSearchQueryV3.from_dict({
        "name": name, "channels": [[x] for x in channels],
        "required_tokens": required, "optional_tokens": optional,
        "axes": axes or {}, "relaxable_axes": ["receiver"] if relax else [],
        "max_adapter_cost": 1 if relax else 0, "max_relaxed_axes": 1 if relax else 0,
        "max_adapter_hops": 1, "hops": 1, "beam_width": 10,
        "top_per_channel": 2, "max_inputs": 4, "horn_first": True,
        "mask_labels": True, "expected_targets": expected,
        "external_checker": checker,
    })


BLIND_QUERIES = (
    query("blind-fixed-Fermat-to-relative",
          ("t247-client-explicit", "t247-client-hodge", "t247-client-regulator"),
          ("Hodge", "graph"), ("relative", "join", "Chow"),
          ("t247-cell-residual",)),
    query("blind-semistable-DB-holes",
          ("t247-client-semistable", "t247-client-db", "t247-client-spectrum"),
          ("semistable", "DB"), ("ray", "mixed", "Chow"),
          ("t247-cell-local-global", "t247-cell-db")),
)

CONDITIONED_QUERIES = (
    query("relative-quotient-graph-join-preview",
          ("t248-preview-relative-fold", "t248-preview-reciprocal",
           "t248-preview-H-projector", "t247-client-explicit"),
          ("relative", "graph"), ("join", "projector", "Chow"),
          ("t248-preview-relative-horn",)),
    query("surface-nonline-preview",
          ("t248-preview-surface-graph", "t248-preview-nonline-curve",
           "t248-preview-surface-transfer", "t248-preview-nonline-span"),
          ("surface", "nonline"), ("graph", "divisor", "Smith"),
          ("t248-preview-nonline-horn",)),
    query("semistable-native-comparison-holes",
          ("t247-client-semistable", "t248-preview-relative-join",
           "t248-preview-semistable-source"),
          ("semistable", "ray"), ("deck", "Chow", "missing"),
          ("t248-preview-semistable-horn",)),
    query("DB-degree-one-mixed-map-holes",
          ("t247-client-db", "t248-preview-db-source"),
          ("DB", "mixed"), ("Connes", "degree-one", "missing"),
          ("t248-preview-db-horn",)),
    query("surface-transfer-strict",
          ("t248-preview-surface-graph", "t248-preview-nonline-curve"),
          ("surface", "graph"), ("transfer", "nonline"),
          axes={"receiver": "surface-divisor"}),
    query("surface-transfer-one-axis-relaxed",
          ("t248-preview-surface-graph", "t248-preview-nonline-curve"),
          ("surface", "graph"), ("transfer", "nonline"),
          axes={"receiver": "surface-divisor"}, relax=True,
          checker="candidate adapter guard plus receiver-local degree-eight graph transfer"),
)


def atlas_arm(name, overlay, queries, adapters=()):
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, PARENT_ATLAS, overlay, adapters)
    try:
        raw = driver.run_manifest(queries)
        rows = []
        for q in raw["queries"]:
            rows.append({
                "query": q["query"]["name"], "raw_digest": q["digest"],
                "strict_routes": [x["ids"] for x in q["strict"][:8]],
                "adapter_relaxed_routes": [
                    {"ids": x["ids"], "witnesses": x.get("adapter_witnesses", []),
                     "guard_debt": sorted(set(x.get("guard_debt", [])) |
                                          {w["guard"] for w in x.get("adapter_witnesses", [])}),
                     "residuals": x.get("residuals", [])}
                    for x in q["adapter_relaxed"][:8]],
                "multi_input_routes": [x["ids"] for x in q["multi_input"][:8]],
                "horns": [{k: h.get(k) for k in
                            ("id", "incidence", "matched_faces", "missing_faces",
                             "complete", "status")}
                          for h in q["horns"]],
                "relaxation_strata": q["relaxation_strata"],
                "residual_followups": [
                    {k: r.get(k) for k in ("id", "residual", "status")}
                    for r in q["residual_followups"][:8]],
                "bounds": {k: q["query"][k] for k in
                           ("hops", "beam_width", "max_inputs", "max_relaxed_axes")},
                "authority": "retrieval only; complete means addressed faces exist",
            })
        pinned = {}
        for identifier in ("t247-client-explicit", "t247-client-hodge",
                           "t247-client-semistable", "t247-client-db",
                           "t247-client-regulator"):
            pointer = driver.atlas.handle(identifier)
            payload = driver.atlas.load(pointer)
            pinned[identifier] = {"payload_digest": pointer.payload_digest,
                                  "actual_digest": digest(payload),
                                  "source_digest": pointer.source_digest}
    finally:
        driver.close()
    return {"arm": name, "driver": raw["driver"], "manifest": raw["manifest"],
            "atlas_root": raw["atlas_root"], "overlay_digest": digest(list(overlay)),
            "raw_manifest_digest": raw["digest"], "registry": raw["registry"],
            "queries": rows, "loaded_parent_payloads": pinned,
            "automatic_promotions": 0}


SEEDS = {
    "fixed-residual": Seed("fixed-residual", p("FixedFermatResidualCycle", "Fermat-X8"),
                           "theory247-explicit-correspondence.md", "published-receiver-local"),
    "relative-fold": Seed("relative-fold", p("RelativeQuotientFolds", CURVES, branch=COVER),
                          "theory248-relative.md", "candidate-pending-skeptic"),
    "reciprocal": Seed("reciprocal", p("ReciprocalGraph", "D_t-to-D_minus_t", branch=COVER),
                       "theory248-relative.md", "candidate-pending-skeptic"),
    "H-action": Seed("H-action", p("SurvivingHAction", CURVES, branch=COVER,
                                   realization="finite-exact"),
                     "theory248-relative.json", "finite-exact-candidate"),
    "split-pencil": Seed("split-pencil", p("SmoothSplitPencil", FAMILY, branch=COVER),
                         "theory248-relative.md", "candidate-pending-skeptic"),
    "Ran-operation": Seed("Ran-operation", p("RelativeRanJoinOperation", FAMILY,
                                           branch=COVER, realization="source-operation"),
                          "theory248-corpus-semistable-agent.md", "source-scoped-operation"),
    "KLM-regulator": Seed("KLM-regulator", p("KLMRegulatorTarget", FAMILY,
                                           branch=COVER, realization="source-target"),
                          "theory247-higher-chow-and-loci.md", "source-scoped-target"),
    "surface-census": Seed("surface-census", p("SurfaceCharacterCensus", SURFACE,
                                             realization="finite-exact"),
                            "theory247-higher-chow-and-loci.md", "published-finite-census"),
    "nonline-curve": Seed("nonline-curve", p("ExplicitNonlineCurve", SURFACE),
                          "theory248-nonline.md", "candidate-pending-skeptic"),
    "surface-pairing": Seed("surface-pairing", p("GraphTransferPairing", SURFACE),
                            "theory248-nonline.md", "candidate-pending-skeptic"),
    "ray-packet": Seed("ray-packet", p("SelectedRayPacket49", COLLISION,
                                     branch=DECK, realization="finite-exact"),
                       "theory247-semistable-coordinate.md", "published-scoped"),
    "exceptional-packet": Seed("exceptional-packet", p("ExceptionalChowPacket49", COLLISION,
                                                       branch=DECK),
                               "theory247-semistable-coordinate.md", "published-scoped"),
    "DB-double": Seed("DB-double", p("DBDoubleProduct", "T230-DB", coefficient="Q"),
                      "theory247-db-formality.md", "published-scoped"),
}


RULES = (
    Rule("PullRelativeReciprocalGraph",
         (p("RelativeQuotientFolds", CURVES, branch=COVER),
          p("ReciprocalGraph", "D_t-to-D_minus_t", branch=COVER)),
         p("RelativeGraphDivisor", CURVES, branch=COVER), "graph-pullback",
         "theory248-relative.md", "candidate-typed-plan",
         ("relative-coefficient-identities-finite",),
         ("complete-curve-graph-extension-manual",)),
    Rule("ProjectSurvivingOddH",
         (p("RelativeGraphDivisor", CURVES, branch=COVER),
          p("SurvivingHAction", CURVES, branch=COVER, realization="finite-exact")),
         p("RelativeProjectedDivisor", CURVES, branch=COVER), "rational-projector",
         "theory248-relative.md", "candidate-typed-plan",
         ("relative-H-character-check-finite",),
         ("nonzero-projected-pairing-manual",)),
    Rule("JoinOnSameSplitPencil",
         (p("RelativeProjectedDivisor", CURVES, branch=COVER),
          p("SmoothSplitPencil", FAMILY, branch=COVER),
          p("RelativeRanJoinOperation", FAMILY, branch=COVER,
            realization="source-operation")),
         p("SelectedRelativeChowCycle", FAMILY, branch=COVER), "relative-3+3-join",
         "theory248-relative.md", "candidate-typed-plan-plus-source-operation",
         (), ("same-family-proper-join-and-flat-cycle-manual",)),
    Rule("ConstantUnitDegreeCorrectRegulator",
         (p("SelectedRelativeChowCycle", FAMILY, branch=COVER),
          p("KLMRegulatorTarget", FAMILY, branch=COVER, realization="source-target")),
         p("DecomposableCH3OneRegulator", FAMILY, branch=COVER),
         "product-with-unit-2", "theory248-relative.md", "candidate-typed-plan",
         (), ("same-family-nonzero-class-and-Deligne-normalization-manual",),
         "constant-unit-boundary-zero-not-collision-precycle"),
    Rule("TransferNonlineGraphToRationalSpan",
         (p("ExplicitNonlineCurve", SURFACE), p("GraphTransferPairing", SURFACE),
          p("SurfaceCharacterCensus", SURFACE, realization="finite-exact")),
         p("NonlineRationalSpan48", SURFACE), "generically-finite-transfer",
         "theory248-nonline.md", "candidate-typed-plan",
         (), ("degree-eight-graph-pairing-reconstruction-manual",),
         "rational-span-not-integral-saturation"),
    Rule("SeekIntegralSmithSaturation",
         (p("NonlineRationalSpan48", SURFACE),
          p("IntegralIntersectionMatrix", SURFACE, coefficient="Z"),
          p("CertifiedIntegralHodgeLattice", SURFACE, coefficient="Z")),
         p("IntegralSurfaceSaturation", SURFACE, coefficient="Z"),
         "open-Smith-comparison", "theory248-nonline.md", "proposal-only",
         (), ("2-primary-and-lattice-index-unchecked",),
         "rational-character-span-does-not-determine-Smith-index"),
    Rule("SeekSameFamilyCollisionTransport",
         (p("SelectedRelativeChowCycle", FAMILY, branch=COVER),
          p("SameFamilyCollisionIdentification", COLLISION, branch=DECK)),
         p("CollisionChowCycle", COLLISION, branch=DECK),
         "open-family-transport", "theory248-corpus-semistable-agent.md",
         "proposal-only", (), ("split-pencil-is-not-identified-with-collision",),
         "different-family-native-cycle-unconstructed"),
    Rule("SeekOrientedRayExceptionalComparison",
         (p("CollisionChowCycle", COLLISION, branch=DECK),
          p("SelectedRayPacket49", COLLISION, branch=DECK,
            realization="finite-exact"),
          p("ExceptionalChowPacket49", COLLISION, branch=DECK),
          p("DeckEquivariantRayMap", COLLISION, branch=DECK),
          p("WeightSurvivalMap", COLLISION, branch=DECK)),
         p("RayExceptionalChowComparison", COLLISION, branch=DECK),
         "open-deck-cospan", "theory247-semistable-coordinate.md",
         "proposal-only", (),
         ("orientation-phase-Tate-and-double-locus-unchecked",),
         "ray-to-limit-and-Chow-to-limit-maps-unconstructed"),
    Rule("SeekDegreeOneDBMixedMap",
         (p("DBDoubleProduct", "T230-DB", coefficient="Q"),
          p("DegreeOneDBSourceCompanion", "T230-DB", coefficient="Q"),
          p("KoszulSignedMixedComplexMap", "T230-DB", coefficient="Q")),
         p("DBConnesMixedComparison", "T230-DB", coefficient="Q"),
         "open-mixed-chain-map", "theory247-db-formality.md", "proposal-only",
         (), ("degree-one-source-and-chain-map-unconstructed",),
         "degree-zero-only-map-conflicts-with-B-of-double-product"),
)


RELATIVE_GUARDS = ("relative-coefficient-identities-finite",
                   "relative-H-character-check-finite")

CHARTS = (
    Chart("relative-graph-join", p("SelectedRelativeChowCycle", FAMILY, branch=COVER),
          ("relative-fold", "reciprocal", "H-action", "split-pencil", "Ran-operation"),
          RELATIVE_GUARDS, "restricted split-pencil preview; all geometric proof guards remain debt"),
    Chart("relative-decomposable-regulator",
          p("DecomposableCH3OneRegulator", FAMILY, branch=COVER),
          ("relative-fold", "reciprocal", "H-action", "split-pencil",
           "Ran-operation", "KLM-regulator"), RELATIVE_GUARDS,
          "degree-correct but decomposable same-family regulator preview"),
    Chart("nonline-rational-span", p("NonlineRationalSpan48", SURFACE),
          ("surface-census", "nonline-curve", "surface-pairing"), (),
          "rational graph-transfer recipe, not integral Smith saturation"),
    Chart("integral-Smith-hole", p("IntegralSurfaceSaturation", SURFACE, coefficient="Z"),
          ("surface-census", "nonline-curve", "surface-pairing"), (),
          "integral intersection matrix and certified lattice absent"),
    Chart("semistable-ray-Chow-hole",
          p("RayExceptionalChowComparison", COLLISION, branch=DECK),
          ("relative-fold", "reciprocal", "H-action", "split-pencil", "Ran-operation",
           "ray-packet", "exceptional-packet"), RELATIVE_GUARDS,
          "different family plus two deck-equivariant maps missing"),
    Chart("DB-degree-one-hole", p("DBConnesMixedComparison", "T230-DB"),
          ("DB-double",), (), "degree-one companion and mixed chain map missing"),
)


def typed_chart(chart, seeds=SEEDS):
    executor = Constructor([seeds[x] for x in chart.seed_ids], RULES,
                           chart.certified_guards)
    rows = executor.solve(chart.target)
    return {
        "name": chart.name, "description": chart.description,
        "target": sort_of(chart.target),
        "visible_seeds": list(chart.seed_ids),
        "candidate_count": len(rows),
        "syntactic_no_hole_count": sum(not row["holes"] for row in rows),
        "fully_discharged_count": sum(not row["holes"] and not row["debt"] for row in rows),
        "useful_partial_count": sum(bool(row["holes"]) for row in rows),
        "routes": [{"rules": [s["rule"] for s in row["steps"]],
                    "sources": sorted({s.id for s in row["leaves"]}),
                    "missing_sorts": sorted({sort_of(h["expected"]) for h in row["holes"]}),
                    "guard_debt": sorted(set(row["debt"])),
                    "residuals": sorted(set(row["residuals"])),
                    "authority": "typed preview plan; no geometric certification"}
                   for row in rows],
        "hard_rejections": executor.rejections[:16],
        "bounds": {"depth": 8, "holes": 3, "retained_routes": 24,
                   "constructor_calls": executor.calls},
    }


def manual_adjudication():
    """Explicitly advisory; source/finite checks are cited, not promoted."""
    return [
        {"candidate": "fixed-Fermat residual join", "origin": "retrieved-existing-atlas",
         "authority": "Theory247 receiver-local proof and exact finite audit",
         "decision": "already present; no Theory248 discovery"},
        {"candidate": "relative quotient graph plus H-projector plus Ran join",
         "origin": "new-conditioned-preview-composition",
         "authority": "candidate pending skeptical receiver-local review",
         "decision": "retain selected split-pencil and etale-cover guards; typed plan is not proof"},
        {"candidate": "constant-unit CH3(X_t,1) regulator",
         "origin": "new-conditioned-preview-plus-existing-KLM-target",
         "authority": "candidate dependent on relative cycle; source-scoped product rule",
         "decision": "degree-correct decomposable calibration; zero collision boundary"},
        {"candidate": "nonline Fermat-surface divisor recipes",
         "origin": "new-conditioned-preview-graph-transfer",
         "authority": "finite character census plus candidate geometric pairing",
         "decision": "rational span only pending skeptic; no integral Smith index"},
        {"candidate": "semistable ray-to-exceptional Chow comparison",
         "origin": "retrieved-open-atlas-plus-new-relative-preview",
         "authority": "open native maps; rational source targets only",
         "decision": "different family; same-family, deck, orientation, Tate and weight maps absent"},
        {"candidate": "DB degree-one Connes mixed comparison",
         "origin": "retrieved-open-atlas-plus-source-adjacency",
         "authority": "open native mixed-complex chain map",
         "decision": "degree-zero-only candidate fails B-compatibility; degree-one companion absent"},
        {"candidate": "graph-to-surface receiver relaxation",
         "origin": "new-search-adapter-hypothesis",
         "authority": "retrieval witness only, not a native adapter",
         "decision": "candidate transfer needs degree-eight pairing proof; never promote via axis relaxation"},
    ]


def build(write=False):
    relative = load("theory248-relative.json")
    nonline = load("theory248-nonline.json")
    assert valid_digest(relative) and valid_digest(nonline)
    assert relative["failures"] == nonline["failures"] == 0
    # Run the blind driver first. No Theory248 overlay or adapter is visible.
    blind = atlas_arm("blind-frozen-T247", (), BLIND_QUERIES)
    conditioned_overlay = RELATIVE_OVERLAY + NONLINE_OVERLAY + HOLE_OVERLAY
    conditioned = atlas_arm("candidate-conditioned", conditioned_overlay,
                            CONDITIONED_QUERIES, ADAPTERS)
    charts = {chart.name: typed_chart(chart) for chart in CHARTS}
    blind_relative = typed_chart(replace(CHARTS[0], seed_ids=("fixed-residual",)))
    blind_nonline = typed_chart(replace(CHARTS[2], seed_ids=("surface-census",)))

    wrong_branch = dict(SEEDS)
    wrong_branch["reciprocal"] = replace(SEEDS["reciprocal"],
        term=p("ReciprocalGraph", "D_t-to-D_minus_t", branch="uncovered-t"),
        authority="hostile-wrong-branch")
    wrong_object = dict(SEEDS)
    wrong_object["split-pencil"] = replace(SEEDS["split-pencil"],
        term=p("SmoothSplitPencil", "general-nonsplit-X", branch=COVER),
        authority="hostile-wrong-object")
    line_only = dict(SEEDS)
    line_only["nonline-curve"] = replace(SEEDS["nonline-curve"],
        term=p("ExplicitNonlineCurve", SURFACE, realization="line-only"),
        authority="hostile-line-only")
    db_zero = dict(SEEDS)
    db_zero["degree-one-zero"] = Seed("degree-one-zero",
        p("DegreeOneDBSourceCompanion", "T230-DB", realization="degree-zero-only"),
        "hostile-fixture", "hostile-degree-zero")
    db_hostile_chart = replace(CHARTS[5], seed_ids=("DB-double", "degree-one-zero"))
    hostiles = {
        "wrong_relative_branch": typed_chart(CHARTS[0], wrong_branch),
        "wrong_ambient_object": typed_chart(CHARTS[0], wrong_object),
        "line_only_as_nonline": typed_chart(CHARTS[2], line_only),
        "degree_zero_only_DB": typed_chart(db_hostile_chart, db_zero),
    }
    surface_rows = {q["query"]: q for q in conditioned["queries"]}
    strict = surface_rows["surface-transfer-strict"]
    relaxed = surface_rows["surface-transfer-one-axis-relaxed"]
    checks = {
        "frozen_T247_atlas": load(PARENT_ATLAS)["target_semantic_digest"] == ATLAS_DIGEST,
        "frozen_T247_grammar": load(PARENT_GRAMMAR)["target_digest"] == GRAMMAR_DIGEST,
        "both_arms_common_V3": blind["driver"] == conditioned["driver"] == "common-atlas-search/v3",
        "blind_overlay_empty": blind["overlay_digest"] == digest([]),
        "parent_payload_content_addresses": all(
            p["payload_digest"] == p["actual_digest"]
            for arm in (blind, conditioned) for p in arm["loaded_parent_payloads"].values()),
        "finite_previews_have_no_failures": relative["failures"] == nonline["failures"] == 0,
        "relative_preview_no_hole_but_debt": charts["relative-graph-join"]["syntactic_no_hole_count"] > 0
            and charts["relative-graph-join"]["fully_discharged_count"] == 0,
        "nonline_preview_no_hole_but_debt": charts["nonline-rational-span"]["syntactic_no_hole_count"] > 0
            and charts["nonline-rational-span"]["fully_discharged_count"] == 0,
        "blind_relative_holes": blind_relative["fully_discharged_count"] == 0,
        "blind_nonline_holes": blind_nonline["useful_partial_count"] > 0,
        "Smith_integral_holes": any(
            {"IntegralIntersectionMatrix", "CertifiedIntegralHodgeLattice"}
            <= set(route["missing_sorts"])
            for route in charts["integral-Smith-hole"]["routes"]),
        "semistable_native_holes": any(
            {"SameFamilyCollisionIdentification", "DeckEquivariantRayMap",
             "WeightSurvivalMap"} <= set(route["missing_sorts"])
            for route in charts["semistable-ray-Chow-hole"]["routes"]),
        "DB_degree_one_holes": any(
            {"DegreeOneDBSourceCompanion", "KoszulSignedMixedComplexMap"}
            <= set(route["missing_sorts"])
            for route in charts["DB-degree-one-hole"]["routes"]),
        "wrong_branch_type_rejected": bool(hostiles["wrong_relative_branch"]["hard_rejections"])
            and hostiles["wrong_relative_branch"]["syntactic_no_hole_count"] == 0,
        "wrong_object_type_rejected": bool(hostiles["wrong_ambient_object"]["hard_rejections"])
            and hostiles["wrong_ambient_object"]["syntactic_no_hole_count"] == 0,
        "line_only_type_rejected": bool(hostiles["line_only_as_nonline"]["hard_rejections"])
            and hostiles["line_only_as_nonline"]["syntactic_no_hole_count"] == 0,
        "degree_zero_DB_type_rejected": bool(hostiles["degree_zero_only_DB"]["hard_rejections"])
            and hostiles["degree_zero_only_DB"]["syntactic_no_hole_count"] == 0,
        "relaxation_candidate_witness_only": bool(relaxed["adapter_relaxed_routes"])
            and not strict["adapter_relaxed_routes"],
        "zero_automatic_promotions": blind["automatic_promotions"] == conditioned["automatic_promotions"] == 0,
    }
    if not all(checks.values()):
        raise AssertionError([k for k, ok in checks.items() if not ok])
    receipt = seal({
        "schema": "Theory248-driven-common-atlas-V3-candidate-v1",
        "baseline_commit": BASELINE_COMMIT,
        "parent_atlas": PARENT_ATLAS, "parent_atlas_sha256": file_digest(PARENT_ATLAS),
        "parent_atlas_semantic_digest": ATLAS_DIGEST,
        "parent_grammar": PARENT_GRAMMAR, "parent_grammar_sha256": file_digest(PARENT_GRAMMAR),
        "parent_grammar_target_digest": GRAMMAR_DIGEST,
        "benchmark_manifest_sha256": file_digest("benchmark-clients/manifest-v25.json"),
        "benchmark_manifest_digest": load("benchmark-clients/manifest-v25.json")["digest"],
        "coordinate_digest": load("theory247-coordinate-delta.json")["digest"],
        "relative_preview_digest": relative["digest"], "nonline_preview_digest": nonline["digest"],
        "relative_note_sha256": file_digest("theory248-relative.md"),
        "nonline_note_sha256": file_digest("theory248-nonline.md"),
        "corpus_note_sha256": file_digest("theory248-corpus-semistable-agent.md"),
        "arms": {"blind": blind, "conditioned": conditioned},
        "typed_candidate_rule_registry_digest": digest([
            {"name": rule.name, "shape": rule.shape, "hard_guards": rule.hard_guards,
             "guard_debt": rule.guard_debt, "residual": rule.residual}
            for rule in RULES]),
        "charts": charts,
        "abductive_comparison": {
            "blind_relative": blind_relative, "conditioned_relative": charts["relative-graph-join"],
            "blind_nonline": blind_nonline, "conditioned_nonline": charts["nonline-rational-span"],
            "meaning": "new candidate seeds reduce latent slots; they do not discharge proof debt",
        },
        "hostiles": hostiles,
        "manual_adjudication": manual_adjudication(),
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": 0, "manual_adjudication_required": True,
        "automatic_promotions": 0,
        "bounded_no_path_scope": {
            "atlas": PARENT_ATLAS, "grammar": PARENT_GRAMMAR,
            "visible_slices": ["blind", "candidate-conditioned"],
            "constructor_depth": 8, "maximum_latent_holes": 3,
            "retained_typed_routes": 24, "atlas_hops": 1,
            "beam_width": 10, "relaxed_axes": 1,
            "reopen_with": ["skeptically reconstructed relative family proof",
                            "same-family collision identification",
                            "deck-equivariant ray and weight-survival maps",
                            "degree-one DB source companion and signed mixed map",
                            "integral surface lattice and intersection matrix"],
        },
    })
    if write:
        write_json(ROOT / "theory248-search.json", receipt)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print({"checks": result["check_count"], "passed": result["passed"],
           "charts": {key: (row["syntactic_no_hole_count"], row["useful_partial_count"])
                      for key, row in result["charts"].items()},
           "blind": len(result["arms"]["blind"]["queries"]),
           "conditioned": len(result["arms"]["conditioned"]["queries"])})
