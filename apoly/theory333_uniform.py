"""Exact symbolic companions for the ordinary uniform-to-weak H1 comparison.

The countable classification and surjectivity are proved in
theory333-uniform.md. These declared families are not a general section solver.
"""
from argparse import ArgumentParser
from copy import deepcopy
import json
from pathlib import Path

import theory329_completion as old
import theory330_completion as arithmetic

BASELINE = "1c60af2fcaa8c462a83e342c850bb5debbe3ff3b"
SCHEMA = "Theory333UniformComparisonInput-v1"


def fixture(mode="kernel-split"):
    common = {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
              "receiver": "actual-uniform-to-weak-stationary-H1-comparison",
              "parameter": "profinite-omega-plus-one", "coefficient": "A=F_ell[[x]];D=direct-sum-inner-K/A",
              "site": "complex-topological-C/(Z+iZ);same-point-0-skyscraper",
              "topologies": "D_u-global-discrete;D_w-coordinate-discrete;W_u-global-discrete;W_w-product-subspace",
              "category": "ordinary-abstract-A-section-modules", "degree_convention": "Roos-cochain-degrees-zero-one",
              "projection": "P_r-retains-inner-indices-j<=r", "output": "bounded-native-companion;not-solid-or-arbitrary-compact",
              "ell": 2, "probe_outer_indices": [0, 1, 4], "probe_parameters": [0, 2, 7, "infinity"]}
    d = [{"copy_index": 0, "terms": [[-1, 1]]}]
    if mode == "kernel-split":
        return {**common, "D_vector": d, "selection_scale": 1, "support_scale": 1,
                "inner_offset": 0, "outer_offset": 0, "claimed_outer_bound": 5,
                "claimed_discrete_tail_cutoff": 7}
    if mode == "surjective-lift":
        return {**common, "moving_D_vector": d, "limit_D_vector": [],
                "moving_period": [1, 0], "limit_period": [1], "inner_offset": 0,
                "claimed_inner_cutoff": 3}
    if mode == "hostile-threshold":
        return {**common, "D_vector": d, "offset": 0, "tail_neighborhood_cutoff": 7}
    raise ValueError("named kernel-split, surjective-lift or hostile-threshold mode required")


def _guard(packet):
    if type(packet) is not dict or type(packet.get("mode")) is not str:
        raise ValueError("literal named comparison packet required")
    expected = fixture(packet["mode"])
    if set(packet) != set(expected):
        raise ValueError("exact fixed-key comparison packet required")
    for key, value in expected.items():
        if type(value) is str and (type(packet[key]) is not str or packet[key] != value):
            raise ValueError("fixed topology/category/projection/receiver/degree guards required")
    return old.prime(packet["ell"])


def _indices(value):
    if type(value) is not list or not 1 <= len(value) <= 16:
        raise ValueError("one to sixteen literal outer probes required")
    value = [old.integer(r, 0, 32) for r in value]
    if len(set(value)) != len(value):
        raise ValueError("distinct outer probes required")
    return value


def _parameters(value):
    if type(value) is not list or not 1 <= len(value) <= 8:
        raise ValueError("one to eight literal parameter probes required")
    result = [t if type(t) is str and t == "infinity" else old.integer(t, 0, 32) for t in value]
    if len(set(result)) != len(result):
        raise ValueError("distinct parameters required")
    return result


def project(rows, cutoff):
    """Actual A-linear inner-coordinate projection on already-read D rows."""
    if type(cutoff) is not int or cutoff < 0:
        raise ValueError("nonnegative literal inner cutoff required")
    return deepcopy([row for row in rows if row["copy_index"] <= cutoff])


def shift(rows, amount):
    if type(amount) is not int or amount < 0:
        raise ValueError("nonnegative inner shift required")
    return [{"copy_index": row["copy_index"]+amount, "terms": deepcopy(row["terms"])} for row in rows]


def scale(rows, coefficient, ell):
    return [{"copy_index": row["copy_index"], "terms": [[e, coefficient*c % ell] for e, c in row["terms"]]}
            for row in rows] if coefficient else []


def times_x(rows, power):
    """Actual quotient A-action, retaining only negative Laurent exponents."""
    if type(power) is not int or power < 0:
        raise ValueError("nonnegative x-power required")
    return [{"copy_index": row["copy_index"], "terms": [[e+power, c] for e, c in row["terms"] if e+power < 0]}
            for row in rows if any(e+power < 0 for e, _ in row["terms"])]


def _D(value, ell, nonzero=True):
    result = arithmetic._rows(value, ell, negative=True)
    if nonzero and not result:
        raise ValueError("nonzero negative Laurent D vector required")
    return result


def _period(value, ell):
    if type(value) is not list or not 1 <= len(value) <= 8:
        raise ValueError("bounded nonempty literal coefficient period required")
    return [old.integer(c, 0, ell-1) for c in value]


def _kernel(packet, ell):
    d = _D(packet["D_vector"], ell)
    sel = old.integer(packet["selection_scale"], 0, ell-1)
    sup = old.integer(packet["support_scale"], 0, ell-1)
    inner = old.integer(packet["inner_offset"], 0, 8)
    outer = old.integer(packet["outer_offset"], 0, 8)
    bound = old.integer(packet["claimed_outer_bound"], 0, 32)
    tail = old.integer(packet["claimed_discrete_tail_cutoff"], 0, 32)
    rows = []
    for r in _indices(packet["probe_outer_indices"]):
        for t in _parameters(packet["probe_parameters"]):
            c = [] if t == "infinity" else scale(shift(d, t+inner), sel, ell)
            splitting = project(c, r)
            support = scale(d, sup, ell) if type(t) is int and t == r+outer else []
            p = arithmetic._add(splitting, support, ell)
            if arithmetic._add(p, splitting, ell, -1) != support:
                raise ArithmeticError("kernel decomposition p-s(phi p)=y failed")
            for power in (0, 1, 3):
                if project(times_x(c, power), r) != times_x(project(c, r), power):
                    raise ArithmeticError("inner projection and actual quotient x-action do not commute")
            rows.append({"outer": r, "parameter": t, "eventual_c": c, "splitting": splitting,
                         "support_part": support, "p": p})
    r_witness = max(bound+1, tail)
    return {"normalized_D": d, "exact_probe_decomposition": rows,
            "symbolic_family": "c(t)=selection_scale*inner-shift_(t+inner_offset)(d); p_r=P_r c+support_scale*d*1_(t=r+outer_offset)",
            "all_p_r_in_Xu": True, "pointwise_eventual_value": "c;zero at infinity",
            "class_in_comparison_kernel": True, "support_component_nonzero": bool(sup),
            "selection_component_nonzero": bool(sel), "uniform_H1_class_nonzero": bool(sel or sup),
            "support_hostile": {"outer": r_witness, "parameter": r_witness+outer,
                                "outside_entered_bound": True, "value": scale(d, sup, ell)},
            "selection_hostile": {"parameter": tail, "c_at_parameter": scale(shift(d, tail+inner), sel, ell),
                                  "c_at_infinity": [], "global_discrete_continuity": not bool(sel)},
            "decomposition_and_projection_x_action_checked": True,
            "splitting_A_linear_authority": "all coefficient operations commute with inner projections; written proof"}


def _lift(packet, ell):
    moving = _D(packet["moving_D_vector"], ell)
    limit = _D(packet["limit_D_vector"], ell, nonzero=False)
    moving_period = _period(packet["moving_period"], ell)
    limit_period = _period(packet["limit_period"], ell)
    offset = old.integer(packet["inner_offset"], 0, 8)
    claimed = old.integer(packet["claimed_inner_cutoff"], 0, 32)
    moving_min = min(row["copy_index"] for row in moving)
    moving_max = max(row["copy_index"] for row in moving)
    limit_max = max((row["copy_index"] for row in limit), default=-1)
    result, bounds = [], []
    for r in _indices(packet["probe_outer_indices"]):
        m, l = moving_period[r % len(moving_period)], limit_period[r % len(limit_period)]
        # Covers all t=0,...,r and infinity exactly by a sufficient support bound.
        b = max(0, r+offset+moving_max if m else 0, limit_max if l else 0)
        stabilization = max(0, b-offset-moving_min+1) if m else 0
        bounds.append({"outer": r, "b_r": b, "uniform_row_stable_from_parameter": stabilization})
        for t in _parameters(packet["probe_parameters"]):
            q = scale(limit, l, ell)
            if t != "infinity":
                q = arithmetic._add(q, scale(shift(moving, t+offset), m, ell), ell)
            u = project(q, b)
            z = arithmetic._add(q, u, ell, -1)
            if (t == "infinity" or t <= r) and z:
                raise ArithmeticError("triangular Ww remainder failed exact vanishing")
            if arithmetic._add(u, z, ell) != q:
                raise ArithmeticError("surjective lift identity q=u+z failed")
            result.append({"outer": r, "parameter": t, "q": q, "u": u, "Ww_remainder": z})
    row_varying = len(set(moving_period)) > 1 or (bool(limit) and len(set(limit_period)) > 1)
    hostile_r = claimed+1
    if not any(moving_period):
        hostile_r = None
    else:
        while not moving_period[hostile_r % len(moving_period)]:
            hostile_r += 1
    return {"normalized_moving_D": moving, "normalized_limit_D": limit,
            "symbolic_family": "q_r(t)=limit_period[r]*limit_D+moving_period[r]*inner-shift_(t+offset)(moving_D);q_r(infinity)=limit_period[r]*limit_D",
            "bounds": bounds, "exact_probe_lift": result,
            "u_r_in_Xu": True, "remainder_in_Ww": True,
            "remainder_zero_for_all_r_ge_finite_parameter": True, "remainder_at_infinity_zero": True,
            "same_weak_H1_class": True, "weak_H1_class_nonzero_for_this_periodic_family": row_varying,
            "uniform_lift_linear_or_canonical_claimed": False,
            "entered_fixed_inner_cutoff_suffices_for_entire_family":
                not any(moving_period) and (not limit or not any(limit_period) or limit_max <= claimed),
            "fixed_cutoff_hostile": {"outer": hostile_r,
                                     "finite_parameter": None if hostile_r is None else claimed+1,
                                     "moving_inner_min": None if hostile_r is None else claimed+1+offset+moving_min}}


def _threshold(packet, ell):
    d = _D(packet["D_vector"], ell)
    offset = old.integer(packet["offset"], 0, 8)
    cutoff = old.integer(packet["tail_neighborhood_cutoff"], 0, 32)
    values = [{"outer": r, "parameter": t,
               "p": deepcopy(d) if type(t) is int and t <= r+offset else []}
              for r in _indices(packet["probe_outer_indices"]) for t in _parameters(packet["probe_parameters"])]
    return {"normalized_D": d, "exact_probe_values": values,
            "each_row_in_Xu": True, "every_point_old_H1_class_zero": True,
            "forced_eventual_c": "d at every finite point;zero at infinity",
            "forced_eventual_c_in_Xw": False, "class_in_comparison_kernel": False,
            "uniform_and_weak_H1_classes_nonzero": True,
            "tail_neighborhood_hostile": {"finite_parameter": cutoff, "c_value": d, "at_infinity": []},
            "pointwise_invisibility_implies_comparison_kernel": False}


def analyze(packet):
    ell = _guard(packet)
    result = {"kernel-split": _kernel, "surjective-lift": _lift,
              "hostile-threshold": _threshold}[packet["mode"]](packet, ell)
    return {"schema": "Theory333UniformComparisonReceipt-v1", "input": deepcopy(packet), "result": result,
            "authority": "exact declared symbolic subclass; full countable theorem in theory333-uniform.md",
            "automatic_promotions": 0, "solid_or_arbitrary_compact_extension": False}


def receive_packet(packet):
    """Strict runtime entrypoint; analyze performs all literal receiver guards."""
    return analyze(packet)


def certificate():
    singleton = fixture()
    singleton["selection_scale"] = 0
    selection = fixture()
    selection["support_scale"] = 0
    return {"schema": "Theory333UniformComparisonEvidence-v1", "baseline": BASELINE,
            "role": "reused conditioned specialist;not fresh blind sample",
            "kernel_mixed": analyze(fixture()), "kernel_support": analyze(singleton),
            "kernel_selection": analyze(selection), "surjective_lift": analyze(fixture("surjective-lift")),
            "threshold_not_kernel": analyze(fixture("hostile-threshold")),
            "written_theorem": {"comparison_H1_surjective": True,
                "kernel_split_exact_sequence": "0->Y/Wu->ker(F)->Xw/Xu->0",
                "splitting": "[c]->[(P_r c)_r]", "kernel": "(Y/Wu) direct-sum (Xw/Xu)",
                "kernel_argument_uses_only_compactness": True,
                "surjectivity_scope": "T=omega+1 only;not arbitrary compact parameters",
                "linear_split_of_Hu_to_Hw_claimed": False,
                "authority": "written countable proof;manual root adjudication required"},
            "automatic_promotions": 0}


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--output")
    args = parser.parse_args()
    encoded = json.dumps(certificate(), indent=2, sort_keys=True)+"\n"
    if args.output:
        Path(args.output).write_text(encoded)
    else:
        print(encoded, end="")
