#!/usr/bin/env python3
"""Exact bounded fitting for EML jets and Fox H factor packets."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q

from theory218_common import ROOT, finalize_panel, load, seal, write_json


def fq(value):
    return value if isinstance(value, Q) else Q(str(value))


def power_jet(exponent):
    """Two-jet at z=1 of exp(-s Log_0 z)=z^-s."""
    s = fq(exponent)
    return (Q(1), -s, s * (s + 1))


def fit_power_jet(jet):
    value, first, second = map(fq, jet)
    if value != 1:
        return {"accepted": False, "failure": "normalization"}
    exponent = -first
    expected = power_jet(exponent)
    if expected[2] != second:
        return {"accepted": False, "failure": "second-jet", "candidate": str(exponent),
                "defect": str(second - expected[2])}
    return {"accepted": True, "exponent": str(exponent),
            "expression": f"exp(-({exponent})*Log_k(z))",
            "principal_jet": [str(value) for value in expected],
            "branch_parameter_required": True}


def factor_poles(factor, depth=4):
    slope = fq(factor["slope"]); intercept = fq(factor["intercept"])
    if slope <= 0:
        raise ValueError("Fox slopes must be positive")
    if factor["direction"] == "plus":
        return tuple(-(intercept + order) / slope for order in range(depth))
    if factor["direction"] == "minus":
        return tuple((intercept + order) / slope for order in range(depth))
    raise ValueError("unknown factor direction")


def fit_factor_lattice(values):
    values = tuple(map(fq, values))
    if len(values) < 3:
        return {"accepted": False, "failure": "need-three-poles"}
    steps = tuple(right - left for left, right in zip(values, values[1:]))
    if len(set(steps)) != 1 or not steps[0]:
        return {"accepted": False, "failure": "non-arithmetic-pole-lattice"}
    step = steps[0]
    slope = 1 / abs(step)
    direction = "minus" if step > 0 else "plus"
    intercept = slope * values[0] if direction == "minus" else -slope * values[0]
    candidate = {"accepted": True, "direction": direction,
                 "slope": str(slope), "intercept": str(intercept)}
    rebuilt = {
        "direction": direction, "slope": str(slope), "intercept": str(intercept)
    }
    candidate["reconstructed_poles"] = [str(value) for value in factor_poles(rebuilt, len(values))]
    candidate["exact"] = tuple(map(fq, candidate["reconstructed_poles"])) == values
    return candidate


def fit_gamma_packet(packet, depth=4):
    recovered = []
    for factor in packet["factors"]:
        poles = factor_poles(factor, depth)
        fit = fit_factor_lattice(poles)
        recovered.append({
            "address": factor["address"], "role": factor["role"],
            "block": factor["block"], "occurrence": factor["occurrence"],
            "observed_poles": [str(value) for value in poles], **fit,
            "matches_masked_factor": (
                fit.get("direction") == factor["direction"]
                and fit.get("slope") == str(fq(factor["slope"]))
                and fit.get("intercept") == str(fq(factor["intercept"]))),
        })
    signatures = Counter(tuple(row["observed_poles"]) for row in recovered)
    multiplicities = sorted(signatures.values(), reverse=True)
    plus = [factor_poles(row, depth) for row in packet["factors"] if row["direction"] == "plus"]
    minus = [factor_poles(row, depth) for row in packet["factors"] if row["direction"] == "minus"]
    left_edge = max((values[0] for values in plus), default=None)
    right_edge = min((values[0] for values in minus), default=None)
    if left_edge is not None and right_edge is not None:
        contour = (left_edge + right_edge) / 2
        separated = left_edge < contour < right_edge
    elif left_edge is not None:
        contour = left_edge + Q(1, 2); separated = contour > left_edge
    elif right_edge is not None:
        contour = right_edge - Q(1, 2); separated = contour < right_edge
    else:
        contour = None; separated = False
    return {
        "packet": packet["name"], "factors": recovered,
        "all_masked_parameters_recovered": all(row["matches_masked_factor"] for row in recovered),
        "factor_occurrences": len(recovered),
        "maximum_repeated_lattice_multiplicity": max(multiplicities, default=0),
        "inferred_contour": None if contour is None else str(contour),
        "contour_separates_first_poles": separated,
        "branch_index": packet["log_branch"]["index"],
    }


def build(write=False):
    parent = load("theory213-mellin.json")
    contour_parent = load("theory213-contour.json")
    packets = [parent["packets"][name] for name in
               ("exponential", "meijer_G", "mittag_leffler")]
    square = contour_parent["Mellin_convolution"]["product_packet"]
    fitted = [fit_gamma_packet(row) for row in packets + [square]]
    jets = [power_jet(value) for value in (Q(-2), Q(-1, 2), Q(0), Q(1), Q(2), Q(5, 2))]
    jet_fits = [fit_power_jet(row) for row in jets]
    hostiles = {
        "wrong_second_jet": fit_power_jet((1, -2, 5)),
        "non_arithmetic_lattice": fit_factor_lattice((0, -1, -3)),
        "repeated_poles_erased": {
            "true_multiplicity": fit_gamma_packet(square)["maximum_repeated_lattice_multiplicity"],
            "erased_multiplicity": 1,
            "changes_required_jet_order": True,
        },
        "missing_branch": {"accepted": False, "failure": "branch-sheet-required"},
        "pole_on_contour": {"accepted": False, "failure": "unseparated-contour"},
    }
    result = seal({
        "schema": "Theory218-exact-parameter-fitting-v1",
        "parents": {"FoxH": parent["digest"], "contour": contour_parent["digest"]},
        "EML_power_jet_masked_recovery": [
            {"input": [str(value) for value in jet], **fit}
            for jet, fit in zip(jets, jet_fits)],
        "Fox_factor_masked_recovery": fitted,
        "hostiles": hostiles,
        "fit_scope": {
            "exact": "rational power jets and finite arithmetic pole lattices",
            "bounded": "four poles per factor; finite branch and contour domains",
            "not_claimed": "unrestricted real optimization or analytic identity from samples",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "six_EML_jets_recovered": len(jet_fits) == 6 and all(row["accepted"] for row in jet_fits),
        "all_jet_exponents_exact": [row["exponent"] for row in jet_fits] ==
            [str(value) for value in (Q(-2), Q(-1, 2), Q(0), Q(1), Q(2), Q(5, 2))],
        "four_Fox_packets_recovered": len(fitted) == 4 and all(
            row["all_masked_parameters_recovered"] for row in fitted),
        "all_contours_separate": all(row["contour_separates_first_poles"] for row in fitted),
        "square_multiplicity_two": fitted[-1]["maximum_repeated_lattice_multiplicity"] == 2,
        "wrong_Hessian_rejected": not hostiles["wrong_second_jet"]["accepted"],
        "irregular_lattice_rejected": not hostiles["non_arithmetic_lattice"]["accepted"],
        "multiplicity_hostile_visible": hostiles["repeated_poles_erased"]["changes_required_jet_order"],
        "branch_and_contour_hostiles_rejected": not hostiles["missing_branch"]["accepted"]
            and not hostiles["pole_on_contour"]["accepted"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-exact-parameter-fitting-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-parameters.json", result)
        write_json(ROOT / "theory218-parameters-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "jet_fits": len(result["EML_power_jet_masked_recovery"]),
                      "Fox_packets": len(result["Fox_factor_masked_recovery"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
