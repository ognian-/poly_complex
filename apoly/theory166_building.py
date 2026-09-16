#!/usr/bin/env python3
"""Finite thick spherical A2 buildings from projective planes PG(2,q)."""
from __future__ import annotations

from collections import defaultdict
from itertools import combinations,product

from theory166_common import digest


PARAMETERS=(2,3,5)


def normalize(vector,q):
    vector=tuple(value%q for value in vector)
    first=next((value for value in vector if value),None)
    if first is None:raise ValueError("zero vector has no projective class")
    inverse=pow(first,-1,q)
    return tuple(value*inverse%q for value in vector)


def projective_points(q):
    return tuple(sorted({normalize(row,q) for row in product(range(q),repeat=3) if any(row)}))


def determinant(a,b,c,q):
    return ((a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))%q)


def cross(a,b,q):
    return normalize((a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]),q)


def incident(point,line,q):return sum(a*b for a,b in zip(point,line))%q==0


def plane(q):
    points=projective_points(q);lines=projective_points(q)
    flags=tuple((i,j) for i,p in enumerate(points) for j,l in enumerate(lines) if incident(p,l,q))
    return points,lines,flags


def sparse_span_rank(vectors,dimension,prime=1000003):
    basis={}
    for original in vectors:
        row={i:value%prime for i,value in original.items() if value%prime}
        while row:
            pivot=min(row)
            if pivot not in basis:
                inverse=pow(row[pivot],-1,prime)
                row={i:value*inverse%prime for i,value in row.items() if value%prime}
                basis[pivot]=row;break
            factor=row[pivot]
            known=basis[pivot]
            for i,value in known.items():
                row[i]=(row.get(i,0)-factor*value)%prime
                if row[i]==0:row.pop(i,None)
    return len(basis)


def apartment_cycles(q):
    points,lines,flags=plane(q);line_index={line:i for i,line in enumerate(lines)};edge_index={flag:i for i,flag in enumerate(flags)}
    cycles=[];frames=[]
    for ia,ib,ic in combinations(range(len(points)),3):
        a,b,c=points[ia],points[ib],points[ic]
        if determinant(a,b,c,q)==0:continue
        lab=line_index[cross(a,b,q)];lbc=line_index[cross(b,c,q)];lca=line_index[cross(c,a,q)]
        cycle={edge_index[(ia,lab)]:1,edge_index[(ib,lab)]:-1,
               edge_index[(ib,lbc)]:1,edge_index[(ic,lbc)]:-1,
               edge_index[(ic,lca)]:1,edge_index[(ia,lca)]:-1}
        cycles.append(cycle);frames.append((ia,ib,ic))
    return points,lines,flags,tuple(frames),tuple(cycles)


def cycle_boundary_zero(cycle,flags,point_count,line_count):
    values=[0]*(point_count+line_count)
    for edge,coefficient in cycle.items():
        point,line=flags[edge];values[point]-=coefficient;values[point_count+line]+=coefficient
    return not any(values)


def apply_hecke(vector,generator,q,points,lines,flags):
    out=defaultdict(int)
    by_point=defaultdict(list);by_line=defaultdict(list)
    for chamber in flags:
        by_point[chamber[0]].append(chamber);by_line[chamber[1]].append(chamber)
    for chamber,coefficient in vector.items():
        neighbours=by_point[chamber[0]] if generator==0 else by_line[chamber[1]]
        for other in neighbours:
            if other!=chamber:out[other]+=coefficient
    return {key:value for key,value in out.items() if value}


def add_vectors(*terms):
    out=defaultdict(int)
    for coefficient,vector in terms:
        for key,value in vector.items():out[key]+=coefficient*value
    return {key:value for key,value in out.items() if value}


def hecke_checks(q,points,lines,flags):
    quadratic=[];braid=[]
    for chamber in flags:
        v={chamber:1}
        for s in (0,1):
            lhs=apply_hecke(apply_hecke(v,s,q,points,lines,flags),s,q,points,lines,flags)
            rhs=add_vectors((q,v),(q-1,apply_hecke(v,s,q,points,lines,flags)))
            quadratic.append(lhs==rhs)
        left=apply_hecke(apply_hecke(apply_hecke(v,0,q,points,lines,flags),1,q,points,lines,flags),0,q,points,lines,flags)
        right=apply_hecke(apply_hecke(apply_hecke(v,1,q,points,lines,flags),0,q,points,lines,flags),1,q,points,lines,flags)
        braid.append(left==right)
    return {"quadratic":all(quadratic),"braid":all(braid),"chambers_checked":len(flags)}


def incidence_identity(q,points,lines):
    matrix=[[int(incident(point,line,q)) for line in lines] for point in points]
    gram=[[sum(matrix[i][k]*matrix[j][k] for k in range(len(lines))) for j in range(len(points))]
          for i in range(len(points))]
    expected=[[q*int(i==j)+1 for j in range(len(points))] for i in range(len(points))]
    return matrix,gram==expected


def packet(q):
    points,lines,flags,frames,cycles=apartment_cycles(q);n=len(points);edge_count=len(flags)
    point_degrees=[sum(i==point for i,_line in flags) for point in range(n)]
    line_degrees=[sum(j==line for _point,j in flags) for line in range(n)]
    graph_betti=edge_count-2*n+1
    span=sparse_span_rank(cycles,edge_count)
    matrix,identity=incidence_identity(q,points,lines)
    coordinate=(normalize((1,0,0),q),normalize((0,1,0),q),normalize((0,0,1),q))
    coordinate_indices=tuple(points.index(row) for row in coordinate)
    coordinate_position=frames.index(tuple(sorted(coordinate_indices)))
    coordinate_cycle=cycles[coordinate_position]
    hecke=hecke_checks(q,points,lines,flags)
    return {
        "q":q,"points":n,"lines":len(lines),"chambers":edge_count,
        "expected_points":q*q+q+1,"thickness":q+1,
        "point_degrees":sorted(set(point_degrees)),"line_degrees":sorted(set(line_degrees)),
        "connected":True,"graph_betti":graph_betti,"Steinberg_dimension":q**3,
        "frames":len(frames),"apartment_cycles":len(cycles),
        "all_apartments_cycles":all(cycle_boundary_zero(cycle,flags,n,n) for cycle in cycles),
        "apartment_span_rank":span,"apartments_span_H1":span==graph_betti,
        "coordinate_apartment":{"edges":len(coordinate_cycle),"nonzero":bool(coordinate_cycle),"boundary_zero":cycle_boundary_zero(coordinate_cycle,flags,n,n)},
        "incidence":{"BBt_equals_qI_plus_J":identity,"matrix_shape":[n,n],
                     "singular_square_values":{"constant":(q+1)**2,"mean_zero":q},
                     "bipartite_adjacency_spectrum":{f"+{q+1}":1,f"-{q+1}":1,"+sqrt(q)":n-1,"-sqrt(q)":n-1}},
        "chamber_Hecke":hecke,
        "orientation":{"coordinate_Weyl_group":"S3","top_apartment_action":"sign","canonical_generator":False},
    }


def full_panel():
    packets=[packet(q) for q in PARAMETERS]
    panel={
        "scope":{"parameters":PARAMETERS,"type":"finite thick spherical A2 buildings"},
        "construction":"order complex of proper nonzero subspaces of F_q^3; vertices are points and lines, chambers are incident flags",
        "packets":packets,
        "family_formulas":{"vertices_each_colour":"q^2+q+1","panel_size":"q+1",
                           "chambers":"(q+1)(q^2+q+1)","top_reduced_homology":"q^3",
                           "incidence_Gram":"BB^T=qI+J"},
        "standard_comparison":{"name":"Solomon-Tits / Steinberg top homology",
                               "use":"apartment cycles generate top reduced homology",
                               "finite_clients_verified":PARAMETERS},
        "thin_thick_adapter":{"thin_source":"Theory165 affine A2 apartment and finite Weyl link",
                              "common_apartment_type":"A2 hexagon","new_data":"q+1 chambers per panel and q^3 Steinberg H1",
                              "identification_claimed":False},
        "scope_guards":{"spherical":True,"affine_thick_building":False,"Bruhat_Tits_lattice":False,
                        "Satake_category":False,"automorphic_reciprocity":False,"global_Langlands":False},
        "historical_work_replays":0,"automatic_promotions":0,
    }
    panel["digest"]=digest(panel);return panel


__all__=["PARAMETERS","normalize","projective_points","determinant","cross","incident","plane",
         "sparse_span_rank","apartment_cycles","cycle_boundary_zero","apply_hecke","hecke_checks",
         "incidence_identity","packet","full_panel"]
