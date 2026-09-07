"""Work 1813: exact precision-budget comparison for H_n and Z_3/(3^N)."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_hyperfield_truncation_tower import shadow, valuation

IDENTIFIER = "Coh_poly/work1813-truncated-DVR-precision-comparison/v1"
ARCHIVE_PATH = "evidence/truncated-DVR-precision-comparison-v1.json"
P = 3


def residue(value, length): return value % (P ** length)


def recover_shadow_from_residue(value_mod, length, angular_precision):
    if value_mod == 0:
        return None
    v = valuation(value_mod)
    if v + angular_precision > length:
        return None
    return (v, (value_mod // (P ** v)) % (P ** angular_precision))


def build(write=False):
    n = 2
    shallow_pair = (9, 36)       # valuation two, units 1 and 4 mod 9
    coarse_pair = (1, 10)        # same H_2 class, distinct mod 27
    recoverable = tuple(x for x in range(1, 81)
                        if valuation(x) + n <= 4)
    checks = {
        "H2_separates_units_at_valuation_two": shadow(shallow_pair[0], n) != shadow(shallow_pair[1], n),
        "length_three_DVR_does_not": residue(shallow_pair[0], 3) == residue(shallow_pair[1], 3),
        "length_four_DVR_does": residue(shallow_pair[0], 4) != residue(shallow_pair[1], 4),
        "N_at_least_v_plus_n_recovers_shadow": all(
            recover_shadow_from_residue(residue(x, 4), 4, n) == shadow(x, n)
            for x in recoverable),
        "H2_identifies_one_and_ten": shadow(coarse_pair[0], n) == shadow(coarse_pair[1], n),
        "length_three_DVR_separates_one_and_ten": residue(coarse_pair[0], 3) != residue(coarse_pair[1], 3),
        "Hn_does_not_recover_long_DVR_residue": shadow(1, 2) == shadow(10, 2) and residue(1, 3) != residue(10, 3),
        "truncation_budget_is_diagonal": all(valuation(x) + n <= 4 for x in recoverable),
        "ring_addition_retained_by_DVR": residue(10 + 26, 3) == (residue(10, 3) + residue(26, 3)) % 27,
        "ring_multiplication_retained_by_DVR": residue(10 * 26, 3) == (residue(10, 3) * residue(26, 3)) % 27,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "on an integral valuation-v stratum, a length-N truncated DVR residue recovers n angular hyperfield digits only when N>=v+n; neither fixed truncation forgetfully determines the other outside that budget",
        "prime": 3, "angular_precision_n": n,
        "precision_budget": "DVR length N >= valuation v + angular precision n",
        "DVR_too_shallow_panel": {"values": shallow_pair,
                                  "H2": tuple(shadow(x, n) for x in shallow_pair),
                                  "R3": tuple(residue(x, 3) for x in shallow_pair),
                                  "R4": tuple(residue(x, 4) for x in shallow_pair)},
        "hyperfield_too_coarse_panel": {"values": coarse_pair,
                                        "H2": tuple(shadow(x, n) for x in coarse_pair),
                                        "R3": tuple(residue(x, 3) for x in coarse_pair)},
        "recoverable_R4_samples": len(recoverable),
        "structural_difference": "R_N retains a finite local ring and additive extensions; H_n retains an unbounded valuation coordinate and n normalized angular digits with relational addition",
        "Lee_boundary": "this precision lemma is a finite coordinate check, not Lee's categorical reconstruction/lifting theorem, which retains completeness, ramification, residue-field, and depth hypotheses",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
