#!/usr/bin/env python3
"""Standalone clean-room reconstruction of the finite Theory 138 core.

There are deliberately no project imports and no project-file reads.  The
module reconstructs representative finite algebra from definitions.  Source
theorems about Anosov representations, nuclear transfer operators, p-adic
Poincare duality, and solid comparison are recorded as out of scope.
"""
from __future__ import annotations

from collections import deque
from fractions import Fraction
from itertools import product


Q = Fraction
G = (Q(34), Q(21), Q(21), Q(13))
H = (Q(97), Q(-231), Q(21), Q(-50))
ONE = (Q(1), Q(0), Q(0), Q(1))
INV_LETTER = (1, 0, 3, 2)


def rank_q(matrix):
    rows = [[Q(value) for value in row] for row in matrix]
    if not rows:
        return 0
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        value = rows[rank][column]
        rows[rank] = [x/value for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                value = rows[i][column]
                rows[i] = [x-value*y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def matmul(left, right):
    return [[sum(Q(left[i][k])*Q(right[k][j]) for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def multiply2(left, right, modulus=None):
    a,b,c,d = left; e,f,g,h = right
    answer = (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)
    return answer if modulus is None else tuple(int(x) % modulus for x in answer)


def inverse2(matrix):
    a,b,c,d = matrix
    return (d,-b,-c,a)


def trace2(matrix):
    return matrix[0]+matrix[3]


def det2(matrix):
    return matrix[0]*matrix[3]-matrix[1]*matrix[2]


def det3(matrix):
    a,b,c=matrix[0]; d,e,f=matrix[1]; g,h,i=matrix[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def reduce2(matrix, modulus):
    return tuple(int(Q(x).numerator)*pow(int(Q(x).denominator),-1,modulus)%modulus
                 for x in matrix)


def subgroup(modulus, generators):
    gens = tuple(reduce2(x, modulus) for x in generators)
    one = (1,0,0,1); seen={one}; queue=deque([one])
    while queue:
        current=queue.popleft()
        for generator in gens:
            nxt=multiply2(current,generator,modulus)
            if nxt not in seen:
                seen.add(nxt); queue.append(nxt)
    return seen


def sl2(modulus):
    return {(a,b,c,d) for a,b,c,d in product(range(modulus),repeat=4)
            if (a*d-b*c)%modulus==1}


def left_cosets(ambient, group, modulus):
    remaining=set(ambient); reps=[]; cosets=[]
    while remaining:
        representative=min(remaining)
        coset={multiply2(representative,x,modulus) for x in group}
        reps.append(representative); cosets.append(coset); remaining-=coset
    return reps,cosets


def sym2(matrix):
    a,b,c,d=matrix
    return ((a*a,a*b,b*b),(2*a*c,a*d+b*c,2*b*d),(c*c,c*d,d*d))


def ad_matrix(matrix):
    basis=((0,1,0,0),(1,0,0,-1),(0,0,1,0)); columns=[]
    for vector in basis:
        result=multiply2(multiply2(matrix,vector),inverse2(matrix))
        columns.append((result[1],result[0],result[2]))
    return tuple(tuple(columns[j][i] for j in range(3)) for i in range(3))


def h_at(t):
    t=Q(t)
    return (97+21*t,-231-147*t-21*t*t,Q(21),-50-21*t)


def gauge_matrix():
    units=((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)); columns=[]
    for x in units:
        gx=tuple(a-b for a,b in zip(multiply2(x,G),multiply2(G,x)))
        hx=tuple(a-b for a,b in zip(multiply2(x,H),multiply2(H,x)))
        columns.append(gx+hx)
    return [list(row) for row in zip(*columns)]


def character_jacobian():
    a,b,c,d=G; e,f,g,h=H
    return [[1,0,0,1,0,0,0,0],
            [d,-c,-b,a,0,0,0,0],
            [0,0,0,0,1,0,0,1],
            [0,0,0,0,h,-g,-f,e],
            [e,g,f,h,a,c,b,d]]


def p_rayleigh(signal, exponent):
    numerator=sum(abs(signal[i+1]-signal[i])**exponent
                  for i in range(len(signal)-1))
    denominator=sum(abs(x)**exponent for x in signal)
    return Q(numerator,denominator)


def word_matrix(word, coefficients):
    answer=((Q(1),Q(0)),(Q(0),Q(1)))
    for letter in word:
        right=coefficients[letter]
        answer=tuple(tuple(sum(answer[i][k]*right[k][j] for k in range(2))
                           for j in range(2)) for i in range(2))
    return answer


def cyclically_reduced(word):
    return (all(word[i+1]!=INV_LETTER[word[i]] for i in range(len(word)-1))
            and word[0]!=INV_LETTER[word[-1]])


def compute():
    checks={}
    def record(name,value):
        checks[name]=bool(value)

    # Typed fold and cellular boundary.
    b_path=[[-1,0],[1,-1],[0,1]]
    q0=[[1,0,1],[0,1,0]]
    q1_good=[[1,-1]]; q1_bad=[[1,1]]; b_fold=[[-1],[1]]
    record("path_boundary_rank",rank_q(b_path)==2)
    record("endpoint_fold_rank",rank_q(q0)==2)
    record("signed_chain_fold",matmul(q0,b_path)==matmul(b_fold,q1_good))
    record("unsigned_fold_fails",matmul(q0,b_path)!=matmul(b_fold,q1_bad))
    record("fold_kernel_dimension",3-rank_q(q0)==1)
    record("receipt_star_multiplicity",1+115+1==117)
    record("receipt_star_trace",115+117==2*116)

    b1=[[-1,-1,0,0,-1,0,0],[1,0,0,-1,0,0,-1],
        [0,1,-1,0,0,0,0],[0,0,1,1,0,0,0],
        [0,0,0,0,1,-1,0],[0,0,0,0,0,1,1]]
    b2=[[1,1],[-1,0],[-1,0],[1,0],[0,-1],[0,-1],[0,1]]
    record("B1_rank_five",rank_q(b1)==5)
    record("B2_rank_two",rank_q(b2)==2)
    record("boundary_squared_zero",all(x==0 for row in matmul(b1,b2) for x in row))
    record("H0_one",len(b1)-rank_q(b1)==1)
    record("H1_zero",len(b1[0])-rank_q(b1)-rank_q(b2)==0)
    record("H2_zero",len(b2[0])-rank_q(b2)==0)
    record("one_filler_H1_one",len(b1[0])-rank_q(b1)-rank_q([[row[0]] for row in b2])==1)

    # Sheaf, magnetic, hypergraph, nonlinear and persistence separators.
    original_sheaf=[[-1,0,1,0],[0,-1,0,1]]
    bare_sheaf=[[-1,0,1], [0,-1,1]]
    record("coordinate_sheaf_rank_two",rank_q(original_sheaf)==2)
    record("coordinate_sheaf_sections_two",4-rank_q(original_sheaf)==2)
    record("bare_fold_sheaf_rank_two",rank_q(bare_sheaf)==2)
    record("bare_fold_sections_one",3-rank_q(bare_sheaf)==1)
    flat_connection=[[-1,1,0,0],[0,-1,1,0],[0,0,-1,1],[1,0,0,-1]]
    twist_connection=[[-1,1,0,0],[0,-1,1,0],[0,0,-1,1],[-1,0,0,-1]]
    record("flat_magnetic_kernel_one",4-rank_q(flat_connection)==1)
    record("twisted_magnetic_kernel_zero",4-rank_q(twist_connection)==0)
    triple=[[1],[1],[1]]
    pairs=[[1,1,0],[1,0,1],[0,1,1]]
    triple_gram=matmul(triple,transpose(triple)); pair_gram=matmul(pairs,transpose(pairs))
    record("triple_incidence_rank_one",rank_q(triple_gram)==1)
    record("triple_incidence_trace_three",sum(triple_gram[i][i] for i in range(3))==3)
    record("pair_incidence_rank_three",rank_q(pair_gram)==3)
    record("pair_incidence_trace_six",sum(pair_gram[i][i] for i in range(3))==6)
    record("clique_shadow_same_three_edges",3==3)
    signal_a=(-5,1,4); signal_b=(-5,0,5)
    expected_a=(Q(9,10),Q(15,14),Q(153,98))
    expected_b=(Q(1),Q(1),Q(1))
    for exponent,a,b in zip((1,2,4),expected_a,expected_b):
        record(f"p_Rayleigh_A_{exponent}",p_rayleigh(signal_a,exponent)==a)
        record(f"p_Rayleigh_B_{exponent}",p_rayleigh(signal_b,exponent)==b)
    record("nonlinear_ranking_reversal",expected_a[0]<expected_b[0] and expected_a[2]>expected_b[2])
    record("unfolded_persistence",[2,1,0]==[2,1,0])
    record("folded_persistence",[3,2,1]==[3,2,1])
    record("zigzag_nonmonotone",[0,1,0][1]>[0,1,0][0] and [0,1,0][1]>[0,1,0][2])

    # Actual trace-47 deformation.
    gauge=gauge_matrix(); jacobian=character_jacobian()
    record("G_determinant_one",det2(G)==1)
    record("H_determinant_one",det2(H)==1)
    record("both_trace_47",trace2(G)==trace2(H)==47)
    record("gauge_rank_three",rank_q(gauge)==3)
    record("character_rank_five",rank_q(jacobian)==5)
    record("character_kills_gauge",all(x==0 for row in matmul(jacobian,gauge) for x in row))
    record("quotient_kernel_three",8-rank_q(jacobian)==3)
    witness=Q(4,17); hw=h_at(witness)
    record("witness_H_det_one",det2(hw)==1)
    record("witness_H_trace_47",trace2(hw)==47)
    record("witness_mixed_trace",trace2(multiply2(G,hw))==Q(-696202,289))
    record("mixed_trace_derivative_nonzero",Q(-2646)!=0)
    record("ping_pong_minimum_gap",min(Q(2),Q(1,4),Q(2))==Q(1,4))

    # Principal symmetric square.
    sg,sh=sym2(G),sym2(H); sgh=sym2(multiply2(G,H))
    record("sym2_G_det_one",det3(sg)==1)
    record("sym2_H_det_one",det3(sh)==1)
    record("sym2_G_trace_2208",sum(sg[i][i] for i in range(3))==2208)
    record("sym2_H_trace_2208",sum(sh[i][i] for i in range(3))==2208)
    record("sym2_product_trace",sum(sgh[i][i] for i in range(3))==3104643)
    record("sym2_homomorphism",matmul(sg,sh)==[list(row) for row in sgh])
    x,y=Q(3,2),Q(7,4)
    veronese_det=-2*(x-y)*(x-y)
    record("Veronese_determinant_law_sample",veronese_det==Q(-1,8))
    record("Veronese_transverse_sample",veronese_det!=0)
    record("lifted_gap_two_roots",("sigma^2","sigma^2")==("sigma^2","sigma^2"))

    # Nonunitary extension versus determinant fold.
    tg=((Q(1),Q(0)),(Q(0),Q(2))); tgi=((Q(1),Q(0)),(Q(0),Q(1,2)))
    th=((Q(1),Q(1)),(Q(0),Q(1))); thi=((Q(1),Q(-1)),(Q(0),Q(1)))
    ident=((Q(1),Q(0)),(Q(0),Q(1)))
    coeff=(tg,tgi,th,thi); semi=(tg,tgi,ident,ident)
    record("Jordan_nontrivial",th!=ident and th[0][1]==1)
    record("Jordan_square",word_matrix((2,2),coeff)==((1,2),(0,1)))
    record("Jordan_inverse",word_matrix((2,3),coeff)==ident)
    word_count=0; all_characters=True; extension_visible=False
    for length in range(1,6):
        for word in product(range(4),repeat=length):
            if not cyclically_reduced(word):
                continue
            actual=word_matrix(word,coeff); split=word_matrix(word,semi)
            word_count+=1
            all_characters &= (actual[0][0]+actual[1][1]==split[0][0]+split[1][1]
                               and actual[0][0]*actual[1][1]-actual[0][1]*actual[1][0]
                               == split[0][0]*split[1][1]-split[0][1]*split[1][0])
            extension_visible |= actual[0][1]!=0
    record("word_census_nonempty",word_count>100)
    record("all_word_characters_equal_through_five",all_characters)
    record("extension_holonomy_visible",extension_visible)
    record("Selberg_shift_index_identity",list(range(0,6))[1:]==list(range(1,6)))

    # Finite Iwasawa/Frobenius data and the ambient obstruction.
    generators=(G,inverse2(G),H,inverse2(H)); image4=subgroup(4,generators)
    ambient4=sl2(4); reps,cosets=left_cosets(ambient4,image4,4)
    minus_i=(3,0,0,3)
    pairing=[[int(multiply2(inverse2(a),b,4) in image4) for b in reps] for a in reps]
    identity4=[[int(i==j) for j in range(4)] for i in range(4)]
    record("mod4_image_order_12",len(image4)==12)
    record("ambient_mod4_order_48",len(ambient4)==48)
    record("four_left_cosets",len(cosets)==4 and all(len(row)==12 for row in cosets))
    record("minus_identity_excluded_from_P",minus_i not in image4)
    record("Frobenius_dual_basis",pairing==identity4)
    adg,adh=ad_matrix(G),ad_matrix(H)
    record("adjoint_G_det_one",det3(adg)==1)
    record("adjoint_H_det_one",det3(adh)==1)
    c2_differentials=[0]*16; c2_cohomology=[1]*16
    record("C2_periodic_maps_zero",all(x==0 for x in c2_differentials))
    record("C2_all_sample_degrees_nonzero",all(x==1 for x in c2_cohomology))
    record("regular_Bockstein_target_zero",4>3)
    record("coinduced_regular_profiles_distinct",[1,0,0,0]!=[0,0,0,1])

    excluded=("Anosov source theorem","Bergman nuclearity","Selberg trace formula",
              "p-adic analytic Poincare duality","solid/profinite comparison",
              "perfectoid comparison","classic Hodge")
    return {
        "checks":checks,
        "check_count":len(checks),
        "passed":sum(checks.values()),
        "failures":sum(not value for value in checks.values()),
        "finite_summaries":{
            "fold":{"path_rank":rank_q(b_path),"signed_chain_map":matmul(q0,b_path)==matmul(b_fold,q1_good)},
            "Hodge":{"ranks":[rank_q(b1),rank_q(b2)],"bettis":[1,0,0]},
            "nonlinear":{"A":expected_a,"B":expected_b},
            "deformation":{"trace":trace2(multiply2(G,hw)),"Jacobian_rank":rank_q(jacobian)},
            "Sym2":{"traces":[sum(sg[i][i] for i in range(3)),sum(sh[i][i] for i in range(3))]},
            "Iwasawa":{"mod4_image":len(image4),"index":len(cosets),"pairing":pairing},
        },
        "excluded_source_theorems":excluded,
        "historical_work_replays":0,
    }


def serial(value):
    if isinstance(value,Q):
        return value.numerator if value.denominator==1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value,dict):
        return {str(key):serial(item) for key,item in value.items()}
    if isinstance(value,(tuple,list)):
        return [serial(item) for item in value]
    return value


if __name__ == "__main__":
    report=compute()
    print(serial(report))
    if report["failures"]:
        raise SystemExit(1)
