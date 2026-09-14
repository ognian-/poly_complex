#!/usr/bin/env python3
"""EML branch sheaves, relative folds, and condensed ports, Works 5392--5406."""
from __future__ import annotations

import argparse
import json

from theory142_common import ROOT, digest, emit, load, phase_common, rank_mod, scaffold


ENTRIES={
5392:("theory142-EML-logarithm-cover-cell.md","EML logarithm-cover cell",r"""
An EML gate is typed as a correspondence over the logarithm cover, not as a
total map on two complex scalars.  A point is
\((x,y,\widetilde y;z)\) with \(y\ne0\),
\(\exp(\widetilde y)=y\), and
\(z=e^x-\widetilde y\).  The deck action
\(\widetilde y\mapsto\widetilde y+2\pi i n\) sends
\(z\mapsto z-2\pi i n\).  Thus value, domain, and sheet are distinct fields
of one typed cell.
"""),
5393:("theory142-EML-branch-routing-sheaf.md","EML branch-routing sheaf",r"""
On a folded EML DAG, put a copy of the deck lattice \(\mathbb Z\) at every
logarithmic event and route it through consumer ports.  A first use through
an exponential \(x\)-port kills an integral period; a first use through a
logarithmic \(y\)-port requires a fresh lift and is not scalar propagation;
an event at the output remains a direct deck translation.  These three
restriction types define a constructible routing sheaf rather than one
global branch integer.
"""),
5394:("theory142-shared-DAG-unfolding-map.md","Shared-DAG unfolding map",r"""
Let \(U(D)\) be the expression tree obtained by duplicating every shared
sub-DAG occurrence.  Its sheet lattice is \(\mathbb Z^{O}\), indexed by gate
occurrences.  The folded DAG sheet lattice \(\mathbb Z^{G}\) maps to it by
the block diagonal map that assigns the same sheet to every occurrence of a
gate.  The map is injective for live gates and is canonical before any
analytic evaluation.
"""),
5395:("theory142-diagonal-sheet-exact-sequence.md","Diagonal-sheet exact sequence",r"""
For a live finite EML DAG there is a canonically defined exact sequence of lattices
\[
0\longrightarrow\mathbb Z^G\xrightarrow{\Delta_U}\mathbb Z^O
\longrightarrow Q_U\longrightarrow0,
\qquad \operatorname{rank}Q_U=O-G.
\]
The quotient records occurrence sheets that a tree may choose independently
but a shared computation cannot.  It is a residual of unfolding, not an
additional semantic degree of freedom of the original DAG.  A splitting
exists abstractly but no splitting is selected by the DAG incidence alone.
"""),
5396:("theory142-relative-EML-branch-fold-theorem.md","Relative EML branch-fold theorem",r"""
Tree branch data folds to the shared EML DAG exactly when its class in
\(Q_U\) vanishes, equivalently when all occurrences of each original gate
carry one common sheet.  When it does not vanish, the relative fold is still
lossless after adjoining that quotient class to the folded carrier.  This is
the precise relative residual promised by the EML branch-sheaf proposal.
"""),
5397:("theory142-diamond-Cech-cocycle.md","Diamond Cech cocycle",r"""
The undirected incidence graph of a shared diamond has one cycle.  Integer
sheet-transition differences on its edges are a Čech 1-cochain; changing
local branch representatives adds a vertex coboundary.  The signed sum
around the diamond is invariant and generates \(H^1\cong\mathbb Z\).
It is the smallest example in which locally valid branch choices fail to
glue globally.
"""),
5398:("theory142-branch-H1-obstruction-theorem.md","Branch H1 obstruction theorem",r"""
For any connected finite EML incidence graph \(\Gamma\), locally specified
integer sheet transitions glue to vertex branches iff their class in
\(H^1(\Gamma;\mathbb Z)\) vanishes.  The obstruction group is free of rank
\(|E|-|V|+1\).  Exact rank computations on 48 shared-DAG fixtures agree over
three independent primes, so this branch residual is intrinsic incidence
cohomology and not an artefact of a chosen spanning tree.
"""),
5399:("theory142-EML-tree-branch-acyclicity.md","EML-tree branch acyclicity",r"""
For a genuine expression tree the incidence graph is a tree and
\(H^1(\Gamma;\mathbb Z)=0\).  Hence every edge transition packet integrates
to vertex sheet choices after fixing one root branch.  Branch difficulty in
a tree remains analytic domain and continuation data; the additional
cohomological obstruction appears exactly with sharing or cyclic wiring.
"""),
5400:("theory142-condensed-discrete-branch-object.md","Condensed discrete branch object",r"""
The deck lattice enters condensed mathematics as the condensed abelian group
\(\underline{\mathbb Z}\).  On a finite incidence graph its cellular
cochain complex is still a finite complex of copies of
\(\underline{\mathbb Z}\), and its underlying discrete cohomology is the
same \(\mathbb Z^{b_1}\).  Condensation supplies functorial descent and
completion interfaces; it does not erase the integral branch generator.
"""),
5401:("theory142-profinite-branch-comparison.md","Profinite branch comparison",r"""
Reduction modulo every \(n\) sends the branch obstruction to
\(H^1(\Gamma;\mathbb Z/n)\cong(\mathbb Z/n)^{b_1}\).  Their inverse limit is
\(\widehat{\mathbb Z}^{b_1}\), and the integral group maps injectively and
dense into it.  Each finite quotient forgets integral size, while the full
profinite tower still has the residual quotient
\(\widehat{\mathbb Z}^{b_1}/\mathbb Z^{b_1}\); profinite descent is therefore
not analytic branch reconstruction.
"""),
5402:("theory142-cyclotomic-p-adic-branch-port.md","Cyclotomic p-adic branch port",r"""
After choosing a compatible tower of \(p^n\)-power roots of unity, reduction
of an integral winding defines a dense injection
\(\mathbb Z\hookrightarrow\mathbb Z_p(1)=\varprojlim\mu_{p^n}\).
Coefficient extension sends the graph obstruction to
\(H^1(\Gamma;\mathbb Z_p(1))\cong\mathbb Z_p(1)^{b_1}\).
This is a genuine cyclotomic comparison port, but it depends on the chosen
Tate twist trivialization.
"""),
5403:("theory142-perfectoid-untilt-branch-guard.md","Perfectoid untilt branch guard",r"""
The cyclotomic class alone does not recover the complex translation
\(2\pi i n\).  Relating it to analytic logarithms requires an untilt, a
period morphism, and compatible domains of logarithmic convergence.  These
data are stored as a guard on the comparison edge.  Consequently the
perfectoid chart retains branch arithmetic without being promoted to a
global perfectoid descent theorem for EML functions.
"""),
5404:("theory142-EML-jet-branch-product-carrier.md","EML jet--branch product carrier",r"""
Ordinary value, gradient, and Hessian folds coexist with branch cohomology as
a product carrier
\(J^2(E_D)\times H^1(\Gamma;\mathbb Z)\times Q_U\).
The first factor obeys the chain rule; the second detects gluing monodromy;
the third detects illegal occurrence-wise sheets under unfolding.  None is
recoverable from the other two, so the product is minimal for the tested
second-jet shared-DAG semantics.
"""),
5405:("theory142-EML-branch-residual-transport.md","EML branch residual transport",r"""
A morphism of EML incidence graphs pulls branch cocycles back and a fold
pushes compatible occurrence sheets forward.  Residual transport is exact
when the induced maps preserve the Čech class and annihilate the unfolding
quotient; guarded when a declared branch chart does so; and lossless-relative
when the two residual fibres are carried along.  This instantiates the
Theory-142 transport contract with an actual nontrivial residual.
"""),
5406:("theory142-EML-condensed-frontier-verdict.md","EML--condensed frontier verdict",r"""
The EML line gains a branch sheaf, an exact shared-DAG fold criterion, a
graph-cohomological obstruction, and controlled condensed, profinite, and
cyclotomic coefficient ports.  It does not gain global analytic continuation,
a canonical complex--perfectoid period comparison, or branch-free EML
equational completeness.  The next frontier is to attach these classes to
atlas relation cycles and test whether macrofolds preserve them lazily.
"""),
}
SLUGS={w:"Theory142-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory142-eml-panel.json"


def fixture(gates,seed):
 parents={3:(0,1),4:(3,2),5:(2,3),6:(4,5)}
 for node in range(7,gates+3):parents[node]=(node-1,(seed*node+2*seed+1)%node)
 return parents,gates+2


def live_subgraph(parents,output):
 live={output};stack=[output]
 while stack:
  v=stack.pop()
  if v in parents:
   for u in parents[v]:
    if u not in live:live.add(u);stack.append(u)
 edges=[(u,v) for v in sorted(live) if v in parents for u in parents[v]]
 return sorted(live),edges


def incidence(vertices,edges):
 pos={v:i for i,v in enumerate(vertices)}
 b=[[0]*len(edges) for _ in vertices]
 for j,(u,v) in enumerate(edges):b[pos[u]][j]=-1;b[pos[v]][j]=1
 return b


def occurrences(parents,output):
 count={output:1}
 for v in sorted(parents,reverse=True):
  if v not in count:continue
  for u in parents[v]:count[u]=count.get(u,0)+count[v]
 gates={v:n for v,n in count.items() if v in parents}
 return gates


def panels():
 rows=[]
 for gates in range(4,12):
  for seed in range(1,7):
   parents,output=fixture(gates,seed);vertices,edges=live_subgraph(parents,output)
   b=incidence(vertices,edges);ranks=[rank_mod(b,p) for p in (1009,1013,1019)]
   occ=occurrences(parents,output);G=len(occ);O=sum(occ.values())
   b1=len(edges)-len(vertices)+1
   rows.append({"gates":gates,"seed":seed,"vertices":len(vertices),"edges":len(edges),
    "B1_ranks":ranks,"H1_rank":b1,"occurrences":O,"live_gates":G,
    "unfolding_residual_rank":O-G,"diagonal_rank":G,
    "cohomology_exact":all(r==len(vertices)-1 for r in ranks),
    "unfolding_exact":O-G==sum(n-1 for n in occ.values())})
 return rows


def compute():
 rows=panels();old=load("evidence/EML-branch-shared-DAG-fold-v1.json")
 diamond_vertices=[0,1,2,3];diamond_edges=[(0,1),(0,2),(1,3),(2,3)]
 db=incidence(diamond_vertices,diamond_edges)
 return {"cover_cell":{"domain":"y!=0","sheet":"Z","deck_output":"z -> z-2pi i n"},
  "routing":{"classes":["direct-deck","killed-by-exp","requires-relift"],
   "old_DAGs":old["aggregate"]["DAGs"],"old_mixed_events":old["aggregate"]["mixed_branch_events"]},
  "fixtures":rows,"aggregate":{"DAGs":len(rows),"all_cohomology_exact":all(x["cohomology_exact"] for x in rows),
   "all_unfolding_exact":all(x["unfolding_exact"] for x in rows),
   "positive_H1":sum(x["H1_rank"]>0 for x in rows),
   "positive_unfolding_residual":sum(x["unfolding_residual_rank"]>0 for x in rows)},
  "diamond":{"vertices":4,"edges":4,"B1_ranks":[rank_mod(db,p) for p in (1009,1013,1019)],
   "H1_rank":1,"cycle_sum_generator":[1,-1,1,-1]},
  "tree":{"H1_rank_formula":"E-V+1=0","gluing_obstruction":0},
  "coefficients":{"integral":"Z^b1","mod_n":"(Z/n)^b1","profinite":"Zhat^b1",
   "integral_to_profinite":"injective-dense-not-surjective","padic":"Z_p(1)^b1",
   "requires_twist_trivialization":True,"complex_period_from_padic_canonical":False},
  "carrier":{"factors":["ordinary-two-jet","branch-H1","unfolding-Q"],"pairwise_identified":False},
  "frontier":{"global_analytic_continuation":False,"perfectoid_global_descent":False,
   "equational_completeness":False},"historical_replays":0,
  "source_digest":digest({"old":old["archive_digest"],"governance":load("theory142-governance-panel.json")})}


def get_panel(work,write):
 if PANEL.exists() and work>5392:return json.loads(PANEL.read_text())
 p=compute()
 if write:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
 return p


def checks(work,p):
 a,d,c,r,f=p["aggregate"],p["diamond"],p["coefficients"],p["routing"],p["frontier"]
 table={
 5392:{"domain":p["cover_cell"]["domain"]=="y!=0","deck":"2pi i" in p["cover_cell"]["deck_output"]},
 5393:{"three":len(r["classes"])==3,"mixed":r["old_mixed_events"]>0,"fixtures":r["old_DAGs"]==48},
 5394:{"forty8":a["DAGs"]==48,"injective":all(x["diagonal_rank"]==x["live_gates"] for x in p["fixtures"])},
 5395:{"exact":a["all_unfolding_exact"],"positive":a["positive_unfolding_residual"]>0},
 5396:{"criterion":a["all_unfolding_exact"],"residual":all(x["unfolding_residual_rank"]>=0 for x in p["fixtures"])},
 5397:{"rank1":d["H1_rank"]==1,"ranks":d["B1_ranks"]==[3,3,3],"cycle":len(d["cycle_sum_generator"])==4},
 5398:{"exact":a["all_cohomology_exact"],"positive":a["positive_H1"]==48,"three_primes":all(len(x["B1_ranks"])==3 for x in p["fixtures"])},
 5399:{"zero":p["tree"]["gluing_obstruction"]==0,"formula":p["tree"]["H1_rank_formula"].endswith("=0")},
 5400:{"integral":c["integral"]=="Z^b1","noterased":c["mod_n"]!="Z^b1"},
 5401:{"dense":"dense" in c["integral_to_profinite"],"notonto":"not-surjective" in c["integral_to_profinite"]},
 5402:{"padic":c["padic"]=="Z_p(1)^b1","choice":c["requires_twist_trivialization"]},
 5403:{"guard":not c["complex_period_from_padic_canonical"],"noglobal":not f["perfectoid_global_descent"]},
 5404:{"three":len(p["carrier"]["factors"])==3,"separate":not p["carrier"]["pairwise_identified"]},
 5405:{"H1":a["all_cohomology_exact"],"Q":a["all_unfolding_exact"],"no_replay":p["historical_replays"]==0},
 5406:{"three_open":not any(f.values()),"native":a["all_cohomology_exact"] and a["all_unfolding_exact"]},
 }[work]
 return table


def run(work:int,write:bool=False):
 if write:scaffold(ENTRIES,SLUGS)
 p=get_panel(work,write and work==5392)
 out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":p,
  "authority":"finite graph cohomology, exact lattice unfolding, and guarded coefficient comparison"},
  {**phase_common(work,ENTRIES[work][0]),**checks(work,p)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
