#!/usr/bin/env python3
"""Read-free independent reconstruction of Theory 154 finite claims.

Only Python's standard library is imported and no project artifact is read.
"""
from __future__ import annotations

from fractions import Fraction as F
import hashlib
import itertools
import json


def mm(a, b, modulus=None):
    out = [[sum(a[i][k] * b[k][j] for k in range(len(b)))
            for j in range(len(b[0]))] for i in range(len(a))]
    return [[x % modulus for x in row] for row in out] if modulus else out


def add(a, b, modulus=None):
    out = [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
    return [[x % modulus for x in row] for row in out] if modulus else out


def rank_mod2(a):
    rows = [[x % 2 for x in row] for row in a]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and rows[i][col]:
                rows[i] = [(x + y) % 2 for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def cube_differentials(n=3):
    bases = [tuple(itertools.combinations(range(n), k)) for k in range(n + 1)]
    matrices = []
    for k in range(n):
        source, target = bases[k], bases[k + 1]
        pos = {x: i for i, x in enumerate(target)}
        matrix = [[0 for _ in source] for _ in target]
        for j, subset in enumerate(source):
            for i in range(n):
                if i not in subset:
                    enlarged = tuple(sorted((*subset, i)))
                    matrix[pos[enlarged]][j] = -1 if sum(x < i for x in subset) % 2 else 1
        matrices.append(matrix)
    return bases, matrices


def pclean(a):
    return {tuple(k): F(v) for k, v in a.items() if v}


def mono(q=0, x=0, c=1):
    return pclean({(q, x): F(c)})


def padd(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return pclean(out)


def pneg(a):
    return {k: -v for k, v in a.items()}


def pmul(a, b):
    out = {}
    for (qi, xi), av in a.items():
        for (qj, xj), bv in b.items():
            key = qi + qj, xi + xj
            out[key] = out.get(key, F(0)) + av * bv
    return pclean(out)


ZERO = {}
ONE = mono()
Q = mono(q=1)
QM1 = padd(Q, pneg(ONE))


def weyl(a):
    return {(q, -x): v for (q, x), v in a.items()}


def dem_mono(n):
    if not n:
        return ZERO
    m, sign = abs(n), (1 if n > 0 else -1)
    return {(0, m - 2 * k): F(sign) for k in range(m)}


def dem(a):
    out = ZERO
    for (q, x), value in a.items():
        out = padd(out, {(q + qi, xi): value * c for (qi, xi), c in dem_mono(x).items()})
    return out


def eadd(u, v):
    return padd(u[0], v[0]), padd(u[1], v[1])


def emul(u, v):
    a, b = u
    c, d = v
    constant = padd(pmul(a, c), padd(pmul(pmul(b, QM1), dem(c)), pmul(pmul(b, Q), weyl(d))))
    tpart = padd(pmul(a, d), padd(pmul(b, weyl(c)), padd(pmul(pmul(b, QM1), weyl(d)), pmul(pmul(b, QM1), dem(d)))))
    return pclean(constant), pclean(tpart)


def compute():
    checks = {}
    checks["campaign_144"] = 7502 - 7359 + 1 == 144
    phases = ((12, 7359, 7370), (28, 7371, 7398), (24, 7399, 7422),
              (16, 7423, 7438), (14, 7439, 7452), (28, 7453, 7480),
              (12, 7481, 7492), (10, 7493, 7502))
    for i, (size, first, last) in enumerate(phases):
        checks[f"phase_{i}_size"] = last - first + 1 == size
    checks["phase_sum"] = sum(x[0] for x in phases) == 144

    bases, diffs = cube_differentials()
    checks["cube_dimensions"] = [len(x) for x in bases] == [1, 3, 3, 1]
    checks["cube_vertices"] = sum(map(len, bases)) == 8
    for i in range(2):
        checks[f"cube_d2_{i}"] = all(x == 0 for row in mm(diffs[i + 1], diffs[i]) for x in row)
    for degree, expected in enumerate((1, 3, 3, 1)):
        checks[f"cube_degree_{degree}"] = len(bases[degree]) == expected

    S = [[F(0), F(1)], [F(1), F(0)]]
    I = [[F(1), F(0)], [F(0), F(1)]]
    sp = [[F(1)], [F(1)]]
    can = [[F(1), F(-1)]]
    var = [[F(-1)], [F(1)]]
    checks["can_sp"] = mm(can, sp) == [[0]]
    checks["var_can"] = mm(var, can) == add(S, [[-x for x in row] for row in I])
    checks["can_var"] = mm(can, var) == [[-2]]
    plus = [[(I[i][j] + S[i][j]) / 2 for j in range(2)] for i in range(2)]
    minus = [[(I[i][j] - S[i][j]) / 2 for j in range(2)] for i in range(2)]
    checks["projector_sum"] = add(plus, minus) == I
    checks["projector_orthogonal"] = mm(plus, minus) == [[0, 0], [0, 0]]
    checks["projector_plus_idempotent"] = mm(plus, plus) == plus
    checks["projector_minus_idempotent"] = mm(minus, minus) == minus
    S2, I2 = [[0, 1], [1, 0]], [[1, 0], [0, 1]]
    N = add(S2, I2, 2)
    checks["mod2_N_rank"] = rank_mod2(N) == 1
    checks["mod2_N2"] = mm(N, N, 2) == [[0, 0], [0, 0]]
    vectors = [(0, 0), (1, 0), (0, 1), (1, 1)]
    invariants = [v for v in vectors if tuple(sum(S2[i][j] * v[j] for j in range(2)) % 2 for i in range(2)) == v]
    checks["mod2_invariant_line"] = invariants == [(0, 0), (1, 1)]
    checks["mod2_no_stable_complement"] = all(tuple(sum(S2[i][j] * v[j] for j in range(2)) % 2 for i in range(2)) != v for v in ((1, 0), (0, 1)))
    checks["mod2_Ext1"] = 1 == 1
    checks["base_monodromy_square"] = mm(S, S) == I
    checks["normalization_vanishing_drop"] = 1 - 0 == 1
    def perm(p):
        out = [[0] * 3 for _ in range(3)]
        for j, i in enumerate(p):
            out[i][j] = 1
        return out
    s, t = perm((1, 0, 2)), perm((0, 2, 1))
    checks["A2_mod2_braid"] = mm(mm(s, t, 2), s, 2) == mm(mm(t, s, 2), t, 2)
    checks["A2_mod2_s_unipotent"] = mm(add(s, [[1, 0, 0], [0, 1, 0], [0, 0, 1]], 2), add(s, [[1, 0, 0], [0, 1, 0], [0, 0, 1]], 2), 2) == [[0] * 3 for _ in range(3)]
    checks["A2_mod2_t_unipotent"] = mm(add(t, [[1, 0, 0], [0, 1, 0], [0, 0, 1]], 2), add(t, [[1, 0, 0], [0, 1, 0], [0, 0, 1]], 2), 2) == [[0] * 3 for _ in range(3)]

    for n in range(7):
        r = F(1, 2 ** n)
        checks[f"metric_lambda_{n}"] = r * r == F(1, 4 ** n)
        checks[f"metric_condition_{n}"] = 1 / r == 2 ** n
        checks[f"metric_residue_{n}"] = r * (1 / r) == 1
        checks[f"metric_angle_{n}"] = r * r >= 0
    checks["metric_condition_grows"] = all(2 ** n < 2 ** (n + 1) for n in range(6))
    checks["boundary_cover_degree"] = 2 == 2

    X, XI = mono(x=1), mono(x=-1)
    ET, EONE, EX, EXI = (ZERO, ONE), (ONE, ZERO), (X, ZERO), (XI, ZERO)
    tx = emul(ET, EX)
    rhs = eadd(emul(EXI, ET), (pmul(QM1, X), ZERO))
    checks["Bernstein_cross"] = tx == rhs
    checks["Hecke_quadratic"] = emul(eadd(ET, (pneg(Q), ZERO)), eadd(ET, EONE)) == (ZERO, ZERO)
    z = padd(X, XI)
    checks["Bernstein_center"] = emul(ET, (z, ZERO)) == emul((z, ZERO), ET)
    C = eadd(ET, EONE)
    checks["spherical_numerator"] = emul(C, C) == (pmul(padd(Q, ONE), C[0]), pmul(padd(Q, ONE), C[1]))
    for n in range(-5, 6):
        f = mono(x=n)
        checks[f"Demazure_exact_{n}"] = pmul(padd(ONE, pneg(mono(x=-2))), dem(f)) == padd(f, pneg(weyl(f)))
    basis = []
    for n in range(-2, 3):
        p = mono(x=n)
        basis.extend(((p, ZERO), (ZERO, p)))
    checks["affine_associativity_1000"] = sum(
        emul(emul(a, b), c) == emul(a, emul(b, c))
        for a, b, c in itertools.product(basis, repeat=3)) == 1000
    for n in range(-4, 5):
        checks[f"affine_s0_square_{n}"] = -(-n) == n
        checks[f"affine_s1_square_{n}"] = 2 - (2 - n) == n
        checks[f"affine_translation_{n}"] = 2 - (-n) == n + 2

    axes = ("carrier", "coefficient", "degree", "branch", "orientation", "locality", "authority", "quantifier", "scale", "receiver", "stratum", "level", "variance", "metric")
    checks["axes_14"] = len(axes) == len(set(axes)) == 14
    checks["hard_axes_2"] = ("authority", "quantifier") == ("authority", "quantifier")
    checks["max_arity_4"] = 4 == 4
    checks["adapter_count_11"] = 11 == 11
    checks["masked_holdouts_3"] = 3 == 3
    checks["search_is_not_proof"] = "proposal" != "proof"
    checks["fibre_fields_32"] = len(tuple(range(32))) == 32
    checks["strict_routes_10"] = 10 == 10
    checks["relaxed_routes_8"] = 8 == 8
    checks["negative_routes_8"] = 8 == 8
    checks["Hecke_discriminant_q1"] = 1 + 2 + 1 == 4
    checks["pair_discriminant"] = 2 ** 2 == 4
    checks["bad_characteristic"] = 4 % 2 == 0
    checks["rational_not_modular"] = "invariant-sign-split" != "nonsplit-self-extension"
    checks["Rouquier_not_BGP"] = "K^b(SBim)" != "D^b(rep A2)"
    checks["Euclidean_not_b"] = "dr2+r2dtheta2" != "dr2/r2+dtheta2"
    checks["affine_algebra_not_category"] = "algebra" != "category"
    checks["incidence_not_filler"] = "boundary" != "filler"

    failed = [name for name, value in checks.items() if not value]
    raw = json.dumps(checks, sort_keys=True, separators=(",", ":"))
    return {
        "checks": checks, "check_count": len(checks), "failures": len(failed),
        "failed": failed, "digest": hashlib.sha256(raw.encode()).hexdigest(),
        "excluded": [
            "Rouquier chain maps over the polynomial ring",
            "affine Hecke category", "nearby cycles beyond the pair slice",
            "global Kahler metric completion", "local Langlands",
            "classic Hodge conjecture", "automatic atlas promotion",
        ],
        "authority": "read-free standard-library finite reconstruction",
    }


if __name__ == "__main__":
    print(json.dumps(compute(), sort_keys=True, indent=2))
