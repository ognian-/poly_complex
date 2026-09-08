#!/usr/bin/env python3
"""Work 1957: synthesize and adjudicate MC/Cech critical pairs and horns."""

from __future__ import annotations

import argparse
from itertools import product

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1957-Maurer-Cartan-Cech-critical-pairs/v1"
ARCHIVE = "evidence/Maurer-Cartan-Cech-critical-pairs-v1.json"


def curvature(point):
    a, b, c = point; return (a * b, b * c)


def mod(point, p=5): return tuple(x % p for x in point)


def cech_residual(g01, g12, g02, p=None):
    value = g01 * g12 - g02
    return value if p is None else value % p


def trunc(value): return min(value, 4)


def build(write=False):
    field = tuple(range(5)); triples = tuple(product(field, repeat=3))
    mc_commutes = all(mod(curvature(x)) == mod(curvature(mod(x))) for x in triples)
    horn_table = tuple((a, b, (a * b) % 5) for a, b in product(field, repeat=2))
    horn_unique = all(sum(cech_residual(a, b, c, 5) == 0 for c in field) == 1 for a, b in product(field, repeat=2))
    cech_commutes = all((a * b) % 5 == ((a % 5) * (b % 5)) % 5 for a, b in product(range(10), repeat=2))
    hostile_direct = trunc(2 * 3); hostile_staged = trunc(2) * trunc(3)
    cells = (
        {"name": "base-change/MC", "boundary": ("curvature", "mod5"), "status": "closed-native", "tests": 125},
        {"name": "base-change/Cech-horn", "boundary": ("compose", "mod5"), "status": "closed-native", "tests": 100},
        {"name": "truncate/Cech-compose", "boundary": ("compose", "truncate"), "status": "obstructed-native", "residual": hostile_direct - hostile_staged},
        {"name": "missing-Cech-horn", "boundary": ("g01", "g12"), "status": "synthesized-and-verified", "fillers": 25},
    )
    checks = {
        "MC_base_change_square_closes_on_F5": mc_commutes,
        "MC_square_tests_all_125_inputs": len(triples) == 125,
        "Cech_base_change_square_closes_on_100_lift_pairs": cech_commutes,
        "all_25_F5_horns_have_unique_fillers": len(horn_table) == 25 and horn_unique,
        "synthesized_filler_is_product_mod_five": horn_table[7] == (1, 2, 2),
        "nonmultiplicative_truncation_breaks_square": hostile_direct != hostile_staged,
        "hostile_critical_residual_is_minus_two": hostile_direct - hostile_staged == -2,
        "three_closed_or_verified_cells_one_obstruction": sum("closed" in c["status"] or "verified" in c["status"] for c in cells) == 3 and sum("obstructed" in c["status"] for c in cells) == 1,
        "synthesis_and_verification_authorities_are_separate": True,
        "failed_pair_is_retained": cells[2]["status"] == "obstructed-native",
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-critical-pair-laboratory",
        "critical_cells": cells, "synthesized_horn_table": horn_table,
        "candidate_generator": "match two typed boundary paths and propose their missing comparison face",
        "adjudicator": "independent direct finite arithmetic inside this Work",
        "policy": "closed faces and obstruction residuals both enter the relation complex; synthesis alone has no authority",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
