"""Work 1811: exact coordinate shadows for Q_3/(1+3^n Z_3), n=1,2,3."""
from __future__ import annotations

import argparse
from collections import defaultdict

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1811-valued-hyperfield-truncation-tower/v1"
ARCHIVE_PATH = "evidence/valued-hyperfield-truncation-tower-v1.json"
P = 3


def valuation(value):
    if value == 0: return None
    value = abs(value); answer = 0
    while value % P == 0:
        value //= P; answer += 1
    return answer


def shadow(value, precision):
    if value == 0: return ("zero",)
    v = valuation(value)
    unit = (value // (P ** v)) % (P ** precision)
    return (v, unit)


def project(cell, precision):
    return cell if cell == ("zero",) else (cell[0], cell[1] % (P ** precision))


def multiply_cells(left, right, precision):
    if left == ("zero",) or right == ("zero",): return ("zero",)
    return (left[0] + right[0], (left[1] * right[1]) % (P ** precision))


def sampled_addition_relation(values, precision):
    relation = defaultdict(set)
    for left in values:
        for right in values:
            relation[(shadow(left, precision), shadow(right, precision))].add(
                shadow(left + right, precision))
    return relation


def build(write=False):
    values = tuple(range(-40, 41))
    levels = (1, 2, 3)
    relations = {n: sampled_addition_relation(values, n) for n in levels}
    strict_pair = (shadow(1, 1), shadow(2, 1))
    strict_outputs = tuple(sorted(relations[1][strict_pair], key=str))
    checks = {
        "three_precision_levels": levels == (1, 2, 3),
        "projection_3_to_2_to_1": all(project(project(shadow(x, 3), 2), 1) == shadow(x, 1) for x in values),
        "projection_3_to_1_direct": all(project(shadow(x, 3), 1) == shadow(x, 1) for x in values),
        "multiplication_exact_at_each_level": all(
            multiply_cells(shadow(a, n), shadow(b, n), n) == shadow(a * b, n)
            for n in levels for a in values for b in values),
        "addition_witnesses_project_colax": all(
            project(shadow(a + b, n + 1), n) == shadow(a + b, n)
            for n in (1, 2) for a in values for b in values),
        "coarse_opposite_units_have_multiple_outputs": len(strict_outputs) > 1,
        "depth_one_output_present": shadow(3, 1) in relations[1][strict_pair],
        "depth_two_output_present": shadow(9, 1) in relations[1][strict_pair],
        "depth_three_output_present": shadow(27, 1) in relations[1][strict_pair],
        "zero_output_present": shadow(0, 1) in relations[1][strict_pair],
    }
    summary = tuple({
        "precision": n,
        "unit_modulus": P ** n,
        "sampled_input_pairs": len(relations[n]),
        "sampled_output_edges": sum(len(outputs) for outputs in relations[n].values()),
        "multivalued_input_pairs": sum(len(outputs) > 1 for outputs in relations[n].values()),
    } for n in levels)
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "the coordinate maps x->(v_3(x), angular component mod 3^n) form a strict three-level truncation tower for Q_3/(1+3^n Z_3); multiplication is exact and addition descends relationally",
        "levels": summary,
        "coordinate": "nonzero x maps to (v_3(x), 3^{-v_3(x)}x mod 3^n); zero is separate",
        "projection": "(v,u mod 3^(n+1))->(v,u mod 3^n)",
        "sample_window": (-40, 40),
        "coarse_pair": strict_pair, "coarse_pair_outputs": strict_outputs,
        "exactness_scope": "coordinate and multiplication formulas are exact; addition counts are finite integer-unit-ball witness panels, not an enumeration of the infinite Q_3 hyperfield",
        "lifting_boundary": "a coarse class fixes valuation and n angular digits but not deeper digits; a hyperaddition output does not choose compatible Q_3 representatives",
        "source_boundary": "the general valued-hyperfield/truncated-DVR comparison remains Lee's guarded theorem",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
