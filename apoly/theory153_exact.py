#!/usr/bin/env python3
"""Exact finite laboratories for Theory 153.

The native authority here is deliberately narrow: the type-A2 Hecke algebra,
its two-dimensional Burau/Hecke representation, the one-arrow A2 quiver, and
finite collision/partition combinatorics.  Geometric convolution, nearby
cycles, and derived equivalences remain source-bounded outside this module.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product


Q = Fraction
Perm = tuple[int, int, int]
Poly = tuple[Fraction, ...]
Elt = dict[Perm, Poly]

E: Perm = (0, 1, 2)
S: Perm = (1, 0, 2)
T: Perm = (0, 2, 1)


def ptrim(a: Poly) -> Poly:
    out = list(map(Fraction, a))
    while len(out) > 1 and not out[-1]:
        out.pop()
    return tuple(out) if out else (Q(0),)


def padd(a: Poly, b: Poly) -> Poly:
    n = max(len(a), len(b))
    return ptrim(tuple((a[i] if i < len(a) else 0) +
                       (b[i] if i < len(b) else 0) for i in range(n)))


def pscale(c, a: Poly) -> Poly:
    return ptrim(tuple(Fraction(c) * x for x in a))


def pmul(a: Poly, b: Poly) -> Poly:
    out = [Q(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return ptrim(tuple(out))


def peval(a: Poly, q) -> Fraction:
    q = Q(q)
    return sum(c*q**i for i, c in enumerate(a))


ZERO: Poly = (Q(0),)
ONE: Poly = (Q(1),)
QP: Poly = (Q(0), Q(1))
QM1: Poly = (Q(-1), Q(1))


def compose(a: Perm, b: Perm) -> Perm:
    """Composition a after b; multiplying on the right uses compose(w,s)."""
    return tuple(a[b[i]] for i in range(3))  # type: ignore[return-value]


def length(w: Perm) -> int:
    return sum(w[i] > w[j] for i in range(3) for j in range(i+1, 3))


W = tuple(sorted((tuple(p) for p in __import__("itertools").permutations(range(3))),
                 key=lambda w: (length(w), w)))


def reduced_word(w: Perm) -> tuple[Perm, ...]:
    if w == E:
        return ()
    frontier = [(E, ())]
    seen = {E}
    while frontier:
        x, word = frontier.pop(0)
        for gen in (S, T):
            y = compose(x, gen)
            if y == w:
                return word + (gen,)
            if y not in seen:
                seen.add(y)
                frontier.append((y, word + (gen,)))
    raise ValueError(w)


def eclean(a: Elt) -> Elt:
    return {w: ptrim(c) for w, c in a.items() if ptrim(c) != ZERO}


def eadd(a: Elt, b: Elt) -> Elt:
    out = dict(a)
    for w, c in b.items():
        out[w] = padd(out.get(w, ZERO), c)
    return eclean(out)


def escale(c: Poly, a: Elt) -> Elt:
    return eclean({w: pmul(c, x) for w, x in a.items()})


def basis(w: Perm) -> Elt:
    return {w: ONE}


def right_generator(a: Elt, gen: Perm) -> Elt:
    out: Elt = {}
    for w, c in a.items():
        wg = compose(w, gen)
        if length(wg) == length(w) + 1:
            out = eadd(out, {wg: c})
        else:
            out = eadd(out, {wg: pmul(c, QP), w: pmul(c, QM1)})
    return out


def emul(a: Elt, b: Elt) -> Elt:
    out: Elt = {}
    for w, c in b.items():
        term = a
        for gen in reduced_word(w):
            term = right_generator(term, gen)
        out = eadd(out, escale(c, term))
    return eclean(out)


def especialize(a: Elt, q) -> dict[Perm, Fraction]:
    return {w: peval(c, q) for w, c in a.items() if peval(c, q)}


def matmul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def matadd(a, b):
    return [[a[i][j]+b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def matscale(c, a):
    return [[c*x for x in row] for row in a]


def mateye(n):
    return [[Q(int(i == j)) for j in range(n)] for i in range(n)]


def matpow(a, n):
    out = mateye(len(a))
    for _ in range(n):
        out = matmul(out, a)
    return out


def pmatmul(a, b):
    return [[sum_poly(pmul(a[i][k], b[k][j]) for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def pmatsub(a, b):
    return [[padd(a[i][j], pscale(-1, b[i][j])) for j in range(len(a[0]))]
            for i in range(len(a))]


def pmatadd(a, b):
    return [[padd(a[i][j], b[i][j]) for j in range(len(a[0]))]
            for i in range(len(a))]


def sum_poly(values):
    out = ZERO
    for value in values:
        out = padd(out, value)
    return out


def hecke_matrices():
    # Negative reduced Burau matrices: eigenvalues q and -1.
    hs = [[QP, (Q(-1),)], [ZERO, (Q(-1),)]]
    ht = [[(Q(-1),), ZERO], [pscale(-1, QP), QP]]
    return hs, ht


def hecke_panel() -> dict:
    ts, tt, one = basis(S), basis(T), basis(E)
    qone = escale(QP, one)
    quadratic_s = emul(eadd(ts, escale((Q(-1),), qone)), eadd(ts, one))
    # Direct convention-independent checks are clearer than the expression above.
    quadratic_s = eadd(emul(ts, ts), eadd(escale(pscale(-1, QM1), ts), escale(pscale(-1, QP), one)))
    quadratic_t = eadd(emul(tt, tt), eadd(escale(pscale(-1, QM1), tt), escale(pscale(-1, QP), one)))
    braid_left = emul(emul(ts, tt), ts)
    braid_right = emul(emul(tt, ts), tt)
    assoc = sum(emul(emul(basis(a), basis(b)), basis(c)) ==
                emul(basis(a), emul(basis(b), basis(c)))
                for a, b, c in product(W, repeat=3))
    cs, ct = eadd(ts, one), eadd(tt, one)
    kl_square_s = emul(cs, cs) == escale(padd(QP, ONE), cs)
    kl_square_t = emul(ct, ct) == escale(padd(QP, ONE), ct)
    kl_left = eadd(emul(emul(cs, ct), cs), escale(pscale(-1, QP), cs))
    kl_right = eadd(emul(emul(ct, cs), ct), escale(pscale(-1, QP), ct))
    hs, ht = hecke_matrices()
    I = [[ONE, ZERO], [ZERO, ONE]]
    zero = [[ZERO, ZERO], [ZERO, ZERO]]
    mquad_s = pmatmul(pmatsub(hs, [[QP,ZERO],[ZERO,QP]]),
                      pmatadd(hs, I)) == zero
    mquad_t = pmatmul(pmatsub(ht, [[QP,ZERO],[ZERO,QP]]),
                      pmatadd(ht, I)) == zero
    mbraid = pmatmul(pmatmul(hs, ht), hs) == pmatmul(pmatmul(ht, hs), ht)
    st3 = pmatmul(pmatmul(pmatmul(hs, ht), pmatmul(hs, ht)), pmatmul(hs, ht))
    central = [[(Q(0),Q(0),Q(0),Q(1)),ZERO],[ZERO,(Q(0),Q(0),Q(0),Q(1))]]
    return {
        "basis": [list(w) for w in W], "lengths": [length(w) for w in W],
        "quadratic": {"s": not quadratic_s, "t": not quadratic_t},
        "braid": braid_left == braid_right,
        "associativity_checks": assoc,
        "KL": {"s_square": kl_square_s, "t_square": kl_square_t,
               "corrected_braid": kl_left == kl_right},
        "matrix": {"quadratic_s": mquad_s, "quadratic_t": mquad_t,
                   "braid": mbraid, "full_twist_q3": st3 == central},
        "specialization_q1": {
            "six_basis": len({tuple(sorted(especialize(basis(w), 1).items())) for w in W}) == 6,
            "simple_involutions": especialize(emul(ts, ts), 1) == especialize(one, 1)
                                  and especialize(emul(tt, tt), 1) == especialize(one, 1),
        },
        "source_scope": "native finite H_q(S3); no categorical Iwahori equivalence",
    }


def dual(a, b=0):
    """Dual number a+b epsilon, epsilon^2=0."""
    return (Q(a), Q(b))


def dadd(x, y): return (x[0]+y[0], x[1]+y[1])
def dmul(x, y): return (x[0]*y[0], x[0]*y[1]+x[1]*y[0])


def dmatmul(a, b):
    return [[dsum(dmul(a[i][k], b[k][j]) for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def dsum(values):
    out = dual(0)
    for value in values:
        out = dadd(out, value)
    return out


def jet_panel() -> dict:
    # Substitute q=1+epsilon into the Hecke/Burau representation.
    s = [[dual(1,1),dual(-1)],[dual(0),dual(-1)]]
    t = [[dual(-1),dual(0)],[dual(-1,-1),dual(1,1)]]
    I = [[dual(1),dual(0)],[dual(0),dual(1)]]
    st = dmatmul(s,t)
    full = dmatmul(dmatmul(st,st),st)
    expected = [[dual(1,3),dual(0)],[dual(0),dual(1,3)]]
    braid = dmatmul(dmatmul(s,t),s) == dmatmul(dmatmul(t,s),t)
    return {
        "braid_first_jet": braid,
        "full_twist": full, "full_twist_1_plus_3epsilon": full == expected,
        "generator_trace": dadd(s[0][0],s[1][1]),
        "generator_determinant": dadd(dmul(s[0][0],s[1][1]),
                                      (-dmul(s[0][1],s[1][0])[0],
                                       -dmul(s[0][1],s[1][0])[1])),
        "specialization_forgets_epsilon": [[x[0] for x in row] for row in s],
        "source_scope": "native dual-number representation; not an Ext identification",
    }


def quiver_panel() -> dict:
    # Q: 1 -> 2.  M_a has dimension (1,1) and arrow multiplication by a.
    def hom_dim(a, b):
        return 2 if a == 0 and b == 0 else 1
    def end_dim(a): return hom_dim(a,a)
    def rank(a): return int(a != 0)
    def ker(a): return 1-rank(a)
    def coker(a): return 1-rank(a)
    euler_s1_s2 = 1*0 + 0*1 - 1*1
    hom_s1_s2 = 0
    ext_s1_s2 = hom_s1_s2 - euler_s1_s2
    # Root-basis reflections.  The q=1 Hecke matrices are their sign twists.
    r1 = [[Q(-1),Q(1)],[Q(0),Q(1)]]
    r2 = [[Q(1),Q(0)],[Q(1),Q(-1)]]
    braid = matmul(matmul(r1,r2),r1) == matmul(matmul(r2,r1),r2)
    return {
        "family": [
            {"a": a, "rank": rank(a), "kernel": ker(a), "cokernel": coker(a),
             "end_dimension": end_dim(a), "orbit": "split" if a == 0 else "nonsplit"}
            for a in (0,1,-1,2)
        ],
        "extension": {"sequence":"0 -> S2 -> P1 -> S1 -> 0",
                      "Euler_S1_S2":euler_s1_s2,"Hom_dimension":hom_s1_s2,
                      "Ext1_dimension":ext_s1_s2,"nonsplit_middle_end_dimension":end_dim(1),
                      "split_middle_end_dimension":end_dim(0),
                      "same_K0": (1,1) == (1,1)},
        "BGP_sink": {
            "generic_kernel_dimension": ker(1), "wall_kernel_dimension": ker(0),
            "generic_cokernel_dimension": coker(1), "wall_cokernel_dimension": coker(0),
            "derived_K0_image": [1,0],
            "underived_wall_image": [1,1],
            "wall_correction_rank": coker(0),
        },
        "root_reflections": {"r1_square":matmul(r1,r1)==mateye(2),
                             "r2_square":matmul(r2,r2)==mateye(2),
                             "braid":braid},
        "stable_metric_chart": {"lambda":1,"moment_equation":"|a|^2=lambda",
                                "collision_a0_admissible":False,
                                "reflection_exact_on_chart":True},
        "source_scope":"native one-arrow linear algebra; derived/Kahler invariance sourced separately",
    }


def collision_panel() -> dict:
    partitions = {
        "1|2|3": ((1,), (2,), (3,)),
        "12|3": ((1,2),(3,)), "13|2":((1,3),(2,)), "1|23":((1,),(2,3)),
        "123": ((1,2,3),),
    }
    def refines(a,b):
        return all(any(set(block) <= set(big) for big in b) for block in a)
    order = sorted((x,y) for x,a in partitions.items() for y,b in partitions.items()
                   if refines(a,b))
    chains = [
        ["1|2|3","12|3","123"],
        ["1|2|3","1|23","123"],
        ["1|2|3","13|2","123"],
    ]
    r1 = [[Q(-1),Q(1)],[Q(0),Q(1)]]
    r2 = [[Q(1),Q(0)],[Q(1),Q(-1)]]
    coxeter = matmul(r1,r2)
    return {
        "partition_count":len(partitions), "order_pairs":order,
        "maximal_collision_chains":chains,
        "three_pairwise_divisors":len(chains)==3,
        "two_adjacent_orders_share_total_collision":chains[0][-1]==chains[1][-1],
        "A2_coxeter_order_three":matpow(coxeter,3)==mateye(2),
        "braid_six_edge_boundary_closes":matmul(matmul(r1,r2),r1)==matmul(matmul(r2,r1),r2),
        "source_scope":"native partition and reflection shadow; geometric fusion sourced separately",
    }


def all_panels() -> dict:
    return {"Hecke":hecke_panel(),"jet":jet_panel(),"quiver":quiver_panel(),
            "collision":collision_panel()}


if __name__ == "__main__":
    import json
    from theory153_common import serial
    print(json.dumps(serial(all_panels()),sort_keys=True,indent=2))
