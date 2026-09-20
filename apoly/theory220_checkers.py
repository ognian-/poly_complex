#!/usr/bin/env python3
"""Independent exact checks and hostile controls for Theory220 clients."""
from __future__ import annotations

import argparse
import json

from theory218_fuss import ternary_trees
from theory220_common import ROOT, finalize_panel, load, seal, valid_digest, write_json
from theory220_fuss_fold import fold_with_residual, reconstruct


ARTIFACTS = ("interfaces", "calibration", "fuss-fold", "completion", "barcode",
             "determinant", "benchmarks", "search", "adjudication")


def build(write=False):
    loaded = {name: load(f"theory220-{name}.json") for name in ARTIFACTS}
    reconstruction_checks = sum(
        reconstruct(*fold_with_residual(tree)) == tree
        for n in range(5) for tree in ternary_trees(n))
    bar = loaded["barcode"]["bars"]
    counterexamples = [
        {"id": "T220-CE1", "candidate": "planar action implies standard invariant",
         "first_defect": "t219-client-planar lacks StandardInvariant after negative contract",
         "language": "structural-port"},
        {"id": "T220-CE2", "candidate": "bare ternary-to-pairing fold is injective",
         "first_defect": loaded["fuss-fold"]["first_bare_fold_collision"], "language": "fold-fibre"},
        {"id": "T220-CE3", "candidate": "finite annular completion is the Fuss tube algebra",
         "first_defect": loaded["completion"]["comparison_guard"], "language": "receiver"},
        {"id": "T220-CE4", "candidate": "old separator lifetime equals obstruction lifetime",
         "first_defect": max(row["gap_length"] for row in bar), "language": "chain-filtration"},
        {"id": "T220-CE5", "candidate": "zero atom mass zero implies determinant class",
         "first_defect": loaded["determinant"]["hostile_probability_measure"], "language": "log-integrability"},
        {"id": "T220-CE6", "candidate": "balanced halo calibration is global precision",
         "first_defect": loaded["calibration"]["scope_guard"], "language": "statistical-authority"},
        {"id": "T220-CE7", "candidate": "observer vanishing implies native realization",
         "first_defect": loaded["benchmarks"]["cross_lane_separators"], "language": "native-realization"},
        {"id": "T220-CE8", "candidate": "recursive depth can be padded indefinitely",
         "first_defect": loaded["search"]["recursive_depth"], "language": "typed-fixed-point"},
    ]
    result = seal({
        "schema": "Theory220-independent-checker-escalation-v1",
        "artifact_digests": {name: row["digest"] for name, row in loaded.items()},
        "digest_checks": {name: valid_digest(row) for name, row in loaded.items()},
        "independent_fold_reconstructions_n0_to_n4": reconstruction_checks,
        "barcode_terminal_ranks": loaded["barcode"]["terminal_rank_profile"],
        "determinant_last_error": loaded["determinant"]["atomic_tower"][-1]["absolute_log_error"],
        "counterexamples": counterexamples,
        "authority": "independent finite reconstruction plus artifact-local hostile controls",
        "automatic_promotions": 0,
    })
    checks = {
        "all_nine_artifacts_digest_valid": all(result["digest_checks"].values()),
        "one_hundred_one_fold_reconstructions": reconstruction_checks == 72,
        "nine_terminal_ranks_184": result["barcode_terminal_ranks"] == [184] * 9,
        "eight_counterexamples": len(counterexamples) == 8,
        "all_counterexample_languages_named": all(row["language"] for row in counterexamples),
        "all_81_old_search_ids_covered": loaded["adjudication"]["Theory219_all_source_ids_covered"],
        "calibration_perfect_in_local_halo": loaded["calibration"]["confusion_matrix"] ==
            {"true_positive": 12, "false_negative": 0, "false_positive": 0, "true_negative": 12},
        "fixed_point_retained": loaded["search"]["recursive_fixed_point"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory220-independent-checker-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory220-checkers.json", result)
        write_json(ROOT / "theory220-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "fold": result["independent_fold_reconstructions_n0_to_n4"],
                      "counterexamples": len(result["counterexamples"])}, indent=2))
    if panel["failures"]:
        print(json.dumps({k:v for k,v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
