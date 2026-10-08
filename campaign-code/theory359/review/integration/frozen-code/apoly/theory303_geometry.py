"""Literal projective charts for joined octic cycle Hilbert components.

The algebraic-geometric theorem is proved in theory303-geometry.md. Exact
equations below corroborate its two-quartic boundary, not arbitrary Hilbert
schemes. Coefficients live in a specified complex extension, never silently Q.
"""
from math import comb, prod

import sympy as s

from apoly.theory302_hodge import DEGREES, containment_residual, joined_equations

BASELINE = "c2a62969e80ec531fc2897dcd5c573d96896f46e"


def orthogonal_profile(degrees):
    if (type(degrees) is not tuple or not degrees
            or any(type(d) is not int or d not in (1, 2, 4) for d in degrees)):
        raise ValueError("exact nonempty native CI multidegree in {1,2,4} required")
    k = degrees.count(4)
    return {"quartic_count": k, "component_count": 1 if k == 0 else 2,
            "component_dimension": comb(k, 2), "cycle_degree": prod(degrees),
            "cycle_dimension": len(degrees)-1,
            "each_component": ("point" if k < 2 else "P1" if k == 2 else
                               "P3" if k == 3 else f"OG+({k},{2*k})"),
            "opposite_sum_hyperplane_coefficient": prod(degrees)//4 if k else None,
            "guards": ["actual CI in fixed smooth Fermat octic",
                       "full factor/cofactor regular sequence",
                       "base algebraically closed of characteristic zero"]}


def _inputs(kinds, chart, parameter, component):
    if (type(kinds) is not tuple or len(kinds) != 2
            or any(type(k) is not str or k not in ("surface4", "six6") for k in kinds)):
        raise ValueError("exactly two named surface4/six6 blocks required")
    if type(chart) is not str or chart not in ("finite", "reciprocal"):
        raise ValueError("chart must be finite or reciprocal")
    if type(component) is not str or component not in ("plus", "minus"):
        raise ValueError("component must be plus or minus")
    if (type(parameter) is bool or not isinstance(parameter, (int, s.Rational))
            or isinstance(parameter, s.Float)):
        raise ValueError("a finite exact rational chart coordinate, not a symbol or float, is required")
    return s.Rational(parameter)


def two_block_projective_cycle(kinds, chart, parameter, component="plus"):
    """Return actual f,g with sum f*g=F, including reciprocal coordinate 0.

    finite parameter t represents [1:t]; reciprocal parameter v represents
    [v:1]. The minus component is based at one addressed factor/cofactor swap.
    No generic smoothness or irreducibility assertion is attached to fibers.
    """
    t = _inputs(kinds, chart, parameter, component)
    x, original_f, original_g = joined_equations(kinds)
    degrees = tuple(d for kind in kinds for d in DEGREES[kind])
    quartics = tuple(j for j, d in enumerate(degrees) if d == 4)
    i, j = quartics
    f, g = list(original_f), list(original_g)
    if component == "minus":
        f[i], g[i] = g[i], f[i]
    p1, p2, h1, h2 = f[i], f[j], g[i], g[j]
    if chart == "finite":
        f[i], f[j] = s.expand(p1+t*h2), s.expand(p2-t*h1)
        projective = (s.Integer(1), t)
    else:
        f[i], f[j] = s.expand(t*p1+h2), s.expand(t*p2-h1)
        g[i], g[j] = p2, -p1
        projective = (t, s.Integer(1))
    packet = {"variables": x, "f": tuple(f), "g": tuple(g),
              "block_kinds": kinds, "quartic_addresses": quartics,
              "chart": chart, "parameter": t, "projective_parameter": projective,
              "component": component, "profile": orthogonal_profile(degrees),
              "coefficient_field": "Q(i,a) embedded in C, i^2=-1, a^4=2 with a chosen",
              "defined_over_Q": False, "coefficient_descent_supplied": False,
              "is_boundary_of_finite_chart": chart == "reciprocal" and t == 0,
              "all_fibers_saturated_flat_CI": True,
              "all_fibers_smooth": False, "all_fibers_integral": False,
              "automatic_promotions": 0}
    assert containment_residual(packet) == 0
    return packet


def isotropic_rows(chart, parameter):
    """Symbolic linear-algebra companion in basis (p1,p2,h1,h2)."""
    if chart == "finite":
        return s.Matrix([[1, 0, 0, parameter], [0, 1, -parameter, 0]])
    if chart == "reciprocal":
        return s.Matrix([[parameter, 0, 0, 1], [0, parameter, -1, 0]])
    raise ValueError("unknown chart")


def receipt():
    rows = []
    for kinds in (("surface4", "surface4"), ("surface4", "six6"), ("six6", "six6")):
        for component in ("plus", "minus"):
            for chart, parameter in (("finite", 0), ("finite", s.Rational(3, 2)),
                                     ("reciprocal", 0), ("reciprocal", s.Rational(2, 3))):
                p = two_block_projective_cycle(kinds, chart, parameter, component)
                rows.append({"blocks": kinds, "component": component, "chart": chart,
                             "parameter": str(parameter), "f": list(map(str, p["f"])),
                             "g": list(map(str, p["g"])), "containment_residual": "0",
                             "profile": p["profile"],
                             "boundary": p["is_boundary_of_finite_chart"]})
    return {"schema": "Theory303NativeOrthogonalHilbert-v1", "baseline": BASELINE,
            "automatic_promotions": 0,
            "authority": "written geometric proof plus literal exact equation checks",
            "main_theorem": "OG(k,2k) identifies an open-and-closed Hilbert subscheme of actual CIs",
            "chow_relation": "each component has one cycle class; Z_plus+Z_minus=(deg(Z)/4)*h^m",
            "small_components": {"k0": "one point", "k1": "two points",
                                 "k2": "two copies of P1", "k3": "two copies of P3"},
            "examples": rows,
            "coefficient_field": "Q(i,a) inside C; a^4=2, i^2=-1",
            "not_claimed": ["all represented cycles smooth or integral", "equations defined over Q",
                            "all Hilbert components of X classified", "general Hodge conjecture",
                            "arbitrary non-Fermat persistence", "geometric proof checked by Lean"]}


if __name__ == "__main__":
    from apoly.theory257_adjudication import install, json_data
    install("theory303-geometry.json", json_data(receipt()))
