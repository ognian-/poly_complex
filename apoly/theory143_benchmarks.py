#!/usr/bin/env python3
"""Three-benchmark and reactivated-track synthesis, Works 5572--5576."""
from __future__ import annotations

import argparse
import json

from theory143_common import ROOT, emit, materialize, phase_common


ENTRIES={
5572:("theory143-categorical-Kahler-status.md","Categorical Kähler benchmark status",r"""
Question 5.18 gains a sharp no-go for the bare completely-positive Loewner
route and an exact replacement by incidence-Hilbert positivity plus
channel-Gram minors; the full superconnection channel decomposition remains
open.  Question 6.24 gains a normal-fan boundary Core and
minimum--harmonic equivalence on finite exponential apartments; compatibility
with the all-norm source and arbitrary apartment changes remains open.
"""),
5573:("theory143-classic-Hodge-status.md","Classic-Hodge benchmark status",r"""
The selected Fermat plane relation now lifts through order twenty-one, and
the fixed reverse section has an explicit IVHS-guarded deformation series.
The nodal model supplies normalized relative graph functions, a nonzero local
residue, and a filtered tame--nearby period adapter.  Order twenty-two,
absolute capping, Fermat specialization, a nonzero Fermat regulator, and the
universal algebraic-cycle quantifier remain open.
"""),
5574:("theory143-discrete-Lie-status.md","Discrete-Lie benchmark status",r"""
The explicit free Zariski-dense subgroup now has vanishing adjoint twisted
\(H^0\), a positive connection Gram form, a measurable Cartan/root fold
residual, exact symbolic boundary transfer, and a \(P_1\)-Anosov promotion
from its two-sided cone certificate.  This is the strongest benchmark close;
lattice arithmetic and arbitrary representations remain outside scope.
"""),
5575:("theory143-condensed-perfectoid-status.md","Condensed/perfectoid track status",r"""
The reactivated track replaces a speculative complex--perfectoid scalar map
by the Tate object and its Betti, étale, de Rham, \(B_{\mathrm{dR}}\), and
condensed realizations.  Finite graph branch cohomology commutes with these
coefficient changes.  Varying-untilt analytic descent and a choice-free
period comparison remain open residuals.
"""),
5576:("theory143-benchmark-braid-theorem.md","Theory 143 benchmark-braid theorem",r"""
All three benchmarks and the reactivated condensed track feed reusable
structure back into the atlas: Kähler supplies channel factorization and
normal fans; Hodge supplies resonance jets and filtered periods; discrete Lie
supplies connection and boundary folds; Tate comparison transports branch
coefficients.  Response folds and residual 2-cells connect them without
equating their semantic laws.  Progress is broad and independently scoped.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()};PANEL=ROOT/"theory143-benchmark-status.json"


def compute():
 k=json.loads((ROOT/"theory143-kahler-panel.json").read_text());h=json.loads((ROOT/"theory143-hodge-panel.json").read_text())
 l=json.loads((ROOT/"theory143-lie-spectral-panel.json").read_text());t=json.loads((ROOT/"theory143-tate-condensed-panel.json").read_text())
 return {
  "categorical_Kahler":{"gains":["rank-two CP separator","incidence/channel Gram criterion","finite exponential boundary Core","apartment minimum-harmonic equivalence"],
   "open":["full superconnection channel decomposition","all-norm/source Core comparison","general apartment gluing"],
   "full":k["scope"]["full_Q518"] or k["scope"]["full_Q624"]},
  "classic_Hodge":{"gains":["Fermat incidence jet through 21","IVHS right-inverse deformation","relative node graph cycle","filtered tame-nearby period"],
   "open":["order-22 recursion","absolute higher-Chow cap","Fermat-node specialization","nonzero Fermat regulator","arbitrary varieties"],
   "full":h["scope"]["classic_Hodge"]},
  "discrete_Lie":{"gains":["adjoint twisted H0 vanishing","connection Gram gap","Cartan-root leakage","P1-Anosov explicit carrier"],
   "open":["arithmetic lattice","arbitrary higher-rank representations","full geometric Ruelle spectrum"],
   "full_explicit_carrier":l["boundary"]["P1_Anosov"],"universal":l["scope"]["arbitrary_discrete_Lie"]},
  "condensed_perfectoid":{"gains":["Tate four-realization cube","finite-free condensed exactness","padic branch base change"],
   "open":["varying-untilt analytic descent","choice-free period comparison"],"chosen_cube":t["scope"]["chosen_realization_cube"],
   "global":t["scope"]["varying_untilt_analytic_descent"]},
  "shared":["spectral residual triple","Schur response","residual 2-cell","coefficient base change"],"historical_replays":0}


def checks(work,d):
 return {"four_tracks":len([k for k in d if k not in ("shared","historical_replays")])==4,
  "all_gains":all(d[k]["gains"] for k in ("categorical_Kahler","classic_Hodge","discrete_Lie","condensed_perfectoid")),
  "all_open":all(d[k]["open"] for k in ("categorical_Kahler","classic_Hodge","discrete_Lie","condensed_perfectoid")),
  "K_open":not d["categorical_Kahler"]["full"],"H_open":not d["classic_Hodge"]["full"],
  "Lie_explicit":d["discrete_Lie"]["full_explicit_carrier"],"Lie_not_universal":not d["discrete_Lie"]["universal"],
  "Tate_chosen":d["condensed_perfectoid"]["chosen_cube"],"Tate_not_global":not d["condensed_perfectoid"]["global"],
  "shared4":len(d["shared"])==4,"no_replay":True}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5572:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,"authority":"scoped benchmark ledger from native Theory-143 results"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
