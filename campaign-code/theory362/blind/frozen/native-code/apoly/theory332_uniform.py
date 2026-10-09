"""Exact bounded companions for the actual uniform valuation receiver.

Countable and topological conclusions are proved in theory332-uniform.md.
Finite probes never certify an unrestricted continuous section or Roos class.
"""
from copy import deepcopy
import argparse
import json
from pathlib import Path

import theory329_completion as old
import theory330_completion as algebra
import theory331_completion as weak


BASELINE = "4a3a41c7d6ed9fcf1dfef2fe1c0e2e4df70e65f7"
SCHEMA = "Theory332UniformPacket-v1"
TOPOLOGY = "uniform-inf-coordinate-valuation;K-Tate;E-inherited;D-and-W-globally-discrete"


def fixture(mode="uniform-fracture"):
    common = {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
              "site": "complex-topological-C/(Z+iZ)", "support": "same-point-0-skyscraper",
              "parameter": "profinite-omega-plus-one", "topology": TOPOLOGY,
              "tensor_category": "ordinary-abstract-section-modules", "ell": 2}
    d = [{"copy_index": 0, "terms": [[-1, 1]]}]
    if mode == "uniform-fracture":
        return {**common, "receiver": "uniform-continuous-polynomial-S-fracture",
                "coefficient": "S=F_ell[x];restriction-S-to-A;x-to-x",
                "degree_convention": "fibre-cochain-degrees-zero-one",
                "section": {"finite_parameters": [{"kind": "monomial-tail", "denominator_power": 2,
                    "value": {"prefix": [{"copy_index": 0, "terms": [[-2, 1], [2, 1]]}],
                              "tail_start": 1, "tail_shift": 0}}],
                    "limit": {"kind": "zero"}, "tail": {"kind": "moving-monomial",
                    "index_offset": 0, "exponent_slope": 1, "exponent_shift": -2, "coefficient": 1}},
                "precision": 3, "requested_uniform_denominator": 2,
                "probe_parameters": [0, 1, 3, "infinity"], "probe_coordinates": [0, 1, 3, 8]}
    if mode == "uniform-stationary":
        return {**common, "receiver": "uniform-continuous-stationary-injective-A-tower",
                "coefficient": "A=F_ell[[x]]", "degree_convention": "Roos-cochain-degrees-zero-one",
                "state_section": {"finite_parameters": [], "limit": {"e": [], "layers": []},
                    "tail": {"kind": "moving-E-monomial", "index_offset": 0,
                             "exponent_slope": 1, "exponent_shift": -1, "coefficient": 1}},
                "iterations": 3, "division_power": 2, "D_vector": d,
                "finite_roos_vectors": [[d, []], [[], d], [d]],
                "probe_parameters": [0, 1, 4, "infinity"]}
    if mode == "uniform-invisible":
        return {**common, "receiver": "uniform-pointwise-invisible-Rlim-class",
                "coefficient": "A=F_ell[[x]]", "degree_convention": "Roos-cochain-degrees-zero-one",
                "family": "threshold", "D_vector": d, "offset": 0,
                "neighborhood_cutoff": 7, "claimed_outer_support_bound": 3,
                "tower_levels": [0, 1, 4], "probe_parameters": [0, 2, 7, "infinity"]}
    if mode == "uniform-hostiles":
        return {**common, "receiver": "actual-uniform-topology-separators",
                "coefficient": "S=F_ell[x];restriction-S-to-A;x-to-x",
                "degree_convention": "ordinary-sections-no-derived-cast",
                "cutoff": 7, "claimed_denominator": 3, "precision": 2}
    raise ValueError("named uniform mode required")


def _guard(packet, mode=None):
    if type(packet) is not dict or type(packet.get("mode")) is not str:
        raise ValueError("literal named uniform packet required")
    if mode is not None and packet["mode"] != mode:
        raise ValueError("matching uniform mode required")
    expected = fixture(packet["mode"])
    if set(packet) != set(expected):
        raise ValueError("exact fixed-key uniform packet required")
    for key, value in expected.items():
        if key != "family" and type(value) is str and (type(packet[key]) is not str or packet[key] != value):
            raise ValueError("actual uniform coefficient/site/topology/category/degree required")
    return old.prime(packet["ell"])


def _indices(values, limit=32):
    if type(values) is not list or not 1 <= len(values) <= 16:
        raise ValueError("bounded nonempty literal indices required")
    values = [old.integer(j, 0, limit) for j in values]
    if len(set(values)) != len(values):
        raise ValueError("distinct indices required")
    return values


def _ceil_div(n, d):
    return -((-n)//d)


def _base_cutoff(base, precision):
    if base["kind"] == "zero":
        return 0
    value = base["value"]
    bad_prefix = [row["copy_index"]+1 for row in value["prefix"]
                  if any(e < precision for e, _ in row["terms"])]
    return max([0, value["tail_start"], precision-value["tail_shift"]]+bad_prefix)


def fracture_analysis(packet):
    ell = _guard(packet, "uniform-fracture")
    section = weak.read_section(packet["section"], ell)
    tail, start = section["tail"], len(section["finite_parameters"])
    slope, shift = tail["exponent_slope"], tail["exponent_shift"]
    if slope <= 0:
        raise ValueError("nonzero moving tail needs strictly positive valuation slope for uniform continuity")
    precision = old.integer(packet["precision"], 0, 32)
    bases = section["finite_parameters"]+[section["limit"]]
    denominator = max([0, -(slope*start+shift)]+[b.get("denominator_power", 0) for b in bases])
    requested = packet["requested_uniform_denominator"]
    if requested is not None and old.integer(requested, 0, 32) < denominator:
        raise ValueError("entire-tail uniform denominator not certified")
    norm_cutoff = max(start, 0, _ceil_div(precision-shift, slope))
    principal_cutoff = max(start, 0, _ceil_div(-shift, slope))
    moving_copy_cutoff = norm_cutoff+tail["index_offset"] if norm_cutoff > start else 0
    copy_cutoff = max([moving_copy_cutoff]+[_base_cutoff(b, precision) for b in bases])
    checks = []
    for t in weak._parameters(packet["probe_parameters"]):
        for j in _indices(packet["probe_coordinates"]):
            f = weak.section_coordinate(section, t, j, ell)
            r = {e: c for e, c in f.items() if e >= 0}
            m = {e: (-c) % ell for e, c in f.items() if e < 0}
            difference = {e: (r.get(e, 0)-m.get(e, 0)) % ell for e in set(r)|set(m)}
            difference = {e: c for e, c in difference.items() if c}
            if difference != f:
                raise ArithmeticError("uniform fracture signed lift identity failed")
            checks.append({"parameter": t, "coordinate": j, "input": sorted(f.items()),
                           "R_part": sorted(r.items()), "M_x_part": sorted(m.items())})
    return {"schema": "Theory332UniformFracture-v1", "input": deepcopy(packet),
            "normalized_section": section, "signed_coordinate_checks": checks,
            "tail_enters_precision_from_parameter": norm_cutoff,
            "principal_part_equals_limit_from_parameter": principal_cutoff,
            "uniform_copy_tail_cutoff_at_precision": copy_cutoff,
            "certified_sufficient_common_denominator": denominator,
            "whole_symbolic_tail_checked": True,
            "countable_authority": "written norm/principal-part/compactness proof, not finite checks",
            "principal_part_continuous_even_to_discrete_principal_subspace": True,
            "principal_part_lift_S_linear": False,
            "exact_sequence": "0->C(T,M)->C(T,R) direct-sum C(T,M_x)->C(T,c0(K))->0",
            "H0_fibre": "C(T,M)", "H1_fibre": 0,
            "compact_sections_have_common_denominator_and_uniform_copy_tail": True,
            "automatic_promotions": 0, "solid_or_condensed_adapter_supplied": False}


def _state_section(value, ell):
    if type(value) is not dict or set(value) != {"finite_parameters", "limit", "tail"}:
        raise ValueError("literal uniform state prefix, limit and tail required")
    prefix, tail = value["finite_parameters"], value["tail"]
    if type(prefix) is not list or len(prefix) > 8:
        raise ValueError("bounded finite state prefix required")
    keys = {"kind", "index_offset", "exponent_slope", "exponent_shift", "coefficient"}
    if type(tail) is not dict or set(tail) != keys or tail["kind"] != "moving-E-monomial":
        raise ValueError("literal moving E monomial, not moving discrete D layer, required")
    return {"finite_parameters": [algebra._read_state(s, ell) for s in prefix],
            "limit": algebra._read_state(value["limit"], ell),
            "tail": {"kind": "moving-E-monomial", "index_offset": old.integer(tail["index_offset"], 0, 8),
                     "exponent_slope": old.integer(tail["exponent_slope"], 1, 4),
                     "exponent_shift": old.integer(tail["exponent_shift"], -16, 16),
                     "coefficient": old.integer(tail["coefficient"], 1, ell-1)}}


def state_at(section, parameter, ell):
    if type(parameter) is str and parameter == "infinity":
        return deepcopy(section["limit"])
    if type(parameter) is not int or parameter < 0:
        raise ValueError("nonnegative parameter or infinity required")
    if parameter < len(section["finite_parameters"]):
        return deepcopy(section["finite_parameters"][parameter])
    state, tail = deepcopy(section["limit"]), section["tail"]
    term = [{"copy_index": parameter+tail["index_offset"],
             "terms": [[tail["exponent_slope"]*parameter+tail["exponent_shift"], tail["coefficient"]]]}]
    state["e"] = algebra._add(state["e"], term, ell)
    return state


def stationary_analysis(packet):
    ell = _guard(packet, "uniform-stationary")
    section = _state_section(packet["state_section"], ell)
    n = old.integer(packet["iterations"], 0, 16)
    power = old.integer(packet["division_power"], 1, 8)
    d = algebra._rows(packet["D_vector"], ell, negative=True)
    if not d:
        raise ValueError("nonzero D vector required")
    division = [{"copy_index": row["copy_index"], "terms": [[e-power, c] for e, c in row["terms"]]} for row in d]
    recovered = [{"copy_index": row["copy_index"], "terms": [[e+power, c] for e, c in row["terms"]]} for row in division]
    if recovered != d:
        raise ArithmeticError("D division identity failed")
    checks = []
    for t in weak._parameters(packet["probe_parameters"]):
        state = state_at(section, t, ell)
        image = deepcopy(state)
        for _ in range(n):
            image = algebra._sigma(image)
        if algebra._tail(algebra._sigma(state)) != state or not algebra._in_image(image, n):
            raise ArithmeticError("actual stationary split-monic identity failed")
        checks.append({"parameter": t, "state": state, "sigma_n_state": image})
    rows = packet["finite_roos_vectors"]
    if type(rows) is not list or not 1 <= len(rows) <= 16:
        raise ValueError("bounded nonempty finite Roos vector list required")
    vectors = [algebra._read_layers(v, ell) for v in rows]
    delta = algebra._roos_delta(vectors, ell)
    if algebra._roos_sum(delta, ell) != vectors[0]:
        raise ArithmeticError("Roos telescoping sign identity failed")
    preimage = [algebra._roos_sum(vectors[n:], ell) for n in range(len(vectors))]
    if algebra._roos_delta(preimage, ell) != vectors:
        raise ArithmeticError("finite Roos preimage identity failed")
    return {"schema": "Theory332UniformStationary-v1", "input": deepcopy(packet),
            "normalized_section": section, "shift_checks": checks, "D_division_preimage": division,
            "finite_Roos_delta": delta, "finite_Roos_preimage": preimage,
            "finite_telescoping_and_preimage_checked": True,
            "X": "C(T,D_globally_discrete)", "W_T": "direct-sum_r X",
            "W_T_equals_X_direct_sum": True,
            "D_sections_eventually_constant_at_infinity": True,
            "moving_outer_D_support_continuous": False,
            "moving_E_support_with_valuation_decay_continuous": True,
            "section_stages_injective_as_ordinary_A_modules": True,
            "H0_Rlim": "C(T,U)", "H1_Rlim": "X^omega/(X^(omega)+Delta(X))",
            "H_q_ge_2": 0, "H1_nonzero": True,
            "finite_rows_prove_countable_claim": False,
            "same_site_realization": "i_* ordinary A-section modules on unchanged complex-topological B",
            "automatic_promotions": 0, "topological_or_solid_derived_limit_claimed": False}


def invisible_analysis(packet):
    ell = _guard(packet, "uniform-invisible")
    family = packet["family"]
    if type(family) is not str or family not in ("threshold", "singleton"):
        raise ValueError("threshold or singleton family required")
    d = algebra._rows(packet["D_vector"], ell, negative=True)
    if not d:
        raise ValueError("nonzero D class required")
    offset = old.integer(packet["offset"], 0, 8)
    cutoff = old.integer(packet["neighborhood_cutoff"], 0, 32)
    bound = old.integer(packet["claimed_outer_support_bound"], 0, 32)
    levels = _indices(packet["tower_levels"])
    parameters = weak._parameters(packet["probe_parameters"])
    def value(r, t):
        active = type(t) is int and (t <= r+offset if family == "threshold" else t == r+offset)
        return deepcopy(d) if active else []
    values = [{"tower_level": r, "parameter": t, "value": value(r, t)} for r in levels for t in parameters]
    witness_outer = max(bound+1, cutoff)
    return {"schema": "Theory332UniformInvisible-v1", "input": deepcopy(packet),
            "D_vector": d, "exact_probe_values": values,
            "symbolic_formula": ("p_r(t)=d iff finite t<=r+offset" if family == "threshold"
                                 else "p_r(t)=d iff finite t=r+offset"),
            "every_p_r_continuous": True, "every_point_evaluation_class_zero": True,
            "uniform_H1_class_nonzero": True,
            "forced_eventual_diagonal": ("d on every finite t;0 at infinity" if family == "threshold" else "identically zero"),
            "forced_diagonal_continuous": family == "singleton",
            "obstruction": "discontinuous diagonal plus global outer-support failure" if family == "threshold" else "global outer-support failure only",
            "hostile_witness": {"outer_index": witness_outer, "finite_parameter": witness_outer+offset,
                                "outside_entered_outer_bound": True, "inside_entered_tail_neighborhood": True,
                                "p_value": value(witness_outer, witness_outer+offset), "at_infinity": []},
            "same_representative_class_zero_in_weak_receiver": family == "singleton",
            "nonzero_kernel_of_uniform_to_weak_H1_map": family == "singleton",
            "every_finite_outer_truncation_class_zero": True,
            "infinite_authority": "written eventual-value/global-support argument, not finite truncation",
            "automatic_promotions": 0, "evaluation_family_conservative": False}


def hostile_analysis(packet):
    _guard(packet, "uniform-hostiles")
    cutoff = old.integer(packet["cutoff"], 0, 32)
    denominator = old.integer(packet["claimed_denominator"], 0, 32)
    precision = old.integer(packet["precision"], 1, 32)
    n = max(cutoff, denominator+1)
    return {"schema": "Theory332UniformHostiles-v1", "input": deepcopy(packet),
            "constant_height_moving_copy": {"formula": "e_n ->0 coordinatewise", "uniform_valuation": 0,
                                             "uniform_continuity": False, "tail_witness_parameter": cutoff},
            "unbounded_negative_moving_copy": {"formula": "x^-n e_n", "parameter": n,
                "valuation": -n, "violates_entered_denominator": -n < -denominator,
                "weak_continuity": True, "uniform_continuity": False},
            "moving_D_outer_layer": {"formula": "d in outer layer n;0 at infinity", "uniform_continuity": False},
            "admissible_moving_copy": {"formula": "x^n e_n", "uniform_continuity": True,
                "precision": precision, "enters_precision_from_parameter": precision,
                "uniform_inner_finite_support_bound_exists": False},
            "principal_part_S_linearity_hostile": {"P_minus_of_x_times_x_inverse": 0,
                                                    "x_times_P_minus_of_x_inverse": 1},
            "compactness_does_not_force_uniform_finite_E_support": True,
            "automatic_promotions": 0}


def receive_packet(packet):
    _guard(packet)
    return {"uniform-fracture": fracture_analysis, "uniform-stationary": stationary_analysis,
            "uniform-invisible": invisible_analysis, "uniform-hostiles": hostile_analysis}[packet["mode"]](packet)


def certificate():
    singleton = fixture("uniform-invisible")
    singleton["family"] = "singleton"
    return {"schema": "Theory332UniformEvidence-v1", "baseline": BASELINE,
            "authority": "written native uniform/ordinary Roos proofs and bounded exact symbolic companions; root adjudicates",
            "fracture": receive_packet(fixture("uniform-fracture")),
            "stationary": receive_packet(fixture("uniform-stationary")),
            "threshold": receive_packet(fixture("uniform-invisible")),
            "singleton": receive_packet(singleton), "hostiles": receive_packet(fixture("uniform-hostiles")),
            "uniform_to_weak_comparison": {
                "tower_map": "continuous identity on E,D,W commutes with sigma; section inclusions",
                "Roos_chain_map": "coordinatewise section inclusion in cochain degrees zero and one",
                "H1_map": "inclusion X_u^omega/(direct-sum X_u+Delta X_u) -> X_w^omega/(W_T_w+Delta X_w)",
                "singleton_nonzero_kernel": True,
                "authority": "written countable proof in theory332-uniform.md sections 5 and 6"},
            "automatic_promotions": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output")
    args = parser.parse_args()
    encoded = json.dumps(certificate(), indent=2, sort_keys=True)+"\n"
    if args.output:
        Path(args.output).write_text(encoded)
    else:
        print(encoded, end="")
