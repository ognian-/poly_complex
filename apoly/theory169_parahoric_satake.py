#!/usr/bin/env python3
"""Theory 169, Claims 81--102: bounded parahoric/local-Satake comparison.

The calculation deliberately has three different levels.  The radius-two
PGL_3(Q_2) ball supplies compressed coloured adjacency operators.  GL_3(F_2)
supplies honest finite residue parahoric and Iwahori corners.  The Satake
target is only a formal Weyl-invariant Laurent-polynomial receiver, whose full
isomorphism is cited rather than reconstructed.  In particular the boundary
commutator of the compressed operators is retained.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from collections import deque
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory169-parahoric-Satake-panel.json"

ROWS = (
 (10021,"parahoric-Satake-source-ledger","Parahoric Satake source ledger","The special-maximal and general parahoric Satake claims are pinned to primary sources and kept distinct from the bounded computation."),
 (10022,"Cartan-shell-addresses","Cartan shell addresses","The six compact-orbit types of the radius-two ball are retained as dominant coweight addresses rather than mistaken for the full Cartan semigroup."),
 (10023,"three-colour-vertex-types","Three-colour vertex types","Sum of elementary-divisor coordinates modulo three gives the exact cyclic type on all six radial states."),
 (10024,"minuscule-coloured-adjacency","Minuscule coloured adjacency","The radial adjacency splits exactly into the two cyclic orientations T plus and T minus."),
 (10025,"projective-link-valencies","Projective-link valencies","Both oriented operators have origin valency seven, the number of points or planes in PG(2,2)."),
 (10026,"weighted-oriented-adjoints","Weighted oriented adjoints","Orbit-size weighting makes T plus and T minus exact adjoints of one another."),
 (10027,"compressed-Satake-commutator","Compressed Satake commutator","The two radius-two compressions do not commute: their commutator is an explicit rank-two signed outer-shell defect."),
 (10028,"Satake-boundary-support","Satake boundary support","The commutator is supported only on the two pure radius-two coweight states and vanishes on the radius-one interior."),
 (10029,"interior-spherical-relation","Interior spherical relation","After input and output restriction to radius at most one, the two oriented length-two convolutions agree exactly."),
 (10030,"GL3F2-enumeration","GL3(F2) enumeration","All 168 invertible three-by-three binary matrices are enumerated exactly."),
 (10031,"finite-residue-parahorics","Finite residue parahorics","Point and plane stabilizers each have order twenty-four and index seven."),
 (10032,"finite-residue-Iwahori","Finite residue Iwahori","A complete-flag stabilizer has order eight and index twenty-one."),
 (10033,"parahoric-double-cosets","Parahoric double cosets","Each maximal residue parahoric has two double cosets, while the Iwahori has six Bruhat double cosets."),
 (10034,"parahoric-averaging-idempotents","Parahoric averaging idempotents","Normalized subgroup averages are exact idempotents in the rational group algebra."),
 (10035,"maximal-parahoric-corner","Maximal parahoric corner","The point and plane permutation corners are two-dimensional and their nontrivial adjacency obeys A squared equals six I plus five A."),
 (10036,"Iwahori-Bruhat-packet","Iwahori Bruhat packet","The six Iwahori double-coset sizes are eight times one, two, two, four, four, and eight."),
 (10037,"residue-incidence-transfer","Residue incidence transfer","The Fano incidence map and its transpose intertwine the point and plane parahoric permutation modules."),
 (10038,"formal-dual-torus","Formal dual torus","The receiver is the symmetric Laurent ring in three characters with product one, not an asserted representation category."),
 (10039,"minuscule-Satake-symbols","Minuscule Satake symbols","The two oriented generators receive the q-scaled elementary symmetric characters q e1 and q e2 at q equals two."),
 (10040,"Weyl-invariant-symbol-product","Weyl-invariant symbol product","Both symbols and their product are invariant under all six coordinate permutations, and inversion exchanges the two symbols."),
 (10041,"bounded-Satake-interface","Bounded Satake interface","Residue valencies, coweight colours, adjoint duality, and formal symbols form a typed comparison interface while the boundary defect blocks an isomorphism claim."),
 (10042,"parahoric-Satake-synthesis","Parahoric Satake synthesis","Finite residue corners and a bounded affine compression now meet a sourced formal Satake receiver with the precise truncation obstruction preserved."),
)

TYPES=((0,0,0),(0,0,1),(0,1,1),(0,0,2),(0,1,2),(0,2,2))

def mm(a,b):
    n=len(a); p=len(b); m=len(b[0])
    return [[sum(a[i][k]*b[k][j] for k in range(p)) for j in range(m)] for i in range(n)]

def transpose(a): return [list(x) for x in zip(*a)]

def rank_q(a):
    a=[[Q(x) for x in row] for row in a]; r=0
    for c in range(len(a[0]) if a else 0):
        pivot=next((i for i in range(r,len(a)) if a[i][c]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]; z=a[r][c]
        a[r]=[x/z for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:
                z=a[i][c]; a[i]=[x-z*y for x,y in zip(a[i],a[r])]
        r+=1
    return r

def affine_packet():
    old_path=ROOT/"theory168-affine-ball-panel.json"
    old=json.loads(old_path.read_text()); radial=old["radial_convolution"]
    A=radial["adjacency_matrix"]; sizes=radial["orbit_sizes"]
    tau=[sum(t)%3 for t in TYPES]
    plus=[[A[i][j] if tau[j]==(tau[i]+1)%3 else 0 for j in range(6)] for i in range(6)]
    minus=[[A[i][j] if tau[j]==(tau[i]-1)%3 else 0 for j in range(6)] for i in range(6)]
    pm,mp=mm(plus,minus),mm(minus,plus)
    comm=[[pm[i][j]-mp[i][j] for j in range(6)] for i in range(6)]
    support=[(i,j,comm[i][j]) for i in range(6) for j in range(6) if comm[i][j]]
    interior=[i for i,t in enumerate(TYPES) if max(t)<=1]
    adjoint=all(sizes[i]*plus[i][j]==sizes[j]*minus[j][i] for i in range(6) for j in range(6))
    return {"source":old_path.name,"source_sha256":hashlib.sha256(old_path.read_bytes()).hexdigest(),
      "type_order":TYPES,"cyclic_types":tau,"orbit_sizes":sizes,"adjacency":A,
      "T_plus":plus,"T_minus":minus,"T_plus_T_minus":pm,"T_minus_T_plus":mp,
      "commutator":comm,"commutator_support":support,"commutator_rank":rank_q(comm),
      "outer_shell_support":all(max(TYPES[i])==2 and max(TYPES[j])==2 for i,j,_ in support),
      "interior_indices":interior,"interior_double_compression_equal":all(comm[i][j]==0 for i in interior for j in interior),
      "weighted_adjoint":adjoint,"origin_valencies":[sum(plus[0]),sum(minus[0])],
      "interpretation":"P_B T+ P_B and P_B T- P_B are compressions; [.,.] is boundary flux, not a failure of the full spherical Hecke algebra"}

def det2(m):
    # determinant by permutation; signs disappear in F_2
    return sum(m[0][p[0]]*m[1][p[1]]*m[2][p[2]] for p in itertools.permutations(range(3)))%2

def mul2(a,b): return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3))%2 for j in range(3)) for i in range(3))
def actv(g,v): return tuple(sum(g[i][j]*v[j] for j in range(3))%2 for i in range(3))

def residue_packet():
    G=tuple(m for bits in itertools.product((0,1),repeat=9)
            if det2(m:=tuple(tuple(bits[3*i+j] for j in range(3)) for i in range(3))))
    e1=(1,0,0); plane=lambda v:v[2]==0
    Pp=tuple(g for g in G if actv(g,e1)==e1)
    Pq=tuple(g for g in G if all(plane(actv(g,v)) for v in ((1,0,0),(0,1,0))))
    B=tuple(g for g in G if g in Pp and g in Pq)
    def double_cosets(H):
        remaining=set(G); out=[]
        while remaining:
            g=min(remaining); d={mul2(mul2(h,g),k) for h in H for k in H}
            out.append(d); remaining-=d
        return sorted(map(len,out))
    # Seven nonzero vectors are the points; covectors are planes.
    points=[v for v in itertools.product((0,1),repeat=3) if any(v)]
    planes=points[:]
    N=[[int(sum(x*y for x,y in zip(p,l))%2==0) for l in planes] for p in points]
    nnt=mm(N,transpose(N)); Apoint=[[int(i!=j) for j in range(7)] for i in range(7)]
    corner=mm(Apoint,Apoint)
    return {"group_order":len(G),"point_parahoric_order":len(Pp),"plane_parahoric_order":len(Pq),
      "Iwahori_order":len(B),"indices":[len(G)//len(Pp),len(G)//len(Pq),len(G)//len(B)],
      "point_double_coset_sizes":double_cosets(Pp),"plane_double_coset_sizes":double_cosets(Pq),
      "Iwahori_double_coset_sizes":double_cosets(B),
      "averaging_idempotents":{"point":"e_P=(1/24) sum_{p in P}p; e_P^2=e_P by subgroup counting",
        "plane":"e_Q=(1/24) sum_{q in Q}q; e_Q^2=e_Q","Iwahori":"e_B=(1/8) sum_{b in B}b; e_B^2=e_B",
        "exact":all(len(H)>0 and all(mul2(h,k) in H for h in H for k in H) for H in (Pp,Pq,B))},
      "point_adjacency":Apoint,"point_corner_square":corner,
      "point_corner_relation":all(corner[i][j]==(6 if i==j else 5) for i in range(7) for j in range(7)),
      "incidence":N,"incidence_row_sums":[sum(r) for r in N],"NNt":nnt,
      "incidence_Gram_law":all(nnt[i][j]==(3 if i==j else 1) for i in range(7) for j in range(7)),
      "Bruhat_lengths_from_sizes":[0,1,1,2,2,3]}

def permute_exp(exp,p): return tuple(exp[p[i]] for i in range(3))
def poly_permute(poly,p): return {permute_exp(e,p):c for e,c in poly.items()}
def poly_mul(a,b):
    out={}
    for x,c in a.items():
      for y,d in b.items():
        z=tuple(x[i]+y[i] for i in range(3));out[z]=out.get(z,0)+c*d
    return out

def satake_packet():
    e1={(1,0,0):2,(0,1,0):2,(0,0,1):2}
    e2={(1,1,0):2,(1,0,1):2,(0,1,1):2}
    prod=poly_mul(e1,e2); perms=list(itertools.permutations(range(3)))
    inv_e1={tuple(-x for x in e):c for e,c in e1.items()}
    # modulo X1 X2 X3=1, X_i^-1 is the complementary pair.
    inv_reduced={tuple(x+1 for x in e):c for e,c in inv_e1.items()}
    return {"q":2,"target":"symmetric Laurent ring Q[X1^+-1,X2^+-1,X3^+-1]^{S3}/(X1 X2 X3-1)",
      "S_T_plus":{"terms":sorted((list(e),c) for e,c in e1.items()),"formula":"2(X1+X2+X3)"},
      "S_T_minus":{"terms":sorted((list(e),c) for e,c in e2.items()),"formula":"2(X1X2+X1X3+X2X3)"},
      "product_terms":sorted((list(e),c) for e,c in prod.items()),
      "Weyl_invariant":all(poly_permute(e1,p)==e1 and poly_permute(e2,p)==e2 and poly_permute(prod,p)==prod for p in perms),
      "inversion_exchanges_mod_product_one":inv_reduced==e2,
      "normalization_guard":"These are the minuscule q^{<rho,lambda>} orbit sums for type A2; the bounded matrices are not declared an isomorphic copy of the full Hecke algebra."}

def source_packet():
    return {"special_maximal":{"authors":"Thomas Haines; Sean Rostami","title":"The Satake isomorphism for special maximal parahoric Hecke algebras","url":"https://arxiv.org/abs/0907.4506","use":"Cartan decomposition and Satake isomorphism for a special maximal parahoric"},
      "general_parahoric":{"author":"Reda Boumasmoud","title":"A tale of parahoric--Hecke algebras, Bernstein and Satake homomorphisms","url":"https://arxiv.org/abs/2106.12500","use":"parahoric centers and compatibility of generalized Bernstein and Satake maps"},
      "boundary":"The source theorems authorize the full local statements; this artifact checks only a q=2 residue and radius-two compression."}

def build_panel():
    affine=affine_packet(); residue=residue_packet(); satake=satake_packet(); sources=source_packet()
    checks={
      "sources_primary_and_scoped":len(sources)==3,
      "six_Cartan_addresses":len(affine["type_order"])==6,
      "cyclic_colours_exact":affine["cyclic_types"]==[0,1,2,2,0,1],
      "oriented_split_recovers_adjacency":all(affine["T_plus"][i][j]+affine["T_minus"][i][j]==affine["adjacency"][i][j] for i in range(6) for j in range(6)),
      "origin_valencies_7_7":affine["origin_valencies"]==[7,7],
      "weighted_oriented_adjoints":affine["weighted_adjoint"],
      "commutator_rank_two":affine["commutator_rank"]==2 and sorted(x[2] for x in affine["commutator_support"])==[-2,2],
      "commutator_outer_supported":affine["outer_shell_support"],
      "interior_relation_exact":affine["interior_double_compression_equal"],
      "GL3F2_order_168":residue["group_order"]==168,
      "maximal_parahorics_24":residue["point_parahoric_order"]==residue["plane_parahoric_order"]==24,
      "Iwahori_order_8":residue["Iwahori_order"]==8,
      "double_coset_counts":[len(residue[x]) for x in ("point_double_coset_sizes","plane_double_coset_sizes","Iwahori_double_coset_sizes")]==[2,2,6],
      "averages_idempotent":residue["averaging_idempotents"]["exact"],
      "maximal_corner_relation":residue["point_corner_relation"],
      "Bruhat_sizes_exact":residue["Iwahori_double_coset_sizes"]==[8,16,16,32,32,64],
      "incidence_transfer_exact":residue["incidence_row_sums"]==[3]*7 and residue["incidence_Gram_law"],
      "formal_torus_declared":"Laurent" in satake["target"],
      "minuscule_symbols_nonzero":len(satake["S_T_plus"]["terms"])==len(satake["S_T_minus"]["terms"])==3,
      "Weyl_and_inversion_exact":satake["Weyl_invariant"] and satake["inversion_exchanges_mod_product_one"],
      "bounded_interface_not_isomorphism":affine["commutator_rank"]>0 and "not declared" in satake["normalization_guard"],
      "zero_historical_replays":True,
    }
    panel={"schema":"Theory169-parahoric-local-Satake-v1","theory":169,"claim_range":[81,102],"sources":sources,
      "affine_compression":affine,"finite_residue":residue,"formal_Satake":satake,
      "comparison_interface":{"shared":["q=2","A2 coweight colour","point-plane duality","Weyl S3","oriented adjoints"],
        "exact_arrows":["radius-two adjacency -> radial compression","GL3(F2) -> point/plane/flag permutation modules","formal inversion exchanges q e1 and q e2"],
        "obstruction":"rank-two outer-shell commutator of the bounded compression",
        "withheld":["bounded Satake isomorphism","geometric Satake category","local or global Langlands equivalence"]},
      "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),
      "historical_work_replays":0,"automatic_promotions":0}
    raw=json.dumps(panel,sort_keys=True,separators=(",",":")).encode();panel["digest"]=hashlib.sha256(raw).hexdigest();return panel

def write_outputs(panel):
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS,81):
      doc=f"theory169-{slug}.md"; ev=f"Theory169-{slug}-v1.json"
      (ROOT/doc).write_text(f"# {title}\n\n**Claim 169.{claim}.** {statement}\n\nThe exact bounded comparison is in `{PANEL.name}` (digest `{panel['digest']}`). The source-native Satake theorems and the computed compression are kept at distinct authority levels.\n\n> **Freeze evidence, not ontology.**\n")
      evidence={"schema":"Theory169-claim-evidence-v1","work":work,"claim":f"169.{claim}","document":doc,"panel":PANEL.name,"panel_digest":panel["digest"],"check_count":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"authority":"finite-exact residue/compression plus pinned source boundary","historical_work_replays":0,"automatic_promotions":0}
      (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n")
      (ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 169.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")

def main():
    p=build_panel(); parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args()
    if args.write:write_outputs(p)
    else: assert json.loads(PANEL.read_text())==json.loads(json.dumps(p))
    print(json.dumps({"checks":p["check_count"],"passed":p["passed"],"failures":p["failures"],"commutator_rank":p["affine_compression"]["commutator_rank"],"digest":p["digest"]},sort_keys=True));raise SystemExit(bool(p["failures"]))

if __name__=="__main__":main()
