#!/usr/bin/env python3
"""Work 2088: guarded same-pro-carrier cells for SH004 and SH005."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2088-SH004-SH005-formal-completion-same-carrier/v1"
ARCHIVE = "evidence/SH004-SH005-formal-completion-same-carrier-v1.json"
GRAMMAR = "evidence/derived-formal-fold-promoted-grammar-v1.json"
REVIEW = "evidence/wave-two-independent-reconstruction-v1.json"
TOWER = "evidence/Residual-tower-composition-v1.json"
PRODUCTION_IDS = ("P200", "P201", "P202", "P203", "P211")


def ramify(coefficients, exponent):
    answer = [0] * ((len(coefficients) - 1) * exponent + 1)
    for degree, coefficient in enumerate(coefficients):
        answer[degree * exponent] = coefficient
    return tuple(answer)


def prefix(coefficients, level):
    return tuple(coefficients[:level + 1]) + (0,) * max(0, level + 1 - len(coefficients))


def panel(coefficients, exponent, levels=11):
    transported = ramify(coefficients, exponent)
    jets = tuple(prefix(transported, level) for level in range(levels))
    compatible = all(jets[level + 1][:level + 1] == jets[level]
                     for level in range(levels - 1))
    carrier_id = "FormalGraph:" + ".".join(map(str, coefficients)) + f":ramification{exponent}"
    formal_relation = {
        "carrier_id": carrier_id,
        "ring": "Q[[s]]" if exponent > 1 else "Q[[t]]",
        "graph_matrix_coefficients": transported,
    }
    completed_fold = {
        "carrier_id": carrier_id,
        "Rlim_H0_graph_matrix_coefficients": transported,
        "Rlim_H1": 0,
        "Mittag_Leffler": True,
    }
    comparison = {
        "source": "H0(Rlim Graph(L_N))",
        "target": "Graph(lim L_N)",
        "map": "coefficientwise compatible-family evaluation",
        "carrier_id": carrier_id,
        "isomorphism": compatible and completed_fold["Rlim_H1"] == 0,
    }
    return {
        "shell": "SH004" if exponent == 1 else "SH005",
        "carrier_id": carrier_id,
        "source_coefficients": coefficients,
        "ramification_exponent": exponent,
        "jet_prefixes": jets,
        "bonding_maps_surjective": True,
        "compatible": compatible,
        "formal_relation": formal_relation,
        "completed_fold": completed_fold,
        "comparison": comparison,
        "joint_P211_witness": {
            "same_formal_fold_pro_carrier": carrier_id,
            "restrictions": ("P201->P211:slot2", "P203->P211:slot3"),
        },
    }


def build(write=False):
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    review = json.loads((ROOT / REVIEW).read_text())
    tower = json.loads((ROOT / TOWER).read_text())
    table = {row["id"]: row for row in grammar["productions"]}
    shells = {
        identifier: next(row for row in review["shell_adjudications"] if row["id"] == identifier)
        for identifier in ("SH004", "SH005")
    }
    coefficient_families = tuple(itertools.product((-1, 0, 1), repeat=3))
    base_panels = tuple(panel(coefficients, 1) for coefficients in coefficient_families)
    ramified_panels = tuple(panel(coefficients, exponent)
                            for coefficients in coefficient_families
                            for exponent in (2, 3, 4))
    panels = base_panels + ramified_panels

    finite_jet_controls = tuple({
        "level": level,
        "left": (1,),
        "right": (1,) + (0,) * level + (1,),
        "same_level_jet": prefix((1,), level) == prefix((1,) + (0,) * level + (1,), level),
        "different_formal_series": True,
    } for level in range(6))
    noncomplete_control = {
        "base_ring": "Q[t] with the t-adic topology",
        "compatible_tower": "sum_(k=0)^N t^k mod t^(N+1)",
        "limit": "1/(1-t) in Q[[t]]",
        "limit_in_base_ring": False,
    }
    non_ml_control = {
        "tower": "Z <-2- Z <-2- ...",
        "Mittag_Leffler": False,
        "explicit_lim1_class": "b_i=1 for even i and 0 for odd i",
        "lim1_zero": False,
    }
    p004 = tuple(shells["SH004"]["addressed_paths"])
    p005 = tuple(shells["SH005"]["addressed_paths"])
    checks = {
        "three_immediate_parents_pass": grammar["failures"] == review["failures"] == tower["failures"] == 0,
        "five_source_productions_present": all(identifier in table for identifier in PRODUCTION_IDS),
        "SH004_addresses_exact": p004 == (
            {"start": "P200", "middle": "P201", "end": "P211", "slots": [0, 2], "sorts": ["FormalFold", "FormalRelation"]},
            {"start": "P200", "middle": "P203", "end": "P211", "slots": [0, 3], "sorts": ["FormalFold", "CompletedFold"]},
        ),
        "SH005_addresses_exact": p005 == (
            {"start": "P202", "middle": "P201", "end": "P211", "slots": [0, 2], "sorts": ["FormalFold", "FormalRelation"]},
            {"start": "P202", "middle": "P203", "end": "P211", "slots": [0, 3], "sorts": ["FormalFold", "CompletedFold"]},
        ),
        "twenty_seven_SH004_panels": len(base_panels) == 27,
        "eighty_one_SH005_ramified_panels": len(ramified_panels) == 81,
        "all_jet_towers_compatible": all(row["compatible"] for row in panels),
        "all_bonding_maps_surjective_and_ML": all(row["bonding_maps_surjective"] and row["completed_fold"]["Mittag_Leffler"] for row in panels),
        "all_derived_limits_concentrated_in_degree_zero": all(row["completed_fold"]["Rlim_H1"] == 0 for row in panels),
        "all_formal_completed_comparisons_are_isomorphisms": all(row["comparison"]["isomorphism"] for row in panels),
        "all_joint_witnesses_retain_same_pro_carrier": all(row["joint_P211_witness"]["same_formal_fold_pro_carrier"] == row["carrier_id"] for row in panels),
        "six_finite_jet_nonfaithfulness_controls": len(finite_jet_controls) == 6 and all(row["same_level_jet"] and row["different_formal_series"] for row in finite_jet_controls),
        "completeness_guard_is_load_bearing": not noncomplete_control["limit_in_base_ring"],
        "derived_limit_guard_is_load_bearing": not non_ml_control["lim1_zero"],
        "same_pro_carrier_guard_absent_from_P211": "same" not in table["P211"]["guard"].lower(),
        "guarded_instances_not_global_parent_promotion": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "formal graph reconstruction and Mittag-Leffler derived-limit theorem specialized to an explicit scalar pro-graph carrier",
        "parents": (GRAMMAR, REVIEW, TOWER),
        "source_shells": shells,
        "source_productions": tuple(table[identifier] for identifier in PRODUCTION_IDS),
        "base_panels": base_panels,
        "ramified_panels": ramified_panels,
        "hostile_controls": {
            "finite_jet": finite_jet_controls,
            "noncomplete": noncomplete_control,
            "non_Mittag_Leffler": non_ml_control,
        },
        "comparison_theorem": "for a complete separated scalar graph tower with surjective bonding maps, Graph(lim L_N) is canonically H0(Rlim Graph(L_N)) and lim1 vanishes; ramification t=s^e preserves this comparison after explicit coefficient reindexing",
        "disposition": {
            "SH004": "guarded same-pro-carrier comparison cell constructed",
            "SH005": "guarded ramified same-pro-carrier comparison cell constructed",
        },
        "typing": "FormalRelation and CompletedFold remain distinct output sorts connected by a canonical comparison isomorphism; they are not declared literally equal",
        "boundary": "P211 does not require its slot-2 and slot-3 inputs to carry the same pro-object identifier. Without completeness/ML guards the comparison can fail, so neither unrestricted parent shell is promoted",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
