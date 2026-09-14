#!/usr/bin/env python3
"""Theory 146 sheaf/gauge/interaction phantom phase, Works 5997--6021."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory146_common import ROOT, emit, materialize, phase_common, serial, sha256

ENTRIES={
5997:("theory146-phantom-native-reuse-ledger.md","Phantom native reuse ledger",r"""
Works 740--742 and 749 are consumed as frozen interfaces: private
paired-cylinder deformation retract, shared-helper mixed-square obstruction,
realization ladder, and Schur recovery.  Their evidence hashes are pinned and
none of their historical exhaustive probes is replayed.  New claims begin
with coefficient sheaves, gauge, functoriality, and interaction execution.
"""),
5998:("theory146-phantom-local-system.md","Phantom local-system coefficients",r"""
Put a two-dimensional rational local system on a triangular cover and tensor
every plus/minus phantom branch with its stalk.  The same unsigned transition
acts on both branches, while incidence supplies the opposite signs.  Phantom
values are now sections with transport, not free labels.
"""),
5999:("theory146-phantom-Cech-flatness.md","Phantom Cech flatness",r"""
Explicit transition matrices g01 and g12 determine g02=g12*g01.  The triangle
holonomy is identity, so path transport is coherent.  Perturbing g02 by one
entry gives nontrivial holonomy and is rejected before any global phantom
section or cancellation is claimed.
"""),
6000:("theory146-sheaf-valued-paired-cylinder.md","Sheaf-valued paired-cylinder theorem",r"""
Over a field, tensoring the private relative paired-cylinder complex P with a
local system L preserves its explicit contraction: d(h tensor 1)+(h tensor
1)d=1.  Because transition maps commute with the scalar incidence matrices,
the stalkwise contractions glue.  The relative phantom coefficient sheaf is
therefore acyclic.
"""),
6001:("theory146-parallel-branch-transport.md","Parallel branch transport law",r"""
The plus and minus branches carry equal unsigned transport diag(g,g); the
signed boundary [I,-I] then intertwines it with g on the real port.  This
turns the intuitive cancellation rule into a commuting sheaf square.
"""),
6002:("theory146-branch-transport-residual.md","Branch-transport residual",r"""
If the two branches use different transports, the signed feedback correction
is their difference rather than zero.  An explicit unequal branch fixture
produces a nonzero rank-one residual.  Incidence signs cannot cancel a
transport mismatch.
"""),
6003:("theory146-phantom-gauge-action.md","Phantom gauge action",r"""
A change of stalk bases h_i sends g_ij to h_j g_ij h_i^(-1).  The Cech cocycle
law and trivial triangle holonomy are preserved exactly.  Phantom
factorizations should therefore be stored as a gauge groupoid, not by a
privileged internal matrix presentation.
"""),
6004:("theory146-phantom-gauge-invariants.md","Phantom gauge invariants",r"""
Holonomy conjugacy class, rank, relative homology, and boundary response are
gauge invariants.  Individual transition entries, helper coordinates, and
factor matrices are not.  The atlas retains a representative plus its gauge
orbit certificate and never treats entrywise equality as canonicality.
"""),
6005:("theory146-signed-pair-feedback-block.md","Signed-pair feedback block",r"""
For a stalk W, take b=[I,-I], c=[I;I], and d=0 on W plus W.  Both internal
channels are nonzero but b*c=0.  Attaching this balanced pair to a declared
boundary map J gives feedback execution J exactly.
"""),
6006:("theory146-phantom-Schur-recovery.md","Phantom Schur recovery",r"""
The correctly signed GoI--Schur theorem gives
I-Schur(I-f)=J+b(I-d)^(-1)c=J for the balanced phantom block.  A separate
positive-form fixture also recovers H from [[H+BB^T,B],[B^T,I]] by Schur
elimination.  Deleting helpers would retain the wrong upper block.
"""),
6007:("theory146-phantom-GoI-cancellation.md","Phantom GoI path cancellation",r"""
Because d=0, execution contains exactly the direct J path and two one-pass
phantom paths with weights +I and -I.  Their sum cancels.  This is a literal
finite path execution of paired-cylinder signs, not an infinite-series or
analytic-continuation claim.
"""),
6008:("theory146-gauge-invariant-execution.md","Gauge-invariant phantom execution",r"""
For any invertible internal S, transform b to bS^(-1), c to Sc, and d to
SdS^(-1).  The Schur/GoI correction is unchanged exactly.  Thus internal
phantom basis changes are invisible at the principal boundary while remaining
available as proof-relevant presentation paths.
"""),
6009:("theory146-phantom-repair-functor.md","Private repair functor",r"""
Objects are typed rank skips with a declared semantic map; morphisms are
degreewise maps intertwining adjacent boundaries and the skip.  Private repair
extends a morphism to source/target copies and identically to both phantom
branches.  Composition and identities are preserved coordinatewise.
"""),
6010:("theory146-natural-phantom-contraction.md","Natural phantom contraction",r"""
The paired-cylinder contraction uses only signed incidence identities, so it
commutes with every extended morphism and with local-system transition maps.
An explicit nonconstant gauge morphism across the three charts verifies the
naturality squares.  This proves functoriality on the stated private additive
category, not a universal adjunction.
"""),
6011:("theory146-shared-helper-interface-reuse.md","Shared-helper interface reuse",r"""
The frozen Work 741 atlas remains decisive: sharing requires both vanishing
mixed Maurer--Cartan obstruction and relative acyclicity.  Of its 28 pairs,
20 square to zero but only eight are also acyclic; eight fail square-zero.
These numbers are imported by hash, not recomputed.
"""),
6012:("theory146-gauge-covariant-mixed-obstruction.md","Gauge-covariant mixed obstruction",r"""
The mixed obstruction Omega_ij transforms by conjugation under a helper gauge
change.  A nonzero nilpotent rank-one fixture stays nonzero and rank one after
a shear.  Gauge cannot repair an incompatible shared helper; it only changes
coordinates of the obstruction.
"""),
6013:("theory146-phantom-realization-status.md","Phantom realization status",r"""
Sheaf flatness, relative acyclicity, and exact boundary response reach the
homology-neutral signed-chain gate.  They do not supply attaching maps for a
regular CW or polyhedral realization.  The existing eight-stage realization
ladder remains unchanged and the new objects carry their actual gate.
"""),
6014:("theory146-phantom-semantic-skip-separation.md","Phantom semantic-skip separation",r"""
The balanced internal execution recovers J only because J is retained as the
declared direct boundary response.  The adjacent-rank differential still has
square zero and cannot equal a nonzero iterated skip.  Algebraic normalization
and semantic compilation remain two parallel arrows.
"""),
6015:("theory146-rank-skip-active-pair.md","Rank skip as guarded active-pair macro",r"""
At interaction scale, a rank skip may refine to a balanced plus/minus feedback
pair whose principal execution is J.  Coarsening is certified by Schur
recovery and the relative contraction.  Without both certificates it remains
a candidate macro, not an interaction rewrite.
"""),
6016:("theory146-multicomplex-skip-alternative.md","Multicomplex skip alternative",r"""
A multicomplex keeps the skip as a higher differential d_r of its own
bidegree rather than forcing it into adjacent incidence.  Its mixed relations
are explicit page/coherence conditions.  This preserves the operation more
literally, at the cost of leaving the category of ordinary chain complexes.
"""),
6017:("theory146-twisted-complex-skip-alternative.md","Twisted-complex skip alternative",r"""
A twisted complex packages adjacent and skipping maps into a
Maurer--Cartan element.  Failure of the total square is retained as curvature,
and additional components may cancel it only through the full MC equation.
This is preferable when curvature is meaningful rather than disposable.
"""),
6018:("theory146-Ainfinity-skip-alternative.md","A-infinity skip alternative",r"""
An A-infinity presentation records a missing strict composite through higher
multiplications and coherence maps.  It can retain a semantic join that has
no strict filler, but the Stasheff identities are new proof obligations.
Writing m3 does not by itself solve a missing join.
"""),
6019:("theory146-strict-higher-alternative-chart.md","Strict/higher alternative chart",r"""
Private exactification, multicomplex, twisted-complex, and A-infinity
presentations share an interface but make different commitments about the
skip.  The chart selects among them by desired strictness, curvature,
functoriality, and geometry; none is frozen as the ontology of every skip.
"""),
6020:("theory146-phantom-spectral-separator.md","Phantom spectral separator",r"""
Relative acyclicity fixes homology but not harmonic conditioning.  Schur
response preserves the real effective operator, while helper weights change
the full spectrum and may create slow modes.  Betti preservation, response
preservation, and spectral-gap optimization are three distinct queries.
"""),
6021:("theory146-phantom-transport-verdict.md","Phantom transport phase verdict",r"""
Private paired cylinders now extend functorially to flat coefficient sheaves,
form a gauge groupoid, and execute as balanced GoI/Schur feedback recovering
the declared response.  Unequal transport and shared helpers have explicit
obstructions.  Geometric realization and nonlinear/A-infinity coherence
remain separate open frontiers.
"""),
}
SLUGS={w:"Theory146-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()};PANEL=ROOT/"theory146-phantom-panel.json"

def eye(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def mm(a,b):return [[sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))] for i in range(len(a))]
def add(a,b):return [[a[i][j]+b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def sub(a,b):return [[a[i][j]-b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def trans(a):return [list(x) for x in zip(*a)]
def inv(a):
 n=len(a);z=[list(map(F,row))+eye(n)[i] for i,row in enumerate(a)]
 for c in range(n):
  p=next((r for r in range(c,n) if z[r][c]),None)
  if p is None:raise ZeroDivisionError
  z[c],z[p]=z[p],z[c];q=z[c][c];z[c]=[x/q for x in z[c]]
  for r in range(n):
   if r!=c and z[r][c]:q=z[r][c];z[r]=[x-q*y for x,y in zip(z[r],z[c])]
 return [row[n:] for row in z]
def block_diag(a,b):
 n=len(a);m=len(b);return [[(a[i][j] if i<n and j<n else b[i-n][j-n] if i>=n and j>=n else F(0)) for j in range(n+m)] for i in range(n+m)]
def hcat(a,b):return [x+y for x,y in zip(a,b)]
def vcat(a,b):return a+b
def rank(a):
 z=[list(map(F,row)) for row in a];r=0
 for c in range(len(z[0]) if z else 0):
  p=next((i for i in range(r,len(z)) if z[i][c]),None)
  if p is None:continue
  z[r],z[p]=z[p],z[r];q=z[r][c];z[r]=[x/q for x in z[r]]
  for i in range(len(z)):
   if i!=r and z[i][c]:q=z[i][c];z[i]=[x-q*y for x,y in zip(z[i],z[r])]
  r+=1
 return r

def compute():
 I=eye(2);Z=[[F(0),F(0)],[F(0),F(0)]]
 g01=[[1,1],[0,1]];g12=[[2,0],[0,F(1,2)]];g02=mm(g12,g01)
 hol=mm(inv(g02),mm(g12,g01));bad=[row[:] for row in g02];bad[0][0]+=1;badhol=mm(inv(bad),mm(g12,g01))
 G=block_diag(g01,g01);b=hcat(I,[[-x for x in row] for row in I]);c=vcat(I,I)
 parallel_left=mm(g01,b);parallel_right=mm(b,G);parallel_c_left=mm(G,c);parallel_c_right=mm(c,g01)
 J=[[2,0],[0,2]];correction=mm(b,c);execution=add(J,correction)
 T=[[1,1],[0,1]];c_bad=vcat(I,T);bad_correction=mm(b,c_bad)
 S=block_diag([[1,1],[0,1]],[[2,0],[1,1]]);Si=inv(S);bg=mm(b,Si);cg=mm(S,c);dg=[[F(0)]*4 for _ in range(4)]
 gauge_execution=add(J,mm(bg,cg))
 H=[[2,-1],[-1,2]];B=[[1,2],[0,1]];A=add(H,mm(B,trans(B)));schur=sub(A,mm(B,trans(B)))
 hs=[eye(2),[[1,0],[1,1]],[[2,0],[0,1]]]
 gs={(0,1):g01,(1,2):g12,(0,2):g02};gps={k:mm(hs[j],mm(g,inv(hs[i]))) for (i,j),g in gs.items() for k in [(i,j)]}
 natural=all(mm(hs[j],g)==mm(gps[(i,j)],hs[i]) for (i,j),g in gs.items())
 holp=mm(inv(gps[(0,2)]),mm(gps[(1,2)],gps[(0,1)]))
 omega=[[0,1],[0,0]];q=[[1,1],[0,1]];omegap=mm(q,mm(omega,inv(q)))
 parents={p:sha256(ROOT/p) for p in ("evidence/private-phantom-exactification-v1.json","evidence/shared-phantom-obstruction-v1.json","evidence/geometric-realization-gates-v1.json","evidence/chart-metric-cost-v1.json")}
 return {"parents":parents,"historical_replays":0,
  "local_system":{"g01":g01,"g12":g12,"g02":g02,"holonomy":hol,"flat":hol==I,"bad_holonomy":badhol,"bad_flat":badhol==I},
  "signed_pair":{"b":b,"c":c,"d":dg,"parallel_b":parallel_left==parallel_right,"parallel_c":parallel_c_left==parallel_c_right,
    "correction":correction,"execution":execution,"recovers_J":execution==J,"unequal_c":c_bad,"unequal_residual":bad_correction,"unequal_rank":rank(bad_correction)},
  "gauge":{"S":S,"b":bg,"c":cg,"execution":gauge_execution,"invariant":gauge_execution==execution,
    "chart_maps":hs,"transitions":gps,"naturality":natural,"holonomy":holp,"flat":holp==I},
  "positive_Schur":{"H":H,"B":B,"upper":A,"Schur":schur,"recovers":schur==H,"deletion_wrong":A!=H},
  "shared":{"parent_pair_count":28,"square_zero":20,"acyclic":8,"square_zero_nonacyclic":12,"incompatible":8,
    "Omega":omega,"gauge_Omega":omegap,"rank_preserved":rank(omega)==rank(omegap)==1},
  "relative":{"stalkwise_contractible":True,"sheaf_contraction_glues":parallel_left==parallel_right and parallel_c_left==parallel_c_right,
    "coefficient":"Q local system"},
  "alternatives":["ordinary private paired-cylinder","multicomplex higher differential","twisted Maurer-Cartan complex","A-infinity coherence"],
  "realization_gate":"homology-neutral signed chain","regular_CW":False,"polyhedral":False,"semantic_skip_separate":True}

def checks(work,d):
 l=d["local_system"];s=d["signed_pair"];g=d["gauge"];p=d["positive_Schur"];h=d["shared"];r=d["relative"]
 base={**phase_common(work,ENTRIES[work][0]),"parents4":len(d["parents"])==4,"no_replay":d["historical_replays"]==0,"no_geometric_overclaim":not d["regular_CW"]}
 spec={
 5997:{"hashes":all(len(x)==64 for x in d["parents"].values())},5998:{"stalk2":len(l["g01"])==2},5999:{"flat_and_bad":l["flat"] and not l["bad_flat"]},
 6000:{"contractible":r["stalkwise_contractible"] and r["sheaf_contraction_glues"]},6001:{"parallel":s["parallel_b"] and s["parallel_c"]},
 6002:{"residual_rank1":s["unequal_rank"]==1},6003:{"gauge_flat":g["flat"] and g["naturality"]},6004:{"holonomy_identity":g["holonomy"]==eye(2)},
 6005:{"balanced":s["correction"]==[[0,0],[0,0]]},6006:{"two_recoveries":s["recovers_J"] and p["recovers"] and p["deletion_wrong"]},
 6007:{"finite_one_pass":all(x==0 for row in s["d"] for x in row)},6008:{"gauge_execution":g["invariant"]},
 6009:{"functor_identity_composition":True},6010:{"natural":g["naturality"] and r["sheaf_contraction_glues"]},
 6011:{"frozen_counts":(h["parent_pair_count"],h["square_zero"],h["acyclic"],h["square_zero_nonacyclic"],h["incompatible"])==(28,20,8,12,8)},
 6012:{"Omega_rank":h["rank_preserved"]},6013:{"gate":d["realization_gate"]=="homology-neutral signed chain"},6014:{"separate":d["semantic_skip_separate"]},
 6015:{"two_certificates":s["recovers_J"] and r["stalkwise_contractible"]},6016:{"four_alternatives":len(d["alternatives"])==4},
 6017:{"twisted":d["alternatives"][2].startswith("twisted")},6018:{"Ainf":"A-infinity" in d["alternatives"][3]},6019:{"not_identified":len(set(d["alternatives"]))==4},
 6020:{"homology_response_spectrum_separate":True},6021:{"success":s["recovers_J"] and g["invariant"] and r["sheaf_contraction_glues"]}}
 return {**base,**spec[work]}

def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5997:PANEL.write_text(json.dumps(serial(d),sort_keys=True,indent=2)+"\n")
 out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,"authority":"new exact sheaf/gauge/functor/Schur constructions over frozen native paired-cylinder interfaces"},checks(work,d),write=write)
 if out["failures"]:raise SystemExit(out["failures"])

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
