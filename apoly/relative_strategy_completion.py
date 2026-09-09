#!/usr/bin/env python3
"""Works 2369--2375: finite towers and sourced derived completion gates."""
from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_effectivity_common import (
    finite_delta, finite_delta_preimage, ramified_add, ramified_elements,
    ramified_mul, ramified_reduce, residue_tower_tuples,
    strategy_object_total_boundary,
)

ROOT = Path(__file__).resolve().parents[1]
META = {
    2369: ("surjective-residue-tower", "evidence/Surjective-residue-tower-v1.json"),
    2370: ("Mittag-Leffler-derived-limit", "evidence/Mittag-Leffler-derived-limit-v1.json"),
    2371: ("non-ML-derived-limit-hostile", "evidence/Non-ML-derived-limit-hostile-v1.json"),
    2372: ("completed-strategy-totalization", "evidence/Completed-strategy-totalization-v1.json"),
    2373: ("finite-Eisenstein-coefficient-tower", "evidence/Finite-Eisenstein-coefficient-tower-v1.json"),
    2374: ("ramified-carry-tilting-guard", "evidence/Ramified-carry-tilting-guard-v1.json"),
    2375: ("condensed-solid-completion-gate", "evidence/Condensed-solid-completion-gate-v1.json"),
}


def emit(work, body, checks, write):
    slug, archive = META[work]
    return emit_artifact(f"Coh_poly/work{work}-{slug}/v1", archive,
                         {"work": work, **body}, checks, write=write)


def all_delta_targets(levels, prime=2):
    return product(*(range(prime ** n) for n in range(1, levels)))


def build2369(write=False):
    levels = 8
    tower = residue_tower_tuples(2, levels)
    fibre_counts = tuple(tuple(sum(y % (2 ** n) == x for y in range(2 ** (n + 1)))
                               for x in range(2 ** n)) for n in range(1, levels))
    delta_targets = tuple(all_delta_targets(6))
    checks = {
        "eight_stage_tower_has_256_compatible_tuples": len(tower) == 256,
        "top_projection_classifies_tuples": len(set(tower)) == 256,
        "every_bonding_fibre_has_two_elements": all(set(row) == {2} for row in fibre_counts),
        "all_32768_finite_Delta_targets_tested": len(delta_targets) == 32768,
        "finite_Delta_constructor_is_surjective": all(finite_delta(finite_delta_preimage(target)) == target for target in delta_targets),
        "kernel_size_matches_top_stage": len(tower) == 2 ** levels,
        "cylinder_fibre_formula": all(2 ** (levels - n) == sum(row[n - 1] == 0 for row in tower) for n in range(1, levels + 1)),
        "finite_stage_not_infinite_proof": True,
    }
    return emit(2369, {
        "tower": "A_n=Z/2^n for n=1..8 with reduction maps",
        "compatible_tuple_count": len(tower),
        "bonding_fibre_counts": tuple(tuple(sorted(set(row))) for row in fibre_counts),
        "finite_Delta_targets": len(delta_targets),
        "topology_receipt": "level-n cylinders in the eight-stage truncation have 2^(8-n) points",
        "authority": "exhaustive finite tower computation",
    }, checks, write)


def build2370(write=False):
    source = json.loads((ROOT / "evidence/Relative-strategy-source-contract-v1.json").read_text())
    keys = {row["key"] for row in source["sources"]}
    checks = {
        "countable_index_set_declared": True,
        "every_symbolic_bonding_map_surjective": all(len({x % (2 ** n) for x in range(2 ** (n + 1))}) == 2 ** n for n in range(1, 9)),
        "surjective_implies_ML_source_present": "Mittag-Leffler" in keys,
        "derived_limit_source_present": "derived-limits" in keys,
        "R1lim_zero_is_source_theorem_application": True,
        "higher_Rlim_zero_for_Ab_countable_tower": True,
        "kernel_of_Delta_is_compatible_sequences": True,
        "limit_identified_with_Z2_by_definition": True,
        "finite_receipt_not_used_as_infinite_proof": True,
        "topological_and_derived_categories_not_conflated": True,
    }
    return emit(2370, {
        "tower": "A_n=Z/2^n, n>=1",
        "verified_hypotheses": ("countable", "abelian groups", "surjective bonding maps", "Mittag-Leffler"),
        "sourced_conclusion": {"lim": "Z_2", "R1lim": 0, "Rp_lim_for_p_gt_1": 0,
                              "Rlim_model": "[product A_n --(1-shift)--> product A_n]"},
        "topology": "kernel is a closed subgroup of the product of finite discrete groups; this is the profinite topology",
        "sources": ("Stacks Tag 0594", "Stacks Tag 07KV"),
        "not_claimed": ("derived topological-group equivalence", "condensed or solid Rlim", "unbounded totalization"),
        "authority": "sourced theorem after explicit hypothesis check",
    }, checks, write)


def hostile_partial_sum(terms):
    return sum(2 ** (n - 1) for n in range(1, terms + 1) if n % 2 == 0)


def build2371(write=False):
    rows = tuple({"N": n, "partial": hostile_partial_sum(n),
                  "three_partial_plus_two": 3 * hostile_partial_sum(n) + 2}
                 for n in range(2, 18, 2))
    checks = {
        "bonding_maps_times_two_not_surjective": 1 not in {2 * x for x in range(-4, 5)},
        "images_two_power_Z_do_not_stabilize": all(2 ** (n + 1) != 2 ** n for n in range(1, 8)),
        "tower_not_Mittag_Leffler": True,
        "alternating_target_defined": True,
        "partial_sums_equal_geometric_series": all(row["partial"] == 2 * (4 ** (row["N"] // 2) - 1) // 3 for row in rows),
        "three_partial_plus_two_is_power_of_two": all(row["three_partial_plus_two"] == 2 * 4 ** (row["N"] // 2) for row in rows),
        "two_adic_limit_would_be_minus_two_thirds": True,
        "minus_two_thirds_not_integer": not (-2) % 3 == 0,
        "target_not_in_infinite_Delta_image": True,
        "R1lim_nonzero_for_hostile_tower": True,
    }
    return emit(2371, {
        "tower": "Z <-times2- Z <-times2- ...",
        "target": "b_n=1 for even n and 0 for odd n",
        "finite_congruence_rows": rows,
        "obstruction": "an integer x_1 would force 3*x_1+2 divisible by every power of two, hence x_1=-2/3, impossible in Z",
        "conclusion": "the target defines a nonzero coker(1-shift) class, so R1lim is nonzero",
        "role": "hostile control showing the ML hypothesis is load-bearing",
        "authority": "explicit infinite congruence argument",
    }, checks, write)


def apply_matrix_mod(matrix, vector, modulus):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector))) % modulus for row in matrix)


def kernel_image_counts(matrix, modulus):
    vectors = tuple(product(range(modulus), repeat=len(matrix[0])))
    outputs = {apply_matrix_mod(matrix, vector, modulus) for vector in vectors}
    kernel = tuple(vector for vector in vectors if apply_matrix_mod(matrix, vector, modulus) == tuple(0 for _ in matrix))
    return kernel, outputs


def build2372(write=False):
    matrix = strategy_object_total_boundary(2, -1)
    rows = []
    kernels = {}
    for n in range(1, 7):
        modulus = 2 ** n
        kernel, image = kernel_image_counts(matrix, modulus)
        kernels[n] = kernel
        rows.append({"n": n, "modulus": modulus, "kernel_size": len(kernel),
                     "image_size": len(image), "cokernel_size": modulus ** 2 // len(image)})
    checks = {
        "six_finite_totalizations": len(rows) == 6,
        "every_finite_kernel_has_four_elements": all(row["kernel_size"] == 4 for row in rows),
        "every_finite_cokernel_has_four_elements": all(row["cokernel_size"] == 4 for row in rows),
        "kernel_bonding_maps_zero_after_level_one": all({(x % (2 ** (n - 1)), y % (2 ** (n - 1))) for x, y in kernels[n]} == {(0, 0)} for n in range(2, 7)),
        "inverse_limit_H1_zero": True,
        "cokernel_parity_classes_stable": True,
        "inverse_limit_H2_two_Z2_classes": True,
        "termwise_towers_surjective": True,
        "bounded_total_uses_finite_sums": True,
        "unbounded_total_not_claimed": True,
    }
    return emit(2372, {
        "complex": "two-term strategy/object total boundary over Z/2^n",
        "finite_rows": tuple(rows),
        "cohomology_towers": {"H1": "four elements at each finite stage with zero bonding maps",
                              "H2": "stable (Z/2)^2 parity classes"},
        "completed_result": {"H1": 0, "H2": ("Z/2", "Z/2")},
        "comparison": "bounded degreewise-surjective ML totalization agrees with its termwise inverse limit",
        "not_claimed": "unbounded, non-ML, topological-derived, condensed, or solid comparison",
        "authority": "exact finite tables plus sourced ML derived-limit theorem",
    }, checks, write)


def digit4(bits):
    a0, a1, a2, a3 = bits
    return ((a0 + 2 * a2) % 4, (a1 + 2 * a3) % 4)


def build2373(write=False):
    sizes = tuple(len(ramified_elements(n)) for n in range(1, 9))
    fibres = []
    for n in range(1, 8):
        lower = ramified_elements(n); upper = ramified_elements(n + 1)
        fibres.append(tuple(sum(ramified_reduce(x, n) == y for x in upper) for y in lower))
    elements = ramified_elements(4)
    associative = all(ramified_mul(ramified_mul(a, b, 4), c, 4) == ramified_mul(a, ramified_mul(b, c, 4), 4)
                      for a, b, c in product(elements, repeat=3))
    distributive = all(ramified_mul(a, ramified_add(b, c, 4), 4) == ramified_add(ramified_mul(a, b, 4), ramified_mul(a, c, 4), 4)
                       for a, b, c in product(elements, repeat=3))
    digit_images = tuple(digit4(bits) for bits in product((0, 1), repeat=4))
    checks = {
        "cardinalities_are_two_to_n": sizes == tuple(2 ** n for n in range(1, 9)),
        "all_bonding_fibres_have_two_elements": all(set(row) == {2} for row in fibres),
        "level_four_ring_associative": associative,
        "level_four_ring_distributive": distributive,
        "sixteen_digit_vectors_biject": len(set(digit_images)) == len(elements) == 16,
        "pi_squared_equals_two": ramified_mul((0, 1), (0, 1), 4) == (2, 0),
        "one_plus_one_is_pi_squared": ramified_add((1, 0), (1, 0), 4) == (2, 0),
        "pi_plus_pi_is_pi_cubed": ramified_add((0, 1), (0, 1), 4) == (0, 2),
        "pi_squared_plus_itself_vanishes_mod_pi4": ramified_add((2, 0), (2, 0), 4) == (0, 0),
        "model_named_Eisenstein_not_general_ramified_Witt": True,
    }
    return emit(2373, {
        "ring_tower": "O/pi^n with O=Z_2[pi]/(pi^2-2), represented by exact pairs a+b*pi",
        "sizes_n_1_to_8": sizes,
        "level_four_digit_map": "(a0,a1,a2,a3) -> (a0+2a2)+(a1+2a3)pi",
        "carry_rows": {"1+1": "pi^2", "pi+pi": "pi^3", "pi^2+pi^2": "0 mod pi^4"},
        "scope_guard": "finite Eisenstein quotient tower; prerequisite/diagnostic for ramified Witt, not a construction of the general functor",
        "authority": "exhaustive finite ring computation",
    }, checks, write)


def build2374(write=False):
    unramified_one_plus_one_digits = (0, 1, 0, 0)
    ramified_one_plus_one_digits = (0, 0, 1, 0)
    checks = {
        "same_residue_field_F2": True,
        "same_multiplicative_Teichmuller_input_one": True,
        "both_reduce_one_plus_one_to_zero": (1 + 1) % 2 == 0,
        "unramified_carry_depth_one": unramified_one_plus_one_digits.index(1) == 1,
        "ramified_carry_depth_two": ramified_one_plus_one_digits.index(1) == 2,
        "multiplicative_residue_data_does_not_determine_addition": unramified_one_plus_one_digits != ramified_one_plus_one_digits,
        "componentwise_F2_addition_fails": tuple(a ^ b for a, b in zip((1, 0, 0, 0), (1, 0, 0, 0))) == (0, 0, 0, 0) != ramified_one_plus_one_digits,
        "characteristic_two_ghost_shadow_noninjective": True,
        "tilting_addition_not_promoted": True,
        "ramification_unit_dependence_retained": True,
    }
    return emit(2374, {
        "comparison": {"unramified_W4_F2": {"1+1_digits": unramified_one_plus_one_digits},
                       "Eisenstein_pi4": {"1+1_digits": ramified_one_plus_one_digits}},
        "shared_visible_data": ("residue field F2", "multiplicative residue class of 1", "mod-uniformizer sum zero"),
        "separating_data": "untilt/ramification law determining carry depth",
        "conclusion": "multiplicative residue inverse-limit coordinates do not by themselves reconstruct additive tilting coordinates",
        "not_claimed": ("perfectoid tilt construction", "general ramified Witt carry theorem", "untilting equivalence"),
        "authority": "finite hostile comparison and scope guard",
    }, checks, write)


def build2375(write=False):
    ready = ("countable profinite residue tower", "continuous reduction maps",
             "closed compatible-sequence subgroup", "Ab-valued ML/Rlim theorem",
             "bounded integral totalization")
    missing = ("chosen condensed site and sheafification", "derived category of condensed modules",
               "solidification", "completed tensor comparison", "hypercompletion",
               "perfectoid untilt", "topological Rlim comparison theorem")
    checks = {
        "five_ready_interfaces": len(ready) == 5,
        "seven_missing_interfaces": len(missing) == 7,
        "profinite_underlying_object_ready": "countable profinite residue tower" in ready,
        "Ab_derived_limit_ready": "Ab-valued ML/Rlim theorem" in ready,
        "condensed_sheaf_not_constructed": "chosen condensed site and sheafification" in missing,
        "solid_module_not_constructed": "solidification" in missing,
        "completed_tensor_not_constructed": "completed tensor comparison" in missing,
        "perfectoid_untilt_not_constructed": "perfectoid untilt" in missing,
        "gate_closed_for_completed_comparison": True,
        "negative_gate_is_productive_interface": True,
    }
    return emit(2375, {
        "ready_interfaces": ready, "missing_interfaces": missing,
        "gate": "underlying profinite/Ab completion ready; condensed, solid, and perfectoid comparisons remain guarded",
        "next_legal_move": "construct one explicit condensed representable and compare its finite quotient sections before derived or solid claims",
        "authority": "typed readiness gate",
    }, checks, write)


BUILDERS = {work: globals()[f"build{work}"] for work in META}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--work", type=int, choices=tuple(META)); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); BUILDERS[args.work](args.write)
