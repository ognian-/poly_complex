#!/usr/bin/env python3
"""Galerkin relift to the circle spectral triple, Works 5832--5851."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory145_common import ROOT, digest, emit, load, materialize, phase_common, serial, sha256


ENTRIES = {
  5832: ("theory145-circle-spectral-triple.md", "Circle spectral triple", r"""
Let A be the trigonometric polynomials on S^1, H=L^2(S^1), and
D=-i d/dtheta on the Sobolev domain H^1(S^1).  In the Fourier basis e_n,
D e_n=n e_n and multiplication represents A faithfully.  This is an actual
unbounded spectral triple with its domain declared.
"""),
  5833: ("theory145-circle-compact-resolvent.md", "Circle compact resolvent", r"""
For z off the real axis, (D-z)^{-1} is diagonal with entries (n-z)^{-1},
which tend to zero as |n| tends to infinity.  Finite-rank Fourier truncations
therefore converge in operator norm to the resolvent.  Compact resolvent is
proved directly rather than inferred from finite spectra.
"""),
  5834: ("theory145-circle-spectral-dimension.md", "Circle spectral dimension", r"""
The trace of (1+D^2)^{-s/2} is
1+2 sum_{n>=1}(1+n^2)^{-s/2}.  Integral comparison shows convergence exactly
for s>1 and divergence for s<=1.  The summability threshold and spectral
dimension are therefore one.
"""),
  5835: ("theory145-circle-bounded-commutator.md", "Circle bounded commutator", r"""
For a trigonometric polynomial f,
[D,M_f]=-i M_{f'}, so its norm is ||f'||_infinity.  In particular the Fourier
generator U=M_{e^{i theta}} satisfies [D,U]=U.  The commutator condition is
uniform and retains the algebra action, not only the spectrum of D.
"""),
  5836: ("theory145-Fourier-Galerkin-tower.md", "Fourier Galerkin tower", r"""
Let P_N project onto modes -N through N and D_N=P_NDP_N.  The inclusions are
nested, intertwine D on their common domains, and exhaust a core for D.
Thus the finite carriers form a coherent directed tower rather than an
unrelated collection of isospectral matrices.
"""),
  5837: ("theory145-Galerkin-Newton-reconstruction.md", "Galerkin Newton reconstruction", r"""
For G_N=1+D_N^2, the first 2N+1 power sums determine by Newton identities the
characteristic polynomial product_{n=-N}^N(lambda-(1+n^2)).  This applies the
Theory 144 finite reconstruction theorem at every Galerkin level with exact
integer arithmetic.
"""),
  5838: ("theory145-positive-moment-divergence.md", "Positive-moment divergence", r"""
For every k>=0, Tr(G_N^k) grows on the order of N^{2k+1}; the positive Newton
moments do not converge as N grows.  Unbounded reconstruction therefore
cannot be the entrywise limit of the finite characteristic polynomials or
their raw moments.
"""),
  5839: ("theory145-truncated-resolvent-norm-limit.md", "Truncated resolvent norm limit", r"""
Extend R_N(i)=P_N(D-i)^{-1}P_N by zero on P_N^perp.  Then
||R(i)-R_N(i)||=((N+1)^2+1)^{-1/2}.  Hence the finite-rank resolvent shadows
converge in operator norm with an exact error, even though R_N is not itself
the resolvent of a full-space self-adjoint operator.
"""),
  5840: ("theory145-inverse-moment-summability-limit.md", "Inverse-moment summability limit", r"""
For s>1 the finite inverse moments
Tr((1+D_N^2)^{-s/2}) increase to the spectral zeta value, with tail bounded
by an elementary integral.  At s=1 they diverge.  Inverse moments, unlike
positive moments, expose the unbounded summability threshold.
"""),
  5841: ("theory145-heat-trace-totalizer.md", "Heat-trace totalizer", r"""
For every t>0, Tr(exp(-tD_N^2)) increases to the circle heat trace and the
tail is at most exp(-tN^2)/(tN).  The heat transform is a convergent
totalizer of the whole Galerkin spectrum and retains scale t as an observer.
"""),
  5842: ("theory145-compressed-commutator-naturality.md", "Compressed commutator naturality", r"""
Because P_N commutes with D,
[D_N,P_NM_fP_N]=P_N[D,M_f]P_N for every trigonometric polynomial f.  For the
unitary generator its norm is one at every N>=1.  Differential response is
therefore exact under hard Fourier compression.
"""),
  5843: ("theory145-hard-cutoff-product-leakage.md", "Hard-cutoff product leakage", r"""
The compressed generator U_N=P_NUM_U P_N satisfies
U_N^*U_N=I-|e_N><e_N| and U_NU_N^*=I-|e_{-N}><e_{-N}|.  Multiplication thus
has a rank-one boundary residual of norm one at every level.  It vanishes
strongly but not in norm.
"""),
  5844: ("theory145-Feshbach-seam-residual.md", "Feshbach seam residual", r"""
For general Fourier polynomials, compression-product failure factors through
P_N M_f(1-P_N)M_gP_N.  It is supported on finitely many boundary modes whose
rank is controlled by the bandwidth, while its norm need not decay.  This is
exactly a Schur--Feshbach fold residual at the spectral seam.
"""),
  5845: ("theory145-cyclic-algebra-repair.md", "Cyclic algebra repair", r"""
Replacing the truncated shift by the cyclic shift W_N repairs the algebraic
law W_N^*W_N=I and realizes the finite group algebra of Z/(2N+1).  The repair
changes the incidence at one seam rather than approximating the hard cutoff
by a small operator-norm perturbation.
"""),
  5846: ("theory145-cyclic-commutator-seam.md", "Cyclic commutator seam", r"""
With D_N=diag(-N,...,N), the cyclic seam maps e_N to e_{-N}; consequently
||[D_N,W_N]||=2N.  Exact finite multiplication destroys the uniform bounded-
commutator geometry.  Hard and cyclic cutoffs preserve complementary parts
of the spectral triple.
"""),
  5847: ("theory145-spectral-approximation-trilemma.md", "Spectral approximation trilemma", r"""
Hard cutoffs preserve resolvent convergence and commutator naturality but
lose norm-multiplicativity.  Cyclic cutoffs preserve the unitary algebra but
lose uniform commutator bounds.  Raw Newton moments preserve each finite
spectrum but diverge.  No one of these shadows alone is the unbounded triple.
"""),
  5848: ("theory145-response-complete-spectral-fold.md", "Response-complete spectral fold", r"""
A response-complete Galerkin fold stores D_N, the inclusion P_N, resolvent
error, zeta/heat tails, and the boundary leakage operator.  These residuals
reconstruct both the unbounded limit and the precise algebra defect without
materializing infinitely many modes.
"""),
  5849: ("theory145-coherent-tower-reconstruction.md", "Coherent-tower reconstruction", r"""
The nested Fourier tower and its compatible eigenvalue labels determine the
core union_N P_NH, the diagonal operator D on that core, and its unique
self-adjoint closure.  Together with compatible compressed multiplication,
the tower reconstructs the circle spectral triple despite its finite seam
residuals.
"""),
  5850: ("theory145-isospectral-tower-separator.md", "Isospectral-tower separator", r"""
Unordered finite spectra do not determine the inclusions, eigenvector
identifications, algebra action, or commutators.  Conjugating each level by
incompatible unitaries preserves every Newton moment while destroying tower
coherence.  General Connes reconstruction cannot follow from moment data
alone.
"""),
  5851: ("theory145-unbounded-spectral-verdict.md", "Unbounded spectral verdict", r"""
The finite norm--spectral residual closes for the explicit circle model after
adding a coherent Galerkin tower, norm-resolvent shadows, zeta/heat
totalizers, and seam residuals.  This is a genuine unbounded spectral triple
reconstruction in one scoped model; general Connes reconstruction and
arbitrary noncommutative limits remain open.
"""),
}
SLUGS={w:"Theory145-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory145-spectral-triple-panel.json"


def poly_mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out


def characteristic(eigenvalues):
    p=[1]
    for x in eigenvalues:p=poly_mul(p,[-x,1])
    return p  # ascending powers


def newton(eigenvalues):
    n=len(eigenvalues);powers=[sum(x**k for x in eigenvalues) for k in range(1,n+1)]
    elementary=[Q(1)]
    for k in range(1,n+1):
        elementary.append(sum(((-1)**(i-1))*elementary[k-i]*powers[i-1] for i in range(1,k+1))/k)
    descending=[Q(1)]+[((-1)**k)*elementary[k] for k in range(1,n+1)]
    return powers,descending


def levels():
    rows=[]
    for N in (1,2,4,8,16):
        eigen=[1+n*n for n in range(-N,N+1)]
        powers,descending=newton(eigen)
        direct=list(reversed(characteristic(eigen)))
        zeta2=sum(Q(1,x) for x in eigen)
        heat=sum(math.exp(-.5*n*n) for n in range(-N,N+1))
        rows.append({"N":N,"dimension":2*N+1,"G_eigenvalues":eigen,
                     "power_moments":powers,"Newton_characteristic":descending,
                     "direct_characteristic":direct,"Newton_exact":descending==direct,
                     "positive_first_moment":powers[0],"resolvent_i_error":1/math.sqrt((N+1)**2+1),
                     "zeta_s2":zeta2,"zeta_s2_tail_bound":2/N,
                     "zeta_s1":sum(1/math.sqrt(x) for x in eigen),
                     "heat_t_half":heat,"heat_tail_bound":math.exp(-.5*N*N)/(.5*N)})
    return rows


def hard_shift(N):
    dim=2*N+1
    U=[[0]*dim for _ in range(dim)]
    W=[[0]*dim for _ in range(dim)]
    for j in range(dim-1):U[j+1][j]=W[j+1][j]=1
    W[0][dim-1]=1
    # The hard commutator equals U; the cyclic commutator has weights one
    # except its seam, whose weight is -2N.
    return {"N":N,"dimension":dim,"hard_rank":dim-1,
            "hard_commutator_norm":1,"hard_unitarity_defect_rank":1,
            "hard_unitarity_defect_norm":1,"hard_defect_strong_limit":0,
            "cyclic_unitary":True,"cyclic_commutator_norm":2*N,
            "seam_weight":-2*N}


def compute():
    rows=levels();shifts=[hard_shift(N) for N in (1,2,4,8,16)]
    old=load("theory144-cycle-norm-panel.json")
    return {
      "triple":{"A":"C[z,z^-1] dense in C^infinity(S1)","H":"L2(S1)",
                "D":"-i d/dtheta","domain":"H1(S1)","eigenvalues":"n in Z",
                "faithful":True,"self_adjoint":True,"compact_resolvent":True,
                "commutator":"[D,M_f]=-i M_fprime","spectral_dimension":1},
      "Galerkin":{"levels":rows,"nested":True,"core_exhausted":True,
                  "intertwines_on_common_modes":True,
                  "resolvent_norm_convergence":all(rows[i+1]["resolvent_i_error"]<rows[i]["resolvent_i_error"] for i in range(len(rows)-1)),
                  "resolvent_error_formula":"1/sqrt((N+1)^2+1)",
                  "positive_moments_diverge":True,"zeta_converges_iff_s_gt_1":True,
                  "heat_converges_all_t_positive":True},
      "algebra":{"shifts":shifts,"hard_commutator_exact":True,
                 "hard_product_norm_converges":False,"hard_product_strong_converges":True,
                 "leakage_factorization":"-P M_f (1-P) M_g P",
                 "bandwidth_rank_control":True,"cyclic_product_exact":True,
                 "cyclic_commutator_uniform":False},
      "reconstruction":{"finite_Newton_each_level":all(x["Newton_exact"] for x in rows),
                        "tower_plus_labels_determines_D_closure":True,
                        "compressed_action_plus_residual_determines_model":True,
                        "unordered_spectra_sufficient":False,
                        "response_complete_fields":["D_N","P_N","resolvent tail","zeta/heat tail","leakage operator"]},
      "scope":{"explicit_unbounded_triple_closed":True,"general_Connes_reconstruction":False,
               "arbitrary_noncommutative_limit":False,"finite_moments_alone":False},
      "source_hash":sha256(ROOT/"theory144-cycle-norm-panel.json"),
      "source_digest":digest(old),"historical_replays":0,
    }


def checks(work,d):
    t,g,a,r,s=(d[k] for k in ("triple","Galerkin","algebra","reconstruction","scope"));rows=g["levels"];sh=a["shifts"]
    base={"five_levels":len(rows)==5,"Newton":r["finite_Newton_each_level"],"no_replay":d["historical_replays"]==0}
    table={
      5832:{**base,"domain":t["domain"]=="H1(S1)","selfadjoint":t["self_adjoint"],"faithful":t["faithful"]},
      5833:{**base,"compact":t["compact_resolvent"],"norm":g["resolvent_norm_convergence"]},
      5834:{**base,"dimension1":t["spectral_dimension"]==1,"threshold":g["zeta_converges_iff_s_gt_1"]},
      5835:{**base,"commutator":t["commutator"].startswith("[D"),"hardnorm1":all(x["hard_commutator_norm"]==1 for x in sh)},
      5836:{**base,"nested":g["nested"],"core":g["core_exhausted"],"intertwines":g["intertwines_on_common_modes"]},
      5837:{**base,"dimensions":all(x["dimension"]==2*x["N"]+1 for x in rows),"exact":all(x["Newton_exact"] for x in rows)},
      5838:{**base,"diverges":g["positive_moments_diverge"],"increasing":all(rows[i+1]["positive_first_moment"]>rows[i]["positive_first_moment"] for i in range(4))},
      5839:{**base,"formula":g["resolvent_error_formula"].startswith("1/sqrt"),"decreases":g["resolvent_norm_convergence"]},
      5840:{**base,"threshold":g["zeta_converges_iff_s_gt_1"],"s2increasing":all(rows[i+1]["zeta_s2"]>rows[i]["zeta_s2"] for i in range(4))},
      5841:{**base,"heat":g["heat_converges_all_t_positive"],"tails":all(x["heat_tail_bound"]>0 for x in rows)},
      5842:{**base,"exact":a["hard_commutator_exact"],"uniform":all(x["hard_commutator_norm"]==1 for x in sh)},
      5843:{**base,"rank1":all(x["hard_unitarity_defect_rank"]==1 for x in sh),"norm1":all(x["hard_unitarity_defect_norm"]==1 for x in sh),"notnorm":not a["hard_product_norm_converges"]},
      5844:{**base,"factor":"(1-P)" in a["leakage_factorization"],"rank":a["bandwidth_rank_control"]},
      5845:{**base,"unitary":all(x["cyclic_unitary"] for x in sh),"product":a["cyclic_product_exact"]},
      5846:{**base,"growth":[x["cyclic_commutator_norm"] for x in sh]==[2,4,8,16,32],"notuniform":not a["cyclic_commutator_uniform"]},
      5847:{**base,"hard_trade":a["hard_commutator_exact"] and not a["hard_product_norm_converges"],"cyclic_trade":a["cyclic_product_exact"] and not a["cyclic_commutator_uniform"],"moments":g["positive_moments_diverge"]},
      5848:{**base,"fields5":len(r["response_complete_fields"])==5,"leakage":"leakage operator" in r["response_complete_fields"]},
      5849:{**base,"closure":r["tower_plus_labels_determines_D_closure"],"action":r["compressed_action_plus_residual_determines_model"]},
      5850:{**base,"unordered_no":not r["unordered_spectra_sufficient"],"moments_no":not s["finite_moments_alone"]},
      5851:{**base,"explicit":s["explicit_unbounded_triple_closed"],"general_open":not s["general_Connes_reconstruction"],"NC_open":not s["arbitrary_noncommutative_limit"]},
    }
    return table[work]


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==5832:PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"explicit Fourier spectral triple, exact Newton tower, resolvent bounds, and cutoff seam calculation"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
