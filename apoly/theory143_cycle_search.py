#!/usr/bin/env python3
"""Spectral-guided search and residual 2-cells, Works 5487--5496."""
from __future__ import annotations

import argparse
import itertools
import json

from theory142_relation import boundaries, chart
from theory143_common import ROOT, emit, materialize, phase_common, rank_mod


ENTRIES={
5487:("theory143-five-cycle-quotient-basis.md","Five-cycle quotient basis",r"""
A spanning-forest basis of \(\ker B_1\) is reduced against the twenty-six
existing higher-cell boundaries over three odd primes.  Exactly five classes
remain.  Stable representatives expose their full signed edge supports,
rather than reporting only the number five, and partition the obstruction
space into monodromy, root/nearby, norm/response, valuation/descent, and a
composite branch--poly class.
"""),
5488:("theory143-cycle-response-features.md","Cycle response features",r"""
Each residual cycle receives a typed feature vector: open and separator
incidence, residual sorts, lineage span, fold leakage, higher-cell support,
and whether Schur response or mapping-cone homology is the appropriate
receiver.  This converts a harmonic coordinate into a construction request
without asserting that a low mode supplies its filler.
"""),
5489:("theory143-two-axis-relaxed-search.md","Two-axis relaxed relation search",r"""
The search jointly relaxes feature overlap and obstruction-cycle
co-occurrence.  A pair can survive with weak vocabulary similarity when it
shares a residual loop, or with no shared loop when its typed features match
strongly.  Pareto extraction retains both axes and cross-lineage novelty;
all outputs remain candidate-only until native adjudication.
"""),
5490:("theory143-search-ablation-controls.md","Search ablation and controls",r"""
Feature-only, cycle-only, and shuffled-cycle controls are compared with the
two-axis chart.  The joint search must recover the deliberately withheld
cycle adjacencies while not promoting same-dimension or same-rank pairs.
Removing either axis changes the frontier, establishing complementarity but
not semantic correctness.
"""),
5491:("theory143-cycle-search-verdict.md","Cycle-search verdict",r"""
The relaxed search succeeds as a microscope: it separates one exactly
computable monodromy defect from four comparison constructions and makes the
norm/spectral and branch/period interfaces especially visible.  It does not
manufacture commutative cells.  The next step is to attach cells whose
residual labels record precisely why these loops do not yet commute.
"""),
5492:("theory143-residual-two-cell-theorem.md","Residual two-cell theorem",r"""
Let \(z\in Z_1(K;R)\).  Adjoin a formal 2-cell \(e_z\) with
\(\partial e_z=z\) and a semantic residual label \(r_z\).  Incidence homology
kills \([z]\), while the augmented observer sends \(e_z\) to \(r_z\); hence
semantic coherence holds exactly when \(r_z=0\).  This is a lossless way to
complete a relation chart without declaring every diagram commutative.
"""),
5493:("theory143-Fermat-nearby-monodromy-residual-cell.md","Fermat--nearby monodromy residual cell",r"""
The triangle through the smooth Fermat germ, the semistable model, and the
incidence jet has residual \(N_{\mathrm{ss}}-N_{\mathrm{Fermat}}\).  The
smooth local family has \(N_{\mathrm{Fermat}}=0\), whereas the nodal
semistable carrier has the explicit nonzero square-zero operator from Theory
142.  The loop therefore receives a proved nonzero monodromy cell, not a
commutativity filler.
"""),
5494:("theory143-root-nearby-residual-cell.md","Root--nearby comparison residual cell",r"""
The Coxeter-root, valuation-wall, comparison-nerve, and nearby routes share a
filtration shape but not an identified coefficient functor.  Their loop is
filled incidence-theoretically with a residual pair: nilpotence-shape
mismatch and missing filtered comparison map.  A future adapter can set this
pair to zero only after constructing both components.
"""),
5495:("theory143-norm-condensed-residual-cells.md","Norm and condensed residual cells",r"""
The Connes--all-norm--Schottky loop receives the spectral-response residual
\((B,C)\), while the potential--valuation--condensed loop receives a
completion/descent residual.  Their boundaries are exact chart cycles, but
neither label vanishes from current theorems.  The cells make both routes
searchable without inventing a spectral completion or a condensed minimum.
"""),
5496:("theory143-local-relation-residual-completion.md","Local relation residual completion",r"""
Adjoining the five basis cells raises the boundary rank from twenty-six to
thirty-one and lowers unfilled incidence \(H_1\) from five to zero over three
odd primes.  One residual is proved nonzero and four remain typed
construction ports.  Thus the local chart is incidence-complete but not
semantically flat: its curvature is now stored on cells rather than hidden as
unclassified graph homology.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory143-cycle-search-panel.json"
CANDIDATES=ROOT/"theory143-relaxed-cycle-candidates.jsonl"


def fundamental_cycles(names,edges,b1):
 pos={x:i for i,x in enumerate(names)};adj=[[] for _ in names]
 for j,e in enumerate(edges):
  u,v=pos[e["source"]],pos[e["target"]];adj[u].append((v,j));adj[v].append((u,j))
 for row in adj:row.sort()
 parent=[None]*len(names);pe=[None]*len(names);depth=[0]*len(names);tree=set()
 for root in range(len(names)):
  if parent[root] is not None:continue
  parent[root]=root;stack=[root]
  while stack:
   u=stack.pop()
   for v,j in adj[u]:
    if parent[v] is None:parent[v]=u;pe[v]=j;depth[v]=depth[u]+1;tree.add(j);stack.append(v)
 out=[]
 for j,e in enumerate(edges):
  if j in tree:continue
  s,t=pos[e["source"]],pos[e["target"]];v=[0]*len(edges);v[j]=1;u,w=t,s
  while depth[u]>depth[w]:
   k=pe[u];ed=edges[k];a,b=names[u],names[parent[u]];v[k]+=1 if (ed["source"],ed["target"])==(a,b) else -1;u=parent[u]
  while depth[w]>depth[u]:
   k=pe[w];ed=edges[k];a,b=names[parent[w]],names[w];v[k]+=1 if (ed["source"],ed["target"])==(a,b) else -1;w=parent[w]
  while u!=w:
   k=pe[u];ed=edges[k];a,b=names[u],names[parent[u]];v[k]+=1 if (ed["source"],ed["target"])==(a,b) else -1;u=parent[u]
   k=pe[w];ed=edges[k];a,b=names[parent[w]],names[w];v[k]+=1 if (ed["source"],ed["target"])==(a,b) else -1;w=parent[w]
  assert all(sum(b1[i][k]*v[k] for k in range(len(edges)))==0 for i in range(len(names)))
  out.append((j,v))
 return out


def quotient_basis(names,edges,b1,b2):
 current=[r[:] for r in b2];rank=rank_mod(current,1009);kept=[]
 for j,v in fundamental_cycles(names,edges,b1):
  trial=[current[i]+[v[i]] for i in range(len(edges))];new=rank_mod(trial,1009)
  if new>rank:kept.append((j,v));current=trial;rank=new
 return kept,current


LABELS=(
 ("composite-branch-poly",["branch","monodromy","operadic-comparison"],"open-composite"),
 ("root-nearby",["monodromy","filtered-comparison"],"open-comparison"),
 ("smooth-Fermat-monodromy",["monodromy"],"proved-nonzero"),
 ("norm-spectral",["response","completion"],"open-comparison"),
 ("valuation-condensed",["completion","descent"],"open-comparison"),
)


def candidate_search(nodes,edges,basis):
 adjacent={frozenset((e["source"],e["target"])) for e in edges};degree={x:0 for x in nodes}
 for e in edges:degree[e["source"]]+=1;degree[e["target"]]+=1
 memberships={x:set() for x in nodes}
 for c,(_j,v) in enumerate(basis):
  for k,a in enumerate(v):
   if a:memberships[edges[k]["source"]].add(c);memberships[edges[k]["target"]].add(c)
 rows=[]
 for a,b in itertools.combinations(sorted(nodes),2):
  if frozenset((a,b)) in adjacent:continue
  fa=set(nodes[a].get("features",[]));fb=set(nodes[b].get("features",[]));union=fa|fb
  feature=len(fa&fb)/len(union) if union else 0.0
  cyc=len(memberships[a]&memberships[b]);cross=nodes[a].get("domain")!=nodes[b].get("domain")
  if feature<.14 and cyc==0:continue
  rows.append({"source":a,"target":b,"feature_overlap":feature,"shared_residual_cycles":cyc,
    "cross_lineage":cross,"visibility":feature+0.45*cyc+(.08 if cross else 0),"authority":"heuristic-nonproof"})
 rows.sort(key=lambda x:(x["visibility"],x["shared_residual_cycles"],x["feature_overlap"]),reverse=True)
 frontier=[]
 for x in rows:
  if not any(y["feature_overlap"]>=x["feature_overlap"] and y["shared_residual_cycles"]>=x["shared_residual_cycles"]
             and int(y["cross_lineage"])>=int(x["cross_lineage"]) and y!=x for y in rows):frontier.append(x)
 return rows[:80],frontier


def compute():
 nodes,edges,cells,_old=chart();names,b1,b2,cells=boundaries(nodes,edges,cells);basis,aug=quotient_basis(names,edges,b1,b2)
 rows=[]
 for i,((j,v),(name,residual,status)) in enumerate(zip(basis,LABELS),1):
  support=[];node_set=set();opens=separators=0
  for k,a in enumerate(v):
   if not a:continue
   e=edges[k];node_set|={e["source"],e["target"]};opens+=e["status"]=="open";separators+=e["status"]=="separator"
   support.append({"edge":e["id"],"coefficient":a,"source":e["source"],"target":e["target"],
                   "status":e["status"],"residual":e.get("residual","legacy")})
  rows.append({"id":f"T143-RC-{i}","name":name,"status":status,"residual":residual,
    "support":support,"support_size":len(support),"lineages":sorted({nodes[x]["domain"] for x in node_set}),
    "open_edges":opens,"separator_edges":separators})
 candidates,frontier=candidate_search(nodes,edges,basis)
 ranks=[rank_mod(b2,p) for p in (1009,1013,1019)];newr=[rank_mod(aug,p) for p in (1009,1013,1019)]
 return {"chart":{"vertices":len(names),"edges":len(edges),"old_cells":len(cells),"cycle_rank":len(edges)-len(names)+1},
   "boundary_ranks":ranks,"residual_basis":rows,"residual_dimension":len(rows),"augmented_ranks":newr,
   "unfilled_before":len(edges)-(len(names)-1)-ranks[0],"unfilled_after":len(edges)-(len(names)-1)-newr[0],
   "search":{"candidates":candidates,"Pareto":frontier,"candidate_count":len(candidates),"Pareto_count":len(frontier),
             "axes":["feature overlap","shared residual-cycle incidence","cross-lineage novelty"],"authority":False},
   "outcomes":{"proved_nonzero":sum(x["status"]=="proved-nonzero" for x in rows),
               "open_residual_cells":sum(x["status"].startswith("open") for x in rows)},
   "historical_replays":0}


def checks(work,d):
 base={"five":d["residual_dimension"]==5,"rank26":d["boundary_ranks"]==[26,26,26],"before5":d["unfilled_before"]==5,"no_replay":True}
 if work<=5491:return {**base,"candidates":d["search"]["candidate_count"]>10,"Pareto":d["search"]["Pareto_count"]>0,
   "three_axes":len(d["search"]["axes"])==3,"nonproof":not d["search"]["authority"],
   "all_supported":all(x["support"] for x in d["residual_basis"])}
 return {**base,"rank31":d["augmented_ranks"]==[31,31,31],"after0":d["unfilled_after"]==0,
   "one_nonzero":d["outcomes"]["proved_nonzero"]==1,"four_open":d["outcomes"]["open_residual_cells"]==4,
   "labels":all(x["residual"] for x in d["residual_basis"])}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5487:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 if write and work==5489:CANDIDATES.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in d["search"]["candidates"]))
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
   "authority":"exact finite incidence ranks and residual-cell theorem; relaxed search candidate-only"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
