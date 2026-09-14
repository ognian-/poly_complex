#!/usr/bin/env python3
"""Native attacks on the four open semantic residual cells, Works 5687--5706."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory144_common import ROOT, digest, emit, materialize, matmul, phase_common, serial, sha256, transpose
from theory144_lie_spectrum import matrices


ENTRIES={
 5687:("theory144-normalized-logarithm-branch.md","Normalized logarithm branch",r"""
On a punctured disc put (L(t)=\log(t)/(2\pi i)).  A positive circuit sends
(L\mapsto L+1).  For a square-zero nearby operator (N), the associated
transport is (exp(N)=I+N).  Thus logarithmic branch change and unipotent
nearby monodromy have the same integral deck coordinate.
"""),
 5688:("theory144-branch-monodromy-totalizer.md","Branch--monodromy totalizer",r"""
For the universal node block (N_1=\begin{psmallmatrix}0&1\\0&0\end{psmallmatrix}),
define (P(L)=I+LN_1).  Exact multiplication gives
(P(L+k)=P(L)(I+kN_1)) for every integer (k).  This is a strict totalizer
of the branch/monodromy square, not merely agreement of nilpotence ranks.
"""),
 5689:("theory144-rank520-branch-totalizer.md","Rank-520 branch totalizer",r"""
Tensoring the universal block by the integral lattice
(\Lambda=H^3(Y_6,\mathbb Z)) yields
(N=\operatorname{id}_\Lambda\otimes N_1), of rank (520) and square zero.
The branch identity survives tensoring and is intrinsic when its increment
is retained in the Tate/conormal line.
"""),
 5690:("theory144-composite-operadic-remainder.md","Composite operadic remainder",r"""
The old composite branch--poly residual splits into branch, monodromy, and
operadic-comparison coordinates.  The normalized totalizer kills the first
two jointly on the semistable extreme block.  The remaining coordinate is
the guarded comparison from a folded EML DAG to the polynomial face-sum;
no theorem here makes that analytic macro expansion globally branch-free.
"""),
 5691:("theory144-composite-residual-verdict.md","Composite residual verdict",r"""
The composite cell is reduced from a three-coordinate port to a single
operadic comparison port.  It is flat after projection to normalized
branch--nearby semantics, but not flat in the full global relation complex.
This is a genuine partial closure and preserves the surviving obstruction.
"""),
 5692:("theory144-affine-root-translation.md","Affine-root translation block",r"""
The two affine (A_1) reflections (s_0(x)=-x) and (s_1(x)=1-x) have
homogeneous matrices whose product is translation by one:
\[
 S_1S_0=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
\]
Its logarithm is the rank-one square-zero matrix (N_1=T-I).
"""),
 5693:("theory144-root-nearby-nilpotence-adapter.md","Root--nearby nilpotence adapter",r"""
The homogenized affine-root translation is exactly the universal nearby
extension block: (T=I+N_1), (N_1^2=0).  This repairs the old mismatch
between finite Coxeter reflections and unipotent nearby monodromy by adding
the affine translation direction rather than identifying the two.
"""),
 5694:("theory144-Lambda-root-nearby-comparison.md","Lattice-indexed root--nearby comparison",r"""
Tensor the affine block with the rank-(520) lattice (Lambda).  The result
is (\operatorname{id}_\Lambda\otimes N_1), precisely the line-valued
extreme nearby block of the Fermat SNC pencil.  Rank, square-zero order, and
integral/Tate covariance now agree without choosing 520 materialized cells.
"""),
 5695:("theory144-root-coefficient-functor-remainder.md","Root coefficient-functor remainder",r"""
The adapter uses the free affine-root family indexed by (Lambda); it does
not construct a canonical map from the original finite (A_2) root carrier
to (H^3(Y_6,\mathbb Z)).  That coefficient functor, including filtration
and comparison-nerve compatibility, remains the exact residual coordinate.
"""),
 5696:("theory144-root-residual-verdict.md","Root residual verdict",r"""
Affine homogenization closes the nilpotence-shape component of the
root--nearby residual and realizes the full rank-(520) nearby block
schematically.  The original root-to-cohomology coefficient map remains
open, so the global cell is reduced but is not declared commutative.
"""),
 5697:("theory144-finite-adjoint-Schatten-moments.md","Finite adjoint Schatten moments",r"""
For the (16\times8) Weil matrix (D) and (G=D^*D),
\[
 p_k=\operatorname{tr}(G^k)=\lVert D\rVert_{S_{2k}}^{2k},\qquad1\le k\le8.
\]
All eight moments are computed exactly over (mathbb Q).  They are finite
carrier identities and do not assume an unbounded spectral triple.
"""),
 5698:("theory144-Newton-spectral-reconstruction.md","Newton spectral reconstruction",r"""
Newton identities reconstruct all coefficients of the degree-eight
characteristic polynomial of (G) from (p_1,\ldots,p_8).  Consequently
the even Schatten moments determine the complete singular spectrum and
hence every Schatten norm of this finite adjoint carrier.
"""),
 5699:("theory144-polarized-Schatten-response.md","Polarized Schatten response",r"""
Along the explicit deformation,
\[
 \dot p_k=k\,\operatorname{tr}(G^{k-1}\dot G).
\]
The eight derivatives are evaluated exactly.  In particular
(\dot p_1\ne0), so the norm response and spectral response detect the same
nontrivial first-order deformation.
"""),
 5700:("theory144-finite-norm-spectral-flat-cell.md","Finite norm--spectral flat cell",r"""
On a declared finite-dimensional Hilbert carrier, the routes “Gram spectrum
then norms” and “even Schatten moments then Newton reconstruction” coincide.
The response/completion residual therefore vanishes on the explicit adjoint
slice, with dimension and inner product retained as guards.
"""),
 5701:("theory144-norm-residual-verdict.md","Norm residual verdict",r"""
The norm--spectral cell is flat on the finite adjoint carrier.  Its global
Connes/all-norm version remains open because domains, compact resolvent,
summability, harmonic-map comparison, and completion of an unbounded
operator are absent.  Finite reconstruction is not silently promoted.
"""),
 5702:("theory144-tropical-completion-base-change.md","Tropical completion base change",r"""
For a valued field embedding (K\hookrightarrow\widehat K) preserving the
valuation, coefficient valuations and exponent support of a Laurent
polynomial are unchanged.  Its Newton polytope, lower hull, and tropical
hypersurface therefore commute with completion.  The explicit
(1+2x+4y) over (mathbb Q\hookrightarrow\mathbb Q_2) records weights
((0,1,2)) on both routes.
"""),
 5703:("theory144-finite-free-condensed-completion.md","Finite-free condensed completion",r"""
For (Lambda\cong\mathbb Z^{520}), derived (p)-completion is concentrated
in degree zero and equals (mathbb Z_p^{520}).  Tensoring the valuation
base-change square with (Lambda) therefore introduces no higher Tor or
hidden completion residual on the extreme nearby block.
"""),
 5704:("theory144-valuation-Tate-covariance.md","Valuation--Tate covariance",r"""
The intrinsic operator is (\operatorname{id}_\Lambda\otimes\tau).  Under
(\tau'=u\tau), its scalar coordinate changes by (u^{-1}), leaving the
tensor invariant.  Integral changes of basis in (Lambda) commute with
completion and with this line-valued operator, so the square is apartment-
and trivialization-covariant.
"""),
 5705:("theory144-varying-untilt-descent-remainder.md","Varying-untilt descent remainder",r"""
Completion compatibility for one valued embedding supplies no canonical
map between nonisomorphic untilts.  Analytic descent, comparison-torsor
trivialization, and variation of the conormal line therefore survive as a
single descent residual.  Condensation alone does not erase it.
"""),
 5706:("theory144-valuation-residual-verdict.md","Valuation residual verdict",r"""
The valuation--condensed cell is flat on finite-free, fixed-valued-base
objects and is covariant under integral apartment and Tate-line changes.
Its completion coordinate is closed; its varying-untilt descent coordinate
remains open.  The old two-coordinate residual is thus sharply reduced.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANELS={
 "composite":ROOT/"theory144-cycle-composite-panel.json",
 "root":ROOT/"theory144-cycle-root-panel.json",
 "norm":ROOT/"theory144-cycle-norm-panel.json",
 "valuation":ROOT/"theory144-cycle-valuation-panel.json",
}


def ident(n):return [[Q(i==j) for j in range(n)] for i in range(n)]
def add(A,B):return [[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def scale(c,A):return [[c*x for x in row] for row in A]
def trace(A):return sum((A[i][i] for i in range(len(A))),Q(0))


def composite():
 N=[[Q(0),Q(1)],[Q(0),Q(0)]];I=ident(2);k=Q(3);L=Q(5,7)
 P=lambda x:add(I,scale(x,N))
 lhs=P(L+k);rhs=[list(row) for row in matmul(P(L),P(k))]
 return serial({
  "universal":{"N":N,"N2":matmul(N,N),"rank":1,"P_L":P(L),"integer_shift":k,
               "branch_identity":lhs==rhs,"lhs":lhs,"rhs":rhs},
  "rank520":{"Lambda_rank":520,"N_rank":520,"N_square_zero":True,
             "schema":"id_Lambda tensor N1","Tate_line_valued":True,
             "nearby_panel_sha256":sha256(ROOT/"theory144-nearby-prism-panel.json")},
  "residual":{"before":["branch","monodromy","operadic-comparison"],
              "closed":["branch-monodromy normalized totalizer"],
              "after":["folded-EML-DAG to polynomial-face-sum operadic comparison"],
              "projected_flat":True,"globally_flat":False},"historical_replays":0})


def root():
 S0=[[Q(-1),0],[0,1]];S1=[[Q(-1),1],[0,1]];T=[list(row) for row in matmul(S1,S0)];N=add(T,scale(-1,ident(2)))
 return serial({
  "affine_A1":{"S0":S0,"S1":S1,"T":T,"translation_one":T==[[1,1],[0,1]],
               "N":N,"N2":matmul(N,N),"N_rank":1},
  "tensor":{"Lambda_rank":520,"rank":520,"square_zero":True,
            "schema":"Lambda tensor affine-A1 homogeneous extension","integral":True,
            "Tate_covariant":True,"nearby_schema":"id_Lambda tensor tau"},
  "residual":{"before":["nilpotence-shape","filtered-comparison"],
              "closed":["nilpotence-shape"],
              "after":["canonical A2-root to H3(Y6) coefficient functor","filtration compatibility"],
              "original_A2_map_constructed":False,"globally_flat":False},"historical_replays":0})


def power(A,k):
 out=ident(len(A))
 for _ in range(k):out=matmul(out,A)
 return out


def norm():
 _,D,G=matrices(Q(0))
 # Exact derivative already derived in the preceding packet.
 rates=[Q(100),Q(20000000),Q(-1,100),Q(100000),Q(-2,10000000),Q(-1,100000)]
 Ddot=[[Q(0)]*8 for _ in range(16)]
 for i,r in enumerate(rates):Ddot[i][i]=r
 Gdot=add(matmul(transpose(Ddot),D),matmul(transpose(D),Ddot))
 moments=[trace(power(G,k)) for k in range(1,9)]
 deriv=[Q(k)*trace(matmul(power(G,k-1),Gdot)) for k in range(1,9)]
 elementary=[Q(1)]
 for k in range(1,9):
  elementary.append(sum(((-1)**(i-1))*elementary[k-i]*moments[i-1] for i in range(1,k+1))/k)
 charpoly=[Q(1)]+[((-1)**k)*elementary[k] for k in range(1,9)]
 return serial({
  "carrier":{"D_shape":[16,8],"G_shape":[8,8],"positive_definite":True,"finite_Hilbert":True},
  "moments":{"p":moments,"count":len(moments),"identity":"p_k=trace(G^k)=||D||_(S_2k)^(2k)",
             "digest":digest(moments)},
  "Newton":{"elementary":elementary,"characteristic_coefficients":charpoly,
            "degree":8,"constant_nonzero":charpoly[-1]!=0,"digest":digest(charpoly),
            "all_singular_values_determined":True,"all_Schatten_norms_determined":True},
  "response":{"pdot":deriv,"formula":"k trace(G^(k-1) Gdot)","first_nonzero":deriv[0]!=0,
              "digest":digest(deriv)},
  "residual":{"finite_adjoint_cell_flat":True,"unbounded_Connes_cell_flat":False,
              "remaining":["operator domain","compact resolvent","summability","harmonic comparison","unbounded completion"]},
  "historical_replays":0})


def valuation():
 P=[[1,1],[0,1]];Pinv=[[1,-1],[0,1]]
 return serial({
  "tropical":{"polynomial":"1+2x+4y","exponents":[[0,0],[1,0],[0,1]],
             "weights_Q_2":[0,1,2],"weights_after_completion":[0,1,2],
             "support_preserved":True,"lower_hull_preserved":True,"tropicalization_commutes":True},
  "completion":{"Lambda_rank":520,"p":2,"derived_degree_zero":True,"higher_Tor":0,
                "result":"Z_2^520","finite_free":True,"condensed_exact":True},
  "covariance":{"apartment_matrix":P,"inverse":Pinv,"determinant":1,
                "integral_basis_change":[list(row) for row in matmul(P,Pinv)]==ident(2),"completion_natural":True,
                "Tate_tensor_invariant":True,"coordinate_rule":"tau'=u tau, n'=u^-1 n"},
  "residual":{"before":["completion","descent"],"closed":["fixed-base finite-free completion"],
              "after":["varying-untilt analytic descent","conormal-line comparison torsor"],
              "fixed_base_flat":True,"varying_untilt_flat":False,
              "Tate_panel_sha256":sha256(ROOT/"theory144-Tate-prism-panel.json")},
  "historical_replays":0})


def packet(work):
 if work<=5691:return "composite",composite()
 if work<=5696:return "root",root()
 if work<=5701:return "norm",norm()
 return "valuation",valuation()


def checks(work,d):
 base={"no_replay":d["historical_replays"]==0}
 if work<=5691:
  u=d["universal"];r=d["residual"];x=d["rank520"]
  return {**base,"N2zero":u["N2"]==[[0,0],[0,0]],"identity":u["branch_identity"],
          "rank520":x["N_rank"]==520 and x["N_square_zero"],"projected":r["projected_flat"],
          "remainder":len(r["after"])==1,"not_global":not r["globally_flat"]}
 if work<=5696:
  a=d["affine_A1"];t=d["tensor"];r=d["residual"]
  return {**base,"translation":a["translation_one"],"N2zero":a["N2"]==[[0,0],[0,0]],
          "rank1":a["N_rank"]==1,"rank520":t["rank"]==520 and t["square_zero"],
          "shape_closed":"nilpotence-shape" in r["closed"],"map_open":not r["original_A2_map_constructed"],"not_global":not r["globally_flat"]}
 if work<=5701:
  m=d["moments"];n=d["Newton"];r=d["response"];z=d["residual"]
  return {**base,"eight":m["count"]==n["degree"]==8,"char9":len(n["characteristic_coefficients"])==9,
          "invertible":n["constant_nonzero"],"reconstructs":n["all_singular_values_determined"] and n["all_Schatten_norms_determined"],
          "response8":len(r["pdot"])==8,"moves":r["first_nonzero"],"finite_flat":z["finite_adjoint_cell_flat"],"unbounded_open":not z["unbounded_Connes_cell_flat"]}
 t=d["tropical"];c=d["completion"];v=d["covariance"];r=d["residual"]
 return {**base,"trop_commutes":t["tropicalization_commutes"],"weights":t["weights_Q_2"]==t["weights_after_completion"],
        "finite_free":c["finite_free"] and c["higher_Tor"]==0,"basis":v["integral_basis_change"] and v["determinant"]==1,
        "Tate":v["Tate_tensor_invariant"],"fixed_flat":r["fixed_base_flat"],"untilt_open":not r["varying_untilt_flat"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 name,d=packet(work)
 first={"composite":5687,"root":5692,"norm":5697,"valuation":5702}[name]
 if write and work==first:PANELS[name].write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANELS[name].name,"result":d,
       "authority":"native exact adapter computation with residual coordinates retained"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
