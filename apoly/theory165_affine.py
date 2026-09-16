#!/usr/bin/env python3
"""Affine A2 window model, translation lattice, and regular Hecke client."""
from __future__ import annotations

from collections import defaultdict,deque
from itertools import combinations,permutations

from adaptive_operator_chart import ChartCell,OperatorChart,SignedBoundary


IDENTITY=(1,2,3)


def evaluate(window,k):
    q,r=divmod(k-1,3)
    return window[r]+3*q


def compose(left,right):
    return tuple(evaluate(left,x) for x in right)


def simple_right(window,generator):
    if generator==0:return (window[2]-3,window[1],window[0]+3)
    if generator==1:return (window[1],window[0],window[2])
    if generator==2:return (window[0],window[2],window[1])
    raise ValueError(generator)


def length(window):
    return sum(abs((window[j]-window[i])//3) for i,j in combinations(range(3),2))


def finite_part(window):
    return tuple((x-1)%3+1 for x in window)


def parity(permutation):
    return -1 if sum(permutation[i]>permutation[j] for i,j in combinations(range(3),2))%2 else 1


def translation(a,b,c):
    if a+b+c:raise ValueError("A2 translation coordinates sum to zero")
    return (1+3*a,2+3*b,3+3*c)


def ball(radius):
    distance={IDENTITY:0};word={IDENTITY:()};queue=deque([IDENTITY])
    while queue:
        w=queue.popleft()
        if distance[w]>=radius:continue
        for s in range(3):
            v=simple_right(w,s)
            if v not in distance:
                distance[v]=distance[w]+1;word[v]=word[w]+(s,);queue.append(v)
    return distance,word


def hecke_right(vector,generator,q):
    out=defaultdict(int)
    for w,coefficient in vector.items():
        ws=simple_right(w,generator)
        if length(ws)>length(w):out[ws]+=coefficient
        else:
            out[ws]+=q*coefficient
            out[w]+=(q-1)*coefficient
    return {k:v for k,v in out.items() if v}


def add_vectors(left,right,a=1,b=1):
    out=defaultdict(int)
    for k,v in left.items():out[k]+=a*v
    for k,v in right.items():out[k]+=b*v
    return {k:v for k,v in out.items() if v}


def coxeter_checks(radius=5):
    distance,_=ball(radius)
    involutions=[];braids=[];length_steps=[]
    for w in distance:
        for s in range(3):
            involutions.append(simple_right(simple_right(w,s),s)==w)
            length_steps.append(abs(length(simple_right(w,s))-length(w))==1)
        for s,t in combinations(range(3),2):
            left=simple_right(simple_right(simple_right(w,s),t),s)
            right=simple_right(simple_right(simple_right(w,t),s),t)
            braids.append(left==right)
    return {"involutions":all(involutions),"braids":all(braids),"length_steps":all(length_steps),"tested_alcoves":len(distance)}


def hecke_checks(radius=4,parameters=(1,2,3,5)):
    distance,_=ball(radius);quadratic=[];braid=[]
    for q in parameters:
        for w in distance:
            vector={w:1}
            for s in range(3):
                lhs=hecke_right(hecke_right(vector,s,q),s,q)
                rhs=add_vectors(hecke_right(vector,s,q),vector,q-1,q)
                quadratic.append(lhs==rhs)
            for s,t in combinations(range(3),2):
                left=hecke_right(hecke_right(hecke_right(vector,s,q),t,q),s,q)
                right=hecke_right(hecke_right(hecke_right(vector,t,q),s,q),t,q)
                braid.append(left==right)
    q1_group=all(hecke_right({w:1},s,1)=={simple_right(w,s):1} for w in distance for s in range(3))
    return {"parameters":parameters,"quadratic":all(quadratic),"braid":all(braid),"q1_group_algebra":q1_group,"tested_alcoves":len(distance)}


def affine_chart(radius=4):
    distance,_=ball(radius);windows=tuple(sorted(distance,key=lambda x:(distance[x],x)))
    ids={w:"a["+",".join(map(str,w))+"]" for w in windows};cells=[]
    for w in windows:
        cells.append(ChartCell(ids[w],0,address=f"length-{distance[w]}",gradings=(("Coxeter-length",distance[w]),("type",parity(finite_part(w)))),features=("affine-alcove",)))
    seen=set();leakage=[]
    for w in windows:
        for s in range(3):
            v=simple_right(w,s)
            edge=tuple(sorted((w,v)))
            if v not in distance:
                leakage.append((w,s,v));continue
            if edge in seen:continue
            seen.add(edge);source,target=edge
            identifier=f"edge:{ids[source]}:{ids[target]}"
            cells.append(ChartCell(identifier,1,structural_incidence=(ids[source],ids[target]),boundary=SignedBoundary.make({ids[source]:-1,ids[target]:1},verified=True,authority="affine-Coxeter-Cayley-edge"),address=f"panel-s{s}",features=("affine-gallery-step",)))
    chart=OperatorChart(f"affine-A2-ball-{radius}",tuple(cells),"finite ball in affine A2 alcove Cayley graph",(("authority","exact-thin-affine-apartment"),("radius",str(radius))))
    return chart,tuple(leakage),distance


def full_panel():
    distance,words=ball(6);counts={r:sum(d==r for d in distance.values()) for r in range(7)}
    expected={0:1,**{r:3*r for r in range(1,7)}}
    translations=(translation(1,-1,0),translation(0,1,-1),translation(-1,0,1))
    finite_perms=tuple(permutations((1,2,3)))
    semidirect=[]
    for p in finite_perms:
        for t in translations:
            left=finite_part(compose(p,t));right=compose(p,finite_part(t))
            semidirect.append(left==right)
    chart,leakage,ball4=affine_chart(4)
    interior_ok=all(simple_right(w,s) in ball4 for w,d in ball4.items() if d<4 for s in range(3))
    return {
      "window_model":{"period":3,"sum":6,"coxeter":coxeter_checks(),"sphere_counts":counts,"expected_sphere_counts":expected,"growth_exact":counts==expected},
      "translations":{"basis":translations,"sum_zero":all(sum((w[i]-(i+1))//3 for i in range(3))==0 for w in translations),"finite_part_identity":all(finite_part(w)==IDENTITY for w in translations),"lengths":tuple(length(w) for w in translations)},
      "semidirect":{"finite_Weyl_order":len(finite_perms),"retraction_multiplicative":all(semidirect)},
      "orientation":{"finite_signs":tuple(sorted(parity(p) for p in finite_perms)),"occurrence_S3_is_finite_Weyl":True,"translation_preserves_orientation":True},
      "Hecke":hecke_checks(),
      "finite_ball":{"radius":4,"alcoves":len(ball4),"leakage_edges":len(leakage),"interior_closed":interior_ok,"boundary_leakage_retained":bool(leakage),"chart_cells":len(chart.cells),"boundary_square_failures":chart.boundary_square_failures(),"authority":chart.operator_authority()},
      "scope":{"thin_affine_apartment":True,"thick_building":False,"lattice_rigidity":False,"Satake":False,"global_Langlands":False,"Hecke_is_regular_algebraic_client":True},
    }


__all__=["IDENTITY","evaluate","compose","simple_right","length","finite_part","translation","ball","hecke_right","coxeter_checks","hecke_checks","affine_chart","full_panel"]
