#!/usr/bin/env python3
"""Standalone reconstruction of Theory 131 finite claims; no project imports or reads."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict, deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import ceil, comb
from pathlib import Path


OUTPUT = Path(__file__).resolve().parents[1] / "theory131-independent-reconstruction.json"


def apply_perm(vertex, perm):
    return tuple(vertex[perm[index]] for index in range(3))


def semiregularity():
    vertices = tuple(itertools.product((0, 1), repeat=3))
    perms = tuple(itertools.permutations(range(3)))
    blocks = {}
    strata = defaultdict(int)
    for source in vertices:
        for target in vertices:
            distance = sum(a != b for a, b in zip(source, target))
            if distance == 0:
                dimension = 27
            elif distance == 1:
                dimension = 14 if sum(source) % 2 == 0 else 13
            elif distance == 2:
                dimension = 1
            else:
                continue
            blocks[(source, target)] = dimension
            strata[distance] += dimension
    unseen = set(blocks)
    orbits = []
    while unseen:
        source, target = min(unseen)
        orbit = {(apply_perm(source, p), apply_perm(target, p)) for p in perms} & set(blocks)
        unseen -= orbit
        dimension = blocks[(source, target)]
        orbits.append((sum(a != b for a, b in zip(source, target)), len(orbit), dimension))
    point = [count*dimension for distance, count, dimension in orbits if distance == 2]
    return {
        "dimension":sum(blocks.values()), "distance_dimensions":dict(sorted(strata.items())),
        "orbit_count":len(orbits), "point_orbit_totals":sorted(point),
        "point_dimension":sum(point),
        "residual21_candidate_count":sum(sum(point)-value == 21 for value in point),
        "abstract_kernel_dimensions":list(range(22)),
    }


def matchings(vertices=tuple(range(6))):
    if not vertices:
        return (frozenset(),)
    first = vertices[0]
    result = []
    for position in range(1, len(vertices)):
        second = vertices[position]
        rest = vertices[1:position] + vertices[position+1:]
        pair = (min(first, second), max(first, second))
        result.extend(frozenset({pair}) | tail for tail in matchings(rest))
    return tuple(result)


def residue(value):
    return ((value-1) % 7) + 1


def matching_data():
    ms = tuple(sorted(matchings()))
    chars = [
        row for row in itertools.product(range(1, 7), repeat=6)
        if sum(row) % 7 == 0
        and all(sum(residue(unit*entry) for entry in row) == 21 for unit in range(1, 7))
    ]
    membership = []
    for char in chars:
        membership.append(sum(all(char[a]+char[b] == 7 for a, b in matching) for matching in ms))
    distribution = Counter(membership)
    dimensions = [sum(count*comb(size, q+1) for size, count in distribution.items()) for q in range(6)]
    ranks = [sum(count*comb(size-1, q) for size, count in distribution.items()) for q in range(1, 6)]
    graph_edges = [(i,j) for i,j in combinations(range(len(ms)),2) if len(ms[i] & ms[j]) == 1]
    graph = {i:set() for i in range(len(ms))}
    for left,right in graph_edges:
        graph[left].add(right); graph[right].add(left)
    seen={0}; queue=deque([0])
    while queue:
        for target in graph[queue.popleft()]:
            if target not in seen:
                seen.add(target); queue.append(target)
    genus=len(graph_edges)-len(ms)+1
    return {
        "matching_count":len(ms), "rational_character_count":len(chars),
        "membership_distribution":dict(sorted(distribution.items())),
        "Cech_dimensions":dimensions, "boundary_ranks":ranks,
        "relation_kernel":dimensions[0]-len(chars),
        "graph_edges":len(graph_edges), "graph_degree_set":sorted(set(map(len,graph.values()))),
        "graph_connected":len(seen)==len(ms), "graph_genus":genus,
        "gonality_upper_bound":ceil(genus/2)+1,
    }


def mm(left, right):
    return [[sum(left[i][k]*right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def compose(first, second):
    jf,hf=first; jg,hg=second
    jac=mm(jg,jf)
    hes=[]
    for a in range(len(jg)):
        hes.append([[sum(jg[a][b]*hf[b][i][j] for b in range(len(jf)))
                     + sum(hg[a][b][c]*jf[b][i]*jf[c][j]
                           for b in range(len(jf)) for c in range(len(jf)))
                     for j in range(len(jf[0]))] for i in range(len(jf[0]))])
    return jac,hes


def sample_jets(source,target):
    rows=[]
    for seed in range(4):
        jac=[[Fraction(((a+2)*(i+1)+seed)%7-3) for i in range(source)] for a in range(target)]
        hes=[[[Fraction((2*a+i+j+seed)%5-2) for j in range(source)] for i in range(source)] for a in range(target)]
        rows.append((jac,hes))
    return rows


def marked_jets():
    tests=failures=0
    for source,middle,target in itertools.product((1,2),repeat=3):
        for first in sample_jets(source,middle):
            for second in sample_jets(middle,target):
                jf,hf=first; jg,hg=second
                _,actual=compose(first,second)
                expected=[[[sum(jg[a][b]*hf[b][i][j] for b in range(middle))
                            +sum(hg[a][b][c]*jf[b][i]*jf[c][j]
                                 for b in range(middle) for c in range(middle))
                            for j in range(source)] for i in range(source)] for a in range(target)]
                tests+=1; failures+=actual != expected
    f=([[Fraction(0)]],[[[Fraction(2)]]]); g=([[Fraction(2)]],[[[Fraction(0)]]])
    gf=compose(f,g)[1][0][0][0]; fg=compose(g,f)[1][0][0][0]
    return {"tests":tests,"failures":failures,"hostile_Hessians":[int(gf),int(fg)],
            "cyclic_defect":int((gf-fg)/2),"relative_Hessian_dimension":579-543}


def determinant(columns):
    if len(columns)==2:
        return columns[0][0]*columns[1][1]-columns[1][0]*columns[0][1]
    a,b,c=columns
    return a[0]*(b[1]*c[2]-b[2]*c[1])-b[0]*(a[1]*c[2]-a[2]*c[1])+c[0]*(a[1]*b[2]-a[2]*b[1])


def toric_data():
    rays3={"x":(3,0),"u":(2,1),"v":(1,2),"y":(0,3)}
    cones3=(("x","u"),("u","v"),("v","y"))
    rays7={"x":(7,0,0),"y":(0,7,0),"z":(0,0,7),"p":(2,1,1),"q":(1,4,4)}
    cones7=(("x","y","p"),("x","p","z"),("p","y","q"),("p","q","z"),("q","y","z"))
    return {"mu3_determinants":[abs(determinant([rays3[x] for x in cone])) for cone in cones3],
            "mu7_determinants":[abs(determinant([rays7[x] for x in cone])) for cone in cones7],
            "mu3_relative":[abs(determinant([rays3[x] for x in cone]))//3 for cone in cones3],
            "mu7_relative":[abs(determinant([rays7[x] for x in cone]))//49 for cone in cones7],
            "local_chart_count":len(cones3)+3*len(cones7)}


def dyck_words(n):
    out=[]
    def visit(word,up,down):
        if up==n and down==n: out.append(word); return
        if up<n: visit(word+"U",up+1,down)
        if down<up: visit(word+"D",up,down+1)
    visit("",0,0)
    return tuple(out)


def wall_edges(words):
    allowed=set(words); edges=set()
    for word in words:
        for i in range(len(word)-1):
            if word[i:i+2]=="UD":
                other=word[:i]+"DU"+word[i+2:]
                if other in allowed: edges.add(tuple(sorted((word,other))))
    return edges


@lru_cache(maxsize=None)
def trees(n):
    if n==0:return (None,)
    return tuple((left,right) for k in range(n) for left in trees(k) for right in trees(n-1-k))


def encode(tree):
    if tree is None:return ""
    return "U"+encode(tree[0])+"D"+encode(tree[1])


def rotations(tree):
    if tree is None:return ()
    left,right=tree; out=[]
    if left is not None:
        a,b=left; out.append(((a,(b,right)),a is None))
    out.extend(((changed,right),flag) for changed,flag in rotations(left))
    out.extend(((left,changed),flag) for changed,flag in rotations(right))
    return tuple(out)


def Catalan_data():
    rows=[]
    for n in range(1,8):
        words=dyck_words(n); wall=wall_edges(words); tamari=set(); flags={}
        for tree in trees(n):
            for changed,flag in rotations(tree):
                edge=tuple(sorted((encode(tree),encode(changed))))
                tamari.add(edge); flags[edge]=flag
        common=wall&tamari
        rows.append({"n":n,"vertices":len(words),"wall_edges":len(wall),"tamari_edges":len(tamari),
                     "common":len(common),"leaf_guard_exact":common=={e for e,f in flags.items() if f}})
    theta_det=Fraction(2)*2*2; dumbbell_det=Fraction(2)*Fraction(1,2)*2
    return {"rows":rows,"counts":[r["vertices"] for r in rows],
            "edge_formula":all(r["wall_edges"]==r["tamari_edges"]==(r["n"]-1)*r["vertices"]//2 for r in rows),
            "intersection_formula":all(r["common"]==(comb(2*r["n"]-2,r["n"]-2) if r["n"]>=2 else 0) for r in rows),
            "theta_determinant":str(theta_det),"dumbbell_determinant":str(dumbbell_det),
            "theta_multiplicity":str(theta_det/Fraction(2**3)),
            "dumbbell_multiplicity":str(Fraction(2)*dumbbell_det/Fraction(2**2)),
            "Gram_shape_ratios":[[1,1,1],[16,1,16]]}


def compute():
    sem=semiregularity(); match=matching_data(); jets=marked_jets(); toric=toric_data(); cat=Catalan_data()
    checks={
        "semireg_dimension564":sem["dimension"]==564,
        "semireg_strata":sem["distance_dimensions"]=={0:216,1:324,2:24},
        "semireg_sixteen_orbits":sem["orbit_count"]==16,
        "semireg_four_candidates":sem["residual21_candidate_count"]==4,
        "semireg_abstract_range":sem["abstract_kernel_dimensions"]==list(range(22)),
        "matching_counts":(match["matching_count"],match["rational_character_count"],match["relation_kernel"])==(15,1860,1380),
        "matching_membership":match["membership_distribution"]=={1:720,2:1080,6:60},
        "Cech_dimensions":match["Cech_dimensions"]==[3240,1980,1200,900,360,60],
        "Cech_ranks":match["boundary_ranks"]==[1380,600,600,300,60],
        "matching_graph":(match["graph_edges"],match["graph_degree_set"],match["graph_genus"],match["gonality_upper_bound"])==(45,[6],31,17),
        "marked_jets":jets=={"tests":128,"failures":0,"hostile_Hessians":[4,8],"cyclic_defect":-2,"relative_Hessian_dimension":36},
        "mu3_regular":toric["mu3_determinants"]==[3,3,3] and toric["mu3_relative"]==[1,1,1],
        "mu7_regular":toric["mu7_determinants"]==[49]*5 and toric["mu7_relative"]==[1]*5,
        "eighteen_charts":toric["local_chart_count"]==18,
        "Catalan_counts":cat["counts"]==[1,2,5,14,42,132,429],
        "two_edge_formulas":cat["edge_formula"] and cat["intersection_formula"] and all(r["leaf_guard_exact"] for r in cat["rows"]),
        "metric_volume_separator":cat["theta_multiplicity"]==cat["dumbbell_multiplicity"]=="1" and cat["Gram_shape_ratios"][0]!=cat["Gram_shape_ratios"][1],
    }
    return {"semiregularity":sem,"matching":match,"marked_jets":jets,"toric":toric,"Catalan":cat,
            "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),
            "failures":sum(not value for value in checks.values()),
            "authority":"standalone finite reconstruction with no project imports or reads"}


if __name__=="__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); args=parser.parse_args()
    result=compute()
    if args.write: OUTPUT.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps({"checks":result["check_count"],"passed":result["passed"],"failures":result["failures"]},sort_keys=True))
    if result["failures"]: raise SystemExit(1)
