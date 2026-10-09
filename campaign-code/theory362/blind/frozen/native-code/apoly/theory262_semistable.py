"""Exact receipts for the *same* Theory248 quotient-curve degeneration.

Geometric existence and the Chow nonvanishing argument are proved in
theory262-semistable.md.  These finite routines verify chart identities,
component bookkeeping, valuations, and explicit cyclotomic singular points.
They are not an octic semistable-reduction or singular-regulator engine.
"""

from fractions import Fraction
from itertools import product
import re


FAMILY_ID = "Theory248-D_t-over-r4=1-t2/4"
PRODUCT_ID = "Theory262-semistable-D_t-times-D_minus_t"
_VARIABLES = ("z", "v", "r", "t", "w", "V", "s", "W", "X", "Y")


def _integer(value, label):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{label} must be an exact integer")
    return value


def _central(value):
    value = _integer(value, "central t")
    if value not in (-2, 2):
        raise ValueError("this receiver is only the named t=2 or t=-2 collision")
    return value


def _rational(value):
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError("constant must be an exact rational")
    if isinstance(value, (int, Fraction)):
        result = Fraction(value)
    elif isinstance(value, str) and re.fullmatch(r"[+-]?\d+(?:/[+-]?\d+)?", value):
        try:
            result = Fraction(value)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError("invalid rational constant") from exc
    else:
        raise ValueError("constant must be an integer or rational string")
    if not result:
        raise ValueError("zero is not a unit")
    return result


class _Polynomial:
    """Small exact Laurent-polynomial calculator; no parser or external CAS."""

    def __init__(self, terms=None):
        self.terms = {key: Fraction(value) for key, value in (terms or {}).items() if value}

    @staticmethod
    def constant(value):
        return _Polynomial({(0,) * len(_VARIABLES): Fraction(value)})

    def __add__(self, other):
        if not isinstance(other, _Polynomial):
            other = self.constant(other)
        out = dict(self.terms)
        for key, value in other.terms.items():
            out[key] = out.get(key, 0) + value
        return _Polynomial(out)

    __radd__ = __add__

    def __neg__(self):
        return _Polynomial({key: -value for key, value in self.terms.items()})

    def __sub__(self, other):
        return self + (-other if isinstance(other, _Polynomial) else -Fraction(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        if not isinstance(other, _Polynomial):
            other = self.constant(other)
        out = {}
        for a, x in self.terms.items():
            for b, y in other.terms.items():
                key = tuple(i + j for i, j in zip(a, b))
                out[key] = out.get(key, 0) + x * y
        return _Polynomial(out)

    __rmul__ = __mul__

    def __pow__(self, exponent):
        if exponent < 0:
            raise ValueError("negative powers require a named Laurent monomial")
        out = self.constant(1)
        for _ in range(exponent):
            out = out * self
        return out

    def residual(self):
        return [{"exponents": list(key), "coefficient": str(value)}
                for key, value in sorted(self.terms.items())]


def _v(name, exponent=1):
    powers = [0] * len(_VARIABLES)
    powers[_VARIABLES.index(name)] = exponent
    return _Polynomial({tuple(powers): 1})


def semistable_quotient_charts(central_t=2, *, family_id=FAMILY_ID):
    """Return checked charts of the explicit normalized double-cover model.

    The base is restricted near (r,t)=(0,central_t), with t+central_t
    invertible.  Blowing up (z,r) in the P1 base and dividing v by r^2 or
    z^2 constructs this model.  The returned genus/regularity interpretation
    uses the accompanying proof, not polynomial identity checks alone.
    """
    c = _central(central_t)
    if family_id != FAMILY_ID:
        raise ValueError("foreign family: this is not an arbitrary hyperelliptic or octic receiver")
    z, v, r, t, w, V, s, W, X, Y = [_v(name) for name in _VARIABLES]
    tail = V**2 - r**4 * w**8 + t * w**4 + 1
    node = W**2 - z**4 + t + s**4
    original_tail = (r**2 * V)**2 - (r * w)**8 + t * (r * w)**4 + r**4
    original_node = (z**2 * W)**2 - z**8 + t * z**4 + (z * s)**4
    sinv = _v("s", -1)
    overlap = s**4 * ((W * sinv**2)**2 - (z * s)**4 * sinv**8 + t * sinv**4 + 1)
    main = Y**2 - 1 + t * X**4 + r**4 * X**8
    # i only enters through i^2=-1 in these equation checks.
    target_main_from_tail = -V**2 - 1 - t * w**4 + r**4 * w**8
    target_tail_from_main = -Y**2 - r**4 * X**8 - t * X**4 + 1
    target_node_from_node = -W**2 - s**4 - t + z**4
    checks = {
        "tail_strict_transform": original_tail - r**4 * tail,
        "node_strict_transform": original_node - z**4 * node,
        "overlap_s4_scaled": overlap - node,
        "reciprocal_tail_to_main": target_main_from_tail + tail,
        "reciprocal_main_to_tail": target_tail_from_main + main,
        "reciprocal_node_swap": target_node_from_node + node,
        "main_quartic_Bezout": (1 - c * X**4) - X * (-4 * c * X**3) * Fraction(1, 4) - 1,
        "tail_quartic_Bezout": (-c * w**4 - 1) - w * (-4 * c * w**3) * Fraction(1, 4) + 1,
        "base_factorization": (t - 2) * (t + 2) + 4 * r**4 - (t**2 - 4 + 4 * r**4),
    }
    residuals = {name: poly.residual() for name, poly in checks.items()}
    if any(residuals.values()):
        raise AssertionError("an explicit chart identity failed")
    return {
        "status": "exact-chart-identities-checked",
        "family_id": FAMILY_ID,
        "central_t": c,
        "base_equation": "t^2+4*r^4-4=0",
        "base_localization": f"t+({c}) is invertible",
        "ramification_order_of_t_minus_central_t": 4,
        "original_infinity_chart": "v^2-z^8+t*z^4+r^4=0",
        "tail_chart": {"equation": "V^2-r^4*w^8+t*w^4+1=0", "map": ["z=r*w", "v=r^2*V"]},
        "node_chart": {"equation": "W^2-z^4+t+s^4=0", "base_map": "r=z*s", "map": ["v=z^2*W"]},
        "component_equations": [
            {"id": "M", "affine_equation": f"Y^2=1-({c})*X^4", "genus": 1, "ord_r": 1},
            {"id": "T", "affine_equation": f"V^2=-({c})*w^4-1", "genus": 1, "ord_r": 1},
        ],
        "nodes": [{"label": "+", "z": 0, "s": 0, "W_squared": -c},
                  {"label": "-", "z": 0, "s": 0, "W_squared": -c}],
        "dual_graph": {"vertices": 2, "edges": 2, "connected_components": 1, "first_betti": 1},
        "arithmetic_genus": 3,
        "regular_total_and_reduced_snc_fibre": "proved in theory262-semistable.md from these charts",
        "reciprocal_maps": {
            "tail_to_target_main": ["X'=w", "Y'=i*V", "t'=-t"],
            "main_to_target_tail": ["w'=X", "V'=i*Y", "t'=-t"],
            "node_to_target_node": ["z'=s", "s'=z", "W'=i*W", "t'=-t"],
            "double_reciprocal": "hyperelliptic involution, not identity",
        },
        "exact_residuals": residuals,
        "generic_fibre_unchanged": True,
        "octic_semistable_model_constructed": False,
        "automatic_promotions": 0,
    }


def graph_unit_boundary(unit_r_power=1, unit_collision_power=0, constant=1,
                        *, central_t=2, carrier_id=PRODUCT_ID, odd=True):
    """Construct the explicit graph-unit localization boundary.

    Unit c*r^m*(t-central_t)^a on the punctured base has valuation m+4a.
    The actual graph maps come from semistable_quotient_charts, rather than
    being arbitrary supplied labels.  The target is homological CH_1 of the
    singular central fibre, NOT its motivic cohomology or a component direct
    sum.  Regularity of the graph suffices; the product total is singular.
    """
    c = _central(central_t)
    m = _integer(unit_r_power, "r exponent")
    a = _integer(unit_collision_power, "collision exponent")
    q = _rational(constant)
    if carrier_id != PRODUCT_ID:
        raise ValueError("foreign carrier: no octic join or arbitrary component adapter is supplied")
    if not isinstance(odd, bool):
        raise ValueError("odd must be boolean")
    charts = semistable_quotient_charts(c)
    valuation = m + 4 * a
    rows = []
    for source, target in (("M", "T'"), ("T", "M'")):
        terms = [("reciprocal-graph", Fraction(valuation))]
        if odd:
            terms = [("reciprocal-graph", Fraction(valuation, 2)),
                     ("source-tau-translated-graph", Fraction(-valuation, 2))]
        for graph, coefficient in terms:
            rows.append({"source_component": source, "target_component": target,
                         "central_surface": f"{source} x {target}", "graph": graph,
                         "coefficient": str(coefficient), "ord_r_on_graph_component": 1})
    return {
        "status": "constructed-labelled-graph-unit-boundary",
        "carrier_id": PRODUCT_ID,
        "source_family_id": charts["family_id"],
        "central_t": c,
        "unit": {"constant": str(q), "r_power": m, "collision_power": a,
                 "collision_factor": f"t-({c})", "valuation": valuation},
        "boundary_convention": "cubical zero-minus-infinity",
        "odd_projector": odd,
        "boundary_cycle": rows,
        "boundary_target": "CH_1(P_0)_Q, homological Chow group of the singular central fibre",
        "source_higher_chow": {"total_dimension": 3, "codimension": 2, "higher_degree": 1, "homological_index": 1},
        "boundary_grading": {"total_dimension": 2, "cycle_dimension": 1, "BM_degree": 2},
        "central_components_are_direct_sum_in_Chow": False,
        "boundary_nonzero": valuation != 0,
        "nonzero_authority": "primitive elliptic H1 tensor H1 projection modulo conductor classes; mathematical proof",
        "product_total_singular_points": 4,
        "graph_passes_through_singular_points": 2,
        "product_total_is_regular": False,
        "graph_total_is_regular": True,
        "full_singular_regulator_constructed": False,
        "indecomposable_claim": False,
        "octic_join_adapter_constructed": False,
        "automatic_promotions": 0,
    }


def _root16_sum(terms):
    """Reduce exact sums in Z[zeta_16] using Phi_16=x^8+1."""
    out = [0] * 8
    for coefficient, exponent in terms:
        quotient, remainder = divmod(exponent, 8)
        out[remainder] += coefficient * (-1 if quotient % 2 else 1)
    return out


def octic_collision_packet(central_t=2):
    """Enumerate the exact 16 lines and 128 isolated unramified-total points.

    On each line x1=A and x4=B; original total singularity requires
    A^8+B^8=0, excluding both endpoints.  The ramified total has every
    point of the 16 lines singular, not merely these 128 points.
    """
    c = _central(central_t)
    epsilon = c // 2
    first = [2 * k + (1 if epsilon == 1 else 0) for k in range(4)]
    second = [2 * k + (0 if epsilon == 1 else 1) for k in range(4)]
    lines, points = [], []
    all_checks = []
    for zeta, xi in product(first, second):
        line_id = f"L-{zeta}-{xi}"
        lines.append({"id": line_id, "zeta_mu8_exponent": zeta, "xi_mu8_exponent": xi,
                      "equations": ["x0=zeta*x1", "x3=xi*x4", "x2=x5=0"]})
        all_checks.append(_root16_sum([(1, 8 * zeta), (epsilon, 0)]))
        all_checks.append(_root16_sum([(1, 8 * xi), (-epsilon, 0)]))
        for h in range(8):
            rho = 2 * h + 1
            coords = [(2 * zeta + rho) % 16, rho, None, (2 * xi) % 16, 0, None]
            all_checks.append(_root16_sum([(1, 8 * rho), (1, 0)]))
            points.append({"line": line_id, "rho_mu16_exponent": rho,
                           "coordinates_mu16_exponents": coords,
                           "zero_coordinates": [2, 5], "x4_normalized_to_one": True})
    if any(any(row) for row in all_checks):
        raise AssertionError("cyclotomic singular-locus identity failed")
    coordinate_keys = {tuple(row["coordinates_mu16_exponents"]) for row in points}
    if len(coordinate_keys) != 128:
        raise AssertionError("singular points were double counted")
    return {
        "family_id": "Theory248-split-octic-pencil",
        "central_t": c,
        "fibre_singular_lines": lines,
        "fibre_singular_line_count": len(lines),
        "line_endpoint_count": 8,
        "lines_through_each_endpoint": 4,
        "unramified_total_extra_gradient": "-epsilon*(x1^8+x4^8)",
        "unramified_total_singular_points": points,
        "unramified_total_singular_point_count": len(points),
        "endpoints_satisfy_extra_gradient": False,
        "point_coordinates_pairwise_distinct": len(coordinate_keys) == len(points),
        "ramified_cover": "r^4=1-t^2/4",
        "ord_r_t_minus_central_t": 4,
        "dt_dr_at_r_zero": 0,
        "ramified_total_singular_locus": "all 16 central singular lines",
        "strict_semistable_total": False,
        "resolution_constructed": False,
        "automatic_promotions": 0,
    }


def nodal_ramification_guard(exponent):
    """Jacobian guard for the local node xy=u^e, not a resolution algorithm."""
    e = _integer(exponent, "ramification exponent")
    if e < 1:
        raise ValueError("ramification exponent must be positive")
    return {"equation": f"x*y=u^{e}", "exponent": e,
            "gradient_at_origin": [0, 0, -1 if e == 1 else 0],
            "regular_total_at_origin": e == 1,
            "strict_semistable_at_origin": e == 1,
            "resolution_constructed": False, "automatic_promotions": 0}
