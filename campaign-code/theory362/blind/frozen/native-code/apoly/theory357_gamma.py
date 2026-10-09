"""Literal Gamma observer and finite ancillary receivers; analytic proof separate."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256

import theory354_clock as clock

INPUT_SORT = "Theory357GammaReceiverInput"
OUTPUT_SORT = "Theory357GammaReceiverConstruction"
MODES = ("laplace-observer", "bounded-kernel", "finite-ancilla", "semigroup-difference")
ROOT = Path(__file__).resolve().parents[1]


def rational(value):
    if type(value) is not str or len(value) > 64:
        raise ValueError("canonical rational string required")
    q = F(value)
    if str(q) != value or abs(q.numerator) > 10**6 or q.denominator > 10**6:
        raise ValueError("bounded canonical rational required")
    return q


def fixture(mode="laplace-observer"):
    return {"schema": "Theory357GammaReceiverInput-v1", "mode": mode,
            "law": "actual-Theory353-mu_u", "clock": "actual-Theory354-M81",
            "coefficient": "Q(zeta3)", "u": "1", "a0": "1", "a1": "2",
            "ancilla": 2, "factor_entries": [[0, 0, ["1", "0"]], [3, 0, ["1", "0"]]],
            "factor_columns": 1, "epsilon": "1", "M": 2, "Q": 2,
            "automatic_promotions": 0}


def multiply(x, y):
    by_row = {}
    for (i, j), value in y.items():
        by_row.setdefault(i, []).append((j, value))
    out = {}
    for (i, k), value in x.items():
        for j, other in by_row.get(k, []):
            out[i, j] = out.get((i, j), clock.ZERO) + value * other
    return {key: value for key, value in out.items() if value}


def adjoint(x):
    return {(j, i): value.conjugate() for (i, j), value in x.items()}


def ancillary_expectation(x, n):
    """Literal simultaneous-vertex translation, leaving ancillary addresses intact."""
    orbits = {}
    for (i, j), value in x.items():
        vi, ai = divmod(i, n)
        vj, aj = divmod(j, n)
        delta = tuple((a-b) % 3 for a, b in zip(clock.VERTICES[vi], clock.VERTICES[vj]))
        key = delta, ai, aj
        orbits[key] = orbits.get(key, clock.ZERO) + value / 81
    out = {}
    for (delta, ai, aj), value in orbits.items():
        if value:
            for j, i in enumerate(clock.permutation(delta)):
                out[n*i+ai, n*j+aj] = value
    return out


def encoded(x):
    return [[i, j, clock.encode(value)] for (i, j), value in sorted(x.items())]


def trace(x, size):
    return sum((x.get((i, i), clock.ZERO) for i in range(size)), clock.ZERO) / size


def finite_ancilla(packet):
    n, columns = packet["ancilla"], packet["factor_columns"]
    if type(n) is not int or not 1 <= n <= 4 or type(columns) is not int or not 1 <= columns <= 16:
        raise ValueError("native finite ancilla1..4 and factor columns1..16")
    size = 81*n
    entries = packet["factor_entries"]
    if type(entries) is not list or not 1 <= len(entries) <= 64:
        raise ValueError("bounded actual Gram factor")
    factor = {}
    for entry in entries:
        if type(entry) is not list or len(entry) != 3:
            raise ValueError("literal factor entry")
        i, j, pair = entry
        if type(i) is not int or type(j) is not int or not 0 <= i < size or not 0 <= j < columns:
            raise ValueError("factor address outside actual amplified carrier")
        if (i, j) in factor or type(pair) is not list or len(pair) != 2:
            raise ValueError("duplicate or malformed factor coefficient")
        factor[i, j] = clock.Q3(*(rational(q) for q in pair))
    epsilon = rational(packet["epsilon"])
    if epsilon < 0:
        raise ValueError("Gram plus nonnegative identity density")
    gram = multiply(factor, adjoint(factor))
    for i in range(size):
        gram[i, i] = gram.get((i, i), clock.ZERO) + clock.Q3(epsilon)
    gram = {key: value for key, value in gram.items() if value}
    normalizer = trace(gram, size)
    if normalizer.b or normalizer.a <= 0:
        raise ValueError("nonzero actual positive Gram density")
    rho = {key: value / normalizer for key, value in gram.items()}
    sigma = ancillary_expectation(rho, n)
    assert trace(rho, size) == trace(sigma, size) == clock.ONE
    assert ancillary_expectation(sigma, n) == sigma
    assert adjoint(rho) == rho and adjoint(sigma) == sigma
    return {"carrier": f"M{size}(C)=M81(C) tensor M{n}(C)", "ancilla": n,
            "trace": f"Tr/{size}", "address": "n*vertex+ancilla",
            "rho": encoded(rho), "E_n_rho": encoded(sigma),
            "positivity": "rho=(BB*+epsilon I)/tau(BB*+epsilon I)",
            "E_n": "(1/81) sum_v Ad(U_v tensor I_n)", "fixed_algebra_dimension": 81*n*n,
            "exact_trace": "1", "exact_idempotence_checked": True,
            "finite_complete_decay": "D_tau(T_u tensor id_n(rho)||E_n(rho)) <= exp(-81*q4*u)D_tau(rho||E_n(rho))",
            "decay_authority": "inherited written finite-complete theorem, native literal carrier now allocated",
            "rank_deficient_logs": "on support(E_n(rho)); no full faithful log assumed",
            "infinite_ancilla_supplied": False, "diffuse_trace_adapter_supplied": False}


def receive_packet(packet):
    if type(packet) is not dict or set(packet) != set(fixture()):
        raise ValueError("exact literal Gamma receiver packet fields")
    for key in ("schema", "law", "clock", "coefficient"):
        if packet[key] != fixture()[key]:
            raise ValueError("changed native Gamma receiver: " + key)
    if type(packet["automatic_promotions"]) is not int or packet["automatic_promotions"] != 0:
        raise ValueError("automatic promotion forbidden")
    if packet["mode"] not in MODES:
        raise ValueError("unknown Gamma mode")
    u, a0, a1 = (rational(packet[key]) for key in ("u", "a0", "a1"))
    if u < 0 or not 0 < a0 < a1:
        raise ValueError("u nonnegative, strictly positive ordered exponential test interval")
    clock.verify_dependencies()
    mode = packet["mode"]
    if mode == "finite-ancilla":
        construction = finite_ancilla(packet)
    elif mode == "semigroup-difference":
        from math import comb
        M, Q = packet["M"], packet["Q"]
        if type(M) is not int or type(Q) is not int or not 1 <= M <= 8 or not 1 <= Q <= 8:
            raise ValueError("bounded positive difference orders")
        coefficients = [1]
        for _ in range(M):
            out = [0] * (len(coefficients)+2*Q-1)
            for i, c in enumerate(coefficients):
                for j in range(2*Q): out[i+j] += c
            coefficients = out
        left = [0]*(2*Q*M+1)
        for k in range(M+1): left[2*Q*k] = (-1)**k*comb(M,k)
        right = [0]*len(left)
        for i, c in enumerate(coefficients):
            for k in range(M+1): right[i+k] += c*(-1)**k*comb(M,k)
        assert left == right
        construction = {"identity": "(I-T_(t/2)^(2Q))^M=(I-T_(t/2))^M sum_j c_j T_(t/2)^j",
                        "nonnegative_coefficients": coefficients, "exact_polynomial_checked": True,
                        "stationary_modes": "both sides zero; E_n is retained",
                        "analytic_norm_equivalence_supplied": False, "source_coefficient_error_repaired": True}
    else:
        construction = {"law": "mu_u on [0,infinity), Laplace exp(-u*Psi(a))",
                        "u": str(u), "test_interval": [str(a0), str(a1)],
                        "feature": "g_a(x)=exp(-a*x)*(x-u*Psi'(a))",
                        "tilted_jump_mass": "u integral t exp(-a*t)k(t)dt = u*Psi'(a)<infinity for a>0",
                        "unweighted_first_moment": "infinity for u>0;0 for u=0",
                        "jump_observer": "T_u f(x)=x*f(x)-u integral t*f(x+t)*k(t)dt",
                        "domain": "bounded Borel f dominated by C exp(-a*x),a>0",
                        "kernel": "integral_a0^a1 g_a(x)g_a(y) da" if mode == "bounded-kernel" else None,
                        "characterization": "zero discrepancy iff Q=mu_u for half-line probability laws",
                        "escape_hostile": "delta_n has discrepancy->0 without tightness",
                        "weak_convergence_guard": "tightness plus discrepancy->0",
                        "finite_atom_cast": False, "positive_heat_FoxH_supplied": False,
                        "diffuse_RDIC_generator_supplied": False}
    result = {"output_sort": OUTPUT_SORT, "mode": mode, "construction": construction,
              "proof": "theory357-gamma-regularity.md" if mode in ("finite-ancilla", "semigroup-difference") else "theory357-gamma-observers.md", "automatic_promotions": 0,
              "authority": "literal exact receiver construction; analytic written proof separate"}
    return {"accepted": True, "automatic_promotions": 0, "analysis": {"result": result}}
