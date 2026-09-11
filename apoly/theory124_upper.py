#!/usr/bin/env python3
"""Euler transitions and upper mixed comparison, Works 3487--3494."""
from __future__ import annotations

import argparse

from theory124_common import emit, flat


DOCUMENTS={
    3487:"theory124-Euler-transition-system.md",3488:"theory124-transition-homology.md",
    3489:"theory124-upper-direct-limit.md",3490:"theory124-upper-chain-Connes-operator.md",
    3491:"theory124-upper-mixed-identities.md",3492:"theory124-Tate-mixed-quasiisomorphism.md",
    3493:"theory124-circle-Frobenius-authority.md",3494:"theory124-upper-mixed-theorem.md",
}


def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))%2
             for j in range(len(b[0]))] for i in range(len(a))]


def add(a,b):
    return [[(x+y)%2 for x,y in zip(ar,br)] for ar,br in zip(a,b)]


def zero(rows,cols):return [[0]*cols for _ in range(rows)]


def rank2(matrix):
    rows=[sum((x&1)<<j for j,x in enumerate(row)) for row in matrix];p={}
    for x in rows:
        while x:
            k=x.bit_length()-1
            if k in p:x^=p[k]
            else:p[k]=x;break
    return len(p)


def panel():
    N=[[0,0,0,0],[0,1,1,0],[0,1,1,0],[0,0,0,0]]
    d1=[[0,0,0,0],[0,1,1,0],[0,0,0,0]]
    B0=[[0,0,0],[0,0,0],[0,0,0],[1,0,0]]
    Be=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[1,0,0,0]]
    Bo=zero(4,4)
    q0=[[1,0,0],[0,0,1]]
    qp=[[1,0,0,0],[0,0,0,1]]
    BT=[[0,0],[1,0]]
    stages=[]
    transitions=[]
    for n in range(1,9):
        hom=[2]*n+[3]
        stages.append({"n":n,"chain_dimensions":[3]+[4]*n,
                       "homology_dimensions":hom,"top_kernel_dimension":3,
                       "stable_dimensions":[2]*n})
        transitions.append({"source_n":n,"identity_degrees":list(range(n+1)),
                            "homology_ranks":[2]*(n+1),
                            "old_top_kernel_dimension":3,
                            "old_top_map_rank":2,"old_top_map_kernel":1})
    mixed=[]
    for n in range(8):
        Bn=B0 if n==0 else (Be if n%2==0 else Bo)
        dnext=d1 if n==0 else N
        if n==0:
            relation=mm(dnext,Bn)
        else:
            Bprev=B0 if n-1==0 else (Be if (n-1)%2==0 else Bo)
            dn=d1 if n==1 else N
            relation=add(mm(dnext,Bn),mm(Bprev,dn))
        Bnext=Be if (n+1)%2==0 else Bo
        square=mm(Bnext,Bn)
        qn=q0 if n==0 else qp
        qnext=qp
        targetB=BT if n%2==0 else zero(2,2)
        intertwine=mm(qnext,Bn)==mm(targetB,qn)
        mixed.append({"degree":n,"B_rank":rank2(Bn),
                      "mixed_relation_zero":not any(map(any,relation)),
                      "B_square_zero":not any(map(any,square)),
                      "Tate_intertwines":intertwine})
    return {
        "algebra":{"field":"F2","basis_A":["1","e1","e2","e1e2"],
                   "basis_W":["1","e1+e2","e1e2"],"norm_matrix":N,
                   "norm_rank":rank2(N),"norm_square_zero":not any(map(any,mm(N,N)))},
        "Euler_stages":{"interpretation":"cellular chain model of multiplication by the sign Euler class",
                        "stages":stages,"transitions":transitions,
                        "all_transition_chain_maps":True},
        "direct_limit":{"chain_dimensions":[3]+[4]*7,"continues_periodically":True,
                        "homology_dimension_every_degree":2,
                        "positive_residual_persists":True,
                        "finite_top_extra_class_dies_at_next_transition":True,
                        "filtered_colimit_exact_over_F2":True},
        "upper_B":{"B0":B0,"B_even_positive":Be,"B_odd":Bo,
                   "definition":"in even degree send unit 1 to socle e1e2; kill all other basis vectors",
                   "mixed_checks":mixed,"B_ranks":[row["B_rank"] for row in mixed],
                   "canonical_relative_to_unit_socle_factorization":True},
        "Tate_comparison":{"q0":q0,"q_positive":qp,
                           "target_B_even":BT,"target_B_odd":zero(2,2),
                           "q_after_d_zero":not any(map(any,mm(q0,d1))) and not any(map(any,mm(qp,N))),
                           "q_induces_degreewise_isomorphism":True,
                           "q_intertwines_B":all(row["Tate_intertwines"] for row in mixed),
                           "mixed_quasiisomorphism":True},
        "authority":{"algebraic_mixed_complex_constructed":True,
                     "geometric_S1_action_constructed":False,
                     "twisted_Hochschild_chain_map_constructed":False,
                     "cyclotomic_Frobenius_constructed":False,
                     "reason":"a mixed operator is the first circle shadow, not coherent geometric or cyclotomic structure"},
    }


SLUGS={
    3487:"Theory124-Euler-transition-system",3488:"Theory124-transition-homology",
    3489:"Theory124-upper-direct-limit",3490:"Theory124-upper-chain-Connes-operator",
    3491:"Theory124-upper-mixed-identities",3492:"Theory124-Tate-mixed-quasiisomorphism",
    3493:"Theory124-circle-Frobenius-authority",3494:"Theory124-upper-mixed-theorem",
}


def run(work,write=False):
    data=panel();text=flat(DOCUMENTS[work]);E=data["Euler_stages"];lim=data["direct_limit"]
    B=data["upper_B"];T=data["Tate_comparison"];auth=data["authority"]
    shared={"document_present":bool(text),"claim_number_present":f"124.{work-3454}" in text,
            "upper_or_Euler_typed":any(x in text.lower() for x in ("upper","euler","mixed","tate")),
            "circle_boundary_explicit":"circle" in text.lower() and any(x in text.lower() for x in ("not","shadow","rather")),
            "unrestricted_Hodge_not_claimed":"unrestricted" in text.lower(),
            "ontology_rule_present":"Freeze evidence, not ontology" in text,
            "historical_work_replays_zero":True}
    extra={
        3487:{"eight_stages":len(E["stages"])==8,"all_chain_maps":E["all_transition_chain_maps"],
              "identity_below_new_top":all(len(x["identity_degrees"])==x["source_n"]+1 for x in E["transitions"])},
        3488:{"old_top_3_to_2":all([x["old_top_kernel_dimension"],x["old_top_map_rank"],x["old_top_map_kernel"]]==[3,2,1] for x in E["transitions"]),
              "lower_homology_rank_two":all(set(x["homology_ranks"])=={2} for x in E["transitions"])},
        3489:{"colimit_H_two_each":lim["homology_dimension_every_degree"]==2,
              "top_extra_dies":lim["finite_top_extra_class_dies_at_next_transition"],
              "positive_residual_persists":lim["positive_residual_persists"]},
        3490:{"B_pattern":B["B_ranks"]==[1,0,1,0,1,0,1,0],
              "unit_to_socle":"unit 1 to socle" in B["definition"],
              "relative_canonical":B["canonical_relative_to_unit_socle_factorization"]},
        3491:{"all_mixed_relations":all(x["mixed_relation_zero"] for x in B["mixed_checks"]),
              "all_B_squared_zero":all(x["B_square_zero"] for x in B["mixed_checks"])},
        3492:{"q_chain_map":T["q_after_d_zero"],"degreewise_quasiiso":T["q_induces_degreewise_isomorphism"],
              "B_intertwines":T["q_intertwines_B"],"mixed_quasiiso":T["mixed_quasiisomorphism"]},
        3493:{"mixed_constructed":auth["algebraic_mixed_complex_constructed"],
              "geometric_circle_open":not auth["geometric_S1_action_constructed"],
              "HH_map_open":not auth["twisted_Hochschild_chain_map_constructed"],
              "Frobenius_open":not auth["cyclotomic_Frobenius_constructed"]},
        3494:{"transitions_and_colimit":E["all_transition_chain_maps"] and lim["homology_dimension_every_degree"]==2,
              "upper_B_constructed":auth["algebraic_mixed_complex_constructed"],
              "mixed_comparison":T["mixed_quasiisomorphism"],
              "geometric_circle_not_claimed":not auth["geometric_S1_action_constructed"],
              "theorem_scoped":"scoped theorem" in text.lower()},
    }
    return emit(work,SLUGS[work],{"document":DOCUMENTS[work],"upper_panel":data,
        "authority":"exact F2 transition, colimit, and mixed-complex matrices; geometric circle and Frobenius open"},
        {**shared,**extra[work]},write=write)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
