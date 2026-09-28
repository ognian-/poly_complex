"""Literal Fermat-octic CI block compiler; finite checks are not geometric proofs.

The written proof certifies prime saturated seed ideals and their actual joins.
This module returns addressed equations/graph recipes, never a numerical Betti
period basis, integral saturation, generic-family result, or atlas promotion.
"""
from collections import Counter, deque
from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial

import sympy as s

BASELINE = "c065ac3cb28cd67a4290a3fbb00431c21958ef73"
UNITS = (1, 3, 5, 7)
SURFACE_SEED = (6, 1, 5, 4)
SIX_SEED = (1, 1, 6, 5, 5, 6)


def character(alpha):
    if (type(alpha) is not tuple or len(alpha) < 2 or len(alpha) % 2
            or any(type(a) is not int or not 1 <= a <= 7 for a in alpha)
            or sum(alpha) % 8):
        raise ValueError("even tuple length >=2, exact entries 1..7, sum zero mod8 required")
    return alpha


def unit_orbit(alpha):
    return tuple(sorted({tuple(u*a % 8 for a in character(alpha)) for u in UNITS}))


def rational_hodge(alpha):
    return all(sum(row) == 4*len(alpha) for row in unit_orbit(alpha))


def differences(alpha):
    n = Counter(character(alpha))
    return n[1]-n[7], n[2]-n[6], n[3]-n[5]


def multiplicity_hodge(alpha):
    d1, d2, d3 = differences(alpha)
    return d1 == -d2 == -d3


def signed_coordinate_powers(signs):
    """y_j=eta**lambda_j*x_j changes sum signs[j]*x_j**8 into sum y_j**8."""
    if (type(signs) is not tuple or len(signs) < 2 or len(signs) % 2
            or any(type(e) is not int or e not in (-1, 1) for e in signs)):
        raise ValueError("even exact sign tuple required")
    return tuple(0 if e == 1 else 1 for e in signs)


def compile_character(alpha):
    """Return a deterministic native-CI join recipe for an all-middle orbit.

    A block's slots are in SEED VARIABLE ORDER, not sorted coordinate order:
    substitute seed x_j -> target x_slots[j]. This automatically includes the
    inverse-index variance convention for character pullback. No Galois action
    on cycles is performed: seed_unit selects a component already in that CI.
    """
    alpha = character(alpha)
    if not rational_hodge(alpha):
        raise ValueError("the rational orbit has a non-middle Hodge conjugate")
    queues = {r: deque(j for j, a in enumerate(alpha) if a == r) for r in range(1, 8)}
    blocks = []

    def take(kind, support, unit):
        slots = tuple(queues[r].popleft() for r in support)
        blocks.append({"kind": kind, "slots": slots, "source_character": support,
                       "seed_unit": unit,
                       "variable_rule": "seed x_j -> target x_slots[j]"})

    for r in (1, 2, 3):
        while queues[r] and queues[8-r]:
            take("point2", (r, 8-r), None)
    while len(queues[4]) >= 2:
        take("point2", (4, 4), None)
    d = len(queues[1])-len(queues[7])
    unit = 1 if d >= 0 else 3
    if abs(d) % 2:
        take("surface4", tuple(unit*r % 8 for r in SURFACE_SEED), unit)
    for _ in range(abs(d)//2):
        take("six6", tuple(unit*r % 8 for r in SIX_SEED), unit)
    assert not any(queues.values())
    flattened = tuple(j for block in blocks for j in block["slots"])
    assert sorted(flattened) == list(range(len(alpha)))
    assert all(tuple(alpha[j] for j in block["slots"]) == block["source_character"]
               for block in blocks)
    return {"schema": "Theory301FermatCIRecipe-v1", "character": alpha,
            "length": len(alpha), "hypersurface_dimension": len(alpha)-2,
            "cycle_dimension": len(alpha)//2-1,
            "orbit": unit_orbit(alpha), "rational_orbit_rank": len(unit_orbit(alpha)),
            "difference_d": d, "blocks": blocks,
            "flattened_seed_to_target_permutation": flattened,
            "join_count": len(blocks)-1,
            "ci_multidegrees": tuple(degree for block in blocks
                                      for degree in {"point2": (1,),
                                                     "surface4": (2, 4),
                                                     "six6": (2, 2, 4)}[block["kind"]]),
            "equation_recipe": "sum of addressed prime seed ideals in disjoint variables",
            "cycle_span_recipe": "p_orbit applied to all diagonal translates of the actual CI class",
            "coefficient_domain": "signed rational cycle combinations on complex Fermat octics",
            "signed_coordinate_adapter": "y_j=eta*x_j at negative signs; eta^8=-1",
            "actual_ci_producer": True, "numerical_cycle_basis": False,
            "integral_cycle_basis": False, "all_smooth_fibres": False,
            "automatic_promotions": 0}


def seed_equations(kind):
    """Exact interleaved (f,g) data; a**4=2 or eta**8=-1 must be imposed."""
    a, eta = s.symbols("a eta")
    if kind == "point2":
        x = s.symbols("x0:2")
        f = (x[0]-eta*x[1],)
        g = (sum(x[0]**(7-j)*(eta*x[1])**j for j in range(8)),)
        return x, eta, 8, -1, f, g
    if kind == "surface4":
        x = s.symbols("x0:4")
        f = (x[0]**2-a*x[1]*x[2], x[3]**4-s.I*(x[1]**4+x[2]**4))
        g = (sum(x[0]**(6-2*j)*(a*x[1]*x[2])**j for j in range(4)),
             x[3]**4+s.I*(x[1]**4+x[2]**4))
        return x, a, 4, 2, f, g
    if kind == "six6":
        x = s.symbols("x0:6")
        u, v = x[0]**4+x[3]**4, x[1]**4+x[4]**4
        f = (x[2]**2-a*x[0]*x[3], x[5]**2-a*x[1]*x[4], u+s.I*v)
        g = (sum(x[2]**(6-2*j)*(a*x[0]*x[3])**j for j in range(4)),
             sum(x[5]**(6-2*j)*(a*x[1]*x[4])**j for j in range(4)), u-s.I*v)
        return x, a, 4, 2, f, g
    raise ValueError("unknown native CI seed")


def reduce_parameter(expr, parameter, power, value):
    return s.rem(s.expand(expr), parameter**power-value, parameter).expand()


@lru_cache(maxsize=3)
def seed_determinant(kind):
    x, parameter, power, value, f, g = seed_equations(kind)
    h = tuple(z for fg in zip(f, g) for z in fg)
    determinant = s.Matrix(h).jacobian(x).det(method="domain-ge")
    return s.Poly(reduce_parameter(determinant, parameter, power, value), *x)


def seed_support(kind):
    """Jacobian-ring support: ambient Fermat ideal is (x_j**7)."""
    return {tuple(e+1 for e in exponents): coefficient
            for exponents, coefficient in seed_determinant(kind).terms()
            if all(e <= 6 for e in exponents)}


def recipe_equations(alpha):
    """Literal equations for the integral unprojected cycle and F=sum f_i*g_i.

    Does not expand all diagonal translates or produce a calibrated Betti basis.
    Every point uses the same eta and both exceptional seeds use the same a.
    """
    recipe = compile_character(alpha)
    variables = s.symbols(f"x0:{len(alpha)}")
    factors, cofactors = [], []
    for block in recipe["blocks"]:
        x, _, _, _, f, g = seed_equations(block["kind"])
        substitutions = {x[j]: variables[target] for j, target in enumerate(block["slots"])}
        factors.extend(p.xreplace(substitutions) for p in f)
        cofactors.extend(p.xreplace(substitutions) for p in g)
    return variables, tuple(factors), tuple(cofactors)


def bounded_multiset_audit(max_length=16):
    if type(max_length) is not int or max_length < 2 or max_length % 2 or max_length > 20:
        raise ValueError("finite audit bound must be even, 2..20")
    rows = []
    for length in range(2, max_length+1, 2):
        checked, hodge_multisets, rank, pair_free, kinds = 0, 0, 0, 0, Counter()
        for alpha in combinations_with_replacement(range(1, 8), length):
            if sum(alpha) % 8:
                continue
            checked += 1
            assert rational_hodge(alpha) == multiplicity_hodge(alpha)
            if not rational_hodge(alpha):
                continue
            recipe = compile_character(alpha)
            count = factorial(length)
            for multiplicity in Counter(alpha).values():
                count //= factorial(multiplicity)
            hodge_multisets += 1
            rank += count
            kind_counts = Counter(block["kind"] for block in recipe["blocks"])
            kinds.update(kind_counts)
            if not kind_counts["point2"]:
                pair_free += count
            assert len(recipe["ci_multidegrees"]) == length//2
        rows.append({"length": length, "dimension": length-2,
                     "primitive_character_multisets_checked": checked,
                     "rational_hodge_multisets": hodge_multisets,
                     "primitive_rational_hodge_rank": rank,
                     "pair_free_rational_hodge_rank": pair_free,
                     "block_uses_over_hodge_multisets": dict(sorted(kinds.items()))})
    return rows


def receipt():
    seeds = {}
    for kind in ("point2", "surface4", "six6"):
        x, parameter, power, value, f, g = seed_equations(kind)
        containment = reduce_parameter(sum(p*q for p, q in zip(f, g))-sum(t**8 for t in x),
                                       parameter, power, value)
        assert containment == 0
        support = seed_support(kind)
        seeds[kind] = {"variables": list(map(str, x)), "parameter_relation": str(parameter**power-value),
                       "f": list(map(str, f)), "g": list(map(str, g)),
                       "containment_residual": str(containment),
                       "jacobian_support": [{"character": alpha, "coefficient": str(c)}
                                            for alpha, c in sorted(support.items())]}
    return {"schema": "Theory301Hodge-v1", "baseline": BASELINE,
            "automatic_promotions": 0,
            "authority": "receiver-local all-N written proof with inherited Betti input and audited CI theorem; finite exact corroboration",
            "scope": "rational middle Hodge classes on complex Fermat degree-eight hypersurfaces of every even dimension >=0",
            "multiplicity_criterion": "n1-n7 = n6-n2 = n5-n3",
            "actual_seed_data": seeds, "finite_multiset_audit": bounded_multiset_audit(),
            "example_recipe": compile_character((1, 5, 6, 4, 1, 1, 5, 5, 6, 6, 4, 4)),
            "short_orbit_examples": [{"character": alpha, "rank": len(unit_orbit(alpha))}
                                     for alpha in ((4, 4), (2, 6), SURFACE_SEED)],
            "theorem_all_even_dimensions": True,
            "native_join_ideal_verified_in_written_proof": True,
            "singular_cycle_CI_theorem_hypotheses_checked": True,
            "generic_join_source_scalar_imported": False,
            "deletion_converse_used": False,
            "numerical_cycle_basis": False, "general_hodge_conjecture": False,
            "historical_priority_claimed": False, "integral_hodge_claimed": False,
            "source_pins": {
                "1812.03964v5/source.tar": "d914abad20b8cc5eb58fa736bbfb112556e1818b64b47408f9bf2397d855873e",
                "1812.03964v5/source.tar::intro.tex": "0ee429a8e0e35e562b9358bdd6cde953aca73957023396a6401be119f0083d66",
                "1812.03964v5/source.tar::s3.tex": "37cabce2fe082ccdc896c183353dfec8b382329b764d3ea7baad9339965dee42",
                "2609.27301/source/sections/s03.tex": "588c0765f53b0e4400d8dac5848fbeec8522d9371298fee2ee8c19d150e2cd0e"}}
