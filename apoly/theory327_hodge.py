"""Exact local cut obstruction and a normalized all-arity relative bar action.

This is a standalone companion, not a numerical regulator producer, a source
theorem checker, or an atlas mutator. Every coefficient is exact.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import json

BASELINE = "178580730367ed6e159134840d6da87153a1aced"
SCHEMA = "Theory327NativeCutAndRelativeBar-v1"
GENERATORS = ("e", "c0", "ci", "v")
DEG = {"e": 0, "c0": 1, "ci": 1, "v": 2}
F = {"e": 0, "c0": 0, "ci": 0, "v": 1}
DECW = {"e": 0, "c0": 0, "ci": 0, "v": 2}
W = {"e": 0, "c0": -1, "ci": -1, "v": 0}
TATE = {"e": 0, "c0": 0, "ci": 0, "v": 1}
MUL = {("e", "e"): "e", ("c0", "e"): "c0",
       ("ci", "e"): "ci", ("e", "v"): "v", ("v", "e"): "v"}
# Graph order follows the ACTUAL cut orientation, not the H2 component basis.
GRAPH_VERTICES = ("Eold", "Cminus", "Enew", "Cplus")


def clean(vector):
    return {key: value for key, value in vector.items() if value}


def add(*vectors):
    out = defaultdict(int)
    for vector in vectors:
        for key, value in vector.items():
            out[key] += value
    return clean(out)


def extend(vector, fun):
    out = defaultdict(int)
    for key, coefficient in vector.items():
        for target, value in fun(key).items():
            out[target] += coefficient*value
    return clean(out)


def sign(exponent):
    return -1 if exponent % 2 else 1


def validate_word(word):
    if type(word) is not tuple or not word or any(x not in DEG for x in word):
        raise ValueError("nonempty tuple of literal finite B generators required")
    return word


def bar_differential(word):
    """b1(sa)=-s da; b2(sa,sb)=(-1)^|a|s(ab), coderivation signs."""
    validate_word(word)
    out = defaultdict(int)
    prefix_degree = 0
    for i, a in enumerate(word):
        if a == "e":
            for c in ("c0", "ci"):
                out[word[:i]+(c,)+word[i+1:]] -= sign(prefix_degree)
        if i+1 < len(word) and (a, word[i+1]) in MUL:
            target = MUL[a, word[i+1]]
            out[word[:i]+(target,)+word[i+2:]] += sign(prefix_degree+DEG[a])
        prefix_degree += DEG[a]-1
    return clean(out)


def log_core(word):
    """Degree-one core r_n: homogeneous boundary words only."""
    validate_word(word)
    if all(a == "c0" for a in word):
        return {("v",): sign(len(word))}
    if all(a == "ci" for a in word):
        return {("v",): -sign(len(word))}
    return {}


def bar_log(word):
    """Suffix/comodule extension; no infinite sum on a finite word."""
    validate_word(word)
    out = defaultdict(int)
    for cut in range(len(word)):
        coefficient = sign(sum(DEG[a]-1 for a in word[:cut]))
        for core, value in log_core(word[cut:]).items():
            out[word[:cut]+core] += coefficient*value
    return clean(out)


def deconcatenate(vector):
    out = defaultdict(int)
    for word, coefficient in vector.items():
        for cut in range(1, len(word)):
            out[word[:cut], word[cut:]] += coefficient
    return clean(out)


def log_coaction(word):
    out = defaultdict(int)
    for cut in range(1, len(word)):
        prefix, suffix = word[:cut], word[cut:]
        coefficient = sign(sum(DEG[a]-1 for a in prefix))
        for target, value in bar_log(suffix).items():
            out[prefix, target] += coefficient*value
    return clean(out)


def swap_word(word):
    return tuple({"c0": "ci", "ci": "c0"}.get(a, a) for a in word)


def all_arity_checks(max_arity=8):
    if type(max_arity) is not int or not 1 <= max_arity <= 8:
        raise ValueError("literal arity bound 1 through 8 required")
    tested = 0
    for n in range(1, max_arity+1):
        for word in product(GENERATORS, repeat=n):
            tested += 1
            b, r = bar_differential(word), bar_log(word)
            if add(extend(r, bar_differential), extend(b, bar_log)):
                raise ArithmeticError(("bR+Rb", word))
            if extend(r, bar_log):
                raise ArithmeticError(("R square", word))
            if deconcatenate(r) != log_coaction(word):
                raise ArithmeticError(("comodule", word))
            transformed = {swap_word(t): -v for t, v in r.items()}
            if transformed != bar_log(swap_word(word)):
                raise ArithmeticError(("endpoint/log equivariance", word))
            for target in r:
                if sum(DEG[a]-1 for a in target) != sum(DEG[a]-1 for a in word)+1:
                    raise ArithmeticError("bar degree")
                if sum(F[a] for a in target) < sum(F[a] for a in word)+1:
                    raise ArithmeticError("F including log input")
                if sum(DECW[a] for a in target) > sum(DECW[a] for a in word)+2:
                    raise ArithmeticError("DecW including log input")
                if sum(TATE[a] for a in target) != sum(TATE[a] for a in word)+1:
                    raise ArithmeticError("finite Tate exponent")
    return {"max_arity": max_arity, "basis_words_checked": tested,
            "bR_plus_Rb_zero": True, "R_squared_zero": True,
            "left_comodule_identity": True, "F_DecW_preserved": True,
            "endpoint_log_equivariance": True, "finite_Tate_commutes": True,
            "all_arity_authority": "written core recursion; finite checks are companions",
            "inherited_W_preserved": False,
            "singular_Betti_comparison_supplied": False}


def next_core(parameter=Q(-1)):
    """All normalized arity-three solutions on boundary triples.

    parameter is the c0,c0,c0 coefficient. Marginals equal H2=diag(-1,1).
    Endpoint symmetry alone does not select this parameter.
    """
    x = Q(parameter)
    values = (x, -1-x, 1+x, -x)
    return {word: values[word.count("ci")]
            for word in product(("c0", "ci"), repeat=3)}


def graph_boundary(chain):
    if type(chain) not in (list, tuple) or len(chain) < 2 or any(type(x) is not int for x in chain):
        raise ValueError("integral oriented cycle-edge coordinates required")
    n = len(chain)
    return [chain[(i-1) % n]-chain[i] for i in range(n)]


def cut_obstruction(multiplicity=1):
    if type(multiplicity) is not int or not -64 <= multiplicity <= 64:
        raise ValueError("literal integral multiplicity in bounded companion required")
    gamma = [multiplicity]*4
    nearby = [multiplicity, multiplicity]
    if graph_boundary(gamma) != [0]*4 or graph_boundary(nearby) != [0]*2:
        raise ArithmeticError("cut closure")
    # Contract the two D-internal edges; preserve the two Eold attachments.
    if [gamma[0], gamma[3]] != nearby:
        raise ArithmeticError("actual specialization contraction")
    return {"central_graph_vertices_in_cut_order": list(GRAPH_VERTICES),
            "central_cut_edges": gamma, "nearby_I2_cut_edges": nearby,
            "central_to_nearby_edge_map": [[1, 0, 0, 0], [0, 0, 0, 1]],
            "central_to_nearby_vertex_map": [[1, 0, 0, 0], [0, 1, 1, 1]],
            "boundary_zero": True, "integral_winding": multiplicity,
            "local_membrane_obstructed": multiplicity != 0,
            "ambient_K3_membrane_exists": True,
            "ambient_membrane_constructed_or_integrated": False,
            "regular_regulator_data_produced": False,
            "numeric_regulator_bound_supplied": False,
            "topological_authority": "written actual-cut specialization plus inherited domain transport"}


def exceptional_cut(s):
    """Central blowup coordinates [i*z_imag:r:epsilon] of the actual u=i*s cut."""
    s = Q(s)
    z_imag, r, eps = 2*s, 1+s*s, s*s-1
    if -z_imag*z_imag+r*r-eps*eps:
        raise ArithmeticError("exceptional conic equation")
    return z_imag, r, eps


def fixture(mode="relative"):
    if mode == "relative":
        return {"schema": SCHEMA, "mode": mode, "baseline": BASELINE,
                "pair": "(P1_Q,{0,infinity})", "receiver": "reduced suspended bar of finite B",
                "filtration": "F and explicitly declared DecW; not inherited W",
                "gauge": "unit-log normalized; mixed-boundary higher cores vanish",
                "max_arity": 8}
    if mode == "cut":
        return {"schema": SCHEMA, "mode": mode, "baseline": BASELINE,
                "family": "resolved Km(E_a x E_a); epsilon=a+1",
                "cycle": "fixed paired functions (u-i)/(u+i), (v-1)/(v+1)",
                "domain": "W_a=f_a^-1(|t-1|<=1/2), |epsilon|<=1/8",
                "branch": "arg in (-pi,pi); negative-axis cut from -infinity to 0",
                "membrane_scope": "local obstruction only; ambient K3 existence retained",
                "multiplicity": 1}
    raise ValueError("unknown mode")


def analysis(packet):
    if type(packet) is not dict:
        raise ValueError("literal receiver packet required")
    expected = fixture(packet.get("mode"))
    variable = "max_arity" if packet["mode"] == "relative" else "multiplicity"
    if set(packet) != set(expected) or any(packet[k] != v for k, v in expected.items() if k != variable):
        raise ValueError("unknown field or changed native guard")
    result = (all_arity_checks(packet[variable]) if packet["mode"] == "relative"
              else cut_obstruction(packet[variable]))
    return {"input": deepcopy(packet), "result": result, "automatic_promotions": 0,
            "standing_hard_gate_discharged": False,
            "native_categorical_arrow_supplied": False,
            "authority": "exact bounded companion to written receiver-local mathematics"}


def receive_packet(packet):
    try:
        return {"accepted": True, "analysis": analysis(packet)}
    except (ValueError, TypeError, ArithmeticError) as error:
        return {"accepted": False, "error": str(error), "automatic_promotions": 0}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--arity", type=int, default=8)
    args = parser.parse_args()
    print(json.dumps({"relative": all_arity_checks(args.arity), "cut": cut_obstruction()}, sort_keys=True))
