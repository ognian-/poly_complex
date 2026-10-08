"""Complete bounded Hom moduli and bar-log coordinates for the native S,T.

The rational service accepts EVERY homogeneous cohomology/gauge coordinate,
not a selected f2 slice. Sparse operations are identities on full basis maps.
No claim of arbitrary infinite completion or mixed-Hodge realization is made.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial
import json

from theory313_hom import (HomMap, HomContraction, native_pair, sparse_add,
                          parity, arity_three_lower)


def empty(n, degree=0):
    return HomMap(n, degree, {})


def identity():
    return HomMap(1, 0, {((j,), j): Q(1) for j in range(13)})


def insert(outer, inner, position, degrees):
    """Outer(...,inner(...),...) with the actual tensor Koszul sign."""
    if type(position) is not int or not 0 <= position < outer.arity:
        raise ValueError("insertion position")
    by_output = {}
    for (word, out), q in inner.entries.items():
        by_output.setdefault(out, []).append((word, q))
    result = {}
    for (word, out), q in outer.entries.items():
        sign = parity(inner.degree * sum(degrees[x] for x in word[:position]))
        for inputs, coefficient in by_output.get(word[position], ()):
            key = (word[:position] + inputs + word[position+1:], out)
            sparse_add(result, key, sign*q*coefficient)
    return HomMap(outer.arity+inner.arity-1, outer.degree+inner.degree, result)


def compose_coderivations(outer, inner, through=5):
    """Corestriction of outer coderivation after inner coderivation."""
    degrees = native_pair()["sdr"].degrees
    result = {}
    for r, f in outer.items():
        for s, g in inner.items():
            n = r+s-1
            if n > through:
                continue
            value = result.get(n, empty(n, f.degree+g.degree))
            for j in range(r):
                value = value.plus(insert(f, g, j, degrees))
            result[n] = value
    return result


def compositions(n, length):
    if length == 1:
        if n >= 1:
            yield (n,)
        return
    for first in range(1, n-length+2):
        for tail in compositions(n-first, length-1):
            yield (first,)+tail


def substitute(outer, inner, through=5):
    """Corestriction outer after the coalgebra map with Taylor maps inner.

    Inner maps have degree zero; outer may have a uniform nonzero degree.
    This is also usable for corestrictions which are not coalgebra maps.
    """
    if any(f.degree != 0 for f in inner.values()):
        raise ValueError("coalgebra Taylor maps must have degree zero")
    inverse = {}
    for arity, f in inner.items():
        index = {}
        for (word, out), q in f.entries.items():
            index.setdefault(out, []).append((word, q))
        inverse[arity] = index
    result = {}
    for n in range(1, through+1):
        entries = {}
        degree = next(iter(outer.values())).degree if outer else 0
        for r, f in outer.items():
            if r > n:
                continue
            if f.degree != degree:
                raise ValueError("inhomogeneous outer corestriction")
            for parts in compositions(n, r):
                if any(p not in inverse for p in parts):
                    continue
                for (word, out), q in f.entries.items():
                    choices = [inverse[p].get(x, ()) for p, x in zip(parts, word)]
                    for selected in product(*choices):
                        inputs = sum((row[0] for row in selected), ())
                        coefficient = q
                        for _, c in selected:
                            coefficient *= c
                        sparse_add(entries, (inputs, out), coefficient)
        result[n] = HomMap(n, degree, entries)
    return result


def family_add(left, right, coefficient=Q(1), through=5):
    result = dict(left)
    for n, value in right.items():
        if n <= through:
            result[n] = result.get(n, empty(n, value.degree)).plus(value.scaled(coefficient))
    return result


def exp_coderivation(z, through=5):
    """The finite length-truncated exponential, retaining every Taylor map."""
    validate_family(z, through, allow_one=False)
    out = {1: identity()}
    power = dict(z)
    for k in range(1, through):
        out = family_add(out, power, Q(1, factorial(k)), through)
        power = compose_coderivations(power, z, through)
    return {n: out.get(n, empty(n)) for n in range(1, through+1)}


def log_coalgebra(g, through=5):
    """log(g) by ordinary bar-operator composition, not componentwise log."""
    validate_family(g, through)
    if g.get(1) != identity():
        raise ValueError("identity-linear coalgebra map required")
    power = family_add(g, {1: identity()}, -1, through)
    out = {}
    for k in range(1, through):
        out = family_add(out, power, Q((-1)**(k+1), k), through)
        power = family_add(substitute(power, g, through), power, -1, through)
    return {n: out.get(n, empty(n)) for n in range(2, through+1)}


@lru_cache(maxsize=1)
def contraction():
    d = native_pair()
    return HomContraction(d["sdr"], d["sdr"])


def validate_family(family, through=5, allow_one=True, degree=0):
    if type(through) is not int or not 2 <= through <= 5 or type(family) is not dict:
        raise ValueError("exact arity bound 2..5 and a map dictionary required")
    for n, f in family.items():
        if type(n) is not int or not (1 if allow_one else 2) <= n <= through:
            raise ValueError("family arity outside bound")
        if not isinstance(f, HomMap) or f.arity != n or f.degree != degree:
            raise ValueError("family map arity/degree mismatch")
        contraction().validate(f)
    return True


def native_h(f):
    """Sparse transpose of the FULL native Hom homotopy, no word sampling.

    e kills u,v; k(v)=-u. A tensor-K preimage replaces a displayed u by v
    only if every preceding letter is a cohomology letter.
    """
    hc = contraction()
    hc.validate(f)
    d = native_pair()
    u, v, hdim = d["u"], d["v"], d["sdr"].hdim
    entries = {}
    for (word, out), q in f.entries.items():
        if out == v:
            sparse_add(entries, (word, u), -q)
        if out >= hdim:
            continue
        for j, x in enumerate(word):
            if x == u and all(y < hdim for y in word[:j]):
                sign = -parity(f.degree+sum(d["sdr"].degrees[y] for y in word[:j]))
                sparse_add(entries, (word[:j]+(v,)+word[j+1:], out), sign*q)
    return HomMap(f.arity, f.degree-1, entries)


def lower_linear(g, source_binary=None, target_binary=None):
    """L(g)=g B2S - b2T(1,g) - b2T(g,1), degree-zero g."""
    d = native_pair()
    bs = d["bs"] if source_binary is None else source_binary
    bt = d["bt"] if target_binary is None else target_binary
    if g.degree != 0:
        raise ValueError("degree-zero lower component required")
    result = empty(g.arity+1, 1)
    for j in range(g.arity):
        result = result.plus(insert(g, bs, j, d["sdr"].degrees))
    for j in (0, 1):
        result = result.plus(insert(bt, g, j, d["sdr"].degrees).scaled(-1))
    return result


def quadratic(left, right, binary=None):
    """b2(left tensor right); both component degrees are zero."""
    if left.degree or right.degree:
        raise ValueError("degree-zero components required")
    d = native_pair()
    b = d["bt"] if binary is None else binary
    # Insert right first, so left stays in the first slot.
    return insert(insert(b, right, 1, d["sdr"].degrees), left, 0, d["sdr"].degrees)


def residual(n, lower, nonformal=False):
    if type(n) is not int or not 2 <= n <= 5:
        raise ValueError("native continuation arity 2..5")
    d = native_pair()
    if n == 2:
        return d["bs"].plus(d["bt"].scaled(-1))
    if nonformal and n > 3:
        raise ValueError("nonformal source is already obstructed at arity three")
    if any(k not in lower for k in range(2, n)):
        raise ValueError("every lower component must be supplied")
    value = lower_linear(lower[n-1])
    for i in range(2, n-1):
        value = value.plus(quadratic(lower[i], lower[n-i]).scaled(-1))
    if nonformal:
        value = value.plus(d["b3"])
    return value


def repair(res):
    hc = contraction()
    if res.degree != 1:
        raise ValueError("obstruction must have degree one")
    if hc.delta(res).entries:
        raise ValueError("lower equations fail: residual is not closed")
    projected, primitive = hc.project(res), native_h(res)
    if hc.delta(primitive).plus(hc.include(projected)) != res:
        raise AssertionError("native Hom identity")
    return projected, primitive


def continue_family(theta=None, gauges=None, through=5, nonformal=False):
    """Exact implicit full moduli chart; first failed polynomial is retained.

    theta_n is ANY homogeneous degree-zero map on reduced cohomology;
    gauge_n is ANY homogeneous degree-minus-one native Hom map. Lambda
    coordinates are deliberately redundant. No coefficient is silently fixed.
    """
    theta = {} if theta is None else theta
    gauges = {} if gauges is None else gauges
    if type(nonformal) is not bool:
        raise ValueError("explicit Boolean source choice required")
    validate_family(gauges, through, allow_one=False, degree=-1)
    if type(theta) is not dict:
        raise ValueError("cohomology parameter dictionary required")
    included = {}
    for n, f in theta.items():
        if (type(n) is not int or not 2 <= n <= through or not isinstance(f, HomMap)
                or f.arity != n or f.degree != 0):
            raise ValueError("cohomology parameter arity/degree")
        included[n] = contraction().include(f)
    f, equations = {1: identity()}, {}
    for n in range(2, through+1):
        r = residual(n, f, nonformal)
        ob, primitive = repair(r)
        equations[n] = ob
        if ob.entries:
            return {"solved_through": n-1, "first_obstructed_arity": n,
                    "components": f, "obstructions": equations, "residual": r}
        f[n] = primitive.plus(included.get(n, empty(n))).plus(
            contraction().delta(gauges.get(n, empty(n, -1))))
        assert contraction().delta(f[n]) == r
    return {"solved_through": through, "first_obstructed_arity": None,
            "components": f, "obstructions": equations, "residual": None}


def canonical(through=5):
    """Explicit all-arity formula, exported only through the service bound."""
    validate_family({}, through)
    d = native_pair()
    return {1: identity(), **{
        n: HomMap(n, 0, {((d["a"], d["a"])+(d["b"],)*(n-2), d["u"]): Q((-1)**(n-1))})
        for n in range(2, through+1)}}


def linear_log_defects(z, through=5):
    validate_family(z, through, allow_one=False)
    bs = native_pair()["bs"]
    return {n: contraction().delta(z.get(n, empty(n))).plus(
        lower_linear(z.get(n-1, empty(n-1)), bs, bs).scaled(-1))
        if n > 2 else contraction().delta(z.get(n, empty(n)))
        for n in range(2, through+1)}


def from_log(z, through=5):
    defects = linear_log_defects(z, through)
    if any(f.entries for f in defects.values()):
        raise ValueError("log coderivation does not commute with native source")
    return substitute(canonical(through), exp_coderivation(z, through), through)


def inverse_coalgebra(f, through=5):
    z = log_coalgebra(f, through)
    return exp_coderivation({n: value.scaled(-1) for n, value in z.items()}, through)


def to_log(f, through=5):
    validate_family(f, through)
    if f.get(1) != identity():
        raise ValueError("fixed identity linear component required")
    g = substitute(inverse_coalgebra(canonical(through), through), f, through)
    return log_coalgebra(g, through)


def morphism_defects(f, through=5):
    validate_family(f, through)
    if f.get(1) != identity():
        raise ValueError("identity f1 required")
    return {n: contraction().delta(f.get(n, empty(n))).plus(residual(n, f).scaled(-1))
            for n in range(2, through+1)}


def parameters_of(f, through=5):
    """Recover complete SDR chart coordinates from any checked solution.

    This gives a canonical representative of redundant lambda coordinates;
    the forward chart continues to accept all of them.
    """
    if any(value.entries for value in morphism_defects(f, through).values()):
        raise ValueError("parameters require a solved full lower family")
    theta, gauges = {}, {}
    for n in range(2, through+1):
        _, primitive = repair(residual(n, f))
        closed = f[n].plus(primitive.scaled(-1))
        theta[n] = contraction().project(closed)
        gauges[n] = native_h(closed)
        assert contraction().include(theta[n]).plus(contraction().delta(gauges[n])) == closed
    return theta, gauges


def count_hom(degrees, n, degree):
    counts = {0: 1}
    for _ in range(n):
        new = {}
        for total, multiplicity in counts.items():
            for d in degrees:
                new[total+d] = new.get(total+d, 0)+multiplicity
        counts = new
    return sum(counts.get(out-degree, 0) for out in degrees)


def cohomological_log_example():
    """A full valid log point, used as an exhibit, never as the moduli domain."""
    d = native_pair()
    at, bt, a, t = (d["labels"].index(x) for x in ("at", "bt", "a", "t"))
    eta = HomMap(1, -1, {((at,), a): Q(1), ((bt,), t): Q(1)})
    b = d["bs"]
    z = empty(2)
    for j in (0, 1):
        z = z.plus(insert(b, eta, j, d["sdr"].degrees))
    z = z.plus(insert(eta, b, 0, d["sdr"].degrees))
    return {2: z}


def exact_gauge_log_example():
    d = native_pair()
    lam = HomMap(2, -1, {((d["v"], d["a"]), d["a"]): Q(1)})
    return {2: contraction().delta(lam),
            3: arity_three_lower(lam, d["bs"], d["bs"], d["sdr"])}


def encode(f):
    labels = native_pair()["labels"]
    return [{"inputs": [labels[x] for x in word], "output": labels[out], "coefficient": str(q)}
            for (word, out), q in sorted(f.entries.items())]


def receipt():
    d = native_pair()
    positive = continue_family()
    f0 = canonical()
    assert positive["components"] == f0
    assert not any(x.entries for x in morphism_defects(f0).values())
    negative = continue_family(nonformal=True)
    assert negative["first_obstructed_arity"] == 3
    z = family_add(cohomological_log_example(), exact_gauge_log_example())
    f = from_log(z)
    assert not any(x.entries for x in morphism_defects(f).values())
    z_back = to_log(f)
    assert all(z_back[n] == z.get(n, empty(n)) for n in range(2, 6))
    quadratic_term = quadratic(f[2], f[2])
    assert quadratic_term.entries
    # The actual arity-four equation has a quadratic term. Erasing it fails.
    omitted = contraction().delta(f[4]).plus(lower_linear(f[3]).scaled(-1))
    assert omitted == quadratic_term.scaled(-1)
    theta, gauges = parameters_of(f)
    assert continue_family(theta, gauges)["components"] == f
    cohom_z = cohomological_log_example()
    prematurely_fixed = continue_family({2: contraction().project(cohom_z[2])})
    assert prematurely_fixed["first_obstructed_arity"] == 4
    word = tuple(d["labels"].index(x) for x in ("a", "t", "b", "t"))
    out = d["labels"].index("at")
    assert contraction().include(prematurely_fixed["obstructions"][4]).entries[(word, out)] == 1
    cohom_f = from_log(cohom_z)
    cohom_theta, cohom_gauges = parameters_of(cohom_f)
    fixed_at_four = continue_family({n: x for n, x in cohom_theta.items() if n <= 3}, cohom_gauges)
    assert fixed_at_four["first_obstructed_arity"] == 5
    word5 = tuple(d["labels"].index(x) for x in ("a", "b", "t", "b", "t"))
    assert contraction().include(fixed_at_four["obstructions"][5]).entries[(word5, out)] == Q(-1, 2)
    return {
        "schema": "Theory314CompleteNativeHom-v1", "automatic_promotions": 0,
        "coefficient_field": "Q", "arity_bound": 5, "fixed_f1": "identity",
        "full_parameter_domains": {str(n): {
            "cohomology_theta_coordinates": count_hom(d["sdr"].h_degrees, n, 0),
            "redundant_exact_lambda_coordinates": count_hom(d["sdr"].degrees, n, -1),
            "raw_degree_zero_coordinates": count_hom(d["sdr"].degrees, n, 0)} for n in range(2, 6)},
        "full_moduli_chart": "f_n=H R_n+I theta_n+delta lambda_n, all coordinates, subject to every preceding P R_n=0",
        "nonlinear_locus": {"arity3": "P L(f2)=0", "arity4": "P(L(f3)-b2T(f2,f2))=0",
                            "arity5": "P(L(f4)-b2T(f2,f3)-b2T(f3,f2))=0"},
        "complete_log_chart": "F=F0 exp(Z); delta Z2=0; delta Zn=L_S(Z(n-1)) for n=3,4,5",
        "intrinsic_nonlinearity": "The displayed polynomial locus is globally polynomially isomorphic to a linear kernel for this strict native pair; no intrinsically nonlinear obstruction claimed.",
        "canonical_positive_components": {str(n): encode(f0[n]) for n in range(2, 6)},
        "full_nonformal_client": {"first_obstructed_arity": 3,
                                  "higher_extension_space_empty": True,
                                  "authority": "inherited all-lower-choice detector, not one selected primitive"},
        "mixed_cohomology_and_exact_log_exhibit": {
            "log_component_support": {str(n): len(x.entries) for n, x in z.items()},
            "morphism_component_support": {str(n): len(f[n].entries) for n in range(2, 6)},
            "quadratic_arity4_support": len(quadratic_term.entries),
            "quadratic_witness": encode(quadratic_term)[:8],
            "exp_log_round_trip_exact": True, "all_full_sparse_morphism_equations_zero": True,
            "omitting_quadratic_term_rejected": True,
            "full_SDR_parameter_recovery_and_reconstruction": True},
        "genuine_quadratic_lower_choice_obstruction": {
            "choice": "theta2=s*P([b2S,eta]), theta3=0, every lambda=0",
            "first_obstructed_arity_at_s1": 4,
            "projected_R4_a_t_b_t_at": "s^2",
            "repair": "allow the required quadratic theta3 from F0 exp(s[b2S,eta]); all later choices remain present",
            "not_claimed": "this slice is an exhibit inside, not a replacement for, the complete parameter domain"},
        "subsequent_arity5_lower_choice_obstruction": {
            "choice": "theta2/theta3 and all gauges recovered from F0 exp(s[b2S,eta]), but theta4=0",
            "first_obstructed_arity_at_s1": 5,
            "projected_R5_a_b_t_b_t_at": "-s^3/2",
            "repair": "restore the cubic theta4; F0 exp(s[b2S,eta]) supplies actual f4 and f5"},
        "authority": "written bounded full-moduli proof plus exact native sparse equations; no universal strictification or filtered/integral realization",
    }


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
