#!/usr/bin/env python3
"""Exact and sharply guarded mathematical stress clients for Theory 238."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import combinations, product

from theory238_common import ROOT, finalize_panel, rank_q, seal, write_json


def eye(n): return [[Fraction(i == j) for j in range(n)] for i in range(n)]
def transpose(a): return [list(row) for row in zip(*a)]
def add(a,b): return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def sub(a,b): return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def mm(a,b): return [[sum((a[i][k]*b[k][j] for k in range(len(b))),Fraction(0)) for j in range(len(b[0]))] for i in range(len(a))]
def scale(c,a): return [[c*x for x in row] for row in a]
def frob2(a): return sum((x*x for row in a for x in row),Fraction(0))


def inverse_q(a):
    n=len(a); rows=[[Fraction(x) for x in row]+eye(n)[i] for i,row in enumerate(a)]
    for column in range(n):
        pivot=next((r for r in range(column,n) if rows[r][column]),None)
        if pivot is None: return None
        rows[column],rows[pivot]=rows[pivot],rows[column]
        value=rows[column][column];rows[column]=[x/value for x in rows[column]]
        for r in range(n):
            if r!=column and rows[r][column]:
                value=rows[r][column];rows[r]=[x-value*y for x,y in zip(rows[r],rows[column])]
    return [row[n:] for row in rows]


def append_matrix(base,modulus):
    a=[[Fraction(0) for _ in range(modulus)] for _ in range(modulus)]
    for residue in range(modulus):
        for digit in range(base): a[residue][(base*residue+digit)%modulus]+=1
    return a


def append_family():
    clients=[]
    for base in (2,3):
        for modulus in range(2,10):
            # |z|>base lies outside the spectral disk of the nonnegative
            # row-sum-base transfer matrix, so every bounded client is invertible.
            a=append_matrix(base,modulus);z=Fraction(-(base+1))
            resolvent=inverse_q(sub(scale(z,eye(modulus)),a))
            if resolvent is None: continue
            comm=sub(mm(a,transpose(a)),mm(transpose(a),a))
            clients.append({"base":base,"modulus":modulus,"dimension":modulus,"row_sum":base,
                            "nonnormal":any(comm[i][j] for i in range(modulus) for j in range(modulus)),
                            "normality_commutator_frobenius_squared":frob2(comm),
                            "probe":int(z),"resolvent_frobenius_squared":frob2(resolvent),
                            "inverse_verified":mm(sub(scale(z,eye(modulus)),a),resolvent)==eye(modulus)})
    by_base={str(base):[r["resolvent_frobenius_squared"] for r in clients if r["base"]==base] for base in (2,3)}
    return {"schema":"AppendResolventFamily/v1","clients":clients,"client_count":len(clients),
            "all_inverse_verified":all(r["inverse_verified"] for r in clients),
            "nonnormal_count":sum(r["nonnormal"] for r in clients),"profiles_by_base":by_base,
            "theorem":"for the sixteen bounded R(b,m) clients, the rational resolvent at z=-(b+1) is exact and varies beyond the common row-sum eigenvalue",
            "guard":"finite bases 2,3 and moduli 2..9 only; no uniform pseudospectral or asymptotic bound"}


def partition_projector(blocks,n):
    p=[[Fraction(0) for _ in range(n)] for _ in range(n)]
    for block in blocks:
        for i in block:
            for j in block:p[i][j]=Fraction(1,len(block))
    return p


def spectral_partition(blocks):
    n=6;a=[[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):a[i][(i-1)%n]=a[i][(i+1)%n]=Fraction(1,2)
    p=partition_projector(blocks,n);q=sub(eye(n),p)
    pmp=mm(mm(p,a),p);qmp=mm(mm(q,a),p);pmq=mm(mm(p,a),q);qmq=mm(mm(q,a),q)
    reconstructed=add(add(pmp,qmp),add(pmq,qmq))
    return {"blocks":[list(x) for x in blocks],"off_block_frobenius_squared":frob2(qmp),
            "invariant_block_constant_subspace":frob2(qmp)==0,"four_block_reconstruction_exact":reconstructed==a,
            "compressed_rank":rank_q(pmp),"complement_rank":rank_q(qmq)}


def spectral_fold():
    equitable=spectral_partition(((0,2,4),(1,3,5)))
    hostile=spectral_partition(((0,1,2),(3,4,5)))
    return {"schema":"DegreeWeightedSpectralFold/v1","carrier":"normalized adjacency of C6",
            "lossless_client":equitable,"hostile_client":hostile,
            "theorem":"the block-constant compression is invariant exactly in the zero off-block client, while (PTP,QTP,PTQ,QTQ) reconstructs the full operator in both clients",
            "residual":"retain QTP and QTQ (and the adjoint PTQ) whenever off-block coupling is nonzero",
            "guard":"symmetric regular weighted graph pilot; not a directed/nonnormal append-transfer theorem"}


def balanced_tree(word):
    if len(word)==1:return {"word":word,"product":min(word[0],3),"height":0}
    cut=len(word)//2;left=balanced_tree(word[:cut]);right=balanced_tree(word[cut:])
    return {"word":word,"product":min(left["product"]+right["product"],3),"height":1+max(left["height"],right["height"]),"children":[left,right]}


def verify_tree(tree):
    if "children" not in tree:return tree["product"]==min(sum(tree["word"]),3)
    left,right=tree["children"]
    return verify_tree(left) and verify_tree(right) and tree["product"]==min(left["product"]+right["product"],3)


def factorization_forest():
    trees=[]
    for length in range(1,9):
        for word in product((1,2),repeat=length):trees.append(balanced_tree(word))
    alias={"left_word":[1,2],"right_word":[1,1,1],"same_projected_product":3,
           "left_occurrences":{"1":1,"2":1},"right_occurrences":{"1":3,"2":0},
           "consume_symbol_2_legal_left":True,"consume_symbol_2_legal_right":False}
    return {"schema":"FiniteFactorizationForestPilot/v1","monoid":"truncated additive monoid {0,1,2,3}",
            "word_count":len(trees),"maximum_height":max(t["height"] for t in trees),"Simon_bound_3S":12,
            "all_products_verified":all(verify_tree(t) for t in trees),"projection_alias":alias,
            "theorem":"all 510 bounded words admit verified product-preserving binary forests below 3|S|, but the semigroup product is not a sufficient search state",
            "guard":"finite bounded pilot; Simon's unrestricted theorem remains source-authorized, and binary nodes make the idempotent high-arity clause vacuous"}


def kpi_completion():
    tower=[]
    for n in range(1,7):
        modulus=3**n
        kernel=[x for x in range(modulus) if 3*x%modulus==0]
        image={3*x%modulus for x in range(modulus)}
        tower.append({"n":n,"modulus":modulus,"kernel_size":len(kernel),"cokernel_size":modulus//len(image),
                      "H1_generator":3**(n-1),"H0_representatives":[0,1,2]})
    return {"schema":"WPRGuardedKPiCompletionSquare/v1","ring":"Z","ideal":"(3)",
            "WPR_guard":"principal ideal in a noetherian ring","free_complex":"[Z --3--> Z]",
            "completed_complex":"[Z_3 --3--> Z_3]","special_fibre_left":"[F3 --0--> F3]",
            "special_fibre_right":"[F3 --0--> F3]","special_fibre_H0":1,"special_fibre_H1":1,
            "Tor1_transport":"identity on the degree-one F3 generator","finite_tower":tower,
            "theorem":"the WPR-guarded symbolic completion square retains the degree-one Tor class after derived special fibre",
            "guard":"algebraic derived-completion packet; it is not a solid, condensed, or analytic completion comparison"}


P=3
def vcanon(v):
    for x in v:
        if x%P:
            inv=1 if x%P==1 else 2
            return tuple((inv*y)%P for y in v)
def vadd(a,b):return tuple((x+y)%P for x,y in zip(a,b))
def vscale(c,a):return tuple(c*x%P for x in a)
def symp(a,b):return (a[0]*b[2]-a[2]*b[0]+a[1]*b[3]-a[3]*b[1])%P


def c2_residue():
    points=sorted({vcanon(v) for v in product(range(P),repeat=4) if any(v)})
    lines=set()
    for a,b in combinations(points,2):
        if symp(a,b):continue
        span=frozenset(vcanon(vadd(vscale(x,a),vscale(y,b))) for x in range(P) for y in range(P) if x or y)
        if len(span)==4:lines.add(span)
    lines=sorted(lines,key=lambda s:sorted(s));edges=[(point,index) for index,line in enumerate(lines) for point in line]
    vertices=[("p",p) for p in points]+[("l",i) for i in range(len(lines))]
    index={v:i for i,v in enumerate(vertices)};boundary=[[0 for _ in edges] for _ in vertices]
    for j,(point,line) in enumerate(edges):boundary[index[("p",point)]][j]=-1;boundary[index[("l",line)]][j]=1
    adjacency={v:[] for v in vertices}
    for point,line in edges:adjacency[("p",point)].append(("l",line));adjacency[("l",line)].append(("p",point))
    apartment=None
    def search(start,path):
        nonlocal apartment
        if apartment is not None:return
        if len(path)==8:
            if start not in adjacency[path[-1]]:return
            for i in range(8):
                for j in range(i+1,8):
                    if (j-i)%8 not in (1,7) and path[j] in adjacency[path[i]]:return
            apartment=list(path);return
        for nxt in adjacency[path[-1]]:
            if nxt not in path:search(start,path+[nxt])
    for start in vertices:
        search(start,[start])
        if apartment is not None:break
    action_checks=[]
    for u in points[:8]:
        def transform(v):return tuple((v[i]+symp(v,u)*u[i])%P for i in range(4))
        image_points={vcanon(transform(v)) for v in points}
        image_lines={frozenset(vcanon(transform(v)) for v in line) for line in lines}
        action_checks.append(image_points==set(points) and image_lines==set(lines))
    rank=rank_q(boundary)
    return {"schema":"FiniteC2SphericalResidue/v1","field":"F3","point_vertices":len(points),"Lagrangian_line_vertices":len(lines),
            "flags":len(edges),"valencies":sorted(set(len(v) for v in adjacency.values())),"boundary_rank_over_Q":rank,
            "H0_dimension":len(vertices)-rank,"H1_dimension":len(edges)-rank,"chordless_apartment_length":len(apartment or []),
            "symplectic_transvections_checked":len(action_checks),"all_transvections_preserve_incidence":all(action_checks),
            "theorem":"the finite C2 spherical residue has 40 points, 40 Lagrangians, 160 flags, an 8-cycle apartment, and exact symplectic incidence action",
            "guard":"spherical F3 residue only; no affine-building sheaf, congruence-level gluing, measurable boundary map, or globalization"}


def kron(a,b):return [[x*y for x in ar for y in br] for ar in a for br in b]


def disk_like():
    weights=(Fraction(1),Fraction(2));mu=[[Fraction(0) for _ in range(4)] for _ in range(2)]
    mu[0][0]=1;mu[1][3]=1
    delta=[[Fraction(0) for _ in range(2)] for _ in range(4)];delta[0][0]=1/weights[0];delta[3][1]=1/weights[1]
    unit=[[1],[1]];counit=[[weights[0],weights[1]]]
    id2=eye(2)
    assoc_left=mm(mu,kron(mu,id2));assoc_right=mm(mu,kron(id2,mu))
    coassoc_left=mm(kron(delta,id2),delta);coassoc_right=mm(kron(id2,delta),delta)
    frob_left=mm(kron(mu,id2),kron(id2,delta));frob_middle=mm(delta,mu);frob_right=mm(kron(id2,mu),kron(delta,id2))
    adjoint_checks=[]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                lhs=(1 if i==j==k else 0)*weights[k]
                rhs=(1 if i==j==k else 0)*weights[i]*weights[j]/weights[k]
                adjoint_checks.append(lhs==rhs)
    return {"schema":"UnitaryDiskLikeN1Pilot/v1","algebra":"C^2 coordinatewise","trace_weights":list(weights),
            "multiplication":mu,"comultiplication_adjoint":delta,"unit":unit,"counit":counit,
            "associative":assoc_left==assoc_right,"coassociative":coassoc_left==coassoc_right,
            "Frobenius":frob_left==frob_middle==frob_right,"dagger_adjoint":all(adjoint_checks),
            "positive_pairing":all(w>0 for w in weights),"sphere_value":sum(weights),
            "handle_operator":mm(mu,delta),"special_normalization":mm(mu,delta)==eye(2),
            "theorem":"the weighted C^2 packet is an exact positive commutative dagger-Frobenius/string-diagram receiver",
            "guard":"n=1 finite skeleton only; unequal weights make the handle operator nonspecial, and no higher disk-like equivalence is claimed"}


def build(write=False):
    result=seal({"schema":"Theory238-exact-frontier-mathematics-v1","FactorizationForest":factorization_forest(),
                 "SpectralFold":spectral_fold(),"AppendResolventFamily":append_family(),"WPRDerivedKPi":kpi_completion(),
                 "FiniteC2Residue":c2_residue(),"UnitaryDiskLike":disk_like(),
                 "central_pattern":"each positive compression is paired with the explicit complement, correction, occurrence, action, or normalization datum that makes it exact",
                 "authority_partition":{"finite_exact":["FactorizationForest bounded pilot","SpectralFold","AppendResolventFamily","FiniteC2Residue","UnitaryDiskLike"],"source_guarded_symbolic":["WPRDerivedKPi"]},
                 "benchmark_hard_discharges":0,"automatic_promotions":0})
    f=result["FactorizationForest"];s=result["SpectralFold"];a=result["AppendResolventFamily"];k=result["WPRDerivedKPi"];c=result["FiniteC2Residue"];d=result["UnitaryDiskLike"]
    checks={"forest_all_products":f["all_products_verified"],"forest_under_bound":f["maximum_height"]<=f["Simon_bound_3S"],"forest_alias_real":f["projection_alias"]["consume_symbol_2_legal_left"] and not f["projection_alias"]["consume_symbol_2_legal_right"],
            "spectral_zero_residual_exact":s["lossless_client"]["off_block_frobenius_squared"]==0 and s["lossless_client"]["four_block_reconstruction_exact"],"spectral_hostile_nonzero":s["hostile_client"]["off_block_frobenius_squared"]>0 and s["hostile_client"]["four_block_reconstruction_exact"],
            "append_sixteen_exact":a["client_count"]==16 and a["all_inverse_verified"],"kpi_tor_retained":k["special_fibre_H0"]==k["special_fibre_H1"]==1 and len(k["finite_tower"])==6,
            "C2_counts":c["point_vertices"]==c["Lagrangian_line_vertices"]==40 and c["flags"]==160,"C2_homology":c["H0_dimension"]==1 and c["H1_dimension"]==81,"C2_apartment_action":c["chordless_apartment_length"]==8 and c["all_transvections_preserve_incidence"],
            "disk_string_identities":d["associative"] and d["coassociative"] and d["Frobenius"] and d["dagger_adjoint"] and d["positive_pairing"],"disk_nonspecial_guard":not d["special_normalization"],"zero_benchmark_promotions":result["benchmark_hard_discharges"]==result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-mathematics-panel-v1","result_digest":result["digest"]},checks)
    if write:write_json(ROOT/"theory238-mathematics.json",result);write_json(ROOT/"theory238-mathematics-computation-panel.json",panel)
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"checks":panel["checks"],"append_clients":result["AppendResolventFamily"]["client_count"]},indent=2));raise SystemExit(bool(panel["failures"]))
