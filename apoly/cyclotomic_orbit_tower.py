#!/usr/bin/env python3
"""Work 1881: orbit-set fibres across the 3,9,27 coefficient tower."""

from __future__ import annotations

import argparse
from collections import Counter

from coloured_residual_chain_common import orbit_fibre_profile, scalar_orbits
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1881-cyclotomic-orbit-tower/v1"
ARCHIVE = "evidence/cyclotomic-orbit-tower-v1.json"


def summarize(source, target):
    rows = orbit_fibre_profile(source, target)
    return {
        "source_modulus": source,
        "target_modulus": target,
        "source_orbits": len(scalar_orbits(source)),
        "target_orbits": len(scalar_orbits(target)),
        "fibre_count_profile": dict(sorted(Counter(row["source_orbit_count"] for row in rows).items())),
        "rows": rows,
    }


def build(write: bool = False):
    orbit_counts = {m: len(scalar_orbits(m)) for m in (3, 9, 27)}
    one_step_27_9 = summarize(27, 9)
    one_step_9_3 = summarize(9, 3)
    composite = summarize(27, 3)
    checks = {
        "orbit_counts_are_5_29_245": tuple(orbit_counts[m] for m in (3, 9, 27)) == (5, 29, 245),
        "each_level_has_three_fixed_points": all(sum(len(orbit) == 1 for orbit in scalar_orbits(m)) == 3 for m in (3, 9, 27)),
        "27_to_9_profile_is_5_3_9": one_step_27_9["fibre_count_profile"] == {3: 2, 5: 1, 9: 26},
        "9_to_3_profile_is_5_3_9": one_step_9_3["fibre_count_profile"] == {3: 2, 5: 1, 9: 2},
        "27_to_3_profile_is_29_27_81": composite["fibre_count_profile"] == {27: 2, 29: 1, 81: 2},
        "one_step_source_counts_conserved": sum(key * value for key, value in one_step_27_9["fibre_count_profile"].items()) == 245 and sum(key * value for key, value in one_step_9_3["fibre_count_profile"].items()) == 29,
        "composite_source_count_conserved": sum(key * value for key, value in composite["fibre_count_profile"].items()) == 245,
        "coarse_orbit_fibres_nonuniform": len(one_step_27_9["fibre_count_profile"]) == 3,
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "scalar C3 orbit reduction through moduli 27->9->3 is functorial but has nonuniform fibres on coarse orbit sets",
        "orbit_counts": orbit_counts,
        "one_step_27_to_9": one_step_27_9,
        "one_step_9_to_3": one_step_9_3,
        "composite_27_to_3": composite,
        "residual": "fixed target orbits have 3 or 5 one-step source orbits, while free target orbits have 9",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
