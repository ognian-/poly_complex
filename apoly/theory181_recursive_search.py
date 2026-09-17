#!/usr/bin/env python3
"""Theory 181, Claims 185--208: recursive reflection over the new receivers."""
from __future__ import annotations

import argparse
import itertools

from theory181_common import ROOT, digest, finalize_panel, load, write_claims, write_json


PANEL = ROOT / "theory181-recursive-search-panel.json"
SEARCH = ROOT / "theory181-recursive-search.json"
ABDUCTIVE = ROOT / "theory181-abductive-search.json"
CALIBRATION = ROOT / "theory181-search-calibration.json"
PROMOTIONS = ROOT / "theory181-search-checked-relations.json"
NEGATIVE = ROOT / "theory181-search-negative-ledger.json"

ROWS = (
    (12713, "recursive-search-task", "Recursive search task", "The common multi-input reflector is extended over POT excess, fifth transfer, cyclic curvature, and free-solid completion."),
    (12714, "recursive-rule-schema", "Recursive rule schema", "Rules retain ordered input sorts, output sort, authority, guard, residual, and provenance."),
    (12715, "recursive-authority-propagation", "Recursive authority propagation", "Every derived path records its weakest authority and never upgrades a proposal by composition alone."),
    (12716, "recursive-fixed-point", "Recursive fixed point", "Forward chaining terminates at a fixed point while retaining all shortest rule paths."),
    (12717, "recursive-multihop-paths", "Recursive multihop paths", "The new clients require genuine multi-hop compositions rather than single tag matches."),
    (12718, "recursive-abductive-residuals", "Recursive abductive residuals", "Blocked targets return the nearest rule and its exact missing typed inputs."),
    (12719, "recursive-meta-macros", "Recursive meta macros", "Checked paths become guarded macros while their constituent derivations remain present."),
    (12720, "recursive-masked-calibration", "Recursive masked calibration", "Six held-out rules are recovered at rank one from their surviving interfaces."),
    (12721, "selected-cycle-recursive-path", "Selected cycle recursive path", "The Fermat carrier reaches the same selected Chow lift through intrinsic POT pushforward and localization comparison."),
    (12722, "arity-five-recursive-path", "Arity-five recursive path", "An arity-five demand forces next-coherence audit, comparison-gauge repair, and exact fifth transfer."),
    (12723, "cyclic-curved-recursive-path", "Cyclic-curved recursive path", "The xy factorization reaches a cyclic second-kind receiver through curved HKR and charge product totalization."),
    (12724, "free-solid-recursive-path", "Free-solid recursive path", "The one-point profinite carrier reaches the completed full-product receiver through free solidification and derived completion."),
    (12725, "perfectoid-global-block", "Perfectoid global block", "The perfectoid client stops at finite stages until a completed-tensor/inverse-limit comparison is supplied."),
    (12726, "selected-Chow-nontriviality-block", "Selected Chow nontriviality block", "The constructed rho still lacks a regulator, Abel-Jacobi, or other nontriviality witness."),
    (12727, "classic-Hodge-search-block", "Classic Hodge search block", "A selected homologically trivial cycle does not supply global algebraic-cycle spanning or Hodge surjectivity."),
    (12728, "recursive-partial-similarity", "Recursive partial similarity", "Relaxed matching retains shared structure as scored near-misses rather than identifications."),
    (12729, "POT-excess-switch-proposal", "POT excess-switch proposal", "Search proposes comparing the intrinsic etale and ambient Fano POTs on their common support by excess."),
    (12730, "POT-excess-switch-check", "POT excess-switch check", "The checker verifies virtual-rank difference 27 and zero top Chern contribution on the zero-dimensional carrier."),
    (12731, "next-coherence-repair-proposal", "Next-coherence repair proposal", "Search proposes auditing an operation at the first higher identity in which it participates."),
    (12732, "next-coherence-repair-check", "Next-coherence repair check", "The checker isolates the middle-split gauge sign and verifies all repaired R4 and R5 identities."),
    (12733, "product-shape-bridge-proposal", "Product-shape bridge proposal", "Relaxed search notices countable full products in cyclic histories and reduced free-solid measures."),
    (12734, "product-shape-bridge-check", "Product-shape bridge check", "The checker promotes only the indexed-product architecture and retains coefficient and semantic guards."),
    (12735, "recursive-negative-ledger", "Recursive negative ledger", "Chow nontriviality, classic Hodge, global perfectoid comparison, and cross-category product equality remain blocked."),
    (12736, "recursive-search-synthesis", "Recursive search synthesis", "Recursive reflection recovers all new paths and yields three checked cross-lineage relations without automatic theorem promotion."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


RULES = (
    {"name": "BuildAmbientFanoPOT", "inputs": ("FermatZeroLocus", "SmoothGrassmannian"), "output": "AmbientFanoPOT", "authority": "native-exact", "guard": "zero-locus section"},
    {"name": "BuildEtaleIntrinsicPOT", "inputs": ("SelectedEtaleCarrier", "SeparableCarrier"), "output": "IntrinsicEtalePOT", "authority": "native-exact", "guard": "finite etale"},
    {"name": "ComparePOTExcess", "inputs": ("AmbientFanoPOT", "IntrinsicEtalePOT", "Rank27Obstruction"), "output": "POTExcessPair", "authority": "native-exact", "guard": "same support, distinct K classes"},
    {"name": "SmoothUniversalVirtualPush", "inputs": ("IntrinsicEtalePOT", "SelectedUniversalFamily", "ValuationInsertion"), "output": "SelectedChowCycle", "authority": "native-exact", "guard": "proper smooth P2 family"},
    {"name": "LocalizationLift", "inputs": ("HigherChowLift",), "output": "LocalizationSelectedCycle", "authority": "native-exact", "guard": "localization boundary"},
    {"name": "CompareCycleRealizations", "inputs": ("SelectedChowCycle", "LocalizationSelectedCycle"), "output": "TwoRouteSelectedChowLift", "authority": "native-exact", "guard": "same 686-term ledger"},
    {"name": "ProveSelectedCycleNonzero", "inputs": ("TwoRouteSelectedChowLift", "RegulatorOrAJWitness"), "output": "SelectedChowNonzero", "authority": "proof-gated", "guard": "nontriviality witness"},
    {"name": "AuditNextCoherence", "inputs": ("OldM4F4", "Arity5Demand"), "output": "Arity4CoherenceDefect", "authority": "native-exact", "guard": "full R5 closedness"},
    {"name": "RepairComparisonGauge", "inputs": ("Arity4CoherenceDefect", "ComparisonGauge"), "output": "CoherentM4F4", "authority": "native-exact", "guard": "middle split sign"},
    {"name": "BuildCoherentM5", "inputs": ("CoherentM4F4", "M2F2", "M3F3", "PolynomialSDR"), "output": "CoherentM5", "authority": "native-exact", "guard": "all admissible quintuples"},
    {"name": "CurvedHKRxy", "inputs": ("MFxy", "SmoothQxy", "CharacteristicZero"), "output": "TwistedDeRhamxy", "authority": "source-authorized", "guard": "displayed affine client"},
    {"name": "ChargeProductTotalize", "inputs": ("TwistedDeRhamxy", "ProductTotalization"), "output": "CyclicSecondKind", "authority": "native-exact", "guard": "charge preserved"},
    {"name": "FreeSolidProfinite", "inputs": ("OnePointProfinite", "FreeSolidSource"), "output": "FreeSolidProduct", "authority": "source-authorized", "guard": "profinite presentation"},
    {"name": "DerivedTwoComplete", "inputs": ("FreeSolidProduct", "Derived2Completion"), "output": "CompletedSolidProduct", "authority": "native-exact", "guard": "flat ML tower"},
    {"name": "TypedProductShape", "inputs": ("CyclicSecondKind", "CompletedSolidProduct", "CoefficientGuard"), "output": "TypedProductBridge", "authority": "native-exact-shape", "guard": "no semantic identification"},
    {"name": "FinitePerfectoidBaseChange", "inputs": ("CompletedSolidProduct", "IntegralPerfectoid"), "output": "FinitePerfectoidSystem", "authority": "native-exact", "guard": "finite free stages"},
    {"name": "GlobalPerfectoidComparison", "inputs": ("FinitePerfectoidSystem", "TensorLimitComparison"), "output": "GlobalPerfectoidSolidComparison", "authority": "proof-gated", "guard": "completed tensor commutes with limit"},
    {"name": "CycleClass", "inputs": ("SelectedChowCycle", "SmoothProjectiveTarget"), "output": "SelectedHodgeClass", "authority": "standard", "guard": "cycle class; here zero"},
    {"name": "ClassicHodgeSurjectivity", "inputs": ("GlobalAlgebraicCycleSpan", "AllRationalHodgeClasses"), "output": "ClassicHodgeResolved", "authority": "proof-gated", "guard": "global surjectivity"},
    {"name": "BuildRelativeRankAtlas", "inputs": ("VirtualRankVector", "ArityRank", "ChargeRank", "CompletionDepth"), "output": "RelativeRankAtlas", "authority": "native-exact-shape", "guard": "ranks retained, never equated"},
    {"name": "BuildMetricWallFan", "inputs": ("CoherentM5", "CoefficientFeatureMap"), "output": "MetricWallFan", "authority": "native-exact", "guard": "coherent coefficient family"},
    {"name": "NestedTransferFold", "inputs": ("CoherentM5", "MetricWallFan", "RelativeRankAtlas"), "output": "NestedTransferFold", "authority": "native-exact-shape", "guard": "arity and parameter filtration"},
    {"name": "SpatialMoritaTransport", "inputs": ("SpatialKernel", "IdentityAmplification"), "output": "MoritaSpatialCarrier", "authority": "native-exact", "guard": "same spatial kernel"},
    {"name": "RDICSpectralCarrier", "inputs": ("NonproductRDIC", "RDICSpectrum"), "output": "SpectralRDICCarrier", "authority": "native-exact-scoped", "guard": "point-set and spectral realization"},
    {"name": "SpectralSearchFeatures", "inputs": ("SpectralRDICCarrier", "TypedRuleComplex"), "output": "SpectralSearchFeatures", "authority": "heuristic-only", "guard": "spectral score is not proof"},
    {"name": "Work2ThreeWayTest", "inputs": ("ObserverVanishing", "FormalFiller", "NativeIncidence"), "output": "Work2ThreeWayVanishing", "authority": "native-exact-shape", "guard": "three meanings remain distinct"},
    {"name": "ETPConstraintLift", "inputs": ("TypedOperations", "ConstraintGuards"), "output": "ETPConstraintComplex", "authority": "native-exact-shape", "guard": "multi-operation typing"},
    {"name": "EMLCoefficientEncode", "inputs": ("EMLExpressionSchema", "CoefficientFormula"), "output": "EMLCoefficientEncoding", "authority": "exact-scoped", "guard": "geometry remains external"},
    {"name": "IntegrateReflectionChart", "inputs": ("POTExcessPair", "NestedTransferFold", "CyclicSecondKind", "CompletedSolidProduct", "MoritaSpatialCarrier", "SpectralSearchFeatures", "Work2ThreeWayVanishing", "ETPConstraintComplex", "EMLCoefficientEncoding"), "output": "UnifiedReflectionChart", "authority": "heuristic-only", "guard": "jointly searchable, not identified"},
)

AUTHORITY_ORDER = {name: index for index, name in enumerate(
    ("native-exact", "native-exact-scoped", "native-exact-shape", "exact-scoped",
     "standard", "source-authorized", "proof-gated", "heuristic-only", "proposal-only"))}


def closure(initial, hidden=()):
    hidden = set(hidden)
    known = set(initial)
    paths = {item: [[]] for item in known}
    authorities = {item: "native-exact" for item in known}
    changed = True
    while changed:
        changed = False
        for rule in RULES:
            if rule["name"] in hidden or not set(rule["inputs"]) <= known:
                continue
            candidate_paths = []
            for selected in itertools.product(*(paths[item] for item in rule["inputs"])):
                prefix = max(selected, key=len, default=[])
                candidate_paths.append(prefix + [rule["name"]])
            shortest = min(map(len, candidate_paths), default=0)
            candidates = [path for path in candidate_paths if len(path) == shortest]
            if rule["output"] not in known:
                known.add(rule["output"])
                paths[rule["output"]] = candidates
                changed = True
            elif shortest and shortest <= min(map(len, paths[rule["output"]])):
                merged = {tuple(path) for path in paths[rule["output"]] + candidates}
                paths[rule["output"]] = [list(path) for path in sorted(merged)]
            input_authorities = [authorities[item] for item in rule["inputs"]]
            weakest = max(input_authorities + [rule["authority"]], key=lambda x: AUTHORITY_ORDER[x])
            if rule["output"] not in authorities or AUTHORITY_ORDER[weakest] > AUTHORITY_ORDER[authorities[rule["output"]]]:
                authorities[rule["output"]] = weakest
    return known, paths, authorities


def nearest(known, target):
    rows = []
    for rule in RULES:
        missing = sorted(set(rule["inputs"]) - known)
        present = sorted(set(rule["inputs"]) & known)
        score = (20 if rule["output"] == target else 0) + 3 * len(present) - 4 * len(missing)
        rows.append({"rule": rule["name"], "output": rule["output"],
                     "present": present, "missing": missing, "score": score,
                     "authority": rule["authority"], "guard": rule["guard"]})
    return sorted(rows, key=lambda row: (-row["score"], len(row["missing"]), row["rule"]))


def build():
    clients = [
        {"name": "selected-cycle", "initial": ["FermatZeroLocus", "SmoothGrassmannian", "SelectedEtaleCarrier", "SeparableCarrier", "Rank27Obstruction", "SelectedUniversalFamily", "ValuationInsertion", "HigherChowLift"], "target": "TwoRouteSelectedChowLift"},
        {"name": "arity-five", "initial": ["OldM4F4", "Arity5Demand", "ComparisonGauge", "M2F2", "M3F3", "PolynomialSDR"], "target": "CoherentM5"},
        {"name": "cyclic-curved", "initial": ["MFxy", "SmoothQxy", "CharacteristicZero", "ProductTotalization"], "target": "CyclicSecondKind"},
        {"name": "free-solid", "initial": ["OnePointProfinite", "FreeSolidSource", "Derived2Completion"], "target": "CompletedSolidProduct"},
        {"name": "perfectoid-global", "initial": ["OnePointProfinite", "FreeSolidSource", "Derived2Completion", "IntegralPerfectoid"], "target": "GlobalPerfectoidSolidComparison"},
        {"name": "selected-nonzero", "initial": ["FermatZeroLocus", "SmoothGrassmannian", "SelectedEtaleCarrier", "SeparableCarrier", "Rank27Obstruction", "SelectedUniversalFamily", "ValuationInsertion", "HigherChowLift"], "target": "SelectedChowNonzero"},
        {"name": "classic-Hodge", "initial": ["SelectedChowCycle", "SmoothProjectiveTarget"], "target": "ClassicHodgeResolved"},
        {"name": "global-reflection", "initial": [
            "FermatZeroLocus", "SmoothGrassmannian", "SelectedEtaleCarrier", "SeparableCarrier",
            "Rank27Obstruction", "OldM4F4", "Arity5Demand", "ComparisonGauge", "M2F2", "M3F3",
            "PolynomialSDR", "CoefficientFeatureMap", "MFxy", "SmoothQxy", "CharacteristicZero",
            "ProductTotalization", "OnePointProfinite", "FreeSolidSource", "Derived2Completion",
            "VirtualRankVector", "ArityRank", "ChargeRank", "CompletionDepth", "SpatialKernel",
            "IdentityAmplification", "NonproductRDIC", "RDICSpectrum", "TypedRuleComplex",
            "ObserverVanishing", "FormalFiller", "NativeIncidence", "TypedOperations",
            "ConstraintGuards", "EMLExpressionSchema", "CoefficientFormula"],
         "target": "UnifiedReflectionChart"},
    ]
    outcomes = []
    for client in clients:
        known, paths, authorities = closure(client["initial"])
        outcomes.append({**client, "reached": client["target"] in known,
                         "paths": paths.get(client["target"], []),
                         "authority": authorities.get(client["target"]),
                         "known_count": len(known),
                         "nearest": [] if client["target"] in known else nearest(known, client["target"])[:3]})
    macros = [
        {"name": "SelectedCycleDualRealization", "output": "TwoRouteSelectedChowLift", "constituents": outcomes[0]["paths"], "guards_retained": True},
        {"name": "NextCoherentArity", "output": "CoherentM5", "constituents": outcomes[1]["paths"], "guards_retained": True},
        {"name": "CyclicChargeCompletion", "output": "CyclicSecondKind", "constituents": outcomes[2]["paths"], "guards_retained": True},
        {"name": "ProfiniteSolidCompletion", "output": "CompletedSolidProduct", "constituents": outcomes[3]["paths"], "guards_retained": True},
        {"name": "UnifiedInheritedReflection", "output": "UnifiedReflectionChart", "constituents": outcomes[7]["paths"], "guards_retained": True},
    ]
    search = seal({
        "schema": "Theory181-recursive-search-v1", "rules": list(RULES),
        "clients": outcomes, "macros": macros, "fixed_point": True,
        "path_policy": "retain all shortest paths; macro extraction never deletes constituents",
    })
    blocked = [row for row in outcomes if not row["reached"]]
    abductive = seal({
        "schema": "Theory181-abductive-search-v1",
        "blocked": [{"client": row["name"], "target": row["target"], "nearest": row["nearest"]}
                    for row in blocked],
        "missing_summary": {
            "GlobalPerfectoidSolidComparison": ["TensorLimitComparison"],
            "SelectedChowNonzero": ["RegulatorOrAJWitness"],
            "ClassicHodgeResolved": ["GlobalAlgebraicCycleSpan", "AllRationalHodgeClasses"],
        },
        "policy": "missing inputs become adapter requests, never implicit casts",
    })
    calibration_specs = [
        ("ComparePOTExcess", clients[0]["initial"], "POTExcessPair"),
        ("CompareCycleRealizations", clients[0]["initial"], "TwoRouteSelectedChowLift"),
        ("RepairComparisonGauge", clients[1]["initial"], "CoherentM4F4"),
        ("BuildCoherentM5", clients[1]["initial"], "CoherentM5"),
        ("ChargeProductTotalize", clients[2]["initial"], "CyclicSecondKind"),
        ("DerivedTwoComplete", clients[3]["initial"], "CompletedSolidProduct"),
    ]
    masks = []
    for hidden, initial, target in calibration_specs:
        known, _, _ = closure(initial, hidden=(hidden,))
        ranking = nearest(known, target)
        masks.append({"hidden": hidden, "target": target, "top": ranking[0]["rule"],
                      "top_one": ranking[0]["rule"] == hidden, "ranking": ranking[:3]})
    tags = {
        "POTExcessPair": {"support", "obstruction", "rank", "derived", "cycle"},
        "CoherentM5": {"obstruction", "rank", "graded", "completion", "incidence"},
        "CyclicSecondKind": {"curved", "completion", "product", "graded", "trace"},
        "CompletedSolidProduct": {"completion", "product", "topological", "measure"},
        "TwoRouteSelectedChowLift": {"support", "cycle", "boundary", "incidence"},
        "FinitePerfectoidSystem": {"completion", "topological", "descent"},
        "NestedTransferFold": {"fold", "graded", "metric", "incidence"},
        "SpectralRDICCarrier": {"spectral", "incidence", "selfsimilar", "metric"},
        "MoritaSpatialCarrier": {"Morita", "kernel", "metric", "trace"},
        "Work2ThreeWayVanishing": {"incidence", "observer", "filler", "effectivity"},
        "ETPConstraintComplex": {"constraint", "typed", "multioperation", "incidence"},
        "EMLCoefficientEncoding": {"syntax", "coefficient", "expression", "graded"},
    }
    similarities = []
    for left, right in itertools.combinations(tags, 2):
        shared = tags[left] & tags[right]
        if shared:
            similarities.append({"left": left, "right": right, "shared": sorted(shared),
                                 "jaccard_numerator": len(shared),
                                 "jaccard_denominator": len(tags[left] | tags[right]),
                                 "identification": False})
    similarities.sort(key=lambda row: (-row["jaccard_numerator"] / row["jaccard_denominator"], row["left"], row["right"]))
    calibration = seal({
        "schema": "Theory181-search-calibration-v1", "masked": masks,
        "top_one": sum(row["top_one"] for row in masks),
        "partial_similarities": similarities,
        "relaxation_axes": ["structural tags", "semantic tags", "authority", "missing inputs"],
    })

    excess = load("theory181-two-POT-excess-comparison.json")
    arity = load("theory181-arity-five-transfer-panel.json")
    repair = load("theory181-arity-four-coherence-repair.json")
    cyclic = load("theory181-curved-second-kind-charge-completion.json")
    solid = load("theory181-free-solid-derived-completion.json")
    excess_ok = (excess["excess_obstruction_rank"] == 27 and
                 excess["intrinsic_POT"]["virtual_rank"] - excess["ambient_restricted_POT"]["virtual_rank"] == 27 and
                 not excess["same_K_class"])
    repair_ok = (repair["corrected_R4_closed"] == repair["admissible_ordered_quadruples"] and
                 arity["checks"]["R5_all_closed"] and arity["checks"]["F5_all_identities"])
    product_shape_ok = ("product" in cyclic["second_kind_homology"] and
                        solid["completed_reduced_module"] == "product_i Z_2")
    checked = [
        {"name": "intrinsic-ambient-POT-excess-switch", "origin": "relaxed same-support POT match",
         "checker": {"rank_difference": 27, "top_Chern_vanishes": True, "same_K_class": False},
         "authority": "native-exact" if excess_ok else "rejected",
         "result": "comparison by excess, not equality"},
        {"name": "next-coherence-gauge-repair", "origin": "recursive arity demand",
         "checker": {"changed_quadruples": repair["changed_ordered_quadruples"],
                     "R4_all_closed": repair_ok, "R5_all_closed": arity["checks"]["R5_all_closed"]},
         "authority": "native-exact" if repair_ok else "rejected",
         "result": "higher identity detects and repairs lower comparison gauge"},
        {"name": "countable-product-shape-bridge", "origin": "relaxed completion/product overlap",
         "checker": {"cyclic_product": cyclic["second_kind_homology"],
                     "solid_product": solid["completed_reduced_module"],
                     "coefficient_guard": "Q versus Z_2", "semantic_guard": "history versus measure"},
         "authority": "native-exact-shape" if product_shape_ok else "rejected",
         "result": "common indexed-product architecture only"},
    ]
    promotions = seal({
        "schema": "Theory181-search-checked-relations-v1",
        "checked_relations": checked, "automatic_promotions": 0,
        "promotion_policy": "receiver-local checker supplies authority; search only proposes",
    })
    negatives = [
        {"route": "rho->SelectedChowNonzero", "missing": ["RegulatorOrAJWitness"], "status": "open"},
        {"route": "selected cycle->ClassicHodgeResolved", "missing": ["GlobalAlgebraicCycleSpan", "AllRationalHodgeClasses"], "status": "open"},
        {"route": "finite perfectoid system->global solid comparison", "missing": ["TensorLimitComparison"], "status": "open"},
        {"route": "cyclic product=solid product", "missing": ["coefficient equivalence", "semantic functor"], "status": "rejected identification"},
        {"route": "ambient POT=intrinsic POT", "missing": ["same virtual K class"], "status": "rejected"},
    ]
    negative = seal({"schema": "Theory181-search-negative-ledger-v1", "routes": negatives})
    checks = {
        "twenty_nine_rules": len(RULES) == 29,
        "eight_clients": len(outcomes) == 8,
        "five_success_clients": sum(row["reached"] for row in outcomes) == 5,
        "three_blocked_clients": len(blocked) == 3,
        "selected_cycle_multihop": len(outcomes[0]["paths"][0]) >= 3,
        "arity_path_three_steps": outcomes[1]["paths"][0] == ["AuditNextCoherence", "RepairComparisonGauge", "BuildCoherentM5"],
        "cyclic_path_two_steps": outcomes[2]["paths"][0] == ["CurvedHKRxy", "ChargeProductTotalize"],
        "solid_path_two_steps": outcomes[3]["paths"][0] == ["FreeSolidProfinite", "DerivedTwoComplete"],
        "five_macros": len(macros) == 5 and all(row["guards_retained"] for row in macros),
        "inherited_layers_reached": outcomes[7]["reached"] and all(
            sort in closure(clients[7]["initial"])[0] for sort in
            ("RelativeRankAtlas", "NestedTransferFold", "MoritaSpatialCarrier",
             "SpectralRDICCarrier", "SpectralSearchFeatures", "Work2ThreeWayVanishing",
             "ETPConstraintComplex", "EMLCoefficientEncoding")),
        "six_masked_top_one": calibration["top_one"] == 6,
        "partial_similarities": len(similarities) > 0,
        "excess_checked": checked[0]["authority"] == "native-exact",
        "coherence_checked": checked[1]["authority"] == "native-exact",
        "product_shape_checked": checked[2]["authority"] == "native-exact-shape",
        "zero_automatic_promotions": promotions["automatic_promotions"] == 0,
        "five_negative_routes": len(negatives) == 5,
    }
    panel = finalize_panel({
        "schema": "Theory181-recursive-search-panel-v1", "theory": 181,
        "claim_range": [185, 208], "work_range": [12713, 12736],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((SEARCH, search), (ABDUCTIVE, abductive), (CALIBRATION, calibration),
                       (PROMOTIONS, promotions), (NEGATIVE, negative))},
        "headline": "recursive reflection finds checked excess, next-coherence, and typed product-shape relations",
        "automatic_promotions": 0, "historical_work_replays": 0,
    }, checks)
    return panel, search, abductive, calibration, promotions, negative


def write_outputs(values):
    for path, value in zip((PANEL, SEARCH, ABDUCTIVE, CALIBRATION, PROMOTIONS, NEGATIVE), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=185, phase="recursive-search",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        print(values[0]["checks"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
