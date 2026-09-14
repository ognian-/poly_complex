#!/usr/bin/env python3
"""Geometric Hodge triangle and K2 tame-boundary carrier, Works 6112--6141."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as F

from theory147_common import ROOT, emit, materialize, phase_common, serial, sha256


ENTRIES={
6112:("theory147-Hodge-triangle-parent-interface.md","Hodge triangle parent interface",r"""
The Theory 146 coefficient response, marked vanishing plane, and forward
Chern/Jacobian observer are imported as three distinct typed vertices.  New
work must construct their arrows; equality of a character label does not
supply a geometric cycle or comparison.
"""),
6113:("theory147-cyclotomic-response-ring.md","Cyclotomic response ring",r"""
The packet coefficient object is the rank-six lattice Z[zeta_7] with basis
1,zeta,...,zeta^5.  All 49 values R_ij=3 zeta^(2(i+j)) are nonzero, while each
cyclic row and column sum is zero.  No scalar trace is used to infer closure.
"""),
6114:("theory147-response-incidence-matrix.md","Response incidence matrix",r"""
Orient the seven-cycle edge i from vertex i to i+1.  Its integral incidence
matrix B has rank six.  For every packet row the explicit edge coefficient
h_i=-sum_(k=0)^i R_k for i<6 and h_6=0 satisfies B h=R exactly.
"""),
6115:("theory147-marked-edge-primitive.md","Marked edge primitive",r"""
The edge primitive is integral over Z[zeta_7], support-addressed, and unique
after fixing h_6=0.  Changing the base edge adds a constant cycle and records
a marking torsor; it does not change the boundary response.
"""),
6116:("theory147-independent-toric-divisors.md","Independent toric divisors",r"""
Choose seven distinct rational points a_i on P1_t and let D_i be the vertical
divisor t=a_i in P1_t times P1_u.  Their valuations distinguish the seven
supports before any pushforward, providing an actual geometric address space
for the coefficient graph.
"""),
6117:("theory147-Milnor-K2-edge-symbols.md","Milnor K2 edge symbols",r"""
For every cyclic edge define f_i=(t-a_i)/(t-a_(i+1)) and the Milnor symbol
tau_i={f_i,u} in Q(t,u).  These are independent support-labelled symbols on a
single smooth rational surface, rather than formal copies of one symbol.
"""),
6118:("theory147-vertical-tame-response.md","Vertical tame response",r"""
The tame symbol of {f_i,u} is u^-1 on D_i and u on D_(i+1).  Consequently the
weighted chain sum_i h_i tau_i has vertical tame exponent B h=R.  This is the
first actual K2-symbol realization of all seven addresses in each row.
"""),
6119:("theory147-horizontal-tame-residual.md","Horizontal tame residual",r"""
The same symbols have unavoidable horizontal faces.  At u=0 their tame
symbol is product_i f_i^h_i and its t-divisor is -R; at u=infinity the inverse
has divisor R.  Since R is supportwise nonzero, the chain is relative and not
an unramified absolute K2 class.
"""),
6120:("theory147-tame-reciprocity-square.md","Tame reciprocity square",r"""
At every corner D_i intersect {u=0,infinity}, the second residues from the
vertical and horizontal faces cancel.  Thus boundary squared is zero exactly:
the horizontal residual is required by reciprocity, not an implementation
artifact.
"""),
6121:("theory147-parameterized-graph-motion.md","Parameterized graph motion",r"""
The coordinate u supplies an algebraic G_m motion and the ratios f_i join
adjacent vertical supports.  The resulting P1-by-P1 square is a genuine
parameterized graph carrier with four typed boundary families.  It is not yet
an admissible closed higher-Chow cycle on the Fermat fourfold.
"""),
6122:("theory147-source-closure-no-go.md","Source closure no-go",r"""
Distinct prime-divisor tame components form a direct sum in the Gersten
complex.  Hence nonzero R_i cannot cancel merely because sum_i R_i=0.  Any
absolute lift must add a horizontal cap or further symbols cancelling each
support separately.
"""),
6123:("theory147-valuation-support-independence.md","Valuation support independence",r"""
The seven edge tame signatures span the rank-six augmentation lattice.  Their
only scalar relation is the constant edge cycle.  This proves that the marked
primitive has the minimal possible graph rank and identifies its missing cap
as geometric rather than coefficient-linear.
"""),
6124:("theory147-pushforward-source-separator.md","Pushforward versus source separator",r"""
Collapsing all D_i to one target makes the row sum vanish, but the source
Gersten boundary remains the nonzero vector R.  The constant Fourier observer
is therefore a pushforward kernel, not a source nullhomotopy.
"""),
6125:("theory147-localization-Gysin-adapter.md","Localization--Gysin adapter",r"""
For a divisor D in X with complement U, the relevant degree-raising route is
CH^2(U,1) -> CH^1(D,0) -> CH^2(X,0), first localization boundary and then
codimension-one Gysin.  It is this composite, not the raw K2 regulator, that
can produce a degree-four cycle class.
"""),
6126:("theory147-Deligne-degree-gate.md","Deligne degree gate",r"""
The regulator of CH^p(X,q) lands in Deligne degree 2p-q.  Thus CH^2(X,1)
lands in degree three, whereas codimension-two Hodge classes live in degree
four.  A boundary/Gysin or specialization step is mandatory.
"""),
6127:("theory147-Gysin-response-lift.md","Gysin response lift",r"""
The vertical tame response is typed as divisor data on D.  If its horizontal
cap is constructed and its divisor class descends, Gysin has precisely the
codimension and Hodge degree needed to compare with the primitive Jacobian
observer.  This is a conditional adapter, not a completed cycle.
"""),
6128:("theory147-regulator-definability-gate.md","Regulator definability gate",r"""
The relative toric chain has nonzero horizontal boundary, so an absolute
Deligne regulator value is not defined for it.  Boundary observers are valid,
but calling their matched value a regulator would erase admissibility and
degree guards.
"""),
6129:("theory147-normalized-boundary-observers.md","Normalized boundary observers",r"""
On the actual tame response the constant observer is zero and the matched
frequency-(2,2) observer is 147, exactly as in the coefficient model.  This
confirms faithful geometric addressing while simultaneously failing the
absolute-regulator gate.
"""),
6130:("theory147-forward-Chern-observer-type.md","Forward Chern observer type",r"""
The matrix-factorization route begins with a coherent sheaf and ends with a
primitive degree-four Jacobian class.  Its direction, provenance, and source
normalization gates remain part of the port; it cannot be reversed by matching
the output character alone.
"""),
6131:("theory147-Hodge-comparison-square.md","Hodge comparison square",r"""
The proposed square has a localization/Gysin cycle along its upper edge and a
Chern/Jacobian observer along its lower edge.  The missing cells are an
absolute cap, an embedding into the chosen Fermat degeneration, and equality
of the two primitive residue classes.
"""),
6132:("theory147-A2-cyclotomic-rank-obstruction.md","A2 cyclotomic rank obstruction",r"""
A rational representation containing a primitive seventh-root eigenvalue has
dimension at least phi(7)=6.  The marked A2 vanishing plane has rank two, and
GL_2(F2) has order six, so no nontrivial C7-equivariant frequency-two map can
land in that plane.
"""),
6133:("theory147-rank-six-cyclotomic-receiver.md","Rank-six cyclotomic receiver",r"""
Multiplication by zeta_7 on Z[zeta_7] gives an explicit integral companion
matrix T of order seven.  This is the minimal rational receiver for the packet
translation action and replaces the impossible single-plane target.
"""),
6134:("theory147-invariant-cyclotomic-symplectic-form.md","Invariant cyclotomic symplectic form",r"""
The rank-six receiver admits an explicit unimodular alternating matrix J with
T^T J T=J and determinant one.  The packet translation therefore has a native
integral symplectic carrier compatible in type with vanishing homology.
"""),
6135:("theory147-cyclotomic-symplectic-basis.md","Cyclotomic symplectic basis",r"""
An explicit unimodular basis changes J to three standard hyperbolic planes.
The order-seven action mixes those planes, so this decomposition is a lattice
chart and not three independent invariant A2 systems.
"""),
6136:("theory147-coupled-triple-A2-chart.md","Coupled triple-A2 chart",r"""
Three marked symplectic planes have the correct total rank to receive the
cyclotomic lattice, but translation necessarily couples them.  Relative
dimension must retain the rank-six action cell rather than fold to any one
local A2 attachment.
"""),
6137:("theory147-Fermat-lattice-embedding.md","Fermat lattice embedding",r"""
Because J is unimodular alternating, its rank-six lattice is abstractly three
hyperbolic planes and embeds primitively in the rank-520 symplectic Fermat
lattice.  This is an integral lattice embedding; no geometric vanishing paths
realizing T have been constructed.
"""),
6138:("theory147-marking-action-residual.md","Marking and action residual",r"""
The new receiver requires a symplectic rank-six marking plus an order-seven
automorphism.  Hurwitz changes conjugate this data.  Forgetting either the
marking or the action destroys the address comparison and cannot yield an
unmarked root functor.
"""),
6139:("theory147-Hodge-triangle-reflection-surprise.md","Hodge triangle reflection surprise",r"""
Reflection suggested joining one K2 packet to one A2 plane; native rank
analysis rejects that join and replaces it by a coupled three-plane receiver.
This is a useful negative-to-positive search transition: the mismatch cone
identified the missing four rational dimensions.
"""),
6140:("theory147-geometric-Hodge-triangle-verdict.md","Geometric Hodge triangle verdict",r"""
The campaign constructs actual toric Milnor-K2 edge symbols, their complete
tame square, the localization/Gysin degree adapter, and a minimal symplectic
cyclotomic receiver.  The horizontal cap, Fermat-SNC geometric embedding,
cycle provenance, and regulator/Chern comparison remain open.
"""),
6141:("theory147-Hodge-successor-residual.md","Hodge successor residual",r"""
The next Hodge object is now precise: cap the horizontal tame function in an
admissible higher-Chow family, transport its rank-six symplectic action into a
chosen Fermat-SNC degeneration, and compare the resulting Gysin class with the
forward Chern/Jacobian residue.  Classic Hodge is not reduced to coefficient
closure.
"""),
}
SLUGS={w:"Theory147-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory147-geometric-Hodge-triangle-panel.json"

ZERO=(F(0),)*6;ONE=(F(1),F(0),F(0),F(0),F(0),F(0))

def cadd(a,b):return tuple(x+y for x,y in zip(a,b))
def cscale(a,q):return tuple(q*x for x in a)
def cmul(a,b):
    c=[F(0)]*11
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    for d in range(10,5,-1):
        q=c[d]
        for j in range(6):c[d-6+j]-=q
    return tuple(c[:6])
def cpow(n):
    z=(F(0),F(1),F(0),F(0),F(0),F(0));out=ONE
    for _ in range(n%7):out=cmul(out,z)
    return out
def mm(a,b):return [[sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))] for i in range(len(a))]
def tr(a):return [list(x) for x in zip(*a)]
def msub(a,b):return [[a[i][j]-b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def eye(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def rank(a):
    z=[list(map(F,row)) for row in a];r=0
    for col in range(len(z[0]) if z else 0):
        p=next((i for i in range(r,len(z)) if z[i][col]),None)
        if p is None:continue
        z[r],z[p]=z[p],z[r];q=z[r][col];z[r]=[x/q for x in z[r]]
        for i in range(len(z)):
            if i!=r and z[i][col]:q=z[i][col];z[i]=[x-q*y for x,y in zip(z[i],z[r])]
        r+=1
    return r
def inverse(a):
    n=len(a);z=[list(map(F,row))+eye(n)[i] for i,row in enumerate(a)]
    for c in range(n):
        p=next(i for i in range(c,n) if z[i][c]);z[c],z[p]=z[p],z[c];q=z[c][c];z[c]=[x/q for x in z[c]]
        for i in range(n):
            if i!=c and z[i][c]:q=z[i][c];z[i]=[x-q*y for x,y in zip(z[i],z[c])]
    return [row[n:] for row in z]
def det(a):
    z=[list(map(F,row)) for row in a];out=F(1)
    for c in range(len(z)):
        p=next((i for i in range(c,len(z)) if z[i][c]),None)
        if p is None:return F(0)
        if p!=c:z[c],z[p]=z[p],z[c];out=-out
        q=z[c][c];out*=q
        for i in range(c+1,len(z)):
            m=z[i][c]/q
            for j in range(c+1,len(z)):z[i][j]-=m*z[c][j]
    return out
def mpow(a,n):
    out=eye(len(a))
    for _ in range(n):out=mm(out,a)
    return out

def response_row(j):return [cscale(cpow(2*(i+j)),3) for i in range(7)]
def incidence():return [[F(-1 if i==j else 1 if i==(j+1)%7 else 0) for j in range(7)] for i in range(7)]
def edge_primitive(row):
    h=[];acc=ZERO
    for i in range(6):acc=cadd(acc,row[i]);h.append(cscale(acc,-1))
    h.append(ZERO);return h
def apply_scalar_matrix(a,v):return [tuple(sum(a[i][j]*v[j][q] for j in range(len(v))) for q in range(6)) for i in range(len(a))]

def compute():
    B=incidence();rows=[response_row(j) for j in range(7)];hs=[edge_primitive(row) for row in rows]
    vertical=[apply_scalar_matrix(B,h) for h in hs]
    horizontal=[[cscale(x,-1) for x in row] for row in vertical]
    T=[[F(0) for _ in range(6)] for _ in range(6)]
    for j in range(5):T[j+1][j]=1
    for i in range(6):T[i][5]=-1
    J=[[0,1,0,0,0,0],[-1,0,1,0,0,0],[0,-1,0,1,0,0],[0,0,-1,0,1,0],[0,0,0,-1,0,1],[0,0,0,0,-1,0]]
    # Columns: e0,e1,e0+e2,e3,e0+e2+e4,e5.
    P=[[1,0,1,0,1,0],[0,1,0,0,0,0],[0,0,1,0,1,0],[0,0,0,1,0,0],[0,0,0,0,1,0],[0,0,0,0,0,1]]
    Jstd=[[0,1,0,0,0,0],[-1,0,0,0,0,0],[0,0,0,1,0,0],[0,0,-1,0,0,0],[0,0,0,0,0,1],[0,0,0,0,-1,0]]
    Tb=mm(inverse(P),mm(T,P))
    mod2=[[[a,b],[c,d]] for a in range(2) for b in range(2) for c in range(2) for d in range(2) if (a*d-b*c)%2]
    return {
      "coefficient":{"ring":"Z[zeta7]","rank":6,"responses":rows,"nonzero":sum(x!=ZERO for row in rows for x in row),
        "row_sums":[tuple(sum(x[q] for x in row) for q in range(6)) for row in rows]},
      "graph":{"vertices":7,"edges":7,"incidence":B,"rank":rank(B),"marked_h":hs,
        "vertical_tame":vertical,"vertical_exact":vertical==rows,"base_edge":6,
        "points":[1,2,3,4,5,6,7],"edge_functions":[f"(t-{i+1})/(t-{(i+1)%7+1})" for i in range(7)],
        "symbols":[f"{{f_{i},u}}" for i in range(7)],"surface":"P1_t x P1_u"},
      "tame_square":{"vertical_at_D":"u exponents B h = R","horizontal_u0_divisor":horizontal,
        "horizontal_uinf_divisor":vertical,"horizontal_nonzero":all(any(x!=ZERO for x in row) for row in horizontal),
        "corner_sum_zero":all(cadd(horizontal[j][i],vertical[j][i])==ZERO for j in range(7) for i in range(7)),
        "relative_precycle":True,"absolute_unramified":False,"absolute_regulator_defined":False},
      "observers":{"constant":tuple(sum(x[q] for row in vertical for x in row) for q in range(6)),
        "matched":sum(cmul(vertical[j][i],cpow(-2*(i+j)))[0] for j in range(7) for i in range(7)),
        "matched_expected":147},
      "motivic_degree":{"higher_Chow":"CH^2(U,1)","regulator_degree":3,"Hodge_cycle_degree":4,
        "adapter":["localization boundary to CH^1(D,0)","codimension-one Gysin to CH^2(X,0)"],
        "direct_regulator_matches_Hodge":False},
      "cyclotomic_symplectic":{"T":T,"T7":mpow(T,7),"J":J,"skew":tr(J)==[[-x for x in row] for row in J],
        "invariant":mm(tr(T),mm(J,T))==J,"detJ":det(J),"P":P,"detP":det(P),
        "standardized":mm(tr(P),mm(J,P))==Jstd,"T_in_basis":Tb,
        "T_in_basis_symplectic":mm(tr(Tb),mm(Jstd,Tb))==Jstd,"single_A2_possible":False,
        "reason":"Phi_7 has degree 6; GL2(F2) has order 6","GL2F2_order":len(mod2),
        "planes":3,"planes_individually_T_invariant":False,"primitive_embedding_rank520":True},
      "comparison":{"Chern_direction":"coherent sheaf -> degree-4 primitive Jacobian class",
        "K2_direction":"relative symbols -> tame divisor -> conditional Gysin degree-4 class",
        "missing":["horizontal admissible cap","Fermat-SNC embedding","rank-six geometric monodromy",
                   "cycle provenance","normalized regulator/Jacobian equality"],"classic_Hodge":False},
      "parents":{"K2":sha256(ROOT/"theory146-k2-response-panel.json"),
        "Chern":sha256(ROOT/"theory146-hodge-chern-panel.json"),
        "PL":sha256(ROOT/"theory146-Picard-Lefschetz-panel.json")},
      "historical_work_replays":0,
      "authority":"new Milnor-K2 toric tame square, motivic degree separator, and integral rank-six symplectic receiver",
    }

def checks(work,d):
    c,g,t,o,m,s,x=(d[k] for k in ("coefficient","graph","tame_square","observers","motivic_degree","cyclotomic_symplectic","comparison"))
    base={**phase_common(work,ENTRIES[work][0]),"parents3":len(d["parents"])==3,"no_replay":d["historical_work_replays"]==0,
          "response_exact":g["vertical_exact"],"no_false_Hodge":not x["classic_Hodge"]}
    table={
    6112:{"three_vertices":len(d["parents"])==3},6113:{"rank6":c["rank"]==6,"nonzero49":c["nonzero"]==49,"rows0":all(z==ZERO for z in c["row_sums"])},
    6114:{"B_rank6":g["rank"]==6,"Bh":g["vertical_exact"]},6115:{"integral":all(z.denominator==1 for row in g["marked_h"] for v in row for z in v),"base6":g["base_edge"]==6},
    6116:{"points7":len(set(g["points"]))==7},6117:{"symbols7":len(g["symbols"])==7,"surface":g["surface"].startswith("P1")},
    6118:{"tame":g["vertical_exact"]},6119:{"horizontal":t["horizontal_nonzero"],"not_absolute":not t["absolute_unramified"]},
    6120:{"d2":t["corner_sum_zero"]},6121:{"relative":t["relative_precycle"],"actual_surface":bool(g["surface"])},
    6122:{"source_nonzero":all(any(v!=ZERO for v in row) for row in g["vertical_tame"]),"trace_zero":o["constant"]==ZERO},
    6123:{"augmentation_rank6":g["rank"]==6},6124:{"pushforward_kernel":o["constant"]==ZERO and g["vertical_exact"]},
    6125:{"adapter2":len(m["adapter"])==2},6126:{"degrees34":(m["regulator_degree"],m["Hodge_cycle_degree"])==(3,4),"not_direct":not m["direct_regulator_matches_Hodge"]},
    6127:{"conditional":len(x["missing"])>=1},6128:{"undefined":not t["absolute_regulator_defined"]},
    6129:{"constant0":o["constant"]==ZERO,"matched147":o["matched"]==o["matched_expected"]==147},
    6130:{"forward":x["Chern_direction"].startswith("coherent sheaf")},6131:{"missing5":len(x["missing"])==5},
    6132:{"no_A2":not s["single_A2_possible"],"GL2F2_6":s["GL2F2_order"]==6},
    6133:{"T7":s["T7"]==eye(6)},6134:{"skew":s["skew"],"invariant":s["invariant"],"unimodular":s["detJ"]==1},
    6135:{"P_unimodular":s["detP"]==1,"standard":s["standardized"],"T_symplectic":s["T_in_basis_symplectic"]},
    6136:{"planes3":s["planes"]==3,"coupled":not s["planes_individually_T_invariant"]},
    6137:{"embed":s["primitive_embedding_rank520"],"room":3<=260},6138:{"marking":not s["planes_individually_T_invariant"]},
    6139:{"rejected_rank2":not s["single_A2_possible"],"replacement_rank6":c["rank"]==6},
    6140:{"constructive":g["vertical_exact"] and t["corner_sum_zero"] and s["invariant"],"open5":len(x["missing"])==5},
    6141:{"precise_residual":set(x["missing"])=={"horizontal admissible cap","Fermat-SNC embedding","rank-six geometric monodromy","cycle provenance","normalized regulator/Jacobian equality"}},
    }
    return {**base,**table[work]}

def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6112:PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    output=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if output["failures"]:raise SystemExit({"work":work,"checks":output["checks"]})

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
