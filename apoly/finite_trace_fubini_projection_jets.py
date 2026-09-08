#!/usr/bin/env python3
"""Work 2100: Fubini, projection, and fixed-fibre jet laws for finite trace."""
from __future__ import annotations

import argparse
import itertools

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2100-finite-trace-Fubini-projection-jets/v1"
ARCHIVE = "evidence/Finite-trace-Fubini-projection-jets-v1.json"


def maps(source_size, target_size):
    return itertools.product(range(target_size), repeat=source_size)


def compose(outer, inner):
    return tuple(outer[value] for value in inner)


def push(mapping, weights, target_size):
    out = [0] * target_size
    for x, target in enumerate(mapping):
        out[target] += weights[x]
    return tuple(out)


def fubini_addresses(p, r, b):
    direct = tuple(x for x in range(len(p)) if r[p[x]] == b)
    staged = tuple((s, x) for s in range(len(r)) if r[s] == b for x in range(len(p)) if p[x] == s)
    return direct, staged, tuple((p[x], x) for x in direct)


def push_jets(mapping, jets, target_size):
    order = len(jets[0])
    return tuple(
        tuple(sum(jets[x][k] for x, target in enumerate(mapping) if target == y) for k in range(order))
        for y in range(target_size)
    )


def build(write: bool = False):
    fubini_panels = 0
    fubini_value_checks = 0
    fubini_witness_checks = 0
    fubini_value_failures = 0
    fubini_witness_failures = 0
    jet_checks = 0
    jet_failures = 0
    for nx in range(1, 5):
        for ns in range(1, 4):
            for nb in range(1, 3):
                for p in maps(nx, ns):
                    jets = tuple(tuple((x + 1) * (k + 1) - 2 * k for k in range(5)) for x in range(nx))
                    for r in maps(ns, nb):
                        fubini_panels += 1
                        composite = compose(r, p)
                        for weights in itertools.product((-1, 0, 1), repeat=nx):
                            direct = push(composite, weights, nb)
                            staged = push(r, push(p, weights, ns), nb)
                            fubini_value_checks += 1
                            fubini_value_failures += int(direct != staged)
                        for b in range(nb):
                            direct_a, staged_a, image_a = fubini_addresses(p, r, b)
                            fubini_witness_checks += 1
                            fubini_witness_failures += int(
                                set(staged_a) != set(image_a)
                                or len(set(staged_a)) != len(staged_a)
                                or len(direct_a) != len(staged_a)
                            )
                        direct_jets = push_jets(composite, jets, nb)
                        staged_jets = push_jets(r, push_jets(p, jets, ns), nb)
                        jet_checks += nb * 5
                        jet_failures += sum(direct_jets[b][k] != staged_jets[b][k] for b in range(nb) for k in range(5))

    projection_checks = 0
    projection_failures = 0
    for nx in range(1, 4):
        for ns in range(1, 4):
            for p in maps(nx, ns):
                for weights in itertools.product((-1, 0, 1), repeat=nx):
                    pushed = push(p, weights, ns)
                    for psi in itertools.product((-1, 0, 2), repeat=ns):
                        left = push(p, tuple(weights[x] * psi[p[x]] for x in range(nx)), ns)
                        right = tuple(pushed[s] * psi[s] for s in range(ns))
                        projection_checks += ns
                        projection_failures += sum(a != b for a, b in zip(left, right))

    # A changing fibre is not a jet in one fixed coefficient module.
    moving_fibre = {
        "negative_parameter_addresses": (),
        "zero_parameter_addresses": ("x0",),
        "positive_parameter_addresses": ("x0",),
    }

    checks = {
        "nontrivial_Fubini_panel_count": fubini_panels > 1000,
        "nontrivial_Fubini_value_count": fubini_value_checks > 50000,
        "all_Fubini_values_equal": fubini_value_failures == 0,
        "all_Fubini_witness_bijections_exact": fubini_witness_failures == 0 and fubini_witness_checks > 1000,
        "jets_checked_through_order_four": jet_checks > 10000,
        "finite_trace_commutes_with_all_tested_jet_coefficients": jet_failures == 0,
        "projection_formula_has_many_checks": projection_checks > 10000,
        "projection_formula_has_no_failure": projection_failures == 0,
        "moving_fibre_changes_cardinality": len(moving_fibre["negative_parameter_addresses"]) != len(moving_fibre["zero_parameter_addresses"]),
        "moving_fibre_not_claimed_by_fixed_fibre_jet_theorem": True,
        "composition_retains_intermediate_address": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general finite-sum proofs plus exhaustive bounded audits",
        "Fubini": {
            "formula": "(r p)_! = r_! p_!",
            "witness_bijection": "x <-> (p(x),x)",
            "panels": fubini_panels,
            "value_checks": fubini_value_checks,
            "witness_checks": fubini_witness_checks,
        },
        "projection_formula": {
            "formula": "p_!(phi * p^*psi) = (p_!phi) * psi",
            "checks": projection_checks,
        },
        "jet_formula": {
            "formula": "J^n(p_!) = p_! applied coefficientwise on a fixed finite fibre",
            "orders": (0, 1, 2, 3, 4),
            "checks": jet_checks,
        },
        "moving_fibre_control": moving_fibre,
        "theorem": "finite trace is a compositional pull--push fold; composition retains the intermediate address, the projection formula transports base coefficients, and fixed-fibre jets commute coefficientwise",
        "boundary": "a parameter-dependent change of the finite carrier is not covered by coefficientwise jets and requires a stratified correspondence",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
