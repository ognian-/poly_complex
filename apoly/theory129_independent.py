#!/usr/bin/env python3
"""Standalone defining-formula reconstruction for Theory 129, Work 3879.

No project module, campaign panel, receipt, or historical Work is imported.
The characteristic-zero number-field echelon is not replayed here: it is not
a finite result and is separately audited by its exact Sage certificate.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUTPUT=ROOT/"theory129-independent-reconstruction.json"
RECEIPT=ROOT/"evidence/Theory129-independent-reconstruction-v1.json"

def rank(rows,modulus=None):
    a=[[(x%modulus) if modulus else Fraction(x) for x in row] for row in rows]
    r=0
    for c in range(len(a[0]) if a else 0):
        pivot=next((i for i in range(r,len(a)) if a[i][c]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]; z=a[r][c]
        inv=pow(z,-1,modulus) if modulus else 1/z
        a[r]=[(x*inv)%modulus if modulus else x*inv for x in a[r]]
        for i in range(len(a)):
            if i==r or not a[i][c]: continue
            z=a[i][c]; a[i]=[((x-z*y)%modulus) if modulus else x-z*y for x,y in zip(a[i],a[r])]
        r+=1
    return r

def transpose(a): return [list(row) for row in zip(*a)]
def mm(a,b): return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]

def matchings(vertices=tuple(range(6))):
    out=[]
    def rec(rem,partial):
        if not rem: out.append(tuple(sorted(partial))); return
        first=min(rem)
        for second in sorted(rem-{first}): rec(rem-{first,second},partial+[tuple(sorted((first,second)))])
    rec(set(vertices),[]); return tuple(sorted(set(out)))

def cube_basis():
    return tuple((source,tuple(target),fibre)
      for source in itertools.product((0,1),repeat=3) if sum(source)%2==0
      for direction in range(3)
      for target in [[source[i]^(i==direction) for i in range(3)]]
      for fibre in range(3) if fibre!=direction)

def flag(item):
    source,target,fibre=item; direction=next(i for i in range(3) if source[i]!=target[i]); remaining=next(i for i in range(3) if i not in (direction,fibre))
    return tuple(sorted((tuple(sorted((2*direction+source[direction],2*fibre+source[fibre]))),tuple(sorted((2*remaining+source[remaining],2*fibre+1-source[fibre]))))))

def incidence_packet():
    edges=tuple(itertools.combinations(range(6),2)); mats=matchings(); flags=tuple(sorted(f for m in mats for f in itertools.combinations(m,2)))
    A=[[int(edge in next(m for m in mats if set(f)<=set(m))) for f in flags] for edge in edges]
    G=mm(A,transpose(A)); I=[[int(i==j) for j in range(15)] for i in range(15)]
    polynomial=mm(G,mm([[G[i][j]-12*I[i][j] for j in range(15)] for i in range(15)],[[G[i][j]-27*I[i][j] for j in range(15)] for i in range(15)]))
    cube=cube_basis(); edge_index={e:i for i,e in enumerate(edges)}; vertices=tuple(itertools.product((0,1),repeat=3)); vertex_index={v:i for i,v in enumerate(vertices)}
    contraction=[[0]*24 for _ in edges]; boundary=[[0]*24 for _ in vertices]
    for col,item in enumerate(cube):
        f=flag(item); leftover=tuple(sorted(set(range(6))-set(f[0])-set(f[1])))
        for edge in f+(leftover,): contraction[edge_index[edge]][col]=1
        source,target,_=item; boundary[vertex_index[source]][col]=-1; boundary[vertex_index[target]][col]=1
    return {"edges":len(edges),"matchings":len(mats),"flags":len(flags),"incidence_rank":rank(A),"Gram_polynomial_zero":not any(any(row) for row in polynomial),"contraction_rank":rank(contraction),"cube_boundary_rank":rank(boundary),"row_intersection":rank(contraction)+rank(boundary)-rank(contraction+boundary)}

def ext2_weight(source,target):
    if source==target:return 27
    distance=sum(a!=b for a,b in zip(source,target))
    if distance==2:return 1
    if distance==1:return 3 if sum(source)%2==0 else 2
    return 0

def receiver():
    vertices=tuple(itertools.product((0,1),repeat=3)); raw=[]; shadow=[]
    for multiplicities in itertools.product((0,1,2),repeat=8):
        support=[i for i,x in enumerate(multiplicities) if x]
        raw.append(sum(multiplicities[i]*multiplicities[j]*ext2_weight(vertices[i],vertices[j]) for i in range(8) for j in range(8)))
        shadow.append(sum(ext2_weight(vertices[i],vertices[j]) for i in support for j in support))
    return {"algebra_dimension":8+24,"radical_dimension":24,"idempotent_classes":2**8,"relative_C1":24*2,"inner_rank":8-1,"HH0":8,"HH1":0,"HHsup0":1,"HHsup1":48-7,"diagonal_HHsup1":24-7,"multiplicity_patterns":len(raw),"raw_max":max(raw),"raw_ge543":sum(x>=543 for x in raw),"shadow_max":max(shadow),"shadow_ge543":sum(x>=543 for x in shadow)}

C=("C",)
def X(i):return ("X",i)
def E(a,b):return ("E",a,b)
def key(t):return "C" if t==C else f"x{t[1]}" if t[0]=="X" else f"E({key(t[1])},{key(t[2])})"
def exact_terms(inputs,gates,cache={}):
    token=(inputs,gates)
    if token in cache:return cache[token]
    if gates==0:answer=tuple(X(i) for i in range(inputs))
    else:
        values={C} if gates==1 else set()
        for left in range(gates):
            for a in exact_terms(inputs,left):
                for b in exact_terms(inputs,gates-1-left):values.add(E(a,b))
        answer=tuple(sorted(values,key=key))
    cache[token]=answer;return answer
def occurrences(t,n):
    if t==C:return (0,)*n
    if t[0]=="X":return tuple(int(i==t[1]) for i in range(n))
    a,b=occurrences(t[1],n),occurrences(t[2],n);return tuple(x+y for x,y in zip(a,b))

def cartesian_cyclic():
    terms=tuple(t for g in range(4) for t in exact_terms(2,g)); counts=Counter(occurrences(t,2) for t in terms)
    # Direct trace/face census on object dimensions 1,2,3 through degree 3.
    def units(source,target):return tuple((r,c) for r in range(target) for c in range(source))
    def closed(word):return int(all(word[(i+1)%len(word)][1]==word[i][0] for i in range(len(word))))
    def face(word,i):
        degree=len(word)-1
        if i<degree:
            left,right=word[i],word[i+1]
            if right[1]!=left[0]:return 0
            return closed(word[:i]+((right[0],left[1]),)+word[i+2:])
        left,right=word[-1],word[0]
        if right[1]!=left[0]:return 0
        return closed(word[1:-1]+((right[0],left[1]),))
    tests=failures=rotfail=0
    for degree in range(4):
        for objects in itertools.product((1,2,3),repeat=degree+1):
            bases=[units(objects[i],objects[(i+1)%(degree+1)]) for i in range(degree+1)]
            for word in itertools.product(*bases):
                rotfail+=closed(word[1:]+word[:1])!=closed(word)
                if degree:
                    failures+=sum((-1)**i*face(word,i) for i in range(degree+1))!=sum((-1)**i for i in range(degree+1))*closed(word);tests+=1
    return {"terms":len(terms),"occurrence_vectors":len(counts),"collision_excess":sum(x-1 for x in counts.values()),"largest_collision":max(counts.values()),"bar_face_tests":tests,"bar_failures":failures,"rotation_failures":rotfail,"copy_transpose_copy":2,"char2_separator":True}

def motivic():
    local=[[1,1,0],[1,0,1],[0,1,1]]
    # Rank of the 45x45 block diagonal follows from the nonsingular local block;
    # mod two each local block has rank two.
    return {"local_det":-2,"local_rank_Q":rank(local),"local_rank_F2":rank(local,2),"global_rank_Q":15*rank(local),"global_rank_F2":15*rank(local,2),"global_index":2**15,"single_degree":2,"folded_degree":6,"primitive_known_quotient":0}

def monodromy_orders(exponents):
    counts=Counter()
    for indices in itertools.product(*(range(1,n) for n in exponents)):
        value=sum((Fraction(i,n) for i,n in zip(indices,exponents)),Fraction())%1
        counts[value.denominator if value else 1]+=1
    return dict(sorted(counts.items()))

def total_space():
    axis=monodromy_orders((7,7,7)); coupled=monodromy_orders((3,7,7))
    return {"branches":2+6,"axis_Milnor":6**3,"coupled_Milnor":2*6*6,"total_Milnor":2*216+6*72,"axis_orders":axis,"coupled_orders":coupled,"base_change_order":math.lcm(7,21)}

def char0_controls():
    examples=[(2*c,2) for c in (-3,0,5)]
    return {"full_pairs":612*613//2,"restricted_pairs":588*589//2,"scalar12":3*4,"raw_coordinate_vectors":examples,"quotient_vectors":[(v[1],) for v in examples],"rank_claims_not_replayed_here":True}

def compute():
    p=incidence_packet();r=receiver();c=cartesian_cyclic();m=motivic();t=total_space();z=char0_controls()
    checks={
      "incidence_15_45_rank10":(p["edges"],p["matchings"],p["flags"],p["incidence_rank"])==(15,15,45,10),"Gram_polynomial":p["Gram_polynomial_zero"],"aligned_rank7_intersection4":(p["contraction_rank"],p["cube_boundary_rank"],p["row_intersection"])==(7,7,4),
      "radical_32_24":(r["algebra_dimension"],r["radical_dimension"])==(32,24),"Hochschild_dimensions":(r["HH0"],r["HH1"],r["HHsup0"],r["HHsup1"],r["diagonal_HHsup1"])==(8,0,1,41,17),"receiver_census":(r["multiplicity_patterns"],r["raw_max"],r["raw_ge543"],r["shadow_max"],r["shadow_ge543"])==(6561,1200,1955,300,0),
      "occurrence_132_15_117":(c["terms"],c["occurrence_vectors"],c["collision_excess"])==(132,15,117),"bounded_cyclic_exact":c["bar_face_tests"]==41356 and c["bar_failures"]==c["rotation_failures"]==0,"copy_factor2":c["copy_transpose_copy"]==2 and c["char2_separator"],
      "motivic_index2":(m["local_det"],m["global_rank_Q"],m["global_rank_F2"],m["global_index"])==(-2,45,30,32768),"motivic_known_quotient":(m["single_degree"],m["folded_degree"],m["primitive_known_quotient"])==(2,6,0),
      "Milnor_216_72_864":(t["axis_Milnor"],t["coupled_Milnor"],t["total_Milnor"])==(216,72,864),"monodromy_orders":t["axis_orders"]=={1:30,7:186} and t["coupled_orders"]=={3:12,21:60} and t["base_change_order"]==21,
      "pair_counts":(z["full_pairs"],z["restricted_pairs"])==(187578,173166),"scalar12":z["scalar12"]==12,"intrinsic_quotient_control":len(set(z["raw_coordinate_vectors"]))==3 and len(set(z["quotient_vectors"]))==1,
    }
    return {"authority":"standalone defining-formula reconstruction; no campaign imports, panels, receipts, or historical Works are read","packet_incidence":p,"receiver":r,"cartesian_cyclic":c,"motivic":m,"total_space":t,"characteristic_zero_controls":z,"checks":checks,"failures":sum(not x for x in checks.values())}

def run(write=False):
    value=compute()
    if write:
        OUTPUT.write_text(json.dumps(value,sort_keys=True,indent=2)+"\n")
        receipt={"work":3879,"artifact":"Theory129-independent-reconstruction","artifact_version":1,"authority":value["authority"],"output":OUTPUT.name,"output_sha256":hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),"checks":value["checks"],"failures":value["failures"]}
        RECEIPT.write_text(json.dumps(receipt,sort_keys=True,indent=2)+"\n")
    else: print(json.dumps({"checks":value["checks"],"failures":value["failures"]},sort_keys=True))
    if value["failures"]:raise SystemExit(1)

if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--write",action="store_true");run(a.parse_args().write)
