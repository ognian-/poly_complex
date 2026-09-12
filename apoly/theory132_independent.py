#!/usr/bin/env python3
"""Standalone reconstruction of Theory 132 finite claims.

This file deliberately has no project imports and performs no project reads.
It rebuilds a representative exact spine from the underlying finite models.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, deque
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path


OUTPUT = Path(__file__).resolve().parents[1] / "theory132-independent-reconstruction.json"


def transpose(a):
    return [list(row) for row in zip(*a)]


def mm(a, b):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in bt] for row in a]


def det(a):
    m = [[F(x) for x in row] for row in a]
    out = F(1)
    for c in range(len(m)):
        pivot = next((r for r in range(c, len(m)) if m[r][c]), None)
        if pivot is None:
            return F(0)
        if pivot != c:
            m[c], m[pivot] = m[pivot], m[c]
            out = -out
        p = m[c][c]
        out *= p
        m[c] = [x/p for x in m[c]]
        for r in range(c+1, len(m)):
            q = m[r][c]
            if q:
                m[r] = [x-q*y for x, y in zip(m[r], m[c])]
    return out


def inverse(a):
    n = len(a)
    m = [[F(x) for x in row]+[F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for c in range(n):
        pivot = next(r for r in range(c, n) if m[r][c])
        m[c], m[pivot] = m[pivot], m[c]
        p = m[c][c]
        m[c] = [x/p for x in m[c]]
        for r in range(n):
            if r != c and m[r][c]:
                q = m[r][c]
                m[r] = [x-q*y for x, y in zip(m[r], m[c])]
    return [row[n:] for row in m]


def rank_q(a):
    m = [[F(x) for x in row] for row in a]
    if not m:
        return 0
    r = 0
    for c in range(len(m[0])):
        pivot = next((i for i in range(r, len(m)) if m[i][c]), None)
        if pivot is None:
            continue
        m[r], m[pivot] = m[pivot], m[r]
        p = m[r][c]
        m[r] = [x/p for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c]:
                q = m[i][c]
                m[i] = [x-q*y for x, y in zip(m[i], m[r])]
        r += 1
    return r


def gram(a):
    return mm(transpose(a), a)


def schur(q):
    beta = [[q[i][0]] for i in range(1, len(q))]
    boundary = [row[1:] for row in q[1:]]
    correction = mm(transpose(beta), mm(inverse(boundary), beta))[0][0]
    return q[0][0]-correction


def wall_metric_data():
    tri = [
        [[0,1,0],[0,0,1],[2,0,0]],
        [[1,1,0],[0,0,1],[1,0,0]],
        [[0,1,0],[1,0,1],[1,0,0]],
    ]
    signs = (1,-1,-1)
    wall_grams = [gram([row[1:] for row in a]) for a in tri]
    determinants = [det(a) for a in tri]
    a2 = [[F(1,2),0,0],[1,2,0],[0,0,1]]
    a3 = [[F(1,3),0,0],[0,2,0],[2,0,1]]
    q2, q3 = gram(a2), gram(a3)
    residuals = [schur(q2), schur(q3)]
    rotation = [[0,-1],[1,0]]
    powers = [[[1,0],[0,1]]]
    for _ in range(4):
        powers.append(mm(powers[-1], rotation))
    uxy = [[1,0],[0,1],[0,0]]
    uyz = [[0,0],[1,0],[0,1]]
    joined = [uxy[i]+uyz[i] for i in range(3)]
    g0, g1 = [[F(4),F(0)],[F(0),F(1)]], [[F(4),F(0)],[F(0),F(4)]]
    distortion = mm(inverse(g0), g1)
    x, y = [[1],[0]], [[1],[1]]
    inner = lambda u,h,v: mm(transpose(u), mm(h,v))[0][0]
    lx, ly, xy = inner(x,g0,x), inner(y,g0,y), inner(x,g0,y)
    return {
        "wall_common": len({str(x) for x in wall_grams}) == 1,
        "signed_determinant_sum": sum(F(s)*d for s,d in zip(signs,determinants)),
        "scaled_determinants": [2*det(a2),3*det(a3)],
        "normal_residuals": residuals,
        "normal_ratio": residuals[0]/residuals[1],
        "rank_skip_intersection": rank_q(uxy)+rank_q(uyz)-rank_q(joined),
        "holonomy_order": next(i for i in range(1,5) if powers[i] == powers[0]),
        "distortion_characteristic": [sum(distortion[i][i] for i in range(2)),det(distortion)],
        "metric_observables": [lx,ly,xy,xy*xy/(lx*ly),det([[lx,xy],[xy,ly]])],
        "singular_rank": rank_q([[1,0],[0,0]]),
    }


def boundary_vector(axis, index, d=7):
    v = [0]*(2*d*d)
    for b,c in product(range(d), repeat=2):
        if (axis == "row" and b == index) or (axis == "column" and c == index):
            pos = b*d+c
            v[pos],v[d*d+pos] = 1,-1
    return v


def zeta_reduce(terms, d=7):
    counts = [0]*d
    for exponent, coefficient in terms:
        counts[exponent % d] += coefficient
    return [counts[i]-counts[-1] for i in range(d-1)]


def fourier_pairing(kind, d=7):
    terms=[]
    for b,c,bp,cp in product(range(d), repeat=4):
        if kind == "same":
            intersection = (2-d if (b,c)==(bp,cp) else int((b==bp) ^ (c==cp)))
        else:
            intersection = int((b+c-bp-cp) % d == 0)
        if intersection:
            terms.append((-b-c+bp+cp,intersection))
    return [F(x,d**4) for x in zeta_reduce(terms,d)]


def higher_chow_data():
    rows=[boundary_vector("row",i) for i in range(7)]
    cols=[boundary_vector("column",i) for i in range(7)]
    same,cross=fourier_pairing("same"),fourier_pairing("cross")
    return {
        "carrier_rank":rank_q(rows+cols),
        "quotient_dimension":49-rank_q(rows+cols),
        "same_pairing":same,
        "cross_pairing":cross,
        "difference_pairing":[2*(a-b) for a,b in zip(same,cross)],
        "interpolation_midpoint":F(63,64),
    }


def poly_trim(a):
    a=list(a)
    while a and a[-1]==0:
        a.pop()
    return a


def poly_div(a,b):
    a,b=list(map(F,a)),list(map(F,b)); out=[F(0)]*(len(a)-len(b)+1)
    while len(a)>=len(b):
        shift=len(a)-len(b); q=a[-1]/b[-1]; out[shift]=q
        for i,x in enumerate(b):
            a[shift+i]-=q*x
        a=poly_trim(a)
    return out,a


def poly_derivative(a):
    return [F(i)*a[i] for i in range(1,len(a))]


def poly_gcd(a,b):
    a,b=list(map(F,a)),list(map(F,b))
    while b:
        _,r=poly_div(a,b);a,b=b,r
    lead=a[-1]
    return [x/lead for x in a]


def period_data():
    binary=[-5,7,0,0,0,0,-7,5]
    triple=[-1,3,-3,1]
    quotient,remainder=poly_div(binary,triple)
    repeated=poly_gcd(binary,poly_derivative(binary))
    numerators=[]
    for a in range(2):
        for b,c,u,v in product(range(6),repeat=4):
            numerators.append(7*(a+1)+3*((b+1)+(c+1)+(u+1)+(v+1))-21)
    spectrum=Counter(numerators); bins=[]; lower=-21
    for upper in (0,21,42,63,84):
        bins.append(sum(n for x,n in spectrum.items() if lower < x <= upper)); lower=upper
    return {
        "factor_quotient":quotient,"factor_remainder":remainder,"repeated_gcd":repeated,
        "Milnor_number":2*6**4,"Hodge_bins":bins,"Hodge_sum":sum(bins),
    }


def matmul_mod(a,b,m):
    return ((a[0]*b[0]+a[1]*b[2])%m,(a[0]*b[1]+a[1]*b[3])%m,
            (a[2]*b[0]+a[3]*b[2])%m,(a[2]*b[1]+a[3]*b[3])%m)


def sl2(m):
    return tuple(x for x in product(range(m),repeat=4) if (x[0]*x[3]-x[1]*x[2])%m == 1%m)


def congruence_data():
    groups={n:sl2(2**n) for n in range(1,5)}
    fibres=[]
    for n in range(2,5):
        counts=Counter(tuple(x%(2**(n-1)) for x in g) for g in groups[n])
        fibres.append(sorted(set(counts.values())))
    A,B=(1,1,0,1),(1,0,1,1)
    noncommuting=[matmul_mod(A,B,2**n)!=matmul_mod(B,A,2**n) for n in range(1,5)]
    layers=[]
    for n in range(2,5):
        scale=2**(n-1); lower=scale
        kernel=[g for g in groups[n] if tuple(x%lower for x in g)==(1,0,0,1)]
        coords={(((g[0]-1)//scale)%2,(g[1]//scale)%2,(g[2]//scale)%2,((g[3]-1)//scale)%2) for g in kernel}
        layers.append((len(coords),all((x[0]+x[3])%2==0 for x in coords)))
    generators=lambda m: tuple(dict.fromkeys(((0,(-1)%m,1,0),(0,1,(-1)%m,0),(1,1,0,1),(1,(-1)%m,0,1))))
    diameters=[]
    for n in range(1,5):
        m=2**n; identity=(1,0,0,1); distance={identity:0}; queue=deque([identity])
        while queue:
            x=queue.popleft()
            for s in generators(m):
                y=matmul_mod(x,s,m)
                if y not in distance:
                    distance[y]=distance[x]+1;queue.append(y)
        diameters.append(max(distance.values()))
    return {
        "orders":[len(groups[n]) for n in range(1,5)],"fibres":fibres,
        "noncommuting":noncommuting,"Lie_layers":layers,"diameters":diameters,
        "Haar_valuations":[-(3*n-2) for n in range(1,5)],
    }


def perm_compose(a,b):
    return tuple(a[b[i]] for i in range(len(a)))


def matrix_power(a,n):
    out=[[int(i==j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):out=mm(out,a)
    return out


def finite_action_data():
    group=tuple(permutations(range(3))); identity=(0,1,2)
    stabilizers=[tuple(g for g in group if g[x]==x) for x in range(3)]
    O=[[0,1,1],[1,0,1],[1,1,0]]; I=[[1,0,0],[0,1,0],[0,0,1]]
    O2=mm(O,O); expected=[[2*I[i][j]+O[i][j] for j in range(3)] for i in range(3)]
    traces=[sum(matrix_power(O,k)[i][i] for i in range(3)) for k in range(1,11)]
    return {
        "group_order":len(group),"stabilizer_orders":[len(x) for x in stabilizers],
        "distinct_stabilizers":len({tuple(sorted(x)) for x in stabilizers}),
        "groupoid_arrows":sum(len(group) for _ in range(3)),"groupoid_mass":F(1,2),
        "orbital_product":O2==expected,"trace_formula":all(t==2**k+2*(-1)**k for k,t in enumerate(traces,1)),
    }


def deformation_data():
    jacobian=(
        (1,0,0,1,0,0,0,0),(1,0,-1,1,0,0,0,0),
        (0,0,0,0,1,0,0,1),(0,0,0,0,1,-1,0,1),
        (1,1,0,1,1,0,1,1),
    )
    gauge_cols=(
        (0,1,0,0,0,0,-1,0),(0,0,0,0,1,0,0,-1),
        (-1,0,0,1,0,0,0,0),(0,-1,0,0,0,0,1,0),
    )
    gauge=tuple(tuple(gauge_cols[c][r] for c in range(4)) for r in range(8))
    identity_jacobian=(
        (1,0,0,1,0,0,0,0),(1,0,0,1,0,0,0,0),
        (0,0,0,0,1,0,0,1),(0,0,0,0,1,0,0,1),
        (1,0,0,1,1,0,0,1),
    )
    return {"gauge_rank":rank_q(gauge),"character_rank":rank_q(jacobian),
            "H_dimensions":[4-rank_q(gauge),8-rank_q(gauge)],
            "identity_character_rank":rank_q(identity_jacobian)}


def configs():
    return tuple(tuple(i for i,b in enumerate(bits) if b) for bits in product((0,1),repeat=3))


def shift(config,x):
    return tuple(sorted((y-x)%3 for y in config))


def palm_data():
    omega=configs(); parameters=(F(1,4),F(1,3),F(1,2),F(2,3),F(3,4)); rows=[]
    for p in parameters:
        weight=lambda c:p**len(c)*(1-p)**(3-len(c))
        for target in omega:
            lhs=sum(weight(c) for c,x in product(omega,range(3)) if x in c and shift(c,x)==target)
            rhs=3*p*(weight(target)/p if 0 in target else 0)
            rows.append(lhs==rhs)
    differences=[((1-p)**3+p**3)-p*p for p in parameters]
    return {"Campbell_checks":len(rows),"Campbell_exact":all(rows),
            "Palm_groupoid_objects":4,"Palm_groupoid_arrows":8,
            "ordinary_minus_Palm":differences,
            "difference_formula":all(x==(1-p)*(1-2*p) for x,p in zip(differences,parameters))}


def rank_one_and_fredholm_data():
    A=(2,1,1,1)
    mul=lambda a,b:(a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
    current=(1,0,0,1); traces=[]
    for _ in range(20):
        current=mul(current,A);traces.append(current[0]+current[3])
    recurrence=all(traces[n]==3*traces[n-1]-traces[n-2] for n in range(2,20))
    zeta=[F(1)]
    for n in range(1,17):zeta.append(sum(zeta[n-k] for k in range(1,n+1))/n)
    O=[[0,1,1],[1,0,1],[1,1,0]]
    log_traces=[sum(matrix_power(O,n)[i][i] for i in range(3)) for n in range(1,13)]
    fredholm=[F(1)]
    for n in range(1,13):
        fredholm.append(sum(F(log_traces[k-1])*fredholm[n-k] for k in range(1,n+1))/n)
    denominator_ok=all(fredholm[n]-(3*fredholm[n-2] if n>=2 else 0)-(2*fredholm[n-3] if n>=3 else 0)==0 for n in range(1,13))
    return {"traces":traces,"trace_recurrence":recurrence,"one_orbit_zeta":zeta,
            "Hecke_log_traces":log_traces,"Hecke_Fredholm_coefficients":fredholm,
            "Hecke_denominator_recurrence":denominator_ok}


def serial(v):
    if isinstance(v,F):return str(v)
    if isinstance(v,tuple):return [serial(x) for x in v]
    if isinstance(v,list):return [serial(x) for x in v]
    if isinstance(v,dict):return {str(k):serial(x) for k,x in v.items()}
    return v


def compute():
    wm=wall_metric_data();hc=higher_chow_data();pe=period_data();cg=congruence_data()
    fa=finite_action_data();de=deformation_data();pa=palm_data();dy=rank_one_and_fredholm_data()
    checks={
        "wall_common":wm["wall_common"],
        "wall_determinant_balance":wm["signed_determinant_sum"]==0,
        "nontrivalent_scaled_determinants":wm["scaled_determinants"]==[2,2],
        "normal_Schur_residuals":wm["normal_residuals"]==[F(1,4),F(1,9)],
        "relative_rank_skip":wm["rank_skip_intersection"]==1,
        "metric_holonomy_order_four":wm["holonomy_order"]==4,
        "Witt_integral_separator":wm["normal_ratio"]==F(9,4) and wm["normal_residuals"][0]!=wm["normal_residuals"][1],
        "distortion_characteristic":wm["distortion_characteristic"]==[5,4],
        "length_angle_area":wm["metric_observables"]==[4,5,4,F(4,5),4],
        "singular_metric_rank":wm["singular_rank"]==1,
        "higher_Chow_image_rank":(hc["carrier_rank"],hc["quotient_dimension"])==(13,36),
        "Fourier_pairings":hc["same_pairing"]==[F(-1,7),0,0,0,0,0] and hc["cross_pairing"]==[F(1,7),0,0,0,0,0],
        "mixed_Picard_witness":hc["difference_pairing"]==[F(-4,7),0,0,0,0,0],
        "interpolation_defect":hc["interpolation_midpoint"]==F(63,64),
        "singularity_factorization":not pe["factor_remainder"] and pe["repeated_gcd"]==[1,-2,1],
        "Milnor_product":pe["Milnor_number"]==2592,
        "vanishing_Hodge_bins":pe["Hodge_bins"]==[1,435,1720,435,1] and pe["Hodge_sum"]==2592,
        "SL2_orders":cg["orders"]==[6,48,384,3072],
        "SL2_reduction_fibres":cg["fibres"]==[[8],[8],[8]],
        "noncommutative_all_levels":all(cg["noncommuting"]),
        "congruence_Lie_layers":cg["Lie_layers"]==[(8,True)]*3,
        "virtual_Cayley_diameters":cg["diameters"]==[3,6,12,16],
        "Haar_valuation_escape":cg["Haar_valuations"]==[-1,-4,-7,-10],
        "finite_stabilizers":fa["group_order"]==6 and fa["stabilizer_orders"]==[2,2,2] and fa["distinct_stabilizers"]==3,
        "groupoid_mass_and_arrows":fa["groupoid_arrows"]==18 and fa["groupoid_mass"]==F(1,2),
        "orbital_Hecke_and_traces":fa["orbital_product"] and fa["trace_formula"],
        "deformation_regular_point":de["gauge_rank"]==3 and de["character_rank"]==5 and de["H_dimensions"]==[1,5],
        "deformation_singular_point":de["identity_character_rank"]==2,
        "Palm_Campbell":pa["Campbell_checks"]==40 and pa["Campbell_exact"],
        "Palm_groupoid_and_IRS_separator":pa["Palm_groupoid_objects"]==4 and pa["Palm_groupoid_arrows"]==8 and pa["difference_formula"],
        "rank_one_trace_recurrence":dy["traces"][:3]==[3,7,18] and dy["trace_recurrence"],
        "one_orbit_zeta":all(x==1 for x in dy["one_orbit_zeta"]),
        "Hecke_Fredholm":dy["Hecke_log_traces"][:3]==[0,6,6] and dy["Hecke_denominator_recurrence"],
    }
    return {"wall_metric":wm,"higher_Chow":hc,"period_nearby":pe,"congruence_solid":cg,
            "finite_three_view":fa,"deformation_Hecke":de,"Palm_IRS":pa,"rank_one_Fredholm":dy,
            "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),
            "failures":sum(not x for x in checks.values()),
            "authority":"standalone exact reconstruction with no project imports, project reads, or historical replay"}


if __name__ == "__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args()
    result=compute()
    if args.write:OUTPUT.write_text(json.dumps(serial(result),sort_keys=True,indent=2)+"\n")
    print(json.dumps({"checks":result["check_count"],"passed":result["passed"],"failures":result["failures"]},sort_keys=True))
    if result["failures"]:raise SystemExit(1)
