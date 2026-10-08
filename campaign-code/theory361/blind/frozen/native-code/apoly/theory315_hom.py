"""All-unary-choice bounded comparisons on the actual nonminimal S,T pair.

No identity or invertibility assumption is made on f1.  Higher parameters
range over the complete homogeneous Hom spaces, with exact gauges retained.
"""
from fractions import Fraction as Q
import json

import theory314_hom as old
from theory313_hom import HomMap, native_pair


def linear_component(theta, gauge=None):
    """Every chain f1 = I theta1 + delta lambda1; unary gauges redundant."""
    if not isinstance(theta, HomMap) or (theta.arity, theta.degree) != (1, 0):
        raise ValueError("all-unary cohomology map required")
    out = old.contraction().include(theta)
    if gauge is not None:
        if not isinstance(gauge, HomMap) or (gauge.arity, gauge.degree) != (1, -1):
            raise ValueError("degree-minus-one unary gauge required")
        out = out.plus(old.contraction().delta(gauge))
    return out


def check_linear(f1):
    if not isinstance(f1, HomMap) or (f1.arity, f1.degree) != (1, 0):
        raise ValueError("degree-zero unary native map required")
    old.contraction().validate(f1)
    if old.contraction().delta(f1).entries:
        raise ValueError("f1 must be an actual chain map")
    return True


def residual(n, lower):
    """R_n = f_(n-1) B2S - sum_(i+j=n) b2T(f_i,f_j)."""
    if type(n) is not int or not 2 <= n <= 5:
        raise ValueError("literal arity bound 2..5")
    if any(k not in lower for k in range(1, n)):
        raise ValueError("all lower Taylor components, including f1, required")
    d = native_pair()
    result = old.empty(n, 1)
    for j in range(n-1):
        result = result.plus(old.insert(lower[n-1], d["bs"], j, d["sdr"].degrees))
    for i in range(1, n):
        result = result.plus(old.quadratic(lower[i], lower[n-i]).scaled(-1))
    return result


def continue_family(f1, theta=None, gauges=None, through=5):
    """Full implicit polynomial chart, not a sampled f1 or f2 slice."""
    old.validate_family({}, through)
    check_linear(f1)
    theta = {} if theta is None else theta
    gauges = {} if gauges is None else gauges
    old.validate_family(gauges, through, allow_one=False, degree=-1)
    if type(theta) is not dict:
        raise ValueError("cohomology parameter dictionary required")
    included = {}
    for n, value in theta.items():
        if (type(n) is not int or not 2 <= n <= through or
                not isinstance(value, HomMap) or (value.arity, value.degree) != (n, 0)):
            raise ValueError("cohomology parameter arity/degree")
        included[n] = old.contraction().include(value)
    f, equations = {1: f1}, {}
    for n in range(2, through+1):
        r = residual(n, f)
        ob, primitive = old.repair(r)
        equations[n] = ob
        if ob.entries:
            return {"solved_through": n-1, "first_obstructed_arity": n,
                    "components": f, "obstructions": equations, "residual": r}
        f[n] = primitive.plus(included.get(n, old.empty(n))).plus(
            old.contraction().delta(gauges.get(n, old.empty(n, -1))))
        if old.contraction().delta(f[n]) != r:
            raise AssertionError("actual lower equation failed")
    return {"solved_through": through, "first_obstructed_arity": None,
            "components": f, "obstructions": equations, "residual": None}


def defects(f, through=5):
    old.validate_family(f, through)
    if 1 not in f:
        raise ValueError("explicit f1 required")
    result = {1: old.contraction().delta(f[1])}
    for n in range(2, through+1):
        result[n] = old.contraction().delta(f.get(n, old.empty(n))).plus(
            residual(n, f).scaled(-1))
    return result


def parameters_of(f, through=5):
    """Recover every lower choice; unary and higher gauges use same SDR."""
    if any(x.entries for x in defects(f, through).values()):
        raise ValueError("full solved comparison required")
    theta = {1: old.contraction().project(f[1])}
    gauges = {1: old.native_h(f[1])}
    for n in range(2, through+1):
        _, primitive = old.repair(residual(n, f))
        z = f[n].plus(primitive.scaled(-1))
        theta[n], gauges[n] = old.contraction().project(z), old.native_h(z)
        if old.contraction().include(theta[n]).plus(old.contraction().delta(gauges[n])) != z:
            raise AssertionError("complete parameter recovery")
    if linear_component(theta[1], gauges[1]) != f[1]:
        raise AssertionError("unary parameter recovery")
    return theta, gauges


def dilation_linear(scale, contractible_scale):
    """f1(h)=scale^|h| h; f1(u)=k u, f1(v)=k v, arbitrary Q scales."""
    if any(type(q) not in (int, Q) for q in (scale, contractible_scale)):
        raise ValueError("exact rational scales required")
    d = native_pair()
    entries = {((j,), j): Q(scale)**(degree+1)
               for j, degree in enumerate(d["sdr"].h_degrees)}
    entries.update({((j,), j): Q(contractible_scale) for j in (d["u"], d["v"])})
    return HomMap(1, 0, {key: q for key, q in entries.items() if q})


def dilation_formula(scale, contractible_scale, through=5):
    """All-arity formula exported through the bounded native service."""
    old.validate_family({}, through)
    f = {1: dilation_linear(scale, contractible_scale)}
    d = native_pair()
    for n in range(2, through+1):
        entries = {
            ((d["a"], d["a"])+(d["b"],)*(n-2), d["u"]):
                Q((-1)**(n-1))*Q(scale)**n,
            ((d["u"],)+(d["b"],)*(n-1), d["u"]):
                Q((-1)**(n-1))*Q(contractible_scale)*(Q(scale)-1)*Q(scale)**(n-2),
        }
        f[n] = HomMap(n, 0, {key: q for key, q in entries.items() if q})
    return f


def product_hostile():
    """An invertible chain f1 whose induced cohomology map is not an algebra map."""
    d = native_pair()
    entries = dict(old.identity().entries)
    entries[((d["a"],), d["a"])] = Q(2)
    return HomMap(1, 0, entries)


def receipt():
    d, hc = native_pair(), old.contraction()
    examples = []
    for s, k in ((Q(2), Q(3)), (Q(-1, 2), Q(0)), (Q(0), Q(5))):
        f1 = dilation_linear(s, k)
        found = continue_family(f1)
        f = found["components"]
        assert found["solved_through"] == 5
        assert f == dilation_formula(s, k)
        assert not any(v.entries for v in defects(f).values())
        theta, gauges = parameters_of(f)
        assert continue_family(linear_component(theta[1], gauges[1]),
                               {n: v for n, v in theta.items() if n > 1},
                               {n: v for n, v in gauges.items() if n > 1})["components"] == f
        examples.append({"scale": str(s), "contractible_scale": str(k),
                         "quasi_isomorphism": bool(s), "strict_linear_map": not bool(residual(2, {1:f1}).entries),
                         "full_equations_zero": True, "parameter_round_trip": True,
                         "components": {str(n): old.encode(f[n]) for n in range(2, 6)}})
    bad = continue_family(product_hostile())
    assert bad["first_obstructed_arity"] == 2
    # Higher lower-choice obstructions remain present, now at a varying f1.
    base = dilation_formula(Q(2), Q(3))
    z = old.cohomological_log_example()
    composed = old.substitute(base, old.exp_coderivation(z), 5)
    assert not any(v.entries for v in defects(composed).values())
    theta, gauges = parameters_of(composed)
    assert continue_family(composed[1], {n:v for n,v in theta.items() if n>1},
                           {n:v for n,v in gauges.items() if n>1})["components"] == composed
    cut = continue_family(composed[1], {2:theta[2]}, {n:v for n,v in gauges.items() if n>1})
    return {"schema": "Theory315VaryingLinearHom-v1", "automatic_promotions": 0,
            "receiver": "actual nonminimal 14D S,T; reduced shifted dimension13", "field": "Q",
            "arity_bound": 5, "f1_domain": "every homogeneous chain map, no invertibility requirement",
            "full_unary_coordinates": {
                "raw_degree_zero": old.count_hom(d["sdr"].degrees, 1, 0),
                "cohomology": old.count_hom(d["sdr"].h_degrees, 1, 0),
                "redundant_exact_gauges": old.count_hom(d["sdr"].degrees, 1, -1)},
            "full_higher_coordinate_counts": {str(n): {
                "theta": old.count_hom(d["sdr"].h_degrees,n,0),
                "lambda": old.count_hom(d["sdr"].degrees,n,-1)} for n in range(2,6)},
            "first_equation": "P(f1 b2S - b2T(f1,f1))=0, the induced cohomology algebra-map equation",
            "all_higher_equations": "P(f_(n-1) B2S - sum_(i+j=n)b2T(f_i,f_j))=0",
            "examples": examples,
            "invertible_chain_non_algebra_hostile": {"first_obstructed_arity": 2,
                "projected_residual": old.encode(hc.include(bad["obstructions"][2])),
                "all_higher_choices_cannot_repair": True},
            "varying_f1_lower_moduli_exhibit": {
                "f1": "dilation(2,3)", "construction": "dilation formula composed with exp([b2S,eta])",
                "full_equations_zero": True, "all_parameter_recovery": True,
                "zeroing_theta3_and_above_first_failure": cut["first_obstructed_arity"],
                "failed_projection": old.encode(hc.include(cut["obstructions"][cut["first_obstructed_arity"]])) if cut["first_obstructed_arity"] else []},
            "authority": "full implicit-moduli induction and explicit all-arity dilation proof; finite exact pilot through5",
            "nonclaims": ["no global linear torsor across varying f1", "no general changed-pair strictification",
                           "no filtered or mixed-Hodge identification of this noncommutative pair"]}


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-receipt", action="store_true")
    args = parser.parse_args()
    text = json.dumps(receipt(), indent=2, sort_keys=True)+"\n"
    if args.write_receipt:
        destination = Path(__file__).resolve().parents[1]/"theory315-hom.json"
        destination.write_text(text)
        print(destination)
    else:
        print(text, end="")
