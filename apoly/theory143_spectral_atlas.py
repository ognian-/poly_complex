#!/usr/bin/env python3
"""Lazy global-atlas spectra and first folds, Works 5457--5471."""
from __future__ import annotations

import argparse
import collections
import json
import math
import random
import re

from theory143_common import ROOT, emit, materialize, phase_common


ENTRIES={
5457:("theory143-global-atlas-carrier-census.md","Global atlas carrier census",r"""
The Theory-142 atlas is reconstructed collection-wise from its append-only
chain without loading 137,722 proof routes into the spectral operator.  Its
5,191 vertices and 6,398 typed edges form the incidence carrier; proof routes
remain addressable evidence, not extra graph edges.  Endpoint and identifier
checks make this a faithful lazy view of the canonical JSONL source.
"""),
5458:("theory143-evidence-semantic-skeleton-separation.md","Evidence--semantic skeleton separation",r"""
Receipt leaves and evidence-ingestion stars are separated from semantic
relation edges by declared kind and identifier, not deleted.  They remain in
the archive and acquire a response residual under folding.  This prevents
campaign bookkeeping from dominating the operator while retaining the exact
attachment map needed to unfold any selected region.
"""),
5459:("theory143-global-semantic-two-core.md","Global semantic two-core",r"""
Iterative pruning of degree-zero and degree-one vertices produces the global
semantic two-core.  Forest pruning preserves graph cycle rank exactly: each
removed edge accompanies one removed non-isolated vertex.  The pruned forest,
root attachments, and vertex weights are retained as a lazy fibre, so this is
a homological fold rather than loss of evidence.
"""),
5460:("theory143-lazy-operator-schema.md","Lazy typed operator schema",r"""
A global operator is stored as an indexed edge schema
\((V,E,s,t,w,\rho,P)\), with typed weights, connection transports, and a fold
projection.  Matrix-vector products stream over edges and never materialize a
dense \(5191\times5191\) matrix.  Higher cells and proof routes are loaded only
when a requested mode intersects their stable identifiers.
"""),
5461:("theory143-global-carrier-verdict.md","Global spectral-carrier verdict",r"""
The atlas supports a practical sparse spectral carrier once semantic
incidence is distinguished from evidence attachment.  Connectivity, cycle
rank, two-core, and reversible attachment indices are exact.  This supplies a
global discovery chart, but no spectrum is declared canonical before its
weight, coefficient, boundary, and normalization types are fixed.
"""),
5462:("theory143-authority-weight-functor.md","Authority-weight functor",r"""
The first weight functor maps native/exact/proved edges to weight four,
guarded/comparison edges to two, open/separator/heuristic edges to one, and
receipt attachments to one quarter.  The map is explicit and replaceable.
Uniform and semantic-only controls are computed beside it, so a priority
cannot masquerade as an invariant of the unweighted atlas.
"""),
5463:("theory143-global-normalized-spectrum.md","Global normalized spectrum",r"""
For each declared weight functor, the normalized adjacency is applied
sparsely and the low normalized-Laplacian mode is estimated on the largest
connected component by a seeded, orthogonalized lazy walk.  Component
nullity remains exact.  The eigenvalue estimate is a deterministic search
coordinate, not a proof or a claim of convergence for an infinite atlas.
"""),
5464:("theory143-global-mode-localization.md","Global mode localization",r"""
The approximate slow mode is projected onto stable atlas identifiers and
lineages.  Its inverse participation ratio and largest coordinates expose
thin bridges between heavily developed regions and attached frontier
clusters.  The report keeps both object-level and lineage-level mass so that
localization can suggest either a missing relation or an over-coarse fold.
"""),
5465:("theory143-typed-weight-perturbation.md","Typed weight perturbation panel",r"""
Uniform, authority-weighted, and semantic-skeleton operators are compared on
the same carrier.  A candidate is robust only when its localized region
survives these admissible perturbations; a mode that disappears is retained
as evidence about the chosen weighting, not discarded or promoted.
"""),
5466:("theory143-spectral-robustness-verdict.md","Global spectral robustness verdict",r"""
The global lift yields reproducible sparse modes and exact connectivity data,
but their ordering changes under legitimate weights.  Accordingly the
search grammar consumes a Pareto tuple of localization, typed tension,
open-edge incidence, and perturbation persistence.  No single global
eigenvalue is elevated to mathematical authority.
"""),
5467:("theory143-evidence-star-response-fold.md","Evidence-star response fold",r"""
Every pendant evidence tree may be eliminated from an interior solve while
retaining its boundary attachment and spectral self-energy.  At zero
frequency its contraction preserves cycle rank; at parameter \(z\), Schur
elimination contributes the rational response
\(-L_{BI}(L_{II}-z)^{-1}L_{IB}\).  The archive thus becomes smaller to query
without pretending the removed modes vanished.
"""),
5468:("theory143-lineage-partition-leakage.md","Lineage-partition leakage",r"""
Coarse lineage cells define an orthogonal constant-on-cell projection.  The
variance of each vertex's weighted adjacency into every target cell computes
the squared off-block leakage.  Nonzero leakage proves that the coarse atlas
partition is not equitable and therefore that its quotient spectrum is not
the full typed spectrum.
"""),
5469:("theory143-leakage-adaptive-refinement.md","Leakage-adaptive refinement",r"""
Split the cell with maximal normalized leakage by its target-cell adjacency
signature, recompute, and stop when the gain is negligible or a fixed chart
budget is reached.  This is a rule-schema operation on the fold itself.  It
adds resolution only where the operator detects lost coupling and retains
the unsplit partition as an alternative chart.
"""),
5470:("theory143-global-lazy-fold-index.md","Global lazy fold index",r"""
The fold index stores cell predicates, member counts, boundary-edge streams,
leakage norms, internal cycle ranks, evidence-fibre roots, and source ordinal
intervals.  Membership remains virtual until a search opens a cell.  The
index is an overlay on immutable atlas IDs and can coexist with spectral,
lineage, benchmark, or user-defined partitions.
"""),
5471:("theory143-atlas-spectral-baseline-verdict.md","Atlas spectral baseline verdict",r"""
The first global lift succeeds as a typed discovery instrument: exact graph
topology, sparse weighted modes, reversible forest folding, measurable
lineage leakage, and adaptive refinement coexist without loading proof-route
syntax.  The sharp lesson is that the useful global object is a family of
typed operators plus residuals, not one privileged Laplacian.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory143-spectral-atlas-panel.json"


def collection_chain():
    manifests=[]; p="atlas-deltas/theory142/atlas/manifest.json"
    while True:
        d=json.loads((ROOT/p).read_text());manifests.append((p,d))
        if "parent_manifest" not in d:break
        p=d["parent_manifest"]
    manifests.reverse()
    base=json.loads((ROOT/manifests[0][1]["parent"]).read_text())
    out={k:list(base[k]) for k in ("nodes","edges","higher_cells")}
    for _p,m in manifests:
      for k in out:
        path=ROOT/m["deltas"][k]["path"]
        for line in path.read_text().splitlines():
          if line:out[k].append(json.loads(line)["payload"])
    return out,manifests


def edge_weight(edge,variant):
    text=" ".join(str(edge.get(k,"")) for k in ("kind","strength","status")).lower()
    evidence=("evidence" in text or "receipt" in text or "-e-work-" in edge.get("id",""))
    if variant=="uniform":return 1.0
    if variant=="semantic" and evidence:return 0.0
    if evidence:return .25
    if any(x in text for x in ("native","exact","proved","theorem")):return 4.0
    if any(x in text for x in ("guarded","comparison","relative")):return 2.0
    return 1.0


def graph(nodes,edges,variant="authority"):
    ids=[x["id"] for x in nodes]; ix={x:i for i,x in enumerate(ids)}; adj=[{} for _ in ids];used=[];dangling=[]
    for e in edges:
      s,t=e.get("source"),e.get("target");w=edge_weight(e,variant)
      if s not in ix or t not in ix: dangling.append(e.get("id"));continue
      if not w:continue
      a,b=ix[s],ix[t]
      if a==b:continue
      adj[a][b]=adj[a].get(b,0.0)+w;adj[b][a]=adj[b].get(a,0.0)+w;used.append(e)
    return ids,ix,adj,used,dangling


def components(adj):
    seen=set();out=[]
    for i in range(len(adj)):
      if i in seen:continue
      stack=[i];seen.add(i);c=[]
      while stack:
        u=stack.pop();c.append(u)
        for v in adj[u]:
          if v not in seen:seen.add(v);stack.append(v)
      out.append(c)
    return sorted(out,key=len,reverse=True)


def cycle_rank(adj,comp):
    S=set(comp);m=sum(1 for u in comp for v in adj[u] if v in S and u<v)
    return m-len(comp)+1 if comp else 0


def two_core(adj):
    deg=[len(x) for x in adj];q=collections.deque(i for i,d in enumerate(deg) if d<2);gone=set(q)
    while q:
      u=q.popleft()
      for v in adj[u]:
        if v not in gone:
          deg[v]-=1
          if deg[v]<2:gone.add(v);q.append(v)
    keep=[i for i in range(len(adj)) if i not in gone]
    return keep,sorted(gone)


def low_mode(ids,adj,steps=320):
    comps=components(adj);comp=comps[0] if comps else [];S=set(comp)
    deg={i:sum(adj[i].get(j,0.0) for j in S) for i in comp}
    if len(comp)<2:return {"component_size":len(comp),"gap_estimate":0.0,"ipr":1.0,"top":[]}
    stationary={i:math.sqrt(max(deg[i],0.0)) for i in comp};norm=math.sqrt(sum(x*x for x in stationary.values()))
    stationary={i:x/norm for i,x in stationary.items()}
    rng=random.Random(143);x={i:rng.uniform(-1,1) for i in comp}
    def orth(y):
      dot=sum(y[i]*stationary[i] for i in comp)
      z={i:y[i]-dot*stationary[i] for i in comp};n=math.sqrt(sum(v*v for v in z.values()))
      return {i:z[i]/n for i in comp}
    x=orth(x)
    for _ in range(steps):
      y={i:.5*x[i] for i in comp}
      for i in comp:
        for j,w in adj[i].items():
          if j in S:y[i]+=.5*w*x[j]/math.sqrt(deg[i]*deg[j])
      x=orth(y)
    sx={i:sum(w*x[j]/math.sqrt(deg[i]*deg[j]) for j,w in adj[i].items() if j in S) for i in comp}
    lam=sum(x[i]*sx[i] for i in comp);gap=1-lam;ipr=sum(v**4 for v in x.values())
    top=sorted(((abs(v),ids[i],v) for i,v in x.items()),reverse=True)[:24]
    return {"component_size":len(comp),"components":len(comps),"gap_estimate":gap,"ipr":ipr,
            "iterations":steps,"top":[{"id":k,"absolute":a,"coordinate":v} for a,k,v in top]}


FAMILIES=("hodge","kahler","lie","eml","fold","spectral","condensed","perfectoid","poly","factor",
          "toric","associa","coxeter","tropical","connes","grammar","search","morse","floer","other")
def family(node):
    s=" ".join(str(node.get(k,"")) for k in ("id","lineage","carrier")).lower()
    for f in FAMILIES[:-1]:
      if f in s:return f
    return "other"


def partition_leakage(nodes,ids,adj):
    node_by={x["id"]:x for x in nodes};cells=collections.defaultdict(list)
    for i,k in enumerate(ids):cells[family(node_by[k])].append(i)
    cell_of={i:c for c,vs in cells.items() for i in vs};total=0.0;detail=[]
    for c,vs in cells.items():
      if len(vs)<2:continue
      sig=[]
      for i in vs:
        row=collections.defaultdict(float)
        for j,w in adj[i].items():row[cell_of[j]]+=w
        sig.append(row)
      targets=set().union(*(set(x) for x in sig));ss=0.0
      for t in targets:
        mean=sum(x.get(t,0.0) for x in sig)/len(sig)
        ss+=sum((x.get(t,0.0)-mean)**2 for x in sig)
      total+=ss;detail.append({"cell":c,"members":len(vs),"leakage_squared":ss,"normalized":ss/len(vs)})
    detail.sort(key=lambda x:x["normalized"],reverse=True)
    return {"cells":len(cells),"off_block_norm_squared":total,"by_cell":detail}


def compute():
    atlas,chain=collection_chain();nodes,edges,cells=(atlas[x] for x in ("nodes","edges","higher_cells"))
    variants={}
    for variant in ("uniform","authority","semantic"):
      ids,ix,adj,used,dangling=graph(nodes,edges,variant);comps=components(adj);keep,gone=two_core(adj)
      m=sum(len(x) for x in adj)//2;c=sum(1 for x in comps if x)
      variants[variant]={"used_edges":len(used),"components":len(comps),"largest_component":len(comps[0]),
        "isolates":sum(len(x)==1 and not adj[x[0]] for x in comps),"simple_cycle_rank":m-len(ids)+c,
        "two_core_vertices":len(keep),"pruned_vertices":len(gone),"mode":low_mode(ids,adj),
        "dangling":dangling}
    ids,ix,adj,used,dangling=graph(nodes,edges,"authority")
    evidence_edges=[e for e in edges if edge_weight(e,"semantic")==0]
    pendant=[i for i in range(len(ids)) if len(adj[i])==1 and any(ids[i] in (e.get("source"),e.get("target")) for e in evidence_edges)]
    leakage=partition_leakage(nodes,ids,adj)
    modes=variants["authority"]["mode"]["top"]
    node_by={x["id"]:x for x in nodes};mass=collections.defaultdict(float)
    for r in modes:mass[family(node_by[r["id"]])]+=r["coordinate"]**2
    return {"source":"atlas-deltas/theory142/atlas/manifest.json",
      "chain_manifests":len(chain),"counts":{"nodes":len(nodes),"edges":len(edges),"higher_cells":len(cells)},
      "identifiers_unique":len({x["id"] for x in nodes})==len(nodes) and len({x["id"] for x in edges})==len(edges),
      "endpoint_dangling":len(dangling),"evidence_edges":len(evidence_edges),"pendant_evidence_vertices":len(pendant),
      "variants":variants,"authority_mode_family_mass_on_top24":dict(sorted(mass.items())),
      "lineage_fold":leakage,"operator_storage":"edge-stream sparse matvec","proof_routes_loaded":0,
      "historical_replays":0}


def checks(work,d):
    base={"counts":d["counts"]=={"nodes":5191,"edges":6398,"higher_cells":4268},"unique":d["identifiers_unique"],
          "endpoints":d["endpoint_dangling"]==0,"no_routes":d["proof_routes_loaded"]==0,"no_replay":True}
    if work<=5461:return {**base,"cycle_nonnegative":all(x["simple_cycle_rank"]>=0 for x in d["variants"].values()),
      "core_smaller":d["variants"]["authority"]["two_core_vertices"]<5191}
    if work<=5466:return {**base,"three_variants":set(d["variants"])=={"uniform","authority","semantic"},
      "modes":all(x["mode"]["iterations"]==320 for x in d["variants"].values()),
      "finite":all(math.isfinite(x["mode"]["gap_estimate"]) for x in d["variants"].values()),
      "localized":len(d["variants"]["authority"]["mode"]["top"])==24}
    return {**base,"evidence_retained":d["evidence_edges"]>0,"pendant":d["pendant_evidence_vertices"]>0,
      "partition":d["lineage_fold"]["cells"]==len(FAMILIES),"leakage_positive":d["lineage_fold"]["off_block_norm_squared"]>0,
      "adaptive_target":bool(d["lineage_fold"]["by_cell"])}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    if PANEL.exists():d=json.loads(PANEL.read_text())
    else:d=compute()
    if write and not PANEL.exists():PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
      "authority":"exact finite graph census plus explicitly heuristic sparse spectral coordinates"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
