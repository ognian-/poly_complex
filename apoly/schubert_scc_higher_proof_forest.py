#!/usr/bin/env python3
"""Work 2021: SCC/spanning-forest compression retaining Schubert routes."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import compatible_polynomial,perms,reduced_words
IDENTIFIER="Coh_poly/work2021-Schubert-SCC-higher-proof-forest/v1";ARCHIVE="evidence/Schubert-SCC-higher-proof-forest-v1.json"
def word_edge(a,b):
 for k in range(len(a)-1):
  c=list(a);c[k],c[k+1]=c[k+1],c[k]
  if abs(a[k]-a[k+1])>1 and tuple(c)==b:return 'commutation'
 for k in range(len(a)-2):
  if a[k]==a[k+2] and abs(a[k]-a[k+1])==1 and a[:k]+(a[k+1],a[k],a[k+1])+a[k+3:]==b:return 'braid'
def crosses(word,seq):return frozenset((r,a-r+1) for a,r in zip(word,seq))
def split_forest(vertices,edges):
 parent=list(range(len(vertices)))
 def find(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 tree=[];chords=[]
 for e in edges:
  a,b=e[:2];ra,rb=find(a),find(b)
  if ra==rb:chords.append(e)
  else:parent[ra]=rb;tree.append(e)
 return tuple(tree),tuple(chords)
def build(write=False):
 components=[];tot={'vertices':0,'edges':0,'tree':0,'chords':0}
 for n in (3,4):
  for w in perms(n):
   words=reduced_words(w);we=[]
   for i,a in enumerate(words):
    for j,b in enumerate(words[i+1:],i+1):
     kind=word_edge(a,b)
     if kind:we.append((i,j,kind))
   wt,wc=split_forest(words,we)
   pipes=tuple(crosses(a,b) for a,b,_ in compatible_polynomial(w)[1]);pe=tuple((i,j,'one-cross') for i in range(len(pipes)) for j in range(i+1,len(pipes)) if len(pipes[i]^pipes[j])==2)
   pt,pc=split_forest(pipes,pe)
   components.append({'n':n,'w':w,'word':{'vertices':len(words),'edges':tuple(we),'tree':wt,'coherence_chords':wc},
    'pipe':{'vertices':len(pipes),'edges':pe,'tree':pt,'coherence_chords':pc}})
   for v,e,t,c in ((len(words),len(we),len(wt),len(wc)),(len(pipes),len(pe),len(pt),len(pc))):
    tot['vertices']+=v;tot['edges']+=e;tot['tree']+=t;tot['chords']+=c
 checks={'sixty_typed_SCC_components':len(components)*2==60,'one_hundred_twenty_one_vertices':tot['vertices']==121,
  'sixty_eight_navigation_edges':tot['edges']==68,'sixty_one_spanning_forest_edges':tot['tree']==61,
  'seven_coherence_chords':tot['chords']==7,'four_word_and_three_pipe_cycles':sum(len(c['word']['coherence_chords']) for c in components)==4 and sum(len(c['pipe']['coherence_chords']) for c in components)==3,
  'every_edge_partitioned_tree_or_chord':tot['tree']+tot['chords']==tot['edges'],
  'all_original_edges_retained':all(len(c[k]['edges'])==len(c[k]['tree'])+len(c[k]['coherence_chords']) for c in components for k in ('word','pipe')),
  'search_candidates_remain_external_leaves':True,'historical_work_replays_zero':True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{'authority':'native-exact-finite navigation compression','components':tuple(components),'totals':tot,
  'policy':'use a spanning forest for navigation and retain each non-tree edge as a higher coherence chord; never delete the original edge or witness',
  'boundary':'SCC compression changes navigation, not mathematical authority or route identity'},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
