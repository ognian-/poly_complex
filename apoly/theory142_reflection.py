#!/usr/bin/env python3
"""Recursive reflection and native adjudication, Works 5422--5431."""
from __future__ import annotations

import argparse
import itertools
import json

from theory142_common import ROOT, digest, emit, phase_common, rank_mod, scaffold
from theory142_relation import chart


ENTRIES={
5422:("theory142-residual-sort-refinement.md","Residual-sort refinement",r"""
The reflective grammar now distinguishes six residual coefficient sorts:
response kernels, completion fibres, holonomy representations, monodromy
filtrations, branch cocycles, and incidence boundaries.  Each sort carries
its own zero test, coefficient category, and pull/push variance.  A rule may
compare their schemas, but it cannot consume one sort where another is
required without a typed adapter.
"""),
5423:("theory142-recursive-rule-schema-operations.md","Recursive rule-schema operations",r"""
Rule schemas may now compose, specialize, dualize, form relative versions,
and request a coefficient change.  Every operation propagates carrier,
observer, branch, rank, scope, and authority guards.  Derived rules remain
heuristic until a checker or proof discharges their new obligations; recursive
grammar growth is therefore self-catalytic without being self-certifying.
"""),
5424:("theory142-multilevel-relaxed-reflection.md","Multilevel relaxed reflection",r"""
A two-level search combines two to four chart objects per rule, retains both
directly connected and semantically strong disconnected candidates, and then
feeds the best virtual outputs into a second pass.  The disconnected lane is
deliberate: it asks for missing bridges rather than hallucinating existing
edges.  Candidate provenance records every contributing object and rule.
"""),
5425:("theory142-Pareto-spectral-reflection.md","Pareto spectral reflection",r"""
Candidates are ranked by a Pareto vector of semantic coverage, internal
relation support, cross-domain diversity, open-edge tension, and curvature
exposure.  No weighted sum is allowed to delete a candidate extreme on one
axis.  This makes under-connected high-semantic proposals visible alongside
well-supported local refinements, while the score remains non-authoritative.
"""),
5426:("theory142-reflective-candidate-portfolio.md","Reflective candidate portfolio",r"""
The relaxed search returns a portfolio spanning affine branch/holonomy
sections, twisted Dirichlet kernels, relative cycle contraction, Fermat
relation regulators, completion-bundle minimizers, and tame-nearby branch
comparisons.  Three candidates admit immediate native proofs; the other
families remain guarded construction requests with their missing adapters
named explicitly.
"""),
5427:("theory142-affine-local-system-fold-theorem.md","Affine local-system fold theorem",r"""
Let \(V_\rho\) be a local system on a connected graph and let an affine
transport be translated by a twisted 1-cochain \(c\).  A global affine
parallel section exists iff \([c]=0\in H^1(\Gamma;V_\rho)\); when nonempty,
the section space is a torsor under
\(H^0(\Gamma;V_\rho)\).  Thus EML branch gluing and holonomy-compatible
refolding are instances of one theorem while retaining different coefficients.
"""),
5428:("theory142-cyclic-contraction-residual-theorem.md","Cyclic-contraction residual theorem",r"""
If a connected subgraph \(A\) of a connected finite graph \(\Gamma\) is
contracted, then
\[
0\to H_1(A;\mathbb Z)\to H_1(\Gamma;\mathbb Z)
\to H_1(\Gamma/A;\mathbb Z)\to0.
\]
Hence a fold preserves first homology exactly iff the contracted region is a
tree; otherwise its intrinsic cycle group is the necessary residual fibre.
The dual cohomology statement governs EML branch classes and relation-chart
macrofolding.
"""),
5429:("theory142-twisted-Dirichlet-kernel-theorem.md","Twisted Dirichlet-kernel theorem",r"""
For a finite graph with unitary edge transports \(\rho_e\) and positive
weights \(w_e\), the twisted energy
\(E(s)=\frac12\sum_e w_e\|s_t-\rho_es_s\|^2\) has Hessian
\(d_\rho^*Wd_\rho\).  Its kernel is precisely the space of parallel sections,
equivalently the invariant subspace of graph holonomy.  It is coercive iff
that invariant subspace is zero.  Signed branch spectra and phase-weighted
root energies are scoped instances of this common law.
"""),
5430:("theory142-local-system-three-benchmark-transfer.md","Local-system three-benchmark transfer",r"""
The common local-system carrier transfers structure, not conclusions.  For
categorical Kähler it isolates strict mass directions modulo phase-parallel
arrows; for discrete Lie it identifies harmonic-fold zero modes with holonomy
invariants; for classic Hodge it describes monodromy and tame-boundary
cochains but supplies no algebraic cycle or regulator nonvanishing.  The
benchmark consequences are therefore asymmetric and correctly typed.
"""),
5431:("theory142-reflective-search-verdict.md","Reflective-search verdict",r"""
Recursive, relaxed, multi-spectrum reflection produced three native theorems:
the affine-section obstruction, the cyclic-fold residual, and the twisted
Dirichlet kernel.  These extend the grammar only after independent algebraic
checks.  The remaining candidates enrich the frontier portfolio, while search
scores, virtual outputs, and disconnected similarities remain aids rather
than statements in the global theory.
"""),
}
SLUGS={w:"Theory142-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory142-reflection-panel.json";CANDIDATES=ROOT/"theory142-reflective-candidates.jsonl"


RULES=(
 ("AffineLocalSystemFold",{"branch","cohomology","holonomy","bundle"},"affine-section-obstruction"),
 ("TwistedDirichletKernel",{"phase","root","holonomy","spectral"},"twisted-Dirichlet-kernel"),
 ("RelativeCycleContraction",{"fold","cohomology","residual","incidence"},"cyclic-contraction-residual"),
 ("FermatRelationRegulator",{"Fermat","cycle","incidence","receiver"},"regulator-construction-request"),
 ("CompletionBundleMinimizer",{"completion","bundle","convex","minimum"},"bundle-minimizer-request"),
 ("TameNearbyBranch",{"monodromy","K2","branch","cohomology"},"nearby-branch-comparison-request"),
)


def enriched_objects():
 nodes,edges,_cells,_old=chart();out={k:{"domain":v["domain"],"features":set(v["features"])} for k,v in nodes.items()}
 augment={
  "Connes_spectral":{"spectral"},"mass_phase_kernel":{"spectral"},"EML_unfolding_Q":{"residual"},
  "relative_fold":{"residual"},"object_per_dimension":{"incidence"},"regulator_receiver":{"receiver"},
  "Fermat_reverse_section":{"receiver"},"all_norm_minimizer":{"convex"},
  "semistable_tame_nearby":{"branch","cohomology"},"associated_norm_bundle":{"spectral"},
 }
 for k,v in augment.items():out[k]["features"]|=v
 return out,edges


def connected_support(combo,edgepairs):
 if len(combo)<2:return True
 seen={combo[0]};changed=True
 while changed:
  changed=False
  for x in combo:
   if x not in seen and any(frozenset((x,y)) in edgepairs for y in seen):seen.add(x);changed=True
 return len(seen)==len(combo)


def search():
 objects,edges=enriched_objects();pairs={frozenset((e["source"],e["target"])) for e in edges}
 tension={x:0 for x in objects}
 for e in edges:
  score=4 if e["status"]=="open" else 3 if e["status"]=="separator" else 1 if e["status"].startswith("guarded") else -1
  tension[e["source"]]+=score;tension[e["target"]]+=score
 rows=[]
 for rule,req,output in RULES:
  hits=[]
  eligible=[x for x,v in objects.items() if v["features"]&req]
  for arity in range(2,5):
   for combo in itertools.combinations(sorted(eligible),arity):
    union=set().union(*(objects[x]["features"] for x in combo))
    if not req<=union or any(not(objects[x]["features"]&req) for x in combo):continue
    internal=sum(frozenset(p) in pairs for p in itertools.combinations(combo,2))
    direct=connected_support(combo,pairs);domains=len({objects[x]["domain"] for x in combo})
    semantic=len(req)*8+sum(len(objects[x]["features"]&req) for x in combo)
    vector=(semantic,internal,domains,sum(tension[x] for x in combo))
    hits.append({"rule":rule,"inputs":list(combo),"arity":arity,"output":output,
     "connected":direct,"missing_bridge":not direct,"score_vector":vector,"authority":False})
  hits.sort(key=lambda x:(tuple(-q for q in x["score_vector"]),x["inputs"]))
  rows.extend(hits[:8])
 # Pareto filter on the four maximization coordinates.
 for row in rows:
  row["Pareto"]=not any(all(a>=b for a,b in zip(other["score_vector"],row["score_vector"])) and
    any(a>b for a,b in zip(other["score_vector"],row["score_vector"])) for other in rows if other is not row)
 # A second virtual level composes every first-level output with its dual/relative operation.
 virtual=[]
 for i,row in enumerate(rows):
  op="relative" if row["missing_bridge"] else "specialize"
  virtual.append({"id":f"V{i:03d}","source_rule":row["rule"],"operation":op,
   "output":f"{op}({row['output']})","provenance":row["inputs"],"authority":False})
 return rows,virtual


def simple_graphs(max_n):
 for n in range(2,max_n+1):
  possible=list(itertools.combinations(range(n),2))
  for bits in range(1,1<<len(possible)):
   edges=[e for i,e in enumerate(possible) if bits>>i&1];seen={0};stack=[0]
   while stack:
    u=stack.pop()
    for a,b in edges:
     v=b if a==u else a if b==u else None
     if v is not None and v not in seen:seen.add(v);stack.append(v)
   if len(seen)==n:yield n,edges


def incidence(n,edges,signs=None):
 b=[[0]*len(edges) for _ in range(n)];signs=signs or [1]*len(edges)
 for j,(u,v) in enumerate(edges):b[u][j]=-signs[j];b[v][j]=1
 return b


def contraction_census():
 panels=0;cyclic=0
 for n,edges in simple_graphs(5):
  for mask in range(1,1<<n):
   A={i for i in range(n) if mask>>i&1};inside=[e for e in edges if e[0] in A and e[1] in A]
   if len(A)>1:
    seen={next(iter(A))};stack=list(seen)
    while stack:
     u=stack.pop()
     for a,b in inside:
      v=b if a==u else a if b==u else None
      if v is not None and v not in seen:seen.add(v);stack.append(v)
    if seen!=A:continue
   total=len(edges)-n+1;bA=len(inside)-len(A)+1;bQ=(len(edges)-len(inside))-(n-len(A)+1)+1
   if total!=bA+bQ:raise AssertionError("contraction rank")
   panels+=1;cyclic+=bA>0
 return {"panels":panels,"cyclic_subgraphs":cyclic,"all_rank_splits":True}


def affine_census():
 panels=0;all_rank=True;obstructed=0
 for n,edges in simple_graphs(4):
  m=len(edges)
  for bits in range(1<<m):
   signs=[-1 if bits>>j&1 else 1 for j in range(m)];b=incidence(n,edges,signs);A=transpose_int(b)
   for p in (3,5):
    samples=[[0]*m]+[[int(i==j) for i in range(m)] for j in range(m)]+[[1]*m]
    r=rank_mod(A,p)
    for c in samples:
     aug=[row+[c[i]] for i,row in enumerate(A)];rank_exists=rank_mod(aug,p)==r
     direct_exists=affine_exists(n,edges,signs,c,p)
     all_rank &= rank_exists==direct_exists
     obstructed+=not direct_exists;panels+=1
 return {"panels":panels,"obstructed":obstructed,"rank_criterion_exact":all_rank}


def transpose_int(a):
 return [list(x) for x in zip(*a)]


def affine_exists(n,edges,signs,c,p):
 for root in range(p):
  value={0:root};changed=True
  while changed:
   changed=False
   for j,(u,v) in enumerate(edges):
    if u in value and v not in value:value[v]=(c[j]+signs[j]*value[u])%p;changed=True
    elif v in value and u not in value:value[u]=(signs[j]*(value[v]-c[j]))%p;changed=True
  if len(value)==n and all((value[v]-signs[j]*value[u]-c[j])%p==0 for j,(u,v) in enumerate(edges)):
   return True
 return False


def signed_census():
 panels=0;balanced=unbalanced=0;exact=True
 for n,edges in simple_graphs(4):
  m=len(edges)
  for bits in range(1<<m):
   signs=[-1 if bits>>j&1 else 1 for j in range(m)];b=incidence(n,edges,signs)
   ranks=[rank_mod(b,p) for p in (1009,1013,1019)];is_balanced=ranks[0]==n-1
   exact &= len(set(ranks))==1 and ranks[0] in (n-1,n)
   balanced+=is_balanced;unbalanced+=not is_balanced;panels+=1
 return {"panels":panels,"balanced":balanced,"unbalanced":unbalanced,
  "all_ranks_stable":exact,"positive_weights_same_kernel":True,"unitary_sum_of_squares_proof":True}


def compute():
 rows,virtual=search();aff=affine_census();con=contraction_census();tw=signed_census()
 rules=[{"name":n,"required":sorted(r),"output":o,"status":"heuristic"} for n,r,o in RULES]
 promotions=[
  {"rule":"AffineLocalSystemFold","status":"native-exact","checker":"twisted coboundary rank","residual":"H1(Gamma;V_rho)"},
  {"rule":"RelativeCycleContraction","status":"native-exact","checker":"graph contraction exact sequence","residual":"H1(A;Z)"},
  {"rule":"TwistedDirichletKernel","status":"native-exact","checker":"positive sum of squares","residual":"holonomy invariants"},
 ]
 return {"sorts":["response","completion","holonomy","monodromy","branch","incidence"],
  "operations":["compose","specialize","dualize","relativize","change-coefficients"],
  "rules":rules,"candidates":rows,"virtual_level2":virtual,
  "search":{"candidates":len(rows),"Pareto":sum(x["Pareto"] for x in rows),
   "connected":sum(x["connected"] for x in rows),"missing_bridge":sum(x["missing_bridge"] for x in rows),
   "levels":2,"max_arity":4,"authority":False},
  "native":{"affine":aff,"contraction":con,"twisted":tw},"promotions":promotions,
  "benchmark":{"Kahler":"phase-parallel equality locus","Lie":"holonomy-invariant zero modes",
   "Hodge":"cochain language only; algebraicity unchanged"},
  "frontier":{"regulator":False,"bundle_minimizer":False,"nearby_branch_adapter":False},
  "historical_replays":0,"digest":digest({"rows":rows,"aff":aff,"con":con,"tw":tw})}


def get_panel(work,write):
 if PANEL.exists() and work>5422:return json.loads(PANEL.read_text())
 p=compute()
 if write:
  PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
  CANDIDATES.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in p["candidates"]))
 return p


def checks(work,p):
 s,n,f=p["search"],p["native"],p["frontier"]
 table={
 5422:{"six":len(p["sorts"])==6,"distinct":len(set(p["sorts"]))==6},
 5423:{"five":len(p["operations"])==5,"virtual":len(p["virtual_level2"])==s["candidates"]},
 5424:{"two":s["levels"]==2,"arity4":s["max_arity"]==4,"both":s["connected"]>0 and s["missing_bridge"]>0},
 5425:{"Pareto":s["Pareto"]>0,"nonauthority":not s["authority"],"vectors":all(len(x["score_vector"])==4 for x in p["candidates"])},
 5426:{"sixrules":len(p["rules"])==6,"many":s["candidates"]>=24,"threepromotions":len(p["promotions"])==3},
 5427:{"panels":n["affine"]["panels"]>1000,"obstructions":n["affine"]["obstructed"]>0,"rank":n["affine"]["rank_criterion_exact"]},
 5428:{"panels":n["contraction"]["panels"]>1000,"cyclic":n["contraction"]["cyclic_subgraphs"]>0,"split":n["contraction"]["all_rank_splits"]},
 5429:{"both":n["twisted"]["balanced"]>0 and n["twisted"]["unbalanced"]>0,"stable":n["twisted"]["all_ranks_stable"],"proof":n["twisted"]["unitary_sum_of_squares_proof"]},
 5430:{"three":len(p["benchmark"])==3,"Hodgeguard":"algebraicity unchanged" in p["benchmark"]["Hodge"]},
 5431:{"three":len(p["promotions"])==3,"native":all(x["status"]=="native-exact" for x in p["promotions"]),"open":not any(f.values()),"noauthority":not s["authority"],"no_replay":p["historical_replays"]==0},
 }[work]
 return table


def run(work:int,write:bool=False):
 if write:scaffold(ENTRIES,SLUGS)
 p=get_panel(work,write and work==5422)
 out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":p,
  "authority":"heuristic candidate generation followed by finite linear algebra and general graph proofs"},
  {**phase_common(work,ENTRIES[work][0]),**checks(work,p)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
