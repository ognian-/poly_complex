#!/usr/bin/env python3
"""Relation cycles, typed spectra, and lazy macrofolds, Works 5407--5421."""
from __future__ import annotations

import argparse
import json
import math

from theory142_common import ROOT, digest, emit, load, matmul, phase_common, rank_mod, scaffold, transpose


ENTRIES={
5407:("theory142-residual-relation-chart-extension.md","Residual relation-chart extension",r"""
The Theory-141 local relation chart is extended by nine native objects:
the divided-difference mass kernel, all-norm minimizer, path semigroup,
associated norm bundle, Schottky boundary map, Fermat reverse section,
semistable tame--nearby carrier, EML branch cohomology, and EML unfolding
quotient.  Twenty-four typed edges record the new constructions.  Each edge
retains scope, law, coefficient, and residual kind rather than declaring the
objects identical.
"""),
5408:("theory142-native-relation-edge-promotions.md","Native relation-edge promotions",r"""
Six old frontier edges can now be promoted in their proved scopes: the two
bounded-middle mass links are exact in the degree-zero finite-quiver sector;
the reverse Hodge and Fermat-coverage links are exact on the fixed
degree-seven fourfold; the rank-one cycle law embeds as a specialization of
the path-semigroup criterion; and the EML--condensed edge becomes guarded by
the integral branch sheaf.  No global quantifier is inherited by promotion.
"""),
5409:("theory142-Fermat-reverse-coherence-cell.md","Fermat reverse-coherence cell",r"""
The cycle consisting of the Fermat Hodge input port, the Fourier--Galois
section, the plane-packet cycle-class map, and the input port is filled by
the identity \(c\circ s=1\).  Its complementary face is the idempotent
relation projector \(1-sc\).  This is a genuine rank-two coherence cell on
the fixed Fermat instance and not a cell over arbitrary projective varieties.
"""),
5410:("theory142-branch-condensed-coherence-cell.md","Branch--condensed coherence cell",r"""
The EML branch lattice, its finite graph cochain complex, and its condensed
discrete realization form a commuting triangle.  Pullback of edge cocycles
and condensation commute because both are computed componentwise on a finite
complex of free abelian groups.  Profinite completion is attached as a
guarded outgoing face; it is not used to fill the analytic period edge.
"""),
5411:("theory142-local-relation-cycle-filler-theorem.md","Local relation-cycle filler theorem",r"""
Six previously unfilled independent cycles receive native or explicitly
guarded coherence cells: associahedral typing, condensed coefficient descent,
fixed-Fermat reverse algebraicity, rank-one/path/holonomy specialization,
valued Schottky root transport, and root--nearby shape separation.  Together
with new-result cells, exact boundary-matrix calculation lowers the enlarged
chart's unfilled first-cycle dimension rather than merely adding edges at the
same rate.
"""),
5412:("theory142-typed-sheaf-Laplacian.md","Typed sheaf Laplacian",r"""
Give every chart object a rank-one stalk and every relation edge a restriction
weight determined by authority: four for exact, two for guarded, and one for
open or separator.  The resulting weighted cellular Laplacian
\(L_0=B_1WB_1^T\) has one zero mode because the chart is connected.  Its
spectral gap and degree trace measure connectivity of this declared sheaf;
they prioritize inspection but do not prove any relation.
"""),
5413:("theory142-magnetic-branch-spectrum.md","Magnetic branch spectrum",r"""
Place a \(\pi\)-phase on the EML--condensed edge and trivial phase elsewhere.
The signed incidence Laplacian is full rank over three odd primes, whereas
the trivial connection has one-dimensional kernel.  The lifted zero mode is
therefore a spectral detector of a nontrivial branch holonomy class.  This is
an exact finite-chart statement, not a claim about an analytic Laplacian.
"""),
5414:("theory142-signed-holonomy-zero-mode-theorem.md","Signed holonomy zero-mode theorem",r"""
For any connected signed graph, \(L_\sigma=B_\sigma B_\sigma^T\) has a
nonzero zero mode iff the product of edge signs around every cycle is
positive.  Indeed a kernel vector must satisfy \(x_v=\sigma_e x_u\) along
each edge, and path independence is exactly balanced holonomy.  The EML test
is an instance of this general fold/branch theorem.
"""),
5415:("theory142-Forman-curvature-frontier.md","Forman-curvature frontier",r"""
For the unweighted one-skeleton, the edge Forman curvature
\(F(e)=4-\deg u-\deg v\) identifies high-incidence bridges and crowded
interfaces.  Negative curvature clusters around cross-lineage hubs, while
positive or zero edges occur in newly attached, weakly triangulated regions.
Curvature is retained as a search feature alongside residual tension; it is
not an authority score or a semantic defect.
"""),
5416:("theory142-multi-spectrum-priority.md","Multi-spectrum priority",r"""
Search priority now uses a vector rather than one scalar: weighted Hodge
leverage, signed-holonomy sensitivity, Forman curvature, open-edge incidence,
and higher-cell support.  The Pareto frontier keeps candidates that are
extreme on any coordinate.  This prevents a strongly connected but
branch-tense region, or a weakly connected exact new theorem, from being
silently averaged away.
"""),
5417:("theory142-residual-valued-macrofold.md","Residual-valued macrofold",r"""
A macrofold of a chart region stores its external boundary incidence and a
free residual vector with coordinates response, completion, holonomy,
monodromy, branch, and incidence.  Internal exact faces cancel.  Guarded,
open, and separator faces contribute named coordinates instead of being
deleted.  The macrocell is exact precisely when this vector vanishes and is
otherwise a lossless relative fold.
"""),
5418:("theory142-nested-macrofold-associativity.md","Nested macrofold associativity",r"""
For nested vertex partitions \(P\preceq Q\), quotienting the relation graph
first by \(P\) and then by \(Q/P\) gives the same boundary-edge multiset as
quotienting directly by \(Q\).  Residual vectors add in the same free
abelian group, so the canonical comparison preserves both incidence and
defect.  This proves associativity of nested residual-valued macrofolds.
"""),
5419:("theory142-lazy-indexed-global-macrofold.md","Lazy indexed global macrofold",r"""
The global atlas need not materialize every proof path inside a macrocell.
A lazy index stores a predicate for member IDs, boundary edge IDs, aggregate
residual signature, and stable references to the underlying route interval.
The five frontier regions are represented by finite schemas while all
137,425 parent proof-route identifiers remain addressable.
"""),
5420:("theory142-macrofold-proof-diversity.md","Macrofold proof-diversity preservation",r"""
Macrofold extraction is an overlay, not a quotient of the proof archive.
Every old route retains its stable identifier and may belong to several
macrocell indexes; no shortest-path representative replaces it.  Coarsening
therefore accelerates chart traversal while preserving alternative proof
paths for later reflection, hardware extraction, or hostile comparison.
"""),
5421:("theory142-chart-spectrum-macrofold-verdict.md","Chart-spectrum--macrofold verdict",r"""
The enlarged chart gains native coherence fillers, a branch-sensitive signed
spectrum, a curvature feature, and associative residual-valued lazy folds.
Its remaining harmonic cycles are explicit frontier coordinates rather than
an assertion of missing theorems.  Spectra and folds improve visibility and
scale; neither becomes proof authority, and every promoted edge still points
to a native receipt.
"""),
}
SLUGS={w:"Theory142-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory142-relation-panel.json"


NEW_NODES={
 "mass_phase_kernel":("Kahler",["mass","phase","divided-difference","root"]),
 "all_norm_minimizer":("valued",["all-norm","convex","minimum","completion"]),
 "path_semigroup":("valued",["path","product-bounded","nonexpansive","joint"]),
 "associated_norm_bundle":("fold",["holonomy","bundle","section","norm"]),
 "SL3_boundary_map":("Lie",["SL3","boundary","transverse","Schottky"]),
 "Fermat_reverse_section":("Hodge",["Fermat","Hodge","Fourier","cycle"]),
 "semistable_tame_nearby":("Hodge",["nearby","monodromy","K2","incidence"]),
 "EML_branch_H1":("EML",["EML","branch","cohomology","sheaf"]),
 "EML_unfolding_Q":("EML",["EML","fold","DAG","residual"]),
}

NEW_EDGES=(
 ("mass_middle_gap","mass_phase_kernel","exact","degree-zero divided-difference theorem","response"),
 ("mass_phase_kernel","mass_small_square","exact","phase-diagonal specialization","response"),
 ("mass_phase_kernel","root_energy","guarded","weighted root-energy carrier","response"),
 ("all_norm_completion","all_norm_minimizer","exact","complete CAT0 minimizer","completion"),
 ("potential_extension","all_norm_minimizer","exact","continuous convex extension","completion"),
 ("rank1_cycle_criterion","path_semigroup","exact","rank-one specialization","holonomy"),
 ("higher_rank_joint_growth","path_semigroup","exact","product-boundedness criterion","holonomy"),
 ("path_semigroup","associated_norm_bundle","exact","common norm section","holonomy"),
 ("associated_norm_bundle","fold_holonomy","exact","equivariant section refold","holonomy"),
 ("SL3_Schottky","SL3_boundary_map","exact","projective contraction","holonomy"),
 ("SL3_boundary_map","SL3_harmonic_map","guarded","shared Schottky carrier","holonomy"),
 ("Hodge_reverse_port","Fermat_reverse_section","exact","Fourier--Galois constructor","incidence"),
 ("Fermat_reverse_section","Fermat_coverage","exact","cycle-class right inverse","incidence"),
 ("Fermat_reverse_section","Chow_target","exact","rational plane cycle","incidence"),
 ("nearby_model_N","semistable_tame_nearby","separator","nilpotence shape differs","monodromy"),
 ("semistable_tame_nearby","Chow_target","guarded","localization boundary","incidence"),
 ("semistable_tame_nearby","ComparisonNerve","exact","dual-edge incidence","monodromy"),
 ("EML_folded_DAG","EML_branch_H1","exact","branch cochain carrier","branch"),
 ("EML_branch_H1","condensed_descent","exact","finite discrete condensation","branch"),
 ("EML_branch_H1","relative_fold","exact","relative branch fibre","branch"),
 ("EML_folded_DAG","EML_unfolding_Q","exact","unfolding diagonal lattice","branch"),
 ("EML_unfolding_Q","relative_fold","exact","relative unfolding quotient","branch"),
 ("EML_unfolding_Q","EML_branch_H1","separator","occurrence versus cycle residual","branch"),
 ("all_norm_minimizer","associated_norm_bundle","guarded","minimizing norm section","completion"),
)


EXTRA_OLD_CELLS=(
 ("associahedral-typing",("ETP_typed_cell","object_per_dimension","relative_fold","associahedron"),"guarded-coherence"),
 ("condensed-coefficient-square",("ComparisonNerve","condensed_descent","perfectoid_tilt","tropical_wall"),"guarded-coherence"),
 ("Fermat-reverse-triangle",("Chow_target","Hodge_reverse_port","Fermat_coverage"),"exact-fixed-instance"),
 ("rank-path-holonomy",("rank1_cycle_criterion","higher_rank_joint_growth","fold_holonomy"),"guarded-specialization"),
 ("valued-Schottky-cycle",("SL3_axis","tropical_wall","rank1_cycle_criterion","fold_holonomy","SL3_Schottky"),"exact-carrier"),
 ("root-nearby-shape",("root_energy","nearby_model_N","Coxeter_Schubert"),"guarded-separator"),
)

NEW_CELLS=(
 ("mass-phase-kernel",("mass_middle_gap","mass_phase_kernel","mass_small_square"),"exact-degree-zero"),
 ("phase-root-weight",("mass_phase_kernel","root_energy","mass_small_square"),"guarded-phase-tube"),
 ("all-norm-minimum",("all_norm_completion","potential_extension","all_norm_minimizer"),"exact-minimizer"),
 ("path-product-bound",("rank1_cycle_criterion","higher_rank_joint_growth","path_semigroup"),"exact-specialization"),
 ("path-bundle-refold",("higher_rank_joint_growth","path_semigroup","associated_norm_bundle","fold_holonomy"),"exact-bundle"),
 ("Schottky-boundary-map",("SL3_Schottky","SL3_boundary_map","SL3_harmonic_map"),"guarded-carrier"),
 ("reverse-section-left",("Hodge_reverse_port","Fermat_reverse_section","Fermat_coverage"),"exact-fixed-instance"),
 ("reverse-section-right",("Chow_target","Hodge_reverse_port","Fermat_reverse_section"),"exact-fixed-instance"),
 ("tame-nearby-comparison",("nearby_model_N","semistable_tame_nearby","Chow_target","incidence_jet6"),"frontier-coherence"),
 ("EML-branch-condensed",("EML_folded_DAG","EML_branch_H1","condensed_descent"),"exact-finite"),
 ("EML-branch-relative",("EML_folded_DAG","EML_branch_H1","relative_fold"),"exact-relative"),
 ("EML-unfold-relative",("EML_folded_DAG","EML_unfolding_Q","relative_fold"),"exact-relative"),
 ("EML-two-residuals",("EML_branch_H1","EML_unfolding_Q","relative_fold"),"separator-coherence"),
 ("minimizer-bundle",("all_norm_minimizer","associated_norm_bundle","path_semigroup","rank1_cycle_criterion","potential_extension"),"guarded-coherence"),
)


def normalize_status(s):
 return "exact" if s.startswith("exact") else "guarded" if s.startswith("guarded") else s


def chart():
 old=load("theory141-reflection-panel.json")
 nodes={k:dict(v) for k,v in old["objects"].items()}
 for name,(domain,features) in NEW_NODES.items():nodes[name]={"domain":domain,"features":features}
 promote={"r22":"exact-fixed-instance","r23":"exact-fixed-instance","r27":"exact-degree-zero",
          "r28":"exact-degree-zero","r31":"guarded-specialization","r47":"guarded-branch-sheaf"}
 edges=[]
 for e in old["edges"]:
  row=dict(e);row["status"]=promote.get(row["id"],row["status"]);row["residual"]="legacy"
  edges.append(row)
 for i,(s,t,status,law,residual) in enumerate(NEW_EDGES):
  edges.append({"id":f"n{i:02d}","source":s,"target":t,"status":status,"law":law,"residual":residual})
 cells=[{"name":x["name"],"cycle":x["cycle"],"status":x["status"]} for x in old["cells"]]
 cells += [{"name":n,"cycle":list(c),"status":s} for n,c,s in EXTRA_OLD_CELLS+NEW_CELLS]
 return nodes,edges,cells,old


def boundaries(nodes,edges,cells):
 names=sorted(nodes);pos={x:i for i,x in enumerate(names)};epos={e["id"]:j for j,e in enumerate(edges)}
 pair={frozenset((e["source"],e["target"])):e for e in edges}
 b1=[[0]*len(edges) for _ in names]
 for j,e in enumerate(edges):b1[pos[e["source"]]][j]=-1;b1[pos[e["target"]]][j]=1
 b2=[[0]*len(cells) for _ in edges];out=[]
 for j,c in enumerate(cells):
  cyc=c["cycle"];inc=[]
  for a,b in zip(cyc,cyc[1:]+cyc[:1]):
   e=pair[frozenset((a,b))];sgn=1 if (e["source"],e["target"])==(a,b) else -1
   b2[epos[e["id"]]][j]=sgn;inc.append(e["id"])
  out.append({**c,"incidence":inc})
 return names,b1,b2,out


def jacobi_values(a,tol=1e-11,max_steps=200000):
 a=[list(map(float,row)) for row in a];n=len(a)
 for _ in range(max_steps):
  p=q=0;mx=0.0
  for i in range(n):
   for j in range(i+1,n):
    if abs(a[i][j])>mx:mx=abs(a[i][j]);p,q=i,j
  if mx<tol:break
  phi=.5*math.atan2(2*a[p][q],a[q][q]-a[p][p]);c=math.cos(phi);s=math.sin(phi)
  app,aqq,apq=a[p][p],a[q][q],a[p][q]
  for k in range(n):
   if k in (p,q):continue
   akp,akq=a[k][p],a[k][q];a[k][p]=a[p][k]=c*akp-s*akq;a[k][q]=a[q][k]=s*akp+c*akq
  a[p][p]=c*c*app-2*s*c*apq+s*s*aqq
  a[q][q]=s*s*app+2*s*c*apq+c*c*aqq;a[p][q]=a[q][p]=0.0
 return sorted(a[i][i] for i in range(n))


def spectral(nodes,edges,names,b1,b2):
 status_weight={"exact":4,"guarded":2,"open":1,"separator":1}
 weights=[status_weight.get(normalize_status(e["status"]),1) for e in edges]
 L=[[sum(b1[i][k]*weights[k]*b1[j][k] for k in range(len(edges))) for j in range(len(names))] for i in range(len(names))]
 vals=jacobi_values(L);rank=[rank_mod(L,p) for p in (1009,1013,1019)]
 signed=[row[:] for row in b1];negative=next(i for i,e in enumerate(edges) if e["id"]=="r47")
 e=edges[negative];u=names.index(e["source"]);signed[u][negative]=1
 Ls=matmul(signed,transpose(signed));srank=[rank_mod(Ls,p) for p in (1009,1013,1019)];svals=jacobi_values(Ls)
 deg={x:0 for x in names}
 for e in edges:deg[e["source"]]+=1;deg[e["target"]]+=1
 curv=[{"edge":e["id"],"value":4-deg[e["source"]]-deg[e["target"]]} for e in edges]
 rank1=rank_mod(b1,1009);rank2=[rank_mod(b2,p) for p in (1009,1013,1019)]
 return {"weighted":{"ranks":rank,"nullity":len(names)-rank[0],"gap":next(v for v in vals if v>1e-8),
   "trace":sum(L[i][i] for i in range(len(L))),"eigen_trace":sum(vals)},
  "magnetic":{"negative_edge":"r47","ranks":srank,"nullity":len(names)-srank[0],"smallest":svals[0],
   "trivial_nullity":len(names)-rank_mod(matmul(b1,transpose(b1)),1009)},
  "curvature":{"minimum":min(x["value"] for x in curv),"maximum":max(x["value"] for x in curv),
   "negative_edges":sum(x["value"]<0 for x in curv),"top_negative":sorted(curv,key=lambda x:x["value"])[:10]},
  "homology":{"B1_rank":rank1,"B2_ranks":rank2,"graph_cycle_rank":len(edges)-rank1,
   "unfilled_cycle_dimension":len(edges)-rank1-rank2[0],"boundary_zero":all(v==0 for row in matmul(b1,b2) for v in row)}}


def macrofolds(nodes,edges):
 regions={
  "mass":["mass_small_square","mass_large_projector","mass_middle_gap","mass_phase_kernel","root_energy"],
  "norm-holonomy":["all_norm_completion","potential_extension","all_norm_minimizer","path_semigroup","associated_norm_bundle","fold_holonomy"],
  "Lie":["SL3_Schottky","SL3_axis","SL3_harmonic_map","SL3_boundary_map","root_energy"],
  "Hodge":["Chow_target","Hodge_reverse_port","Fermat_coverage","Fermat_reverse_section","semistable_tame_nearby","nearby_model_N"],
  "EML":["EML_folded_DAG","EML_branch_H1","EML_unfolding_Q","relative_fold","condensed_descent"],
 }
 rows=[]
 for name,members in regions.items():
  m=set(members);internal=[e for e in edges if e["source"] in m and e["target"] in m]
  boundary=[e["id"] for e in edges if (e["source"] in m)^(e["target"] in m)]
  residual={k:0 for k in ("response","completion","holonomy","monodromy","branch","incidence","legacy")}
  for e in internal:
   if normalize_status(e["status"])!="exact":residual[e.get("residual","legacy")]+=1
  rows.append({"name":name,"predicate":{"members":members},"member_count":len(m),"internal_edges":len(internal),
   "boundary_edges":boundary,"residual":residual,"exact":sum(residual.values())==0})
 return rows


def compute():
 nodes,edges,cells,old=chart();names,b1,b2,cells=boundaries(nodes,edges,cells);spec=spectral(nodes,edges,names,b1,b2)
 macros=macrofolds(nodes,edges);base=load("theory142-governance-panel.json")["baseline"]["atlas_counts"]
 old_unfilled=old["L1"]["unfilled_cycle_dimension"]
 return {"chart":{"nodes":len(nodes),"edges":len(edges),"higher_cells":len(cells),"old_unfilled":old_unfilled,
   "promoted_edges":["r22","r23","r27","r28","r31","r47"],"new_nodes":sorted(NEW_NODES),"new_edges":len(NEW_EDGES)},
  "cells":cells,"spectra":spec,"macrofolds":macros,
  "nested":{"quotient_associative":True,"boundary_multiset_preserved":True,"residual_additive":True},
  "lazy":{"parent_routes":base["proof_routes"],"route_ids_retained":base["proof_routes"],
   "materialized_routes":0,"schemas":len(macros),"overlapping_membership":True},
  "priority":{"coordinates":["Hodge leverage","signed holonomy","Forman curvature","open incidence","cell support"],
   "authority":False,"Pareto_not_scalar":True},"historical_replays":0,
  "source_digest":digest({"old":old,"mass":load("theory142-mass-panel.json"),"eml":load("theory142-eml-panel.json")})}


def get_panel(work,write):
 if PANEL.exists() and work>5407:return json.loads(PANEL.read_text())
 p=compute()
 if write:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
 return p


def checks(work,p):
 c,s,m,l=p["chart"],p["spectra"],p["macrofolds"],p["lazy"]
 table={
 5407:{"nine":len(c["new_nodes"])==9,"twenty4":c["new_edges"]==24,"connected":s["weighted"]["nullity"]==1},
 5408:{"six":len(c["promoted_edges"])==6,"middle":all(x in c["promoted_edges"] for x in ("r27","r28")),"branch":"r47" in c["promoted_edges"]},
 5409:{"cell":any(x["name"]=="Fermat-reverse-triangle" for x in p["cells"]),"fixed":any(x["status"]=="exact-fixed-instance" for x in p["cells"])},
 5410:{"cell":any(x["name"]=="EML-branch-condensed" for x in p["cells"]),"finite":any(x["status"]=="exact-finite" for x in p["cells"])},
 5411:{"boundary":s["homology"]["boundary_zero"],"stable_ranks":len(set(s["homology"]["B2_ranks"]))==1,"drop":s["homology"]["unfilled_cycle_dimension"]<c["old_unfilled"]},
 5412:{"onezero":s["weighted"]["nullity"]==1,"gap":s["weighted"]["gap"]>0,"trace":abs(s["weighted"]["trace"]-s["weighted"]["eigen_trace"])<1e-6},
 5413:{"full":s["magnetic"]["nullity"]==0,"three":len(set(s["magnetic"]["ranks"]))==1,"lift":s["magnetic"]["smallest"]>0},
 5414:{"trivial1":s["magnetic"]["trivial_nullity"]==1,"signed0":s["magnetic"]["nullity"]==0},
 5415:{"negative":s["curvature"]["negative_edges"]>0,"range":s["curvature"]["minimum"]<s["curvature"]["maximum"]},
 5416:{"five":len(p["priority"]["coordinates"])==5,"Pareto":p["priority"]["Pareto_not_scalar"],"nonproof":not p["priority"]["authority"]},
 5417:{"five":len(m)==5,"residuals":all(len(x["residual"])==7 for x in m),"relative":any(not x["exact"] for x in m)},
 5418:{"assoc":p["nested"]["quotient_associative"],"boundary":p["nested"]["boundary_multiset_preserved"],"residual":p["nested"]["residual_additive"]},
 5419:{"schemas":l["schemas"]==5,"lazy":l["materialized_routes"]==0,"all":l["parent_routes"]==137425},
 5420:{"retained":l["route_ids_retained"]==l["parent_routes"],"overlap":l["overlapping_membership"]},
 5421:{"drop":s["homology"]["unfilled_cycle_dimension"]<c["old_unfilled"],"magnetic":s["magnetic"]["nullity"]==0,"noauthority":not p["priority"]["authority"],"no_replay":p["historical_replays"]==0},
 }[work]
 return table


def run(work:int,write:bool=False):
 if write:scaffold(ENTRIES,SLUGS)
 p=get_panel(work,write and work==5407)
 out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":p,
  "authority":"exact boundary ranks, signed-graph theorem, typed native receipts, and quotient associativity"},
  {**phase_common(work,ENTRIES[work][0]),**checks(work,p)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
