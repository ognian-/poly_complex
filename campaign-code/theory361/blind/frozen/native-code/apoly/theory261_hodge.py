"""Exact finite receipts for Theory261's native boundary and obstruction notes.

These routines do not construct arbitrary cycles, decide semiregularity of a
twisted object, or promote atlas claims.  The geometric proofs and provenance
are in theory261-hodge-reopening.md.  No imports execute historical checkers.
"""

from fractions import Fraction
from itertools import product
import re


def _integer(value, label):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{label} must be an exact integer")
    return value


def _rational(value, label):
    if isinstance(value, bool) or isinstance(value, float):
        raise ValueError(f"{label} must be an exact rational")
    if isinstance(value, (int, Fraction)):
        return Fraction(value)
    if isinstance(value, str) and re.fullmatch(r"[+-]?\d+(?:/[+-]?\d+)?", value):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError(f"invalid {label}") from exc
    raise ValueError(f"{label} must be an integer or rational string")


def punctured_p1_unit(constant, finite_punctures, exponents):
    """Construct c*product(t-a)^n on P1 minus the supplied a's and infinity.

    The coefficient field pilot is Q; punctures are distinct rational points.
    The returned divisor is integral.  Its rational class gives the weight-zero
    BM H1 image; constants lie in the kernel of that Betti realization.
    """
    c = _rational(constant, "constant")
    if not c:
        raise ValueError("zero is not a unit")
    if not isinstance(finite_punctures, (list, tuple)) or not isinstance(exponents, (list, tuple)):
        raise ValueError("punctures and exponents must be finite lists")
    if len(finite_punctures) != len(exponents) or len(exponents) > 128:
        raise ValueError("matching lists of length at most 128 are required")
    points = [_rational(x, "puncture") for x in finite_punctures]
    if len(set(points)) != len(points):
        raise ValueError("duplicate punctures require an explicit merged presentation")
    orders = [_integer(n, "exponent") for n in exponents]
    divisor = [{"point": str(a), "order": n} for a, n in zip(points, orders)]
    divisor.append({"point": "infinity", "order": -sum(orders)})
    return {
        "status": "constructed-unit-and-divisor",
        "constant": str(c),
        "factors": [{"root": str(a), "exponent": n} for a, n in zip(points, orders)],
        "compactification": "P1_Q",
        "deleted_points": [str(a) for a in points] + ["infinity"],
        "divisor": divisor,
        "divisor_degree": sum(row["order"] for row in divisor),
        "higher_chow": {"homological_index": 0, "codimension": 1, "higher_degree": 1},
        "realization_target": {"BM_degree": 1, "weight_grade": 0, "rank": len(points)},
        "boundary_nonzero": any(orders),
        "constant_removed_from_Betti_image": True,
        "full_Deligne_regulator_claim": False,
        "automatic_promotions": 0,
    }


def unit_cycle_grading(total_dimension, cycle_codimension):
    """Degree bookkeeping for A|U * {u} and a codimension-one base boundary.

    A is a supplied codimension-p cycle on the smooth total space of dimension
    d.  Geometry/flatness are not established by this integer calculation.
    """
    d = _integer(total_dimension, "total dimension")
    p = _integer(cycle_codimension, "cycle codimension")
    if d < 1 or not 0 <= p <= d - 1:
        raise ValueError("require d >= 1 and 0 <= p <= d-1")
    i = d - p - 1
    return {
        "total_dimension": d,
        "source": {"codimension": p + 1, "higher_degree": 1, "homological_index": i},
        "boundary": {"dimension": d - 1, "codimension": p, "higher_degree": 0,
                     "homological_index": i},
        "BM_source_degree": 2 * i + 1,
        "BM_boundary_degree": 2 * i,
        "weight_grade": -2 * i,
        "geometric_hypotheses_verified": False,
    }


def localization_orders(base_orders, valuation):
    """Multiply a supplied specialization by the unit's integer valuations.

    base_orders are positive ramification/multiplicity indices, not inferred
    from finite samples.  A constant unit has valuation zero.
    """
    v = _integer(valuation, "valuation")
    if not isinstance(base_orders, (list, tuple)) or not base_orders:
        raise ValueError("a nonempty list of local base orders is required")
    orders = [_integer(e, "base order") for e in base_orders]
    if any(e <= 0 for e in orders):
        raise ValueError("base orders must be positive")
    return [e * v for e in orders]


def split_cover_central_branches():
    """Exact central etaleness for a^4*(1-t^2/4)=1, t=0.

    Gaussian-integer pairs encode 1,i,-1,-i and derivative 4*a^3.  This is
    the algebraic etaleness calculation, not a numerical branch selection.
    """
    def multiply(z, w):
        return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])
    roots = ((1, 0), (0, 1), (-1, 0), (0, -1))
    rows = []
    for a in roots:
        a2 = multiply(a, a)
        a3 = multiply(a2, a)
        a4 = multiply(a2, a2)
        derivative = (4 * a3[0], 4 * a3[1])
        if a4 != (1, 0) or derivative == (0, 0):
            raise AssertionError("central cover calculation failed")
        rows.append({"a": list(a), "d_equation_da": list(derivative), "ord_t": 1})
    return {"equation": "a^4*(1-t^2/4)=1", "central_t": 0, "branches": rows,
            "chosen_branch_a": [1, 0], "all_central_multiplicities": [1] * 4,
            "cycle_classes_identified_across_branches": False}


def split_cube_ext2_kernel():
    """Recombine the pinned T127 ordered-pair Ext2 entries, not reprove them.

    For the actual split object the Atiyah class is block diagonal; its trace
    against every off-diagonal Ext2 class is zero in every component.  This
    routine audits dimensions only.  It must not be applied to twisted E_11.
    """
    vertices = tuple(product((0, 1), repeat=3))
    sectors = {"diagonal": 0, "even_to_odd_edge": 0, "odd_to_even_edge": 0,
               "distance_two": 0, "distance_three": 0}
    pairs = []
    for source in vertices:
        for target in vertices:
            distance = sum(a != b for a, b in zip(source, target))
            if distance == 0:
                sector, dimension = "diagonal", 27
            elif distance == 1 and sum(source) % 2 == 0:
                sector, dimension = "even_to_odd_edge", 3
            elif distance == 1:
                sector, dimension = "odd_to_even_edge", 2
            elif distance == 2:
                sector, dimension = "distance_two", 1
            else:
                sector, dimension = "distance_three", 0
            sectors[sector] += dimension
            if dimension and distance:
                pairs.append({"source": list(source), "target": list(target),
                              "Ext2_dimension": dimension})
    return {"object": "Theory125 split F_alt", "sectors": sectors,
            "Ext2_dimension": sum(sectors.values()),
            "off_diagonal_pairs": pairs,
            "semiregularity_kernel_lower_bound": sum(x["Ext2_dimension"] for x in pairs),
            "semiregular": False, "extends_to_E11": False,
            "authority": "dimension audit of inherited Ext data plus separate block-trace proof"}


def even_hyperelliptic_canonical_divisor(genus):
    """Orders of dX/Y for smooth Y²=f(X), deg(f)=2g+2, at split infinities.

    Smoothness, squarefree f and splitting of infinity must be supplied.  The
    computation uses z=1/X, Y=z^(-g-1)*v with v(0) nonzero.
    """
    g = _integer(genus, "genus")
    if g < 2:
        raise ValueError("this pointed-curve pilot requires genus >= 2")
    orders = [g - 1, g - 1]
    m = [1, 1]
    d = sum(m)
    normal_coefficients = [(2 * g - 2) * x - d * y for x, y in zip(m, orders)]
    return {"genus": g, "polynomial_degree": 2 * g + 2,
            "infinity_orders_dX_over_Y": orders, "canonical_degree": sum(orders),
            "marking_m": m, "marking_degree": d,
            "normal_function_divisor_coefficients": normal_coefficients,
            "pullback_normal_function_zero": all(n == 0 for n in normal_coefficients),
            "ambient_rank_theorem_pulled_back_as_rank_claim": False,
            "smoothness_verified": False}
