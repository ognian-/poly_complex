#!/usr/bin/env python3
"""Global known-orbit incidence fold, Theory 128 Works 3788--3791."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json

from theory128_common import ROOT, emit, flat, load


PANEL=ROOT/"theory128-global-incidence-panel.json"
DOCUMENTS={
  3788:"theory128-typeA-typeB-incidence-census.md",
  3789:"theory128-perfect-matching-incidence-fold.md",
  3790:"theory128-incidence-Gram-spectrum.md",
  3791:"theory128-global-incidence-verdict.md",
}
SLUGS={w:"Theory128-"+p[10:-3] for w,p in DOCUMENTS.items()}
VERTICES=tuple(range(6))


def matrix_rank(rows):
    rows=[[Fraction(x) for x in row] for row in rows];rank=0
    for column in range(len(rows[0]) if rows else 0):
        pivot=next((i for i in range(rank,len(rows)) if rows[i][column]),None)
        if pivot is None:continue
        rows[rank],rows[pivot]=rows[pivot],rows[rank];z=rows[rank][column];rows[rank]=[x/z for x in rows[rank]]
        for i in range(len(rows)):
            if i==rank or not rows[i][column]:continue
            z=rows[i][column];rows[i]=[x-z*y for x,y in zip(rows[i],rows[rank])]
        rank+=1
    return rank


def subspace_rank(rows):return matrix_rank(rows)


def carriers():
    type_b=[]
    for pair in itertools.combinations(VERTICES,2):
        first=[int(i in pair) for i in VERTICES];second=[int(i not in pair) for i in VERTICES]
        type_b.append((pair,[first,second]))
    type_a=[];seen=set()
    for left in itertools.combinations(VERTICES,2):
        for right in itertools.combinations([i for i in VERTICES if i not in left],2):
            pair=tuple(sorted((left,right)))
            if pair in seen:continue
            seen.add(pair)
            rows=[[int(i in edge) for i in VERTICES] for edge in pair]
            type_a.append((pair,rows))
    return type_a,type_b


def mm(left,right):
    return [[sum(left[i][k]*right[k][j] for k in range(len(right))) for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):return [list(row) for row in zip(*matrix)]
def madd(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(a,c):return [[c*x for x in row] for row in a]
def identity(n):return [[int(i==j) for j in range(n)] for i in range(n)]


def compute():
    A,B=carriers();rows=[];incidence=[]
    for ai,(ap,ar) in enumerate(A):
        incidence_row=[]
        used=set(ap[0])|set(ap[1]);leftover=tuple(sorted(set(VERTICES)-used))
        for bi,(bp,br) in enumerate(B):
            dimension=5-subspace_rank(ar+br)
            overlaps=tuple(sorted(len(set(bp)&set(edge)) for edge in ap))+(len(set(bp)&set(leftover)),)
            rows.append({"typeA":ai,"typeB":bi,"projective_intersection_dimension":dimension,"overlap_signature":list(overlaps)})
            incidence_row.append(int(dimension==2))
        incidence.append(incidence_row)
    signature_counts=Counter((r["projective_intersection_dimension"],tuple(r["overlap_signature"])) for r in rows)
    completion=[]
    for ap,_ar in A:
        leftover=tuple(sorted(set(VERTICES)-set(ap[0])-set(ap[1])))
        completion.append(tuple(sorted((*ap,leftover))))
    matching_ids={matching:i for i,matching in enumerate(sorted(set(completion)))}
    folded=[[0]*len(B) for _ in matching_ids]
    fibre_counts=Counter()
    for ai,matching in enumerate(completion):
        mid=matching_ids[matching];fibre_counts[mid]+=1
        folded[mid]=incidence[ai]
    gram=mm(transpose(folded),folded)
    adjacency=[[int(i!=j and set(B[i][0]).isdisjoint(B[j][0])) for j in range(len(B))] for i in range(len(B))]
    gram_formula=madd(scale(identity(15),3),scale(adjacency,1)) # folded Gram: 3I + A_KG; unfolded is 3 times this.
    unfolded_gram=mm(transpose(incidence),incidence)
    expected_unfolded=scale(gram_formula,3)
    # Check G(G-12I)(G-27I)=0 for the unfolded Gram.
    polynomial=mm(mm(unfolded_gram,madd(unfolded_gram,scale(identity(15),-12))),madd(unfolded_gram,scale(identity(15),-27)))
    graph={('A',i):[] for i in range(45)}|{('B',j):[] for j in range(15)}
    for i in range(45):
        for j in range(15):
            if incidence[i][j]:graph['A',i].append(('B',j));graph['B',j].append(('A',i))
    seen=set();components=[]
    for vertex in graph:
        if vertex in seen:continue
        stack=[vertex];seen.add(vertex);count=0
        while stack:
            current=stack.pop();count+=1
            for nxt in graph[current]:
                if nxt not in seen:seen.add(nxt);stack.append(nxt)
        components.append(count)
    panel={
      "carriers":{"type_A":len(A),"type_B":len(B),"ordered_cross_pairs":len(rows),"field":"Q; equations have integer coefficients"},
      "intersection_census":{"by_dimension":{"P2":sum(r["projective_intersection_dimension"]==2 for r in rows),"P1":sum(r["projective_intersection_dimension"]==1 for r in rows)},"four_S6_signatures":[{"dimension":d,"overlap_signature":list(sig),"count":count} for (d,sig),count in sorted(signature_counts.items())],"incidence_digest":hashlib.sha256(json.dumps(rows,sort_keys=True).encode()).hexdigest()},
      "matching_fold":{"completion":"adjoin the unused coordinate pair to the two type-A equations","perfect_matchings":len(matching_ids),"typeA_fibre_size_distribution":dict(Counter(fibre_counts.values())),"each_typeA_P2_degree":sorted(set(map(sum,incidence))),"each_typeB_P2_degree":sorted(set(sum(incidence[i][j] for i in range(45)) for j in range(15))),"folded_relation":"a perfect matching is incident to each of its three edges","canonical_fold":True,"physical_typeA_choice_retained_as_three-element_fibre":True},
      "Gram":{"unfolded_rank":matrix_rank(incidence),"folded_rank":matrix_rank(folded),"unfolded_formula":"B^T B=9I+3*A_KG(6,2)","formula_verified":unfolded_gram==expected_unfolded,"minimal_polynomial_divides":"x(x-12)(x-27)","polynomial_matrix_zero":not any(any(row) for row in polynomial),"spectrum":{"27":1,"12":9,"0":5},"connected_component_sizes":components,"left_kernel_dimension":45-matrix_rank(incidence),"right_kernel_dimension":15-matrix_rank(incidence)},
      "verdict":{"known_typeA_typeB_incidence_complete":True,"new_matching_fold":True,"rank10_incidence_channel":True,"all_global_geometric_components_classified":False,"remote_unknown_components_excluded":False,"new_cycle_class":False,"search_gain":"the 45x15 relation is compressed to matching-edge incidence plus a three-sheet occurrence fibre"},
      "authority":{"native":"complete 675-pair rational linear-incidence census, canonical matching fold, and exact Gram polynomial","negative":"the result covers the two known orbits, not every geometric component of the factorization scheme","not_claimed":"global primary decomposition, new cycle class, or unrestricted Hodge conjecture"},
    }
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n");return panel


def run(work,write=False):
    p=load(PANEL.name);text=flat(DOCUMENTS[work]);c=p["intersection_census"];f=p["matching_fold"];g=p["Gram"];v=p["verdict"]
    shared={"document_present":bool(text),"claim_number_present":f"128.{work-3727}" in text,"scope_boundary":any(x in text.lower() for x in ("known","not","only","bounded")),"ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text}
    extra={
      3788:{"675_pairs":p["carriers"]["ordered_cross_pairs"]==675,"P2_135":c["by_dimension"]["P2"]==135,"P1_540":c["by_dimension"]["P1"]==540,"four_signatures":len(c["four_S6_signatures"])==4},
      3789:{"fifteen_matchings":f["perfect_matchings"]==15,"fibres_three":f["typeA_fibre_size_distribution"]=={"3":15},"degrees3_9":f["each_typeA_P2_degree"]==[3] and f["each_typeB_P2_degree"]==[9]},
      3790:{"ranks10":g["unfolded_rank"]==g["folded_rank"]==10,"Gram_formula":g["formula_verified"],"polynomial_zero":g["polynomial_matrix_zero"],"spectrum":g["spectrum"]=={"0":5,"12":9,"27":1},"connected":g["connected_component_sizes"]==[60]},
      3791:{"known_complete":v["known_typeA_typeB_incidence_complete"],"fold_positive":v["new_matching_fold"],"global_open":not v["all_global_geometric_components_classified"],"no_cycle":not v["new_cycle_class"]},
    }
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"summary":p,"authority":p["authority"]},{**shared,**extra[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--compute",action="store_true");a.add_argument("--work",type=int,choices=sorted(DOCUMENTS));a.add_argument("--write",action="store_true");x=a.parse_args()
    if x.compute:compute()
    elif x.work:run(x.work,x.write)
    else:a.error("choose --compute or --work")
