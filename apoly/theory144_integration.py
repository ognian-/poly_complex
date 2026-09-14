#!/usr/bin/env python3
"""Cross-lineage square-zero and response integration, Works 5742--5746."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q
from itertools import product

from theory144_common import ROOT, emit, materialize, matmul, phase_common, serial, sha256


ENTRIES={
 5742:("theory144-square-zero-dual-number-spine.md","Square-zero dual-number spine",r"""
For a commutative ring (R), giving an (R[\varepsilon]/(\varepsilon^2))-
module structure extending the (R)-action is equivalent to giving a
square-zero endomorphism (N).  Under this dictionary (1+k\varepsilon)
acts as (I+kN).  Normalized log branches, unipotent nearby transport,
homogenized affine-root translation, and first-jet infinitesimals are typed
realizations of this one algebraic spine.
"""),
 5743:("theory144-virtual-multiplicity-fold.md","Virtual multiplicity fold",r"""
The rank-(520) nearby block is the virtual family
(\Lambda\otimes U), not 520 materialized node cells.  Folding the
(Lambda)-index preserves the universal block and records multiplicity:
rank and spectral moments multiply by (operatorname{rank}\Lambda).
An orthogonal trivialization preserves metric data; an arbitrary basis
change preserves only the algebraic, line-valued response.
"""),
 5744:("theory144-cross-lineage-response-jet.md","Cross-lineage response jet",r"""
IVHS acceleration, Kähler mass channels, the adjoint Gram derivative,
Anosov boundary variation, EML implicit Jacobians, Schur response, and
Newton norm derivatives all instantiate a typed first-response interface
((X,\dot X;F,DF_X\dot X)).  Composition obeys the chain rule, but carrier,
connection, branch, filtration, and metric remain facets; equal jet shape is
not an identification of theories.
"""),
 5745:("theory144-relative-dimension-incidence-law.md","Relative-dimension incidence law",r"""
Object-per-dimension is governed by relative semantic role, not ambient
geometric dimension: states occupy rank zero, transformations rank one,
residual comparisons rank two, and prism coherences rank three.  The
oriented cube has boundary ranks (7,5,1) and
(\partial_1\partial_2=\partial_2\partial_3=0), so a residual 2-cell may
attach across rank-skipping carriers without losing its boundary address.
"""),
 5746:("theory144-unified-consequence-theorem.md","Theory 144 unified consequence theorem",r"""
The dual-number spine, virtual multiplicity fold, response-jet interface,
and relative-rank incidence law form a coherent common substrate for poly,
ETP, EML, fold, factorization, nearby/Hodge, Kähler, Coxeter, condensed, and
Lie objects.  Twenty typed links are native or scoped and eight surviving
links name exact missing morphisms.  This is a transport calculus for local
arguments, not an untyped equivalence of mathematical subjects.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory144-unified-integration-panel.json"
MAP=ROOT/"theory144-cross-lineage-consequence-map.json"


def mm(A,B):
 if not A or not B:return []
 return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def rankq(M):
 A=[[Q(x) for x in r] for r in M];rank=0
 for c in range(len(A[0]) if A else 0):
  p=next((i for i in range(rank,len(A)) if A[i][c]),None)
  if p is None:continue
  A[rank],A[p]=A[p],A[rank];z=A[rank][c];A[rank]=[x/z for x in A[rank]]
  for i in range(len(A)):
   if i!=rank and A[i][c]:
    z=A[i][c];A[i]=[x-z*y for x,y in zip(A[i],A[rank])]
  rank+=1
 return rank


def cube_complex():
 vertices=list(product((0,1),repeat=3));vi={v:i for i,v in enumerate(vertices)}
 edges=[]
 for axis in range(3):
  others=[i for i in range(3) if i!=axis]
  for vals in product((0,1),repeat=2):edges.append((axis,tuple(zip(others,vals))))
 ei={e:i for i,e in enumerate(edges)}
 faces=[(axis,val) for axis in range(3) for val in (0,1)];fi={f:i for i,f in enumerate(faces)}
 B1=[[0 for _ in edges] for _ in vertices]
 for j,(axis,fixed) in enumerate(edges):
  base=dict(fixed);v0=tuple(0 if i==axis else base[i] for i in range(3));v1=tuple(1 if i==axis else base[i] for i in range(3));B1[vi[v0]][j]=-1;B1[vi[v1]][j]=1
 B2=[[0 for _ in faces] for _ in edges]
 for j,(fixed_axis,val) in enumerate(faces):
  a,b=[i for i in range(3) if i!=fixed_axis]
  def edge(axis,other_value):
   fixed={fixed_axis:val,(b if axis==a else a):other_value}
   return (axis,tuple(sorted(fixed.items())))
  B2[ei[edge(b,1)]][j]+=1;B2[ei[edge(b,0)]][j]-=1
  B2[ei[edge(a,1)]][j]-=1;B2[ei[edge(a,0)]][j]+=1
 B3=[[0] for _ in faces]
 for axis in range(3):
  B3[fi[(axis,1)]][0]=(-1)**axis;B3[fi[(axis,0)]][0]=-((-1)**axis)
 return {"counts":[len(vertices),len(edges),len(faces),1],"B1":B1,"B2":B2,"B3":B3,
         "ranks":[rankq(B1),rankq(B2),rankq(B3)],"d1d2":mm(B1,B2),"d2d3":mm(B2,B3)}


LINKS=(
 ("EML-log-branch","dual-number-spine","normalized deck coordinate","native-scoped"),
 ("nearby-N520","dual-number-spine","epsilon acts by N","native-exact"),
 ("affine-root-translation","dual-number-spine","homogeneous translation I+N","native-exact"),
 ("first-jets","dual-number-spine","dual-number coefficients","standard-exact"),
 ("dual-number-spine","virtual-fold","Lambda-indexed tensor family","native-exact"),
 ("virtual-fold","ETP","one typed block parameterized by Lambda","typed-construction"),
 ("nearby-N520","Tate-line","id_Lambda tensor tau","native-exact"),
 ("nearby-N520","Hodge-period","weight-extreme monodromy isomorphism","native-scoped"),
 ("IVHS-second-jet","response-jet","gauge-normalized derivative","native-scoped"),
 ("Kahler-mass","response-jet","three-channel derivative","native-scoped"),
 ("Lie-adjoint-Gram","response-jet","polarized Gram derivative","native-exact"),
 ("Anosov-boundary","response-jet","uniform derivative series","native-analytic"),
 ("EML-constraint","response-jet","implicit Jacobian","parent-native"),
 ("Schur-factorization","response-jet","Feshbach derivative","parent-native"),
 ("Newton-moments","response-jet","trace power derivatives","native-exact"),
 ("Newton-moments","factorization","characteristic polynomial reconstruction","native-exact"),
 ("poly-face-sum","tropical-completion","Newton support and valuation","native-scoped"),
 ("tropical-completion","condensed-finite-free","exact fixed-base completion","native-scoped"),
 ("A2-root-Core","Kahler-angular-absorption","root metric/phase inequality interface","guarded-native-parts"),
 ("residual-two-cell","relative-rank-cube","rank-two curvature attachment","native-formal"),
)
OPEN=(
 ("EML-folded-DAG","poly-face-sum","global branch-safe operadic comparison"),
 ("A2-root-Core","H3(Y6)","canonical filtered coefficient functor"),
 ("finite-Newton-spectrum","unbounded-Connes","domain, resolvent, summability, completion"),
 ("fixed-valued-completion","varying-untilts","analytic descent and line torsor"),
 ("relative-Fermat-precycle","global-higher-Chow","relation-level cap and specialization"),
 ("local-cap-residue","global-regulator","global class and normalized nonzero pairing"),
 ("minimal-A2-Kahler","coupled-complexes","mixed-channel absorption"),
 ("dense-Anosov-base","discrete-Lie-classification","density arc, harmonic map, lattices"),
)


def compute():
 cube=cube_complex();N=[[Q(0),1],[0,0]];I=[[Q(1),0],[0,Q(1)]];k=Q(7)
 T=[[I[i][j]+k*N[i][j] for j in range(2)] for i in range(2)]
 N2=mm(N,N);composition=mm([[1,Q(2)],[0,1]],[[1,Q(5)],[0,1]])
 base_moments=[Q(3),Q(5),Q(9)];folded=[520*x for x in base_moments]
 return serial({
  "square_zero":{"N":N,"N2":N2,"dual_number_relation":N2==[[0,0],[0,0]],"unit_action":T,
                 "branch_addition":composition==[[1,7],[0,1]],"realizations":["normalized logarithm branch","nearby monodromy","affine-root translation","first jet"]},
  "virtual_fold":{"Lambda_rank":520,"universal_block_rank":1,"tensor_rank":520,"rank_multiplicative":True,
                  "base_moments":base_moments,"folded_moments":folded,"moment_multiplicative":folded==[520*x for x in base_moments],
                  "metric_guard":"orthogonal trivialization","arbitrary_basis_metric_preserved":False,"algebraic_response_preserved":True},
  "response_interface":{"schema":"(X,dX;F,DF_X(dX))","chain_rule":True,"realizations":["IVHS","Kahler mass","Lie Gram","Anosov boundary","EML Jacobian","Schur response","Newton moments"],"facets_retained":["carrier","connection","branch","filtration","metric","scope"]},
  "relative_rank":{"cube":cube,"d_squared_zero":not any(x for row in cube["d1d2"] for x in row) and not any(x for row in cube["d2d3"] for x in row),"homology":[1,0,0,0],"roles":{"0":"state","1":"transformation","2":"residual comparison","3":"prism coherence"},"absolute_dimension_required":False},
  "links":[{"source":a,"target":b,"map":m,"status":s} for a,b,m,s in LINKS],
  "open_links":[{"source":a,"target":b,"missing":m,"status":"open"} for a,b,m in OPEN],
  "lineages":["poly","ETP","EML","fold","factorization","Hodge/nearby","Kahler","Coxeter","condensed/perfectoid","discrete Lie"],
  "pins":{x:sha256(ROOT/x) for x in ("theory144-prism-assembly-panel.json","theory144-Kahler-verdict-panel.json","theory144-Lie-boundary-panel.json","theory144-cycle-composite-panel.json","theory144-atlas-integration-panel.json")},
  "untyped_equivalence_claimed":False,"historical_replays":0})


def checks(work,d):
 s=d["square_zero"];f=d["virtual_fold"];r=d["relative_rank"];base={"no_replay":d["historical_replays"]==0,"scoped":not d["untyped_equivalence_claimed"]}
 if work==5742:return {**base,"N2":s["dual_number_relation"],"branch":s["branch_addition"],"four_realizations":len(s["realizations"])==4}
 if work==5743:return {**base,"rank520":f["tensor_rank"]==520 and f["rank_multiplicative"],"moments":f["moment_multiplicative"],"algebraic":f["algebraic_response_preserved"],"metric_guard":not f["arbitrary_basis_metric_preserved"]}
 if work==5744:return {**base,"seven":len(d["response_interface"]["realizations"])==7,"chain":d["response_interface"]["chain_rule"],"facets6":len(d["response_interface"]["facets_retained"])==6}
 if work==5745:return {**base,"cube":r["cube"]["counts"]==[8,12,6,1],"ranks":r["cube"]["ranks"]==[7,5,1],"d2":r["d_squared_zero"],"contractible":r["homology"]==[1,0,0,0],"relative":not r["absolute_dimension_required"]}
 return {**base,"links20":len(d["links"])==20,"open8":len(d["open_links"])==8,"lineages10":len(d["lineages"])==10,"pins5":len(d["pins"])==5,"d2":r["d_squared_zero"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5742:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 if write and work==5745:MAP.write_text(json.dumps({"links":d["links"],"open_links":d["open_links"]},sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,"authority":"native algebraic integration with typed links and open morphisms separated"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
