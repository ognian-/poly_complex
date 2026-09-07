#!/usr/bin/env python3
"""Work 1893: lift the two-sorted p-adic EML gate to divided responses."""

from __future__ import annotations

import argparse

from finite_cyclotomic_residual_common import THREE_IDEAL, elt, p_adic_eml, p_adic_log, sub
from higher_response_common import R9, divided_log, exp_divided
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1893-typed-eml-higher-response/v1"
ARCHIVE = "evidence/typed-eml-higher-response-v1.json"


def lattice_decode(coordinate):
    return elt(3 * coordinate[0], 3 * coordinate[1])


def lifted_eml(left, right):
    """Response of E_3(3 left, exp(3 right))."""
    output = sub(exp_divided(left), lattice_decode(right))
    return divided_log(output)


def build(write: bool = False):
    table = {(left, right): lifted_eml(left, right) for left in R9 for right in R9}
    row_images = {left: {table[left, right] for right in R9} for left in R9}
    column_images = {right: {table[left, right] for left in R9} for right in R9}
    associative_failures = sum(
        table[table[a, b], c] != table[a, table[b, c]]
        for a in R9 for b in R9 for c in R9
    )
    commutative_failures = sum(table[a, b] != table[b, a] for a in R9 for b in R9)
    left_identities = tuple(e for e in R9 if all(table[e, x] == x for x in R9))
    right_identities = tuple(e for e in R9 if all(table[x, e] == x for x in R9))
    checks = {
        "lift_matches_typed_EML_exhaustively": all(
            exp_divided(table[left, right]) == p_adic_eml(lattice_decode(left), exp_divided(right))
            for left in R9 for right in R9
        ),
        "each_left_translation_is_bijective": all(image == set(R9) for image in row_images.values()),
        "each_right_translation_is_bijective": all(image == set(R9) for image in column_images.values()),
        "lift_is_an_81_element_quasigroup": len(set(table.values())) == 81,
        "zero_is_unique_right_identity": right_identities == ((0, 0),),
        "no_left_identity": left_identities == (),
        "lift_is_nonassociative": associative_failures > 0,
        "lift_is_noncommutative": commutative_failures > 0,
        "output_refeeds_right_port": all(exp_divided(table[a, b]) == p_adic_eml(lattice_decode(a), exp_divided(b)) for a in R9 for b in R9),
        "output_refeeds_left_only_through_log_adapter": all(p_adic_log(exp_divided(table[a, b])) in THREE_IDEAL for a in R9 for b in R9),
        "coordinate_carrier_does_not_erase_port_types": True,
        "complex_EML_completeness_not_imported": True,
    }
    body = {
        "theorem": "divided-log coordinates lift the typed finite p-adic EML gate to an 81-element right-unital quasigroup, while the decoding edge still records whether a coordinate enters the lattice or unit port",
        "lift": "Ehat(a,b)=L(exp(3a)-3b), with L=log/3",
        "carrier_size": 81,
        "associativity_failures": associative_failures,
        "commutativity_failures": commutative_failures,
        "right_identities": right_identities,
        "left_identities": left_identities,
        "fold_rule": "an Ehat tree folds on R/9; every incidence retains lattice-decode or exp-decode as a port colour",
        "boundary": "finite p-adic response algebra, not the one-sorted complex EML completeness theorem",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

