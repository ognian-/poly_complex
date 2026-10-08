"""Exact companions for the fixed Kummer forcing germ and relative/log repair.

Analytic existence/admissibility remains source-scoped.  The receiver produces
no regulator radius, global geometric arrow, or automatic atlas promotion.
"""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt
import json

try:
    from . import theory325_hodge as old_h
    from . import theory325_fold as old_f
except ImportError:
    import theory325_hodge as old_h
    import theory325_fold as old_f


BASELINE = "784353b46c6bdc5e56673657d648206b800d9fcd"
SCHEMA = "Theory326FixedExtensionAndRelativeInput-v1"
# Coefficients of D^j in the actual polynomial operator, epsilon=a+1.
OPERATOR = {
    3: [Q(4), Q(-12), Q(13), Q(-6), Q(1)],
    2: [Q(-18), Q(39), Q(-27), Q(6)],
    1: [Q(15), Q(-21), Q(7)],
    0: [Q(-3, 2), Q(1)],
}
DEG = old_f.FDEG
FORM = old_f.FFORM
WEIGHT = old_f.FWEIGHT
DEC_WEIGHT = {"e": 0, "c0": 0, "ci": 0, "v": 2}
TATE = {"e": 0, "c0": 0, "ci": 0, "v": 1}
MODES = ("forcing", "bulk-rational", "bulk-cyclic", "phase", "relative")


def clean(p):
    return {k: Q(v) for k, v in p.items() if v}


def add(*vectors):
    out = {}
    for v in vectors:
        for k, c in v.items():
            out[k] = out.get(k, Q(0)) + c
    return clean(out)


def scale(v, c):
    return clean({k: Q(c)*x for k, x in v.items()})


def derivative(p, order=1):
    out = clean(p)
    for _ in range(order):
        out = clean({k-1: k*v for k, v in out.items()})
    return out


def times(p, q):
    return add(*({i+j: a*b} for i, a in p.items() for j, b in q.items()))


def shift(p, amount):
    return {k+amount: v for k, v in p.items()}


def operator(p):
    return add(*(times(dict(enumerate(coeff)), derivative(p, j))
                 for j, coeff in OPERATOR.items()))


def period_series(order):
    """Normalized actual Z/kappa, using its proved initial jets 0,1,1."""
    bounded_int(order, 3, 32)
    out = {1: Q(1), 2: Q(1)}
    for n in range(order-2):
        divisor = 4*(n+1)*(n+2)*(n+3)
        out[n+3] = -operator(out).get(n, Q(0))/divisor
    return clean(out)


def log_model_forcing(order):
    """[L,log epsilon](Z/kappa); only its negative powers are actual invariant.

    Unknown L(h) changes all regular coefficients of the actual forcing.
    The coefficients returned through order-3 use only available period jets.
    """
    z = period_series(order)
    first = add(scale(shift(derivative(z, 2), -1), 3),
                scale(shift(derivative(z), -2), -3), scale(shift(z, -3), 2))
    second = add(scale(shift(derivative(z), -1), 2), scale(shift(z, -2), -1))
    out = add(times(dict(enumerate(OPERATOR[3])), first),
              times(dict(enumerate(OPERATOR[2])), second),
              times(dict(enumerate(OPERATOR[1])), shift(z, -1)))
    return {n: c for n, c in out.items() if n <= order-3}


def rational_roots(value):
    """All square roots in Q, not a complex-coefficient coercion."""
    value = Q(value)
    if value <= 0:
        return []
    p, q = isqrt(value.numerator), isqrt(value.denominator)
    if p*p != value.numerator or q*q != value.denominator:
        return []
    root = Q(p, q)
    return [-root, root]


def cyclic_roots(modulus, value):
    bounded_int(modulus, 2, 64)
    if type(value) is not int:
        raise ValueError("literal integer exponent required")
    return [g for g in range(modulus) if (2*g-value) % modulus == 0]


def bulk_character(vector, e, d, n, gamma):
    if type(vector) not in (tuple, list) or len(vector) != 4:
        raise ValueError("four integral coordinates required")
    for x in vector:
        bounded_int(x, -64, 64)
    values = [Q(x) for x in (e, d, n, gamma)]
    if not all(values):
        raise ValueError("nonzero character values required")
    out = Q(1)
    for value, exponent in zip(values, old_h.primitive_decomposition(vector)):
        out *= value**exponent
    return out


def homotopy_cell(a, b, parameter=Q(-1)):
    """H(a,b,ell), degree -1 on B tensor B tensor Lambda(ell).

    The displayed family is complete among F-preserving first compatibility
    homotopies normalized by H(a,b,1)=0. Each raises complex W by one.
    """
    if a not in DEG or b not in DEG:
        raise ValueError("literal B generators required")
    t = Q(parameter)
    coefficient = {("c0", "c0"): t, ("c0", "ci"): -1-t,
                   ("ci", "c0"): -1-t, ("ci", "ci"): 2+t}.get((a, b), 0)
    return {"v": coefficient} if coefficient else {}


def extend2(left, right, fun):
    return add(*(scale(fun(a, b), c*d) for a, c in left.items() for b, d in right.items()))


def defect(a, b):
    left = old_f.extend(old_f.fmul_cell(a, b), old_f.finite_log_action)
    right = old_f.multiply({a: Q(1)}, old_f.finite_log_action(b), finite=True)
    return add(left, scale(right, -1))


def homotopy_boundary(a, b, parameter=Q(-1)):
    h = lambda x, y: homotopy_cell(x, y, parameter)
    return add(old_f.extend(h(a, b), old_f.fd_cell),
               extend2(old_f.fd_cell(a), {b: Q(1)}, h),
               scale(extend2({a: Q(1)}, old_f.fd_cell(b), h), (-1)**DEG[a]))


def swap_cell(a):
    return {"c0": "ci", "ci": "c0"}.get(a, a)


def relative_checks(parameter=Q(-1)):
    nonzero = raises = 0
    equivariant = True
    for a, b in product(DEG, repeat=2):
        h = homotopy_cell(a, b, parameter)
        if defect(a, b) != homotopy_boundary(a, b, parameter):
            raise ArithmeticError(("first homotopy identity", a, b))
        sigma_h = {swap_cell(c): x for c, x in h.items()}
        equivariant &= sigma_h == scale(homotopy_cell(swap_cell(a), swap_cell(b), parameter), -1)
        for c in h:
            nonzero += 1
            if DEG[c] != DEG[a]+DEG[b] or FORM[c] < FORM[a]+FORM[b]+1:
                raise ArithmeticError("degree/Hodge filtration failure")
            if DEC_WEIGHT[c] > DEC_WEIGHT[a]+DEC_WEIGHT[b]+2:
                raise ArithmeticError("decalage weight failure")
            if WEIGHT[c] > WEIGHT[a]+WEIGHT[b]+1:
                raises += 1
            if WEIGHT[c] > WEIGHT[a]+WEIGHT[b]+2:
                raise ArithmeticError("weight amplitude exceeds one")
            if TATE[c] != TATE[a]+TATE[b]+1:
                raise ArithmeticError("finite Betti/de Rham Tate scaling")
    return {"generator_pairs": 16, "first_homotopy_identity": True,
            "unit_log_normalization": "H(a,b,1)=0",
            "nonzero_homotopy_pairs": nonzero, "weight_raising_pairs": raises,
            "F_preserved": True, "decalage_weight_preserved": True,
            "inherited_W_preserved": False, "inherited_W_amplitude": 1,
            "endpoint_swap_equivariant": equivariant,
            "finite_Tate_comparison_commutes": True,
            "full_higher_module_algebra_structure_supplied": False,
            "singular_Betti_multiplicative_comparison_supplied": False}


def bounded_int(value, lo, hi):
    if type(value) is not int or not lo <= value <= hi:
        raise ValueError("bounded literal integer required")
    return value


def rational(value):
    q = old_h.rational(value)
    if max(abs(q.numerator), q.denominator) > 10**6:
        raise ValueError("rational arithmetic budget exceeded")
    return q


def fixture(mode="forcing"):
    if mode not in MODES:
        raise ValueError("unknown receiver mode")
    out = {"schema": SCHEMA, "mode": mode, "baseline": BASELINE,
           "authority": "receiver-local exact companion; automatic_promotions=0"}
    if mode == "forcing":
        out.update(family="resolved Km(E_a x E_a); epsilon=a+1",
                   cycle="xi_(a,m) with boundary m(C_plus-C_minus)",
                   normalization="Asakura km12: F=Z log(epsilon)/(2pii)+h",
                   domain="germ at epsilon=0; no effective regular-extension disk",
                   operator="Theory325 polynomial symmetric-square operator",
                   series_order=8, multiplicity=1)
    elif mode == "bulk-rational":
        out.update(lattice="H2(W,Z), basis (e,d,n,gamma); beta=2gamma-d+n",
                   coefficient="Q-units", e_value="3", d_value="2", n_value="1", beta_value="2")
    elif mode == "bulk-cyclic":
        out.update(lattice="H2(W,Z), basis (e,d,n,gamma); beta=2gamma-d+n",
                   coefficient="cyclic multiplicative group in additive exponents",
                   modulus=6, e_exponent=1, d_exponent=2, n_exponent=0, beta_exponent=2)
    elif mode == "phase":
        out.update(period="actual Z has one simple central zero",
                   parameter_domain="punctured epsilon disk",
                   character_rhs="specified nonzero continuous circle-valued RHS",
                   rhs_winding=1)
    else:
        out.update(pair="(P1_Q,{0,infinity})", product="Theory325 nonunital right-cone AW",
                   action="external Lambda(ell) right action; ell=dlog(z)",
                   filtration="unshifted F; inherited complex W; explicit Dec W comparison",
                   period="v_B -> v_dR/(2pii), ell_B -> ell_dR/(2pii)",
                   correction_parameter="-1")
    return out


def encode(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    return value


def analysis(spec):
    if type(spec) is not dict or spec.get("mode") not in MODES:
        raise ValueError("literal mode packet required")
    mode = spec["mode"]
    expected = fixture(mode)
    mutable = {"forcing": {"series_order", "multiplicity"},
               "bulk-rational": {"e_value", "d_value", "n_value", "beta_value"},
               "bulk-cyclic": {"modulus", "e_exponent", "d_exponent", "n_exponent", "beta_exponent"},
               "phase": {"rhs_winding"}, "relative": {"correction_parameter"}}[mode]
    if set(spec) != set(expected) or any(spec[k] != v for k, v in expected.items() if k not in mutable):
        raise ValueError("unknown field or changed native receiver/guard")
    if mode == "forcing":
        order = bounded_int(spec["series_order"], 3, 32)
        m = bounded_int(spec["multiplicity"], -64, 64)
        series = log_model_forcing(order)
        result = {"normalized_period_jets": period_series(order),
                  "log_model_forcing_jets_not_full_forcing": series,
                  "actual_forcing_principal_part_in_units_kappa_over_2pii": {-2: -4*m, -1: 2*m},
                  "kappa_over_pi_squared_bounds": [Q(4, 9), Q(2)],
                  "forcing_double_pole": m != 0,
                  "branch_and_closed_period_invariant": True,
                  "holomorphic_test_has_finite_sector_limit": True,
                  "holomorphic_test_derivative_log_singularity": m != 0,
                  "unknown": ["actual holomorphic forcing Lh", "period-normalized regular jets", "effective regular-extension domain and bounds"]}
    elif mode == "bulk-rational":
        e, d, n, beta = [rational(spec[k]) for k in ("e_value", "d_value", "n_value", "beta_value")]
        if not all((e, d, n, beta)):
            raise ValueError("characters take values in units")
        rhs = beta*d/n
        roots = rational_roots(rhs)
        result = {"square_rhs": rhs, "gamma_choices": roots, "extension_exists": bool(roots),
                  "unique_extension": False, "h_value": e*d/n,
                  "checked_beta_values": [bulk_character(old_h.BETA, e, d, n, g) for g in roots],
                  "coefficient_extension_performed": False}
    elif mode == "bulk-cyclic":
        N = bounded_int(spec["modulus"], 2, 64)
        e, d, n, beta = [bounded_int(spec[k], 0, N-1) for k in
                           ("e_exponent", "d_exponent", "n_exponent", "beta_exponent")]
        rhs = (beta+d-n) % N
        roots = cyclic_roots(N, rhs)
        result = {"square_rhs_exponent": rhs, "gamma_exponents": roots,
                  "extension_exists": bool(roots), "choice_count": len(roots),
                  "kernel_two_torsion_order": gcd(2, N), "h_exponent": (e+d-n) % N}
    elif mode == "phase":
        w = bounded_int(spec["rhs_winding"], -64, 64)
        result = {"bulk_square_root_on_punctured_disk_exists": w % 2 == 0,
                  "bulk_rhs_winding": w, "exactifying_unit_phase_winding": -1,
                  "exactifying_nonzero_scalar_extends_over_center": False,
                  "bulk_exponential_of_holomorphic_period_winding": 0,
                  "bulk_root_obstruction_is_not_phase_obstruction": True,
                  "native_geometric_map_supplied": False}
    else:
        t = rational(spec["correction_parameter"])
        result = relative_checks(t)
        result["correction_table"] = {a+","+b: homotopy_cell(a, b, t) for a, b in product(DEG, repeat=2) if homotopy_cell(a, b, t)}
        result["unique_endpoint_equivariant_parameter_in_unit_log_normalized_family"] = Q(-1)
        result["inherited_W_homotopy_obstruction"] = "Delta(e,c0,ell)=-v; every F-compatible H(c_i,c_j,ell) raises W by one"
    return encode({"input": deepcopy(spec), "result": result, "automatic_promotions": 0,
                   "numeric_regulator_radius_supplied": False,
                   "standing_hard_gate_discharged": False, "native_categorical_arrow_supplied": False})


def receive_packet(spec):
    try:
        return {"accepted": True, "analysis": analysis(spec)}
    except (ValueError, TypeError, KeyError) as error:
        return {"accepted": False, "reason": str(error), "automatic_promotions": 0}


def evidence():
    hostile = []
    for mode, key, value in (("forcing", "series_order", True),
                             ("forcing", "normalization", "raw membrane equals real regulator"),
                             ("forcing", "multiplicity", True),
                             ("bulk-rational", "beta_value", "0"),
                             ("bulk-rational", "coefficient", "C-units"),
                             ("bulk-cyclic", "modulus", True),
                             ("phase", "rhs_winding", True),
                             ("relative", "filtration", "inherited W preserved"),
                             ("relative", "period", "all periods one")):
        packet = fixture(mode)
        packet[key] = value
        hostile.append({"mode": mode, "field": key, "rejected": not receive_packet(packet)["accepted"]})
    packet = fixture()
    packet["remainder_bound"] = "1"
    hostile.append({"mode": "forcing", "field": "injected remainder_bound", "rejected": not receive_packet(packet)["accepted"]})
    return {"schema": "Theory326HodgeRelativeEvidence-v1", "baseline": BASELINE,
            "receivers": {mode: analysis(fixture(mode)) for mode in MODES},
            "hostile_controls": hostile, "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(evidence(), indent=2, sort_keys=True))
