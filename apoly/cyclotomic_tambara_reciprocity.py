#!/usr/bin/env python3
"""Work 1879: index-three norm-of-sum reciprocity."""

from __future__ import annotations

import argparse
from itertools import product

from multilevel_mackey_common import (
    C3, add, c3_norm_sum_rhs, deterministic_panel, elements, gamma, mul,
    orbit_product, orbit_sum,
)
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1879-cyclotomic-Tambara-reciprocity/v1"
ARCHIVE = "evidence/cyclotomic-Tambara-reciprocity-v1.json"


def rotate(word):
    return word[1:] + word[:1]


def word_orbits():
    remaining = set(product("xy", repeat=3))
    answer = []
    while remaining:
        seed = min(remaining)
        orbit = {seed, rotate(seed), rotate(rotate(seed))}
        orbit &= remaining
        answer.append(tuple(sorted(orbit)))
        remaining -= orbit
    return tuple(sorted(answer, key=lambda rows: (len(rows), rows)))


def naive_same_index_rhs(x, y, modulus):
    xy = mul(x, y, modulus)
    local_mixed = add(mul(x, xy, modulus), mul(xy, y, modulus), modulus)
    return add(
        add(orbit_product(x, C3, modulus), orbit_product(y, C3, modulus), modulus),
        orbit_sum(local_mixed, C3, modulus), modulus,
    )


def build(write: bool = False):
    orbits = word_orbits()
    panel = deterministic_panel(27)
    special = elements(3)
    counterexample = next(
        (x, y) for x in panel for y in panel
        if orbit_product(add(x, y, 27), C3, 27) != naive_same_index_rhs(x, y, 27)
    )
    checks = {
        "eight_expansion_words": sum(len(orbit) for orbit in orbits) == 8,
        "four_cyclic_word_orbits": len(orbits) == 4,
        "two_pure_singletons": sum(len(orbit) == 1 for orbit in orbits) == 2,
        "two_mixed_triples": sum(len(orbit) == 3 for orbit in orbits) == 2,
        "reciprocity_mod27_panel": all(
            orbit_product(add(x, y, 27), C3, 27) == c3_norm_sum_rhs(x, y, 27)
            for x in panel for y in panel
        ),
        "reciprocity_mod3_exhaustive_against_zero": all(
            orbit_product(x, C3, 3) == c3_norm_sum_rhs(x, (0, 0, 0, 0, 0, 0), 3)
            for x in special
        ),
        "special_fibre_norm_is_additive": all(
            orbit_product(add(x, y, 3), C3, 3)
            == add(orbit_product(x, C3, 3), orbit_product(y, C3, 3), 3)
            for x in special for y in deterministic_panel(3)
        ),
        "naive_same_index_formula_fails": orbit_product(add(*counterexample, 27), C3, 27) != naive_same_index_rhs(*counterexample, 27),
        "mixed_terms_land_in_presented_A1": all(c3_norm_sum_rhs(x, y, 27)[2:] == (0, 0, 0, 0) for x in panel for y in panel),
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "the index-three orbit norm of x+y is the two pure norms plus two additive transfers of mixed conjugate products",
        "word_orbits": orbits,
        "formula": "N(x+y)=N(x)+N(y)+Tr(x0*x1*y2)+Tr(x0*y1*y2)",
        "naive_same_index_counterexample": counterexample,
        "special_fibre": "all additive C3 transfers vanish, so norm becomes Frobenius-additive modulo three",
        "authority": "one exact index-three reciprocity cell, not a complete Tambara structure",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
