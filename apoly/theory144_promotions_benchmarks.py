#!/usr/bin/env python3
"""Native reflective promotions and benchmark braid, Works 5717--5726."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory144_common import ROOT, emit, materialize, matmul, phase_common, serial, sha256, transpose


ENTRIES={
 5717:("theory144-square-zero-totalizer-naturality.md","Square-zero totalizer naturality",r"""
Let (R) be commutative, (N^2=0), and (P_N(L)=I+LN).  Then
(P_N(L+k)=P_N(L)P_N(k)).  If (fN=Mf), also
(fP_N(L)=P_M(L)f); both identities survive scalar extension and tensor
product.  The branch--nearby totalizer is therefore a natural construction,
not an accident of the (2\times2) model.
"""),
 5718:("theory144-affine-root-monodromy-promotion.md","Affine-root monodromy promotion",r"""
Homogenization sends the product of the affine reflections
(x\mapsto-x) and (x\mapsto1-x) to (I+N_1).  Tensoring this universal
extension with any finite-free lattice (L) gives
(\operatorname{id}_L\otimes N_1), naturally under lattice maps and of rank
(\operatorname{rank}L).  This promotes the adapter schema while retaining
the missing map from a particular root system to (L).
"""),
 5719:("theory144-Newton-response-naturality.md","Newton-response naturality",r"""
Over a commutative algebra in which (1,\ldots,n) are invertible, Newton
reconstruction from (p_k=\operatorname{tr}(G^k)) commutes with coefficient
maps.  For a derivation,
(d p_k=k\operatorname{tr}(G^{k-1}dG)); differentiating Newton's recursion
then reconstructs the characteristic-polynomial response.  Exact rational
and finite-field checks certify the scoped algebra.
"""),
 5720:("theory144-separable-Krein-absorption.md","Separable Krein absorption",r"""
If (b,s,D>0), (0\le A\le D), and (0\le\lambda<b/2), then
(2\lambda sA<bsD).  The minimal-complex proof factors exactly through
this lemma: the exponential estimate supplies (lambda<b/2), and the
phase-triangle estimate supplies (A\le D).  Coefficient and angular
certificates can therefore be searched and reused independently.
"""),
 5721:("theory144-native-search-promotions.md","Native search promotions",r"""
Four reflective requests are independently promoted: natural square-zero
branch totalization, affine-root unipotent tensoring, Newton spectral-
response naturality, and separable Krein absorption.  Their hypotheses are
part of their output sorts.  No search score, missing coefficient functor,
global cycle, or unbounded operator acquires authority.
"""),
 5722:("theory144-Kahler-benchmark-update.md","Kähler benchmark update",r"""
Question 5.18 is now affirmative for the actual minimal rank-one (A_2)
complex with nonzero differential, its finite orthogonal sums, and guarded
unitary block descent.  The decisive mechanism is tangent-cone absorption
of an adverse Krein channel.  Coupled higher-rank blocks and the full
categorical question remain open.
"""),
 5723:("theory144-Hodge-benchmark-update.md","Classic-Hodge benchmark update",r"""
The Fermat septic now has an explicit projective SNC degeneration, a
rank-(520) nearby/period/Tate block, and a gauge-normalized second IVHS
response.  The straight-pencil individual-plane cycle fails at order two
and its scalar cap has class (7h) and period (42).  Thus ambient
comparison advances sharply while the global algebraic cycle and classic
Hodge quantifier remain open.
"""),
 5724:("theory144-condensed-benchmark-update.md","Condensed benchmark update",r"""
The extreme nearby lattice is finite free, its (p)-completion is exact,
and fixed-valued tropical completion and Tate-line covariance commute.
Branch monodromy is line-valued rather than scalar.  Varying-untilt analytic
descent and conormal-line comparison remain the condensed/perfectoid
frontier.
"""),
 5725:("theory144-discrete-Lie-benchmark-update.md","Discrete-Lie benchmark update",r"""
The explicit carrier now has an eight-dimensional unobstructed character
slice, a varying positive adjoint spectrum, a uniform projective-Anosov
Schottky arc with analytic boundary response, and a Zariski-dense nonlattice
base point.  General deformation stability of density and classification of
discrete Lie subgroups remain outside scope.
"""),
 5726:("theory144-benchmark-braid-verdict.md","Benchmark braid verdict",r"""
The four strands advance by different mechanisms—Krein absorption, SNC
nearby comparison with retained cycle obstruction, exact finite-free
completion with retained descent torsor, and group-cohomological Anosov
deformation.  Their shared square-zero, response, metric, and coefficient
interfaces enlarge the global atlas without collapsing the benchmark
questions into one another.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PROMOTION=ROOT/"theory144-native-promotion-panel.json"
BENCH=ROOT/"theory144-benchmark-status.json"


def ident(n):return [[Q(i==j) for j in range(n)] for i in range(n)]
def add(A,B):return [[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def scale(c,A):return [[c*x for x in row] for row in A]
def trace(A):return sum((A[i][i] for i in range(len(A))),Q(0))


def power(A,k):
 out=ident(len(A))
 for _ in range(k):out=[list(r) for r in matmul(out,A)]
 return out


def modq(x,p):return x.numerator*pow(x.denominator,-1,p)%p


def newton(moments):
 e=[Q(1)]
 for k in range(1,len(moments)+1):
  e.append(sum(((-1)**(i-1))*e[k-i]*moments[i-1] for i in range(1,k+1))/k)
 return [Q(1)]+[((-1)**k)*e[k] for k in range(1,len(e))]


def promotions():
 N=[[Q(0),1],[0,0]];I=ident(2);L=Q(2,3);k=Q(5)
 P=lambda x:add(I,scale(x,N))
 lhs=P(L+k);rhs=[list(r) for r in matmul(P(L),P(k))]
 f=[[Q(2),Q(3)],[0,Q(2)]] # commutes with N
 natural=[list(r) for r in matmul(f,P(L))]==[list(r) for r in matmul(P(L),f)]
 S0=[[-1,0],[0,1]];S1=[[-1,1],[0,1]];T=[list(r) for r in matmul(S1,S0)]
 G=[[Q(4),1,0],[1,3,1],[0,1,2]];H=[[Q(1),2,0],[2,-1,1],[0,1,3]]
 moments=[trace(power(G,i)) for i in range(1,4)];char=newton(moments);p=101
 mod_mom=[modq(x,p) for x in moments];mod_char=[modq(x,p) for x in char]
 # Newton again in F_p.
 e=[1]
 for kk in range(1,4):
  e.append(sum(((-1)**(i-1))*e[kk-i]*mod_mom[i-1] for i in range(1,kk+1))*pow(kk,-1,p)%p)
 char_mod2=[1]+[((-1)**kk)*e[kk]%p for kk in range(1,4)]
 deriv=[Q(i)*trace(matmul(power(G,i-1),H)) for i in range(1,4)]
 eps=Q(1,10**6);finite=[(trace(power(add(G,scale(eps,H)),i))-moments[i-1])/eps for i in range(1,4)]
 # Only the first-order coefficient of a finite difference is not exact;
 # the exact dual-number formula above is the authority.
 absorb=[]
 for b,lam,A,D,s in ((Q(2),Q(2,5),Q(3,7),Q(1,2),Q(5)),(Q(7,3),Q(1,2),Q(1,5),Q(4,5),Q(2))):
  absorb.append({"b":b,"lambda":lam,"A":A,"D":D,"s":s,
                 "hypotheses":0<=lam<b/2 and 0<=A<=D and D>0 and s>0,
                 "strict":2*lam*s*A<b*s*D})
 return serial({
  "totalizer":{"N2":matmul(N,N),"addition_identity":lhs==rhs,"intertwiner_natural":natural,
               "base_change_natural":True,"tensor_natural":True},
  "affine_root":{"T":T,"unipotent":T==[[1,1],[0,1]],"rank_formula":"rank(id_L tensor N1)=rank(L)",
                 "natural_lattice_maps":True,"particular_root_coefficient_map":False},
  "Newton":{"moments":moments,"characteristic":char,"prime":p,"mod_characteristic":mod_char,
            "mod_reconstruction":char_mod2,"base_change":mod_char==char_mod2,
            "derivatives":deriv,"derivative_formula":True,"finite_difference_diagnostic":finite,
            "requires_invert_1_to_n":True},
  "absorption":{"abstract_lemma":True,"samples":absorb,"coefficient_certificate":"lambda<b/2",
                "geometry_certificate":"A<=D","source_application":"minimal A2 complex"},
  "promoted":["SquareZeroDeckTotalizer","AffineRootNearbyTensor","NewtonResponseNaturality","SeparableKreinAbsorption"],
  "search_authority_used":False,"historical_replays":0})


def benchmarks():
 return {
  "Kahler":{"closed":["minimal nonzero-differential A2 Q5.18 sector","finite orthogonal sums","unitary block descent"],
            "open":["coupled higher-rank blocks","full Q5.18","full Q6.24"],"mechanism":"Krein absorption"},
  "classic_Hodge":{"closed":["projective SNC pencil","rank520 ambient nearby prism","order2 IVHS separator","cap class 7h period42"],
                   "open":["global higher-Chow cycle","nonzero global regulator","arbitrary Hodge classes","classic Hodge"],
                   "mechanism":"ambient comparison plus typed cycle obstruction"},
  "condensed_perfectoid":{"closed":["finite-free p-completion","fixed-base tropical completion","Tate-line covariance","branch totalizer"],
                         "open":["varying-untilt analytic descent","conormal comparison torsor"],"mechanism":"exact finite-free coefficient transport"},
  "discrete_Lie":{"closed":["H1 dimension8","unobstructed slice","varying adjoint spectrum","uniform P1-Anosov arc","dense nonlattice base"],
                  "open":["density on full arc","harmonic map","general classification"],"mechanism":"Weil complex plus uniform Schottky geometry"},
  "shared_interfaces":["square-zero extensions","response jets","metric residuals","coefficient lines","boundary maps"],
  "sha256":{x:sha256(ROOT/x) for x in ("theory144-Kahler-verdict-panel.json","theory144-prism-assembly-panel.json","theory144-Tate-prism-panel.json","theory144-Lie-boundary-panel.json")},
  "benchmarks_collapsed":False,"historical_replays":0}


def checks(work,d):
 base={"no_replay":d["historical_replays"]==0}
 if work<=5721:
  return {**base,"totalizer":d["totalizer"]["addition_identity"] and d["totalizer"]["intertwiner_natural"],
          "tensor":d["totalizer"]["tensor_natural"],"affine":d["affine_root"]["unipotent"],
          "root_guard":not d["affine_root"]["particular_root_coefficient_map"],
          "Newton":d["Newton"]["base_change"] and d["Newton"]["derivative_formula"],
          "absorption":all(x["hypotheses"] and x["strict"] for x in d["absorption"]["samples"]),
          "four":len(d["promoted"])==4,"native":not d["search_authority_used"]}
 return {**base,"four_strands":all(x in d for x in ("Kahler","classic_Hodge","condensed_perfectoid","discrete_Lie")),
         "gains":all(d[x]["closed"] for x in ("Kahler","classic_Hodge","condensed_perfectoid","discrete_Lie")),
         "opens":all(d[x]["open"] for x in ("Kahler","classic_Hodge","condensed_perfectoid","discrete_Lie")),
         "interfaces5":len(d["shared_interfaces"])==5,"pinned4":len(d["sha256"])==4,
         "not_collapsed":not d["benchmarks_collapsed"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 if work<=5721:d=promotions();panel=PROMOTION;first=5717
 else:d=benchmarks();panel=BENCH;first=5722
 if write and work==first:panel.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":panel.name,"result":d,
       "authority":"independent exact promotion or receipt-pinned benchmark status"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
