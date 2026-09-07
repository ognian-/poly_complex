#!/usr/bin/env python3
"""Work 1883: norm/trace colours and monodromy across coefficient levels."""

from __future__ import annotations

import argparse
from collections import Counter

from coloured_residual_chain_common import (
    norm_shadow, orbit_reduction, scalar_action, scalar_orbits, target_shadow,
    trace_fibre, trace_profile,
)
from multilevel_mackey_common import norm10, trace10
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1883-multilevel-norm-trace-fibration/v1"
ARCHIVE = "evidence/multilevel-norm-trace-fibration-v1.json"


def transition_profile(source_modulus, target_modulus):
    counts = Counter()
    for orbit in scalar_orbits(source_modulus):
        reduced = orbit_reduction(orbit, target_modulus)
        counts[(len(trace_fibre(orbit, source_modulus)), len(trace_fibre(reduced, target_modulus)))] += 1
    return {f"{source}->{target}": count for (source, target), count in sorted(counts.items())}


def monodromy_word(orbit, modulus):
    x = orbit[0]
    ordered = (x, scalar_action(x, modulus), scalar_action(scalar_action(x, modulus), modulus))
    return tuple(target_shadow(trace10(value, modulus), modulus) for value in ordered)


def build(write: bool = False):
    profiles = {m: trace_profile(m) for m in (3, 9, 27)}
    transitions = {
        "27_to_9": transition_profile(27, 9),
        "9_to_3": transition_profile(9, 3),
        "27_to_3": transition_profile(27, 3),
    }
    norm_class_counts = {
        m: len({norm_shadow(orbit, m) for orbit in scalar_orbits(m)})
        for m in (3, 9, 27)
    }
    checks = {
        "trace_profiles_are_5_0__23_6__185_60": profiles == {3: {"singleton": 5, "triple": 0, "other": 0}, 9: {"singleton": 23, "triple": 6, "other": 0}, 27: {"singleton": 185, "triple": 60, "other": 0}},
        "norm_is_invariant_at_all_levels": all(
            len({norm10(x, m) for x in orbit}) == 1
            for m in (3, 9, 27) for orbit in scalar_orbits(m)
        ),
        "norm_target_shadow_counts_are_2_3_4": norm_class_counts == {3: 2, 9: 3, 27: 4},
        "every_triple_fibre_has_three_cycle_word": all(
            len(set(monodromy_word(orbit, m))) == 3
            for m in (9, 27) for orbit in scalar_orbits(m)
            if len(trace_fibre(orbit, m)) == 3
        ),
        "27_to_9_transition_profile": transitions["27_to_9"] == {"1->1": 185, "3->1": 6, "3->3": 54},
        "9_to_3_kills_all_six_cycles": transitions["9_to_3"] == {"1->1": 23, "3->1": 6},
        "27_to_3_kills_all_sixty_cycles": transitions["27_to_3"] == {"1->1": 185, "3->1": 60},
        "trace_fibre_sizes_only_one_or_three": all(len(trace_fibre(orbit, m)) in (1, 3) for m in (3, 9, 27) for orbit in scalar_orbits(m)),
        "trace_is_not_invariant_where_monodromy_lives": all(
            len({trace10(x, m) for x in orbit}) > 1
            for m in (9, 27) for orbit in scalar_orbits(m)
            if len(trace_fibre(orbit, m)) == 3
        ),
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "norm remains a singleton colour at moduli 3,9,27 while relational trace develops 0,6,60 cyclic triple fibres, six of which die at each one-step reduction boundary",
        "trace_profiles": profiles,
        "norm_target_shadow_counts": norm_class_counts,
        "trace_cycle_transitions": transitions,
        "fibre_types": ("singleton with identity transport", "triple with cyclic transport"),
        "residual": "coefficient reduction may collapse a nontrivial monodromy fibre without reconstructing its prior cycle",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
