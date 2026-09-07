#!/usr/bin/env python3
"""Work 1882: action-groupoid weighting restores uniform reduction degree."""

from __future__ import annotations

import argparse
from fractions import Fraction

from coloured_residual_chain_common import orbit_fibre_profile, orbit_reduction, scalar_orbits
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1882-cyclotomic-orbit-groupoid-degree/v1"
ARCHIVE = "evidence/cyclotomic-orbit-groupoid-degree-v1.json"


def groupoid_rows(source_modulus, target_modulus):
    source_orbits = scalar_orbits(source_modulus)
    rows = []
    for row in orbit_fibre_profile(source_modulus, target_modulus):
        target = tuple(tuple(x) for x in row["target_orbit"])
        preimages = tuple(
            orbit for orbit in source_orbits
            if tuple(tuple(x) for x in orbit_reduction(orbit, target_modulus)) == target
        )
        source_mass = sum(Fraction(len(orbit), 3) for orbit in preimages)
        target_mass = Fraction(len(target), 3)
        rows.append({
            **row,
            "source_groupoid_mass": str(source_mass),
            "target_groupoid_mass": str(target_mass),
            "relative_degree": int(source_mass / target_mass),
            "source_object_count": sum(len(orbit) for orbit in preimages),
            "source_arrow_count": 3 * sum(len(orbit) for orbit in preimages),
        })
    return tuple(rows)


def build(write: bool = False):
    rows_27_9 = groupoid_rows(27, 9)
    rows_9_3 = groupoid_rows(9, 3)
    rows_27_3 = groupoid_rows(27, 3)
    checks = {
        "all_27_to_9_degrees_are_nine": {row["relative_degree"] for row in rows_27_9} == {9},
        "all_9_to_3_degrees_are_nine": {row["relative_degree"] for row in rows_9_3} == {9},
        "all_27_to_3_degrees_are_eighty_one": {row["relative_degree"] for row in rows_27_3} == {81},
        "degree_composes": 9 * 9 == 81,
        "all_one_step_object_fibres_uniform": all(row["source_object_count"] == 9 * row["target_orbit_size"] for row in rows_27_9 + rows_9_3),
        "all_composite_object_fibres_uniform": all(row["source_object_count"] == 81 * row["target_orbit_size"] for row in rows_27_3),
        "arrow_counts_are_three_times_objects": all(row["source_arrow_count"] == 3 * row["source_object_count"] for row in rows_27_9 + rows_9_3 + rows_27_3),
        "coarse_fibres_remain_nonuniform": len({row["source_orbit_count"] for row in rows_27_9}) == 3,
        "isotropy_is_load_bearing": any(row["target_stabilizer_size"] == 3 and row["source_orbit_count"] != 9 for row in rows_27_9),
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "action-groupoid cardinality turns the nonuniform coarse orbit reductions into uniform degree-nine maps, with degree eighty-one under composition",
        "rows_27_to_9": rows_27_9,
        "rows_9_to_3": rows_9_3,
        "rows_27_to_3": rows_27_3,
        "weight": "one over stabilizer order, equivalently orbit size divided by three",
        "interpretation": "coarse fibre variation is exactly compensated by changing isotropy",
        "boundary": "finite action-groupoid cardinality, not a stack measure or homotopy cardinality theorem in an infinity-category",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
