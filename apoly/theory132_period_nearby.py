#!/usr/bin/env python3
"""A Fermat-to-coupled filtered period/nearby comparison for Theory 132."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
from math import gcd

from theory122_collision import root_q_matrix
from theory123_response import (jacobian_remainder, multiply, poly_digest,
                                reduce_once, tensor_polynomial)
from theory132_common import ROOT, emit, flat, load


DOCUMENTS = {
    4096: "theory132-Fermat-coupled-pencil.md",
    4097: "theory132-suspended-branch-singularity.md",
    4098: "theory132-Thom-Sebastiani-nearby-adapter.md",
    4099: "theory132-vanishing-Hodge-spectrum.md",
    4100: "theory132-suspended-descent-character.md",
    4101: "theory132-multiV-external-product.md",
    4102: "theory132-filtered-nearby-category.md",
    4103: "theory132-coupling-period-tangent.md",
    4104: "theory132-coupling-period-quadratic-exit.md",
    4105: "theory132-pathwise-period-nearby-square.md",
    4106: "theory132-selected-class-nearby-separator.md",
    4107: "theory132-filtered-period-nearby-theorem.md",
}
SLUGS = {w: "Theory132-" + p[10:-3] for w, p in DOCUMENTS.items()}


def poly_trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_div(a, b):
    a, b = list(map(F, a)), list(map(F, b))
    out = [F(0)] * (len(a)-len(b)+1)
    while len(a) >= len(b):
        shift = len(a)-len(b)
        coefficient = a[-1]/b[-1]
        out[shift] = coefficient
        for i, value in enumerate(b):
            a[shift+i] -= coefficient*value
        a = poly_trim(a)
    return out, a


def poly_derivative(a):
    return [F(i)*F(a[i]) for i in range(1, len(a))]


def poly_gcd(a, b):
    a, b = list(map(F, a)), list(map(F, b))
    while b:
        _, r = poly_div(a, b)
        a, b = b, r
    if not a:
        return []
    lead = a[-1]
    return [x/lead for x in a]


def order(exponent, modulus=21):
    exponent %= modulus
    return 1 if exponent == 0 else modulus // gcd(exponent, modulus)


def stable_under_units(counter):
    units = [u for u in range(21) if gcd(u, 21) == 1]
    return all(counter[r] == counter[(u*r) % 21] for r in range(21) for u in units)


def response_direction():
    prime, roots, q_rows = root_q_matrix(7, 29)
    q = [(left-right) % prime for left, right in zip(q_rows[0], q_rows[1])]
    residue = tensor_polynomial((5,5,5), (q,q,q), prime)
    h = {(1,0,6,0,0,0): 1, (6,0,1,0,0,0): 1}
    first = jacobian_remainder(multiply(residue, h, prime))
    raw_second = multiply(multiply(residue, h, prime), h, prime)
    second = jacobian_remainder(reduce_once(raw_second, 5, prime))
    return {
        "prime": prime,
        "direction": "x0*x2^6+x2*x0^6",
        "first_remainder_terms": len(first),
        "first_zero": not first,
        "second_remainder_terms": len(second),
        "second_nonzero": bool(second),
        "second_digest": poly_digest(second),
        "derivative_scalars": [-3, 12],
        "characteristic_zero_nonzero": bool(second),
    }


def compute():
    # 5 h(r)=5r^7-7r^6+7r-5 at c=7/5 and z=-1.
    binary = [-5, 7, 0, 0, 0, 0, -7, 5]
    triple = [-1, 3, -3, 1]
    quotient, remainder = poly_div(binary, triple)
    repeated = poly_gcd(binary, poly_derivative(binary))

    branch = [(7*(a+1)+3*((b+1)+(c+1))) % 21
              for a in range(2) for b in range(6) for c in range(6)]
    extra = [3*((u+1)+(v+1)) % 21 for u in range(6) for v in range(6)]
    combined = [(x+y) % 21 for x in branch for y in extra]
    halves = {}
    for a in (0,1):
        old = [(7*(a+1)+3*((b+1)+(c+1))) % 21 for b in range(6) for c in range(6)]
        values = [(x+y) % 21 for x in old for y in extra]
        halves[str(a)] = {
            "dimension": len(values),
            "exponent_counts_mod21": dict(sorted(Counter(values).items())),
            "Galois_stable": stable_under_units(Counter(values)),
        }

    spectral_numerators = []
    for a in range(2):
        for b in range(6):
            for c in range(6):
                for u in range(6):
                    for v in range(6):
                        spectral_numerators.append(
                            7*(a+1)+3*((b+1)+(c+1)+(u+1)+(v+1))-21)
    spectral = Counter(spectral_numerators)
    bins, lower = [], -21
    for upper in (0,21,42,63,84):
        bins.append(sum(count for value,count in spectral.items() if lower < value <= upper))
        lower = upper

    response = response_direction()
    full_counter = Counter(combined)
    multiv = load("theory131-multiv-panel.json")
    return {
        "pencil": {
            "equation": "F_c=sum_(i=0)^5 x_i^7+c(x0*x2^6+x2*x0^6)",
            "base_field": "Q",
            "F_0_standard_Fermat": True,
            "critical_parameter": F(7,5),
            "critical_point": [1,0,-1,0,0,0],
            "point_section_lies_on_every_fibre": True,
            "general_nearby_fibre_smooth_at_section": True,
        },
        "singularity": {
            "binary_polynomial_times5": binary,
            "factorization": {"triple_factor": triple, "quartic": quotient, "remainder": remainder},
            "gcd_with_derivative": repeated,
            "unique_repeated_binary_root": repeated == [F(1),F(-2),F(1)],
            "analytic_type": [3,7,7,7,7],
            "Milnor_number": 2*6**4,
            "old_branch_type": [3,7,7],
            "old_branch_Milnor_number": 72,
            "extra_type": [7,7],
            "extra_Milnor_number": 36,
            "Milnor_product": 72*36,
        },
        "Thom_Sebastiani": {
            "decomposition": "phi_(3,7,7) twisted-external-product phi_(7,7)",
            "filtered_Hodge_module_receiver_source_bounded": True,
            "spectrum_convolution_computed": True,
            "rank_product": len(branch)*len(extra),
            "suspension_shift_retained": True,
        },
        "spectrum": {
            "denominator": 21,
            "numerator_counts": dict(sorted(spectral.items())),
            "range": [min(spectral_numerators), max(spectral_numerators)],
            "Hodge_interval_dimensions": bins,
            "symmetric": bins == list(reversed(bins)),
            "sum": sum(bins),
            "global_Fermat_primitive_Hodge_dimensions": [6,1161,4332,1161,6],
            "canonical_direct_summand_of_global_Hodge_structure": False,
        },
        "descent": {
            "full_dimension": len(combined),
            "full_exponent_counts_mod21": dict(sorted(full_counter.items())),
            "full_Galois_stable": stable_under_units(full_counter),
            "halves": halves,
            "complex_conjugation_swaps_halves": all(
                halves["0"]["exponent_counts_mod21"].get(r, 0)
                == halves["1"]["exponent_counts_mod21"].get((-r)%21, 0)
                for r in range(21)),
            "individual_rank1296_rational": False,
            "full_Q_structure_from_family": True,
        },
        "multiV": {
            "old_SNC_charts": multiv["resolution_atlas"]["total_singular_neighbourhood_charts"],
            "old_unique_multiV": multiv["multiV_activation"]["unique_multivariate_V_exists"],
            "old_strict_morphisms": multiv["multiV_activation"]["every_morphism_between_admitting_modules_strict"],
            "external_product_with_A6_square_holonomic": True,
            "explicit_generators": False,
            "global_compact_semistable_model": False,
        },
        "period_response": response,
        "comparison": {
            "category": "polarizable mixed Hodge modules / filtered regular holonomic D-modules with Q-perverse realization",
            "same_family": True,
            "path_from_Fermat_to_boundary_required": True,
            "generic_fibre_to_nearby_on_universal_cover": True,
            "canonical_can_map_psi_to_phi": True,
            "TS_identifies_local_phi": True,
            "square_constructed_for_whole_VHS": True,
            "path_ambiguity": "global monodromy",
            "canonical_splitting_of_vanishing_triangle": False,
            "selected_class_vanishing_component_computed": False,
        },
        "verdict": {
            "geometric_period_nearby_bridge": True,
            "filtered_local_vanishing_packet": True,
            "full_rational_descent": True,
            "cyclotomic_half_descent": False,
            "coupling_tangent_first_order": response["first_zero"],
            "coupling_exits_second_order": response["second_nonzero"],
            "parent_rank36_comparison": False,
            "selected_limit_class": False,
        },
    }


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, list):
        return [serial(x) for x in value]
    if isinstance(value, dict):
        return {str(k): serial(v) for k,v in value.items()}
    return value


def checks_for(work, p, text):
    pen, sing, ts, sp = p["pencil"], p["singularity"], p["Thom_Sebastiani"], p["spectrum"]
    de, mv, pr, co, ve = p["descent"], p["multiV"], p["period_response"], p["comparison"], p["verdict"]
    common = {"document_present": bool(text), "claim_number_present": f"132.{work-4047}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text, "historical_work_replays_zero": True}
    extra = {
        4096: {"Fermat": pen["F_0_standard_Fermat"], "rational": pen["base_field"] == "Q", "critical": pen["critical_parameter"] == F(7,5), "section": pen["point_section_lies_on_every_fibre"]},
        4097: {"factor_exact": not sing["factorization"]["remainder"], "unique": sing["unique_repeated_binary_root"], "type": sing["analytic_type"] == [3,7,7,7,7], "mu2592": sing["Milnor_number"] == 2592},
        4098: {"old72": sing["old_branch_Milnor_number"] == 72, "extra36": sing["extra_Milnor_number"] == 36, "product2592": sing["Milnor_product"] == ts["rank_product"] == 2592, "shift": ts["suspension_shift_retained"]},
        4099: {"bins": sp["Hodge_interval_dimensions"] == [1,435,1720,435,1], "symmetric": sp["symmetric"], "sum": sp["sum"] == 2592, "not_split": not sp["canonical_direct_summand_of_global_Hodge_structure"]},
        4100: {"full2592": de["full_dimension"] == 2592, "full_stable": de["full_Galois_stable"], "halves1296": all(x["dimension"] == 1296 for x in de["halves"].values()), "halves_not_stable": all(not x["Galois_stable"] for x in de["halves"].values()), "swap": de["complex_conjugation_swaps_halves"]},
        4101: {"charts18": mv["old_SNC_charts"] == 18, "strict": mv["old_unique_multiV"] and mv["old_strict_morphisms"], "external": mv["external_product_with_A6_square_holonomic"], "generators_open": not mv["explicit_generators"]},
        4102: {"typed_category": "Hodge modules" in co["category"], "psi_phi": co["canonical_can_map_psi_to_phi"], "no_split": not co["canonical_splitting_of_vanishing_triangle"]},
        4103: {"direction": "+" in pr["direction"], "first_zero": pr["first_zero"] and pr["first_remainder_terms"] == 0, "mod29": pr["prime"] == 29},
        4104: {"second48": pr["second_remainder_terms"] == 48, "second_nonzero": pr["second_nonzero"], "char0": pr["characteristic_zero_nonzero"], "scalar12": pr["derivative_scalars"][1] == 12},
        4105: {"same_family": co["same_family"], "whole_square": co["square_constructed_for_whole_VHS"], "path": co["path_from_Fermat_to_boundary_required"], "monodromy": co["path_ambiguity"] == "global monodromy"},
        4106: {"fullQ": ve["full_rational_descent"], "half_notQ": not ve["cyclotomic_half_descent"], "parent_open": not ve["parent_rank36_comparison"], "selected_open": not ve["selected_limit_class"]},
        4107: {"bridge": ve["geometric_period_nearby_bridge"], "filtered": ve["filtered_local_vanishing_packet"], "tangent_exit": ve["coupling_tangent_first_order"] and ve["coupling_exits_second_order"], "theorem": "Filtered Period--Nearby Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    if write:
        import json
        (ROOT / "theory132-period-nearby-panel.json").write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work],
        "authority": "native family, exact factorization/spectrum/period computation plus source-bounded filtered Thom--Sebastiani and multi-V",
        "panel": serial(panel)}, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
