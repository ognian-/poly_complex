"""Exact S3 x Cn graph-product companions, not an arbitrary-group oracle.

Written native all-n arguments are in theory328-trace.md. Matrices and
rational logarithm enclosures are finite computational companions.
"""
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations
import json

import theory326_spectral as logarithm


S3 = tuple(permutations(range(3)))
IDENTITY = (0, 1, 2)
TRANS = (1, 0, 2)
CYCLE = (1, 2, 0)
WEIGHTS = (
    {0: 1, 3: 2, 4: 1, 7: 2},
    {0: 8, 3: 4, 4: 2, 7: 4},
    {0: 7, 3: 2, 4: 1, 7: 2},
)


def integer(value, lo, hi):
    if type(value) is not int or not lo <= value <= hi:
        raise ValueError("bounded literal integer required")
    return value


def rational(value):
    if type(value) is not str:
        raise ValueError("exact rational string required")
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("exact rational string required") from exc
    if max(abs(result.numerator).bit_length(), result.denominator.bit_length()) > 256:
        raise ValueError("exact rational resource bound exceeded")
    return result


def compose(p, q):
    return tuple(p[q[i]] for i in range(3))


def inverse(p):
    return tuple(p.index(i) for i in range(3))


def transpose(a):
    return [list(row) for row in zip(*a)]


def zeros(rows, cols):
    return [[F(0)] * cols for _ in range(rows)]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def add(*matrices):
    return [[sum(a[i][j] for a in matrices) for j in range(len(matrices[0][0]))]
            for i in range(len(matrices[0]))]


def scale(a, c):
    return [[c*x for x in row] for row in a]


def matmul(a, b):
    out = zeros(len(a), len(b[0]))
    for i, row in enumerate(a):
        for k, value in enumerate(row):
            if value:
                for j, other in enumerate(b[k]):
                    if other:
                        out[i][j] += value*other
    return out


def block_diagonal(*blocks):
    out = zeros(sum(len(b) for b in blocks), sum(len(b[0]) for b in blocks))
    i0 = j0 = 0
    for b in blocks:
        for i, row in enumerate(b):
            out[i0+i][j0:j0+len(row)] = row
        i0 += len(b)
        j0 += len(b[0])
    return out


def translation(n, permutation=IDENTITY, circle=0, side="right"):
    """R_s e_(g,k)=e_(g s^-1,k-circle); L_s e_(g,k)=e_(s g,k+circle)."""
    integer(n, 1, 6)
    if permutation not in S3 or type(circle) is not int or side not in ("left", "right"):
        raise ValueError("native group element and translation side required")
    address = {(g, k): n*i+k for i, g in enumerate(S3) for k in range(n)}
    out = zeros(6*n, 6*n)
    for (g, k), j in address.items():
        dest = ((compose(g, inverse(permutation)), (k-circle) % n) if side == "right"
                else (compose(permutation, g), (k+circle) % n))
        out[address[dest]][j] = 1
    return out


def complex_matrices(n, radius):
    n, radius = integer(n, 1, 6), F(radius)
    if not radius > 0:
        raise ValueError("positive circle holonomy required")
    q = 6*n
    eye = identity(q)
    a = add(translation(n, TRANS), scale(eye, -1))
    b = add(translation(n, CYCLE), scale(eye, -1))
    t = add(scale(translation(n, circle=1), radius), scale(eye, -1))
    d0 = a+b+t
    zero = zeros(q, q)
    # Reverse the orientation of both product 2-cell families.
    d1 = [t[i]+zero[i]+[-x for x in a[i]] for i in range(q)]
    d1 += [zero[i]+t[i]+[-x for x in b[i]] for i in range(q)]
    lap0 = matmul(transpose(d0), d0)
    lap1 = add(matmul(d0, transpose(d0)), matmul(transpose(d1), d1))
    lap2 = matmul(d1, transpose(d1))
    return {"A": a, "B": b, "T": t, "d0": d0, "d1": d1,
            "laplacians": [lap0, lap1, lap2]}


def rank(matrix):
    a = [list(map(F, row)) for row in matrix]
    if not a:
        return 0
    rows, cols, r = len(a), len(a[0]), 0
    for j in range(cols):
        pivot = next((i for i in range(r, rows) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        value = a[r][j]
        a[r] = [x/value for x in a[r]]
        for i in range(r+1, rows):
            if a[i][j]:
                value = a[i][j]
                a[i] = [x-value*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == rows:
            break
    return r


def determinant(matrix):
    a = [list(map(F, row)) for row in matrix]
    n, result = len(a), F(1)
    if any(len(row) != n for row in a):
        raise ValueError("square rational matrix required")
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            result = -result
        value = a[j][j]
        result *= value
        for i in range(j+1, n):
            if a[i][j]:
                ratio = a[i][j]/value
                for k in range(j+1, n):
                    a[i][k] -= ratio*a[j][k]
                a[i][j] = 0
    return result


def circle_shift_determinant(n, radius, shift):
    """Product over all n characters of shift+r^2+1-2r cos(theta)."""
    n = integer(n, 1, 10000)
    radius, shift = F(radius), F(shift)
    if radius <= 0 or shift < 0:
        raise ValueError("positive radius and nonnegative shift required")
    a = shift+radius**2+1
    s0, s1 = F(2), a
    for _ in range(2, n+1):
        s0, s1 = s1, a*s1-radius**2*s0
    return s1-2*radius**n


def reduced_product(n, radius, weights):
    radius = F(radius)
    return _product((F(n*n) if c == 0 and radius == 1 else circle_shift_determinant(n, radius, c))**w
                    for c, w in weights.items())


def _product(values):
    out = F(1)
    for value in values:
        out *= value
    return out


def encode(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, dict):
        return {str(k): encode(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [encode(v) for v in value]
    return value


def fixture(mode="gapped"):
    if mode not in ("gapped", "critical"):
        raise ValueError("gapped or critical native trace fixture required")
    return {"receiver": "S3-rose-cover-times-circle-local-system", "degree": 3,
            "circle_holonomy": "1" if mode == "critical" else "3/2", "deck_action": "left-regular-S3-times-Cn",
            "differential": "right-translation-graph-product", "trace": "one-over-6n",
            "kernel_convention": "reduced-pseudodeterminant", "precision_bits": 24}


def analysis(packet):
    f = fixture()
    if type(packet) is not dict or set(packet) != set(f):
        raise ValueError("literal nonabelian graph-product packet required")
    for key in ("receiver", "deck_action", "differential", "trace", "kernel_convention"):
        if packet[key] != f[key]:
            raise ValueError("native cover, full deck action and reduced convention required")
    n = integer(packet["degree"], 1, 6)
    bits = integer(packet["precision_bits"], 8, 32)
    radius = rational(packet["circle_holonomy"])
    if not F(1, 2) <= radius <= 2:
        raise ValueError("positive literal holonomy in [1/2,2] required")
    matrices = complex_matrices(n, radius)
    q, critical = 6*n, radius == 1
    square_zero = all(x == 0 for row in matmul(matrices["d1"], matrices["d0"]) for x in row)
    generator_checks = []
    for permutation, circle in ((TRANS, 0), (CYCLE, 0), (IDENTITY, 1)):
        l0 = translation(n, permutation, circle, "left")
        l1, l2 = block_diagonal(l0, l0, l0), block_diagonal(l0, l0)
        generator_checks.append(matmul(matrices["d0"], l0) == matmul(l1, matrices["d0"])
                                and matmul(matrices["d1"], l1) == matmul(l2, matrices["d1"]))
    if not square_zero or not all(generator_checks):
        raise ValueError("native chain/deck identities failed")
    certificates = []
    for p, weights in enumerate(WEIGHTS):
        product = reduced_product(n, radius, weights)
        if product <= 0:
            raise ValueError("positive reduced native determinant required")
        interval = [x/q for x in logarithm.log_interval(product, bits)]
        if critical:
            error = weights[0]*2*logarithm.log_interval(F(n), bits)[1]/q
            error += sum(F(44*w, 7*q*c) for c, w in weights.items() if c)
        else:
            error = sum(F(44*w, 7*q)*radius/(c+(radius-1)**2) for c, w in weights.items())
        certificates.append({"cochain_degree": p, "circle_shift_multiplicities": weights,
            "finite_reduced_determinant": product,
            "finite_ordinary_determinant": 0 if critical else product,
            "kernel_dimension": weights[0] if critical else 0,
            "normalized_kernel_trace": F(weights[0], q) if critical else F(0),
            "normalized_logdet_interval": interval,
            "finite_to_Haar_log_error_upper": error,
            "Haar_log_interval": [interval[0]-error, interval[1]+error]})
    return encode({"schema": "Theory328NonabelianTraceCertificate-v1", "input": deepcopy(packet),
        "group": "S3 times C_n", "nonabelian": True, "cover_degree": q,
        "cell_dimensions": [q, 3*q, 2*q], "d1_d0_zero": square_zero,
        "deck_generator_chain_squares": generator_checks,
        "deck_equivariant_all_degrees": True,
        "rose_vertex_spectrum": {0: 1, 3: 2, 4: 1, 7: 2},
        "rose_edge_spectrum": {0: 7, 3: 2, 4: 1, 7: 2},
        "laplacian_matrices": matrices["laplacians"], "certificates": certificates,
        "diffuse_kernel_trace_each_degree": ["0", "0", "0"],
        "infinite_group": "S3 times Z", "analytic_all_n_proof": "theory328-trace.md",
        "source_theorem_for_arbitrary_group_used": False, "arbitrary_Gamma_claimed": False,
        "building_or_rigidity_realization": False, "torsion_claimed": False,
        "automatic_promotions": 0})


def receive_packet(packet):
    return analysis(packet)


def certificate():
    cases = {mode: analysis(fixture(mode)) for mode in ("gapped", "critical")}
    for packet in cases.values():
        matrices = packet.pop("laplacian_matrices")
        packet["laplacian_matrix_sha256"] = [sha256(json.dumps(a, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
                                             for a in matrices]
        packet["laplacian_dimensions"] = [len(a) for a in matrices]
    return {"schema": "Theory328TraceEvidence-v1", "automatic_promotions": 0,
            "authority": "exact native finite companions; all-n proof in theory328-trace.md",
            **cases,
            "scope": "S3 times C_n product cover only; no arbitrary-group or torsion theorem"}
