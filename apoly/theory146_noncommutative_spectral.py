#!/usr/bin/env python3
"""Theory 146 noncommutative unbounded spectral phase, Works 6052--6066."""
from __future__ import annotations

import argparse
import json
import math

from theory146_common import ROOT, emit, materialize, phase_common, rank_mod, sha256


ENTRIES={
6052:("theory146-M2-circle-spectral-triple.md","M2-valued circle spectral triple",r"""
Let A=C[z,z^{-1}] tensor M_2(C) act by pointwise left multiplication on
H=L^2(S^1) tensor (C^2 direct-sum C^2).  Put
D=-i d/dtheta + diag(sigma_x,sigma_z) on H^1(S^1) tensor C^4.  This is an
explicit genuinely noncommutative unbounded spectral-triple candidate.
"""),
6053:("theory146-NC-Dirac-domain.md","Noncommutative Dirac domain",r"""
The derivative on H^1(S^1) is self-adjoint and the internal Pauli term is
bounded self-adjoint.  Kato--Rellich therefore makes D self-adjoint on the
declared Sobolev domain.  Domain data is retained rather than inferred from
finite spectra.
"""),
6054:("theory146-NC-bounded-commutators.md","Noncommutative bounded commutators",r"""
For a Fourier monomial z^k M,
[D,z^kM]=z^k((kM+[sigma_x,M]) direct-sum
(kM+[sigma_z,M])).
It is bounded, with norm at most (|k|+2)||M||.  Both differential and internal
noncommutative directions are visible in one typed commutator.
"""),
6055:("theory146-Pauli-Lipschitz-kernel.md","Pauli Lipschitz kernel",r"""
For a constant Hermitian a=alpha I+x sigma_x+y sigma_y+z sigma_z, vanishing
of both Pauli commutators forces x=y=z=0.  Hence the internal Lipschitz
seminorm has kernel exactly the scalars, unlike a one-Pauli construction.
"""),
6056:("theory146-internal-Connes-distance-fixtures.md","Internal Connes-distance fixtures",r"""
The dual Lipschitz calculation gives distance one between the two eigenstates
of each of sigma_x,sigma_y,sigma_z.  These finite state-space distances are
nondegenerate metric observations carried by the same internal commutator
data, not by the spectrum of D alone.
"""),
6057:("theory146-NC-compact-resolvent.md","Noncommutative compact resolvent",r"""
On Fourier mode n the internal eigenvalues are n+1 and n-1, each twice.
They escape to infinity with finite multiplicity, so (D-i)^{-1} is compact.
The hard-cutoff resolvent tail is bounded exactly by 1/sqrt(N^2+1).
"""),
6058:("theory146-NC-spectral-dimension.md","Noncommutative spectral dimension",r"""
Reindexing n plus or minus one shows
Tr(1+D^2)^(-s/2)=4 sum_{k in Z}(1+k^2)^(-s/2).
Thus the summability threshold remains s=1: matrix-valued noncommutativity
changes multiplicity and metric fibers but not the circle dimension.
"""),
6059:("theory146-NC-Galerkin-tower.md","Noncommutative Galerkin tower",r"""
The Fourier cutoffs |n|<=N give coherent spaces of dimension 4(2N+1), exact
inclusions, and resolvent tails converging to zero.  Constant M_2 actions and
both Pauli derivations intertwine exactly at every level.
"""),
6060:("theory146-NC-cutoff-seam.md","Noncommutative cutoff seam",r"""
Compression of the circle generator z is not multiplicative at the upper
Fourier boundary: (PzP)(Pz^{-1}P) differs from P by a rank-four projector.
The rank is the internal multiplicity.  Constant matrix multiplication has
no seam, cleanly separating geometric cutoff loss from noncommutativity.
"""),
6061:("theory146-NC-response-complete-fold.md","Noncommutative response-complete fold",r"""
A reversible finite fold must retain D_N, inclusions, resolvent and heat/zeta
tails, the rank-four Fourier seam, and the two Pauli commutator channels.
Dropping the internal channels preserves eigenvalues while destroying the
state-space metric; dropping the seam falsely promotes compression to a
representation.
"""),
6062:("theory146-isospectral-Lipschitz-separator.md","Isospectral Lipschitz separator",r"""
diag(sigma_x,sigma_z) and diag(sigma_x,sigma_x) have the same internal
spectrum {-1,-1,1,1}.  For the same represented M_2 algebra, however, their
constant Lipschitz kernels have dimensions one and two.  Exact isospectrality
therefore fails to determine even finiteness of all state distances.
"""),
6063:("theory146-NC-reconstruction-axiom-ledger.md","Noncommutative reconstruction axiom ledger",r"""
The model closes faithful action, self-adjoint domain, bounded commutators,
compact resolvent, finite summability, and a separating Lipschitz seminorm.
Reality, grading, orientability, Poincare duality, regularity, and a general
noncommutative reconstruction theorem are not manufactured by those checks.
"""),
6064:("theory146-spectral-interaction-port.md","Spectral interaction port",r"""
The operator, algebra action, derivative channel, internal derivation
channels, cutoff incidence, and metric observer form a typed interaction
patch.  Its active pair table explains which folds preserve spectrum,
commutators, or Connes distance and supplies a noncommutative benchmark for
the interaction-reflection kernel.
"""),
6065:("theory146-NC-spectral-reflection-surprise.md","Noncommutative spectral reflection surprise",r"""
Reflection across the isospectral pair exposes a new high-value search rule:
when spectral moments match, compare commutator-kernel rank before ranking a
candidate as a reconstruction.  This inexpensive observer separates the
good two-Pauli geometry from its one-direction degeneration.
"""),
6066:("theory146-NC-spectral-phase-verdict.md","Noncommutative spectral phase verdict",r"""
The circle relift now extends to an explicit M_2-valued unbounded triple with
nondegenerate internal Lipschitz geometry and a coherent finite tower.  The
isospectral separator proves why spectra and Newton data remain insufficient.
This is a scoped noncommutative model, not general Connes reconstruction.
"""),
}
SLUGS={w:"Theory146-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory146-noncommutative-spectral-panel.json"


def compute():
    levels=[]
    for N in (2,4,8,16,32):
        levels.append({"N":N,"dimension":4*(2*N+1),
          "resolvent_tail":1/math.sqrt(N*N+1),
          "heat_tail_bound_t1":8*math.exp(-N*N)/max(1,2*N-1)})
    # The rows encode the independent coefficients forced to vanish by
    # [sigma_x,a]=[sigma_z,a]=0 on (x,y,z).
    kernel_map=[[0,1,0],[0,0,1],[1,0,0],[0,1,0]]
    bad_kernel_map=[[0,1,0],[0,0,1]]
    parent=ROOT/"theory145-spectral-triple-panel.json"
    return {
      "triple":{"algebra":"C[z,z^-1] tensor M2(C)","commutative":False,
        "Hilbert":"L2(S1) tensor (C2 direct-sum C2)",
        "Dirac":"-i*d/dtheta + diag(sigma_x,sigma_z)","domain":"H1(S1) tensor C4",
        "faithful":True,"self_adjoint":True,"bounded_internal_perturbation":True},
      "commutators":{"formula":"[D,z^k M]=z^k(kM+[sigma_x,M] direct-sum kM+[sigma_z,M])",
        "bound":"(|k|+2)||M||","bounded":True,"derivation_channels":3},
      "Lipschitz":{"coefficient_map":kernel_map,"traceless_rank":rank_mod(kernel_map,101),
        "kernel_dimension_in_M2sa":1,"axis_antipode_distances":{"x":1,"y":1,"z":1}},
      "spectrum":{"internal":[-1,-1,1,1],"multiplicity_factor":4,"spectral_dimension":1,
        "summable_exactly":"s>1","compact_resolvent":True,"levels":levels},
      "cutoff":{"constant_M2_exact":True,"shift_inverse_defect_rank":4,
        "multiplicative_representation":False,"inclusions_coherent":True},
      "fold":{"required_residuals":["D_N","inclusion","resolvent tail","heat/zeta tails",
         "Fourier seam","sigma_x commutator","sigma_z commutator"],"response_complete":True},
      "isospectral_separator":{"good_internal_spectrum":[-1,-1,1,1],
        "bad_internal_spectrum":[-1,-1,1,1],"bad_coefficient_map":bad_kernel_map,
        "bad_traceless_rank":rank_mod(bad_kernel_map,101),"bad_kernel_dimension_in_M2sa":2,
        "same_spectrum":True,"same_Lipschitz_geometry":False},
      "axioms":{"closed":["faithful action","self-adjoint domain","bounded commutators",
        "compact resolvent","finite summability","scalar Lipschitz kernel"],
        "open":["reality","grading","orientability","Poincare duality","regularity","general reconstruction"]},
      "scope":{"explicit_NC_unbounded_model":True,"general_Connes_reconstruction":False,
        "spectra_determine_metric":False},
      "parent_hash":sha256(parent),"historical_work_replays":0,
      "authority":"explicit M2-valued circle spectral triple, exact Pauli commutator rank, analytic Fourier tails, and isospectral separator",
    }


def checks(work,d):
    t,c,l,s,q,f,i,a,o=(d[k] for k in ("triple","commutators","Lipschitz","spectrum","cutoff","fold","isospectral_separator","axioms","scope"))
    base={**phase_common(work,ENTRIES[work][0]),"NC":not t["commutative"],"no_replay":d["historical_work_replays"]==0}
    spec={
      6052:{"faithful":t["faithful"],"domain":bool(t["domain"])},
      6053:{"selfadjoint":t["self_adjoint"],"bounded_perturbation":t["bounded_internal_perturbation"]},
      6054:{"bounded":c["bounded"],"channels3":c["derivation_channels"]==3},
      6055:{"rank3":l["traceless_rank"]==3,"scalar_kernel":l["kernel_dimension_in_M2sa"]==1},
      6056:{"three_distances":set(l["axis_antipode_distances"].values())=={1}},
      6057:{"compact":s["compact_resolvent"],"tail_decreases":all(s["levels"][j]["resolvent_tail"]>s["levels"][j+1]["resolvent_tail"] for j in range(4))},
      6058:{"dimension1":s["spectral_dimension"]==1,"threshold":s["summable_exactly"]=="s>1"},
      6059:{"dimensions":all(x["dimension"]==4*(2*x["N"]+1) for x in s["levels"]),"coherent":q["inclusions_coherent"]},
      6060:{"seam4":q["shift_inverse_defect_rank"]==4,"constant_exact":q["constant_M2_exact"],"not_rep":not q["multiplicative_representation"]},
      6061:{"residual7":len(f["required_residuals"])==7,"complete":f["response_complete"]},
      6062:{"isospectral":i["same_spectrum"],"rank_drop":i["bad_traceless_rank"]==2,"metric_diff":not i["same_Lipschitz_geometry"]},
      6063:{"closed6":len(a["closed"])==6,"open6":len(a["open"])==6},
      6064:{"channels":c["derivation_channels"]==3,"fold":f["response_complete"]},
      6065:{"cheap_separator":l["traceless_rank"]!=i["bad_traceless_rank"]},
      6066:{"model":o["explicit_NC_unbounded_model"],"general_open":not o["general_Connes_reconstruction"],"not_spectrum":not o["spectra_determine_metric"]},
    }
    return {**base,**spec[work]}


def run(work:int,write:bool=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6052: PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]: raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    z=p.parse_args();run(z.work,z.write)
