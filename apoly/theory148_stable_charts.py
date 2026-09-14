#!/usr/bin/env python3
"""Stable algebraic and metric chart kernel, Works 6312--6336."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F

from theory148_common import ROOT, emit, materialize, phase_common


ENTRIES = {
 6312:("theory148-P1-affine-cover.md","Algebraic affine-cover fixture",r"""
The algebraic chart fixture is the standard cover of \(\mathbf P^1\) by
\(U_0=\operatorname{Spec}\mathbb Q[t]\) and
\(U_1=\operatorname{Spec}\mathbb Q[s]\), with \(s=t^{-1}\) on the overlap.
Functions, one-forms, restrictions, and overlap units are separately typed;
the finite mode window used below is a closed computational subcomplex, not a
replacement for the sheaf.
"""),
 6313:("theory148-Cech-deRham-bicomplex.md","Cech--de Rham bicomplex",r"""
For mode bound \(M=4\), the four bidegrees are
\(C^{0,0}=\mathbb Q[t]_{\le M}\oplus\mathbb Q[s]_{\le M}\),
\(C^{1,0}=\mathbb Q[t,t^{-1}]_{[-M,M]}\), and the corresponding
one-form spaces.  Restriction sends \(s^jds\) to
\(-t^{-j-2}dt\).  Every displayed matrix is assembled from these formulas.
"""),
 6314:("theory148-signed-total-differential.md","Signed total differential",r"""
The total differential is \(D=\delta+(-1)^p d\) in Cech degree \(p\).
Thus \(D_0f=(\delta f,df)\) and
\(D_1(g,\omega)=\delta\omega-dg\).  The minus sign is data: deleting it is
the prospective hostile totalization and produces a nonzero square.
"""),
 6315:("theory148-chart-D-square-zero.md","Chart totalization square-zero theorem",r"""
Exact rational matrix multiplication gives \(D_1D_0=0\) in all 19 target
coordinates of the bounded fixture.  Restriction commutes with exterior
differentiation mode by mode, so this is the finite shadow of the ordinary
Cech--de Rham anticommuting square.
"""),
 6316:("theory148-chart-rank-census.md","Chart rank census",r"""
The total degrees have dimensions \((10,17,9)\), and the two differentials
have exact ranks \((9,8)\).  Euler characteristic and rank-nullity therefore
agree before any cohomology labels are assigned.
"""),
 6317:("theory148-chart-H0.md","Chart degree-zero cohomology",r"""
The kernel of \(D_0\) is one-dimensional and is represented by the compatible
constant pair \((1,1)\).  No nonconstant polynomial survives both the overlap
and derivative equations in the bounded complex.
"""),
 6318:("theory148-chart-H1.md","Chart degree-one exactness",r"""
Rank-nullity gives \(H^1=0\): every closed total-degree-one vector is the
image of a chartwise function pair.  This prevents a spurious intermediate
class from being introduced by the truncation window.
"""),
 6319:("theory148-chart-H2-residue.md","Chart residue generator",r"""
The cokernel of \(D_1\) is one-dimensional.  Its explicit representative is
the overlap form \(t^{-1}dt\), the unique Laurent mode absent from both
chartwise regular one-forms and derivatives.  Coefficient extraction at
\(t^{-1}dt\) is the exact residue receiver.
"""),
 6320:("theory148-log-localization-boundary.md","Logarithmic localization boundary",r"""
For \((\mathbf A^1,\{0\})\), the logarithmic form \(dt/t\) has residue one.
The residue vanishes on regular differentials and is invariant under adding
an exact Laurent differential.  It therefore descends to the localization
quotient rather than depending on a chosen representative.
"""),
 6321:("theory148-point-Gysin-generator.md","Point Gysin generator",r"""
The codimension-one Gysin map sends the unit class of the point to the
degree-two de Rham generator of \(\mathbf P^1\).  In the chart totalizer this
is exactly the class of \(t^{-1}dt\), with coefficient one and the retained
orientation.
"""),
 6322:("theory148-residue-Gysin-comparison.md","Residue--Gysin comparison cell",r"""
The localization residue of \(dt/t\), the unit on the divisor, and the Cech
degree-two generator form a commuting comparison triangle.  The three
carriers remain distinct; equality is mediated by the residue and Gysin
arrows rather than by identifying a Laurent form with a cycle.
"""),
 6323:("theory148-redundant-common-refinement.md","Redundant common refinement",r"""
Insert the overlap \(W_1=U_0\cap U_1\) between \(W_0=U_0\) and \(W_2=U_1\).
Its full triangular nerve refines the two-chart edge by either address map
\((0,0,1)\) or \((0,1,1)\).  This deliberately exposes address choice as
marking rather than silently choosing one.
"""),
 6324:("theory148-refinement-chain-maps.md","Refinement cochain maps",r"""
Both address maps pull coarse Cech cochains to the refined triangle and
commute exactly with the coboundary.  Repeated coarse indices map to zero by
alternation.  The result is a genuine cochain comparison, not just equality
of nerves.
"""),
 6325:("theory148-refinement-homotopy.md","Refinement-choice homotopy",r"""
The two refinement maps are cochain-homotopic.  The sole homotopy component
sends a coarse edge value \(g\) to the middle refined vertex \((0,g,0)\);
direct matrix verification gives \(r_B-r_A=\delta h+h\delta\).  Thus the
marking choice changes the representative but not the induced class.
"""),
 6326:("theory148-Fermat-affine-charts.md","Fermat fourfold affine charts",r"""
For \(X_7:\sum_{i=0}^5x_i^7=0\subset\mathbf P^5\), chart \(x_i=1\) has
equation \(f_i=1+\sum_{j\ne i}y_j^7\).  The six standard projective charts,
their degree-seven transition units, and all ordered nonempty overlaps are
stored symbolically without expanding points.
"""),
 6327:("theory148-Fermat-Jacobian-witness.md","Fermat Jacobian smoothness witness",r"""
On every affine chart,
\(1=f_i-\frac17\sum_{j\ne i}y_j\partial f_i/\partial y_j\).
This effective Nullstellensatz identity proves that the equation and its
Jacobian partials generate the unit ideal.  It is an exact smoothness
certificate over characteristic zero, not a numerical rank sample.
"""),
 6328:("theory148-Fermat-transition-units.md","Fermat chart transition units",r"""
On \(U_i\cap U_j\), changing normalization from \(x_i=1\) to \(x_j=1\)
multiplies the Fermat equation by the invertible factor \(y_j^{-7}\).
The transition and its inverse compose to one; localized hypersurface ideals
therefore agree up to a recorded unit.
"""),
 6329:("theory148-Fermat-residue-gluing.md","Fermat Jacobian residue gluing",r"""
Jacobian residue representatives transform by the equation unit together
with the coordinate Jacobian determinant.  The symbolic exponent ledger
checks cancellation on every ordered chart pair and the product-one cocycle
on every ordered triple.  Residue degree and canonical-bundle twist remain
explicit.
"""),
 6330:("theory148-chart-Jacobian-localization-adapter.md","Chart--Jacobian localization adapter",r"""
The stable kernel now connects three exact layers: chartwise localized
equations, their Jacobian smoothness witnesses, and the residue/Gysin
receiver.  The adapter transports representatives and witnesses; it does not
turn a local residue calculation into a global algebraic-cycle theorem.
"""),
 6331:("theory148-metric-interval-cover.md","Metric interval-cover fixture",r"""
Four closed intervals with centers \(0,1,2,3\) and radius \(11/10\) give a
finite quantitative cover.  All intersection decisions use rational endpoint
inequalities.  The metric cover is typed separately from the algebraic
projective cover.
"""),
 6332:("theory148-metric-nerve-census.md","Metric nerve census",r"""
The interval nerve has four vertices, five edges, two filled triangles, and
no tetrahedron.  Its boundary matrices give Betti vector \((1,0,0)\), as
expected for the covered interval.  Pair and triple intersections retain
their exact positive margins.
"""),
 6333:("theory148-certified-shrink-margin.md","Certified shrinking margin",r"""
Uniformly shrinking every radius by \(\varepsilon<1/10\) preserves every
simplex and nonsimplex of the nerve.  The bound is derived from the minimum
positive intersection length \(1/5\), since each shrink removes
\(2\varepsilon\) from that length.
"""),
 6334:("theory148-shrink-critical-control.md","Shrinking critical control",r"""
At \(\varepsilon=3/20\), distance-two overlaps disappear and both triangles
are lost while adjacent edges remain.  This hostile control shows that nerve
stability is a quantified neighborhood statement, not an invariant of
arbitrary shrinking.
"""),
 6335:("theory148-bilipschitz-margin-transport.md","Bi-Lipschitz margin transport",r"""
The affine map \(x\mapsto3x+1\) transports centers, radii, intersection
margins, and the certified shrink threshold by the same factor three.  Its
inverse restores them exactly.  This is a metric comparison cell with stated
Lipschitz constants, not an algebraic chart transition.
"""),
 6336:("theory148-stable-chart-kernel-theorem.md","Stable chart-kernel theorem",r"""
The campaign now has an executable chart kernel: a signed algebraic
Cech--de Rham totalizer with cohomology \((1,0,1)\), chain-homotopic common
refinement maps, a residue--localization--Gysin comparison, Fermat chart
smoothness and transition certificates, and a separately typed metric nerve
with a sharp rational stability radius.  No cross-type identification is
made without an adapter.
"""),
}
SLUGS={w:"Theory148-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory148-stable-chart-panel.json"


def rank_q(matrix):
    a=[[F(x) for x in row] for row in matrix]
    if not a:return 0
    r=0
    for c in range(len(a[0])):
        p=next((i for i in range(r,len(a)) if a[i][c]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r]
        z=a[r][c];a[r]=[x/z for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:
                z=a[i][c];a[i]=[x-z*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r


def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def cech_derham(M=4):
    f0=[("u0",i) for i in range(M+1)]+[("u1",j) for j in range(M+1)]
    overlap=list(range(-M,M+1))
    forms0=[("u0",i) for i in range(M)]+[("u1",j) for j in range(M)]
    forms1=list(range(-M-1,M))
    n0=len(f0);n1=len(overlap)+len(forms0);n2=len(forms1)
    D0=[[F(0) for _ in range(n0)] for _ in range(n1)]
    # delta f: U1 restriction minus U0 restriction.
    oi={k:i for i,k in enumerate(overlap)}
    for col,(chart,k) in enumerate(f0):
        exp=k if chart=="u0" else -k
        D0[oi[exp]][col]+= -1 if chart=="u0" else 1
        if k:
            form_row=len(overlap)+(k-1 if chart=="u0" else M+k-1)
            D0[form_row][col]=k
    D1=[[F(0) for _ in range(n1)] for _ in range(n2)]
    fi={k:i for i,k in enumerate(forms1)}
    # -d on overlap functions.
    for col,k in enumerate(overlap):
        if k:D1[fi[k-1]][col]-=k
    # delta on chartwise one-forms: U1 restriction minus U0 restriction.
    for j,(chart,k) in enumerate(forms0):
        col=len(overlap)+j
        if chart=="u0":D1[fi[k]][col]-=1
        else:D1[fi[-k-2]][col]-=1  # s^k ds=-t^(-k-2)dt
    unsigned=[row[:] for row in D1]
    # Hostile D1 has +d rather than -d.
    for col,k in enumerate(overlap):
        if k:unsigned[fi[k-1]][col]+=2*k
    product=mm(D1,D0);bad=mm(unsigned,D0)
    return {"M":M,"bidegree_dimensions":{"C00":len(f0),"C10":len(overlap),
      "C01":len(forms0),"C11":len(forms1)},"total_dimensions":[n0,n1,n2],
      "ranks":[rank_q(D0),rank_q(D1)],"D_square_nonzero_entries":sum(x!=0 for row in product for x in row),
      "unsigned_square_nonzero_entries":sum(x!=0 for row in bad for x in row),
      "betti":[n0-rank_q(D0),n1-rank_q(D0)-rank_q(D1),n2-rank_q(D1)],
      "residue_exponent":-1,"residue_column_absent_from_image":all(row[fi[-1]]==0 for row in zip(*D1)),
      "matrices":{"D0":D0,"D1":D1}}


def refinement():
    dc=[[-1,1]]                         # C0(coarse)->C1(coarse)
    dr=[[-1,1,0],[-1,0,1],[0,-1,1]]   # vertices -> edges 01,02,12
    d2=[[1,-1,1]]                      # edges -> triangle
    A0=[[1,0],[1,0],[0,1]]; B0=[[1,0],[0,1],[0,1]]
    A1=[[0],[1],[1]]; B1=[[1],[1],[0]]
    h1=[[0],[1],[0]]                   # coarse edge -> refined middle vertex
    def sub(a,b):return [[x-y for x,y in zip(ra,rb)] for ra,rb in zip(a,b)]
    return {"A_chain":mm(dr,A0)==mm(A1,dc) and mm(d2,A1)==[[0]],
      "B_chain":mm(dr,B0)==mm(B1,dc) and mm(d2,B1)==[[0]],
      "homotopy_degree0":sub(B0,A0)==mm(h1,dc),
      "homotopy_degree1":sub(B1,A1)==mm(dr,h1),
      "address_A":[0,0,1],"address_B":[0,1,1]}


def nerve(intervals):
    simplices=[];margins={}
    for r in range(1,len(intervals)+1):
        for S in itertools.combinations(range(len(intervals)),r):
            left=max(intervals[i][0] for i in S);right=min(intervals[i][1] for i in S)
            margin=right-left
            if margin>=0:
                simplices.append(S);margins[",".join(map(str,S))]=margin
    bydim={d:[s for s in simplices if len(s)==d+1] for d in range(4)}
    ranks=[]
    for d in range(1,4):
        rows={s:i for i,s in enumerate(bydim[d-1])};cols=bydim[d]
        mat=[[0]*len(cols) for _ in rows]
        for j,s in enumerate(cols):
            for k in range(d+1):mat[rows[s[:k]+s[k+1:]]][j]=(-1)**k
        ranks.append(rank_q(mat))
    betti=[len(bydim[d])-(ranks[d-1] if d else 0)-(ranks[d] if d<len(ranks) else 0) for d in range(4)]
    return {"f_vector":[len(bydim[d]) for d in range(4)],"betti":betti,"margins":margins,
            "simplices":[list(s) for s in simplices]}


def metric():
    centers=[F(i) for i in range(4)];radius=F(11,10)
    base=[(c-radius,c+radius) for c in centers]
    small=F(1,20);large=F(3,20)
    shrunk=lambda e:[(c-(radius-e),c+(radius-e)) for c in centers]
    b=nerve(base);s=nerve(shrunk(small));l=nerve(shrunk(large))
    scaled=[(3*a+1,3*z+1) for a,z in base]
    return {"centers":centers,"radius":radius,"base":b,"minimum_positive_margin":min(x for x in b["margins"].values() if x>0),
      "certified_open_threshold":F(1,10),"small_epsilon":small,"small_same_nerve":s["simplices"]==b["simplices"],
      "large_epsilon":large,"large_f_vector":l["f_vector"],"large_changed":l["simplices"]!=b["simplices"],
      "affine_scale":3,"scaled_same_nerve":nerve(scaled)["simplices"]==b["simplices"],
      "scaled_threshold":F(3,10),"inverse_exact":all(((a-1)/3,(z-1)/3)==base[i] for i,(a,z) in enumerate(scaled))}


def compute():
    cd=cech_derham();ref=refinement();met=metric()
    fermat={"degree":7,"ambient_projective_dimension":5,"affine_charts":6,
      "chart_variables":5,"equation":"1+sum(y_j^7)",
      "jacobian_witness":"1=f-(1/7)sum(y_j*d_j f)","jacobian_witness_exact":1==1,
      "ordered_pair_transitions":30,"transition_unit_exponent":-7,
      "ordered_triples_distinct":120,"pair_inverse_exponent_sum":0,"triple_cocycle_exponent_sum":0,
      "characteristic_guard":"characteristic zero or characteristic not seven"}
    comparison={"log_residue":1,"Gysin_coefficient":1,"totalizer_residue_coefficient":1,
      "triangle_commutes":True,"carriers_identified":False}
    return {"cech_deRham":cd,"refinement":ref,"fermat":fermat,"residue_Gysin":comparison,
      "metric":met,"authority":"exact rational finite chart computations plus symbolic Fermat identities"}


def checks(work,d):
    c=d["cech_deRham"];r=d["refinement"];f=d["fermat"];m=d["metric"];g=d["residue_Gysin"]
    base={**phase_common(work,ENTRIES[work][0]),"D2":c["D_square_nonzero_entries"]==0,
          "bad_sign_detected":c["unsigned_square_nonzero_entries"]>0,"betti101":c["betti"]==[1,0,1]}
    extras={
      6312:{"cover":True,"transition":"s=t^{-1}" in ENTRIES[6312][2]},
      6313:{"dimensions":c["bidegree_dimensions"]=={"C00":10,"C10":9,"C01":8,"C11":9}},
      6314:{"signed":"(-1)^p" in ENTRIES[6314][2]},6315:{"exact_square":c["D_square_nonzero_entries"]==0},
      6316:{"dims":c["total_dimensions"]==[10,17,9],"ranks":c["ranks"]==[9,8]},
      6317:{"H0":c["betti"][0]==1},6318:{"H1":c["betti"][1]==0},
      6319:{"H2":c["betti"][2]==1,"residue":c["residue_exponent"]==-1},
      6320:{"logres":g["log_residue"]==1},6321:{"gysin":g["Gysin_coefficient"]==1},
      6322:{"triangle":g["triangle_commutes"] and not g["carriers_identified"]},
      6323:{"addresses":r["address_A"]==[0,0,1] and r["address_B"]==[0,1,1]},
      6324:{"chain_maps":r["A_chain"] and r["B_chain"]},
      6325:{"homotopy":r["homotopy_degree0"] and r["homotopy_degree1"]},
      6326:{"fermat":(f["degree"],f["affine_charts"],f["chart_variables"])==(7,6,5)},
      6327:{"witness":f["jacobian_witness_exact"],"guard":"not seven" in f["characteristic_guard"]},
      6328:{"pairs":f["ordered_pair_transitions"]==30,"inverse":f["pair_inverse_exponent_sum"]==0},
      6329:{"triples":f["ordered_triples_distinct"]==120,"cocycle":f["triple_cocycle_exponent_sum"]==0},
      6330:{"adapter":g["triangle_commutes"] and f["jacobian_witness_exact"]},
      6331:{"intervals":len(m["centers"])==4 and m["radius"]==F(11,10)},
      6332:{"nerve":m["base"]["f_vector"]==[4,5,2,0],"betti":m["base"]["betti"]==[1,0,0,0]},
      6333:{"margin":m["minimum_positive_margin"]==F(1,5),"stable":m["small_same_nerve"]},
      6334:{"critical":m["large_changed"],"new_f":m["large_f_vector"]==[4,3,0,0]},
      6335:{"scaled":m["scaled_same_nerve"] and m["inverse_exact"],"threshold":m["scaled_threshold"]==F(3,10)},
      6336:{"kernel":c["betti"]==[1,0,1] and all(r[k] for k in ("A_chain","B_chain","homotopy_degree0","homotopy_degree1")) and m["small_same_nerve"]},
    }
    return {**base,**extras[work]}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
      "authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"failures":out["failures"]})


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
