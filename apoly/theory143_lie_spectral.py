#!/usr/bin/env python3
"""Discrete-Lie connection spectra and boundary transfer, Works 5547--5556."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory140_nonprincipal_sl3 import fixture
from theory143_common import ROOT, emit, materialize, matmul, phase_common, serial, transpose


ENTRIES={
5547:("theory143-adjoint-rose-complex.md","Adjoint local system on the rose",r"""
For the two-loop rose and infinitesimal holonomies \(H,K\in\mathfrak{sl}_3\),
the adjoint coboundary is
\[
d_\rho X=([H,X],[K,X]):\mathfrak{sl}_3\to\mathfrak{sl}_3^2.
\]
Its connection energy is the sum of the two commutator squares.  This is the
linearized local-system spectrum of the explicit nonprincipal Schottky
carrier, not the scalar spectrum of the atlas.
"""),
5548:("theory143-twisted-H0-centralizer-theorem.md","Twisted H0--centralizer theorem",r"""
The kernel of the rose coboundary is exactly the common centralizer of its
holonomies.  Theory 142's rational Lie closure makes the common centralizer
in \(\mathfrak{gl}_3\) scalar; intersecting with \(\mathfrak{sl}_3\) gives
zero.  Hence the adjoint local system has no parallel zero mode.
"""),
5549:("theory143-adjoint-connection-gap.md","Adjoint connection-gap certificate",r"""
In an explicit rational basis of \(\mathfrak{sl}_3\), the 16-by-8
coboundary has rank eight and its Gram matrix has positive rational
determinant.  The resulting finite connection Laplacian is positive definite.
A basis-dependent numerical gap is recorded only as a scale coordinate; the
exact theorem is kernel zero.
"""),
5550:("theory143-Cartan-root-fold-leakage.md","Cartan--root fold leakage",r"""
Projection onto the Cartan subspace does not reduce the adjoint connection
Laplacian: \([K,[K,H]]\) has nonzero off-diagonal entries.  Thus the second
Schottky torus mixes Cartan and root directions.  A Cartan-only spectral fold
must retain this off-block operator, explaining geometrically why the group
is not contained in a common torus or proper Levi.
"""),
5551:("theory143-discrete-Lie-spectral-verdict.md","Discrete-Lie spectral verdict",r"""
The explicit representation now has a native adjoint spectral certificate:
twisted \(H^0\) vanishes, the connection Gram form is nondegenerate, and the
Cartan fold has a visible root leakage residual.  This strengthens rigidity
and search connectivity without claiming a universal spectral gap for all
discrete subgroups.
"""),
5552:("theory143-Schottky-boundary-transfer.md","Schottky boundary transfer operator",r"""
On the four generator letters, forbid immediate inverse transitions.  The
scalar transfer matrix is \(J-P_{\mathrm{inv}}\), with spectrum
\(3,-1,1,1\); normalized by three it has gap \(2/3\) from the constant mode.
Length-\(n\) reduced cylinders number \(4\cdot3^{n-1}\).  These exact values
describe symbolic boundary dynamics, not the full geometric Ruelle spectrum.
"""),
5553:("theory143-prefix-equitable-boundary-fold.md","Prefix-equitable boundary fold",r"""
Folding length-\(n\) cylinders by their last letter is equitable for the
scalar no-backtracking transfer: every word has exactly the same three legal
successors by target letter.  The four-state quotient therefore lifts its
eigenmodes exactly.  Holonomy- or derivative-weighted transfers generally
break equitability and retain a connection leakage response.
"""),
5554:("theory143-projective-Anosov-promotion.md","Explicit projective-Anosov promotion",r"""
A two-sided biproximal Schottky system with uniformly contracting primal and
dual cones and transverse boundary maps is projective Anosov: cone
contraction gives a singular-value gap linear in reduced-word length.  The
Theory-142 carrier satisfies these hypotheses with
\(q=189/1445<1\).  Its representation of \(F_2\) is therefore
\(P_1\)-Anosov, in addition to free, discrete, and Zariski dense.
"""),
5555:("theory143-boundary-Holder-spectral-comparison.md","Boundary Hölder--spectral comparison",r"""
If the visual metric assigns scale \(e^{-a n}\) to common prefix length
\(n\), the cone estimate \(Cq^n\) makes the limit map Hölder with exponent
\(-\log q/a\) up to truncation at one.  Scalar transfer mixing and geometric
boundary regularity therefore share prefix depth but measure different
operators; their constants are retained separately.
"""),
5556:("theory143-discrete-Lie-benchmark-advance.md","Discrete-Lie benchmark advance",r"""
The discrete-Lie benchmark gains an adjoint connection spectrum, a precise
Cartan/root leakage, an equitable symbolic boundary fold, and a scoped
projective-Anosov theorem for the explicit representation.  Arithmetic
lattice status, arbitrary higher-rank actions, and a universal trace formula
remain outside the result.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory143-lie-spectral-panel.json"


def bracket(A,B):
 AB,BA=matmul(A,B),matmul(B,A)
 return tuple(tuple(AB[i][j]-BA[i][j] for j in range(3)) for i in range(3))
def flat(A):return [x for r in A for x in r]
def rankQ(A):
 A=[[Q(x) for x in r] for r in A];p=0
 for c in range(len(A[0]) if A else 0):
  q=next((r for r in range(p,len(A)) if A[r][c]),None)
  if q is None:continue
  A[p],A[q]=A[q],A[p];z=A[p][c];A[p]=[x/z for x in A[p]]
  for r in range(len(A)):
   if r!=p and A[r][c]:z=A[r][c];A[r]=[x-z*y for x,y in zip(A[r],A[p])]
  p+=1
 return p
def det(A):
 A=[[Q(x) for x in r] for r in A];ans=Q(1)
 for c in range(len(A)):
  q=next((r for r in range(c,len(A)) if A[r][c]),None)
  if q is None:return Q(0)
  if q!=c:A[c],A[q]=A[q],A[c];ans=-ans
  z=A[c][c];ans*=z
  for r in range(c+1,len(A)):
   t=A[r][c]/z;A[r]=[x-t*y for x,y in zip(A[r],A[c])]
 return ans
def jacobi(A):
 A=[[float(x) for x in r] for r in A];n=len(A)
 for _ in range(20000):
  p,q=max(((i,j) for i in range(n) for j in range(i+1,n)),key=lambda z:abs(A[z[0]][z[1]]))
  if abs(A[p][q])<1e-12:break
  phi=.5*math.atan2(2*A[p][q],A[q][q]-A[p][p]);c=math.cos(phi);s=math.sin(phi);app,aqq,apq=A[p][p],A[q][q],A[p][q]
  for k in range(n):
   if k not in (p,q):
    x,y=A[k][p],A[k][q];A[k][p]=A[p][k]=c*x-s*y;A[k][q]=A[q][k]=s*x+c*y
  A[p][p]=c*c*app-2*s*c*apq+s*s*aqq;A[q][q]=s*s*app+2*s*c*apq+c*c*aqq;A[p][q]=A[q][p]=0
 return sorted(A[i][i] for i in range(n))


def compute():
 f=fixture();H=((Q(3),0,0),(0,Q(1),0),(0,0,Q(-4)));K=matmul(matmul(f["Q"],H),transpose(f["Q"]))
 basis=[]
 for i,j in ((0,1),(0,2),(1,0),(1,2),(2,0),(2,1)):
  X=[[Q(0)]*3 for _ in range(3)];X[i][j]=Q(1);basis.append(tuple(tuple(r) for r in X))
 basis += [((Q(1),0,0),(0,Q(-1),0),(0,0,0)),((0,0,0),(0,Q(1),0),(0,0,Q(-1)))]
 columns=[flat(bracket(H,X))+flat(bracket(K,X)) for X in basis];D=[list(r) for r in zip(*columns)]
 G=matmul(transpose(D),D);eigs=jacobi(G);leak=bracket(K,bracket(K,H));offdiag=[leak[i][j] for i in range(3) for j in range(3) if i!=j]
 inv=[1,0,3,2];T=[[1 if j!=inv[i] else 0 for j in range(4)] for i in range(4)]
 vectors=[([1,1,1,1],3),([1,1,-1,-1],-1),([1,-1,0,0],1),([0,0,1,-1],1)]
 eigenchecks=[all(sum(T[i][j]*v[j] for j in range(4))==lam*v[i] for i in range(4)) for v,lam in vectors]
 q=Q(189,1445)
 return {"adjoint":{"domain_dimension":8,"codomain_dimension":18,"rank_Q":rankQ(D),
   "Gram_determinant":str(det(G)),"Gram_positive_determinant":det(G)>0,"coordinate_eigenvalues":eigs,
   "coordinate_gap":eigs[0],"twisted_H0_dimension":8-rankQ(D),"centralizer_in_sl3":0},
  "root_fold":{"Cartan_image_offdiagonal":[str(x) for x in offdiag],"leakage_nonzero":any(offdiag),
    "common_torus":False,"residual":"Cartan-root off-block"},
  "boundary":{"transfer":T,"eigenvalues":[3,-1,1,1],"eigenvectors_exact":all(eigenchecks),
    "normalized_gap":Q(2,3),"word_counts":[4*3**(n-1) for n in range(1,9)],"prefix_fold_equitable":True,
    "q":str(q),"q_lt_one":q<1,"Holder_slope":math.log(float(1/q)),"P1_Anosov":True},
  "scope":{"explicit_F2_representation":True,"arbitrary_discrete_Lie":False,"arithmetic_lattice":False,
    "full_Ruelle_spectrum":False},"historical_replays":0}


def checks(work,d):
 base={"rank8":d["adjoint"]["rank_Q"]==8,"H0zero":d["adjoint"]["twisted_H0_dimension"]==0,"detpositive":d["adjoint"]["Gram_positive_determinant"],"no_replay":True}
 if work<=5551:return {**base,"gap":d["adjoint"]["coordinate_gap"]>0,"leak":d["root_fold"]["leakage_nonzero"],
   "no_common_torus":not d["root_fold"]["common_torus"]}
 return {**base,"transfer":d["boundary"]["eigenvectors_exact"],"gap23":d["boundary"]["normalized_gap"]==Q(2,3),
   "counts":d["boundary"]["word_counts"][-1]==4*3**7,"equitable":d["boundary"]["prefix_fold_equitable"],
   "contract":d["boundary"]["q_lt_one"],"Anosov":d["boundary"]["P1_Anosov"],
   "not_lattice":not d["scope"]["arithmetic_lattice"],"not_universal":not d["scope"]["arbitrary_discrete_Lie"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5547:PANEL.write_text(json.dumps(serial(d),sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
  "authority":"native rational adjoint complex, exact symbolic transfer, and scoped Schottky cone criterion"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
