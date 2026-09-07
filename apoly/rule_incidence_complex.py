"""Work 1760: compute the ground-production incidence complex."""
from collections import defaultdict,Counter
from reflective_rule_common import ground_rules,incidence_edges
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1760-rule-incidence-complex/v1"
ARCHIVE="evidence/rule-incidence-complex-v1.json"


def components(vertices,edges):
 a=defaultdict(set)
 for e in edges:a[e["source"]].add(e["target"]);a[e["target"]].add(e["source"])
 seen=set();out=[]
 for v in vertices:
  if v in seen:continue
  stack=[v];seen.add(v);part=[]
  while stack:
   u=stack.pop();part.append(u)
   for w in a[u]:
    if w not in seen:seen.add(w);stack.append(w)
  out.append(tuple(sorted(part)))
 return tuple(sorted(out,key=lambda c:(-len(c),c)))


def sccs(vertices,edges):
 a=defaultdict(list)
 for e in edges:a[e["source"]].append(e["target"])
 index={};low={};stack=[];on=set();out=[]
 def visit(v):
  index[v]=low[v]=len(index);stack.append(v);on.add(v)
  for w in a[v]:
   if w not in index:visit(w);low[v]=min(low[v],low[w])
   elif w in on:low[v]=min(low[v],index[w])
  if low[v]==index[v]:
   part=[]
   while True:
    w=stack.pop();on.remove(w);part.append(w)
    if w==v:break
   out.append(tuple(sorted(part)))
 for v in vertices:
  if v not in index:visit(v)
 return tuple(sorted(out,key=lambda c:(-len(c),c)))


def build(write=False):
 rules=ground_rules();edges=incidence_edges(rules);vertices=tuple(r["id"] for r in rules)
 comps=components(vertices,edges);strong=sccs(vertices,edges)
 sort_load=Counter(e["sort"] for e in edges)
 checks={
  "559_rule_vertices":len(vertices)==559,
  "617_slot_incidences":len(edges)==617,
  "all_incidences_type_equalities":all(e["sort"] for e in edges),
  "612_ordered_rule_pairs":len({(e["source"],e["target"]) for e in edges})==612,
  "five_self_feedback_incidences":sum(e["source"]==e["target"] for e in edges)==5,
  "128_undirected_components":len(comps)==128,
  "largest_component_251":len(comps[0])==251,
  "ninety_isolated_rules":sum(len(c)==1 for c in comps)==90,
  "one_nonsingleton_SCC":sum(len(c)>1 for c in strong)==1,
  "largest_SCC_20":len(strong[0])==20,
  "all_vertices_accounted":sum(map(len,comps))==559,
 }
 body={"vertices":vertices,"incidences":edges,"components":comps,"strong_components":strong,
       "sort_load":tuple(sorted(sort_load.items(),key=lambda x:(-x[1],x[0]))),
       "relative_ranks":("rank0 declared sorts","rank1 production spans","rank2 output-to-input-slot incidences","rank3 overlaps/fillers computed next"),
       "search_boundary":"incidence is type compatibility, not semantic equality or theorem authority"}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
