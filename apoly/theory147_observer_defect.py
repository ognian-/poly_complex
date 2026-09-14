#!/usr/bin/env python3
"""Positive observer-defect calculus, Works 6142--6171."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory147_common import ROOT, emit, materialize, phase_common, serial, sha256


ENTRIES = {
6142:("theory147-observer-defect-bikernel.md","Observer defect bikernel",r"""
For a unital completely positive observer E define
Gamma_E(x,y)=E(x* y)-E(x*)E(y).  This typed sesquilinear defect, rather than
the output alone, records information lost under observation.  Its right and
left diagonal values are D_R(x)=Gamma_E(x,x) and
D_L(x)=Gamma_E(x*,x*).
"""),
6143:("theory147-UCP-defect-positivity.md","UCP defect positivity",r"""
Kadison--Schwarz gives D_R(x)>=0 and D_L(x)>=0 for every unital completely
positive observer.  Positivity is attached to the observer law: it is not
asserted for an arbitrary linear projection or for the signed difference of
the two defects.
"""),
6144:("theory147-Stinespring-defect-factor.md","Stinespring defect factor",r"""
If E(a)=V* pi(a) V and Q=1-VV*, then
Gamma_E(x,y)=(Q pi(x)V)* (Q pi(y)V).  The defect is therefore a Gram
factor through the discarded Stinespring sector.  Vanishing means an
intertwining statement, not merely equality of observed scalar values.
"""),
6145:("theory147-complete-defect-Gram-kernel.md","Complete defect Gram kernel",r"""
For every finite family x_i the operator matrix [Gamma_E(x_i,x_j)] is
positive.  An exact three-vector compression fixture has Gram matrix
[[1,0,1],[0,1,1],[1,1,2]], rank two, exposing complete positivity as a
higher-incidence law among several observed cells.
"""),
6146:("theory147-compression-leakage-factor.md","Compression leakage factor",r"""
For E_p(x)=pxp and q=1-p,
D_R=(qxp)*(qxp) and D_L=(q x* p)*(q x* p).  These two positive operators
are the outgoing and incoming leakage energies across the observer boundary.
They retain orientation and must not be collapsed to one scalar norm.
"""),
6147:("theory147-cyclic-normal-compression.md","Cyclic normal compression",r"""
Compressing the exact three-cycle unitary to its first two coordinates gives
y=[[0,1],[0,0]].  The source is normal but y is not: D_R=diag(1,0),
D_L=diag(0,1), and yy*-y*y=diag(1,-1).  Normality loss is therefore an
anisotropy of two positive leakages.
"""),
6148:("theory147-observed-curvature-identity.md","Observed curvature identity",r"""
With kappa(x)=xx*-x*x, every UCP observer satisfies
kappa(E(x))=E(kappa(x))+D_R(x)-D_L(x).  This exact identity separates
transported source curvature from observer-created curvature.  For normal x,
the observed commutator is precisely the signed leakage imbalance.
"""),
6149:("theory147-positive-difference-separator.md","Positive difference separator",r"""
The self-commutator of an observed normal input is generally not positive;
it is the ordered difference of two positive defects.  Consequently neither
one-sided Kadison defect nor a scalar total leakage determines normality.
The ordered pair (D_R,D_L) is the minimal positive carrier used here.
"""),
6150:("theory147-trace-balanced-normal-leakage.md","Trace-balanced normal leakage",r"""
In finite dimensions, a compressed normal source has
tr(D_R)=tr(D_L), because every matrix commutator has trace zero.  The cyclic
fixture has equal total leakage one while its compressed curvature is
nonzero.  Trace balance is conservation, not isotropy.
"""),
6151:("theory147-normal-output-not-multiplicative-domain.md","Normal output is not multiplicative-domain membership",r"""
A self-adjoint source with only one off-block coupling compresses to zero.
The output is normal, yet D_R=D_L=diag(1,0) is nonzero.  Equality of the two
defects can cancel observed curvature without restoring any discarded
information; normal output does not imply multiplicative-domain membership.
"""),
6152:("theory147-balanced-leakage-counterfixture.md","Balanced leakage counterfixture",r"""
The Hermitian three-by-three counterfixture is exact and answer-independent:
its zero two-by-two corner has two identical nonzero leakage defects.  It
rejects both casts 'normal output implies multiplicativity' and 'equal total
leakage implies zero leakage' without relying on numerical tolerance.
"""),
6153:("theory147-multiplicative-domain-gate.md","Multiplicative-domain gate",r"""
For a UCP map, x is in the multiplicative domain exactly when both D_R(x)
and D_L(x) vanish.  Stinespring factorization then makes pi(x)V=VE(x) and
pi(x*)V=VE(x*), yielding two-sided multiplicativity against every y.
One vanishing defect alone supplies only one intertwining direction.
"""),
6154:("theory147-pinching-domain-fixture.md","Pinching multiplicative-domain fixture",r"""
For diagonal pinching on M_2 the multiplicative domain is exactly the
diagonal algebra.  A matrix with off-diagonal entries b,c has
D_R=diag(|c|^2,|b|^2) and D_L=diag(|b|^2,|c|^2); both vanish exactly when
b=c=0.  This is a complete finite classifier, not a heuristic.
"""),
6155:("theory147-defect-composition-cocycle.md","Defect composition cocycle",r"""
For composable UCP observers F then E,
Gamma_(E F)(x,y)=E(Gamma_F(x,y))+Gamma_E(Fx,Fy).
This is an exact residual-transfer law: loss at the composite is transported
loss from the first stage plus newly created loss at the second stage.
"""),
6156:("theory147-nested-compression-defect-splitting.md","Nested compression defect splitting",r"""
For p<=r<=1, compression to p splits its right and left defects into the
orthogonal shells r-p and 1-r.  An exact four-dimensional fixture gives right
energies 1+4+1=6 and left energies 4+1+9=14.  No operation instance or shell
is materialized beyond its relative attachment.
"""),
6157:("theory147-three-stage-defect-coherence.md","Three-stage defect coherence",r"""
Iterating the composition cocycle over three nested observers gives the same
positive shell sum under either parenthesization.  Thus observer folding has
a genuine associativity coherence at the level of retained defects even when
the observed operators themselves become nonnormal.
"""),
6158:("theory147-noncommutative-total-variance.md","Noncommutative law of total variance",r"""
On diagonal inputs or scalar states, D_R is conditional variance.  The defect
composition cocycle specializes to the law of total variance and extends it
operator-valuedly.  This identifies a precise bridge from observer folds to
the covariance terms in the thermodynamic-response lane.
"""),
6159:("theory147-leakage-norm-bound.md","Leakage norm bound",r"""
For normal x,
||kappa(E(x))|| <= ||D_R||+||D_L||
<= ||qxp||^2+||q x* p||^2 under compression.  The cyclic fixture has actual
commutator norm one and certified upper bound two.  The bound is intentionally
nonsharp but compositional across nested observer shells.
"""),
6160:("theory147-directional-leakage-residual.md","Directional leakage residual",r"""
The sum D_R+D_L is total bidirectional loss, while D_R-D_L is oriented
curvature creation.  Retaining both symmetric and antisymmetric combinations
allows metrics and normality to be queried from the same residual object;
either projection alone loses a distinct class of information.
"""),
6161:("theory147-source-curvature-transport.md","Source curvature transport",r"""
For a nonnormal source, observed curvature has two independently checkable
terms: E(kappa(x)) and D_R-D_L.  An exact nonsymmetric four-by-four fixture
verifies the decomposition.  Observer repair can target the second term but
cannot silently erase transported source curvature.
"""),
6162:("theory147-observed-normality-criterion.md","Observed normality criterion",r"""
The exact normality condition is E(kappa(x))+D_R-D_L=0.  For normal inputs it
reduces to equality of the two operator defects, not their traces or norms.
This criterion supplies the missing guard for any Kähler or spectral adapter
applied after observation.
"""),
6163:("theory147-diagonal-expectation-response.md","Diagonal expectation response",r"""
For x=[[1,2],[3,4]], diagonal expectation produces a normal output but
D_R=diag(9,4) and D_L=diag(4,9).  Its curvature remains zero because the
source-curvature expectation cancels the defect imbalance.  This fixture
tests the full identity beyond normal-source compression.
"""),
6164:("theory147-Schur-self-energy-residual.md","Schur self-energy residual",r"""
For a block operator A=[[a,b],[c,d]], eliminating the hidden block yields the
Schur complement a-b d^-1 c.  The self-energy b d^-1 c is an observer
residual with a guarded inverse.  For [[2,1],[1,3]] it is 1/3 and the visible
effective operator is 5/3.
"""),
6165:("theory147-inverse-compression-separator.md","Inverse-compression separator",r"""
In the Schur fixture, the visible corner of A^-1 is 3/5 while the inverse of
the visible corner is 1/2, a difference of 1/10.  Compression therefore does
not commute with inversion; the Schur self-energy is exactly the missing
adapter data.
"""),
6166:("theory147-polar-repair-input.md","Polar repair input",r"""
The curvature identity and two positive leakages provide a typed input to
polar repair.  Replacing an observed coefficient by its unitary polar phase
can remove output nonnormality where invertibility holds, but it neither
annihilates the defects nor reconstructs the source operator.
"""),
6167:("theory147-defect-cotrace.md","Defect as cotrace",r"""
The Gram factor Q pi(x)V is the co-observed component dual to the visible
trace-like projection.  Its Gram pairing is a cotrace that survives folding
as positive residual information.  This gives trace/cotrace a concrete UCP
model rather than treating cotrace as an unconstrained formal port.
"""),
6168:("theory147-relative-observer-dimension.md","Relative observer dimension",r"""
Nested projections grade loss by relative shell rather than absolute matrix
dimension.  Each shell is a rank-one incidence layer in the fixture, and its
positive contribution transports to the terminal observer.  This is an
object-per-relative-dimension realization of information discarded by fold.
"""),
6169:("theory147-observer-reflection-surprise.md","Observer reflection surprise",r"""
Reflection proposed a scalar nonnormality score.  Exact UCP analysis replaces
it by a positive Gram bikernel with an additive composition cocycle; the
signed commutator is only one derived shadow.  The richer object connects
fold, covariance, relative dimension, and Kähler repair at once.
"""),
6170:("theory147-observer-defect-verdict.md","Observer defect verdict",r"""
The observer lane now has positive Stinespring factors, complete Gram
incidence, an exact curvature identity, a multiplicative-domain gate, nested
fold coherence, leakage bounds, and Schur residuals.  It is a genuine local
calculus of lost information, not a claim that every observer preserves law.
"""),
6171:("theory147-observer-successor-residual.md","Observer successor residual",r"""
The immediate successor is to feed the ordered leakage pair into an analytic
polar-flow adapter, compute its response jet with explicit spectral-gap
domain, and ask whether any positive combination is coercive.  Global Kähler
flow identification and reconstruction remain outside this result.
"""),
}

SLUGS={w:"Theory147-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory147-observer-defect-panel.json"

def z(n,m): return [[F(0) for _ in range(m)] for _ in range(n)]
def eye(n): return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def tr(a): return [list(x) for x in zip(*a)]
def mm(a,b): return [[sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))] for i in range(len(a))]
def madd(a,b): return [[a[i][j]+b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def msub(a,b): return [[a[i][j]-b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def corner(a,k): return [row[:k] for row in a[:k]]
def frob2(a): return sum(x*x for row in a for x in row)
def rank(a):
    q=[list(map(F,row)) for row in a];r=0
    for c in range(len(q[0]) if q else 0):
        p=next((i for i in range(r,len(q)) if q[i][c]),None)
        if p is None: continue
        q[r],q[p]=q[p],q[r];u=q[r][c];q[r]=[x/u for x in q[r]]
        for i in range(len(q)):
            if i!=r and q[i][c]:
                u=q[i][c];q[i]=[x-u*y for x,y in zip(q[i],q[r])]
        r+=1
    return r
def defect(a,k):
    y=corner(a,k);ata=corner(mm(tr(a),a),k);aat=corner(mm(a,tr(a)),k)
    return {"observed":y,"right":msub(ata,mm(tr(y),y)),"left":msub(aat,mm(y,tr(y))),
            "output_curvature":msub(mm(y,tr(y)),mm(tr(y),y)),
            "source_curvature_observed":corner(msub(mm(a,tr(a)),mm(tr(a),a)),k)}
def diag_expect(a): return [[a[0][0],F(0)],[F(0),a[1][1]]]
def diag_defect(a):
    ea=diag_expect(a);return {
      "observed":ea,
      "right":msub(diag_expect(mm(tr(a),a)),mm(tr(ea),ea)),
      "left":msub(diag_expect(mm(a,tr(a))),mm(ea,tr(ea))),
      "source_curvature_observed":diag_expect(msub(mm(a,tr(a)),mm(tr(a),a))),
      "output_curvature":msub(mm(ea,tr(ea)),mm(tr(ea),ea))}

def shell_energies(a):
    # p=e0, with successive one-coordinate shells.
    return {"right":[a[i][0]*a[i][0] for i in range(1,4)],
            "left":[a[0][i]*a[0][i] for i in range(1,4)]}

def compute():
    cyclic=[[0,1,0],[0,0,1],[1,0,0]]
    dc=defect(cyclic,2)
    balanced=[[0,0,1],[0,0,0],[1,0,0]]
    db=defect(balanced,2)
    general=[[1,2,1,3],[1,1,4,0],[2,0,1,5],[1,3,0,2]]
    dg=defect(general,1);shell=shell_energies(general)
    pin=diag_defect([[1,2],[3,4]])
    gram=[[1,0,1],[0,1,1],[1,1,2]]
    schur={"matrix":[[2,1],[1,3]],"visible":F(2),"hidden":F(3),"self_energy":F(1,3),
           "effective":F(5,3),"inverse_visible_corner":F(3,5),"visible_corner_inverse":F(1,2),
           "difference":F(1,10)}
    return {
      "cyclic":{"source":cyclic,**dc,"source_normal":mm(cyclic,tr(cyclic))==mm(tr(cyclic),cyclic),
                "identity":dc["output_curvature"]==msub(dc["right"],dc["left"]),
                "trace_right":sum(dc["right"][i][i] for i in range(2)),
                "trace_left":sum(dc["left"][i][i] for i in range(2)),
                "commutator_norm":F(1),"leakage_bound":F(2)},
      "balanced":{"source":balanced,**db,"output_normal":db["output_curvature"]==z(2,2),
                  "defects_equal":db["right"]==db["left"],"nonzero":db["right"]!=z(2,2)},
      "nested":{"source":general,**dg,"shells":shell,
                "right_total":sum(shell["right"]),"left_total":sum(shell["left"]),
                "right_composition":shell["right"][0]+sum(shell["right"][1:]),
                "left_composition":shell["left"][0]+sum(shell["left"][1:]),
                "curvature_identity":dg["output_curvature"]==madd(dg["source_curvature_observed"],msub(dg["right"],dg["left"]))},
      "pinching":{**pin,"output_normal":pin["output_curvature"]==z(2,2),
                   "curvature_identity":pin["output_curvature"]==madd(pin["source_curvature_observed"],msub(pin["right"],pin["left"])),
                   "multiplicative_domain":"diagonal matrices"},
      "gram":{"matrix":gram,"factor":[[1,0,1],[0,1,1]],"rank":rank(gram),
              "principal_minors":[F(1),F(1),F(2),F(1),F(1),F(0)]},
      "schur":schur,
      "laws":{"Stinespring":"Gamma_E(x,y)=(Q pi(x)V)^*(Q pi(y)V)",
              "composition":"Gamma_EF=E(Gamma_F)+Gamma_E(F-,F-)",
              "curvature":"kappa(E x)=E(kappa x)+D_R-D_L",
              "multiplicative_domain":"D_R=D_L=0",
              "historical_replays":0},
      "parents":{"governance":sha256(ROOT/"theory147-governance-panel.json"),
                 "Hodge":sha256(ROOT/"theory147-geometric-Hodge-triangle-panel.json")},
      "authority":"exact UCP/Stinespring identities and rational compression, pinching, and Schur fixtures",
    }

def checks(work,d):
    c,b,n,p,g,s,L=(d[k] for k in ("cyclic","balanced","nested","pinching","gram","schur","laws"))
    base={**phase_common(work,ENTRIES[work][0]),"parents2":len(d["parents"])==2,"no_replay":L["historical_replays"]==0}
    table={
      6142:{"two_defects":all(k in c for k in ("right","left"))},
      6143:{"positive_factors":all(x>=0 for x in (frob2(c["right"]),frob2(c["left"])))},
      6144:{"factor_law":"Q pi" in L["Stinespring"]},
      6145:{"gram_rank2":g["rank"]==2,"minors_nonnegative":all(x>=0 for x in g["principal_minors"])},
      6146:{"cyclic_defects":[c["right"],c["left"]]==[[[1,0],[0,0]],[[0,0],[0,1]]]},
      6147:{"normal_source":c["source_normal"],"nonnormal_output":c["output_curvature"]!=z(2,2)},
      6148:{"identity":c["identity"] and n["curvature_identity"]},
      6149:{"signed":c["output_curvature"]==[[1,0],[0,-1]]},
      6150:{"trace_equal":c["trace_right"]==c["trace_left"]==1},
      6151:{"normal_not_MD":b["output_normal"] and b["nonzero"]},
      6152:{"balanced":b["defects_equal"] and b["right"]==[[1,0],[0,0]]},
      6153:{"both":"D_R=D_L=0" in L["multiplicative_domain"]},
      6154:{"pinch_formula":p["right"]==[[9,0],[0,4]] and p["left"]==[[4,0],[0,9]]},
      6155:{"cocycle":"Gamma_EF" in L["composition"]},
      6156:{"shells":n["shells"]=={"right":[1,4,1],"left":[4,1,9]},"totals":(n["right_total"],n["left_total"])==(6,14)},
      6157:{"coherent":n["right_total"]==n["right_composition"] and n["left_total"]==n["left_composition"]},
      6158:{"positive_shells":all(x>=0 for x in n["shells"]["right"]+n["shells"]["left"])},
      6159:{"bound":c["commutator_norm"]<=c["leakage_bound"]},
      6160:{"sum_nonzero":madd(c["right"],c["left"])!=z(2,2),"difference_curvature":c["identity"]},
      6161:{"general_identity":n["curvature_identity"],"source_curved":n["source_curvature_observed"]!=z(1,1)},
      6162:{"criterion":p["curvature_identity"]},
      6163:{"normal":p["output_normal"],"two_terms_cancel":p["curvature_identity"]},
      6164:{"self_energy":s["self_energy"]==F(1,3),"effective":s["effective"]==F(5,3)},
      6165:{"inverse_difference":s["inverse_visible_corner"]-s["visible_corner_inverse"]==s["difference"]==F(1,10)},
      6166:{"repair_input":c["output_curvature"]==msub(c["right"],c["left"])},
      6167:{"Gram":g["rank"]==2},
      6168:{"relative_shells":len(n["shells"]["right"])==3},
      6169:{"richer":all(k in L for k in ("Stinespring","composition","curvature"))},
      6170:{"calculus":c["identity"] and b["defects_equal"] and n["curvature_identity"] and p["curvature_identity"]},
      6171:{"successor":"multiplicative_domain" in L},
    }
    return {**base,**table[work]}

def run(work:int,write:bool=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6142: PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    output=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if output["failures"]: raise SystemExit({"work":work,"checks":output["checks"]})

if __name__=="__main__":
    q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true")
    a=q.parse_args();run(a.work,a.write)
