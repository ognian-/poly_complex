"""Exact native relative AW algebra and bar-level gauge comparisons.

The unbounded formulas are proved in theory325-fold.md.  This callable
service checks explicitly bounded companions, not a formal proof.  No atlas
promotion, geometric real-costar algebraization, or E_infinity claim occurs.
"""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

try:
    from . import theory324_fold as _chain
except ImportError:
    import theory324_fold as _chain

# Keep the stdlib direct-module entry point used by the campaign services.
for _name in (
    "DEG", "FORM", "WEIGHT", "FDEG", "FFORM", "FWEIGHT", "add", "scale", "extend",
    "basis", "d_cell", "h_cell", "p_cell", "i_cell", "fd_cell", "laurent_checks",
):
    globals()[_name] = getattr(_chain, _name)

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "Theory325RelativeAWInput-v1"


def koszul(n):
    return -1 if n % 2 else 1


def mul_cell(left, right):
    """Ordered Cech AW product plus the right-cone boundary product."""
    a, i = basis(*left)
    b, j = basis(*right)
    if a in ("c0", "ci"):
        return {left: Q(1)} if right == ("f0" if a == "c0" else "fi", 0) else {}
    if b in ("c0", "ci"):
        return {}
    table = {
        ("f0", "f0"): ("f0", 1), ("fi", "fi"): ("fi", 1),
        ("f0", "a0"): ("a0", 1), ("a0", "f0"): ("a0", 1),
        ("fi", "ai"): ("ai", 1), ("ai", "fi"): ("ai", 1),
        ("f0", "g"): ("g", 1), ("g", "fi"): ("g", 1),
        ("f0", "b"): ("b", 1), ("b", "fi"): ("b", 1),
        ("a0", "g"): ("b", -1), ("g", "ai"): ("b", 1),
    }
    if (a, b) not in table:
        return {}
    kind, sign = table[a, b]
    return {basis(kind, i+j): Q(sign)}


def fmul_cell(left, right):
    if left not in FDEG or right not in FDEG:
        raise ValueError("literal finite generators required")
    if right == "e":
        return {left: Q(1)}
    if left == "e" and right == "v":
        return {"v": Q(1)}
    return {}


def multiply(left, right, finite=False):
    mu = fmul_cell if finite else mul_cell
    return add(*(scale(mu(a, b), c*d) for a, c in left.items() for b, d in right.items()))


def cells(window):
    out = []
    for k in range(-window, window+1):
        for kind in DEG:
            try:
                out.append(basis(kind, k))
            except ValueError:
                pass
    return tuple(out)


def degree(cell, finite=False):
    return FDEG[cell] if finite else DEG[cell[0]]


def word_degree(word, finite=False):
    return sum(degree(c, finite)-1 for c in word)


def tensor_maps(word, mapping):
    """Tensor powers of degree-zero maps; also handles the empty word."""
    out = {(): Q(1)}
    for cell in word:
        out = add(*({prefix+(image,): c*d}
                    for prefix, c in out.items() for image, d in mapping(cell).items()))
    return out


def bar_d(word, finite=False, unary=True, binary=True):
    """b1(sa)=-s da; b2(sa,sb)=(-1)^|a| s(ab), |sa|=|a|-1."""
    out = {}
    d = fd_cell if finite else d_cell
    mu = fmul_cell if finite else mul_cell
    prefix_degree = 0
    for j, cell in enumerate(word):
        if unary:
            out = add(out, {word[:j]+(v,)+word[j+1:]: koszul(prefix_degree+1)*c
                            for v, c in d(cell).items()})
        if binary and j+1 < len(word):
            out = add(out, {word[:j]+(v,)+word[j+2:]:
                            koszul(prefix_degree+degree(cell, finite))*c
                            for v, c in mu(cell, word[j+1]).items()})
        prefix_degree += degree(cell, finite)-1
    return out


def tensor_h(word, gauge):
    """Sum J^tensor j tensor (-H) tensor id; J=IP, on suspension."""
    out = {}
    for j, cell in enumerate(word):
        prefix = tensor_maps(word[:j], lambda c: extend(p_cell(c, gauge), i_cell))
        sign = koszul(word_degree(word[:j])+1)
        out = add(out, *({p+(h,)+word[j+1:]: sign*c*d}
                         for p, c in prefix.items() for h, d in h_cell(cell, gauge).items()))
    return out


def perturbation_terms(word, gauge):
    """Finite geometric series R=(1+b2 H_tensor)^(-1), at any arity."""
    current = {word: Q(1)}
    for _ in range(len(word)):
        yield current
        current = scale(extend(extend(current, lambda w: tensor_h(w, gauge)),
                               lambda w: bar_d(w, unary=False)), -1)
        if not current:
            break


def bar_projection(word, gauge=Q(0)):
    return add(*(extend(term, lambda w: tensor_maps(w, lambda c: p_cell(c, gauge)))
                 for term in perturbation_terms(word, gauge)))


def bar_homotopy(word, gauge=Q(0)):
    return add(*(extend(term, lambda w: tensor_h(w, gauge))
                 for term in perturbation_terms(word, gauge)))


def bar_inclusion(word):
    return tensor_maps(word, i_cell)


def gauge_homotopy(word, gauge_from, gauge_to):
    """K_pq=-P_p H_q, with b K+K b=P_q-P_p on full bar coalgebras."""
    return scale(extend(bar_homotopy(word, gauge_to),
                        lambda w: bar_projection(w, gauge_from)), -1)


def gauge_triangle(word, p, q, r):
    """L_pqr=P_p H_q H_r; bL-Lb=K_pq+K_qr-K_pr."""
    return gauge_simplex(word, (p, q, r))


def gauge_simplex(word, gauges):
    """C(q0,...,qk)=(-1)^k P_q0 H_q1 ... H_qk, degree -k."""
    if not gauges:
        raise ValueError("at least one rational gauge required")
    out = {word: Q(1)}
    for q in reversed(gauges[1:]):
        out = extend(out, lambda w: bar_homotopy(w, q))
    return scale(extend(out, lambda w: bar_projection(w, gauges[0])), koszul(len(gauges)-1))


def corestriction(vector):
    return {word[0]: c for word, c in vector.items() if len(word) == 1}


def coproduct(vector):
    return add(*({(word[:j], word[j:]): c}
                 for word, c in vector.items() for j in range(1, len(word))))


def projection_coproduct(word, gauge):
    return add(*({(a, b): c*d}
                 for j in range(1, len(word))
                 for a, c in bar_projection(word[:j], gauge).items()
                 for b, d in bar_projection(word[j:], gauge).items()))


def homotopy_coproduct(word, gauge):
    out = {}
    for j in range(1, len(word)):
        left, right = word[:j], word[j:]
        out = add(out, *({(a, right): c} for a, c in bar_homotopy(left, gauge).items()))
        ip_left = extend(bar_projection(left, gauge), bar_inclusion)
        out = add(out, *({(a, b): koszul(word_degree(left))*c*d}
                        for a, c in ip_left.items()
                        for b, d in bar_homotopy(right, gauge).items()))
    return out


def gauge_coproduct(word, p, q):
    """Delta K=(K tensor P_p + P_q tensor K) Delta, with Koszul sign."""
    out = {}
    for j in range(1, len(word)):
        left, right = word[:j], word[j:]
        out = add(out, *({(a, b): c*d}
                        for a, c in gauge_homotopy(left, p, q).items()
                        for b, d in bar_projection(right, p).items()))
        out = add(out, *({(a, b): koszul(word_degree(left))*c*d}
                        for a, c in bar_projection(left, q).items()
                        for b, d in gauge_homotopy(right, p, q).items()))
    return out


def aw_checks(window):
    sample = cells(window)
    d = lambda v: extend(v, d_cell)
    pairs = triples = 0
    for a, b in product(sample, repeat=2):
        lhs = d(mul_cell(a, b))
        rhs = add(multiply(d_cell(a), {b: Q(1)}),
                  scale(multiply({a: Q(1)}, d_cell(b)), koszul(degree(a))))
        if lhs != rhs:
            raise ArithmeticError(("Leibniz", a, b, lhs, rhs))
        for c in mul_cell(a, b):
            if not (DEG[c[0]] == degree(a)+degree(b)
                    and FORM[c[0]] >= FORM[a[0]]+FORM[b[0]]
                    and WEIGHT[c[0]] <= WEIGHT[a[0]]+WEIGHT[b[0]]):
                raise ArithmeticError("product filtration or grading")
        pairs += 1
    # Exponent sums are NOT truncated: these are probes in the infinite algebra.
    for a, b, c in product(sample, repeat=3):
        if multiply(mul_cell(a, b), {c: Q(1)}) != multiply({a: Q(1)}, mul_cell(b, c)):
            raise ArithmeticError(("associativity", a, b, c))
        triples += 1
    for a, b in product(FDEG, repeat=2):
        if extend(fmul_cell(a, b), i_cell) != multiply(i_cell(a), i_cell(b)):
            raise ArithmeticError("finite inclusion is not multiplicative")
        if extend(fmul_cell(a, b), fd_cell) != add(
                multiply(fd_cell(a), {b: Q(1)}, True),
                scale(multiply({a: Q(1)}, fd_cell(b), True), koszul(FDEG[a]))):
            raise ArithmeticError("finite Leibniz")
    return {"basis_cells": len(sample), "Leibniz_pairs": pairs,
            "associativity_triples": triples, "finite_inclusion_pairs": 16,
            "products_not_window_truncated": True}


def coherence_checks(arity, gauges):
    # Covers both chart functions, overlap, point, top and chart-form sectors.
    alphabet = (("f0", 0), ("fi", 0), ("g", 0), ("c0", 0),
                ("ci", 0), ("b", -1), ("a0", 0), ("ai", -2))
    p, q, r = gauges
    checked = 0
    for n in range(1, arity+1):
        # Exhaustive arity <= 3; deterministic crossed words thereafter.
        words = product(alphabet, repeat=n) if n <= 3 else (
            tuple(alphabet[(i+j*k) % len(alphabet)] for j in range(n))
            for i in range(len(alphabet)) for k in range(len(alphabet)))
        for word in words:
            v = {word: Q(1)}
            dc = lambda x: extend(x, bar_d)
            db = lambda x: extend(x, lambda w: bar_d(w, finite=True))
            P = lambda x: extend(x, lambda w: bar_projection(w, q))
            I = lambda x: extend(x, bar_inclusion)
            H = lambda x: extend(x, lambda w: bar_homotopy(w, q))
            K = lambda x: extend(x, lambda w: gauge_homotopy(w, p, q))
            L = lambda x: extend(x, lambda w: gauge_triangle(w, p, q, r))
            if dc(dc(v)) or db(P(v)) != P(dc(v)):
                raise ArithmeticError(("bar chain", word))
            if add(dc(H(v)), H(dc(v))) != add(v, scale(I(P(v)), -1)):
                raise ArithmeticError(("bar SDR", word))
            if coproduct(P(v)) != projection_coproduct(word, q):
                raise ArithmeticError(("coalgebra projection", word))
            if coproduct(H(v)) != homotopy_coproduct(word, q):
                raise ArithmeticError(("coalgebra SDR homotopy", word))
            if H(H(v)) or P(H(v)):
                raise ArithmeticError(("bar side conditions", word))
            if add(db(K(v)), K(dc(v))) != add(bar_projection(word, q),
                                                            scale(bar_projection(word, p), -1)):
                raise ArithmeticError(("gauge homotopy", word))
            if coproduct(K(v)) != gauge_coproduct(word, p, q):
                raise ArithmeticError(("gauge coderivation", word))
            triangle = add(gauge_homotopy(word, p, q), gauge_homotopy(word, q, r),
                           scale(gauge_homotopy(word, p, r), -1))
            if add(db(L(v)), scale(L(dc(v)), -1)) != triangle:
                raise ArithmeticError(("gauge triangle", word))
            in_form = sum(FORM[c[0]] for c in word)
            in_weight = sum(WEIGHT[c[0]] for c in word)
            for mapping in (P(v), K(v), L(v)):
                for output in mapping:
                    if not (sum(FFORM[c] for c in output) >= in_form
                            and sum(FWEIGHT[c] for c in output) <= in_weight
                            and sum(FWEIGHT[c]+1 for c in output) <= in_weight+len(word)):
                        raise ArithmeticError(("bar filtration", word, output))
            checked += 1
    return {"checked_words": checked, "max_arity": arity,
            "exhaustive_through_arity": min(arity, 3),
            "higher_arities": "64 deterministic crossed words per arity; not exhaustive",
            "identities": ["b^2=0", "b_B P=P b_C", "b_C H+H b_C=id-I P",
                           "Delta P=(P tensor P)Delta", "b_B K+K b_C=P_q-P_p",
                           "Delta H=(H tensor id+I P tensor H)Delta", "H^2=P H=0",
                           "Delta K=(K tensor P_p+P_q tensor K)Delta",
                           "b_B L-L b_C=K_pq+K_qr-K_pr", "F/W preservation"]}


def log_action_cell(cell):
    """Right action of ell=dlog z on the actual compact-support kernel K."""
    kind, k = basis(*cell)
    if kind in ("c0", "ci") or cell in (("f0", 0), ("fi", 0)):
        raise ValueError("log action source must be in the compact-support kernel")
    if kind == "f0":
        return {("a0", k-1): Q(1)}
    if kind == "fi":
        return {("ai", k-1): Q(1)}
    if kind == "g":
        return {("b", k-1): Q(1)}
    return {}


def finite_log_action(cell):
    if cell not in FDEG:
        raise ValueError("literal finite generator required")
    return {"v": Q(1 if cell == "c0" else -1)} if cell in ("c0", "ci") else {}


def log_pairing_checks(window, gauge):
    checked = 0
    for cell in cells(window):
        if cell[0] in ("c0", "ci") or cell in (("f0", 0), ("fi", 0)):
            continue
        if extend(log_action_cell(cell), d_cell) != extend(d_cell(cell), log_action_cell):
            raise ArithmeticError("compact-support log module Leibniz")
        if extend(log_action_cell(cell), lambda c: p_cell(c, gauge)) != extend(
                p_cell(cell, gauge), finite_log_action):
            raise ArithmeticError("relative/log module comparison")
        checked += 1
    return {"kernel_cells_checked": checked, "nonzero_pairing": "[g[0]] * [dlog z] = [b[-1]]",
            "cohomological_weights": [0, 2, 2], "periods": ["1", "2*pi*i", "2*pi*i"],
            "finite_action": {"c0": "v", "ci": "-v", "e": "0", "v": "0"},
            "not_internal_B_right_multiplication": "(e*c0)*ell=0 but e*(c0*ell)=v"}


def fixture():
    return {"schema": SCHEMA, "pair": "P1_Q:{0,infinity}",
            "coefficient": "Q;Betti-deRham-comparison-over-C",
            "product": "ordered-AW-right-cone-nonunital",
            "filtration": "unshifted-F;boundary-complex-W=-1",
            "periods": ["1", "2*pi*i"], "retain_diagonal_pair": True,
            "comparison": "bar-A-infinity;not-strict-P",
            "window": 2, "arity": 3, "gauges": [[0, 1], [1, 2], [1, 1]]}


def _rational(raw):
    if not (type(raw) is list and len(raw) == 2 and all(type(n) is int for n in raw)):
        raise ValueError("gauge must be canonical [integer numerator,positive denominator]")
    a, b = raw
    if not (abs(a) <= 64 and 1 <= b <= 64 and [Q(a, b).numerator, Q(a, b).denominator] == raw):
        raise ValueError("gauge must be canonical with |numerator|,denominator<=64")
    return Q(a, b)


def receive_packet(packet):
    expected = fixture()
    if type(packet) is not dict or set(packet) != set(expected):
        raise ValueError("exact native relative AW packet fields required")
    for key in set(expected)-{"window", "arity", "gauges"}:
        if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
            raise ValueError("unsupported native guard: "+key)
    if type(packet["window"]) is not int or not 1 <= packet["window"] <= 4:
        raise ValueError("window must be integer 1..4")
    if type(packet["arity"]) is not int or not 1 <= packet["arity"] <= 5:
        raise ValueError("arity must be integer 1..5")
    if type(packet["gauges"]) is not list or len(packet["gauges"]) != 3:
        raise ValueError("exactly three rational gauges required")
    gauges = [_rational(raw) for raw in packet["gauges"]]
    q = gauges[1]
    return {"schema": "Theory325RelativeAWReceipt-v1", "status": "accepted",
            "input": deepcopy(packet), "AW": aw_checks(packet["window"]),
            "inherited_chain_SDR": laurent_checks(packet["window"], q),
            "bar_coherence": coherence_checks(packet["arity"], gauges),
            "relative_log_pairing": log_pairing_checks(packet["window"], q),
            "finite_product": {"e*e": "e", "c0*e": "c0", "ci*e": "ci",
                               "e*v": "v", "v*e": "v", "all_other_products": "0"},
            "strict_projection_hostile": {"q_squared_minus_q": str(q*q-q),
                                          "all_rational_q_obstructed":
                                          "P_q(f0*b[-1])=v vs P_q(f0)P_q(b[-1])=q v; "
                                          "P_q(b[-1]*fi)=v vs P_q(b[-1])P_q(fi)=(1-q)v"},
            "all_arity_formula": "P=P_tensor sum_k(-b2 H_tensor)^k; H=H_tensor sum_k(-b2 H_tensor)^k",
            "series_bound_on_n_inputs": "k<n; finite without analytic convergence",
            "written_proof_not_inferred_from_tests": True,
            "strict_I": True, "strict_P": False, "commutative_DGA": False,
            "diagonal_pair_removed": False, "old_real_carrier_algebraized": False,
            "native_categorical_arrow": False, "full_E_infinity_comparison": False,
            "automatic_promotions": 0,
            "authority": "receiver-local algebraic proof and bounded exact rational companions"}


def evidence():
    paths = ("theory325-fold.md", "apoly/theory325_fold.py", "apoly/test_theory325_fold.py",
             "theory324-fold.md", "apoly/theory324_fold.py", "theory325-blind-halo.json")
    return {"schema": "Theory325RelativeAWEvidence-v1",
            "baseline_commit": "c9a958f1e9db27dd32656d8d73c841dfdacd670d",
            "pins": [{"path": p, "sha256": sha256((ROOT/p).read_bytes()).hexdigest()} for p in paths],
            "example": receive_packet(fixture()), "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
