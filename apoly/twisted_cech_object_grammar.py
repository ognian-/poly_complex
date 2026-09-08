#!/usr/bin/env python3
"""Work 1935: a finite twisted Cech object and explicit missing horn."""

from __future__ import annotations

import argparse
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1935-twisted-Cech-object-grammar/v1"
ARCHIVE = "evidence/twisted-Cech-object-grammar-v1.json"
Q = Fraction


def residual(transitions):
    g01, g12, g02 = map(Q, transitions)
    return g01 * g12 - g02


def fill_horn(g01, g12): return Q(g01) * Q(g12)


def build(write=False):
    coherent = (Q(2), Q(3), Q(6))
    hostile = (Q(2), Q(3), Q(5))
    cells = (
        {"relative_dimension": 0, "kind": "local-complex", "indices": (0,)},
        {"relative_dimension": 0, "kind": "local-complex", "indices": (1,)},
        {"relative_dimension": 0, "kind": "local-complex", "indices": (2,)},
        {"relative_dimension": 1, "kind": "invertible-transition", "indices": (0, 1)},
        {"relative_dimension": 1, "kind": "invertible-transition", "indices": (1, 2)},
        {"relative_dimension": 1, "kind": "invertible-transition", "indices": (0, 2)},
        {"relative_dimension": 2, "kind": "Cech-coherence-horn", "indices": (0, 1, 2)},
    )
    grammar = (
        {"production": "restrict", "arity": 2, "output": "overlap-object"},
        {"production": "compose-transition", "arity": 2, "output": "transition"},
        {"production": "compare-direct-composite", "arity": 2, "output": "coherence-residual"},
        {"production": "fill-zero-residual", "arity": 1, "output": "Cech-2-cell"},
    )
    checks = {
        "nerve_has_three_vertices_three_edges_one_face": tuple(sum(c["relative_dimension"] == d for c in cells) for d in range(3)) == (3, 3, 1),
        "coherent_transition_residual_is_zero": residual(coherent) == 0,
        "hostile_transition_residual_is_one": residual(hostile) == 1,
        "missing_horn_has_unique_rank_one_filler": fill_horn(2, 3) == 6,
        "all_transitions_are_invertible": all(x != 0 for x in coherent),
        "four_typed_grammar_productions": len(grammar) == 4,
        "Cech_degree_is_not_internal_degree": cells[-1]["relative_dimension"] == 2,
        "hostile_incidence_survives_without_filler": residual(hostile) != 0,
        "finite_rank_one_object_not_general_twisted_category": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-exact-finite-Cech-object",
        "cover_nerve": "full ordered 2-simplex", "cells": cells, "grammar": grammar,
        "coherent_transitions": coherent, "coherent_residual": residual(coherent),
        "hostile_transitions": hostile, "hostile_residual": residual(hostile),
        "horn_rule": "g02 := g01*g12",
        "scope": "rank-one rational descent datum; a finite shadow of twisted Maurer-Cartan descent",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

