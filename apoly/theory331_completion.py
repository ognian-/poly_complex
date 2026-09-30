"""Bounded exact companions for a declared continuous-section receiver.

T=omega+1 is profinite, K has its Tate topology, and all restricted sums
carry declared coordinate-product subspace topologies. Countable conclusions
are proved in theory331-completion.md, not inferred from sampled sections.
"""
from copy import deepcopy

import theory329_completion as old
import theory330_completion as prev


def fixture(mode="fracture-sections"):
    common = {"mode": mode, "site": "complex-topological-C/(Z+iZ)",
              "support": "same-point-0-skyscraper",
              "parameter": "profinite-omega-plus-one",
              "topology": "coordinate-product-subspace;A-adic;K-Tate;D-coordinate-discrete",
              "tensor_category": "ordinary-abstract-section-modules", "ell": 2}
    d = [{"copy_index": 0, "terms": [[-1, 1]]}]
    if mode == "fracture-sections":
        return {**common, "receiver": "continuous-polynomial-S-fracture",
                "coefficient": "S=F_ell[x];restriction-S-to-A;x-to-x",
                "degree_convention": "fibre-cochain-degrees-zero-one",
                "section": {"finite_parameters": [{"kind": "zero"}],
                            "limit": {"kind": "monomial-tail", "denominator_power": 0,
                                      "value": {"prefix": [], "tail_start": 0, "tail_shift": 0}},
                            "tail": {"kind": "moving-monomial", "index_offset": 0,
                                     "exponent_slope": -1, "exponent_shift": -1, "coefficient": 1}},
                "requested_uniform_denominator": None,
                "probe_parameters": [0, 1, 4, "infinity"], "probe_coordinates": [0, 1, 4, 9]}
    if mode == "stationary-sections":
        return {**common, "receiver": "continuous-stationary-injective-A-tower",
                "coefficient": "A=F_ell[[x]]",
                "degree_convention": "Roos-cochain-degrees-zero-one",
                "state_section": {"finite_parameters": [], "limit": {"e": [], "layers": []},
                                  "tail": {"kind": "moving-D-layer", "outer_offset": 0, "D_vector": d}},
                "iterations": 3, "division_power": 2,
                "probe_parameters": [0, 1, 4, "infinity"]}
    if mode == "selection-obstruction":
        return {**common, "receiver": "continuous-diagonal-selection-obstruction",
                "coefficient": "A=F_ell[[x]]",
                "degree_convention": "Roos-cochain-degrees-zero-one",
                "D_vector": d, "threshold_offset": 0, "neighborhood_cutoff": 7,
                "tower_levels": [0, 1, 4], "probe_parameters": [0, 2, 7, "infinity"]}
    if mode == "topology-hostiles":
        return {**common, "receiver": "product-versus-uniform-section-hostiles",
                "coefficient": "S=F_ell[x];restriction-S-to-A;x-to-x",
                "degree_convention": "ordinary-sections-no-derived-cast",
                "cutoff": 7, "claimed_denominator": 3, "precision": 2}
    if mode == "finite-free-sections":
        return {**common, "receiver": "rank-one-continuous-adic-section-comparison",
                "coefficient": "k=F_ell-discrete;A=k[[x]]-adic",
                "degree_convention": "derived-x-completion-degrees-zero-one",
                "decay_slope": 1, "decay_shift": 0,
                "orders": [1, 3, 8], "probe_parameters": [0, 1, 7, "infinity"]}
    raise ValueError("named continuous-section mode required")


def _guard(packet, mode=None):
    if type(packet) is not dict or type(packet.get("mode")) is not str:
        raise ValueError("literal named continuous-section packet required")
    if mode is not None and packet["mode"] != mode:
        raise ValueError("matching continuous-section operation mode required")
    expected = fixture(packet["mode"])
    if set(packet) != set(expected):
        raise ValueError("exact fixed-key section packet required")
    for key, value in expected.items():
        if type(value) is str and (type(packet[key]) is not str or packet[key] != value):
            raise ValueError("declared coefficient/site/parameter/topology/degree required")
    return old.prime(packet["ell"])


def _parameters(value):
    if type(value) is not list or not 1 <= len(value) <= 8:
        raise ValueError("one to eight literal probe parameters required")
    result = []
    for n in value:
        if type(n) is str and n == "infinity":
            result.append(n)
        else:
            result.append(old.integer(n, 0, 32))
    if len(set(result)) != len(result):
        raise ValueError("distinct probe parameters required")
    return result


def _base(value, ell):
    if type(value) is not dict or type(value.get("kind")) is not str:
        raise ValueError("literal zero or restricted monomial-tail value required")
    if value["kind"] == "zero" and set(value) == {"kind"}:
        return {"kind": "zero"}
    if value["kind"] != "monomial-tail" or set(value) != {"kind", "value", "denominator_power"}:
        raise ValueError("exact symbolic base fields required")
    denominator = old.integer(value["denominator_power"], 0, 32)
    return {"kind": "monomial-tail", "denominator_power": denominator,
            "value": old.validate_tail(value["value"], ell, denominator)}


def _base_coordinate(base, j):
    return {} if base["kind"] == "zero" else old.coordinate(base["value"], j)


def read_section(value, ell):
    if type(value) is not dict or set(value) != {"finite_parameters", "limit", "tail"}:
        raise ValueError("literal finite parameter prefix, limit, symbolic tail required")
    if type(value["finite_parameters"]) is not list or len(value["finite_parameters"]) > 8:
        raise ValueError("bounded literal parameter prefix required")
    tail = value["tail"]
    if (type(tail) is not dict or set(tail) != {"kind", "index_offset", "exponent_slope", "exponent_shift", "coefficient"}
            or type(tail["kind"]) is not str or tail["kind"] != "moving-monomial"):
        raise ValueError("literal moving-monomial tail required")
    return {"finite_parameters": [_base(v, ell) for v in value["finite_parameters"]],
            "limit": _base(value["limit"], ell),
            "tail": {"kind": "moving-monomial",
                     "index_offset": old.integer(tail["index_offset"], 0, 8),
                     "exponent_slope": old.integer(tail["exponent_slope"], -4, 4),
                     "exponent_shift": old.integer(tail["exponent_shift"], -16, 16),
                     "coefficient": old.integer(tail["coefficient"], 1, ell-1)}}


def section_coordinate(section, parameter, coordinate, ell):
    """Evaluate a validated exact section; no finite prefix replaces its tail."""
    if type(coordinate) is not int or coordinate < 0:
        raise ValueError("nonnegative literal coordinate required")
    if type(parameter) is str and parameter == "infinity":
        return _base_coordinate(section["limit"], coordinate)
    if type(parameter) is not int or parameter < 0:
        raise ValueError("nonnegative parameter or infinity required")
    prefix, tail = section["finite_parameters"], section["tail"]
    if parameter < len(prefix):
        return _base_coordinate(prefix[parameter], coordinate)
    result = deepcopy(_base_coordinate(section["limit"], coordinate))
    if coordinate == parameter+tail["index_offset"]:
        e = tail["exponent_slope"]*parameter+tail["exponent_shift"]
        coefficient = (result.get(e, 0)+tail["coefficient"]) % ell
        if coefficient:
            result[e] = coefficient
        else:
            result.pop(e, None)
    return result


def fracture_analysis(packet):
    ell = _guard(packet, "fracture-sections")
    section = read_section(packet["section"], ell)
    parameters = _parameters(packet["probe_parameters"])
    coordinates = packet["probe_coordinates"]
    if type(coordinates) is not list or not 1 <= len(coordinates) <= 16:
        raise ValueError("one to sixteen literal copy coordinates required")
    coordinates = [old.integer(j, 0, 32) for j in coordinates]
    if len(set(coordinates)) != len(coordinates):
        raise ValueError("distinct copy coordinates required")
    tail, start = section["tail"], len(section["finite_parameters"])
    bases = section["finite_parameters"]+[section["limit"]]
    base_bound = max((v.get("denominator_power", 0) for v in bases), default=0)
    bound = None if tail["exponent_slope"] < 0 else max(
        base_bound, -(tail["exponent_slope"]*start+tail["exponent_shift"]), 0)
    requested = packet["requested_uniform_denominator"]
    if requested is not None:
        requested = old.integer(requested, 0, 32)
        if bound is None or requested < bound:
            raise ValueError("entered uniform denominator not certified by the entire symbolic tail")
    checks = []
    for t in parameters:
        for j in coordinates:
            f = section_coordinate(section, t, j, ell)
            r = {e: c for e, c in f.items() if e >= 0}
            m = {e: (-c) % ell for e, c in f.items() if e < 0}
            difference = {e: (r.get(e, 0)-m.get(e, 0)) % ell for e in set(r)|set(m)}
            if difference != f:
                raise ArithmeticError("continuous principal-part difference identity failed")
            checks.append({"parameter": t, "coordinate": j,
                           "input": [[e, c] for e, c in sorted(f.items())],
                           "R_part": [[e, c] for e, c in sorted(r.items())],
                           "M_x_part": [[e, c] for e, c in sorted(m.items())]})
    thresholds = [{"coordinate": j,
                   "fixed_from_parameter": max(start, j-tail["index_offset"]+1, 0)}
                  for j in coordinates]
    return {"schema": "Theory331ContinuousPolynomialFracture-v1", "input": deepcopy(packet),
            "normalized_section": section, "signed_coordinate_checks": checks,
            "coordinate_stability_thresholds": thresholds,
            "continuity_authority": "all-coordinate eventual equality for declared moving tail; written continuous lift theorem",
            "uniform_denominator_power": bound,
            "moving_tail_uniform_valuation_null": tail["exponent_slope"] > 0,
            "exact_sequence": "0->C(T,M)->C(T,R) direct-sum C(T,M_x)->C(T,R_x)->0",
            "H0_homotopy_fibre": "C(T,M)", "H1_homotopy_fibre": 0,
            "principal_part_lift_continuous": True,
            "principal_part_lift_S_linear": False,
            "principal_part_target_topology": "M_x subspace of product_j Tate K; NOT discrete",
            "same_site_realization": "i_* of ordinary S-section modules on unchanged complex-topological B",
            "C_T_identified_with_solid_or_condensed_sections": False,
            "automatic_promotions": 0}


def _state_section(value, ell):
    if type(value) is not dict or set(value) != {"finite_parameters", "limit", "tail"}:
        raise ValueError("literal finite state prefix, limit and moving layer required")
    prefix = value["finite_parameters"]
    tail = value["tail"]
    if type(prefix) is not list or len(prefix) > 8:
        raise ValueError("bounded literal state prefix required")
    if (type(tail) is not dict or set(tail) != {"kind", "outer_offset", "D_vector"}
            or type(tail["kind"]) is not str or tail["kind"] != "moving-D-layer"):
        raise ValueError("literal moving-D-layer tail required")
    return {"finite_parameters": [prev._read_state(v, ell) for v in prefix],
            "limit": prev._read_state(value["limit"], ell),
            "tail": {"kind": "moving-D-layer", "outer_offset": old.integer(tail["outer_offset"], 0, 8),
                     "D_vector": prev._rows(tail["D_vector"], ell, negative=True)}}


def state_at(section, parameter, ell):
    if type(parameter) is str and parameter == "infinity":
        return deepcopy(section["limit"])
    if type(parameter) is not int or parameter < 0:
        raise ValueError("literal nonnegative parameter or infinity required")
    if parameter < len(section["finite_parameters"]):
        return deepcopy(section["finite_parameters"][parameter])
    state, tail = deepcopy(section["limit"]), section["tail"]
    layers = [[] for _ in range(parameter+tail["outer_offset"])]+[tail["D_vector"]]
    state["layers"] = prev._w_add(state["layers"], layers, ell)
    return state


def stationary_analysis(packet):
    ell = _guard(packet, "stationary-sections")
    section = _state_section(packet["state_section"], ell)
    n = old.integer(packet["iterations"], 0, 16)
    power = old.integer(packet["division_power"], 1, 8)
    checks = []
    for t in _parameters(packet["probe_parameters"]):
        state = state_at(section, t, ell)
        image = deepcopy(state)
        for _ in range(n):
            image = prev._sigma(image)
        if prev._tail(prev._sigma(state)) != state:
            raise ArithmeticError("section stationary split-monic identity failed")
        checks.append({"parameter": t, "state": state, "sigma_n_state": image})
    d = section["tail"]["D_vector"]
    division = [{"copy_index": row["copy_index"], "terms": [[e-power, c] for e, c in row["terms"]]}
                for row in d]
    recovered = [{"copy_index": row["copy_index"], "terms": [[e+power, c] for e, c in row["terms"]]}
                 for row in division]
    if recovered != d:
        raise ArithmeticError("continuous x-power quotient division section failed")
    return {"schema": "Theory331ContinuousStationaryTower-v1", "input": deepcopy(packet),
            "normalized_section": section, "pointwise_shift_checks": checks,
            "x_power_D_preimage": division, "x_power_division_checked": True,
            "C_T_I_injective_as_ordinary_A_module": True,
            "injectivity_authority": "continuous zero-preserving division sections plus DVR Baer criterion; written proof",
            "W_T": "C(T,D^(omega)) with product-subspace topology",
            "X": "C(T,D)", "W_T_equals_X_direct_sum": False,
            "moving_outer_support_continuous": True,
            "H0_Rlim": "C(T,U)", "H1_Rlim": "X^omega/(W_T+Delta(X))",
            "H_q_ge_2": 0, "H1_nonzero": True,
            "H1_equals_C_T_of_old_H1_claimed": False,
            "same_site_realization": "i_* ordinary A-section modules; Roos products on same point-supported site",
            "automatic_promotions": 0}


def selection_analysis(packet):
    ell = _guard(packet, "selection-obstruction")
    d = prev._rows(packet["D_vector"], ell, negative=True)
    if not d:
        raise ValueError("nonzero entered D vector required for the separator")
    offset = old.integer(packet["threshold_offset"], 0, 8)
    cutoff = old.integer(packet["neighborhood_cutoff"], 0, 32)
    levels = packet["tower_levels"]
    if type(levels) is not list or not 1 <= len(levels) <= 8:
        raise ValueError("bounded literal tower levels required")
    levels = [old.integer(n, 0, 32) for n in levels]
    parameters = _parameters(packet["probe_parameters"])
    values = [{"tower_level": n, "parameter": t,
               "p_n_value": deepcopy(d) if type(t) is int and t <= n+offset else []}
              for n in levels for t in parameters]
    return {"schema": "Theory331ContinuousDiagonalSeparator-v1", "input": deepcopy(packet),
            "entered_D_vector": d, "exact_prefix_values": values,
            "symbolic_tower_formula": "p_n(t)=d if t is finite and t<=n+offset; p_n(infinity)=0",
            "each_p_n_continuous": "finite clopen support {0,...,n+offset}",
            "every_parameter_H1_class_zero": True,
            "forced_diagonal": "c(t)=d for every finite t; c(infinity)=0",
            "forced_diagonal_continuous": False,
            "neighborhood_witness": {"tail_neighborhood_cutoff": cutoff,
                                     "finite_parameter": cutoff+1,
                                     "finite_value": deepcopy(d), "infinity_value": []},
            "section_H1_class_nonzero": True,
            "nonzero_authority": "unique pointwise eventual diagonal and explicit discontinuity; full symbolic proof",
            "evaluation_is_conservative_on_section_H1": False,
            "C_T_of_quotient_identification_constructed": False,
            "automatic_promotions": 0}


def hostile_analysis(packet):
    _guard(packet, "topology-hostiles")
    cutoff = old.integer(packet["cutoff"], 0, 32)
    denominator = old.integer(packet["claimed_denominator"], 0, 32)
    precision = old.integer(packet["precision"], 1, 32)
    n = max(cutoff+1, denominator+1)
    return {"schema": "Theory331TopologicalSectionHostiles-v1", "input": deepcopy(packet),
            "pointwise_not_uniform_null": {"formula": "f(n)=e_n; f(infinity)=0",
                "continuous_product_subspace": True, "every_value_in_R": True,
                "uniform_null": False, "witness_coordinate": cutoff+1,
                "witness_valuation": 0, "fails_precision": precision,
                "continuous_in_uniform_x_adic_R": False},
            "pointwise_not_uniform_denominator": {"formula": "g(n)=x^-n e_n; g(infinity)=0",
                "continuous_product_subspace": True, "every_value_in_R_x": True,
                "uniform_denominator": False, "witness_parameter": n,
                "witness_coordinate": n, "witness_exponent": -n,
                "entered_denominator": denominator},
            "discrete_principal_lift_failure": {"formula": "h(n)=x^-1 e_n; h(infinity)=0",
                "continuous_R_x_section": True, "principal_M_x_product_continuous": True,
                "principal_M_x_discrete_continuous": False,
                "continuous_fracture_surjective_with_M_x_discrete": False,
                "nonzero_tail_witness_parameter": cutoff+1},
            "noncompact_extension_failure": {"domain": "N-discrete, not the declared compact T",
                "formula": "a(n)=sum_(j<=n)e_j", "each_value_in_R": True,
                "coordinatewise_limit": "(1)_j", "limit_in_R": False,
                "extends_to_compact_T_into_R": False},
            "Laurent_coefficient_product_not_Tate": {"formula": "x^-n tends to0 coefficientwise, not in Tate K",
                "A_action_hostile": "a_n=x^n tends to0 in A but a_n*x^-n=1",
                "joint_A_action_continuity_under_that_wrong_topology": False},
            "compactness_supplies_global_uniform_support_or_denominator": False,
            "automatic_promotions": 0}


def finite_free_analysis(packet):
    _guard(packet, "finite-free-sections")
    slope = old.integer(packet["decay_slope"], 1, 4)
    shift = old.integer(packet["decay_shift"], 0, 8)
    orders = packet["orders"]
    if type(orders) is not list or not 1 <= len(orders) <= 8:
        raise ValueError("one to eight literal finite coefficient orders required")
    orders = [old.integer(n, 1, 16) for n in orders]
    parameters = _parameters(packet["probe_parameters"])
    reductions = []
    for n in orders:
        cutoff = max(0, (n-shift+slope-1)//slope)
        values = [{"parameter": t,
                   "terms_mod_x_N": [[slope*t+shift, 1]]
                   if type(t) is int and slope*t+shift < n else []}
                  for t in parameters]
        reductions.append({"order": n, "tail_zero_from_parameter": cutoff, "values": values})
    return {"schema": "Theory331FiniteFreeContinuousSections-v1", "input": deepcopy(packet),
            "finite_free_k_coefficient_rank": 1,
            "section": "h(n)=x^(slope*n+shift);h(infinity)=0",
            "finite_reductions": reductions,
            "section_continuous_A_adic": True, "section_locally_constant_at_infinity": False,
            "tensor_map": "C(T,k) tensor_k A -> C(T,A)",
            "tensor_map_injective": True, "tensor_map_surjective": False,
            "tensor_image": "locally constant A-valued sections on compact T",
            "continuous_sections_inverse_limit": "C(T,A)=lim_N C(T,A/x^N)",
            "coefficient_section_bonds_surjective": True,
            "derived_x_completion_of_tensor": "C(T,A)[0]",
            "H1_derived_x_completion": 0,
            "rank_one_witness_authority": "actual adic section and full eventual-zero reduction formula; written proof",
            "same_site_realization": "ordinary A-section skyscraper on unchanged B",
            "solid_tensor_or_perfectoid_identification": False,
            "automatic_promotions": 0}


def receive_packet(packet):
    _guard(packet)
    return {"fracture-sections": fracture_analysis, "stationary-sections": stationary_analysis,
            "selection-obstruction": selection_analysis, "topology-hostiles": hostile_analysis,
            "finite-free-sections": finite_free_analysis}[packet["mode"]](packet)


def certificate():
    return {"schema": "Theory331ContinuousCompletionEvidence-v1",
            "baseline": "0a9383c1ad20cd315671ee4c04470e5b1becb870",
            "role": "reused conditioned completion specialist, not fresh blind reviewer",
            "authority": "written native continuous-section and Roos proofs plus exact declared symbolic subclasses; root adjudicates",
            "fracture": receive_packet(fixture("fracture-sections")),
            "stationary": receive_packet(fixture("stationary-sections")),
            "selection": receive_packet(fixture("selection-obstruction")),
            "hostiles": receive_packet(fixture("topology-hostiles")),
            "finite_free": receive_packet(fixture("finite-free-sections")),
            "source_contrast": {"corpus_read_after_root_blind_freeze_signal": True,
                "2609.28141v2": "solid analytic-stack full-faithfulness with actual Huber/group/descent inputs; not this C(T,-)",
                "2403.08472v3": "ordinary embedding does not preserve general infinite products; compact solid tensor result not imported",
                "pins": {
                    "2609.28141v2": {"archive_sha256": "00f9acf856d667fbcd022be9da2d2bec02e385c8dbdc0a520ac6c6c3a1cd108a",
                        "tex_sha256": "b5748d2e7aa5e7a5abba05c8659ae8328193d1d4f44888e4658bd0d43f0f66bf",
                        "tex": "LocallyAnalyticRepresentations.tex", "lines": [[411, 418], [711, 774], [1748, 1803]]},
                    "2403.08472v3": {"archive_sha256": "220b7f33232e66e06b144fb1fd805abd15c1e26bdd4647e590d640deb6035611",
                        "tex_sha256": "ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c",
                        "tex": "general_solid.tex", "lines": [[1, 163]]}},
                "independent_native_skeptic": "point_supported_rlim_skeptic: coordinate principal lift, pointwise support, Roos reconstruction checked read-only",
                "ordinary_to_solid_or_perfectoid_adapter": False},
            "automatic_promotions": 0}
