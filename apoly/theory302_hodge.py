"""Native skew deformations of the Theory301 Fermat-octic block cycles.

Literal equations and exact finite corroboration, not a Hilbert-scheme prover.
The written proof supplies regularity, flatness and the open-chart theorem.
"""
from itertools import combinations
from math import comb

import sympy as s

from apoly.theory301_hodge import seed_equations, reduce_parameter

BASELINE = "94f9a7e84d457e9683410ca150048c79d39b0bdc"
DEGREES = {"point2": (1,), "surface4": (2, 4), "six6": (2, 2, 4)}


def block_kinds(kinds):
    if (type(kinds) is not tuple or not kinds
            or any(type(k) is not str or k not in DEGREES for k in kinds)):
        raise ValueError("nonempty tuple of named point2/surface4/six6 blocks required")
    return kinds


def hilbert_coefficients(variables, degrees, maximum=8):
    """Exact CI Hilbert coefficients, conditional on its regular sequence."""
    if (type(variables) is not int or variables < 1
            or type(maximum) is not int or maximum < 0
            or type(degrees) is not tuple
            or any(type(d) is not int or d < 1 for d in degrees)):
        raise ValueError("exact positive variable/degree counts and nonnegative bound required")
    result = [comb(variables + j - 1, j) for j in range(maximum + 1)]
    for d in degrees:
        result = [value - (result[j-d] if j >= d else 0)
                  for j, value in enumerate(result)]
    return tuple(result)


def deformation_profile(degrees):
    """Degree calculation under the explicit smooth-X/regular-(f,g) guards."""
    if (type(degrees) is not tuple or not degrees
            or any(type(d) is not int or d not in (1, 2, 4) for d in degrees)):
        raise ValueError("native degrees are an exact nonempty tuple in {1,2,4}")
    variables = 2*len(degrees)
    r = hilbert_coefficients(variables, degrees)
    artinian = hilbert_coefficients(variables, degrees + tuple(8-d for d in degrees))
    domain = sum(r[d] for d in degrees)
    rank = r[8]-artinian[8]
    quartics = degrees.count(4)
    tangent = comb(quartics, 2)
    assert domain-rank == tangent
    return {"variables": variables, "cycle_dimension": len(degrees)-1,
            "multidegree": degrees, "quartic_count": quartics,
            "ambient_normal_dimension": domain, "target_degree8_dimension": r[8],
            "artinian_degree8_dimension": artinian[8], "normal_map_rank": rank,
            "fixed_hypersurface_tangent_dimension": tangent,
            "kernel_basis": [(i, j) for i, j in combinations(range(len(degrees)), 2)
                             if degrees[i] == degrees[j] == 4],
            "authority_guard": "actual CI in smooth octic and full (f,g) regular sequence"}


def joined_equations(kinds):
    kinds = block_kinds(kinds)
    size = 2*sum(len(DEGREES[k]) for k in kinds)
    x = s.symbols(f"x0:{size}")
    factors, cofactors, offset = [], [], 0
    for kind in kinds:
        source, _, _, _, f, g = seed_equations(kind)
        address = {source[j]: x[offset+j] for j in range(len(source))}
        factors.extend(p.xreplace(address) for p in f)
        cofactors.extend(p.xreplace(address) for p in g)
        offset += len(source)
    return x, tuple(factors), tuple(cofactors)


def skew_matrix(size, upper_entries, forbidden_variables=()):
    if (type(size) is not int or size < 0 or type(upper_entries) is not tuple
            or len(upper_entries) != comb(size, 2)):
        raise ValueError("one upper-triangular scalar per addressed quartic pair required")
    matrix = s.zeros(size)
    for (i, j), entry in zip(combinations(range(size), 2), upper_entries):
        if type(entry) is bool or not isinstance(entry, (int, s.Expr)):
            raise ValueError("an exact commutative scalar, not text/float/bool, is required")
        entry = s.sympify(entry)
        if (entry.has(s.Float) or entry.is_commutative is not True
                or entry.free_symbols.intersection(forbidden_variables)):
            raise ValueError("coefficients must be exact scalars independent of projective coordinates")
        parameters = tuple(sorted(entry.free_symbols, key=str))
        if parameters:
            if not entry.is_polynomial(*parameters):
                raise ValueError("symbolic scalar entries must be polynomial, with no parameter poles")
            coefficients = s.Poly(entry, *parameters).coeffs()
        else:
            coefficients = (entry,)
        if any(coefficient.is_finite is not True for coefficient in coefficients):
            raise ValueError("all scalar polynomial coefficients must be finite complex numbers")
        matrix[i, j], matrix[j, i] = entry, -entry
    return matrix


def skew_family(kinds, upper_entries):
    """Construct f'=f+A*g at quartic addresses; g is retained literally.

    A may contain symbolic scalar parameters. No smoothness or integrality of
    every resulting cycle is asserted. Every value is a saturated ambient CI.
    """
    kinds = block_kinds(kinds)
    x, f, g = joined_equations(kinds)
    degrees = tuple(d for kind in kinds for d in DEGREES[kind])
    quartics = tuple(i for i, d in enumerate(degrees) if d == 4)
    matrix = skew_matrix(len(quartics), upper_entries, x)
    changed = list(f)
    for i, address in enumerate(quartics):
        changed[address] = s.expand(f[address] + sum(matrix[i, j]*g[b]
                                                    for j, b in enumerate(quartics)))
    assert s.expand(sum(p*q for p, q in zip(changed, g))
                    - sum(p*q for p, q in zip(f, g))) == 0
    return {"variables": x, "f": tuple(changed), "g": g, "original_f": f,
            "quartic_addresses": quartics, "skew_matrix": matrix,
            "profile": deformation_profile(degrees), "block_kinds": kinds,
            "all_parameter_values_contained": True,
            "all_parameter_values_flat_CI": True,
            "all_parameter_values_smooth_cycles": False,
            "all_parameter_values_integral_cycles": False,
            "fixed_ambient_Fermat_only": True,
            "automatic_promotions": 0}


def containment_residual(packet):
    x, f, g = packet["variables"], packet["f"], packet["g"]
    a, eta = s.symbols("a eta")
    residual = sum(p*q for p, q in zip(f, g))-sum(z**8 for z in x)
    return reduce_parameter(reduce_parameter(residual, a, 4, 2), eta, 8, -1)


def receipt():
    t, u, v = s.symbols("t u v")
    rows = []
    for kinds, entries in ((("six6",), ()),
                           (("surface4", "surface4"), (t,)),
                           (("six6", "six6", "six6"), (t, u, v)),
                           (("point2", "surface4", "six6"), (t,))):
        packet = skew_family(kinds, entries)
        assert containment_residual(packet) == 0
        rows.append({"blocks": kinds, "profile": packet["profile"],
                     "parameters": list(map(str, entries)),
                     "f": list(map(str, packet["f"])), "g": list(map(str, packet["g"])),
                     "quartic_addresses": packet["quartic_addresses"],
                     "containment_residual": "0"})
    return {"schema": "Theory302NativeJoinDeformation-v1", "baseline": BASELINE,
            "automatic_promotions": 0,
            "authority": "written receiver-local algebraic proof plus exact symbolic corroboration",
            "theorem": "A^{binom(k4,2)} is an open Hilbert chart of saturated CIs in fixed smooth Fermat X",
            "tangent_dimension": "binom(k4,2)",
            "cycle_relation": "all chart fundamental cycles are rationally equivalent in CH(X)",
            "examples": rows,
            "historical_boundary": "Theory295 fixed fourfold k4=1 is rigid; its base family is not new",
            "not_claimed": ["smoothness or integrality of every chart fiber", "non-Fermat persistence",
                            "new Hodge cohomology classes", "general Hodge conjecture",
                            "full Hilbert component compactification", "Lean algebraic-geometry proof"]}
