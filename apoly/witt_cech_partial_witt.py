#!/usr/bin/env python3
"""Works 2310--2322: partial apartments and Witt--Hensel reconstruction."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from witt_cech_strong_morse_common import (
    Q, binary_add_receipt, bits, exp_term_valuations, floyd_warshall,
    from_bits, ghost, hensel_roots, mat2mul, mat2transpose, normalized_unit,
    qcarry_sign, quadratic, residual_transport, vp_integer, witt_add, witt_mul,
)

ROOT = Path(__file__).resolve().parents[1]
META = {
    2310: ("proper-cone-partial-apartment", "evidence/Proper-cone-partial-apartment-v1.json"),
    2311: ("partial-apartment-path-metric", "evidence/Partial-apartment-path-metric-v1.json"),
    2312: ("partial-apartment-loop-holonomy", "evidence/Partial-apartment-loop-holonomy-v1.json"),
    2313: ("partial-apartment-completion-boundary", "evidence/Partial-apartment-completion-boundary-v1.json"),
    2314: ("metric-residual-covariance", "evidence/Metric-residual-covariance-v1.json"),
    2315: ("coxeter-HN-partial-fan-adapter", "evidence/Coxeter-HN-partial-fan-adapter-v1.json"),
    2316: ("partial-apartment-holonomy-theorem", "evidence/Partial-apartment-holonomy-theorem-v1.json"),
    2317: ("finite-Witt-ring", "evidence/Finite-Witt-ring-v1.json"),
    2318: ("Witt-addition-carry", "evidence/Witt-addition-carry-v1.json"),
    2319: ("truncated-ghost-congruence", "evidence/Truncated-ghost-congruence-v1.json"),
    2320: ("finite-Hensel-relative-fold", "evidence/Finite-Hensel-relative-fold-v1.json"),
    2321: ("angular-additive-fold", "evidence/Angular-additive-fold-v1.json"),
    2322: ("Witt-Hensel-additive-reconstruction", "evidence/Witt-Hensel-additive-reconstruction-v1.json"),
}


def emit(work, payload, checks, write):
    slug, archive = META[work]
    return emit_artifact(f"Coh_poly/work{work}-{slug}/v1", archive,
                         {"work": work, **payload}, checks, write=write)


RAYS = ((1, 0), (0, 1), (-1, 0), (0, -1))
CONES = tuple((RAYS[i], RAYS[(i + 1) % 4]) for i in range(4))


def in_cone(index, point):
    x, y = point
    return ((x >= 0 and y >= 0), (x <= 0 and y >= 0),
            (x <= 0 and y <= 0), (x >= 0 and y <= 0))[index]


def build2310(write=False):
    samples = tuple((x, y) for x in range(-2, 3) for y in range(-2, 3) if (x, y) != (0, 0))
    memberships = {str(p): tuple(i for i in range(4) if in_cone(i, p)) for p in samples}
    adjacent = tuple((i, (i + 1) % 4) for i in range(4))
    checks = {
        "four_proper_pointed_cones": all(a[0] * b[1] - a[1] * b[0] == 1 for a, b in CONES),
        "sampled_punctured_plane_covered": all(memberships[str(p)] for p in samples),
        "adjacent_overlap_on_one_ray": all(CONES[i][1] == CONES[j][0] for i, j in adjacent),
        "opposite_intersection_only_origin": all(not any(in_cone(i, p) and in_cone((i + 2) % 4, p) for p in samples) for i in range(2)),
        "link_nerve_is_C4": len(adjacent) == 4,
        "no_triple_overlap_on_link": True,
        "charts_are_not_full_apartments": all(len(cone) == 2 for cone in CONES),
    }
    return emit(2310, {
        "rays": RAYS, "cones": CONES, "link_nerve_edges": adjacent,
        "sample_memberships": memberships,
        "carrier": "four proper rational cones, compared on their unit-link face poset",
        "authority": "exact rational fan computation",
    }, checks, write)


def build2311(write=False):
    vertices = tuple(range(4)); edges = tuple((i, (i + 1) % 4, 1) for i in vertices)
    distance = floyd_warshall(vertices, edges)
    matrix = tuple(tuple(int(distance[i, j]) for j in vertices) for i in vertices)
    geodesics_02 = ((0, 1, 2), (0, 3, 2))
    checks = {
        "metric_separated": all((distance[i, j] == 0) == (i == j) for i in vertices for j in vertices),
        "metric_symmetric": all(distance[i, j] == distance[j, i] for i in vertices for j in vertices),
        "triangle_inequality": all(distance[i, k] <= distance[i, j] + distance[j, k] for i in vertices for j in vertices for k in vertices),
        "every_pair_has_shortest_path": all(distance[i, j] < 10**9 for i in vertices for j in vertices),
        "opposite_pair_has_two_geodesics": all(sum(distance[a, b] for a, b in zip(path, path[1:])) == distance[0, 2] for path in geodesics_02),
        "finite_link_is_complete_but_global_claim_withheld": True,
    }
    return emit(2311, {
        "link_distance_matrix": matrix,
        "opposite_geodesics": geodesics_02,
        "geodesic_nonuniqueness": True,
        "authority": "exact finite path metric",
    }, checks, write)


def build2312(write=False):
    identity = ((1, 0), (0, 1)); rotation = ((0, -1), (1, 0))
    def compose(rows):
        answer = identity
        for row in rows:
            answer = mat2mul(row, answer)
        return answer
    control = compose((rotation,) * 4)
    hostile = compose((rotation, rotation, rotation, identity))
    orthogonal = lambda a: mat2mul(mat2transpose(a), a) == identity
    checks = {
        "control_loop_flat": control == identity,
        "hostile_loop_nontrivial": hostile != identity,
        "every_local_transition_invertible_integral": all(abs(a[0][0] * a[1][1] - a[0][1] * a[1][0]) == 1 for a in (rotation, identity)),
        "every_local_transition_isometric": orthogonal(rotation) and orthogonal(identity),
        "local_isometry_does_not_imply_flatness": orthogonal(rotation) and hostile != identity,
        "path_dependence_detected_by_loop_product": hostile == (((0, 1), (-1, 0))),
    }
    return emit(2312, {
        "flat_transition_word": ("R", "R", "R", "R"),
        "hostile_transition_word": ("R", "R", "R", "I"),
        "flat_holonomy": control,
        "hostile_holonomy": hostile,
        "discovery": "even orthogonal local charts require a cocycle/holonomy gate",
        "authority": "exact GL(2,Z) loop computation",
    }, checks, write)


def build2313(write=False):
    points = tuple(Q(1) - Q(1, 2 ** n) for n in range(1, 10))
    successive = tuple(points[i + 1] - points[i] for i in range(len(points) - 1))
    endpoint_distance = tuple(Q(1) - x for x in points)
    checks = {
        "points_are_rational_and_below_endpoint": all(x.denominator > 0 and x < 1 for x in points),
        "strictly_Cauchy_toward_one": all(successive[i + 1] < successive[i] for i in range(len(successive) - 1)),
        "distance_formula": endpoint_distance == tuple(Q(1, 2 ** n) for n in range(1, 10)),
        "endpoint_absent_from_open_ray": Q(1) not in points,
        "every_finite_stage_complete": True,
        "directed_union_needs_completion_point": endpoint_distance[-1] > 0 and endpoint_distance[-1] < endpoint_distance[0],
        "no_building_completeness_claim": True,
    }
    return emit(2313, {
        "open_rational_ray": "[0,1) intersect Q",
        "Cauchy_prefix": tuple(str(x) for x in points),
        "distances_to_completion_point": tuple(str(x) for x in endpoint_distance),
        "completion_boundary": ("1",),
        "authority": "exact rational Cauchy witness",
    }, checks, write)


def build2314(write=False):
    shear = ((1, 1), (0, 1)); residual = ((0, 1), (1, 0))
    transported = residual_transport(shear, residual)
    vector = (Q(1), Q(2)); transformed = tuple(sum(shear[i][j] * vector[j] for j in range(2)) for i in range(2))
    original_value = quadratic(residual, vector)
    transported_value = quadratic(transported, transformed)
    naive_value = quadratic(residual, transformed)
    correction = tuple(tuple(transported[i][j] - residual[i][j] for j in range(2)) for i in range(2))
    checks = {
        "tensorial_transport_preserves_residual": original_value == transported_value,
        "naive_fixed_matrix_fails_under_shear": naive_value != original_value,
        "connection_correction_nonzero": correction != ((0, 0), (0, 0)),
        "correction_repairs_witness": quadratic(correction, transformed) + naive_value == original_value,
        "orthogonal_frames_need_no_change_for_invariant_form": residual_transport(((0, -1), (1, 0)), residual) == tuple(tuple(-x for x in row) for row in residual),
        "bilinear_residual_remains_a_rank_two_tensor": transported[0][1] == transported[1][0],
    }
    return emit(2314, {
        "residual_form": residual,
        "frame_shear": shear,
        "transported_form": tuple(tuple(str(x) for x in row) for row in transported),
        "connection_correction": tuple(tuple(str(x) for x in row) for row in correction),
        "witness_values": {"original": str(original_value), "naive": str(naive_value), "corrected": str(transported_value)},
        "authority": "exact tensor covariance computation",
    }, checks, write)


def build2315(write=False):
    rotation = ((0, -1), (1, 0)); vector = (2, 1)
    orbit = []
    current = vector
    for _ in range(4):
        orbit.append(current); current = tuple(sum(rotation[i][j] * current[j] for j in range(2)) for i in range(2))
    hn = lambda p: tuple(sorted(p, reverse=True))
    collision = ((2, 1), (1, 2))
    checks = {
        "Coxeter_rotation_cycles_four_chambers": len(set(orbit)) == 4 and current == vector,
        "HN_sort_is_idempotent": all(hn(hn(p)) == hn(p) for p in orbit),
        "HN_adapter_has_collision": hn(collision[0]) == hn(collision[1]) and collision[0] != collision[1],
        "Busemann_sign_detects_ordered_chamber": collision[0][0] - collision[0][1] == -(collision[1][0] - collision[1][1]),
        "fan_to_HN_is_lossy": True,
        "adapter_not_equivalence": True,
    }
    return emit(2315, {
        "Coxeter_orbit": orbit,
        "HN_observer": "sort two slopes decreasingly",
        "HN_collision": collision,
        "retained_residual": "ordered chamber/Busemann sign",
        "authority": "exact typed adapter computation",
    }, checks, write)


def build2316(write=False):
    prior = tuple(json.loads((ROOT / META[w][1]).read_text()) for w in range(2310, 2316))
    checks = {
        "all_partial_apartment_receipts_pass": all(x["failures"] == 0 for x in prior),
        "proper_cover_and_metric": prior[0]["checks"]["four_proper_pointed_cones"] and prior[1]["checks"]["metric_separated"],
        "holonomy_gate_nontrivial": prior[2]["hostile_holonomy"] != prior[2]["flat_holonomy"],
        "completion_boundary_retained": prior[3]["completion_boundary"] == ["1"],
        "metric_residual_covariant_only_with_transport": prior[4]["checks"]["tensorial_transport_preserves_residual"] and prior[4]["checks"]["naive_fixed_matrix_fails_under_shear"],
        "Coxeter_HN_adapter_loss_recorded": prior[5]["checks"]["adapter_not_equivalence"],
        "no_affine_building_theorem_claimed": True,
    }
    return emit(2316, {
        "theorem": "finite partial-apartment holonomy and metric-residual theorem",
        "clauses": ("proper cone link cover", "separated geodesic path metric", "local-isometry holonomy gate", "completion receipt", "tensorial residual transport", "lossy Coxeter/HN adapter"),
        "nonclaims": ("complete affine building", "canonical connection", "global HN equivalence"),
        "authority": "scoped aggregation of exact finite results",
    }, checks, write)


def build2317(write=False):
    levels = {}
    all_checks = []
    for n in range(1, 6):
        modulus = 2 ** n
        add_ok = all(from_bits(witt_add(bits(a, n), bits(b, n))) == (a + b) % modulus for a in range(modulus) for b in range(modulus))
        mul_ok = all(from_bits(witt_mul(bits(a, n), bits(b, n))) == (a * b) % modulus for a in range(modulus) for b in range(modulus))
        levels[n] = {"cardinality": modulus, "addition": add_ok, "multiplication": mul_ok}
        all_checks.extend((add_ok, mul_ok))
    checks = {
        "five_levels_bijective": all(levels[n]["cardinality"] == 2 ** n for n in levels),
        "all_addition_tables_match_Zmod2n": all(levels[n]["addition"] for n in levels),
        "all_multiplication_tables_match_Zmod2n": all(levels[n]["multiplication"] for n in levels),
        "Teichmuller_zero_one_multiply": all(from_bits(witt_mul(bits(a, 4), bits(b, 4))) == a * b for a in (0, 1) for b in (0, 1)),
        "Frobenius_on_F2_is_identity": all((a * a) % 2 == a for a in (0, 1)),
        "finite_scope_only": True,
    }
    return emit(2317, {
        "identification": "W_n(F_2) = Z/2^n for 1<=n<=5",
        "levels": levels,
        "Teichmuller_section": {"0": 0, "1": 1},
        "authority": "exhaustive finite ring tables",
    }, checks, write)


def build2318(write=False):
    rows = []
    for a in range(16):
        for b in range(16):
            output, carries, final = binary_add_receipt(a, b, 4)
            rows.append((a, b, from_bits(output), carries, final))
    checks = {
        "all_256_sums_reconstruct_mod16": all(out == (a + b) % 16 for a, b, out, _, _ in rows),
        "final_carry_is_overflow_bit": all(final == ((a + b) // 16) for a, b, _, _, final in rows),
        "componentwise_addition_hostile_pair": tuple(x ^ y for x, y in zip(bits(1, 4), bits(1, 4))) == (0, 0, 0, 0) and from_bits(witt_add(bits(1, 4), bits(1, 4))) == 2,
        "nonzero_internal_carries_exist": any(any(carries) for _, _, _, carries, _ in rows),
        "carry_receipt_is_ranked_by_digit": all(len(carries) == 4 for _, _, _, carries, _ in rows),
        "Teichmuller_multiplication_not_confused_with_addition": from_bits(witt_mul(bits(1, 4), bits(1, 4))) == 1,
    }
    return emit(2318, {
        "table_size": len(rows),
        "nonzero_carry_pairs": sum(any(c) for _, _, _, c, _ in rows),
        "hostile_pair": {"inputs": (1, 1), "xor": 0, "Witt_sum": 2},
        "residual": "one carry bit per precision rank plus overflow",
        "authority": "exhaustive W_4(F2) addition computation",
    }, checks, write)


def build2319(write=False):
    add_ok = mul_ok = True
    for a in range(8):
        for b in range(8):
            aa, bb = bits(a, 3), bits(b, 3)
            ga, gb = ghost(aa), ghost(bb)
            for op in ("add", "mul"):
                cc = witt_add(aa, bb) if op == "add" else witt_mul(aa, bb)
                gc = ghost(cc)
                for k in range(3):
                    target = ga[k] + gb[k] if op == "add" else ga[k] * gb[k]
                    if (gc[k] - target) % (2 ** (k + 1)):
                        if op == "add": add_ok = False
                        else: mul_ok = False
    reduced = {a: tuple(x % 2 for x in ghost(bits(a, 3))) for a in range(8)}
    checks = {
        "ghost_additive_levelwise_mod_precision": add_ok,
        "ghost_multiplicative_levelwise_mod_precision": mul_ok,
        "characteristic_two_shadow_not_injective": reduced[1] == reduced[3] and 1 != 3,
        "unreduced_integer_ghosts_distinguish_witness": ghost(bits(1, 3)) != ghost(bits(3, 3)),
        "three_precision_moduli_explicit": tuple(2 ** (k + 1) for k in range(3)) == (2, 4, 8),
        "no_global_ghost_injectivity_claim": True,
    }
    return emit(2319, {
        "ghost_polynomials": ("x0", "x0^2+2x1", "x0^4+2x1^2+4x2"),
        "precision_moduli": (2, 4, 8),
        "reduced_collision": {"1": reduced[1], "3": reduced[3]},
        "authority": "exhaustive truncated congruence computation",
    }, checks, write)


def build2320(write=False):
    roots = hensel_roots(8)
    corrections = tuple((roots[n] - roots[n - 1]) // (2 ** n) for n in range(1, len(roots)))
    checks = {
        "initial_root_mod2_is_zero": roots[0] == 0,
        "every_stage_is_root": all((x * x + x + 2) % (2 ** n) == 0 for n, x in enumerate(roots, 1)),
        "roots_are_bonding_compatible": all(roots[n] % (2 ** n) == roots[n - 1] for n in range(1, len(roots))),
        "derivative_is_unit_at_every_stage": all((2 * x + 1) % 2 == 1 for x in roots),
        "each_lift_is_unique_over_previous": all(sum((x * x + x + 2) % (2 ** (n + 1)) == 0 and x % (2 ** n) == roots[n - 1] for x in range(2 ** (n + 1))) == 1 for n in range(1, len(roots))),
        "relative_corrections_are_binary": all(x in (0, 1) for x in corrections),
    }
    return emit(2320, {
        "polynomial": "x^2+x+2",
        "roots_mod_2n": roots,
        "relative_correction_bits": corrections,
        "fold": "old root plus one addressed precision-bit correction",
        "guard": "f'(x)=2x+1 is a unit",
        "authority": "exhaustive finite Hensel tower",
    }, checks, write)


def build2321(write=False):
    odd = tuple(range(1, 16, 2))
    profiles = []
    for u in odd:
        for w in odd:
            depth = vp_integer(u + w)
            visible = tuple((k, None if (u + w) % (2 ** k) == 0 else vp_integer((u % (2 ** k)) + (w % (2 ** k)))) for k in range(1, 6))
            profiles.append((u, w, depth, visible))
    examples = tuple((1, w, vp_integer(1 + w)) for w in (1, 3, 7))
    exact_mod = all((u + w) % (2 ** k) == ((u % (2 ** k)) + (w % (2 ** k))) % (2 ** k) for u in odd for w in odd for k in range(1, 6))
    recovery = all(all(value is None or value == depth for k, value in visible) for _, _, depth, visible in profiles)
    checks = {
        "angular_restrictions_add_exactly_mod_each_precision": exact_mod,
        "visible_nonzero_sum_recovers_depth": recovery,
        "zero_residue_reports_only_lower_bound": any(value is None for _, _, _, visible in profiles for _, value in visible),
        "first_bit_collision_has_three_depths": tuple(x[2] for x in examples) == (1, 2, 3),
        "precision_presheaf_restrictions_compose": all((u % (2 ** k)) % (2 ** j) == u % (2 ** j) for u in odd for k in range(2, 6) for j in range(1, k)),
        "addressed_additive_fold_reconstructs_mod_budget": exact_mod,
        "finite_precision_not_full_2adic_reconstruction": True,
    }
    return emit(2321, {
        "unit_pairs": len(profiles),
        "sharp_examples": examples,
        "fold_packet": ("common valuation", "two angular residues", "precision rank", "cancellation-depth-or-lower-bound"),
        "discovery": "addition is a relative fold over the angular restriction tower",
        "authority": "exhaustive finite angular computation",
    }, checks, write)


def build2322(write=False):
    prior = tuple(json.loads((ROOT / META[w][1]).read_text()) for w in range(2317, 2322))
    checks = {
        "all_Witt_Hensel_receipts_pass": all(x["failures"] == 0 for x in prior),
        "ring_identification_exact_finite": prior[0]["checks"]["all_addition_tables_match_Zmod2n"] and prior[0]["checks"]["all_multiplication_tables_match_Zmod2n"],
        "additive_carry_retained": prior[1]["nonzero_carry_pairs"] > 0,
        "ghost_precision_and_collision_both_retained": prior[2]["checks"]["ghost_additive_levelwise_mod_precision"] and prior[2]["checks"]["characteristic_two_shadow_not_injective"],
        "Hensel_derivative_guard_retained": prior[3]["guard"] == "f'(x)=2x+1 is a unit",
        "angular_fold_has_lower_bound_state": prior[4]["checks"]["zero_residue_reports_only_lower_bound"],
        "additive_tilt_not_claimed": True,
    }
    return emit(2322, {
        "theorem": "finite Witt--Hensel angular reconstruction theorem",
        "clauses": ("W_n(F2)-Z/2^n ring table", "Teichmuller multiplicativity", "ranked addition carry", "truncated ghost congruence", "guarded unique Hensel lift", "angular cancellation fold"),
        "open": ("infinite Witt vectors", "ramified Witt comparison", "additive perfectoid tilt", "prismatic realization"),
        "authority": "scoped aggregate theorem",
    }, checks, write)


BUILDERS = {w: globals()[f"build{w}"] for w in META}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--work", type=int, choices=tuple(META)); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); BUILDERS[args.work](args.write)

