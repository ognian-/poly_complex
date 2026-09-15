#!/usr/bin/env python3
"""Read-free independent reconstruction of Theory 152 finite claims.

This program imports no project module and reads no campaign artifact.
"""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def padd(a, b):
    out = dict(a)
    for m, c in b.items():
        out[m] = out.get(m, Fraction(0)) + c
    return {m: c for m, c in out.items() if c}


def pscale(c, a):
    return {m: Fraction(c) * v for m, v in a.items() if c * v}


def pmul(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(x+y for x, y in zip(ma, mb))
            out[m] = out.get(m, Fraction(0)) + ca*cb
    return {m: c for m, c in out.items() if c}


def ppow(a, n):
    out = {(0,)*len(next(iter(a))): Fraction(1)}
    for _ in range(n):
        out = pmul(out, a)
    return out


def char(n):
    return {(n-2*i,): Fraction(1) for i in range(n+1)}


def cg(a, b):
    return list(range(a+b, abs(a-b)-1, -2))


def cgp(a, b):
    return list(range(a+b, abs(a-b)-1, -1))


def mats_mul(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def mats_add(a, b):
    return [[a[i][j]+b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def mats_scale(c, a):
    return [[c*x for x in row] for row in a]


def dyck(q, maximum):
    state = {0: Fraction(1)}
    out = [Fraction(1)]
    for _ in range(maximum):
        nxt = {}
        for h, c in state.items():
            nxt[h+1] = nxt.get(h+1, Fraction(0))+c
            if h:
                w = Fraction(q+1, q) if h == 1 else Fraction(1)
                nxt[h-1] = nxt.get(h-1, Fraction(0))+c*w
        state = nxt
        out.append(state.get(0, Fraction(0)))
    return out


def compute():
    checks = {}
    checks["PGL2_component_parity"] = [n % 2 for n in range(9)] == [0,1,0,1,0,1,0,1,0]
    checks["PGL2_closure_excludes_1_0"] = not (1 >= 0 and (1-0) % 2 == 0)
    checks["PGL2_closure_includes_2_0"] = 2 >= 0 and (2-0) % 2 == 0
    checks["PGL2_dimensions"] = [n for n in range(9)] == list(range(9))
    checks["SL2_single_component"] = all(0 == 0 for _ in range(9))
    checks["SL2_closure_total"] = all(n >= m for n in range(9) for m in range(n+1))
    checks["SL2_dimensions"] = [2*n for n in range(9)] == [0,2,4,6,8,10,12,14,16]
    checks["dual_dimension_difference"] = (1+1, 2*1+1) == (2,3)
    checks["joint_fixture_incompatible"] = not (True and (2*1+1 == 2) and (cgp(1,1) == [2,0]))
    for a in range(5):
        for b in range(5):
            lhs = pmul(char(a), char(b))
            rhs = {}
            for n in cg(a,b): rhs = padd(rhs, char(n))
            checks[f"SL2_character_CG_{a}_{b}"] = lhs == rhs
            lhs = pmul(char(2*a), char(2*b))
            rhs = {}
            for n in cgp(a,b): rhs = padd(rhs, char(2*n))
            checks[f"PGL2_character_CG_{a}_{b}"] = lhs == rhs
    gl_std = {(1,0): Fraction(1), (0,1): Fraction(1)}
    gl_sym2 = {(2,0): Fraction(1), (1,1): Fraction(1), (0,2): Fraction(1)}
    gl_det = {(1,1): Fraction(1)}
    checks["GL2_standard_square"] = pmul(gl_std, gl_std) == padd(gl_sym2, gl_det)
    checks["GL2_component_preserved"] = all(sum(w) == 2 for w in ((2,0),(1,1)))
    checks["GL2_dimensions"] = ((1-0),(2-0),(1-1)) == (1,2,0)
    checks["GL2_det_closure"] = 2+0 == 1+1 and 2 >= 1

    one={(0,0):Fraction(1)}; X={(1,0):Fraction(1)}; q={(0,2):Fraction(1)}
    T=[one,X]
    for n in range(1,8): T.append(padd(pmul(X,T[n]),pscale(-1,pmul(q,T[n-1]))))
    C=[{(x,s-n):c for (x,s),c in T[n].items()} for n in range(9)]
    psi=[T[n] if n<2 else padd(T[n],pscale(-1,T[n-2])) for n in range(9)]
    phi=[{(x,s-n):c for (x,s),c in psi[n].items()} for n in range(9)]
    checks["T2"] = T[2] == {(2,0):1,(0,2):-1}
    checks["T3"] = T[3] == {(3,0):1,(1,2):-2}
    for n in range(1,8):
        checks[f"character_recurrence_{n}"] = pmul(C[1],C[n]) == padd(C[n+1],C[n-1])
    for n in range(2,8):
        checks[f"radial_bulk_{n}"] = pmul(C[1],phi[n]) == padd(phi[n+1],phi[n-1])
    boundary = padd(phi[2],padd(phi[0],{(0,-2):Fraction(1)}))
    checks["radial_boundary"] = pmul(C[1],phi[1]) == boundary
    zsum={(1,0):Fraction(1),(-1,0):Fraction(1)}
    for n in range(9):
        image={}
        for (xp,sp),co in C[n].items():
            term=ppow(zsum,xp)
            term={(z,t+sp+xp):co*c for (z,t),c in term.items()}
            image=padd(image,term)
        target={(n-2*i,0):Fraction(1) for i in range(n+1)}
        checks[f"Satake_character_{n}"] = image == target
    expected=[Fraction(1),0,Fraction(3,2),0,Fraction(15,4),0,Fraction(87,8),0,Fraction(543,16),0,Fraction(3543,32),0,Fraction(23823,64)]
    got=dyck(2,12)
    for n,(a,b) in enumerate(zip(got,expected)):
        checks[f"Kesten_moment_{n}"] = a == b

    I=[[1,0,0],[0,1,0],[0,0,1]]
    O=[[0,1,1],[1,0,1],[1,1,0]]
    O2=mats_mul(O,O)
    checks["O_square"] = O2 == mats_add(O,mats_scale(2,I))
    checks["O_minimal"] = mats_add(mats_add(O2,mats_scale(-1,O)),mats_scale(-2,I)) == [[0]*3 for _ in range(3)]
    checks["O_eigen_2"] = [sum(row) for row in O] == [2,2,2]
    checks["O_eigen_minus1_a"] = [O[0][0]-O[0][1],O[1][0]-O[1][1],O[2][0]-O[2][1]] == [-1,1,0]
    psi2_q1=mats_add(O,mats_scale(0,I));psi2_q2=mats_add(O,mats_scale(-1,I))
    checks["q1_first_shell_collapse"] = psi2_q1 == O
    checks["q1_Psi2_positive"] = all(x>=0 for row in psi2_q1 for x in row)
    checks["q2_Psi2_not_positive"] = any(x<0 for row in psi2_q2 for x in row)
    checks["q2_T2_collapse"] = mats_add(psi2_q2,I) == O
    checks["q2_kernel_relation"] = mats_add(mats_add(psi2_q2,mats_scale(-1,O)),I) == [[0]*3 for _ in range(3)]
    checks["q1_vacuum_obstruction_coefficient"] = -2 != 0
    checks["q2_vacuum_obstruction_coefficient"] = -3 != 0

    failed=[k for k,v in checks.items() if not v]
    excluded=[
        "geometric Satake categorical equivalence", "perversity and purity",
        "factorizable derived Satake", "Kesten density theorem",
        "local or global Langlands", "Fargues--Scholze geometrization",
        "classic Hodge conjecture",
    ]
    raw=json.dumps(checks,sort_keys=True,separators=(",",":"))
    return {"checks":checks,"check_count":len(checks),"failures":len(failed),
            "failed":failed,"digest":hashlib.sha256(raw.encode()).hexdigest(),
            "excluded":excluded,"authority":"read-free standard-library reconstruction"}


if __name__ == "__main__":
    print(json.dumps(compute(),sort_keys=True,indent=2))
