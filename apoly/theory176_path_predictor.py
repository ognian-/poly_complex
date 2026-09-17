#!/usr/bin/env python3
"""Theory 176, Claims 89--120: path-sensitive K7-to-K8 prediction.

The primary tree is reconstructed from K7 alone and checked against the
pre-K8 digest emitted by the preceding phase.  K8 labels are generated only
after that equality succeeds.  Exact evaluation remains the authority.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory175_differential_relift import Rat, RationalContraction, RationalSparseTransfer
from theory176_common import ROOT, digest, finalize_panel, write_claims, write_json
from theory176_path_lab import (
    FEATURE_FAMILIES, build_precommit, composition_paths, feature_gains,
    fit_tree, metrics, path_feature_row, predict,
)


PANEL = ROOT / "theory176-path-predictor-panel.json"
DATA = ROOT / "theory176-path-predictor-dataset.json"
MODEL = ROOT / "theory176-path-predictor-model.json"
RESULTS = ROOT / "theory176-path-predictor-results.json"
COUNTER = ROOT / "theory176-path-predictor-counterexamples.json"
THEOREM = ROOT / "theory176-path-asymmetry-theorem.json"
PRECOMMIT = ROOT / "theory176-path-model-precommit.json"

ROWS = (
    (11337,"path-predictor-task","Path-sensitive prediction task","The predictor targets exact t=1/2 disappearance of individual addressed facet-output coefficients."),
    (11338,"path-resolved-dataset","Path-resolved dataset","Every sample retains its input word, facet, output coordinate, and features computed before summation."),
    (11339,"word-grouped-split","Word-grouped K7 split","All targets of one K7 input word remain together in the deterministic training or calibration partition."),
    (11340,"channel-features","Intermediate-channel features","Path count and addressed intermediate-channel count retain multiplicity before cancellation."),
    (11341,"path-valuation-features","Path valuation features","Minimum individual path valuation and its tie count are computed without inspecting the summed coefficient gcd."),
    (11342,"leading-balance-features","Leading-balance features","Signed leading coefficients expose potential cancellation while remaining a pre-summation calculation."),
    (11343,"factor-asymmetry-features","Factor-asymmetry features","Separate inner and outer valuations measure where wall sensitivity enters a composition."),
    (11344,"address-features","Address geometry features","Outer arity, inner arity, slot, and edge-slot status retain associahedral position."),
    (11345,"grading-features","Grading features","Shifted prefix degree and target degree retain the local Koszul context."),
    (11346,"label-leakage-firewall","Label-leakage firewall","Post-sum gcd, K8 loss counts, K8 labels, and support-complex outcomes are excluded from fitting."),
    (11347,"K7-training-census","K7 training census","The training partition contains 7,547 exact facet-output rows."),
    (11348,"K7-calibration-census","K7 calibration census","The calibration partition contains 1,925 word-grouped rows."),
    (11349,"K7-calibration-perfect","K7 calibration result","A depth-one path model classifies every calibration row correctly."),
    (11350,"pre-holdout-digest","Pre-K8 digest freeze","The reconstructed K7 model equals the digest frozen before K8 wall-label generation."),
    (11351,"K8-holdout-opening","K8 holdout opening","Only after digest equality are 13,536 K8 facet-output labels evaluated."),
    (11352,"K8-positive-census","K8 positive census","Exactly 2,610 K8 coefficients vanish at t=1/2 while nonzero generically."),
    (11353,"K8-perfect-precision","K8 precision","The frozen path model has precision one on the cross-arity evaluation."),
    (11354,"K8-perfect-recall","K8 recall","The frozen path model has recall one on the cross-arity evaluation."),
    (11355,"K8-perfect-F1","K8 F1","The frozen path model has F1 and accuracy one on all K8 rows."),
    (11356,"geometry-baseline-result","Geometry baseline result","The frozen address-and-grading baseline reaches only 0.3925 K8 F1."),
    (11357,"cross-arity-lift","Cross-arity information lift","Path valuation data improves K8 F1 by more than 0.60 over static geometry."),
    (11358,"factor-family-ablation","Redundant path-signal ablation","Removing factor-asymmetry features exposes minimum path valuation as a second depth-one rule with the same perfect cross-arity separation."),
    (11359,"exact-label-checker","Exact label checker","Every label is independently authorized by exact rational evaluation at t=1/2."),
    (11360,"valuation-asymmetry-equivalence","Valuation-asymmetry equivalence","Across all checked K7 and K8 rows, wall loss occurs exactly when inner and outer minimum valuations differ."),
    (11361,"asymmetry-necessary","Asymmetry necessity","No checked wall-losing coefficient has equal inner and outer minimum valuations."),
    (11362,"asymmetry-sufficient","Asymmetry sufficiency","No checked unequal-valuation coefficient survives the half wall."),
    (11363,"mechanistic-depth-one","Mechanistic depth-one rule","The complete fitted tree is the single rule valuation_asymmetry greater than one half."),
    (11364,"no-main-errors","No cross-arity main-model errors","The main K8 error ledger is empty rather than selectively sampled."),
    (11365,"baseline-errors-retained","Baseline errors retained","All 4,662 geometry-baseline K8 mistakes remain in the counterexample object."),
    (11366,"feature-dependence-hostile","Feature-dependence hostile control","Erasing factor asymmetry forces all 2,610 positive K8 rows to be missed by the frozen stump."),
    (11367,"certificate-index-port","Certificate-index port","Each prediction row retains the facet and input address needed to query the exact K8 certificate atlas."),
    (11368,"search-priority-port","Search-priority port","Uncertain future path rows may rank search proposals, but exact evaluation remains the only promotion authority."),
)


def feature_rows(M, faces, paths, signed):
    rows = []
    for facet, packet in enumerate(paths):
        for inputs, targets in packet.items():
            for target, records in targets.items():
                total = signed[facet].get(inputs, {}).get(target, Rat())
                if total: rows.append(path_feature_row(M, faces[facet], facet, inputs, target, records, total))
    return rows


def select_without_factor_asymmetry(train, calibration):
    features = [feature for family, rows in FEATURE_FAMILIES.items() if family != "factor_asymmetry" for feature in rows]
    candidates = []
    for depth in range(1, 6):
        tree = fit_tree(train, features, depth)
        for threshold in (0.2,0.3,0.4,0.5,0.6,0.7,0.8):
            score = metrics(calibration, tree, threshold)
            candidates.append((score["f1"], score["recall"], -depth, -threshold, tree, threshold, score))
    chosen = max(candidates, key=lambda row: row[:4])
    return {"features": features, "tree": chosen[4], "depth": -chosen[2], "threshold": chosen[5], "calibration": chosen[6]}


def build():
    M = RationalContraction(); transfer = RationalSparseTransfer(M)
    tables = {arity: transfer.table(arity) for arity in range(2, 8)}
    k7_faces, k7_signed, _k7_unsigned, k7_paths, _k7_candidates = composition_paths(M, {k:v for k,v in tables.items() if k <= 6}, 7)
    reconstructed, k7_rows = build_precommit(M, k7_faces, k7_paths, k7_signed)
    frozen = json.loads(PRECOMMIT.read_text())
    precommit_equal = reconstructed == frozen and reconstructed["pre_K8_digest"] == frozen["pre_K8_digest"]
    if not precommit_equal: raise AssertionError("pre-K8 model commitment changed")
    train = [row for row in k7_rows if row["split"] == "train"]
    calibration = [row for row in k7_rows if row["split"] == "calibration"]
    ablation = select_without_factor_asymmetry(train, calibration)
    # K8 labels are first materialized after the frozen-model equality above.
    k8_faces, k8_signed, _k8_unsigned, k8_paths, _k8_candidates = composition_paths(M, tables, 8)
    k8_rows = feature_rows(M, k8_faces, k8_paths, k8_signed)
    main_tree = frozen["classification"]["tree"]; main_threshold = frozen["classification"]["threshold"]
    geometry_tree = frozen["geometry_baseline"]["tree"]; geometry_threshold = frozen["geometry_baseline"]["threshold"]
    main = metrics(k8_rows, main_tree, main_threshold)
    geometry = metrics(k8_rows, geometry_tree, geometry_threshold)
    ablation_metrics = metrics(k8_rows, ablation["tree"], ablation["threshold"])
    train_metrics = metrics(train, main_tree, main_threshold); calibration_metrics = metrics(calibration, main_tree, main_threshold)
    main_errors = []
    geometry_errors = []
    for index, row in enumerate(k8_rows):
        main_guess = predict(main_tree, row) >= main_threshold
        geometry_guess = predict(geometry_tree, row) >= geometry_threshold
        key = {"row": index, "facet": row["facet"], "inputs": row["inputs"], "target": row["target"], "actual": row["label"]}
        if main_guess != bool(row["label"]): main_errors.append({**key, "score": predict(main_tree, row)})
        if geometry_guess != bool(row["label"]): geometry_errors.append({**key, "score": predict(geometry_tree, row)})
    all_rows = k7_rows + k8_rows
    equivalence_errors = [row for row in all_rows if (row["valuation_asymmetry"] > 0.5) != bool(row["label"])]
    minimum_valuation_errors = [row for row in all_rows if (row["min_path_valuation"] > 0.5) != bool(row["label"])]
    erased = [{**row, "valuation_asymmetry": 0} for row in k8_rows]
    erased_metrics = metrics(erased, main_tree, main_threshold)
    gains = feature_gains(main_tree)
    dataset = {
        "schema": "Theory176-path-predictor-dataset-v1", "wall_equation": "t-1/2",
        "K7_rows": k7_rows, "K8_rows": k8_rows, "feature_families": FEATURE_FAMILIES,
        "split_sizes": {"train":len(train),"calibration":len(calibration),"K8":len(k8_rows)},
        "positive_counts": {"train":sum(row["label"] for row in train),"calibration":sum(row["label"] for row in calibration),"K8":sum(row["label"] for row in k8_rows)},
        "authority": "exact Q(t) path factors plus exact rational evaluation at t=1/2",
    }
    dataset["digest"] = digest(dataset)
    model = {**frozen, "K8_labels_opened": True, "precommit_equality_verified": precommit_equal,
             "evaluation_dataset_digest": dataset["digest"]}
    model["digest"] = digest(model)
    theorem = {
        "schema": "Theory176-path-asymmetry-equivalence-v1",
        "statement": "For every nonzero addressed facet-output coefficient checked in arities 7 and 8, specialization at t=1/2 vanishes iff the minimum t-1/2 valuations of its inner and outer path factors are unequal.",
        "domain": {"family":"Theory175 rational differential transfer","arities":[7,8],"rows":len(all_rows)},
        "criterion": "abs(min v_q(inner)-min v_q(outer)) > 1/2, equivalently min v_q(path) > 1/2 on this carrier",
        "errors": len(equivalence_errors), "minimum_path_valuation_errors": len(minimum_valuation_errors),
        "K7_rows": len(k7_rows), "K8_rows": len(k8_rows), "positive_rows": sum(row["label"] for row in all_rows),
        "status": "exhaustive exact finite-family theorem; not an arbitrary-transfer theorem",
    }
    theorem["digest"] = digest(theorem)
    counter = {
        "schema": "Theory176-path-predictor-counterexamples-v1", "main_K8_errors": main_errors,
        "geometry_K8_errors": geometry_errors, "geometry_error_count": len(geometry_errors),
        "equivalence_errors": equivalence_errors, "minimum_path_valuation_errors": minimum_valuation_errors,
        "erased_asymmetry_hostile": erased_metrics,
        "all_main_errors_retained": True, "all_geometry_errors_retained": True,
    }
    counter["digest"] = digest(counter)
    results = {
        "schema": "Theory176-path-predictor-results-v1", "pre_K8_model_digest": frozen["pre_K8_digest"],
        "K7_training": train_metrics, "K7_calibration": calibration_metrics,
        "K8_holdout": main, "K8_geometry_baseline": geometry,
        "K8_F1_lift": main["f1"] - geometry["f1"],
        "no_factor_asymmetry_ablation": {**ablation, "K8": ablation_metrics},
        "feature_gain": dict(gains), "theorem": {"path":THEOREM.name,"digest":theorem["digest"]},
        "verdict": "path-factor asymmetry transfers perfectly from K7 to K8 on the exact half-wall task",
        "scope_stops": ["same CDGA family across two arities", "K8 is cross-arity but not human-blind because aggregate feasibility was known", "finite exact evaluation, not a distributional guarantee", "predictor output never replaces exact checking"],
    }
    results["digest"] = digest(results)
    panel = {
        "schema": "Theory176-path-predictor-panel-v1", "theory":176,"claim_range":[89,120],
        "dataset":{"path":DATA.name,"digest":dataset["digest"]},"model":{"path":MODEL.name,"digest":model["digest"],"pre_K8_digest":frozen["pre_K8_digest"]},
        "results":{"path":RESULTS.name,"digest":results["digest"]},"counterexamples":{"path":COUNTER.name,"digest":counter["digest"]},
        "theorem":{"path":THEOREM.name,"digest":theorem["digest"]},"verdict":results["verdict"],
        "historical_work_replays":0,"automatic_promotions":0,
    }
    checks = {
        "precommit_exactly_reconstructed":precommit_equal,
        "K7_rows_9472":len(k7_rows)==9472,"train_rows_7547":len(train)==7547,"calibration_rows_1925":len(calibration)==1925,
        "K7_calibration_perfect":calibration_metrics["f1"]==calibration_metrics["accuracy"]==1.0,
        "K8_rows_13536":len(k8_rows)==13536,"K8_positives_2610":sum(row["label"] for row in k8_rows)==2610,
        "K8_precision_one":main["precision"]==1.0,"K8_recall_one":main["recall"]==1.0,"K8_F1_one":main["f1"]==1.0,"K8_accuracy_one":main["accuracy"]==1.0,
        "geometry_F1_exact":abs(geometry["f1"]-0.3924941360437842)<1e-15,
        "F1_lift_above_point_six":results["K8_F1_lift"]>0.60,
        "factor_ablation_reveals_redundant_perfect_rule":ablation_metrics["f1"]==main["f1"]==1.0 and ablation["tree"].get("feature")=="min_path_valuation",
        "depth_one_asymmetry_rule":frozen["classification"]["depth"]==1 and frozen["classification"]["tree"].get("feature")=="valuation_asymmetry",
        "asymmetry_equivalence_exact":not equivalence_errors,
        "minimum_path_valuation_equivalence_exact":not minimum_valuation_errors,
        "main_error_ledger_empty":not main_errors,
        "all_geometry_errors_retained":len(geometry_errors)==4662,
        "erasure_misses_all_positives":erased_metrics["fn"]==2610 and erased_metrics["tp"]==0,
        "four_forbidden_features":len(frozen["forbidden_features"])==4,
        "four_scope_stops":len(results["scope_stops"])==4,
        "zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),dataset,model,results,counter,theorem


def write_outputs(panel,dataset,model,results,counter,theorem):
    for path,value in ((PANEL,panel),(DATA,dataset),(MODEL,model),(RESULTS,results),(COUNTER,counter),(THEOREM,theorem)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=89,phase="path-sensitive-predictor",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(*values)
    else:
        for path,value in zip((PANEL,DATA,MODEL,RESULTS,COUNTER,THEOREM),values):assert json.loads(path.read_text())==value
    panel,results=values[0],values[3]
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"K8":results["K8_holdout"],"geometry":results["K8_geometry_baseline"],"digest":panel["digest"]},sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
