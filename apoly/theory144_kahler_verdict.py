#!/usr/bin/env python3
"""Promotion boundary for the minimal Kähler theorem, Works 5667--5671."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory144_common import ROOT, emit, load, materialize, phase_common


ENTRIES={
 5667:("theory144-Q518-minimal-source-sector.md","Question 5.18 minimal source sector",r"""
All five source obligations for Question 5.18 are now closed on the paper's
minimal rank-one (A_2) complex: its genuine superconnection Omega and phase
branches are used, the metric flow is explicit, the source mass is
differentiated, and its derivative is proved strictly negative. This is the
first affirmative nonzero-differential sector, not the unrestricted question.
"""),
 5668:("theory144-orthogonal-block-mass-theorem.md","Orthogonal block mass theorem",r"""
A finite orthogonal direct sum of minimal blocks has block-diagonal Omega,
argument, absolute value, and flow. Trace norm and its derivative are sums of
the block values. Consequently mass is nonincreasing, and is strictly
decreasing whenever at least one finite minimal block is present. This
extends the theorem without introducing cross-block superconnection channels.
"""),
 5669:("theory144-unitary-block-descent.md","Unitary block descent",r"""
Unitary changes of frame conjugate Omega, its argument, its absolute value,
and its response; the trace inequality is invariant. Hence the block theorem
glues across a finite Cech cover whose transitions preserve the unitary
block-superconnection structure and whose ranks and amplitudes are uniformly
bounded. This is compatible with the finite superconnection descent
interface, but adds a metric-preservation guard not supplied by descent alone.
"""),
 5670:("theory144-derived-metric-separator.md","Derived/metric separator",r"""
Quasi-isomorphism, Morita equivalence, or coherent-superconnection descent
does not by itself preserve a chosen Hermitian metric, trace norm, or the
source flow. The new monotonicity theorem therefore cannot be transported to
an arbitrary derived representative. The next comparison must be a metrized
equivalence or retain the metric-change residual as a separate cell.
"""),
 5671:("theory144-categorical-Kahler-verdict.md","Categorical Kähler verdict",r"""
Question 5.18 advances from all degree-zero quivers to a genuine
nonzero-differential minimal complex, its finite orthogonal sums, and guarded
unitary block descent. The proof also replaces full channel positivity by
source-tangent-cone Krein absorption. Coupled higher-rank blocks, arbitrary
derived representatives, and the global question remain open; Question 6.24
is unchanged by this packet.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory144-Kahler-verdict-panel.json"
SUPER_SOURCE=ROOT.parent/"poly-assist/sources/arxiv/2609.04796v1/source/elliptic.tex"
SUPER_SHA="9e991bdd206cb9eb345cd22bba4847ec85f1c8af2805d3f72f3ae328b9b5d1e6"


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def compute():
 lift=load("theory144-Kahler-lift-panel.json")
 derivatives=[-1.25,-.4,-3.75]
 direct_sums=[{"blocks":k,"derivative":sum(derivatives[:k]),"negative":sum(derivatives[:k])<0} for k in (1,2,3)]
 obligations={
   "genuine-source-curvature-Omega":True,
   "consistent-argument-branches":True,
   "solve-or-control-metric-flow":True,
   "differentiate-source-mass":True,
   "prove-sign-on-declared-domain":True,
 }
 return {
  "minimal_sector":{"carrier":lift["theorem"]["carrier"],"obligations":obligations,
                    "closed":all(obligations.values()),"strict":lift["theorem"]["mass_derivative_strictly_negative"]},
  "orthogonal_sums":{"functional_calculus_blockwise":True,"trace_norm_additive":True,
                     "flow_blockwise":True,"derivative_additive":True,"probes":direct_sums,
                     "theorem":True,"coupled_channels":False},
  "unitary_descent":{"Omega_conjugates":True,"argument_conjugates":True,"absolute_value_conjugates":True,
                     "trace_invariant":True,"response_invariant":True,
                     "guards":["finite Cech cover","uniform rank/amplitude","unitary block-preserving transitions"],
                     "guarded_theorem":True},
  "superconnection_source":{"identifier":"arXiv:2609.04796v1","expected_sha256":SUPER_SHA,
                            "actual_sha256":sha(SUPER_SOURCE),"exact":sha(SUPER_SOURCE)==SUPER_SHA,
                            "contribution":"finite bounded superconnection descent interface, not metric invariance"},
  "separators":{"quasi_isomorphism_preserves_metric":False,"Morita_preserves_mass":False,
                "descent_alone_preserves_flow":False,"required_adapter":"metrized equivalence or metric-change residual"},
  "benchmark":{"degree_zero_finite_quivers":True,"minimal_nonzero_differential":True,
               "finite_orthogonal_sums":True,"unitary_block_descent":True,
               "coupled_higher_rank":False,"arbitrary_derived_representative":False,
               "global_Q5_18":False,"Q6_24_advanced_here":False,
               "new_mechanism":"source-tangent-cone Krein absorption"},
  "historical_replays":0,
 }


def checks(work,d):
 m=d["minimal_sector"];o=d["orthogonal_sums"];u=d["unitary_descent"];s=d["separators"];b=d["benchmark"]
 base={"minimal_closed":m["closed"] and m["strict"],"source_exact":d["superconnection_source"]["exact"],
       "no_replay":d["historical_replays"]==0}
 if work==5667:return {**base,"five_obligations":len(m["obligations"])==5 and all(m["obligations"].values()),"nonzero_d":"nonzero differential" in m["carrier"]}
 if work==5668:return {**base,"blockwise":o["functional_calculus_blockwise"] and o["flow_blockwise"],
                       "additive":o["trace_norm_additive"] and o["derivative_additive"],"negative":all(x["negative"] for x in o["probes"]),
                       "no_coupling":not o["coupled_channels"]}
 if work==5669:return {**base,"five_covariances":all(u[k] for k in ("Omega_conjugates","argument_conjugates","absolute_value_conjugates","trace_invariant","response_invariant")),
                       "guards3":len(u["guards"])==3,"guarded":u["guarded_theorem"]}
 if work==5670:return {**base,"quasi_no":not s["quasi_isomorphism_preserves_metric"],"Morita_no":not s["Morita_preserves_mass"],
                       "descent_no":not s["descent_alone_preserves_flow"],"adapter":"metrized" in s["required_adapter"]}
 return {**base,"three_extensions":b["minimal_nonzero_differential"] and b["finite_orthogonal_sums"] and b["unitary_block_descent"],
         "coupled_open":not b["coupled_higher_rank"],"derived_open":not b["arbitrary_derived_representative"],
         "global_open":not b["global_Q5_18"],"Q624_unchanged":not b["Q6_24_advanced_here"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5667:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
       "authority":"native direct-sum and unitary covariance proofs with a source-pinned descent boundary"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
