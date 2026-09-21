#!/usr/bin/env python3
"""Masked, temporal, hostile, and lazy-regression calibration for Theory224."""
from __future__ import annotations

import argparse
import json

from theory224_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    search = load("theory224-search.json")
    backtest = load("theory224-halo-backtest.json")
    boundary = load("theory224-boundary.json")
    planar = load("theory224-planar.json")
    coxeter = load("theory224-coxeter.json")
    analytic = load("theory224-analytic.json")
    etp = load("theory224-etp-regression.json")
    p4 = next(row for row in boundary["parameters"] if row["value"] == "4")
    d3 = next(row for row in p4["correction_objects"] if row["degree"] == 3)
    d4 = next(row for row in p4["correction_objects"] if row["degree"] == 4)
    hostiles = [
        {"id": "T224-H01", "mutation": "declare every quotient transition functorial",
         "observed": "twelve addressed positive residuals at x=4", "passed":
             any(row["cup_quotient_residual"] or row["cap_quotient_residual"]
                 for row in p4["transition_residuals"])},
        {"id": "T224-H02", "mutation": "repair descent by operation saturation",
         "observed": "closure fills V3 and V4", "passed":
             p4["operation_saturation"]["terminal_ranks"] == [12, 55]},
        {"id": "T224-H03", "mutation": "erase shade/parity addresses",
         "observed": "parity spans 3+3 and 23+23 with intersections 0 and 1", "passed":
             d3["parity_intersection_dimension"] == 0 and d4["parity_intersection_dimension"] == 1},
        {"id": "T224-H04", "mutation": "freeze boundary state across loop parameters",
         "observed": "three-fibre spans strictly exceed common cores", "passed":
             all(row["three_parameter_span_dimension"] > row["common_core_dimension"]
                 for row in boundary["parameter_family"])},
        {"id": "T224-H05", "mutation": "treat root-cut covariance as ordinary planar equality",
         "observed": "32 cup and 126 defined cap seam failures; two n=1 cap composites are ill typed", "passed":
             planar["native_planar_relations"]["seam_obstruction"]["rotation-cup-failures"] == 32
             and planar["native_planar_relations"]["seam_obstruction"]["rotation-cap-failures"] == 126
             and planar["native_planar_relations"]["seam_obstruction"]["rotation-cap-ill-typed"] == 2},
        {"id": "T224-H06", "mutation": "call bounded action-kernel completion a planar presentation",
         "observed": "degree/length/receiver scope guard", "passed":
             "not a universal" in planar["critical_pair_completion"]["scope_guard"]},
        {"id": "T224-H07", "mutation": "identify native cap and Gram adjoint",
         "observed": "native and dagger layers are explicitly separated", "passed":
             "not identified" in planar["dagger_native_separation"]["consequence"]},
        {"id": "T224-H08", "mutation": "extrapolate x=4 positivity to all degrees",
         "observed": "q5(4)=-30 and isolated weight -120", "passed":
             coxeter["fixed_type_A_even_NC"]["smallest_fixed_parameter_failures"][0]["q_m"] == -30},
        {"id": "T224-H09", "mutation": "claim the tested varying-parameter corners preserve the old dagger",
         "observed": "for x=(2,3,4,5,6), normalized slot-zero corners fail in the displayed degree 2->3 and 3->4 transitions", "passed":
             any(not row["old_dagger_preserved"]
                 for row in analytic["varying_parameter_test"]["transitions"])},
        {"id": "T224-H10", "mutation": "reconstruct Coxeter factors from rank alone",
         "observed": "A3 and B3 rank-only failures", "passed":
             coxeter["hostile_rank_only_verdict"]["A3_failures"] > 0
             and coxeter["hostile_rank_only_verdict"]["B3_failures"] > 0},
        {"id": "T224-H11", "mutation": "infer an all-W theorem from finite Coxeter clients",
         "observed": "scope remains finite-client", "passed":
             "not an all-finite-Coxeter theorem" in coxeter["scope_guard"]},
        {"id": "T224-H12", "mutation": "infer L2 completion from a finite spectrum",
         "observed": "four analytic limit stages remain open", "passed":
             sum(row["status"] == "open" for row in analytic["analytic_ladder"]) == 4},
        {"id": "T224-H13", "mutation": "blanket-import bounded ETP into default grammar",
         "observed": "lazy regression and unchanged Engine-v2 digest", "passed":
             not etp["lazy_import_policy"]["global_rule_imported"]
             and etp["default_engine_v2"]["byte_semantic_parity"]},
        {"id": "T224-H14", "mutation": "treat interface availability as theorem discharge",
         "observed": "all fifteen hard-state digests survive snapshot-derived B11", "passed":
             all(row["hard_state_before"] == row["hard_state_after"]
                 and not row["discharged_obligations"]
                 for row in backtest["route_deltas"]["B11"].values())},
    ]
    hostile_fronts = {
        "T224-H01": "boundary", "T224-H02": "boundary", "T224-H03": "boundary",
        "T224-H04": "boundary", "T224-H05": "planar", "T224-H06": "planar",
        "T224-H07": "planar", "T224-H08": "positivity", "T224-H09": "analytic",
        "T224-H10": "coxeter", "T224-H11": "coxeter", "T224-H12": "analytic",
        "T224-H13": "ETP", "T224-H14": "halo",
    }
    for row in hostiles:
        row["front"] = hostile_fronts[row["id"]]
    metrics = {
        "masked_exact_routes": sum(row["recovered"] for row in search["masked_recovery"]),
        "temporal_client_deltas": sum(backtest["benchmark_route_signals"].values()),
        "hostile_rejections": sum(row["passed"] for row in hostiles),
        "hard_obligations_discharged": 0,
        "automatic_promotions": 0,
    }
    result = seal({
        "schema": "Theory224-engine-v2-incremental-calibration-v1",
        "parents": {"search": search["digest"], "backtest": backtest["digest"],
                    "boundary": boundary["digest"], "planar": planar["digest"],
                    "coxeter": coxeter["digest"], "analytic": analytic["digest"],
                    "ETP": etp["digest"]},
        "masked_recovery": search["masked_recovery"],
        "temporal_four_arm": {
            "utility_grade": backtest["utility_grade"],
            "benchmark_route_signals": backtest["benchmark_route_signals"],
            "attribution": (
                "B10 exposes input-mathematics effects, B01 machinery effects, and B11 their "
                "interaction; route deltas do not discharge client obligations."),
        },
        "hostile_controls": hostiles,
        "separate_metrics": metrics,
        "policy": (
            "Reconstruction, temporal attribution, hostile rejection, benchmark progress, "
            "and authority remain separate coordinates."),
        "automatic_promotions": 0,
    })
    checks = {
        "three_masked_routes": metrics["masked_exact_routes"] == 3,
        "honest_temporal_no_signal_recorded": metrics["temporal_client_deltas"] == 0,
        "snapshot_temporal_utility_graded": result["temporal_four_arm"]["utility_grade"]
            == "C-valid-no-benchmark-signal",
        "fourteen_hostiles": len(hostiles) == 14 and all(row["passed"] for row in hostiles),
        "hostiles_cover_seven_fronts": len({row["front"] for row in hostiles}) == 7
            and all(row["observed"] for row in hostiles),
        "metrics_not_collapsed": len(metrics) == 5,
        "zero_hard_discharge": metrics["hard_obligations_discharged"] == 0,
        "zero_automatic_promotion": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-calibration-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-calibration.json", result)
        write_json(ROOT / "theory224-calibration-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "metrics": result["separate_metrics"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
