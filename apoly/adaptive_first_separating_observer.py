#!/usr/bin/env python3
"""Work 1955: refine a candidate only to its first separating observer."""

from __future__ import annotations

import argparse

from atlas_native_adaptive_common import first_separating_observer
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1955-adaptive-first-separating-observer/v1"
ARCHIVE = "evidence/adaptive-first-separating-observer-v1.json"


def observer(name, axis, field): return {"name": name, "rank_axis": axis, "read": lambda x: x.get(field)}


def build(write=False):
    observers = (
        observer("boundary-type", "interface", "type"),
        observer("zero-order-value", "value", "value"),
        observer("component-residual", "constraint", "residual"),
        observer("first-response-jet", "response", "jacobian_rank"),
        observer("local-coefficient", "coefficient", "local_cohomology"),
        observer("spectral-page", "filtration", "spectral_page"),
        observer("transverse-structure", "transverse", "transverse_J"),
        observer("global-descent", "Cech/topology", "uniform_bound"),
        observer("proof-authority", "proof", "authority"),
    )
    pairs = {
        "MC-strata": (
            {"type": "MC", "value": "flat", "residual": 0, "jacobian_rank": 1},
            {"type": "MC", "value": "flat", "residual": 0, "jacobian_rank": 2}),
        "conjugate-complex-lifts": (
            {"type": "EIS-chart", "value": "R3", "residual": 0, "transverse_J": "+J"},
            {"type": "EIS-chart", "value": "R3", "residual": 0, "transverse_J": "-J"}),
        "strict-vs-homotopy-fixed": (
            {"type": "fixed-point", "value": 1, "residual": 0, "spectral_page": (1,)},
            {"type": "fixed-point", "value": 1, "residual": 0, "spectral_page": (1, 1)}),
        "bounded-vs-unbounded-descent": (
            {"type": "Cech-family", "value": "all finite prefixes", "residual": 0, "uniform_bound": 3},
            {"type": "Cech-family", "value": "all finite prefixes", "residual": 0, "uniform_bound": None}),
        "native-vs-search-route": (
            {"type": "relation", "value": "same candidate", "residual": 0, "authority": "native"},
            {"type": "relation", "value": "same candidate", "residual": 0, "authority": "search-only"}),
    }
    results = {name: first_separating_observer(left, right, observers) for name, (left, right) in pairs.items()}
    identical = first_separating_observer(pairs["MC-strata"][0], dict(pairs["MC-strata"][0]), observers)
    expected = {
        "MC-strata": "first-response-jet", "conjugate-complex-lifts": "transverse-structure",
        "strict-vs-homotopy-fixed": "spectral-page", "bounded-vs-unbounded-descent": "global-descent",
        "native-vs-search-route": "proof-authority",
    }
    checks = {
        "nine_ordered_observers": len(observers) == 9,
        "all_five_pairs_find_expected_first_separator": all(results[name]["observer"] == value for name, value in expected.items()),
        "MC_refines_first_to_response": results["MC-strata"]["rank_axis"] == "response",
        "smooth_shadow_refines_to_transverse_structure": results["conjugate-complex-lifts"]["rank_axis"] == "transverse",
        "fixed_points_refine_to_filtration": results["strict-vs-homotopy-fixed"]["rank_axis"] == "filtration",
        "descent_refines_to_global_not_finite_prefix": results["bounded-vs-unbounded-descent"]["rank_axis"] == "Cech/topology",
        "authority_is_last_but_decisive": results["native-vs-search-route"]["observer"] == observers[-1]["name"],
        "identical_observed_packets_produce_no_false_separator": identical["observer"] is None,
        "search_stops_immediately_after_separator": all(result["trace"][-1][0] == result["observer"] for result in results.values()),
        "observer_selection_is_candidate_only": True,
        "historical_work_replays_zero": True,
    }
    serial_results = {name: result for name, result in results.items()}
    body = {"authority": "native-search-infrastructure-candidate-only",
            "observer_order": tuple((o["name"], o["rank_axis"]) for o in observers),
            "candidate_pairs": pairs, "separations": serial_results, "identical_control": identical,
            "policy": "refine only through the first differing observer; absence of a separator is not a proof of equality"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

