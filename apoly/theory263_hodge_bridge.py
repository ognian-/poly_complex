"""Exact chart/valuation receipts for the inherited quotient's quadratic base change.

The native scheme construction, Chow rational equivalence and proper
localization argument are in theory263-hodge-bridge.md. These checks are not
a fourfold-join, regulator, or kernel-checked geometric proof.
"""

from fractions import Fraction

try:
    from .theory262_semistable import FAMILY_ID, _central, _integer, _rational, _v
except ImportError:
    from theory262_semistable import FAMILY_ID, _central, _integer, _rational, _v


REFINED_PRODUCT_ID = "Theory263-resolved-quadratic-base-change-D_t-times-D_minus_t"


def quadratic_node_charts(central_t=2, *, ramification=2, family_id=FAMILY_ID):
    """Check the two strict-transform charts and their reciprocal/tau lifts."""
    c = _central(central_t)
    if _integer(ramification, "ramification") != 2:
        raise ValueError("only the inherited quadratic r=R^2 refinement is constructed")
    if family_id != FAMILY_ID:
        raise ValueError("foreign family: no arbitrary nodal or octic receiver")
    z, a, W, t = _v("z"), _v("s"), _v("W"), _v("t")
    ai = _v("s", -1)
    old_s, R = z * a**2, z * a
    source = W**2 - z**4 + t + old_s**4
    other_chart = W**2 - (old_s * ai**2)**4 + t + old_s**4
    reciprocal_target = -W**2 - old_s**4 - t + z**4
    tau_target = W**2 - (-z)**4 + t + ((-z) * (-a)**2)**4
    checks = {
        "zs_equals_R_squared": z * old_s - R**2,
        "overlap_b_equals_inverse_a": other_chart - source,
        "overlap_R_agrees": old_s * ai - R,
        "reciprocal_changes_t_and_i_squared": reciprocal_target + source,
        "tau_preserves_equation": tau_target - source,
        "tau_preserves_R": (-z) * (-a) - R,
        "bridge_reciprocal_inverse": a * ai - 1,
        "bridge_tau_square": -(-a) - a,
    }
    residuals = {k: p.residual() for k, p in checks.items()}
    if any(residuals.values()):
        raise AssertionError("quadratic node identity failed")
    return {
        "family_id": FAMILY_ID,
        "carrier_id": REFINED_PRODUCT_ID,
        "central_t": c,
        "ramification": 2,
        "charts": [
            {"coordinates": ["z", "a"], "R": "z*a", "s": "z*a^2"},
            {"coordinates": ["s", "b"], "R": "s*b", "z": "s*b^2"},
        ],
        "overlap": "a*b=1",
        "node_labels": {"W_squared": -c, "distinct_labels": 2},
        "bridge_count": 2,
        "component_genera": [1, 1, 0, 0],
        "dual_graph": {"vertices": 4, "edges": 4, "first_betti": 1},
        "arithmetic_genus": 3,
        "reciprocal_bridge_map": "(a,W)->(1/a,i*W), t->-t",
        "tau_bridge_map": "(a,W)->(-a,W)",
        "exact_residuals": residuals,
        "automatic_promotions": 0,
    }


def refined_graph_boundary(m=1, a=0, c=1, *, central_t=2, odd=True,
                           carrier_id=REFINED_PRODUCT_ID):
    """Receipt for the actual graph-unit u=c R^m(t-central_t)^a.

    Includes all four graph components before any rational equivalence.
    Old r-unit pullback is obtained with m doubled, not by changing the
    central-fibre multiplicity. Only exact nonzero rational constants are
    accepted by this bounded executable interface (the proof permits C*).
    """
    central = _central(central_t)
    m, a = _integer(m, "R exponent"), _integer(a, "collision exponent")
    constant = _rational(c)
    if type(odd) is not bool:
        raise ValueError("odd must be an explicit boolean projector choice")
    if carrier_id != REFINED_PRODUCT_ID:
        raise ValueError("wrong carrier: no singular octic join is bound")
    quadratic_node_charts(central)
    valuation = m + 8 * a
    components = [("M", "T'", 1), ("T", "M'", 1),
                  ("B_plus", "B_prime_i_plus", 0),
                  ("B_minus", "B_prime_i_minus", 0)]
    cycle = []
    for source, target, image_dimension in components:
        signs = [(False, Fraction(valuation))] if not odd else [
            (False, Fraction(valuation, 2)), (True, Fraction(-valuation, 2))]
        for tau, coefficient in signs:
            cycle.append({"source_component": source, "target_component": target,
                          "tau_on_first_factor": tau, "coefficient": str(coefficient),
                          "ord_R": 1, "proper_image_dimension": image_dimension})
    pushed = [dict(x) for x in cycle if x["proper_image_dimension"] == 1]
    return {
        "carrier_id": REFINED_PRODUCT_ID,
        "central_t": central,
        "unit": {"constant": str(constant), "R_exponent": m,
                 "collision_exponent": a, "valuation": valuation},
        "boundary_cycle": cycle,
        "proper_pushforward_cycle": pushed,
        "bridge_terms_retained_before_push": True,
        "odd_bridge_rational_equivalence": (
            "div((A0*B0-A1*B1)/(A0*B0+A1*B1))=Graph(ab=1)-Graph(ab=-1)"
            if odd else None),
        "boundary_nonzero_by_inherited_detector": valuation != 0,
        "native_proof": "theory263-hodge-bridge.md",
        "reduced_central_flat_pullback_claimed": False,
        "full_plane_quotient_diagram_constructed": False,
        "octic_join_adapter_constructed": False,
        "singular_regulator_constructed": False,
        "automatic_promotions": 0,
    }


def pulled_old_unit_boundary(m=1, a=0, c=1, *, central_t=2):
    """Flat pullback on the smooth punctured family: r^m becomes R^(2m)."""
    m = _integer(m, "old r exponent")
    return refined_graph_boundary(2*m, a, c, central_t=central_t)
