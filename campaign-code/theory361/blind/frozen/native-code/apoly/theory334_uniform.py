"""Exact support-escape companions on the supplied compact product parameter.

The non-image theorem is proved in theory334-uniform.md. Entered symbolic
support bounds do not certify an arbitrary continuous row by finite sampling.
"""
from argparse import ArgumentParser
from copy import deepcopy
import json
from pathlib import Path

import theory329_completion as old
import theory330_completion as arithmetic

BASELINE = "adfc6bc87ff4f5f90f725eb1194c39f11eb67e85"
SCHEMA = "Theory334CompactProductEscapeInput-v1"


def fixture(mode="support-escape"):
    common = {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
              "receiver": "actual-uniform-to-weak-H1-on-compact-product",
              "parameter": "T=(omega+1)^omega;compact-profinite-metrizable",
              "coefficient": "A=F_ell[[x]];D=direct-sum-inner-K/A",
              "site": "complex-topological-C/(Z+iZ);same-point-0-skyscraper",
              "topologies": "D_u-global-discrete;D_w-coordinate-discrete;W_u-global-discrete;W_w-product-subspace",
              "category": "ordinary-abstract-A-section-modules",
              "axes": "r=outer-tower;j=inner-copy;t_r=independent-product-parameter",
              "degree_convention": "Roos-cochain-degrees-zero-one",
              "output": "bounded-native-support-escape;not-solid-or-finite-prefix-proof",
              "ell": 2, "principal_part": [[-1, 1]]}
    if mode == "support-escape":
        return {**common, "uniform_inner_bounds": {"prefix": [1, 4], "tail_slope": 1, "tail_shift": 2},
                "uniform_row_at_witness": [{"copy_index": 0, "terms": [[-1, 1]]}],
                "diagonal_at_escape_point": [{"copy_index": 2, "terms": [[-1, 1]]}],
                "weak_outer_support_bound": 3, "requested_min_outer": 0,
                "probe_outer_indices": [0, 1, 4, 7],
                "bound_authority": "entered-entire-symbolic-bounds;not-finite-sampling-of-general-continuous-rows"}
    if mode == "weak-row":
        return {**common, "outer_index": 2,
                "product_point": {"prefix": [0, "infinity", 7], "tail": {"kind": "infinity"}},
                "inner_probes": [0, 2, 7], "discrete_tail_cutoff": 9}
    if mode == "hostile-diagonal":
        return {**common, "family": "shared-coordinate", "shared_coordinate": 0,
                "product_point": {"prefix": [7], "tail": {"kind": "infinity"}}}
    raise ValueError("named support-escape, weak-row or hostile-diagonal mode required")


def _guard(packet):
    if type(packet) is not dict or type(packet.get("mode")) is not str:
        raise ValueError("literal compact-product packet required")
    expected = fixture(packet["mode"])
    if set(packet) != set(expected):
        raise ValueError("exact fixed-key compact-product packet required")
    for key, value in expected.items():
        if key != "family" and type(value) is str and (type(packet[key]) is not str or packet[key] != value):
            raise ValueError("actual compact product, axes, topology/category/degree guards required")
    return old.prime(packet["ell"])


def _scalar(value, ell):
    rows = arithmetic._rows([{"copy_index": 0, "terms": value}], ell, negative=True)
    if not rows:
        raise ValueError("nonzero negative principal part in K/A required")
    return rows[0]["terms"]


def _indices(value, limit=128):
    if type(value) is not list or not 1 <= len(value) <= 16:
        raise ValueError("bounded nonempty literal index probes required")
    result = [old.integer(r, 0, limit) for r in value]
    if len(set(result)) != len(result):
        raise ValueError("distinct probes required")
    return result


def read_bounds(value):
    if type(value) is not dict or set(value) != {"prefix", "tail_slope", "tail_shift"}:
        raise ValueError("literal finite bound prefix and affine entire tail required")
    prefix = value["prefix"]
    if type(prefix) is not list or len(prefix) > 8:
        raise ValueError("bounded literal bound prefix required")
    return {"prefix": [old.integer(b, 0, 64) for b in prefix],
            "tail_slope": old.integer(value["tail_slope"], 0, 4),
            "tail_shift": old.integer(value["tail_shift"], 0, 64)}


def bound_at(bounds, r):
    if type(r) is not int or r < 0:
        raise ValueError("nonnegative literal outer coordinate required")
    return bounds["prefix"][r] if r < len(bounds["prefix"]) else bounds["tail_slope"]*r+bounds["tail_shift"]


def escape_point_coordinate(bounds, r):
    """One actual infinite parameter point, not a finite-prefix extrapolation."""
    return 1+max(bound_at(bounds, r), r)


def read_point(value):
    if type(value) is not dict or set(value) != {"prefix", "tail"}:
        raise ValueError("literal product point prefix and symbolic tail required")
    prefix, tail = value["prefix"], value["tail"]
    if type(prefix) is not list or len(prefix) > 8 or type(tail) is not dict:
        raise ValueError("bounded point prefix and literal tail required")
    prefix = [v if type(v) is str and v == "infinity" else old.integer(v, 0, 128) for v in prefix]
    if tail == {"kind": "infinity"} and type(tail.get("kind")) is str:
        return {"prefix": prefix, "tail": {"kind": "infinity"}}
    if set(tail) != {"kind", "slope", "shift"} or type(tail["kind"]) is not str or tail["kind"] != "affine-finite":
        raise ValueError("infinity or affine finite product tail required")
    return {"prefix": prefix, "tail": {"kind": "affine-finite", "slope": old.integer(tail["slope"], 0, 4),
                                       "shift": old.integer(tail["shift"], 0, 64)}}


def point_coordinate(point, r):
    if type(r) is not int or r < 0:
        raise ValueError("nonnegative outer coordinate required")
    if r < len(point["prefix"]):
        return point["prefix"][r]
    tail = point["tail"]
    return "infinity" if tail["kind"] == "infinity" else tail["slope"]*r+tail["shift"]


def q_value(principal, t_r):
    if type(t_r) is str and t_r == "infinity":
        return []
    if type(t_r) is not int or t_r < 0:
        raise ValueError("finite nonnegative coordinate or infinity required")
    return [{"copy_index": t_r, "terms": deepcopy(principal)}]


def _escape(packet, ell, principal):
    bounds = read_bounds(packet["uniform_inner_bounds"])
    u = arithmetic._rows(packet["uniform_row_at_witness"], ell, negative=True)
    c = arithmetic._rows(packet["diagonal_at_escape_point"], ell, negative=True)
    B = old.integer(packet["weak_outer_support_bound"], 0, 64)
    minimum = old.integer(packet["requested_min_outer"], 0, 128)
    J = max((row["copy_index"] for row in c), default=-1)
    r = max(B+1, J+1, minimum, len(bounds["prefix"]))
    b, t_r = bound_at(bounds, r), escape_point_coordinate(bounds, r)
    if any(row["copy_index"] > b for row in u):
        raise ValueError("entered uniform row violates its supplied global inner bound")
    q = q_value(principal, t_r)
    residual = arithmetic._add(arithmetic._add(q, u, ell, -1), c, ell, -1)
    at_escape = next((row["terms"] for row in residual if row["copy_index"] == t_r), [])
    if at_escape != principal or not (t_r > b and t_r > r and r > J and r > B):
        raise ArithmeticError("actual escape coordinate residual failed")
    probes = [{"outer": k, "b_k": bound_at(bounds, k), "t_k": escape_point_coordinate(bounds, k)}
              for k in _indices(packet["probe_outer_indices"])]
    return {"normalized_bounds": bounds, "one_infinite_product_point": "t_k=1+max(b_k,k) for every k>=0",
            "exact_point_probes": probes, "witness_outer": r, "witness_inner": t_r,
            "uniform_inner_bound_at_witness": b, "diagonal_inner_bound": J,
            "weak_outer_support_bound": B, "q_at_witness": q, "u_at_witness": u,
            "c_at_escape_point": c, "w_at_witness_forced_zero": True,
            "full_entered_quotient_residual": residual, "offending_inner_coefficient": deepcopy(principal),
            "escape_coordinate_residual_nonzero": True,
            "symbolic_point_scope": "one parameter point from the entire bound sequence;not one new point per outer probe",
            "quantifier_order": "fixed q;any uniform rows u;one t depending only on u;any w,c;some r",
            "general_continuity_or_bounds_of_unentered_rows_certified": False,
            "infinite_nonimage_authority": "written compact finite-image and one-point support-escape proof"}


def _weak_row(packet, ell, principal):
    r = old.integer(packet["outer_index"], 0, 32)
    point = read_point(packet["product_point"])
    coordinate = point_coordinate(point, r)
    value = q_value(principal, coordinate)
    probes = [{"inner": j, "component": deepcopy(principal) if coordinate == j else []}
              for j in _indices(packet["inner_probes"])]
    N = old.integer(packet["discrete_tail_cutoff"], 0, 128)
    return {"normalized_product_point": point, "parameter_coordinate": coordinate,
            "actual_q_row_value": value, "inner_component_checks": probes,
            "coordinate_formula": "q_(r,j)(t)=d*1_(t_r=j);singleton cylinder is clopen",
            "q_r_in_Xw": True, "q_r_in_Xu": False,
            "global_discrete_continuity_hostile": {"all_other_coordinates": "infinity", "t_r": N,
                                                   "q_value": q_value(principal, N), "at_all_infinity": []},
            "finite_inner_projection_globally_discrete_continuous": True,
            "continuity_authority": "actual cylinder maps for every inner coordinate;written proof,not probes"}


def _diagonal(packet, ell, principal):
    family = packet["family"]
    if type(family) is not str or family not in ("shared-coordinate", "fixed-inner"):
        raise ValueError("shared-coordinate or fixed-inner hostile family required")
    shared = old.integer(packet["shared_coordinate"], 0, 8)
    point = read_point(packet["product_point"])
    value = q_value(principal, point_coordinate(point, shared)) if family == "shared-coordinate" else q_value(principal, shared)
    return {"family": family, "normalized_product_point": point, "every_outer_row_at_point": value,
            "actual_diagonal_section": "c(t)=d in copy t_shared if finite;0 otherwise" if family == "shared-coordinate" else "constant d in fixed inner copy",
            "diagonal_in_Xw": True, "diagonal_in_Xu": family == "fixed-inner",
            "weak_H1_class_zero": True, "uniform_zero_lift_exists": True,
            "uniform_zero_lift": "u_r=0;w=0;q=Delta(c)",
            "nonuniform_rows_alone_imply_nonimage": False,
            "independent_product_coordinate_escape_applies": False}


def analyze(packet):
    ell = _guard(packet)
    principal = _scalar(packet["principal_part"], ell)
    result = {"support-escape": _escape, "weak-row": _weak_row,
              "hostile-diagonal": _diagonal}[packet["mode"]](packet, ell, principal)
    return {"schema": "Theory334CompactProductEscapeReceipt-v1", "input": deepcopy(packet), "result": result,
            "automatic_promotions": 0, "ordinary_A_module_only": True,
            "solid_or_perfectoid_comparison_supplied": False}


def receive_packet(packet):
    return analyze(packet)


def certificate():
    fixed = fixture("hostile-diagonal")
    fixed["family"] = "fixed-inner"
    return {"schema": "Theory334CompactProductEscapeEvidence-v1", "baseline": BASELINE,
            "role": "reused conditioned uniform specialist;not fresh blind sample",
            "escape": analyze(fixture()), "weak_row": analyze(fixture("weak-row")),
            "shared_diagonal_hostile": analyze(fixture("hostile-diagonal")), "fixed_diagonal_hostile": analyze(fixed),
            "written_theorem": {"T": "(omega+1)^omega", "fixed_q_nonimage_class": True,
                "comparison_F_not_surjective": True, "cokernel_nonzero": True,
                "countable_compact_surjectivity_sufficient": True,
                "countable_compact_authority": "root-proposed independently reconstructed written enumeration proof;not executable generic-space checker",
                "countability_is_iff_claimed": False,
                "Theory333_compact_kernel_split_preserved": True,
                "Theory333_omega_plus_one_surjectivity_unchanged": True,
                "authority": "written full infinite proof;root manual adjudication required"},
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
