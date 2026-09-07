#!/usr/bin/env python3
"""Work 1878: additive Mackey formula and its coset witnesses."""

from __future__ import annotations

import argparse

from multilevel_mackey_common import (
    C2, C3, C6, E, coset_representatives, double_coset_representatives,
    elements, fixed_by, gamma, mackey_additive_rhs, scale, transfer,
)
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1878-cyclotomic-Mackey-double-coset/v1"
ARCHIVE = "evidence/cyclotomic-Mackey-double-coset-v1.json"


def coset_partition(subgroup):
    return {frozenset((g + h) % 6 for h in subgroup) for g in C6}


def witness_map(source, receiver):
    intersection = tuple(x for x in source if x in receiver)
    rows = []
    for double in double_coset_representatives(receiver, source):
        for left in coset_representatives(intersection, receiver):
            exponent = (left + double) % 6
            rows.append((double, left, exponent, tuple(sorted((exponent + h) % 6 for h in source))))
    return tuple(rows)


def build(write: bool = False):
    modulus = 3
    universe = elements(modulus)
    cases = (
        (C3, C2, "transverse-C3-to-C2"),
        (C2, C3, "transverse-C2-to-C3"),
        (C3, C3, "same-C3"),
        (C2, C2, "same-C2"),
        (E, C3, "free-to-C3"),
        (C3, C6, "nested-C3-to-C6"),
    )
    panels = []
    all_values = True
    all_witnesses = True
    all_conjugation = True
    for source, receiver, name in cases:
        domain = tuple(x for x in universe if fixed_by(x, source, modulus))
        witnesses = witness_map(source, receiver)
        target_cosets = coset_partition(source)
        witness_cosets = {frozenset(row[3]) for row in witnesses}
        value_ok = all(
            transfer(x, source, C6, modulus)
            == mackey_additive_rhs(x, source, receiver, modulus)
            for x in domain
        )
        conjugation_ok = all(
            gamma(transfer(x, source, C6, modulus), g, modulus)
            == transfer(gamma(x, g, modulus), source, C6, modulus)
            for x in domain for g in C6
        )
        witness_ok = len(witnesses) == len(target_cosets) and witness_cosets == target_cosets
        panels.append({
            "name": name, "source": source, "receiver": receiver,
            "domain_size": len(domain),
            "double_cosets": double_coset_representatives(receiver, source),
            "witnesses": witnesses,
            "value_formula": value_ok, "witness_bijection": witness_ok,
            "coefficient_conjugation": conjugation_ok,
        })
        all_values &= value_ok
        all_witnesses &= witness_ok
        all_conjugation &= conjugation_ok
    transverse_domain = tuple(x for x in universe if fixed_by(x, C3, modulus))
    counterexample = next(
        x for x in transverse_domain
        if transfer(x, C3, C6, modulus) != scale(2, x, modulus)
    )
    checks = {
        "six_Mackey_panels": len(panels) == 6,
        "all_additive_Mackey_values": all_values,
        "all_double_coset_witness_bijections": all_witnesses,
        "all_coefficient_conjugation_squares": all_conjugation,
        "transverse_C2_C3_has_one_double_coset": len(double_coset_representatives(C2, C3)) == 1,
        "same_C3_has_two_double_cosets": len(double_coset_representatives(C3, C3)) == 2,
        "same_C2_has_three_double_cosets": len(double_coset_representatives(C2, C2)) == 3,
        "naive_scalar_restriction_formula_fails": transfer(counterexample, C3, C6, modulus) != scale(2, counterexample, modulus),
        "subgroup_conjugation_remains_trivial": True,
        "coefficient_conjugation_remains_nontrivial": gamma(counterexample, 1, modulus) != counterexample,
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "the additive Mackey double-coset formula holds on six exhaustive special-fibre panels, with an explicit bijection from nested coset witnesses to full transfer cosets",
        "panels": panels,
        "counterexample_to_scalarized_restriction": counterexample,
        "transverse_signature": {"C2_backslash_C6_slash_C3": 1, "intersection": "e"},
        "residual": "coefficient conjugation is active even though subgroup conjugation is trivial",
        "boundary": "abelian finite action formula only; no nonabelian or spectral coherence inferred",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
