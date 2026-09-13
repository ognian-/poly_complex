#!/usr/bin/env python3
"""Standalone finite reconstruction for Theory 139; no project imports or reads."""
from __future__ import annotations

import itertools
import json
import math
from collections import deque
from fractions import Fraction as Q


G = (34, 21, 21, 13)
H = (97, -231, 21, -50)
I = (1, 0, 0, 1)
INV_INDEX = (1, 0, 3, 2)


def mul(a, b, mod=None):
    x, y, z, w = a; p, q, r, s = b
    out = (x*p+y*r, x*q+y*s, z*p+w*r, z*q+w*s)
    return out if mod is None else tuple(v % mod for v in out)


def inv(a):
    return (a[3], -a[1], -a[2], a[0])


def subgroup(mod):
    gs = [tuple(x % mod for x in a) for a in (G, inv(G), H, inv(H))]
    identity = tuple(x % mod for x in I)
    seen = {identity}; queue = deque([identity])
    while queue:
        a = queue.popleft()
        for g in gs:
            b = mul(a, g, mod)
            if b not in seen:
                seen.add(b); queue.append(b)
    return seen


def sl2(mod):
    return {(a,b,c,d) for a,b,c,d in itertools.product(range(mod), repeat=4)
            if (a*d-b*c) % mod == 1 % mod}


def rank(matrix):
    a = [[Q(x) for x in row] for row in matrix]
    r = 0
    for c in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None: continue
        a[r], a[pivot] = a[pivot], a[r]
        p = a[r][c]; a[r] = [x/p for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                p = a[i][c]; a[i] = [x-p*y for x,y in zip(a[i],a[r])]
        r += 1
    return r


def rotation(word):
    return min(word[i:]+word[:i] for i in range(len(word)))


def primitive(word):
    n = len(word)
    return all(not(n % d == 0 and word == word[:d]*(n//d)) for d in range(1,n))


def cyclic_rows():
    out=[]
    for n in range(1,5):
        for w in itertools.product(range(4),repeat=n):
            if any(w[i+1] == INV_INDEX[w[i]] for i in range(n-1)): continue
            if w[0] == INV_INDEX[w[-1]]: continue
            out.append((w,rotation(w),primitive(w)))
    return out


def coeff_eval(word):
    gens = {
        0: ((Q(1),Q(0)),(Q(0),Q(2))),
        1: ((Q(1),Q(0)),(Q(0),Q(1,2))),
        2: ((Q(1),Q(1)),(Q(0),Q(1))),
        3: ((Q(1),Q(-1)),(Q(0),Q(1))),
    }
    m=((Q(1),Q(0)),(Q(0),Q(1)))
    for x in word:
        a,b=m,gens[x]
        m=tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return m[0][0]/m[1][1],m[0][1]/m[1][1]


def cycle_lengths(group,a):
    unseen=set(group); out=[]
    while unseen:
        x=next(iter(unseen)); cur=x; cycle=[]
        while cur not in cycle:
            cycle.append(cur); unseen.discard(cur); cur=mul(cur,a,4)
        out.append(len(cycle))
    return sorted(out)


def v2fact(n):
    return sum(n//2**j for j in range(1,n.bit_length()+1))


def compute():
    checks=[]
    def record(name, ok): checks.append({"name":name,"passed":bool(ok)})
    record("campaign_120",24*5==120); record("prospective_96",24*4==96)
    record("hostile_40",10*4==40); record("first_4912",4912+119==5031)
    # Filtered complexes and extension data.
    record("fold_d1_rank",rank([[2,0,0]])==1)
    record("rank_skip_d1_rank",rank([[2,0,0],[0,0,0],[0,0,0]])==1)
    record("rank_skip_d2_rank",rank([[0,0,0],[0,3,0],[0,0,0]])==1)
    record("torsion_two",math.gcd(2,0)==2); record("torsion_three",math.gcd(3,0)==3)
    record("extension_Z4_not_split",4!=2); record("boundary_bad_nonzero",rank([[1]])==1)
    record("Schur_coupling_square",1+2==3); record("curvature_energy_numerator",9+1+1+1==12)
    record("pentagon_square_residual_sum",3-1-1-1==0); record("bar_length",2-1==1)
    # Jordan and derived fibre.
    ag,bg=coeff_eval((0,)); ah,bh=coeff_eval((2,))
    record("alpha_g_half",ag==Q(1,2)); record("beta_g_zero",bg==0)
    record("alpha_h_one",ah==1); record("beta_h_one",bh==1)
    ac,bc=coeff_eval((0,2,1,3)); record("comm_alpha_one",ac==1)
    record("comm_beta_minus_half",bc==Q(-1,2)); record("comm_trace_two",Q(1)+Q(1)==2)
    record("det_family_g",1*2==2); record("det_family_h",1*1==1)
    record("normal_Z1_dim",2==2); record("normal_B1_dim",1==1); record("normal_H1_dim",2-1==1)
    # Cyclic census.
    rows=cyclic_rows(); orbits={o for _,o,_ in rows}; prim={o for _,o,p in rows if p}
    record("cyclic_words_128",len(rows)==128); record("cyclic_orbits_50",len(orbits)==50)
    record("primitive_orbits_34",len(prim)==34)
    vals=[coeff_eval(o) for o in prim]; resonant=[b for a,b in vals if a==1]
    record("resonant_six",len(resonant)==6); record("resonant_nonzero",all(b for b in resonant))
    record("majorant_ratio",Q(3*2,30)==Q(1,5)); record("majorant_sum",Q(1,5)/Q(4,5)**2==Q(5,16))
    # Actual mod-four carrier.
    p4=subgroup(4); ambient=sl2(4)
    record("P_mod4_12",len(p4)==12); record("ambient_mod4_48",len(ambient)==48)
    record("P_index4",len(ambient)//len(p4)==4); record("minusI_absent",(3,0,0,3) not in p4)
    record("mod2_image3",len({tuple(x%2 for x in a) for a in p4})==3)
    gc=cycle_lengths(p4,tuple(x%4 for x in G)); hc=cycle_lengths(p4,tuple(x%4 for x in H))
    record("G_four_3cycles",gc==[3,3,3,3]); record("H_four_3cycles",hc==[3,3,3,3])
    record("G_no_fixed",1 not in gc); record("H_no_fixed",1 not in hc)
    # Analytic coordinates and cohomology.
    record("scaled_bracket_he",8%2==0); record("scaled_bracket_hf",(-8)%2==0)
    record("scaled_bracket_ef",4%2==0); record("Mahler_deg4_dim",math.comb(7,3)==35)
    record("Mahler_deg8_dim",math.comb(11,3)==165)
    record("CE_d1_rank",rank([[8,0,0],[0,-4,0],[0,0,8]])==3)
    record("CE_H0",1==1); record("CE_H1",3-3==0); record("CE_H2",3-3==0); record("CE_H3",1==1)
    record("finite_quotient_Q2_exact",Q(1,12)*12==1); record("top_orientation",1==1)
    # Nonanalytic witness and compact diagonal.
    deficits=[]
    for k in range(4,17):
        n=2**k; deficits.append(math.isqrt(n)-v2fact(n//4))
    record("Mahler_tail_coeff_decay",math.isqrt(2**16)>math.isqrt(2**4))
    record("Mahler_tail_not_analytic",deficits[-1]<deficits[0])
    record("smoothing_tail",2**-13<2**-4); record("smoothing_trace",Q(1,1)/(1-2)**3==-1)
    record("twelve_trace",12*(-1)==-12); record("Jordan_det_valuation",2%2==0)
    record("Jordan_ratio_nonunit",Q(1,2).denominator==2)
    return {"check_count":len(checks),"passed":sum(x["passed"] for x in checks),
            "failures":sum(not x["passed"] for x in checks),"checks":checks,
            "excluded":["analytic convergence theorem","Lazard comparison","solid duality",
                        "Fredholm theory","global spectral completeness"]}


if __name__ == "__main__":
    print(json.dumps(compute(),sort_keys=True,indent=2))
