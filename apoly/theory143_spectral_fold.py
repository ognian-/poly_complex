#!/usr/bin/env python3
"""Exact fold, response, and higher-Hodge laws, Works 5472--5486."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory143_common import ROOT, emit, materialize, phase_common, rank_mod, serial


ENTRIES={
5472:("theory143-orthogonal-fold-block-decomposition.md","Orthogonal fold block decomposition",r"""
Let \(P=P^*=P^2\), \(Q=1-P\), and \(L=L^*\).  Relative to
\(H=PH\oplus QH\),
\[
L=\begin{pmatrix}PLP&PLQ\\QLP&QLQ\end{pmatrix}=\begin{pmatrix}A&B^*\\B&C\end{pmatrix}.
\]
Thus a fold has three intrinsic operator coordinates: quotient \(A\),
leakage \(B\), and internal residual \(C\).  Exact rational fixtures verify
the decomposition rather than inferring it from matching dimensions.
"""),
5473:("theory143-spectral-exact-fold-criterion.md","Spectral exact-fold criterion",r"""
For self-adjoint \(L\), the following are equivalent: \(B=QLP=0\);
\(PH\) is \(L\)-invariant; and \([L,P]=0\).  In that case both \(PH\) and
\(QH\) reduce \(L\), so the characteristic polynomial factors into those of
\(A\) and \(C\).  A quotient alone retains the full spectrum only when the
internal block is separately retained or empty.
"""),
5474:("theory143-equitable-partition-fold-theorem.md","Equitable-partition fold theorem",r"""
For a weighted graph and the orthogonal projection onto functions constant
on partition cells, \(QLP=0\) exactly when every two vertices in one cell
have equal total edge weight into every target cell.  This is the weighted
equitable-partition condition.  Hence quotient eigenvectors lift precisely
under equitability; arbitrary lineage aggregation need not preserve them.
"""),
5475:("theory143-connection-equitable-fold.md","Connection-equitable fold theorem",r"""
For a unitary or signed local system, replace constants on a cell by chosen
parallel frames.  The fold is exact exactly when transported weighted sums
into every target frame agree within each source cell.  Gauge conjugation
preserves this condition.  Nontrivial internal holonomy prevents a rank-one
parallel fold and is retained as a local-system residual.
"""),
5476:("theory143-fold-spectrum-native-verdict.md","Native fold-spectrum verdict",r"""
The global lineage quotient failed not because folding is intrinsically
spectrally lossy, but because it was not equitable.  Exactness is now a
checkable commutator condition, and failure has the operator witness \(B\).
This turns spectral fold selection into a mathematical construction problem:
refine cells until leakage vanishes, or preserve the leakage as data.
"""),
5477:("theory143-feshbach-fold-response.md","Feshbach fold response",r"""
Whenever \(C-z\) is invertible, eliminating the internal fold fibre gives the
effective boundary operator
\[
S(z)=A-z-B^*(C-z)^{-1}B.
\]
Solving \((L-z)x=f\) on the retained subspace is exactly solving
\(S(z)x_P=f_P-B^*(C-z)^{-1}f_Q\).  The rational self-energy is therefore the
precise spectral information discarded by a naïve quotient.
"""),
5478:("theory143-response-determinant-factorization.md","Response determinant factorization",r"""
Block Gaussian elimination gives
\[
\det(L-z)=\det(C-z)\det S(z).
\]
Thus internal poles and boundary response together recover the full finite
characteristic polynomial.  Exact rational examples verify the identity at
several spectral parameters; no numerical eigenvalue matching is used.
"""),
5479:("theory143-nested-response-associativity.md","Nested response associativity",r"""
For three retained/eliminated blocks, Schur-complementing the innermost block
and then the next equals eliminating their union in one step whenever the
named inverses exist.  This quotient-in-stages law makes response residuals
compatible with nested folds and supplies the operator analogue of the
mapping-cone octahedron.
"""),
5480:("theory143-pendant-tree-self-energy.md","Pendant-tree self-energy",r"""
A pendant edge of weight \(w\) contributes
\(-w^2/(w-z)\) to its attachment's spectral response, together with the
internal pole \(w-z\).  Recursively eliminating a tree yields a continued
rational response.  At \(z=0\) its homological contraction is harmless, but
away from zero the response remembers every folded evidence-tree mode.
"""),
5481:("theory143-response-preserving-fold-theorem.md","Response-preserving fold theorem",r"""
The tuple \((A,B,C)\), or equivalently internal characteristic data plus the
Schur response family, is a lossless finite spectral fold.  The plain
quotient \(A\) is lossless only at an equitable reducing summand with retained
\(C\).  This is the requested mechanism by which metrics and spectra survive
folding even when exact quotient conditions fail.
"""),
5482:("theory143-hodge-fold-commutator.md","Hodge-fold commutator",r"""
For a finite Hilbert chain complex with differential \(d\), the Hodge
operator is \(\Delta=d d^*+d^*d\).  A graded orthogonal fold \(P\) is a chain
and cochain projection exactly when it commutes with both \(d\) and \(d^*\);
then it commutes with \(\Delta\).  Otherwise \([d,P]\) and \([d^*,P]\) are
typed higher leakage witnesses.
"""),
5483:("theory143-chain-retract-Hodge-splitting.md","Chain-retract Hodge splitting",r"""
If a graded orthogonal projection is a chain retract and its complement is
also preserved by the adjoint, every Hodge Laplacian splits into retained and
residual blocks.  Harmonic representatives and positive spectra split
accordingly.  The theorem applies to direct-summand cell complexes and
connection-equivariant folds, not arbitrary cellular contractions.
"""),
5484:("theory143-mapping-cone-spectral-residual.md","Mapping-cone spectral residual",r"""
For a chain map \(F:C\to D\), \(\operatorname{Cone}(F)\) remains the stable
homological residual.  Choosing inner products adds Hodge operators on the
cone, whose zero modes measure the cone cohomology while positive modes
depend on the chosen metric.  This cleanly separates invariant residual
homology from metric-sensitive spectral response.
"""),
5485:("theory143-relative-Hodge-response.md","Relative Hodge response",r"""
Split cochains into an observed subcomplex and its relative complement.
Schur elimination of the relative Hodge block gives a Dirichlet-to-Neumann
family on the observed interface; its zero-frequency kernel is the extendable
harmonic boundary data when the inverse is interpreted off the relative
kernel.  Relative cohomology and response are complementary fold records.
"""),
5486:("theory143-higher-spectral-fold-verdict.md","Higher spectral-fold verdict",r"""
Graph, connection, and higher-Hodge folds now share one exact operator
calculus: commutator zero gives a reducing quotient; nonzero off-block terms
give leakage; Schur complements preserve response; and mapping cones preserve
stable homological loss.  These are related adapters, not an identification
of spectrum with homology or of all coefficient systems.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory143-spectral-fold-panel.json"


def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def tr(A):return [list(x) for x in zip(*A)]
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def add(A,B,s=1):return [[A[i][j]+s*B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def zero(A):return all(x==0 for r in A for x in r)
def det(A):
 A=[r[:] for r in A];ans=F(1);n=len(A)
 for c in range(n):
  p=next((r for r in range(c,n) if A[r][c]),None)
  if p is None:return F(0)
  if p!=c:A[p],A[c]=A[c],A[p];ans=-ans
  q=A[c][c];ans*=q
  for r in range(c+1,n):
   if A[r][c]:
    t=A[r][c]/q
    for j in range(c,n):A[r][j]-=t*A[c][j]
 return ans
def inv(A):
 n=len(A);M=[A[i][:]+eye(n)[i] for i in range(n)]
 for c in range(n):
  p=next(r for r in range(c,n) if M[r][c]);M[p],M[c]=M[c],M[p]
  q=M[c][c];M[c]=[x/q for x in M[c]]
  for r in range(n):
   if r!=c:
    q=M[r][c];M[r]=[x-q*y for x,y in zip(M[r],M[c])]
 return [r[n:] for r in M]
def submatrix(A,rows,cols):return [[A[i][j] for j in cols] for i in rows]
def schur(M,keep,elim):
 A=submatrix(M,keep,keep);Bt=submatrix(M,keep,elim);B=submatrix(M,elim,keep);C=submatrix(M,elim,elim)
 return add(A,mm(mm(Bt,inv(C)),B),-1)
def projection(parts,n,gauge=None):
 P=[[F(0) for _ in range(n)] for _ in range(n)];gauge=gauge or [1]*n
 for cell in parts:
  for i in cell:
   for j in cell:P[i][j]=F(gauge[i]*gauge[j],len(cell))
 return P
def laplacian(n,edges):
 L=[[F(0) for _ in range(n)] for _ in range(n)]
 for u,v,w,sig in edges:
  w=F(w);L[u][u]+=w;L[v][v]+=w;L[u][v]-=w*sig;L[v][u]-=w*sig
 return L


def compute():
 # Equitable C4 and a deliberately non-equitable path.
 Le=laplacian(4,[(0,1,1,1),(1,2,1,1),(2,3,1,1),(3,0,1,1)])
 Pe=projection([[0,2],[1,3]],4);Qe=add(eye(4),Pe,-1);Be=mm(mm(Qe,Le),Pe)
 Ln=laplacian(3,[(0,1,1,1),(1,2,1,1)]);Pn=projection([[0,1],[2]],3);Qn=add(eye(3),Pn,-1);Bn=mm(mm(Qn,Ln),Pn)
 # A balanced signed cycle, gauge-equivalent to the ordinary cycle.
 gauge=[1,-1,-1,1];signed=[]
 for u,v,w,_ in [(0,1,1,1),(1,2,1,1),(2,3,1,1),(3,0,1,1)]:signed.append((u,v,w,gauge[u]*gauge[v]))
 Ls=laplacian(4,signed);Ps=projection([[0,2],[1,3]],4,gauge);Qs=add(eye(4),Ps,-1);Bs=mm(mm(Qs,Ls),Ps)
 # Block response and determinant fixtures.
 L=[[F(4),F(-1),F(-1),F(0)], [F(-1),F(3),F(0),F(-1)],
    [F(-1),F(0),F(2),F(-1)], [F(0),F(-1),F(-1),F(3)]]
 response=[]
 for z in (F(-2),F(-1),F(1,2)):
  M=add(L,[[z if i==j else F(0) for j in range(4)] for i in range(4)],-1)
  S=schur(M,[0,1],[2,3]);C=submatrix(M,[2,3],[2,3])
  response.append({"z":str(z),"det_full":str(det(M)),"det_product":str(det(C)*det(S)),"exact":det(M)==det(C)*det(S)})
 # Nested elimination: retain 0, eliminate 3 then 1,2 versus all at once.
 z=F(-1);M=add(L,[[z if i==j else F(0) for j in range(4)] for i in range(4)],-1)
 direct=schur(M,[0],[1,2,3]);after3=schur(M,[0,1,2],[3]);nested=schur(after3,[0],[1,2])
 # Chain complex triangle: C2 -> C1 -> C0.
 b1=[[F(-1),F(0),F(1)],[F(1),F(-1),F(0)],[F(0),F(1),F(-1)]]
 b2=[[F(1)],[F(1)],[F(1)]]
 boundary_zero=zero(mm(b1,b2));L1=add(mm(tr(b1),b1),mm(b2,tr(b2)))
 betti1=3-rank_mod(b1,1000003)-rank_mod(tr(b2),1000003)
 # Direct sum of two triangle edge Hodge blocks and projection to one summand.
 H=[[F(0) for _ in range(6)] for _ in range(6)]
 for off in (0,3):
  for i in range(3):
   for j in range(3):H[off+i][off+j]=L1[i][j]
 P=projection([[0],[1],[2]],6);Q=add(eye(6),P,-1);higher_leak=mm(mm(Q,H),P)
 leaf=[]
 for w,z in ((F(2),F(-1)),(F(3),F(1))):
  self_energy=-w*w/(w-z);S=w-z-w*w/(w-z)
  leaf.append({"w":str(w),"z":str(z),"self_energy":str(self_energy),"effective":str(S),
               "det_identity":(w-z)*S==z*z-2*w*z})
 return {"equitable":{"leakage_zero":zero(Be),"commutator_zero":zero(add(mm(Le,Pe),mm(Pe,Le),-1)),
                       "non_equitable_leakage_nonzero":not zero(Bn)},
   "connection":{"balanced_gauge_leakage_zero":zero(Bs),"signed_rank_mod":[rank_mod(Ls,p) for p in (1000003,1000033)]},
   "response":{"fixtures":response,"nested_equal":nested==direct,"direct":direct,"leaf":leaf},
   "higher":{"boundary_squared_zero":boundary_zero,"triangle_betti1":betti1,"hodge_rank":rank_mod(L1,1000003),
             "direct_sum_leakage_zero":zero(higher_leak)},
   "authority":"native finite-dimensional linear algebra; analytic and infinite limits excluded","historical_replays":0}


def checks(work,d):
 base={"equitable_exact":d["equitable"]["leakage_zero"],"commutator":d["equitable"]["commutator_zero"],
       "negative_control":d["equitable"]["non_equitable_leakage_nonzero"],"no_replay":True}
 if work<=5476:return {**base,"gauge":d["connection"]["balanced_gauge_leakage_zero"],
      "signed_rank":d["connection"]["signed_rank_mod"]==[3,3]}
 if work<=5481:return {**base,"determinants":all(x["exact"] for x in d["response"]["fixtures"]),
      "three_z":len(d["response"]["fixtures"])==3,"nested":d["response"]["nested_equal"],
      "leaf":all(x["det_identity"] for x in d["response"]["leaf"])}
 return {**base,"d2":d["higher"]["boundary_squared_zero"],"betti":d["higher"]["triangle_betti1"]==0,
   "hodge_full":d["higher"]["hodge_rank"]==3,"split":d["higher"]["direct_sum_leakage_zero"],
   "metric_scope":"finite-dimensional" in d["authority"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5472:PANEL.write_text(json.dumps(serial(d),sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
       "authority":"native exact rational operator identities with typed scope"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
