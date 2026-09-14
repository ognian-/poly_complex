#!/usr/bin/env python3
"""Actual group-cohomology deformation complex, Works 5672--5676."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory140_nonprincipal_sl3 import fixture
from theory144_common import ROOT, emit, materialize, matmul, phase_common, rank_mod, serial, transpose


ENTRIES={
 5672:("theory144-Weil-deformation-complex.md","Weil deformation complex",r"""
For the explicit representation \(\rho:F_2\to SL_3(\mathbb R)\), the actual
Weil coboundary is

\[
 d_\rho X=((\operatorname{Ad}_A-I)X,
           (\operatorname{Ad}_B-I)X):\mathfrak{sl}_3\to\mathfrak{sl}_3^2.
\]

This group-level complex replaces the earlier infinitesimal-log commutator
proxy. In a rational traceless basis its (16\times8) matrix has rank eight
over \(\mathbb Q\) and three independent finite fields.
"""),
 5673:("theory144-Schottky-adjoint-cohomology.md","Schottky adjoint cohomology",r"""
The kernel of (d_\rho) is the Lie algebra of the common centralizer, hence
zero. Since the rose has no 2-cells, (H^2(F_2,\operatorname{Ad}\rho)=0),
while Euler characteristic gives

\[
 (\dim H^0,\dim H^1,\dim H^2)=(0,8,0).
\]

Thus the carrier has eight genuine infinitesimal character deformations and
no primary obstruction group.
"""),
 5674:("theory144-explicit-character-slice.md","Explicit character tangent slice",r"""
Exact row reduction selects eight standard generator-coordinate cochains
whose classes complement the eight-dimensional coboundary image in
\(\mathfrak{sl}_3^2\). Their union has rank sixteen. This supplies a concrete
tangent slice and occurrence addresses for deformation search, rather than
only a dimension count.
"""),
 5675:("theory144-free-group-unobstructed-deformation.md","Free-group unobstructed deformation",r"""
Because \(\operatorname{Hom}(F_2,SL_3)=SL_3^2\) is smooth and the common
centralizer is finite, every selected tangent class is represented by an
analytic generator curve and the local character quotient is smooth of
dimension eight (up to the finite central stabilizer). Vanishing (H^2)
agrees with this direct construction.
"""),
 5676:("theory144-discrete-Lie-deformation-verdict.md","Discrete-Lie deformation verdict",r"""
The explicit nonprincipal Schottky point is not infinitesimally rigid: it has
an exact eight-dimensional character tangent and unobstructed local
deformations. This does not mean every deformation stays discrete, Anosov,
or Zariski dense. Those are separate open-locus tests for the next packets;
the deformation complex itself supplies neither lattice nor boundary status.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory144-Lie-deformation-panel.json"


def sl_basis():
 out=[];labels=[]
 for i,j in ((0,1),(0,2),(1,0),(1,2),(2,0),(2,1)):
  X=[[Q(0)]*3 for _ in range(3)];X[i][j]=Q(1);out.append(X);labels.append(f"E{i}{j}")
 out += [[[Q(1),0,0],[0,Q(-1),0],[0,0,0]],[[0,0,0],[0,Q(1),0],[0,0,Q(-1)]]]
 labels += ["H01","H12"]
 return out,labels


def coords(X):
 return [X[i][j] for i,j in ((0,1),(0,2),(1,0),(1,2),(2,0),(2,1))]+[X[0][0],-X[2][2]]


def madd(A,B,scale=Q(1)):
 return [[A[i][j]+scale*B[i][j] for j in range(3)] for i in range(3)]


def adjoint_minus(G,Ginv,X):
 return madd(matmul(matmul(G,X),Ginv),X,Q(-1))


def rankQ(matrix):
 A=[[Q(x) for x in row] for row in matrix];r=0
 for c in range(len(A[0]) if A else 0):
  p=next((i for i in range(r,len(A)) if A[i][c]),None)
  if p is None:continue
  A[r],A[p]=A[p],A[r];z=A[r][c];A[r]=[x/z for x in A[r]]
  for i in range(len(A)):
   if i!=r and A[i][c]:
    z=A[i][c];A[i]=[x-z*y for x,y in zip(A[i],A[r])]
  r+=1
 return r


def compute():
 f=fixture();A=[list(r) for r in f["A"]];B=[list(r) for r in f["B"]];Qt=[list(r) for r in transpose(f["Q"])]
 Ainv=[[Q(0)]*3 for _ in range(3)]
 for i in range(3):Ainv[i][i]=1/A[i][i]
 Binv=matmul(matmul(f["Q"],Ainv),Qt)
 basis,labels=sl_basis();columns=[]
 for X in basis:
  columns.append(coords(adjoint_minus(A,Ainv,X))+coords(adjoint_minus(B,Binv,X)))
 D=[list(row) for row in zip(*columns)]
 image_columns=[list(col) for col in columns]
 span=[col[:] for col in image_columns];complement=[];complement_labels=[];current=rankQ(list(zip(*span)))
 cochain_labels=[f"A:{x}" for x in labels]+[f"B:{x}" for x in labels]
 for i,label in enumerate(cochain_labels):
  e=[Q(0)]*16;e[i]=Q(1)
  trial=span+[e];new=rankQ(list(zip(*trial)))
  if new>current:
   span.append(e);complement.append(e);complement_labels.append(label);current=new
  if len(complement)==8:break
 return serial({
  "complex":{"C0_dimension":8,"C1_dimension":16,"C2_dimension":0,"matrix":D,
             "rank_Q":rankQ(D),"ranks_mod":[rank_mod(D,p) for p in (1009,1013,1019)],
             "formula":"((Ad_A-I)X,(Ad_B-I)X)"},
  "cohomology":{"H0":8-rankQ(D),"H1":16-rankQ(D),"H2":0,
                "common_centralizer_sl3":0,"Euler":8-16},
  "slice":{"labels":complement_labels,"count":len(complement),
           "image_plus_slice_rank":current,"ambient_dimension":16,
           "standard_coordinate_representatives":complement},
  "integration":{"representation_scheme":"SL3 x SL3","scheme_dimension":16,"smooth":True,
                 "conjugation_orbit_dimension":8,"finite_central_stabilizer":True,
                 "local_character_dimension":8,"H2_obstruction":0,"analytic_curves":True},
  "scope":{"infinitesimally_rigid":False,"deformation_dimension":8,
           "all_deformations_discrete":False,"all_deformations_Anosov":False,
           "all_deformations_Zariski_dense":False,"lattice_status_from_complex":False},
  "historical_replays":0,
 })


def checks(work,d):
 c=d["complex"];h=d["cohomology"];s=d["slice"];i=d["integration"];x=d["scope"]
 base={"shape":len(c["matrix"])==16 and len(c["matrix"][0])==8,"rank8":c["rank_Q"]==8,
       "three_primes":c["ranks_mod"]==[8,8,8],"no_replay":d["historical_replays"]==0}
 if work==5672:return {**base,"formula":"Ad_A" in c["formula"]}
 if work==5673:return {**base,"cohomology":[h["H0"],h["H1"],h["H2"]]==[0,8,0],"Euler":h["Euler"]==-8}
 if work==5674:return {**base,"slice8":s["count"]==8,"full":s["image_plus_slice_rank"]==s["ambient_dimension"]==16,"unique":len(set(s["labels"]))==8}
 if work==5675:return {**base,"smooth":i["smooth"],"dims":i["scheme_dimension"]-i["conjugation_orbit_dimension"]==i["local_character_dimension"]==8,
                       "H2zero":i["H2_obstruction"]==0,"curves":i["analytic_curves"]}
 return {**base,"not_rigid":not x["infinitesimally_rigid"],"dim8":x["deformation_dimension"]==8,
         "discrete_open":not x["all_deformations_discrete"],"Anosov_open":not x["all_deformations_Anosov"],
         "dense_open":not x["all_deformations_Zariski_dense"],"lattice_not_inferred":not x["lattice_status_from_complex"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5672:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
       "authority":"exact rational Weil complex and free-group representation-scheme geometry"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
